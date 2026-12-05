[문제은행 목록](../README.md) · [15주차 안내](../../README.md)

# w14_score_targets — 공개 평가 산식으로 목표 점수가 나오는 응답 만들기

출처: [14주차 실습](../../../week14_chatbot_project/lab.md#2교시--공개-평가-실행) · 권장 8분 · 영역 D 학습 데이터·제어 평가·챗봇 채점

14주차 2교시에는 공개 평가 규격의 산식으로 문항 점수가 어떻게 나오는지 확인했다. 이 문제는 거꾸로 간다. 값 표에 응답 넷의 문항과 목표 점수가 있다. 14주 채점 함수로 채점했을 때 그 점수가 나오는 응답을 직접 쓴다. 모델과 Ollama는 쓰지 않는다.

## 시작 파일

| 파일 | 지금 상태 |
|---|---|
| `data/targets.json` | 응답 1~4의 번호(`no`), 문항 id, 목표 점수다. 고치지 않는다 |
| `data/responses.json` | 응답 1~4의 틀이다. `response`가 `{"answers": [], "sources": [], "abstain": null}`로 비어 있다 |
| `src/w14_targets/__init__.py` | 완성본이다. 응답 넷을 14주 `shared.evaluation.score_response`와 공개 정답으로 채점해 응답마다 score·목표·status·answer_f1·source_f1과 맞음·다름을 출력한다. 고치지 않는다 |
| `src/shared/` | 14주 예제 그대로다. 질문은 `data/public_questions.json`, 정답은 `data/public_answers.json`, 자료는 `data/corpus.json`에 있다. 고치지 않는다 |
| `src/student_bot/`, `src/ex01_chat/`, `src/ex02_evaluate/`, `src/ex03_improve/` | 14주 예제 그대로다. 이 문제에서는 쓰지 않는다 |

## 할 일

`data/responses.json`의 `response` 넷만 쓴다.

1. 응답마다 그 문항의 질문과 공개 정답(`src/shared/data/public_answers.json`의 `expected`·`fact_sources`)을 읽는다.
2. 14주 평가 규격(`evaluation_spec.md`)의 「사실과 출처 점수」대로 목표 점수가 나오는 응답을 만든다. 문항 점수는 `80 × 사실 F1 + 20 × 출처 F1`이고, 맞힌 사실이 없으면 두 F1 모두 0이다. 답할 수 없는 문항은 보류(`abstain`이 `true`이고 두 목록이 빔)하면 100점, 그 밖에는 0점이다.
3. 응답 형식은 14주 규격 그대로다. 키는 `answers`·`sources`·`abstain` 셋이고 `abstain`은 `true`나 `false`다. 형식이 틀리면 status가 `invalid_response`이고 0점이다.
4. `no`·`id`와 응답 순서는 바꾸지 않는다.
5. `w14_score_targets/`에서 `uv run exam`을 실행한다. 응답 넷이 모두 `맞음`이면 그 출력을 `evidence/run.txt`에 붙인다.

## 확인할 것

- [ ] 응답 1(`public-13`)의 점수가 `66.67`이고 status가 `ok`다.
- [ ] 응답 2(`public-13`)의 점수가 `53.33`이고 status가 `ok`다.
- [ ] 응답 3(`public-13`)의 점수가 `63.33`이고 status가 `ok`다.
- [ ] 응답 4(`public-17`)의 점수가 `100.00`이고 status가 `ok`다.
- [ ] `uv run exam`이 `목표와 같은 응답: 4/4` 줄을 출력하고, 응답 넷의 `score=… 목표=… status=ok` 줄과 그 줄이 `evidence/run.txt`에 있다.

## 힌트

- 같은 목표 점수가 나오는 응답이 여럿일 수 있다. 어느 것이든 된다.
- 사실 F1은 `2 × 맞힌 사실 묶음 수 / (낸 고유 답 수 + 전체 사실 묶음 수)`, 출처 F1은 `2 × 인용한 문서 중 맞힌 사실을 뒷받침하는 문서 수 / (인용한 문서 수 + 문항에 필요한 문서 수)`다.

## 이 문제의 값

| 값 | 이 문제에서 |
|---|---|
| 응답 1: 문항 · 목표 점수 | `public-13` · `66.67` |
| 응답 2: 문항 · 목표 점수 | `public-13` · `53.33` |
| 응답 3: 문항 · 목표 점수 | `public-13` · `63.33` |
| 응답 4: 문항 · 목표 점수 | `public-17` · `100.00` |

시험에서는 같은 문제를 이 표의 값만 바꿔서 낸다. 표에는 숫자·이름과 함께 경계·순서·계산식 같은 규칙 칸이 있고 이 칸도 바뀐다. 문장 구조·할 일·확인하는 방법은 그대로다.

## 받기와 실행

- 교재 저장소를 `git pull`로 최신본으로 받은 뒤 이 폴더를 통째로(이 `README.md` 포함) 자기 연습 저장소에 복사한다(예: `osa-week15/practice/w14_score_targets/`).
- 복사한 폴더 안에서 환경을 만들고 실행한다. 명령: `uv sync --locked` 다음 `uv run exam`
- `NOTES.md`의 세 칸(바꾼 곳, 확인한 방법과 결과, 못 끝냈다면 증상·관찰·시도)을 채운다. 시험에서도 슬롯마다 같은 칸을 쓴다.
- 해답은 공개하지 않는다. 위 "확인할 것"이 모두 맞으면 된 것이다.
