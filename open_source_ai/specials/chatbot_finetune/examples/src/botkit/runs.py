"""run 기록. train이 run마다 runs/run-NN/ 폴더(결과, 문항 사본, 모델 카드)를 만들고 runs/README.md 표를 다시 쓴다.
run-00은 학습 전 기본 모델(wku-base)의 기록이며 prepare가 만든다. 이 모듈은 파일만 읽고 쓴다."""

import json
import re
import shutil
from datetime import datetime
from pathlib import Path

from botkit.data import DATA_DIR, ROOT, SETS, counts, read_json
from botkit.evaluation import EVAL_SETS, expected_text, failure_lines, lost_points, response_text
from botkit.training import BASE_NAME, DEFAULT_SETTINGS, MODEL_ID, OUTPUTS_DIR, REVISION, settings_text

RUNS_DIR = ROOT / "runs"
COMPARE_DIR = OUTPUTS_DIR / "compare"  # uv run compare가 쓰는 문항별 비교 파일. outputs/라 커밋하지 않는다.
# compare가 견주는 세트. 최종 평가는 같은 형식의 비공개 문항이고, valid는 train 출력·실험 표·verify에서 본다.
COMPARE_SET = "public"
RUN_NAME = re.compile(r"run-(\d{2,})")
BASE_RUN = "run-00"
# run마다 사본을 남기는 문항 세트와 그 이름. public은 고치지 않는 14주차 사본이라 남기지 않는다.
SNAPSHOT_SETS = {"train": "학습 문항", "valid": "검증 문항"}
CATEGORIES = ("fact", "composite", "unknown")
SHOW_IDS = 10  # 바뀐 문항 id는 이 개수까지만 적는다.
CARD_WIDTH = 300  # README.md의 응답·오류는 이 글자 수까지만 적는다. 전체는 result.json에 있다.


def run_number(name: str) -> int | None:
    match = RUN_NAME.fullmatch(name)
    return int(match.group(1)) if match else None


def model_name(run: str) -> str:
    """run의 Ollama 모델 이름. run-00은 prepare가 등록한 학습 전 모델이다."""
    return BASE_NAME if run == BASE_RUN else f"wku-{run}"


def run_folders() -> list[Path]:
    """runs/ 아래 run-NN 폴더를 번호 순서로. 기록이 끝나지 않은 폴더도 넣는다."""
    if not RUNS_DIR.is_dir():
        return []
    folders = [path for path in RUNS_DIR.iterdir() if path.is_dir() and run_number(path.name) is not None]
    return sorted(folders, key=lambda path: run_number(path.name))


def runs() -> list[str]:
    """기록이 끝난 run(result.json이 있는 폴더)의 이름을 번호 순서로."""
    return [path.name for path in run_folders() if (path / "result.json").is_file()]


def next_run() -> str:
    """다음 run 이름. 있는 run-NN 폴더 가운데 가장 큰 번호 다음이다. 마지막 run 폴더를 지우면 그 번호를 다시 쓴다."""
    return f"run-{max([0, *(run_number(path.name) for path in run_folders())]) + 1:02d}"


def previous(run: str) -> str | None:
    """run 바로 앞의 기록이 끝난 run."""
    earlier = [name for name in runs() if run_number(name) < run_number(run)]
    return earlier[-1] if earlier else None


def resolve(text: str) -> str:
    """'3', '03', 'run-03'을 기록이 있는 run 이름으로 바꾼다."""
    match = re.fullmatch(r"(?:run-)?(\d+)", text.strip())
    run = f"run-{int(match.group(1)):02d}" if match else None
    recorded = runs()
    if run not in recorded:
        raise SystemExit(f"run 기록이 없습니다: {text}. 있는 run: {', '.join(recorded) or '없음'}")
    return run


def load(run: str) -> dict:
    return json.loads((RUNS_DIR / run / "result.json").read_text(encoding="utf-8"))


def read_snapshot() -> dict[str, bytes]:
    """지금 data/의 학습·검증 문항 파일. run을 시작할 때 읽어 두었다가 기록에 그대로 남긴다."""
    return {file: (DATA_DIR / file).read_bytes() for name in SNAPSHOT_SETS for file in SETS[name]}


def snapshot_set(run: str | None, name: str) -> tuple[list, list]:
    """run을 만들 때의 문항 세트(질문 목록, 정답 목록). run이 None이면 지금 data/의 문항."""
    folder = DATA_DIR if run is None else RUNS_DIR / run / "data"
    return tuple(read_json(folder / file) for file in SETS[name])


def record(run: str, *, note: str, snapshot: dict[str, bytes], reports: dict[str, dict], gguf: dict,
           harness: str, ollama: str, training: dict | None = None) -> Path:
    """run 하나의 기록을 runs/<run>/에 쓰고 runs/README.md 표를 다시 만든다. 폴더 경로를 돌려준다.
    training이 None이면 학습하지 않은 기준 기록(run-00)이다."""
    if training is not None:
        questions = json.loads(snapshot[SETS["train"][0]])
        training = {"questions": len(questions), "categories": counts(questions), **training}
    result = {
        "run": run, "model": model_name(run), "created": datetime.now().strftime("%Y-%m-%d %H:%M"),
        "note": note, "base_model": f"{MODEL_ID}@{REVISION}", "harness_sha256": harness,
        "ollama_version": ollama, "gguf": gguf, "training": training,
        "sets": {name: {key: report.get(key) for key in ("total", "mean_score", "categories", "results",
                                                       "warmups", "elapsed_seconds", "loaded_models")}
                 for name, report in reports.items()},
    }
    folder = RUNS_DIR / run
    partial = RUNS_DIR / f"{run}.part"  # 다 쓴 뒤 이름을 바꾼다. 끊긴 기록이 run으로 보이지 않게 한다.
    shutil.rmtree(partial, ignore_errors=True)
    (partial / "data").mkdir(parents=True)
    for file, content in snapshot.items():
        (partial / "data" / file).write_bytes(content)
    # 줄바꿈은 운영체제와 관계없이 LF로 쓴다. 같은 기록이 어느 PC에서나 같은 파일이 된다.
    (partial / "result.json").write_text(json.dumps(result, ensure_ascii=False, indent=1) + "\n",
                                         encoding="utf-8", newline="\n")
    (partial / "README.md").write_text(run_readme(result), encoding="utf-8", newline="\n")
    partial.rename(folder)
    write_index()
    return folder


# ---- 비교 ----

def data_changes(old: tuple[list, list], new: tuple[list, list]) -> dict[str, list]:
    """두 문항 세트 사이에서 더한·뺀·고친 문항 id. 질문과 정답을 id로 짝지어 견준다."""
    def items(questions: list, answers: list) -> dict:
        gold = {item["id"]: item for item in answers}
        return {question["id"]: (question, gold.get(question["id"])) for question in questions}

    before, after = items(*old), items(*new)
    return {"added": [key for key in after if key not in before],
            "removed": [key for key in before if key not in after],
            "changed": [key for key in after if key in before and after[key] != before[key]]}


def run_changes(old_run: str | None, new_run: str | None, name: str) -> dict[str, list] | None:
    """두 시점(run, 또는 None이면 지금 data/)의 문항 변화. 문항 사본을 읽지 못하면 None."""
    try:
        return data_changes(snapshot_set(old_run, name), snapshot_set(new_run, name))
    except (ValueError, KeyError, TypeError):
        return None


def id_list(ids: list) -> str:
    shown = ", ".join(ids[:SHOW_IDS])
    return shown + (f" 외 {len(ids) - SHOW_IDS}개" if len(ids) > SHOW_IDS else "")


def change_line(label: str, changes: dict[str, list] | None) -> str:
    """터미널에 쓰는 한 줄. 예: 학습 문항: 더함 2(train-41, train-42), 고침 1(train-07)"""
    if changes is None:
        return f"{label}: 문항 파일을 읽지 못해 견주지 못했습니다"
    parts = [f"{word} {len(changes[key])}({id_list(changes[key])})"
             for key, word in (("added", "더함"), ("removed", "뺌"), ("changed", "고침")) if changes[key]]
    return f"{label}: {', '.join(parts) or '바뀐 것 없음'}"


def change_cell(changes: dict[str, list] | None) -> str:
    """표에 쓰는 짧은 칸. 예: +2 -1 고침 1"""
    if changes is None:
        return "?"
    parts = [f"+{len(changes['added'])}" if changes["added"] else "",
             f"-{len(changes['removed'])}" if changes["removed"] else "",
             f"고침 {len(changes['changed'])}" if changes["changed"] else ""]
    return " ".join(part for part in parts if part) or "없음"


def settings_line(old: dict | None, new: dict | None) -> str | None:
    """두 학습 설정의 차이. 예: 학습 설정: epochs 3 → 5. 한쪽이 학습하지 않은 기록(run-00)이면 None."""
    if old is None or new is None:
        return None
    parts = [f"{key} {old[key]:g} → {new[key]:g}" for key in DEFAULT_SETTINGS if old[key] != new[key]]
    return f"학습 설정: {', '.join(parts) or '바뀐 것 없음'}"


def settings_cell(training: dict | None) -> str:
    """실험 표의 학습 설정 칸. 과제 틀의 기본값과 다른 값만 적는다. 예: epochs 5"""
    if training is None:
        return "-"
    changed = [f"{key} {training[key]:g}" for key, value in DEFAULT_SETTINGS.items() if training[key] != value]
    return ", ".join(changed) or "기본값"


def signature(report: dict) -> list:
    """세트의 문항(id·질문·정답). 두 run에서 같아야 평균을 바로 비교할 수 있다."""
    return [(row["id"], row["question"], row["gold"]) for row in report["results"]]


def paired_rows(old: dict, new: dict) -> list[tuple[dict, dict]]:
    """두 결과에서 id·질문·정답이 모두 같은 문항의 (이전 행, 새 행)."""
    before = {row["id"]: row for row in old["results"]}
    return [(before[row["id"]], row) for row in new["results"]
            if row["id"] in before and (before[row["id"]]["question"], before[row["id"]]["gold"])
            == (row["question"], row["gold"])]


def means(report: dict) -> list[float | None]:
    """[전체, fact, composite, unknown] 평균. 그 범주에 문항이 없으면 None."""
    return [report["mean_score"]] + [report["categories"][name]["mean_score"] for name in CATEGORIES]


def number(value: float | None) -> str:
    return "-" if value is None else f"{value:.2f}"


def print_comparison(old_run: str, new_run: str) -> None:
    """두 run의 바뀐 학습 문항·설정과 public 점수(전체, 범주별, 문항별 오름·내림 수)를 출력한다.
    문항별 차이(내린 문항의 질문·정답·두 응답, 오른 문항)는 outputs/compare/의 마크다운 파일에 쓴다."""
    old, new = load(old_run), load(new_run)
    before, after = old["sets"][COMPARE_SET], new["sets"][COMPARE_SET]
    head = [f"{run}: {result['model']}, {result['created']}, 메모 {result['note'] or '-'}"
            for run, result in ((old_run, old), (new_run, new))]
    head.append(change_line("학습 문항", run_changes(old_run, new_run, "train")))
    line = settings_line(old["training"], new["training"])
    if line:
        head.append(line)
    (total_before, *categories_before), (total_after, *categories_after) = means(before), means(after)
    counts, notes, detail = question_changes(old_run, before, new_run, after)
    score = (f"{COMPARE_SET} {number(total_before)} → {number(total_after)} "
             f"({total_after - total_before:+.2f})  {counts}")
    categories = ", ".join(f"{name} {number(b)} → {number(a)}"
                           for name, b, a in zip(CATEGORIES, categories_before, categories_after))
    path = COMPARE_DIR / f"{old_run}-{new_run}.md"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join([f"# {old_run} → {new_run} 비교", "",
                               f"`uv run compare {run_number(old_run)} {run_number(new_run)}`이 쓴 파일이다. "
                               "다시 실행하면 덮어쓴다. 점수는 public(14주차 공개 20문항)이다.", "",
                               *(f"- {item}" for item in (*head, score, categories)), "",
                               *(item for note in notes for item in (note, "")), *detail]),
                    encoding="utf-8", newline="\n")
    print(f"\n===== {old_run} → {new_run} =====")
    print("\n".join(head))
    print(f"\n{score}")
    for item in (categories, *notes):
        print(f"  {item}")
    print(f"상세 비교: outputs/compare/{path.name}")


def question_changes(old_run: str, old: dict, new_run: str, new: dict) -> tuple[str, list[str], list[str]]:
    """한 세트의 문항별 차이. (오름·내림 수, 주의 문장, 비교 파일에 쓸 마크다운 줄)을 돌려준다."""
    pairs = paired_rows(old, new)
    deltas = [(after["score"] - before["score"], before, after) for before, after in pairs]
    down = sorted((item for item in deltas if item[0] < -0.005), key=lambda item: item[0])
    up = sorted((item for item in deltas if item[0] > 0.005), key=lambda item: -item[0])
    left_out = len({row["id"] for row in old["results"]} | {row["id"] for row in new["results"]}) - len(pairs)
    counts = (f"오름 {len(up)}, 내림 {len(down)}, 같음 {len(pairs) - len(up) - len(down)}"
              + (f", 한쪽에만 있거나 질문·정답이 바뀌어 뺀 문항 {left_out}" if left_out else ""))
    notes = []
    if signature(old) != signature(new) and pairs:
        notes.append(f"문항이 달라 평균을 바로 비교할 수 없습니다. 같은 문항 {len(pairs)}개 평균: "
                     f"{sum(b['score'] for b, _ in pairs) / len(pairs):.2f} → "
                     f"{sum(a['score'] for _, a in pairs) / len(pairs):.2f}")
    detail = []
    # 내린 문항은 무엇이 달라졌는지 볼 수 있게 질문·정답·두 응답을 함께 적는다. 오른 문항은 한 줄만 적는다.
    if down:
        detail += ["## 내림", ""]
        for _, before, after in down:
            detail += [f"- `{after['id']}` {after['category']} {before['score']:.2f} → {after['score']:.2f}",
                       f"  - 질문: {' '.join(after['question'].split())}",
                       f"  - 정답: {code(expected_text(after['gold']))}",
                       f"  - {old_run} 응답: {code(response_text(before))}",
                       f"  - {new_run} 응답: {code(response_text(after))}"]
        detail.append("")
    if up:
        detail += ["## 오름", "", *(f"- `{after['id']}` {after['category']} {before['score']:.2f} → {after['score']:.2f}"
                                   for _, before, after in up), ""]
    return counts, notes, detail


# ---- 마크다운 ----

def cell(text: str) -> str:
    """표 칸에 넣을 글. 줄바꿈과 |가 표를 깨지 않게 한다."""
    return " ".join(text.split()).replace("|", "\\|") or "-"


def code(text: str) -> str:
    """한 줄 코드 표시. 긴 글은 CARD_WIDTH에서 자르고, 안에 백틱이 있어도 깨지지 않게 더 긴 백틱으로 감싼다."""
    text = " ".join(text.split())
    if len(text) > CARD_WIDTH:
        text = text[:CARD_WIDTH] + "..."
    fence = "`" * (max((len(run) for run in re.findall(r"`+", text)), default=0) + 1)
    pad = " " if len(fence) > 1 else ""
    return f"{fence}{pad}{text}{pad}{fence}"


def table_lines() -> list[str]:
    """run마다 한 줄인 실험 표. 바뀐 학습 문항과 * 표시는 바로 앞 run과 견준 것이다."""
    lines = ["| run | 메모 | 학습 문항 | 바뀐 학습 문항 | 학습 예시 | 학습 설정 | loss | valid | public |",
             "|---|---|---:|---|---:|---|---:|---:|---:|"]
    before = None
    for run in runs():
        result = load(run)
        training = result["training"]
        changes = "-" if before is None else change_cell(run_changes(before, run, "train"))
        scores = []
        for name in EVAL_SETS:
            report = result["sets"].get(name)
            mark = ""
            if report and before is not None and name in load(before)["sets"] and \
                    signature(load(before)["sets"][name]) != signature(report):
                mark = "*"
            scores.append(number(report["mean_score"] if report else None) + mark)
        lines.append(f"| [{run}]({run}/README.md) | {cell(result['note'])} | "
                     + (f"{training['questions']} | {changes} | {training['examples']} | {settings_cell(training)} | "
                        f"{training['loss']:.4f}" if training else f"- | {changes} | - | - | -")
                     + f" | {' | '.join(scores)} |")
        before = run
    return lines


def category_lines() -> list[str]:
    header = [f"{name} {category}" for name in EVAL_SETS for category in CATEGORIES]
    lines = [f"| run | {' | '.join(header)} |", "|---|" + "---:|" * len(header)]
    for run in runs():
        result = load(run)
        cells = [number(result["sets"][name]["categories"][category]["mean_score"]) if name in result["sets"] else "-"
                 for name in EVAL_SETS for category in CATEGORIES]
        lines.append(f"| {run} | {' | '.join(cells)} |")
    return lines


def write_index() -> None:
    """runs/README.md를 지금 있는 기록으로 다시 쓴다."""
    lines = ["# 실험 기록", "",
             "`uv run train`이 run을 하나 기록할 때마다 이 파일을 다시 만든다. 직접 고치지 않는다.",
             "run마다 모델 카드(`README.md`), 전체 결과(`result.json`), 그때의 학습·검증 문항 사본(`data/`)이 "
             "`run-NN/` 폴더에 있다. 두 run의 문항별 차이는 `uv run compare`로 본다.", "",
             *table_lines(), "",
             "바뀐 학습 문항은 바로 앞 run과 견준 것이다(+ 더함, - 뺌, 고침). 학습 설정은 `training.toml`의 값 가운데 "
             f"과제 틀의 기본값({settings_text(DEFAULT_SETTINGS)})과 "
             "다른 것만 적는다. 점수 뒤의 `*`는 앞 run과 그 세트의 문항이 달라 점수를 바로 비교할 수 없다는 표시다.", "",
             "## 범주별 점수", "", *category_lines(), ""]
    RUNS_DIR.mkdir(exist_ok=True)
    (RUNS_DIR / "README.md").write_text("\n".join(lines), encoding="utf-8", newline="\n")


def score_lines(result: dict) -> list[str]:
    lines = ["| 세트 | 문항 | 전체 | fact | composite | unknown |", "|---|---:|---:|---:|---:|---:|"]
    for name, report in result["sets"].items():
        lines.append(f"| {name} | {report['total']} | {' | '.join(number(value) for value in means(report))} |")
    return lines


def failure_section(name: str, report: dict) -> list[str]:
    lines = [f"### {name} 실패 종류", "", *failure_lines(report), ""]
    failed = [row for row in report["results"] if lost_points(row)]
    if failed:
        lines += [f"### {name} 실패한 문항", ""]
        for row in failed:
            kinds = ", ".join(f"{kind} -{points:.2f}" for kind, points in lost_points(row).items())
            lines += [f"- `{row['id']}` {row['category']}, {row['score']:.2f}점, {kinds}",
                      f"  - 질문: {' '.join(row['question'].split())}",
                      f"  - 정답: {code(expected_text(row['gold']))}",
                      f"  - 응답: {code(response_text(row))}"]
            if row["error"]:
                lines.append(f"  - 오류: {code(row['error'])}")
        lines.append("")
    return lines


def run_readme(result: dict) -> str:
    """run 폴더의 README.md. 학습한 run은 Hugging Face 모델 카드 형식이라 GGUF와 함께 그대로 올릴 수 있다."""
    gguf, training = result["gguf"], result["training"]
    file = gguf["file"].rsplit("/", 1)[-1]
    gguf_line = f"`{file}`, {gguf['bytes'] / 1e6:.0f} MB, sha256 `{gguf['sha256']}`"
    evaluation = ["## 평가", "",
                  "14주차 채점기로 잰 점수다(100점 만점). valid는 검증 문항, public은 14주차 공개 20문항이다.", "",
                  *score_lines(result), ""]
    for name, report in result["sets"].items():
        evaluation += failure_section(name, report)
    if training is None:
        lines = [f"# {result['run']} 학습 전 기본 모델", "",
                 f"`uv run prepare`가 학습 전 모델 `{result['model']}`(기본 모델을 f16 GGUF로 바꾼 것)을 "
                 "과제 틀의 하네스로 잰 기준 기록이다. 학습한 run의 점수는 이 기록과 비교한다.", "",
                 f"- 실행: {result['created']}, Ollama {result['ollama_version']}",
                 f"- 기본 모델: `{MODEL_ID}`, revision `{REVISION}`",
                 f"- GGUF: {gguf_line}",
                 f"- 하네스: `src/student_bot/__init__.py`, sha256 앞 12자리 `{result['harness_sha256']}`", "",
                 *evaluation]
        return "\n".join(lines)
    categories = ", ".join(f"{name} {count}" for name, count in training["categories"].items())
    skipped = training["skipped"]
    skipped_text = f"제외 {len(skipped)}건" + (f": {', '.join(line.split(':')[0] for line in skipped)}"
                                              if skipped else "")
    lines = ["---", "license: apache-2.0", "language:", "- ko", f"base_model: {MODEL_ID}",
             "pipeline_tag: text-generation", "tags:", "- gguf", "- lora", "---", "",
             f"# {result['model']}", "",
             "원광대학교 소개 질문에 공통 참고 자료를 근거로 짧은 JSON으로 답하도록 LoRA로 학습한 모델이다. "
             "기말과제 챗봇 과제 틀의 하네스(`src/student_bot`)가 질문과 검색한 참고 문서를 함께 보낸다.", "",
             f"- run: {result['run']} ({result['created']})",
             f"- 메모: {' '.join(result['note'].split()) or '-'}", "",
             "## 학습", "",
             "| 항목 | 값 |", "|---|---|",
             f"| 기본 모델 | `{MODEL_ID}`, revision `{REVISION}` |",
             f"| 방법 | LoRA(rank {training['rank']}, 7개 선형층)를 학습해 기본 모델과 병합하고 f16 GGUF로 변환 |",
             f"| 학습 문항 | {training['questions']}문항({categories}) |",
             f"| 학습 예시 | {training['examples']}건({skipped_text}) |",
             f"| 설정 | {training['epochs']} epoch({training['steps']} step), 학습률 {training['learning_rate']:g}, "
             f"장치 {training['device']}, 학습 {training['seconds']:.1f}초 |",
             f"| 평균 loss | {training['loss']:.4f} |",
             f"| GGUF | {gguf_line} |",
             f"| 하네스 | `src/student_bot/__init__.py`, sha256 앞 12자리 `{result['harness_sha256']}` |",
             f"| Ollama | {result['ollama_version']} |", "",
             f"학습·검증 문항은 run을 시작할 때의 사본을 학습한 PC의 `runs/{result['run']}/data/`에 남겼다. "
             "검증 문항과 공개 20문항에 있는 질문은 "
             "학습 문항에 넣지 못한다(`uv run check`와 `uv run train`이 같은 질문을 오류로 막는다).", "",
             *evaluation,
             "## 쓰는 법과 한계", "",
             "- 하네스가 보내는 시스템 지시와 참고 문서가 있어야 응답 계약(`answers`, `sources`, `abstain` 세 키의 JSON)에 "
             "맞게 답한다. 일반 대화용 모델이 아니다.",
             "- 참고 자료에 없는 사실은 답하지 않도록 학습했지만 틀릴 수 있다. 위의 실패한 문항이 그 예다.",
             f"- 라이선스는 기본 모델 `{MODEL_ID}`의 Apache-2.0을 따른다.", ""]
    return "\n".join(lines)
