"""예제 여섯 개의 출력 줄과 실패 안내를 확인한다. 네트워크·Ollama는 unittest.mock으로 대신한다."""

import contextlib
import io
import json
import tempfile
import tomllib
import unittest
from datetime import datetime, timezone
from importlib import import_module
from pathlib import Path
from types import SimpleNamespace
from unittest import mock
from urllib.error import HTTPError, URLError

from huggingface_hub.utils import build_hf_headers

import ex01_community_files as ex01
import ex02_issue_env as ex02
import ex03_ollama_origin as ex03
import ex04_hub_metadata as ex04
import ex05_pypi_card as ex05
import ex06_lock_entry as ex06

EXAMPLES = Path(__file__).resolve().parents[1]
HOME = Path("Z:/profiles/student01")  # 시험용 가짜 홈 폴더


def run(main, *answers):
    """main()에 answers를 차례로 입력하고 화면 출력을 돌려준다."""
    output = io.StringIO()
    with mock.patch("builtins.input", side_effect=list(answers)), contextlib.redirect_stdout(output):
        main()
    return output.getvalue()


class TempFolderTestCase(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.folder = Path(folder.name)

    def write(self, relative, text=""):
        path = self.folder / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
        return path


class ProjectTests(unittest.TestCase):
    def test_every_script_is_a_built_module_with_main(self):
        pyproject = tomllib.loads((EXAMPLES / "pyproject.toml").read_text(encoding="utf-8"))
        scripts = pyproject["project"]["scripts"]
        modules = pyproject["tool"]["uv"]["build-backend"]["module-name"]
        self.assertEqual(list(scripts), [f"ex0{n}" for n in range(1, 7)])
        for target in scripts.values():
            module_name, function = target.split(":")
            self.assertIn(module_name, modules)
            self.assertTrue(callable(getattr(import_module(module_name), function)))


class Ex01CommunityFilesTests(TempFolderTestCase):
    def test_partial_repository(self):
        self.write("README.md", "# demo\n")
        self.write("LICENSE", "\nMIT License\n\nCopyright (c) student01\n")
        lines = ex01.check_lines(self.folder)
        self.assertIn("README: 있음 (README.md)", lines)
        self.assertIn("CONTRIBUTING: 없음", lines)
        self.assertIn("PR 템플릿: 없음", lines)
        self.assertIn("LICENSE 첫 줄: MIT License", lines)
        self.assertIn("pyproject license: pyproject.toml이 없습니다", lines)

    def test_docs_and_github_folders_are_searched(self):
        self.write("docs/CONTRIBUTING.md")
        self.write(".github/SECURITY.md")
        self.write(".github/ISSUE_TEMPLATE/bug_report.md")
        self.write(".github/pull_request_template.md")
        self.write("pyproject.toml", '[project]\nname = "demo"\nlicense = "MIT"\n')
        lines = ex01.check_lines(self.folder)
        self.assertIn("CONTRIBUTING: 있음 (docs/CONTRIBUTING.md)", lines)
        self.assertIn("SECURITY: 있음 (.github/SECURITY.md)", lines)
        self.assertIn("이슈 템플릿: 있음 (.github/ISSUE_TEMPLATE)", lines)
        self.assertIn("PR 템플릿: 있음 (.github/pull_request_template.md)", lines)
        self.assertIn("LICENSE 첫 줄: 없음", lines)
        self.assertIn("pyproject license: MIT", lines)

    def test_root_is_found_before_docs(self):
        self.write("CONTRIBUTING.md")
        self.write("docs/CONTRIBUTING.md")
        self.assertEqual(ex01.find(self.folder, "contributing"), "CONTRIBUTING.md")

    def test_pyproject_without_license(self):
        self.write("pyproject.toml", '[project]\nname = "demo"\n')
        self.assertEqual(ex01.pyproject_license(self.folder), "license 항목이 없습니다")

    def test_missing_folder_blank_line_and_bye(self):
        missing = self.folder / "no-such-folder"
        output = run(ex01.main, "", str(missing), "/bye")
        self.assertIn(f"폴더가 없습니다: {missing}", output)
        self.assertNotIn("README:", output)


class Ex02IssueEnvTests(unittest.TestCase):
    def test_home_is_hidden(self):
        self.assertEqual(ex02.hide_home(str(HOME / "osa-practice"), HOME), str(Path("~") / "osa-practice"))

    def test_version_line_drops_warnings(self):
        result = SimpleNamespace(stdout="", stderr="Warning: could not connect to a running Ollama instance\n"
                                                   "Warning: client version is 0.40.21\n")
        with mock.patch.object(ex02.subprocess, "run", return_value=result):
            self.assertEqual(ex02.tool_version("ollama"), "client version is 0.40.21")

    def test_missing_tool(self):
        with mock.patch.object(ex02.subprocess, "run", side_effect=FileNotFoundError):
            self.assertEqual(ex02.tool_version("ollama"), "설치되어 있지 않습니다")

    def test_env_lines_are_a_markdown_list_without_home(self):
        with mock.patch.object(ex02, "tool_version", return_value="1.0"):
            lines = ex02.env_lines(HOME / "osa-practice", HOME)
        self.assertEqual([line.split(":")[0] for line in lines],
                         ["- OS", "- Python", "- git", "- uv", "- ollama", "- 작업 폴더"])
        self.assertTrue(all(str(HOME) not in line for line in lines))


MODEL = SimpleNamespace(model="qwen3.5:2b", digest="0689d44085e0" + "0" * 52, size=2_680_000_000,
                        details=SimpleNamespace(family="qwen35", parameter_size="1.9B", quantization_level="Q8_0"))
SHOW = SimpleNamespace(
    details=MODEL.details,
    modelfile="# FROM qwen3.5:2b\n\nFROM Z:\\models\\blobs\\sha256-" + "a" * 64 + "\nTEMPLATE {{ .Prompt }}\n",
    license="\n   Apache License\n   Version 2.0, January 2004\n   http://www.apache.org/licenses/\n\n   TERMS\n",
)


class Ex03OllamaOriginTests(unittest.TestCase):
    def test_origin_lines(self):
        lines = ex03.origin_lines(MODEL, SHOW)
        self.assertIn("digest: 0689d44085e0", lines)
        self.assertIn("크기: 1.9B (파일 2.68 GB)", lines)
        self.assertIn("FROM: sha256-aaaaaaaaaaaa", lines)
        self.assertEqual(lines[-ex03.LICENSE_LINES - 1:],
                         ["라이선스:", "  Apache License", "  Version 2.0, January 2004", "  http://www.apache.org/licenses/"])

    def test_model_without_license_text(self):
        lines = ex03.origin_lines(MODEL, SimpleNamespace(details=None, modelfile="", license=None))
        self.assertIn("FROM: 없음", lines)
        self.assertEqual(lines[-1], "라이선스: 모델에 라이선스 글이 없습니다")

    def test_name_without_tag_means_latest(self):
        listing = SimpleNamespace(models=[SimpleNamespace(model="bge-m3:latest"), SimpleNamespace(model="qwen3.5:2b")])
        with mock.patch.object(ex03.ollama, "list", return_value=listing):
            self.assertEqual(ex03.find_model("bge-m3").model, "bge-m3:latest")
            self.assertIsNone(ex03.find_model("qwen3.5"))

    def test_missing_model_is_not_pulled(self):
        with mock.patch.object(ex03.ollama, "list", return_value=SimpleNamespace(models=[])), \
                mock.patch.object(ex03.ollama, "pull") as pull:
            output = run(ex03.main, "qwen3.5:9b", "/bye")
        self.assertIn("이 PC에 받아 둔 모델이 아닙니다", output)
        pull.assert_not_called()

    def test_server_not_running(self):
        with mock.patch.object(ex03.ollama, "list", side_effect=ConnectionError("Failed to connect")):
            output = run(ex03.main, "", "qwen3.5:2b", "/bye")
        self.assertIn("Ollama 서버에 연결하지 못했습니다", output)


def hub_info(**changes):
    values = dict(id="example-org/demo-model", sha="1" * 40, gated="manual", pipeline_tag="text-generation",
                  library_name=None, downloads=1234567, likes=89, last_modified=datetime(2026, 3, 2, tzinfo=timezone.utc),
                  tags=[f"tag{n}" for n in range(8)],
                  card_data=SimpleNamespace(license="other", license_name="demo-license", base_model=["a/b", "c/d"]))
    values.update(changes)
    return SimpleNamespace(**values)


class Ex04HubMetadataTests(unittest.TestCase):
    def test_api_never_reads_or_sends_a_token(self):
        self.assertIs(ex04.api.token, False)
        with mock.patch("huggingface_hub.utils._headers.get_token", side_effect=AssertionError("토큰을 읽었습니다")):
            headers = build_hf_headers(token=ex04.api.token)
        self.assertNotIn("authorization", {key.lower() for key in headers})

    def test_info_lines(self):
        lines = ex04.info_lines(hub_info())
        self.assertIn("라이선스: other (demo-license)", lines)
        self.assertIn("게이트: 수동 승인", lines)
        self.assertIn("원본 모델: a/b, c/d", lines)
        self.assertIn("라이브러리: 표시 없음", lines)
        self.assertIn("다운로드: 1,234,567 (최근 30일, 확인 시점 값)", lines)
        self.assertIn("좋아요: 89 (확인 시점 값)", lines)
        self.assertIn("마지막 수정: 2026-03-02", lines)
        self.assertIn("태그: tag0, tag1, tag2, tag3, tag4, tag5 외 2개", lines)

    def test_repository_without_card(self):
        lines = ex04.info_lines(hub_info(card_data=None, gated=False, tags=["gguf"]))
        self.assertIn("라이선스: 카드에 없음", lines)
        self.assertIn("게이트: 없음", lines)
        self.assertIn("원본 모델: 카드에 없음", lines)
        self.assertIn("태그: gguf", lines)

    def test_missing_values_are_marked(self):
        lines = ex04.info_lines(hub_info(gated=None, pipeline_tag=None, downloads=None, likes=None,
                                         last_modified=None, tags=[]))
        self.assertIn("게이트: 표시 없음", lines)
        self.assertIn("작업: 표시 없음", lines)
        self.assertIn("다운로드: 표시 없음 (최근 30일, 확인 시점 값)", lines)
        self.assertIn("좋아요: 표시 없음 (확인 시점 값)", lines)
        self.assertIn("마지막 수정: 표시 없음", lines)
        self.assertIn("태그: 표시 없음", lines)

    def test_not_found_bad_name_and_network_error(self):
        not_found = ex04.RepositoryNotFoundError("401 Client Error", response=mock.Mock())
        errors = [not_found, ex04.HFValidationError("bad id"), TimeoutError()]
        with mock.patch.object(ex04.api, "model_info", side_effect=errors):
            output = run(ex04.main, "example-org/typo", "", "없는조직/없는모델", "example-org/demo-model", "/bye")
        self.assertIn("없는 이름과 비공개 저장소는 같은 오류로 돌아와", output)
        self.assertIn("조직/이름 형식으로 입력하세요", output)
        self.assertIn("Hub에서 정보를 받지 못했습니다", output)
        self.assertIn("오류: TimeoutError", output)


PYPI = {
    "info": {"name": "demo", "version": "1.1", "license_expression": None,
             "license": "BSD 3-Clause License\n\nCopyright (c) student01", "classifiers": [],
             "requires_python": ">=3.9",
             "project_urls": {"Homepage": "https://example.org", "Source": "https://github.com/example-org/demo"}},
    "ownership": {"organization": "example-org",
                  "roles": [{"role": "Owner", "user": "student01"}, {"role": "Maintainer", "user": "team-a"}]},
    "urls": [{"upload_time_iso_8601": "2026-01-02T03:04:05.000000Z"},
             {"upload_time_iso_8601": "2026-01-02T03:04:01.000000Z"}],
    "releases": {"1.0": [], "1.1": []},
    "vulnerabilities": [{"id": "PYSEC-0000-1"}],
}


class Ex05PypiCardTests(unittest.TestCase):
    def test_card_lines(self):
        lines = ex05.card_lines(PYPI)
        self.assertIn("올린 시각: 2026-01-02T03:04:01.000000Z", lines)
        self.assertIn("라이선스: BSD 3-Clause License", lines)
        self.assertIn("저장소 링크: https://github.com/example-org/demo", lines)
        self.assertIn("소유자: 조직 example-org · Owner 1명 · Maintainer 1명", lines)
        self.assertIn("릴리스 수: 2", lines)
        self.assertIn("알려진 취약점: 1건 (PYSEC-0000-1)", lines)
        self.assertNotIn("student01", "\n".join(lines))  # 소유자 계정 이름은 출력하지 않는다

    def test_license_order(self):
        self.assertEqual(ex05.license_of({"license_expression": "MIT", "license": "Apache"}), "MIT")
        classifiers = ["Programming Language :: Python", "License :: OSI Approved :: MIT License"]
        self.assertEqual(ex05.license_of({"license": " ", "classifiers": classifiers}), "MIT License")
        self.assertEqual(ex05.license_of({}), "표시 없음")

    def test_missing_ownership_and_releases(self):
        data = {"info": PYPI["info"], "urls": []}
        lines = ex05.card_lines(data)
        self.assertIn("올린 시각: 파일 없음", lines)
        self.assertIn("소유자: ownership 정보가 없습니다", lines)
        self.assertIn("릴리스 수: 확인 불가", lines)
        self.assertIn("알려진 취약점: 0건", lines)

    def test_fetch_names_itself_with_user_agent(self):
        with mock.patch.object(ex05, "urlopen") as urlopen:
            urlopen.return_value.__enter__.return_value = io.BytesIO(json.dumps(PYPI).encode("utf-8"))
            self.assertEqual(ex05.fetch("demo")["info"]["name"], "demo")
        request = urlopen.call_args.args[0]
        self.assertEqual(request.full_url, "https://pypi.org/pypi/demo/json")
        self.assertEqual(request.get_header("User-agent"), ex05.USER_AGENT)
        self.assertEqual(urlopen.call_args.kwargs["timeout"], ex05.TIMEOUT)

    def test_unknown_name_and_network_errors(self):
        errors = [
            HTTPError("https://pypi.org/pypi/reqeusts/json", 404, "Not Found", None, None),
            HTTPError("https://pypi.org/pypi/ollama/json", 503, "Service Unavailable", None, None),
            URLError("down"),
            ConnectionResetError(),
        ]
        with mock.patch.object(ex05, "fetch", side_effect=errors):
            output = run(ex05.main, "reqeusts", "", "ollama", "ollama", "ollama", "/bye")
        self.assertIn("PyPI에 없는 이름입니다", output)
        self.assertIn("PyPI가 오류로 응답했습니다(HTTP 503)", output)
        self.assertEqual(output.count("PyPI에 연결하지 못했습니다"), 2)


LOCK = """version = 1

[[package]]
name = "demo"
version = "1.0"
source = { registry = "https://pypi.org/simple" }
sdist = { url = "https://files.example.org/demo-1.0.tar.gz", hash = "sha256:%s", size = 10, upload-time = "2026-01-02T03:04:05.000Z" }
wheels = [
    { url = "https://files.example.org/demo-1.0-py3-none-any.whl", hash = "sha256:%s", size = 20, upload-time = "2026-01-02T03:04:06.000Z" },
    { url = "https://files.example.org/demo-1.0-cp312-cp312-win_amd64.whl", hash = "sha256:%s", size = 30, upload-time = "2026-01-02T03:04:07.000Z" },
]

[[package]]
name = "my-project"
version = "0.1.0"
source = { editable = "." }
""" % ("a" * 64, "b" * 64, "c" * 64)


class Ex06LockEntryTests(TempFolderTestCase):
    def test_normalize_follows_pep_503(self):
        self.assertEqual(ex06.normalize("Huggingface_Hub"), "huggingface-hub")
        self.assertEqual(ex06.normalize("zope.interface"), "zope-interface")
        self.assertEqual(ex06.normalize("A__B--C"), "a-b-c")

    def test_entry_lines(self):
        packages = ex06.load_packages(self.write("uv.lock", LOCK))
        lines = ex06.entry_lines(packages["demo"])
        self.assertIn("받는 곳: registry https://pypi.org/simple", lines)
        self.assertIn("sdist: demo-1.0.tar.gz", lines)
        self.assertIn(f"  hash: sha256 {'a' * ex06.HASH_CHARS}…", lines)
        self.assertIn("wheel 수: 2", lines)
        self.assertIn("첫 wheel: demo-1.0-py3-none-any.whl", lines)
        self.assertIn("  올린 시각: 2026-01-02T03:04:06.000Z", lines)
        self.assertEqual(ex06.entry_lines(packages["my-project"])[2:],
                         ["받는 곳: editable .", "sdist: 없음", "wheel 수: 0", "첫 wheel: 없음"])

    def test_shipped_lock_has_the_two_dependencies(self):
        self.assertEqual(ex06.LOCK_FILE, EXAMPLES / "uv.lock")
        packages = ex06.load_packages(ex06.LOCK_FILE)
        self.assertIn("huggingface-hub", packages)
        self.assertIn("ollama", packages)
        self.assertRegex(packages["huggingface-hub"]["wheels"][0]["hash"], r"^sha256:[0-9a-f]{64}$")

    def test_unknown_name_shows_names_in_lock(self):
        with mock.patch.object(ex06, "LOCK_FILE", self.write("uv.lock", LOCK)):
            output = run(ex06.main, "", "reqeusts", "Demo", "/bye")
        self.assertIn("uv.lock에 없는 이름입니다. lock에 든 이름: demo, my-project", output)
        self.assertIn("이름: demo", output)

    def test_missing_lock_file(self):
        with mock.patch.object(ex06, "LOCK_FILE", self.folder / "uv.lock"):
            output = run(ex06.main)
        self.assertIn("uv.lock 파일이 없습니다", output)


if __name__ == "__main__":
    unittest.main()
