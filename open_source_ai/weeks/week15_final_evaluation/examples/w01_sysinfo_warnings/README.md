[문제은행 목록](../README.md) · [15주차 안내](../../README.md)

# w01_sysinfo_warnings — 환경 보고서에 경고 코드 목록 붙이기

출처: [1주차 실습](../../../week01_oss_ai_ecosystem/lab.md#3교시-실습--첫-uv-실행과-첫-commit) · 권장 8분 · 영역 A 개발 환경·Git·재현

1주차 3교시의 환경 보고서 `sysinfo.py`에 경고 코드 목록을 붙인다. 보고서의 디스크 여유·RAM 총량·GPU 유무를 값 표의 기준과 견줘 경고 문자열을 만들고, 보고서 JSON의 `warnings` 키에 목록으로 남긴다. 실행 결과 JSON은 `reports/`에 복사해 commit한다.

## 시작 파일

| 파일 | 지금 상태 |
|---|---|
| `sysinfo.py` | 1주차 3교시 `sysinfo.py`에 `build_warnings(report)`를 더한 것이다. 이 함수는 지금 빈 목록만 돌려준다. `main()`은 보고서를 만든 뒤 이 함수가 돌려준 목록을 `report["warnings"]`에 넣고 `outputs/sysinfo.json`으로 저장한다 |
| `pyproject.toml`·`uv.lock`·`.python-version` | 완성본이다. 고치지 않는다 |
| `.env.example`·`.gitignore` | 1주차와 같다. `.gitignore`가 `.venv/`·`outputs/`·`.env`를 막는다. 고치지 않는다 |
| `reports/` | 빈 폴더다(`.gitkeep`만 있다). 복사한 보고서를 여기에 둔다 |

## 할 일

`sysinfo.py`의 `build_warnings(report)`만 고친다.

1. 값 표의 디스크 기준과 RAM 기준을 함수 밖 상수 두 개로 옮겨 적는다.
2. 보고서에서 세 값을 읽는다. 디스크 여유는 `report["disk"]["free_gb"]`, RAM 총량은 `report["memory"]["total_gb"]`(읽지 못하면 `None`), GPU 유무는 `report["gpu"]["available"]`다.
3. 아래 경고를 `코드: 설명` 꼴의 문자열로 목록에 넣는다. 설명은 자유롭게 쓰되 비워 두지 않는다.
   - `DISK_LOW`: 디스크 여유가 디스크 기준에 걸린다.
   - `RAM_UNKNOWN`: RAM 총량이 `None`이다. 이때는 RAM 기준과 견주지 않는다.
   - `RAM_LOW`: RAM 총량이 RAM 기준에 걸린다.
   - `NO_GPU`: GPU가 없다.
4. 값이 기준보다 작으면 기준에 걸린다. 기준과 같은 값을 경고로 볼지는 값 표의 「기준과 같은 값」 칸을 따른다. 목록의 순서는 「경고 순서」 칸을 따른다. 경고가 하나도 없으면 빈 목록을 돌려준다.
5. 이 폴더에서 `uv run python sysinfo.py --no-gpu`를 실행하고, 새로 만들어진 `outputs/sysinfo.json`을 `reports/exam_w01_sysinfo.json`으로 복사한다. `outputs/`는 `.gitignore`가 막으므로 복사본을 commit한다.

## 확인할 것

- [ ] `uv run python sysinfo.py --no-gpu`가 오류 없이 끝난다. `outputs/sysinfo.json`의 `warnings`가 목록이고, 그 코드가 이 JSON의 `disk.free_gb`·`memory.total_gb`·`gpu.available`을 값 표대로 견준 결과와 순서까지 같다(`NO_GPU`는 늘 있다).
- [ ] RAM 총량 `64.0`, GPU 있음인 보고서에서 디스크 여유만 바꾸면 경고 코드가 `11.9` → `DISK_LOW`, `12.0` → 경고 없음, `12.1` → 경고 없음이다.
- [ ] 디스크 여유 `500.0`, GPU 있음인 보고서에서 RAM 총량만 바꾸면 경고 코드가 `7.9` → `RAM_LOW`, `8.0` → 경고 없음, `8.1` → 경고 없음, `None` → `RAM_UNKNOWN`이다. `None`일 때 `RAM_LOW`는 없고 오류도 나지 않는다.
- [ ] GPU 없음, RAM 총량 `7.0`, 디스크 여유 `11.0`인 보고서의 경고 코드가 `DISK_LOW` → `RAM_LOW` → `NO_GPU` 순서다. RAM 총량만 `None`으로 바꾸면 `DISK_LOW` → `RAM_UNKNOWN` → `NO_GPU` 순서다.
- [ ] 경고 문자열마다 코드 바로 뒤에 `: `과 비어 있지 않은 설명이 온다. 디스크 여유 `500.0`, RAM 총량 `64.0`, GPU 있음인 보고서는 빈 목록 `[]`을 돌려받는다.
- [ ] `reports/exam_w01_sysinfo.json`이 있고, 그 파일의 `warnings` 코드가 그 파일 자신의 디스크 여유·RAM 총량·GPU 값을 값 표대로 견준 결과와 같다(PC마다 값이 달라도 된다). `.venv/`·`outputs/`·`.env`는 commit에 없다.

## 힌트

- `None`과 수를 `<`로 견주면 `TypeError`가 난다. RAM 총량이 `None`인지 먼저 본다.
- 경고를 종류별로 모아 둔 뒤 값 표의 순서대로 꺼내면 순서를 맞추기 쉽다.
- `outputs/sysinfo.json`은 실행할 때마다 덮어쓴다. 마지막으로 고친 코드로 실행한 뒤에 복사한다.

## 이 문제의 값

| 값 | 이 문제에서 |
|---|---|
| 디스크 기준(GB) | `12.0` |
| RAM 기준(GB) | `8.0` |
| 기준과 같은 값 | 경고가 아니다(기준보다 작을 때만 경고) |
| 경고 순서 | `DISK_LOW` → `RAM_LOW` 또는 `RAM_UNKNOWN` → `NO_GPU` |

시험에서는 같은 문제를 이 표의 값만 바꿔서 낸다. 표에는 숫자·이름과 함께 경계·순서·계산식 같은 규칙 칸이 있고 이 칸도 바뀐다. 문장 구조·할 일·확인하는 방법은 그대로다.

## 받기와 실행

- 교재 저장소를 `git pull`로 최신본으로 받은 뒤 이 폴더를 통째로(이 `README.md` 포함) 자기 연습 저장소에 복사한다(예: `osa-week15/practice/w01_sysinfo_warnings/`).
- 복사한 폴더 안에서 환경을 만들고 실행한다. 명령: `uv sync --locked` 다음 `uv run python sysinfo.py --no-gpu`
- `NOTES.md`의 세 칸(바꾼 곳, 확인한 방법과 결과, 못 끝냈다면 증상·관찰·시도)을 채운다. 시험에서도 슬롯마다 같은 칸을 쓴다.
- 해답은 공개하지 않는다. 위 "확인할 것"이 모두 맞으면 된 것이다.
