"""PyPI JSON API로 패키지 판단 카드를 만든다. 설치하지 않고 공개 정보만 읽는다."""

import json
from urllib.error import HTTPError
from urllib.parse import quote
from urllib.request import Request, urlopen

INDEX_URL = "https://pypi.org/pypi/{name}/json"
USER_AGENT = "osa-special-oss-communities/0.1 (class exercise)"  # 수업 예제가 부른다고 밝힌다
TIMEOUT = 10  # 초


def fetch(name):
    request = Request(INDEX_URL.format(name=quote(name)), headers={"User-Agent": USER_AGENT})
    with urlopen(request, timeout=TIMEOUT) as response:
        return json.load(response)


def license_of(info):
    """SPDX 식(license_expression) → license 글의 첫 줄 → License 분류자 순으로 본다."""
    if info.get("license_expression"):
        return info["license_expression"]
    if (info.get("license") or "").strip():
        return info["license"].strip().splitlines()[0]
    classifiers = [c.split(" :: ")[-1] for c in info.get("classifiers") or [] if c.startswith("License ::")]
    return ", ".join(classifiers) or "표시 없음"


def repo_link(urls):
    for label, url in (urls or {}).items():
        if label.lower() in ("source", "source code", "repository", "code"):
            return url
    for url in (urls or {}).values():
        if "github.com" in url or "gitlab.com" in url:
            return url
    return "표시 없음"


def owner_of(data):
    ownership = data.get("ownership")
    if not ownership:
        return "ownership 정보가 없습니다"
    roles = [role["role"] for role in ownership.get("roles", [])]  # 사용자 이름은 출력하지 않는다
    organization = ownership.get("organization") or "없음"
    return f"조직 {organization} · Owner {roles.count('Owner')}명 · Maintainer {roles.count('Maintainer')}명"


def card_lines(data):
    info = data["info"]
    files = data.get("urls") or []
    vulnerabilities = [item["id"] for item in data.get("vulnerabilities") or []]
    releases = data.get("releases")  # PyPI 문서가 deprecated로 표시한 키다. 없으면 확인 불가로 적는다
    return [
        f"이름: {info['name']}",
        f"최신 버전: {info['version']}",
        f"올린 시각: {min(f['upload_time_iso_8601'] for f in files) if files else '파일 없음'}",
        f"라이선스: {license_of(info)}",
        f"Python 요구: {info.get('requires_python') or '표시 없음'}",
        f"저장소 링크: {repo_link(info.get('project_urls'))}",
        f"소유자: {owner_of(data)}",
        f"릴리스 수: {len(releases) if releases is not None else '확인 불가'}",
        f"알려진 취약점: {len(vulnerabilities)}건" + (f" ({', '.join(vulnerabilities)})" if vulnerabilities else ""),
    ]


def main():
    print("PyPI 패키지 이름을 입력하세요. 예: ollama  종료: /bye")
    while True:
        name = input("패키지> ").strip()
        if name == "/bye":
            break
        if not name:
            continue
        try:
            data = fetch(name)
        except HTTPError as error:
            if error.code == 404:
                print("PyPI에 없는 이름입니다. 철자를 확인하세요. AI가 추천한 이름도 설치하기 전에 이렇게 먼저 확인하세요.")
            else:
                print(f"PyPI가 오류로 응답했습니다(HTTP {error.code}). 잠시 뒤 다시 시도하세요.")
            continue
        except OSError:  # URLError, 시간 초과, 연결 끊김
            print("PyPI에 연결하지 못했습니다. 인터넷 연결을 확인하세요.")
            continue
        for line in card_lines(data):
            print(line)
