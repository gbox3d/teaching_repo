# 오픈소스 AI 응용 실습조교용 설치 프로그램 목록

## 목차

- [필수 설치](#필수-설치)
- [설치 절차 — uv](#설치-절차--uv)
- [설치 절차 — Ollama](#설치-절차--ollama)
- [10~13주차 제어 실습 준비](#1013주차-제어-실습-준비)
- [승인 후 설치](#승인-후-설치)
- [별도 설치하지 않는 항목](#별도-설치하지-않는-항목)
- [설치 확인](#설치-확인)

## 필수 설치

| 프로그램 | 공식 경로 | 비고 |
|---|---|---|
| [Git for Windows](https://git-scm.com/install/windows) | Git 공식 사이트 | 수업 저장소 받기 |
| [VS Code](https://code.visualstudio.com/docs/setup/windows) | VS Code 공식 사이트 | 코드·Notebook 편집 |
| [uv](https://docs.astral.sh/uv/getting-started/installation/) | uv 공식 문서 | Python 격리환경 관리 |
| [Ollama](https://docs.ollama.com/windows) | Ollama 공식 문서 | 로컬 모델 실행 |
| 학교 승인 브라우저 | Chrome 또는 Edge 공식 사이트 | GitHub·Hugging Face 사용 |

아래 두 절은 실습실 PC에 설치할 때의 절차이며, 개인 노트북으로 수강하는 학생에게 그대로 안내해도 된다.
**uv와 Ollama는 둘 다 관리자 권한 없이 사용자 계정에만 설치된다.**
uv 설치·갱신 명령은 2026-09-30에 [공식 문서](https://docs.astral.sh/uv/getting-started/installation/)로 확인했다. 최신 버전 번호를 본문에 고정하지 않고, 실제 `uv --version` 출력과 확인 날짜를 환경 기준표에 남긴다. 아래 Ollama 절의 기존 확인 기준은 2026-09-10이다.

## 설치 절차 — uv

uv는 **Python 설치·프로젝트 가상환경·패키지·잠금 파일·명령 실행**을 함께 관리한다. 도구 자체 설치에는 Python이 필요 없다. 수업에서는 프로젝트 폴더의 `pyproject.toml`을 기준으로 `uv run`을 사용한다. 개념과 학생용 실습은 [uv 사용 가이드](uv_guide.md)를 참고한다.

### Windows

아래 중 **한 가지 방식만** 선택한다. 버전을 지정하지 않은 설치 명령은 해당 배포 경로에서 제공하는 최신 uv를 설치한다. 학기 기준 버전이 정해졌으면 그 기준을 먼저 따른다.

```powershell
# 방법 1 · 공식 설치 스크립트 (기본)
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"

# 방법 2 · 스크립트 실행이 정책으로 막힌 PC
winget install --id=astral-sh.uv -e
```

| 항목 | 값 |
|---|---|
| 관리자 권한 | 필요 없음 |
| 설치 위치 | `%USERPROFILE%\.local\bin\uv.exe` (winget으로 설치하면 다름) |
| PATH | 설치 프로그램이 사용자 PATH에 추가한다. **이미 열려 있던 창에는 반영되지 않는다** |
| Python | 별도 설치 관리자는 필요 없다. uv로 수업 기준 Python을 준비한다 |

확인은 **새 PowerShell 창**에서 한다. VS Code 터미널이면 VS Code도 완전히 종료 후 다시 연다.

```powershell
uv --version
Get-Command uv -All | Select-Object -ExpandProperty Source
```

경로가 여러 개이면 이전 설치가 PATH 앞에 남아 있을 수 있다. 새로 설치한 uv의 경로와 실제 실행되는 경로가 같은지 확인한다.

### macOS·Linux 개인 노트북

```bash
# 공식 독립 설치 프로그램
curl -LsSf https://astral.sh/uv/install.sh | sh

# macOS에서 Homebrew를 이미 쓰는 경우의 대안 — 위 명령과 중복 설치하지 않는다
brew install uv
```

설치 안내에 따라 새 터미널을 연 뒤 확인한다. 독립 설치의 기본 위치는 `~/.local/bin`이며 Homebrew는 경로가 다르다.

```bash
uv --version
command -v uv
```

### 최신 uv로 갱신

**설치에 쓴 도구로 갱신한다.** 학생 PC를 수업 도중 개별적으로 갱신하기보다 기준 PC에서 먼저 검증한다.

| 설치 방법 | 갱신 명령 |
|---|---|
| 공식 독립 설치 프로그램 | `uv self update` |
| WinGet | `winget upgrade --id=astral-sh.uv -e` |
| Homebrew | `brew update` 다음 `brew upgrade uv` |

패키지 관리자로 설치한 uv는 `uv self update`를 지원하지 않는다. 갱신 후 새 터미널에서 `uv --version`과 실행 경로를 다시 기록한다. 이 명령들은 **uv 자체**를 갱신하며 프로젝트 Python·패키지를 모두 최신으로 바꾸는 명령이 아니다. 근거: [uv 갱신](https://docs.astral.sh/uv/getting-started/installation/#upgrading-uv), [WinGet upgrade](https://learn.microsoft.com/en-us/windows/package-manager/winget/upgrade), [Homebrew 명령](https://docs.brew.sh/Manpage).

### 수업용 Python과 첫 실행 확인

Python은 [학기별 환경 기준표](../environment_baseline_template.md)가 확정된 뒤 준비한다. 다음 `3.12`는 교재의 `requires-python = ">=3.12"`와 호환되는 **명령 예시**이며, 실제로는 확정된 버전으로 바꾼다. `requires-python`은 허용 범위여서 정확한 실행 버전을 고정하지 않는다.

```powershell
uv python list
uv python install 3.12
# 개인 복사본의 first_run 폴더로 이동한 뒤
uv python pin 3.12
uv run python --version
uv run python sysinfo.py
```

`uv python pin`은 프로젝트에 `.python-version`을 기록한다. `uv run`은 가상환경 활성화 없이 `.venv`의 Python을 실행한다. 첫 실행은 Python·패키지 다운로드가 필요할 수 있으므로 기준 PC에서 미리 준비한다.

개인 학습용 최신 Python이 필요한 경우에는 **수업 프로젝트 밖에서** uv를 갱신하고 `uv python list`로 지원하는 최신 안정 버전을 확인한 뒤 `uv python install <확인한 버전>`으로 설치한다(꺾쇠 부분을 실제 번호로 교체). 인자 없는 `uv python install`은 버전 파일·환경변수·기존 관리 Python 상태의 영향을 받으므로 항상 최신 버전으로 업그레이드하는 명령은 아니다. 최신 Python이 수업 패키지·GPU 조합과 호환되는지도 별도로 검증한다. 근거: [Python 설치 명령](https://docs.astral.sh/uv/reference/cli/#uv-python-install).

배포본에 승인된 `uv.lock`이 포함되면 `uv sync --locked`와 `uv run --locked python sysinfo.py`로 재현을 확인한다. 현재 교재의 lock 없는 원본은 기준 확정 후 기준 PC에서 생성·검증해 배포한다. 상세 절차는 [GitHub 소스 배포 가이드](github_distribution.md)에 있다.

## 설치 절차 — Ollama

```powershell
# 방법 1 · 공식 설치 스크립트 (기본)
powershell -ExecutionPolicy ByPass -c "irm https://ollama.com/install.ps1 | iex"

# 방법 2 · 스크립트 실행이 정책으로 막힌 PC
winget install --id=Ollama.Ollama -e

# 방법 3 · 설치 파일을 직접 받는 경우
# https://ollama.com/download/OllamaSetup.exe
```

> `Ollama.Ollama`와 `Ollama.Ollama.Portable`은 **다른 패키지**다. Portable은 트레이 앱이 없는 압축 해제형 CLI라 설치 위치도 동작도 다르다. 수업은 `Ollama.Ollama`를 쓴다.

| 항목 | 값 |
|---|---|
| 관리자 권한 | 필요 없음 ("The Ollama install does not require Administrator") |
| 실행 파일 | `%LOCALAPPDATA%\Programs\Ollama` — 설치 프로그램이 사용자 PATH에 추가한다 |
| 모델·설정 | `%USERPROFILE%\.ollama` (모델은 그 아래 `models`) |
| 로그 | `%LOCALAPPDATA%\Ollama` — `app.log`, `server.log`, `upgrade.log` |
| 서버 | 설치 후 백그라운드 상주. **로그인 항목으로 등록되어 부팅 때마다 뜬다** |
| API 주소 | `http://127.0.0.1:11434` (기본값. 로컬에서만 접근 가능) |
| 최소 사양 | Windows 10 22H2 이상(Home/Pro). NVIDIA 사용 시 드라이버 551.61 이상 |
| 디스크 | **바이너리만 4 GB 이상.** 모델은 별도 |
| 제거 | Windows 설정 → 앱 및 기능 |

방법 1의 스크립트는 현재 창의 PATH에도 값을 넣어 주므로 그 창에서 바로 `ollama`가 먹는다.
방법 2·3은 설치 프로그램만 PATH를 바꾸므로 **새 창**이 필요하다.

### 디스크가 부족한 PC

설치 위치와 모델 위치는 **각각 따로** 옮겨야 한다. 하나만 바꾸면 나머지는 C 드라이브에 남는다.

```powershell
# 설치 위치 — 설치할 때만 지정할 수 있다
OllamaSetup.exe /DIR="D:\Ollama"

# 모델 위치 — 언제든 바꿀 수 있다. .ollama 가 아니라 그 아래 models 에 해당하는 경로를 준다
[Environment]::SetEnvironmentVariable('OLLAMA_MODELS','D:\ollama\models','User')
```

- 환경변수를 바꾼 뒤에는 **트레이의 Ollama를 Quit 하고 시작 메뉴에서 다시 실행**해야 적용된다. 새 터미널만 열어서는 이미 떠 있는 서버에 반영되지 않는다.
- 공식 절차는 Windows 설정의 "계정의 환경 변수 편집" GUI다. 위 PowerShell 한 줄은 같은 결과를 내는 Microsoft 권장 방식이며 `setx`(1024자 잘림)보다 안전하다.
- 이미 받은 모델이 있으면 옛 경로의 `blobs`와 `manifests`를 **둘 다** 옮긴다. `manifests`를 빠뜨리면 다음 기동 때 `blobs`가 정리되어 사라진다. 실패하면 다시 `ollama pull` 한다.
- 로그와 임시 파일은 계속 C 드라이브를 쓴다. 완전히 비울 수는 없다.

### 수업 전 모델 사전 캐시

모델 ID가 [학기별 환경 기준표](../environment_baseline_template.md)에서 확정된 뒤에만 진행한다. 아래 용량은 2026-09-10 기준 `qwen3` 태그 값이다.

| 태그 | 내려받는 크기 | 용도 |
|---|---:|---|
| `qwen3:8b` | 5.2 GB | 기본 생성 모델 |
| `qwen3:0.6b` | 523 MB | CPU·소형 대체 |
| `qwen3.5:2b` | 약 2.7 GB | 4~6·9주차 생성 모델(4주차부터 예제 기본값) |
| `bge-m3` | 약 1.2 GB | Ollama 임베딩(6주차) |

```powershell
ollama pull qwen3:8b
ollama pull qwen3:0.6b
ollama pull qwen3.5:2b
ollama pull bge-m3
ollama list
```

태그 용량은 재배포될 때 바뀐다. 배포 직전 <https://ollama.com/library/qwen3/tags>에서 다시 확인하고 확인 일자를 환경 기준표에 적는다.

기말 챗봇 파인튜닝 특강을 진행하는 실습실은 PC마다 과제 틀 폴더를 두고, 그 폴더에서 `uv sync --locked`와 `uv run prepare`를 수업 전에 끝낸다. 과제 틀은 템플릿 저장소 <https://github.com/gbox3d/wku-chatbot-template>를 ZIP으로 받아 풀거나 교재 저장소의 특강 `examples/`를 복사해 둔다. 템플릿 저장소를 clone한 폴더는 origin이 템플릿 저장소를 가리켜 학생이 그대로 push할 수 없다. 학생은 수업이 끝나면 그 폴더의 `data/`와 `runs/`를 복사해 가서, 과제 틀로 만든 자기 저장소를 clone한 폴더에 넣어 이어 간다. 저장소에 올라가는 것은 `data/`이고 `runs/`는 보고서에 정리한다([제출 안내](specials/chatbot_finetune/examples/submission.md#5-저장소를-github에-올리기)). 실습실에서 학습한 run의 모델을 낼 학생은 커밋되지 않는 `outputs/wku-run-NN/`도 복사해 간다. 실습실 PC에는 학생의 GitHub 로그인을 남기지 않는다. `prepare`는 학습 전 모델 `wku-base`를 Ollama에 등록하고 기준 기록 `runs/run-00/`을 만든다. 기준 PC(2026-12-03)에서 가상 환경은 4.4GB, 기본 모델은 약 1GB였고, `train`으로 run을 하나 만들 때마다 `outputs/`와 Ollama 저장소에 약 1GB씩 든다. 기준 장비는 VRAM 8GB GPU다. 절차와 실측은 [과제 틀 안내](specials/chatbot_finetune/examples/README.md#설치와-준비)에 있다.

오픈소스 커뮤니티 특강을 진행하는 실습실은 PC마다 교재의 특강 `examples` 폴더를 `$HOME\osa-practice\community-special\examples`로 복사하고 그 폴더에서 `uv sync`를 수업 전에 끝낸다. 복사 명령은 [실습지 공통 규칙](specials/oss_communities/lab.md#공통-규칙)에 있다. uv는 0.9.17 이상이어야 한다. 예제 `pyproject.toml`의 `exclude-newer = "7 days"`를 그보다 오래된 uv는 읽지 못하고 lock을 다시 만든다. `ollama list`에 `qwen3.5:2b`가 있어야 하고, 실습실 네트워크에서 github.com·huggingface.co·pypi.org·ollama.com·choosealicense.com·spdx.org가 열려야 한다. 작업 폴더에 앞 분반이 남긴 연습 저장소 `osa-community-student01`이 없어야 한다. 예제는 토큰 없이 공개 정보만 읽고 모델을 내려받지 않는다. 수업을 마칠 때는 `tools/github-classroom-pc-reset`으로 Git·GitHub 흔적을 지우고, 리셋 도구가 다루지 않는 Hugging Face·ollama.com 로그인은 학생이 직접 로그아웃한다. 수업 전날 확인할 목록은 [커뮤니티 지도](specials/oss_communities/community_map.md#수업-전날-다시-확인할-것) 끝에 있다.

## 10~13주차 제어 실습 준비

2026-11-13 개편 예제는 주차별 `examples/` 하나에서 실행한다. Python 3.12와 `uv.lock`을 제공한다.
10~13주차는 각 주차의 실습 프로젝트에서 `uv sync --locked`로 PyPI의 `wleno`와 해당 수업의 의존성을 설치한다. 10주차는 [학생용 ZIP](https://gbox3d.github.io/teaching_repo/open_source_ai/downloads/week10-simulator-lab.zip)을 풀고 `week10-simulator-lab`에서 같은 명령을 실행해도 된다. 13주차는 12주차에서 저장한 모델을 읽는다.

| 주차 | 수업 전 준비 | 확인할 안내 |
|---|---|---|
| 10 | `qwen3.5:2b`, 시뮬레이터의 TCP 8266·HTTP 8080, 직접 제어와 Ollama 호출 | [10주 예제](weeks/week10_simulator_control/examples/README.md) |
| 11 | `cactus-compute==4.2.0`, Needle 가중치·엔진을 먼저 받아 추론 확인 | [11주 예제](weeks/week11_tiny_tool_calling/examples/README.md) |
| 12 | `cactus-compute[train]==4.2.0`, 체크포인트 다운로드와 실제 학습·복원 확인 | [12주 예제](weeks/week12_control_lora/examples/README.md) |
| 13 | 12주차의 `baseline.cact`·`tuned.cact`, Streamlit 8501과 연결·해제 확인 | [13주 예제](weeks/week13_control_streamlit/examples/README.md) |

각 주차 `examples/`에서 `uv sync --locked` 후 안내된 명령을 실행한다.
시뮬레이터 실행은 [WlEno 안내](../tools/wleno/README.md)를 따른다.
8266·8080·8501에 다른 프로그램이 있는지 확인하고, 실습 중 제어 창은 하나만 연다.
모델 준비와 다운로드를 마친 뒤 실습 시간을 잰다.

Mac M1 Max CPU에서는 48개 예제의 학습·저장에 약 339.4초가 걸렸다.
이 수치는 Windows·RTX 4070 실습실 검증을 대신하지 않는다. 기준 PC에서 설치·추론·학습·복원을 확인한 뒤 배포한다.
학습이 중단되면 원인을 해결하고 12주차 `uv run ex02`를 다시 실행한다.
재학습한 모델을 앱에 적용할 때는 Streamlit 서버도 다시 시작한다.
엔진·가중치 버전과 실측 조건은 [WlEno 제어 API 실행 기록](../tools/wleno/control/README.md#2026-11-13-실행-기록)을 참고한다.

## 승인 후 설치

| 프로그램·항목 | 설치 조건 |
|---|---|
| Python | 담당 교수가 정확한 버전과 uv 설치 방식을 확정한 뒤 |
| NVIDIA 드라이버 | 기존 드라이버가 승인 기준과 다르고 전산실이 변경을 승인한 경우 |
| Python 패키지 | 승인된 `pyproject.toml`과 lock 파일이 제공된 뒤 `uv sync`로 설치 |
| Ollama·Hugging Face 모델 | 정확한 모델 ID·revision·용량·라이선스가 확정된 뒤. 교재 검증용 기본값은 [`weeks/README.md`](weeks/README.md#교재-검증용-기본값) 참조 |
| 수업 전 모델 사전 캐시 | 확정된 모델을 기준 PC에서 먼저 받아 검증한 뒤 나머지 PC에 배분. 실습 시간에 내려받지 않는다 |

## 별도 설치하지 않는 항목

- 프로젝트 밖의 전역 Python 패키지
- 임의 CUDA Toolkit
- 임의 PyTorch·TensorFlow 버전
- 검색해서 고른 대체 모델

**도구 설치와 모델 설치를 분리한다.** 위의 「설치 절차」 두 절(uv·Ollama)은 도구 설치이므로 기준 PC 한 대에서 먼저 확인한 뒤 진행한다.
아직 TBD로 묶여 있는 것은 **Python 패키지(manifest·lock)와 모델**이며, [학기별 환경 기준표](../environment_baseline_template.md)의 "TBD가 남은 항목은 설치를 시작하지 않는다"는 규칙은 그쪽에 적용된다.

## 설치 확인

```powershell
git --version
code --version
uv --version
ollama --version
nvidia-smi
```

**설치 프로그램의 "성공"이 아니라 새 PowerShell 창의 출력이 기준이다.**

`ollama --version`은 서버 상태에 따라 출력이 다르다. 둘 다 설치는 된 상태다.

| 서버 상태 | 출력 |
|---|---|
| 떠 있음(설치 직후의 정상) | `ollama version is 0.33.3` 한 줄 |
| 꺼져 있음 | `Warning: could not connect to a running Ollama instance` 와 `Warning: client version is 0.33.3` **두 줄. 버전 줄은 나오지 않는다** |

설치 프로그램이 설치 직후 앱을 바로 띄우고 로그인 항목으로도 등록하므로, 보통은 첫 줄 형태가 나온다.
꺼진 상태를 재현하려면 트레이 아이콘에서 Quit 한 뒤 실행한다.

정확한 Python·uv·Ollama·GPU·모델 값은 [학기별 환경 기준표](../environment_baseline_template.md)에서 담당 교수가 확정한다.
