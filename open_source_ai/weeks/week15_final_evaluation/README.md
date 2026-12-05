# 15주차 — 기말고사 문제은행

## 이번 주 질문

> 1~14주에 실습한 일을 처음 보는 값으로 혼자 다시 해낼 수 있는가?

1~14주 실습을 주차마다 한 문항으로 정리한 문제은행(13문항)으로 연습하고, 3교시 기말고사에서 같은 문제를 값만 바꿔 개인 시험으로 푼다. 문항마다 "이 문제의 값" 표가 있고, 표에는 숫자·이름과 함께 경계 포함 여부·순서·계산식·묶는 단위 같은 규칙 칸이 있다. 시험에서는 이 규칙 칸도 바뀐다. 문장 구조·할 일·확인하는 방법은 그대로다. 8주차는 시험 주라 문항이 없다.

챗봇 과제는 이 시험과 따로 평가한다. 과제 발표 10점(챗봇 AI 질의응답)은 제출 마감 뒤 교수자가 마감 때의 commit과 모델로 재고, 기말과제 20점(개발 보고서)도 따로 매긴다. 15주차 수업에서는 챗봇을 평가하지 않는다. 평가 기준은 끝의 「챗봇 과제 평가 문서」에 있다.

## 학습 목표

1. 문항의 시작 파일·할 일·확인할 것·값 표를 읽고 고칠 곳 하나를 찾는다.
2. 값 표의 숫자와 규칙 칸을 코드·데이터로 옮기고, 확인할 것을 한 줄씩 맞춘다.
3. 모델이 쓴 글자가 아니라 보낸 요청·실행 결과·상태로 구현을 확인한다.
4. 바꾼 곳과 확인한 방법을 슬롯마다 `NOTES.md`에 자기 말로 적는다.
5. 시작 commit·끝 commit·push 한 번으로 공개 저장소에 제출하고, 새로 받은 commit에서 다시 실행되는지 본다.

## 수업 흐름

| 교시 | 설명·시연 20분 | 실습 30분 | 남길 것 |
|---|---|---|---|
| 1교시 · 연습 1 | 기말고사 구조, 시험 규칙, 문항 폴더 읽는 법, 판정 방식 | 필수 `w11_needle_result_labels`, 은행에서 자유 선택 한 문항 | 확인할 것 대조, 막힌 곳의 `NOTES.md` |
| 2교시 · 연습 2 | 시험 날 순서, 문제지와 슬롯 표, 장애, 제출 세 가지 | 공개 저장소 `osa-week15` 만들기, `practice/<id>/` 풀기, push | 저장소 주소, commit ID, Commits 탭 캡처 |
| 3교시 · 기말고사 | 설명 없이 시험 50분 | (시험에 포함) | 슬롯 넷의 코드·증거·`NOTES.md`, 끝 commit |

1·2교시는 설명·시연 20분, 실습 30분, 휴식 10분이다. 3교시는 시험 50분과 휴식 10분이다. 교시가 이틀에 나뉠 수 있으며 순서는 바꾸지 않는다. 연습 블록은 점수가 없다. 시간표 세부는 [실습지](lab.md)를 따른다.

## 준비

- 1~14주 실습에 쓴 환경: Git(2.23 이상), uv, uv가 관리하는 Python 3.12, Ollama, VS Code, PowerShell.
- 미리 받아 둘 모델: `qwen3.5:2b`, `bge-m3`, CPU 대체용 `qwen3:0.6b`. 수업 중에는 모델을 받지 않는다.
- 문항 하나가 uv 프로젝트 하나다(`w02_merge_conflict_mix`만 PowerShell·Git 스크립트 문항이라 uv를 쓰지 않는다). 연습할 문항 폴더마다 `uv sync --locked`를 한 번 돌려 uv 캐시를 채운다. 시험 슬롯은 은행 문항과 같은 lock을 쓰므로 시험 때 `--offline`으로 설치된다. 실습실 PC는 조교가 미리 채워 둔다.
- GitHub 계정. 2교시에 공개 저장소 `osa-week15`를 만든다. 시험 때는 로그인 없이 clone하고, 끝 push 때 Git Credential Manager 창에서 한 번 로그인한다.
- 시험 PC에서 인터넷 검색과 AI 도구가 열리는지 확인한다.

## 시험 규칙

시험은 오픈북이다. 교재·본인 파일·인터넷 검색·AI 도구를 모두 쓸 수 있고, 다른 사람과 대화하거나 화면·파일을 주고받는 것만 금지한다.

- 영역마다 한 문항이 나오고 어느 문항인지는 알리지 않는다. 은행 13문항을 모두 연습한다.
- 시험 문항은 은행 문항과 문장 구조·할 일·확인 방법이 같고 "이 문제의 값" 표(규칙 칸 포함)만 다르다. 은행 값으로 쓴 답은 바뀐 규칙 칸에서 틀린다.
- 질문은 문장의 뜻·파일 위치·제출·장애만 받는다. 구현 힌트는 주지 않는다.
- 한 슬롯에서 5분 넘게 막히면 그 슬롯의 `NOTES.md`에 증상·관찰·시도를 적고 다음 슬롯으로 간다. 슬롯은 서로 독립이라 순서를 바꿔 풀어도 된다.
- 시험 중에는 push하지 않는다. 44분 뒤 끝 commit을 만든 다음 한 번 push한다.

## 범위와 문제은행

| 영역(슬롯) | 범위 | 은행 문항 |
|---|---|---|
| A 개발 환경·Git·재현 | 1~3주 | [`w01_sysinfo_warnings`](examples/w01_sysinfo_warnings/) · [`w02_merge_conflict_mix`](examples/w02_merge_conflict_mix/) · [`w03_config_numeric_key`](examples/w03_config_numeric_key/) |
| B 로컬 LLM·LangChain·RAG·LoRA | 4~7주 | [`w04_tool_register`](examples/w04_tool_register/) · [`w05_history_window`](examples/w05_history_window/) · [`w06_chunk_sources`](examples/w06_chunk_sources/) · [`w07_adapter_inspect`](examples/w07_adapter_inspect/) |
| C 앱·시뮬레이터·툴 호출 | 9~11주 | [`w09_chat_history_window`](examples/w09_chat_history_window/) · [`w10_multi_led_command`](examples/w10_multi_led_command/) · [`w11_needle_result_labels`](examples/w11_needle_result_labels/) |
| D 학습 데이터·제어 평가·챗봇 채점 | 12~14주 | [`w12_fix_train_rows`](examples/w12_fix_train_rows/) · [`w13_classify_eval`](examples/w13_classify_eval/) · [`w14_score_targets`](examples/w14_score_targets/) |

[문제은행 목록](examples/README.md)에 문항마다 제목·출처 주·권장 분이 있다. 문항 폴더의 `README.md`가 문제 문장이고, 같은 폴더의 나머지 파일이 시작 파일이다. 해답은 공개하지 않는다. 문항의 "확인할 것"이 모두 맞으면 된 것이다.

## 채점

| 영역(슬롯) | 구현 | 설명(`NOTES.md`) | 재현 | 합 |
|---|---:|---:|---:|---:|
| A (a) | 20 | 2.5 | 2.5 | 25 |
| B (b) | 20 | 2.5 | 2.5 | 25 |
| C (c) | 20 | 2.5 | 2.5 | 25 |
| D (d) | 20 | 2.5 | 2.5 | 25 |
| 합계 | 80 | 10 | 10 | 100 |

100점 상대 배점이며 실제 배점은 강좌 공지를 따른다. 구현은 확인할 것 줄 단위로 부분 점수를 준다. 모델이 쓴 답의 글자는 채점하지 않는다. 채점자는 마감 전 commit을 새로 받아 슬롯마다 실행해 본다. 구술은 없고 설명은 `NOTES.md`로 본다. 자세한 기준은 [채점 기준](rubric.md)에 있다.

## 제출 — 세 가지

1. 저장소 주소 `https://github.com/<아이디>/osa-week15`
2. 마감 전 마지막 commit ID(`git rev-parse HEAD`의 출력)
3. GitHub Commits 탭에서 그 commit이 보이는 캡처 한 장

강좌 제출 칸에 낸다. 마감 전 마지막 commit이 제출본이고 마감 뒤 commit은 채점하지 않는다. 성적 확인이 끝날 때까지 저장소를 지우거나 비공개로 바꾸지 않는다.

## 수업 자료

- [문제은행 13문항](examples/README.md) · [실습지](lab.md) · [채점 기준](rubric.md)
- [슬라이드](slides.md) · [영문 슬라이드](slides_en.md)
- 강의 대본·해설·시험지: 강의자 별도 관리(비공개)

폴더 이름 `week15_final_evaluation`은 이미 공지한 링크를 살리려고 그대로 둔다.

## 완료 기준

- [ ] 1교시에 `w11_needle_result_labels`와 자유 선택 한 문항의 확인할 것을 맞춰 봤다.
- [ ] 2교시에 공개 저장소 `osa-week15`를 만들고 `practice/<id>/`를 push했다.
- [ ] 시험에서 받은 `exam/`이 저장소 맨 위에 있고 시작 commit과 끝 commit이 있다.
- [ ] 슬롯마다 고친 파일·증거 파일·`NOTES.md`가 끝 commit에 있다.
- [ ] 저장소 주소·commit ID·Commits 탭 캡처를 제출했다.
- [ ] `.venv/`·`outputs/`·`.env`·토큰을 commit하지 않았다.

## 챗봇 과제 평가 문서

챗봇 과제(챗봇과 개발 보고서)는 기말고사와 따로 평가한다. AI 질의응답 평가는 제출 마감 뒤 교수자가 마감 때의 commit과 모델로 한다.

- [과제 발표 평가 기준 — 챗봇 AI 질의응답(10점)](presentation_rubric.md)
- [기말과제 평가 기준 — 개발 보고서(100점을 20점으로 환산)](assignment_rubric.md)
- 과제 규칙과 제출 방법: [14주차 과제 안내](../week14_chatbot_project/assignment_brief.md)
