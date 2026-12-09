# 오픈소스 AI 교재·실습 작성 지침

`open_source_ai/`를 맡은 에이전트가 처음 읽는 문서다. 같은 폴더의 `CLAUDE.md`는 이 파일을 불러오는 한 줄만 둔다. 저장소 전체의 구조·결정·작업 이력은 [`_forAI/`](../_forAI/README.md)에 있다.

## 과목과 먼저 읽을 문서

오픈소스 생태계·Git·uv에서 시작해 Ollama, LangChain, RAG, LoRA, Streamlit, 초소형 모델의 시뮬레이터 제어, 챗봇 성능 평가까지 이어지는 15주 공용 교재다. 한 주는 60분 블록 3개(1·2·3교시)이고 블록마다 설명·시연 20분, 실습 30분, 휴식 10분이다. 자료는 일차가 아니라 교시 단위로 쓴다. 저장소는 GitHub 공개 저장소이며 슬라이드는 GitHub Pages 도서관으로 배포된다.

1. [과목 README](README.md): 범위와 진입점
2. [주차 색인](weeks/README.md): 운영 기준, 주차 목록, 검증용 기본값
3. [제작 계획 10절](materials_plan.md#10-1015주차-개편안-2026-11-12): 10~15주차 개편 결정과 실측 범위. 1~9절은 초판 이력이다.
4. [`_forAI/`](../_forAI/README.md): README, inventory, memo, dev_log, plan 순서. 이 과목의 대기 작업은 plan의 '기존 과목의 대기 작업'과 '오픈소스 AI 후속 작업'에 있다. `_forAI`와 이 파일·`weeks/README.md`가 다르면 이 파일을 따르고 다른 점을 보고에 적는다.
5. 10~13주차를 고칠 때: [WlEno 시뮬레이터](../tools/wleno/README.md), [WlEno 제어 API](../tools/wleno/control/README.md)
6. 14주차와 챗봇 과제의 두 평가 기준을 고칠 때: [평가 명세](weeks/week14_chatbot_project/evaluation_spec.md)

## 폴더와 파일

```text
open_source_ai/
├─ README.md, AGENTS.md, CLAUDE.md
├─ materials_plan.md       제작 계획. 10절이 10~15주차 개편 결정
├─ ta_setup_guide.md       조교 설치 목록과 10~13주차 준비 표
├─ uv_guide.md             uv 설치, 수업용 Python, uv run
├─ github_distribution.md  커밋할 파일과 제외할 파일
├─ weeks/README.md         운영 기준, 주차 목록, 검증용 기본값
├─ weeks/weekNN_<주제>/     정규 15주
└─ specials/
   ├─ oss_communities/                    사이트에 올린 선택 특강. GitHub·Hugging Face·Ollama·PyPI 커뮤니티 참여와 레지스트리 읽기(3교시)
   ├─ huggingface_hub/, pytorch_basics/    사이트에 올린 선택 특강
   ├─ chatbot_rag_finetune/               이전 기말 챗봇 개선 특강(평가·RAG·LoRA·추론 버그 잡기, 4교시). 2026-12-04 사이트에서 내리고 보존한다
   ├─ chatbot_finetune/                   사이트에 올린 기말 챗봇 파인튜닝 특강. examples/가 학생에게 나눠 주는 과제 틀이다(문항 검사·LoRA 학습·등록·평가·run 기록, 한 강의)
   ├─ reasoning_tips/                     팁엔트릭엔 추론, 독립 복습 자료
   └─ project_delivery/                    이전 10~13주차 원고 보존(사이트 미등록)
```

| 주차 폴더의 파일 | 역할 |
|---|---|
| `README.md` | 학습 질문, 목표, 3교시 흐름, 완료 기준, 제출 증거 |
| `slides.md`, `slides_en.md` | Marp 원고 한국어판과 영문판. 사이트가 둘 다 렌더한다 |
| `lab.md` | 교시별 30분 실습. 예상·관찰 표와 단계별 힌트만 둔다 |
| `walkthrough.md` | 시연·실습 재현 절차. 1·3·4·5·6·7·9·10·11·12·13주차에 있다 |
| `examples/` | 실행 예제. 규격은 아래 목록 |
| 평가 문서 | 4·8·12주차 `assignment_brief.md`·`assignment_rubric.md`, 8주차 `exam_structure.md`·`exam_rubric.md`, 14주차 `evaluation_spec.md`·`report_template.md`·`assignment_brief.md`, 15주차 `rubric.md`(기말고사), `assignment_rubric.md`(기말과제 20점), `presentation_rubric.md`(과제 발표 10점) |

15주차 `presentation_rubric.md`는 파일 이름만 남았고 내용은 과제 발표 10점을 매기는 챗봇 AI 질의응답 평가 기준이다.

- 5·6·7·9~14주차 `examples/`는 아래 '예제 코드'의 5주차 규격을 따르는 uv 프로젝트 하나다(`.python-version` 3.12, `uv.lock` 포함). `examples/`에서 `uv sync` 후 `uv run exNN`으로 실행한다. 9주차 Streamlit 앱은 예외로 `uv run streamlit run src/<예제>/app.py`를 쓴다(아래 '예제 코드').
- 1~4·8주차는 교시 폴더별 파일·템플릿 구조다. 이 주차들을 크게 고칠 때는 5주차 규격으로 옮긴다.
- 15주차에는 `examples/`가 없다. 기말고사 문제은행은 서술형 문서 `question_bank.md` 하나다(2026-12-07 사용자 결정).
- 10~13주차는 `uv sync --locked`로 PyPI의 `wleno`와 주차별 의존성을 설치한다. 10주차 저장소 예제와 학생용 ZIP은 같은 `pyproject.toml`과 `uv.lock`을 쓴다. 실습 ZIP에는 예제 소스·설정·안내를 넣는다. 13주차는 12주차 `examples/models/`의 학습 결과를 읽는다.
- 10주차 학생용 ZIP은 주차 폴더에서 `uv run --python 3.12 python distribution/build.py --out-dir dist`로 만든다. `wleno` 패키지 자체의 새 버전을 게시할 때는 저장소 루트에서 `uv build tools --out-dir dist`로 wheel과 소스 배포판을 만든다.
- 특강 `chatbot_rag_finetune`은 uv 프로젝트가 둘이다. `examples/`(명령 `ex04`~`ex07`)는 14주차 예제 프로젝트를 `[tool.uv.sources]`의 상대 경로로 설치하고, `finetune/`(명령 `prepare`·`ft01`·`ft02`)은 7주차와 같은 torch·transformers·peft 버전을 쓴다. `ex06`의 학습 예시는 특강 루트의 `outputs/sft/`에 생기고, 학습·변환 산출물과 `finetune/tools/llama.cpp/`는 특강 루트의 `.gitignore`로 막는다.
- 특강 `chatbot_finetune`은 uv 프로젝트가 `examples/` 하나이고, 이 폴더가 학생에게 GitHub 템플릿 저장소 `gbox3d/wku-chatbot-template`(공개)로 나눠 주는 과제 틀이다. 템플릿 저장소의 루트는 이 `examples/`의 사본이다. `examples/`를 고치면 `git ls-files --cached --others --exclude-standard`로 뽑은 같은 파일을 템플릿 저장소에도 올린다(`runs/`, `.venv/`, `models/`, `outputs/`, `tools/llama.cpp/`는 빠진다). 명령은 `prepare`·`check`·`train`·`compare`·`chat`·`verify`이고 모두 `src/botkit/commands.py`의 함수다. 폴더만 복사해도 돌도록 14주차 프로젝트를 경로로 설치하지 않고 `src/shared/`에 14주차 `shared` 패키지의 사본을 둔다. 학습·변환·등록·평가·기록 절차는 `src/botkit/`, 하네스는 `src/student_bot/`, 학생이 고치는 학습·검증 문항은 `examples/data/`에, 학습 설정은 `examples/training.toml`에 있다. `train`은 run마다 Ollama에 `wku-run-NN`을 등록하고 `runs/run-NN/`(모델 카드 `README.md`, `result.json`, 문항 사본 `data/`)과 실험 표 `runs/README.md`를 쓴다. `prepare`가 만드는 `run-00`은 학습 전 모델 `wku-base`의 기준 기록이다. 하네스의 `MODEL`은 제출할 때 내려받을 이름을 적는 줄이고, `train`·`chat`은 run의 이름을 바꿔 끼우고 `compare`는 기록만 읽는다. run 기록의 하네스 sha256은 `MODEL` 줄의 값을 비우고 계산한다. 공용 패키지가 셋인 것, 문항이 `src/shared/data/` 밖에 있는 것, `prepare`·`chat` 명령은 5주차 규격의 예외다(2026-12-03 사용자 지시). 2026-12-04 과제 틀로 바꾸며 `ex01`~`ex04`를 `check`·`train`·`compare`·`verify`로 바꿨고, 명령을 예제 패키지마다 두지 않고 `botkit.commands` 한 곳에 둔 것도 예외다. 내려받은 모델·변환기와 학습 산출물(`models/`, `outputs/`, `tools/llama.cpp/`)은 `examples/.gitignore`로 막는다. run 기록 `runs/`와 `_forAI/`도 `examples/.gitignore`로 막아 교재·템플릿·학생 저장소 어디에도 커밋되지 않는다. 과제 틀의 `README.md`는 학생용 안내이고, 교수자의 평가 방법은 `examples/evaluation.md`에 따로 둔다.
- 10~13주차는 각 실습 프로젝트에서 `uv run wleno --bind 127.0.0.1`로 시뮬레이터를 실행하고 `from wleno.control import Board`로 연결한다. 기본 TCP 포트는 8266, HTTP 포트는 8080이다. 창을 쓰려면 Tkinter가 필요하다.

주차 폴더 이름 `weekNN_<영문 주제>`가 콘텐츠 ID다. `site/catalog.json`의 chapter `id`와 비공개 대본·해답 폴더도 같은 이름을 쓴다. 이름을 바꾸면 catalog의 `formerIds`에 옛 이름을 넣어 옛 슬라이드 주소를 살린다(2026-11-13 10~15주차 폴더 이름 변경 사례). 사이트에서 내린 덱을 대신하는 새 덱에도 옛 id를 넣어 옛 주소를 새 덱으로 넘긴다(2026-12-04 `chatbot_rag_finetune` → `chatbot_finetune`).

## 수업과 예제 작성 규칙

수업 설계

- 예제는 수업 시간 안에 학생이 실행하고, 직접 바꾸고, 결과까지 확인할 수 있어야 한다. 교시당 설명·시연 20분, 실습 30분, 휴식 10분을 기준으로 필수 활동을 구성한다.
- 단순하게 만들되 학습에 필요한 기능을 생략한 일회성 시연으로 끝내지 않는다. 첫 호출을 배우는 Hello 예제 이후에는 터미널에서 직접 질문을 입력하고 답을 받은 뒤 다음 질문을 할 수 있게 한다.
- 대화형 예제는 입력 안내, 빈 입력 처리, 명확한 종료 방법을 갖춘다. 입력을 반복하는 것과 대화 이력을 보내 문맥을 유지하는 것을 구분해 설명한다.
- 예제 하나에 새 개념 하나를 중심으로 가르친다. 짧고 읽기 쉬운 반복문과 공식 라이브러리를 우선하고, 실습에 불필요한 클래스·공통 프레임워크·복잡한 설정 계층을 추가하지 않는다.
- 비교 실습은 같은 질문과 필요한 조건만 바꿔 관찰할 수 있게 한다. 필수 실습과 선택 확장을 구분하고 모델·의존성 다운로드는 수업 전에 준비한다.
- 정규 흐름은 4주차 Ollama, 5주차 LangChain, 6주차 임베딩·RAG, 7주차 LoRA, 8주차 평가, 9주차 Streamlit 앱 순서다. Hugging Face 상세 분석과 PyTorch는 선택 특강으로 둔다. PyTorch 특강은 텐서 연산·저장·불러오기부터 작은 가상 데이터의 회귀 모델로 마무리하며 정규 수업의 선행 조건으로 두지 않는다. 특강 보고서를 정규 과제의 필수 조건으로 다시 넣지 않는다.
- 특강 `oss_communities`는 2주차 Git·GitHub 협업의 다음 단계로 저장소의 커뮤니티 파일·이슈·되돌리기(1교시), 모델의 이름·고정 수단·족보·라이선스(2교시), PyPI 판단과 패키지 빌드(3교시)를 다루며 정규 수업의 선행 조건으로 두지 않는다. 연습 이슈·PR은 실제 업스트림 프로젝트에 열지 않고 자기 연습 저장소와 짝 저장소에서 한다. PyPI 업로드는 `uv publish --dry-run`까지이고 TestPyPI 업로드는 개인 노트북의 선택 확장이다. 되돌리기는 2주차 규칙대로 `git reset --hard`·`git push --force`를 쓰지 않는다. 공용 PC 정리는 `tools/github-classroom-pc-reset`에 맡기고, 도구가 다루지 않는 Hugging Face·Ollama 로그아웃(`hf auth logout`, `ollama signout`)을 특강 문서에서 따로 안내한다.
- `specials/reasoning_tips`의 「팁엔트릭엔 추론」은 터미널 예제를 쓰는 독립 복습 자료다. 주차·교시·수업 시간을 배정하거나 정규 주차의 후속 실습으로 연결하지 않는다. 사이트에서는 `special` 유형을 재사용하되 한국어 표시는 `복습`, 영어 표시는 `Review`로 구분한다.
- Ollama 다음에 학습 도구를 도입할 때는 기존 대화, 실행과 학습의 차이, 짧은 Transformers 대화, 데이터 수정·LoRA 학습·저장·복원 순서로 연결한다(2026-11-11 사용자 승인). 도구 전환 이유를 설명하기 전에 rank·VRAM 계산·Trainer 내부·마스킹 구현을 필수 과제로 요구하지 않는다. 학습 전후는 같은 기본 모델과 입력·생성 조건에서 비교하고, Ollama 재사용은 사전에 검증한 가져오기 경로로 시연한다.
- 2026-11-13 승인에 따라 10~13주차는 시뮬레이터 제어, 초소형 툴 호출 모델, 로컬 LoRA 학습·저장·복원, 제어 평가와 Streamlit 앱으로 연결한다. 공용 TCP 연결·검증·평가는 `wleno.control`에서 가져온다. 모델의 호출 제안과 실제 실행을 분리하고, 명령의 응답과 함께 시뮬레이터 상태로 성공을 확인한다. 학습 전후에는 같은 모델·깊이·양자화·입력 조건을 적용한다.
- WlEno(프로토콜 2.0.0)는 TCP 연결·해제 때 LED·센서 상태를 초기화하지 않고, 범위 밖 번호·밝기를 오류로 거부한다. 비교할 초기 상태(문항마다 LED `[0, 64, 128, 255]`)는 명령으로 맞추고 `GET /state`로 확인한다. 모델 도구는 `turn_on`·`turn_off`·`set_brightness`·`read_environment` 네 개이며 센서 값을 바꾸는 `POST /set`은 모델에 주지 않는다.
- 정규 앱이 동작한 뒤 남는 시간에 얼굴·이미지 임베딩 유사도, 음성 인식·출력, 약 1B급 소형 모델, 다른 생성 방식 중 하나를 선택해 소개한다. 실제 입출력을 확인하는 시연으로 구성하고 모든 선택 주제를 필수 실습에 덧붙이지 않는다.
- 챗봇 과제는 과제 발표 10점과 기말과제 20점으로 매긴다(2026-12-05 사용자 결정 "과제 발표 10점, 기말과제 20 = 30"). 과제 발표는 학생이 말로 발표하지 않고, 제출 마감 뒤 교수자가 마감 때의 commit과 모델로 비공개 40문항을 재서 성능 S로 `10 × S / 100`을 준다. 이 채점은 "AI 질의응답 평가"라고 부른다. 기말과제는 개발 보고서이고 보고서 평가 기준의 100점을 20점으로 환산한다. 과제 전체(챗봇과 개발 보고서)는 「챗봇 과제」로 부르고 「기말과제」는 20점 개발 보고서만 가리킨다(같은 날 결정). 이력: 2026-11-12 사용자 지시는 기존 발표 항목을 챗봇의 AI 성능 점수로 대체하고 보고서를 따로 평가하며 임의의 통합 비율을 만들지 않는 것이었고, 12-05 결정이 이를 위 배점으로 구체화했다. 14주차에 과제 규칙·공개 평가세트·평가 도구를 제공하고, 제출 버전은 같은 규격의 비공개 문항으로 평가한다. 이번 공개 적용 과제의 대상은 원광대학교 소개 챗봇이며 실제 마감·학생 자료와 비공개 정답은 학교 저장소에 둔다(배점은 공개 문서에 써도 된다).
- 기말고사는 챗봇 과제와 별개 시험이고 15주차 수업 시간에 본다(2026-12-05 사용자 결정). 2026-12-07 사용자 결정으로 서술형으로 바꿨다. 1~14주를 주차마다 한 문항("~을 설명하시오"와 써야 할 것 ①②③)으로 정리한 서술형 문제은행 13문항을 공개하고, 시험에는 은행 문항 두 개를 문장 그대로 낸다. 시험은 30분, 문항당 15점(항목마다 5·3·0점), 합 30점이다. 범위는 1~14주(8주차는 시험 주라 새 내용 없음)이고 오픈북이며 AI 도구, 개인 노트북, 스마트 AI 안경을 쓸 수 있다. 다른 사람과 대화하거나 화면·파일을 주고받는 것만 금지한다. 답안은 LMS 15주차 과제에 직접 입력한다. 같은 날 사용자 결정으로 출제는 Q01~Q09(1~10주)에서만 하고, Q10~Q13(11~14주)은 보너스 문제로 나올 수 있다고 공지한다. 문항 번호는 시험 당일 교수자가 칠판에 적는다. 채점 요소(정답)는 비공개다. 수업계획서의 어느 성적 칸에 넣는지는 추론해 적지 않는다.
- 챗봇 과제용 특강 `chatbot_finetune`은 학습·병합·GGUF 변환·Ollama 등록·채점을 라이브러리(`botkit`)에 두고, 학생은 학습 문항을 모아 점수를 올리는 데 집중한다(2026-12-03 사용자 지시). 기준 장비는 VRAM 8GB GPU다(실습실 최소 사양). 제출은 모델을 Hugging Face나 Ollama에 올려 교수자가 내려받게 하고, 과제 틀로 만든 저장소는 GitHub 저장소 URL과 commit ID로 받는다(2026-12-04 사용자 결정, 정본은 14주차 `assignment_brief.md`). 모델은 과제 틀의 기본 모델로 정해지고, 마감은 강좌 공지로 넘긴다.
- 2026-12-04 사용자 결정으로 특강 `chatbot_finetune`의 `examples/`를 강좌 예제가 아닌 과제 틀로 바꿨다("학생들이 탬플릿을 최소수정하게 하고 데이터만 고쳐서 결과를 만들어보게"). 학생은 학습 문항만 바꿔 `check` → `train "메모"` → `compare`를 되풀이하며 run을 견주고, 고른 run을 올린 뒤 `verify`로 확인한다. 한 run에서는 한 가지만 바꾼다. 학생이 고치는 곳은 학습 문항, 선택으로 검증 문항과 학습 설정(`training.toml`), 제출할 때 하네스의 `MODEL` 한 줄이다. 하네스의 나머지는 그대로 두게 하고, 양자화(옛 `ex04`)와 손으로 쓰는 기록표·모델 카드 양식은 없앴다. run 기록(`runs/`)이 기록표와 모델 카드를 대신한다. 특강 문서(README·lab·slides)는 이 틀을 쓰는 법을 한 강의로 가르친다. 2026-12-05 사용자 지시로 과제 틀의 `period1`~`period3` 안내를 없애고, 첫 run → 데이터 수정 → 재학습·비교의 순서를 실습지 하나로 합쳤다. 같은 날 사용자 결정("에폭을 고정해서 강제할 이유는 없네요")으로 학습 설정 네 값(`epochs`·`learning_rate`·`rank`·`max_length`)을 `botkit/training.py`의 상수에서 과제 틀 루트의 `training.toml`로 옮겨 학생이 바꿀 수 있게 했다. `check`·`train`이 이 파일을 검사하고, `train`이 쓴 값은 run 기록의 `training`에, 기본값과 다른 값은 실험 표의 `학습 설정` 칸에 남는다. 기본값은 `botkit/training.py`의 `DEFAULT_SETTINGS`와 `training.toml`을 같게 둔다.
- 같은 날 사용자 결정으로 과제 틀은 챗봇 과제의 필수 틀이다("과제 이거 필수입니다"). 14주차의 자유 조합 규칙(RAG·파인튜닝·프롬프트를 골라 조합)은 없앴고, 14주차 `assignment_brief.md`·`report_template.md`와 15주차 평가 문서를 과제 틀 기준으로 바꿨다. 배포는 공개 템플릿 저장소 <https://github.com/gbox3d/wku-chatbot-template>이다. 제출 commit의 `src/`·`pyproject.toml`·`uv.lock`이 과제 틀과 다르면(`MODEL` 줄 제외) 따로 확인한다. 14주차 수업 실습(14주차 `examples/`에서 `TOP_K`·프롬프트 고치기)은 채점 방식을 익히는 연습으로 남긴다.
- 2026-12-05 사용자 결정으로 `compare`는 public(공개 20문항)만 견준다. 터미널에는 결과(바뀐 학습 문항·설정, public의 전체·범주 점수, 오름·내림 문항 수)만 보이고, 내린 문항의 질문·정답·두 응답과 오른 문항은 `outputs/compare/run-AA-run-BB.md`에 쓴다. valid는 `train`의 마지막 출력, 실험 표, `verify`에서 본다. `verify`는 제출할 모델 하나를 다시 재서 run 기록과 대조하는 명령이라 `compare`와 하는 일이 겹치지 않는다.
- 2026-12-07 사용자 결정으로 run 기록 `runs/`와 `_forAI/`를 저장소에 올리지 않는다("runs/ 하고 forai 폴더는 저장소에 몰라 가면안될듯합니다. 그건 학생이 따로 정리해서 보고서로 내야합니다."). 과제 틀 `examples/.gitignore`가 둘을 막고, 학생은 run 기록을 정리해 보고서로 낸다(14주차 제출물 4번). 같은 지시로 과제 틀 `README.md`는 학생이 보고 과제를 하는 안내만 두고("그것이 이저장소의 목적입니다"), 교수자의 평가 방법은 `examples/evaluation.md`로 나눴다. 7주차와 다른 학습 값, 기준 PC 실측, 시험 수는 특강 `README.md`로 옮겼다. `evaluation.md`에는 14주차 과제 안내·평가 명세·15주차 보고서 평가 기준에 공개된 범위(성적 항목, AI 질의응답 평가의 순서, 문항 점수, 보고서 항목)만 쓴다. run 기록이 없는 폴더(새로 clone한 저장소)에서 `verify`는 대조를 건너뛴다고 알린다.

예제 코드

- 실행 가능한 Python 예제는 배포 표준 구조로 둔다(2026-10-16). 예제 하나가 `src/<모듈>/__init__.py` 패키지 하나이고 진입점은 `def main()`이다. `pyproject.toml`에 `[project.scripts]`(`<명령> = "<모듈>:main"`), `[build-system]`(`uv_build`), 패키지 이름이 프로젝트 이름과 다르면 `[tool.uv.build-backend] module-name`을 둔다. 실행 안내는 `uv run <명령>`이며 `uv run python 파일.py`로 단순화하지 않는다. `main`·`[build-system]`이 왜 필요한지와 scripts를 고치면 `uv sync`를 다시 해야 한다는 점을 문서에 설명한다.
- 매 주차(챕터)에 uv로 **특정 Python 버전을 지정해 프로젝트를 만드는 단계**를 넣는다(2026-10-16). 과목 기준 버전(현재 3.12)으로 `uv init --package --python 3.12 --vcs none <이름>`을 실행해 `.python-version`·`pyproject.toml`·`src/` 구조를 직접 확인하게 하고, 교재 예제 폴더에도 같은 버전의 `.python-version`을 둔다.
- 여러 예제가 함께 쓰는 설정값·모델 ID·도우미 함수는 `src/` 안의 공용 패키지에 둔다(2026-10-16). 수업에서 학생이 배울 동작은 예제에서 직접 읽고 실행할 수 있게 쓴다. 공용 패키지는 `[tool.uv.build-backend] module-name`에 넣고, 명령이 필요 없으면 `[project.scripts]`에는 올리지 않는다. 여러 주차가 함께 쓰는 WlEno 제어 API의 원본은 `tools/wleno/control/`이다.
- 5주차 `week05_langchain_basics/examples`를 예제 구조의 기준으로 삼는다(2026-10-29 사용자 지시). 주차의 `examples/`에 uv 프로젝트 하나와 `pyproject.toml`·`.python-version`·`uv.lock`을 두고, 예제별 `src/exNN_<주제>/__init__.py`의 `main()`을 `uv run exNN`으로 실행한다. 공용 코드는 `src/shared/`에 한 번만 두며 예제끼리 직접 import하지 않는다. `period1`~`period3`에는 해당 교시의 소스와 실행 순서를 안내하는 README만 둔다. 문서·평가셋·환경 설정·산출물은 한 프로젝트에서 이어 쓰며 교시마다 복사하거나 다시 생성하게 하지 않는다. 새 예제와 구조 개편에 이 기준을 적용한다.
- 9주차 Streamlit 화면 예제는 `examples/`에서 `uv run streamlit run src/<예제>/app.py`로 직접 실행한다. 슬라이드와 실습지에도 학생이 수정할 `app.py` 경로를 명령에 표시한다.
- 예제에 명령행 옵션(argparse)·`.env` 설정 계층·결과 JSON 저장·직접 만든 예외 클래스 같은 실무 앱 구조를 넣지 않는다(2026-11-05 사용자 지시, "커맨드라인 파라미터 남발 금지"). 바꿔 볼 값은 파일 맨 위의 대문자 상수(`TOP_K`, `CHUNK_SIZE` 등)로 두고 학생이 값을 고쳐 같은 명령을 다시 실행해 비교한다. 자료는 작위적인 수업 규칙 문서 대신 학생이 흥미를 느끼는 공유 저작물(예: 6주차 그리스·로마 신화 요약)을 교재용으로 새로 써서 `src/shared/data/`에 둔다. 저작권이 있는 소설 원문은 공개 교재에 넣지 않는다. 특강 `chatbot_finetune`의 과제 틀은 예외다. run 기록(`runs/run-NN/result.json`)은 사용자가 허용했고(2026-12-04), `train`의 메모, `compare`·`chat`의 run 번호, `chat`의 Ollama 모델 이름을 위치 인수로 받는 것은 같은 날 과제 틀을 만들며 정했다. 옵션(`--…`)과 `.env`는 두지 않는다.
- `uv.lock`은 3·4주차 일부 교시와 5·6·7·9~14주차, 특강 `chatbot_rag_finetune`의 `examples/`·`finetune/`, 특강 `chatbot_finetune`의 `examples/`에 커밋되어 있다. 의존성을 바꿀 때만 `uv lock`으로 갱신하고, 검증할 때는 `--frozen`이나 `--locked`로 lock을 바꾸지 않는다.
- 코드 변경 시 README·실습지·따라하기·슬라이드의 실행 및 입력 안내도 맞춘다. 실제 입력, 응답, 다음 입력, 종료 흐름을 검증하고 확인하지 못한 실행 결과는 단정하지 않는다.

### LangChain 터미널 예제와 추론 복습

5주차처럼 각 예제의 `main()`에서 `input()`으로 질문을 받고 모델을 호출한 뒤 결과를 출력하는 흐름이 보이게 쓴다. 모델 설정과 출력·복구 도우미는 `src/shared/`에 두고 입력 반복문은 예제에 둔다. 완성된 답과 종료 사유는 `invoke()`로 읽는다. 답을 도착하는 대로 보여 주거나 생성 도중 추론 반복을 멈추는 예제에서 `stream()`을 쓴다.

[추론 복습 예제](specials/reasoning_tips/README.md)는 같은 질문을 세 프로그램에 각각 입력해 비교한다.

| 예제 | 학생이 터미널에서 확인할 내용 |
|---|---|
| ex01 · 기본 호출 | 모델의 추론을 켜 둔 채 `AI>`에 본문을 출력한다. 본문이 비면 안내를 표시한다. |
| ex02 · 완성 응답 관찰 | 한 번의 `invoke()`가 끝나면 모델이 보낸 `reasoning_content` 원문을 `추론>`에 표시하고 글자 수·종료 사유와 `AI>` 본문을 차례로 출력한다. |
| ex03 · 생성 중 복구 | `추론>`에는 받은 원문을 조각마다 즉시 출력한다. `AI>` 본문은 터미널에서 한 글자씩 표시한다. 이어쓰기용 추론은 해당 요청에만 쓰고 대화 이력에는 사용자 질문과 최종 답을 남긴다. |

이 복습 자료를 고치면 세 예제에 같은 질문을 입력해 출력 순서를 확인한다. 교육 흐름, 실행 동작, 설치·실행 재현성은 독립 검토자 세 명이 각각 10점 만점으로 평가한다. 세 점수가 모두 9점을 넘을 때까지 지적 사항을 수정하고 다시 검증한다.

## 고친 뒤 같이 맞출 곳

| 바꾼 것 | 같이 고칠 곳 |
|---|---|
| 예제 코드, 실행 명령, 입력 방식 | 주차 `README.md`, `examples/README.md`, `examples/periodN/README.md`, `lab.md`, `walkthrough.md`의 코드·명령 인용, `slides.md`·`slides_en.md`. 10주차는 학생용 ZIP에 들어가는 `distribution/README.md`의 명령·파일 표와 `distribution/build.py`가 묶는 파일 목록도 맞춘다 |
| `slides.md` 내용 | `slides_en.md`를 같은 장 수로 맞춘다. 비공개 대본의 구간 제목·분 범위도 바뀐다 |
| 슬라이드 장 수 | `scripts/render-site.mjs`의 `EXPECTED_SLIDES`, `scripts/check-site.mjs`의 `EXPECTED_SLIDES`와 `EXPECTED["open-source-ai"].slides`, `site/catalog.json` 과목 `summary` |
| 덱 추가·삭제·이름 변경 | `site/catalog.json`의 chapters와 `formerIds`, 두 스크립트의 `EXPECTED_DECKS`와 과목 `decks` |
| 시뮬레이터 실행 명령 | 10주차 7개 파일(README, `distribution/README.md`, `examples/README.md`, lab, walkthrough, slides 한영), 11주차 4개 파일(README, `examples/README.md`, lab, walkthrough), 12주차 `examples/period1/README.md`, 13주차 walkthrough. `git grep -n "uv run wleno" -- open_source_ai`로 찾는다 |
| `tools/wleno/control/`의 함수·검증·평가·학습, `tools.json`, `control_cases.json` | 10~13주차 문서와 `src/shared`, `materials_plan.md` 10절, `weeks/README.md` 기본값 표, `ta_setup_guide.md` 10~13주차 표 |
| `tools/wleno`의 명령·응답·포트 | Android 11~15주차(`android_programming/iot_sim/lab.md`, `tools/wleno/android/`)도 같은 시뮬레이터를 쓴다. 혼자 바꾸지 않고 Android 담당 작업과 맞춘다 |
| 생성 모델 기본값 | 기본값이 둘로 갈려 있다. 4~7·9~11·14주차와 특강 `chatbot_rag_finetune`의 `rag_bot`은 `qwen3.5:2b`, 1~3주차와 8주차 `period3/config.py`·두 `broken_project/report.py`·두 `make_broken_repo.ps1`은 초판 흐름의 `qwen3:8b`다(8주차 README·lab·slides는 `qwen3.5:2b`). 바꿀 때 같이 볼 곳: 각 주차 예제 상수, 5·6·9주차 `src/shared`와 8주차의 `OLLAMA_MODEL` 기본값, 4주차 `examples/period3/Modelfile`, 14주차 `examples/tests/test_evaluation.py`의 모델 이름 단언, `tools/wleno/control/models.py` 기본 인수, `weeks/README.md` 기본값 표, `ta_setup_guide.md`, 특강 `oss_communities`의 2교시(실습지·덱·`ex03` 안내·기록 양식). 찾기: `git grep -n --untracked -e "qwen3.5:2b" -e "qwen3:8b" -- open_source_ai ':!open_source_ai/specials/project_delivery'` |
| 12주차 학습 데이터·저장 이름 | 13주차 `src/shared`의 `MODELS_DIR`와 모델 파일 이름, `ta_setup_guide.md` 10~13주차 표 |
| 챗봇 과제 평가 규칙 | 정본은 14주차 `evaluation_spec.md`다. `examples/src/shared/evaluation.py`, `examples/tests/test_evaluation.py`, `report_template.md`, 15주차 `assignment_rubric.md`·`presentation_rubric.md` |
| 14주차 `student_bot`의 응답 계약·시스템 지시·요청 방식 | 특강 `chatbot_rag_finetune/examples/src/rag_bot`(같은 계약과 시스템 지시의 사본, 검색만 다르다), 특강 `examples/tests/test_rag_examples.py`. 특강 `chatbot_finetune/examples/src/student_bot`(같은 계약·시스템 지시·검색·요청 값의 사본. `MODEL` 기본값과 `messages()`·`postprocess()`로 나눈 것만 다르다), 그 특강의 `examples/tests/test_harness.py` |
| 14주차 `examples/src/shared`의 `__init__.py`·`evaluation.py`·`worker.py`, `data/README.md`·`corpus.json`·`public_questions.json`·`public_answers.json` | 특강 `chatbot_finetune/examples/src/shared`의 같은 파일(내용이 같은 사본). 원본을 고친 작업에서 다시 복사하고 그 특강의 `examples/tests/test_official_copy.py`로 대조한다. `botkit`이 부르는 이름(`evaluate`, `validate_dataset`, `normalize`, `shared.worker.main`, `chat`)과 특강 문서의 문서 수(5개)·준비 120초·문항당 30초, `examples/data/README.md`의 '참고 자료가 바뀔 때' 표도 맞춘다 |
| 특강 `chatbot_finetune`의 하네스 이름(`MODEL`·`TOP_K`·`SYSTEM_PROMPT`, `retrieve()`·`messages()`·`postprocess()`·`answer()`) | `botkit/worker.py`(`MODEL`을 바꿔 끼운다), `botkit/commands.py`(`chat`이 `MODEL`을 run 이름으로 바꿔 끼우고, `verify`가 `MODEL`의 이름으로 잰다), `botkit/harness.py`(`MODEL` 줄을 글자로 읽는다), `botkit/data.py`의 `sft_rows`, 그 특강 `examples/tests/`의 `test_harness.py`와 `test_evaluation.py`(가짜 하네스), 특강 `README.md`·`lab.md`·`slides.md`·`slides_en.md`, `examples/README.md` |
| 특강 `chatbot_finetune`의 명령(`prepare`·`check`·`train`·`compare`·`chat`·`verify`)과 위치 인수(`train`의 메모, `compare`·`chat`의 run 번호, `chat`의 모델 이름), `botkit`의 출력 문구(`[1/4]`~`[4/4]`·`[1/6]`~`[6/6]` 단계 줄, 검사 줄, 바뀐 문항 줄, 실험 표, 비교 표, `verify`의 대조 줄과 '제출할 값', 멈출 때의 안내 문장), run 기록의 형식(`botkit/runs.py`의 `run_readme` 모델 카드, `result.json` 키, `runs/README.md`의 열), `compare`가 쓰는 `outputs/compare/` 비교 파일 | 특강 `README.md`, `examples/README.md`(명령 표, `train`의 단계와 출력, run 기록, 막히는 곳 표), `examples/submission.md`, `examples/data/README.md`, `lab.md`, `slides.md`·`slides_en.md`, 그 특강의 `examples/tests/` |
| 특강 `chatbot_finetune`의 학습 값(`botkit/training.py`의 기본 모델 revision, 변환기 commit, 대상 층·누적, `DEFAULT_SETTINGS`와 과제 틀 루트 `training.toml`의 기본값·주석)과 lock의 버전 | 과제 틀 `examples/README.md`의 '학습 설정' 표와 'train의 단계와 출력'의 기준 PC 시간, 특강 `README.md`의 '7주차와 다른 학습 값'·'기준 PC 실측'(기준 PC에서 다시 잰다), `slides.md`·`slides_en.md` |
| 14주차 `assignment_brief.md`의 과제 틀 규칙(고치는 곳 표, 학습 문항 규칙), 14주차 `report_template.md`의 절과 'run별 실험' 표 | 과제 틀 `examples/README.md`의 '고치는 곳', `examples/data/README.md`, 특강 `README.md` '과제와의 관계'(보고서 표에 옮겨 적는 법), 15주차 `assignment_rubric.md`(항목이 보고서 절과 맞물린다), 과제 틀 `examples/README.md` 'run 기록'의 보고서 절 표와 `examples/evaluation.md`의 '보고서 평가' 표, 14주차 `README.md`·`lab.md`·슬라이드, `materials_plan.md`의 대학 소개 챗봇 절, `weeks/README.md`의 '챗봇 과제는 과제 틀로 한다', `botkit/runs.py`의 실험 표 열 |
| 14주차 `assignment_brief.md`의 제출물·AI 질의응답 평가 절차(모델은 Hugging Face·Ollama, 과제 틀로 만든 저장소는 GitHub) | 14주차 `report_template.md` 머리말, 특강 `chatbot_finetune`의 `examples/submission.md`(제출 안내, 2026-12-04 기준 PC 실측)·`examples/evaluation.md`(평가 방법. `evaluation_spec.md`의 문항 점수·시간 제한도 따른다)·`botkit/runs.py`의 `run_readme`(run마다 쓰는 모델 카드)·`botkit/commands.py`의 `verify`('제출할 값')·`examples/README.md` '제출', 특강 `README.md` '과제 틀의 배포'·'과제와의 관계', `lab.md`의 '제출할 run 고르기' 절, `slides.md`·`slides_en.md`의 verify 장과 마지막 장, `ta_setup_guide.md`의 특강 준비 단락, 15주차 `presentation_rubric.md`, 비공개 저장소의 15주차 `grading_procedure.md` |
| 특강 `chatbot_finetune`의 예시 문항(`examples/data/`) | `examples/data/README.md`의 문항 수·문항 id·'참고 자료가 바뀔 때' 표, 특강 문서의 '40문항·학습 예시 39건·`train-25` 제외', 특강 `README.md` '기준 PC 실측'과 과제 틀 `examples/README.md` 'train의 단계와 출력'의 문항 수, `examples/tests/test_data.py`의 `ShippedDataTests`(예시 문항이 경고 없이 검사를 통과하고 문서 5개를 모두 다룬다), 기존 특강 `chatbot_rag_finetune/examples/src/lab_shared/data`(같은 문항이고 검증 문항의 id만 `mine`→`valid`로 다르다) |
| 14주차 `assignment_brief.md`의 '제출물'·'공개 자료와 비공개 평가' 절 제목, `evaluation_spec.md`의 '사실과 출처 점수' 절 제목, 특강 `chatbot_finetune`의 `README.md`('7주차와 다른 학습 값')·`lab.md` 절 제목 | 과제 틀 문서(`examples/README.md`, `examples/evaluation.md`, `examples/data/README.md`, `examples/submission.md`)의 교재 저장소 절대 링크. 링크 검사가 http 링크를 보지 않으므로 `git grep -n "github.com/gbox3d/teaching_repo" -- open_source_ai/specials/chatbot_finetune/examples`로 찾는다 |
| 특강 `chatbot_finetune`의 `examples/`(과제 틀) | 템플릿 저장소 `gbox3d/wku-chatbot-template`. `examples/`에서 `git ls-files --cached --others --exclude-standard`로 뽑은 같은 파일을 올린다 |
| 14주차 `shared/worker.py`의 워커 통신 규칙 | 특강 `examples/src/lab_shared/worker.py`(같은 규칙을 따르고 실행할 봇 이름을 받는다), 특강 `examples/tests/test_lab_shared.py` |
| 14주차 `shared/evaluation.py`의 시간 제한·함수, `shared/data`(참고 자료 `corpus.json`, 공개 20문항) | 특강 `ex04`~`ex07`과 `examples/tests/`, `lab_shared/data/README.md`, 특강 `walkthrough.md`·`lab.md`·`slides.md`·`slides_en.md`·`period2` 안내의 문서 수(5개)·`n/16`·준비 질문 120초·3–6분 예시 |
| 특강 `rag_bot`의 상수 이름(`MODEL`·`TOP_K`·`MIN_SCORE` 등)과 요청 값(`"think": False`, `"num_predict": 512`), `answer()`·`rank()`·`retrieve()`·`messages()`, `SYSTEM_PROMPT` | 특강 `examples/debugging.md`의 버그 심기 표, `ex05_search`·`ex06_make_sft`, 특강 `walkthrough.md`·`lab.md`·`slides.md`·`slides_en.md`, `period2`~`period4` 안내 |
| 특강 `ex04`·`ex07`의 상수(`BOT`, `QUESTION_SET`, `RESPONSE_WIDTH`, `SHOW_PROMPT` 등)와 출력 형식(실패 종류 표, [1]~[6] 구역) | 특강 `period1`·`period4` 안내, `examples/debugging.md`, `lab.md`·`slides.md`·`slides_en.md`의 1·4교시, `tests/test_ex04_my_eval.py`·`test_ex07_inspect.py` |
| 특강 `finetune/src`의 상수(`STEPS`, `MAX_LENGTH`, `DTYPE` 등)와 명령 | 특강 `walkthrough.md`의 '7주차와 다른 값' 표, `period3` 안내, `slides.md`·`slides_en.md` |
| 특강 `oss_communities`의 명령(`ex01`~`ex06`)·입력 프롬프트·출력 표지, 연습 저장소 이름(`osa-community-student01`), 기록 양식 파일 이름 | 특강 `README.md`, `lab.md`, `community_map.md`, `slides.md`·`slides_en.md`, `examples/README.md`·`period1`~`period3` 안내, 기록 양식 세 개(`*_template.md`), `examples/tests/test_examples.py` |

사이트 빌드는 슬라이드의 상대 `.md` 링크를 GitHub 주소로 바꾸기만 하고 대상이 있는지 보지 않는다. README·lab·walkthrough의 링크는 자동 검사가 없다. 바꾼 링크는 대상 파일과 앵커를 직접 확인한다.

## 검증 명령

모두 저장소 루트에서 실행한다. WlEno 시뮬레이터와 제어 API의 단위 시험은 한 번에 실행한다.

```powershell
# 1. Python 문법(모델·네트워크 불필요). 캐시를 저장소 밖에 써서 __pycache__/를 남기지 않는다
$env:PYTHONPYCACHEPREFIX = "$env:TEMP\pycache-check"
python -m compileall -q -x '[\\/](\.venv|llama\.cpp)[\\/]' open_source_ai tools/wleno

# 2. 단위 시험(Ollama·Needle·시뮬레이터 불필요)
python -B -m unittest discover -s tools/wleno/tests
uv run --frozen --directory open_source_ai/weeks/week14_chatbot_project/examples python -B -m unittest discover -s tests
uv run --frozen --directory open_source_ai/specials/chatbot_rag_finetune/examples python -B -m unittest discover -s tests
uv run --frozen --directory open_source_ai/specials/chatbot_finetune/examples python -B -m unittest discover -s tests
uv run --frozen --directory open_source_ai/specials/oss_communities/examples python -B -m unittest discover -s tests

# 3. 사이트(Node.js 24 이상). 슬라이드·catalog를 바꿨을 때
npm run build
npm test
```

| 명령 | 통과 기준(2026-11-18 값) |
|---|---|
| `compileall` | 종료 코드 0 |
| WlEno 시험 | 시뮬레이터와 제어 API 모두 OK(당시 각각 35개와 15개) |
| 14주차 채점 도구 시험 | 28개 OK(2026-11-19 평가셋 v1.1 뒤) |
| 특강 `chatbot_rag_finetune` 시험 | 89개 OK(2026-11-24) |
| 특강 `chatbot_finetune` 시험 | 117개 OK, 건너뜀 0개(2026-12-05 검토 반영 뒤). `examples/`만 옮긴 곳(템플릿 저장소)에서는 14주차 원본과 대조하는 3개를 건너뛰고 OK다. torch가 든 가상 환경이 필요하다(처음 실행하면 약 4.3GB를 받는다) |
| 특강 `oss_communities` 시험 | 30개 OK(2026-12-09). 네트워크·Ollama·하위 프로세스는 `unittest.mock`으로 대신한다 |
| `npm run build` | 이 과목의 덱·장 수가 `scripts/check-site.mjs`의 `EXPECTED["open-source-ai"]`와 맞고 영문판도 같은 수여야 한다. `영문판 장수가 한국어판과 다릅니다` 경고가 이 과목에 없어야 한다(경고만 내고 빌드는 계속된다) |
| `npm test` | 사이트 검사, 슬라이드 맞춤 시험, 실습 시험 모두 통과 |

`uv run`은 해당 폴더에 `.venv/`를 만들며 이 폴더는 Git에서 제외된다. 여러 작업이 동시에 `npm run build`를 돌리면 `dist/`가 충돌하므로 한 번에 하나만 실행한다.

시뮬레이터 연동은 손으로 확인한다. 10주차 `examples/`에서 `uv sync --locked`를 실행한다. 터미널 A에서 `uv run wleno --bind 127.0.0.1 --no-window`를 켜고, 같은 폴더의 터미널 B에서 `uv run ex01`에 `on 0`, `pwm 1 128`, `sensor`, `/bye`를 입력한 다음 HTTP 8080의 `GET /state`와 대조한다. Ollama는 필요 없다. 2026-11-18에는 제어 API의 `Board`를 직접 연결해 재연결 뒤 LED 유지와 번호 4 거부를 확인했다.

다음 확인은 무거워서 기본 검증에 넣지 않는다(2026-11-18 검증에서도 실행하지 않았다). 바꾼 범위에 해당하면 실행하고, 못 하면 보고에 미검증으로 적는다.

- 10주차 Ollama `qwen3.5:2b` 툴 호출(`uv run ex02`, `ex03`)
- 11~13주차 `cactus-compute==4.2.0`·Needle 가중치 설치와 추론, 12주차 `uv run ex02` 학습(Mac M1 Max CPU에서 약 339.4초 기록), 13주차 Streamlit 앱(8501)
- 7주차 PyTorch 학습·병합과 GGUF 변환
- 특강 `chatbot_finetune`의 `uv run prepare`·`check`·`train`·`compare`·`chat`·`verify`(2026-12-04에 기준 PC Windows 11·RTX 5060 8GB·Ollama 0.40.21에서 끝까지 확인. `verify`는 `ollama cp`로 `/`가 든 이름을 만들어 확인했다. `botkit/training.py`·`evaluation.py`·`runs.py`·하네스를 고치면 다시 돌린다. 확인 뒤 등록한 `wku-run-NN` 모델, `examples/outputs/`의 run 폴더, `examples/runs/`를 지운다)
- `ruff check --select E9,F63,F7,F82`(8주차 `broken_project` 두 폴더 제외)

## 하지 말 것

- 강의 대본, 실습 해답, 비공개 평가 문항과 정답을 공개 저장소에 넣지 않는다.
- `lab.md`에 실측 결과를 정답처럼 적지 않는다. 측정하지 않은 실행 시간·VRAM·tokens/s를 사실로 쓰지 않는다. 확인한 수치는 장비·버전·설정과 함께 쓰고 다른 환경의 결과로 넓히지 않는다(12주차 339.4초는 실습실 Windows·GPU 검증을 대신하지 않는다).
- 다른 과목 표현("1일차", "90분", "30분 설명")을 옮겨 오지 않는다. 이 과목은 "교시"와 20·30·10분이다.
- 초안의 `materials/` 챕터 구조를 되살리지 않는다.
- 모델 태그가 같은 빌드를 계속 가리킨다고 가정하지 않는다. 2026-09-03에 `qwen3:4b`가 생각 전용 빌드를 가리켜 `"think": false`가 무시된 일이 있었다. 생각 모드, 도구 호출, 컨텍스트 길이 같은 태그 의존 동작은 `ollama show`나 레지스트리 digest로 확인한다.
- 버전에 따라 바뀌는 CLI 명령 이름을 본문에 고정하지 않는다. Python API로 쓰거나 `--help`로 확인하게 한다.
- 10~13주차 문서에 연결·해제가 LED를 초기화한다는 옛 시뮬레이터 동작을 다시 쓰지 않는다. 시뮬레이터의 `ok` 응답만으로 제어 성공을 판정하지 않는다.
- 10주차 2교시에 `.http`(REST Client) 실습, 도구 호출을 대신 실행하는 로컬 서버(`ex02 --serve`), 도구의 `port` 인자, `.env` 포트 설정을 다시 넣지 않는다(2026-12-03 사용자 지시로 커밋 `72e7b03`을 되돌리고 `ollama.http`를 삭제). 도구 호출은 모델이 제안하고 프로그램이 실행한다. REST Client는 응답 값을 붙여 넣기만 하므로 `turn_on`·`turn_off`라는 이름을 켜기·끄기 실행으로 바꾸지 못한다. 제안과 실행은 `uv run ex02`의 `tool_calls:`·`응답:`·`LED:` 출력으로 확인하고, 실행은 `wleno.control`의 `Board.execute()`에 맡긴다.
- 이전 10~13주차 원고(`specials/project_delivery/`)의 설정 방식과 제출 조건을 새 정규 과제에 적용하지 않는다.
- 기말 성적을 성능 80%·보고서 20% 같은 통합 비율로 바꾸지 않는다.
- 성적 표기에 「레포트 점수」를 쓰지 않고, 챗봇 채점을 「최종평가」·「최종 평가」로 부르지 않는다("AI 질의응답 평가"로 쓴다). 챗봇을 15주차 수업 중에(또는 "다음 주에", "Week 15에") 평가한다고 쓰지 않는다. 챗봇은 제출 마감 뒤에 잰다. 「기말과제」는 20점 개발 보고서에만 쓰고 과제 전체는 「챗봇 과제」로 쓴다. 고친 뒤 `git grep -n -e "레포트" -e "최종평가" -e "최종 평가" -e "기말과제" -- open_source_ai`로 남은 줄을 읽는다. 허용 예외는 이 줄, 과제 틀 `src/student_bot/__init__.py` 4행 주석의 '최종 평가 절차'와 그 주석을 받는 14주차 `assignment_brief.md` 'AI 질의응답 평가 절차' 절의 첫 줄, 과제 틀 `src/botkit/runs.py`의 모델 카드 문장과 `LICENSE`의 「기말과제」(이미 배포한 템플릿 저장소와 같아야 한다), `_forAI/`다.
- 공용 교재에 학교명·분반·학수번호·실제 날짜·LMS 이름을 넣지 않는다. 루브릭은 100점 상대 배점으로 쓰고, 성적 비율과 실제 배점은 써도 된다(2026-12-04 이교수님이 금지 규정을 삭제함). 시험은 다른 과목과 같이 오픈북이고 AI 도구를 쓸 수 있다(루트 지침). 14·15주차의 원광대학교 소개 챗봇과 이 챗봇을 다루는 특강 `chatbot_rag_finetune`·`chatbot_finetune`은 사용자 지시에 따른 예외다. 예외는 과제 대상의 이름까지이고 분반·마감·LMS 이름은 이 특강들에도 쓰지 않는다.
- 특강 `chatbot_finetune`의 `examples/src/shared`(14주차 사본)를 직접 고치지 않는다. 14주차 원본을 고치고 다시 복사한다.
- 특강 `chatbot_finetune`에서 채점하는 프로세스(`botkit.evaluation`과 그것을 부르는 쪽)가 `student_bot`을 import하게 만들지 않는다. 정답을 든 프로세스에서 학생 코드가 실행된다. 하네스는 워커(`botkit.worker`)와 학습 예시 만들기(`sft_rows`)에서만 실행한다.
- 챗봇 과제를 과하게 해석하지 않는다(2026-12-05 이교수님 지시). 공개 20문항은 기준 확인용이고 최종 평가는 비공개 문항으로 한다고 학생에게 공지했다("바보가 아닌 이상 이건 기준용이라는 것을 알겠죠"). 학생이 public에 맞추거나 학습 설정을 바꾸는 것을 막는 강제 장치, 검출 장치, 경고 문구를 도구와 문서에 더하지 않는다. 학생의 선택은 run 기록에 남기고 결과는 평가가 매긴다("퍼블릭에 맞췄다면 그건 감점을 당해도 싸죠"). 이교수님이 정한 과제 규칙에 '학생이 악용할 수 있다'는 이유로 반론하거나 같은 제안을 되풀이하지 않는다. 이 지시는 에이전트가 에폭을 바꾼 학생을 잡을 sha256 기록을 제안하고, `compare`를 public만 보이게 하면 학생이 public에 맞출 수 있다고 반론한 뒤에 나왔다.
- 특강 `chatbot_finetune`의 공개 문서에 측정 점수, 실패한 문항 id, 교수자의 채점 실행 절차를 적지 않는다. 제출 방식은 14주차 과제 안내와 같게 쓴다. 학습한 모델의 이름은 run 번호에서 만들고(`wku-run-NN`), 학생이 적는 모델 이름은 하네스의 `MODEL` 한 줄(제출할 이름)뿐이다. 모델 이름을 고르는 상수를 다른 파일에 다시 두지 않는다.
- 전역 `pip install`과 수업 시간 중 모델 다운로드를 안내하지 않는다.
- `.env`, 토큰, 학습 산출물(`models/`, `adapters/`, `outputs/`), 7주차 GGUF 변환 때 주차 폴더 아래에 clone하는 `tools/llama.cpp/`를 커밋하지 않는다.
- 8주차 `examples/mock_exam/broken_project`와 `examples/period1/broken_project`의 `pyproject.toml`은 모의 실기용으로 일부러 깨뜨린 파일이다. 고치지 않는다.
- 슬라이드 장 수를 바꾼 뒤 사이트 상수를 그대로 두지 않는다. 빌드가 실패한다.
- 사용자 동의 없이 커밋하거나 `_forAI/` 문서를 고치지 않는다.

## 완료 기준과 보고

다음을 모두 만족하면 완료다.

- 위 표에서 같이 고칠 곳을 모두 맞췄다.
- 바꾼 범위에 해당하는 검증 명령이 통과했다. 실행하지 못한 확인은 이유와 함께 미검증으로 남겼다.
- `slides.md`와 `slides_en.md`의 장 수가 같고 사이트 상수가 빌드 결과와 맞는다.
- 비밀정보, 실측 정답, 학교 운영 정보, 이 PC의 절대 경로가 공개 문서에 없다.
- `git status`에 의도한 파일만 바뀌어 있다.

보고는 한국어로 다음 순서로 쓴다.

1. 바꾼 수업 단위: 주차·교시별로 무엇을 왜 바꿨는지
2. 실행한 검증 명령과 결과(통과 개수, 빌드 출력의 덱·장 수)
3. 실행하지 않은 확인과 그 이유
4. 비공개 짝 저장소에 반영할 것(대본 구간, 해답, 실측값)
5. 발견했지만 고치지 않은 문제
6. 커밋 여부

## 비공개 짝 저장소와의 경계

`univ_scoring_works/teaching_materials_private/`에는 같은 주차 폴더 이름으로 강의 대본(`lecture_script.md`)과 실습 해답(`lab_solution.md`)이 있다. 8주차 실기평가 패킷, 15주차 기말고사 문제은행 정본·출제본, 챕터 퀴즈 은행도 그쪽에 둔다. 챗봇 과제의 비공개 40문항·정답과 실제 마감·분반·학생 자료는 학교 비공개 자료에 있다.

- 공개 문서는 이 자료를 "강의자 별도 관리(비공개)"로만 가리키고 내용을 옮겨 오지 않는다.
- 공개 15주차 자료에는 서술형 문항(문제와 써야 할 것 ①②③), 배점, 시간표, 규칙까지만 둔다. 채점 요소(정답)와 반별 출제 문항(어느 반에 어느 문항)은 비공개다.
- 대본의 구간 제목과 분 범위는 공개 `slides.md`와 같아야 한다. 슬라이드 구간을 바꾸면 보고의 4번에 적는다.
- 공개 `lab.md`의 정답과 실측 기록은 비공개 해답에 둔다.
- 비공개 저장소는 사용자가 요청할 때만 고친다.
