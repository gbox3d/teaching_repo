# 평가 방법

교수자가 챗봇 과제를 평가하는 방법이다. 규칙의 정본은 14주차 [과제 안내](https://github.com/gbox3d/teaching_repo/blob/main/open_source_ai/weeks/week14_chatbot_project/assignment_brief.md)와 [평가 명세](https://github.com/gbox3d/teaching_repo/blob/main/open_source_ai/weeks/week14_chatbot_project/evaluation_spec.md), 15주차 [보고서 평가 기준](https://github.com/gbox3d/teaching_repo/blob/main/open_source_ai/weeks/week15_final_evaluation/assignment_rubric.md)이고, 이 문서와 다르면 정본을 따른다.

## 성적 항목

| 성적 항목 | 배점 | 평가하는 것 |
|---|---:|---|
| 과제 발표 | 10점 | 제출한 챗봇의 AI 질의응답 점수. 비공개 평가 문항으로 잰 점수가 S/100이면 `10 × S / 100` |
| 기말과제 | 20점 | 개발 보고서. 보고서 평가 기준의 100점을 20점으로 환산한다 |

두 점수는 따로 매긴다. 과제 발표 점수는 학생이 발표하지 않고 챗봇의 AI 질의응답 점수로 매긴다.

## AI 질의응답 평가

마감 뒤 교수자가 제출한 모델과 commit으로 잰다. 문항은 공개하지 않은 40문항(사실 24, 복합 8, 답변 불가 8)이다. 공개 20문항과 같은 형식이고, 공개된 참고 자료·질문 유형·시간 제한 안에서 출제하며, 같은 채점 함수로 잰다. `train`이 run마다 내는 검증 문항(valid)과 공개 20문항(public)의 점수는 개발 중에 보는 참고값이고 성적에 들어가지 않는다.

교수자는 다음 순서로 잰다.

1. 제출한 이름으로 모델을 내려받아 GGUF sha256이 제출한 값과 같은지 본다. 다르면 그 모델로 채점하지 않고 따로 확인한다.
2. 제출 commit을 받아 `uv sync --locked`로 과제 틀과 같은 환경을 만든다. `src/`, `pyproject.toml`, `uv.lock`이 과제 틀과 다르면(`MODEL` 줄 제외) 따로 확인한다.
3. 채점 프로세스와 다른 워커 프로세스에서 하네스를 불러 `student_bot.answer(question)`에 질문 문자열만 보낸다. 정답·문항 유형·문항 id는 넘기지 않는다. 처음과 워커를 다시 띄울 때 준비 요청을 보내고(최대 120초, 점수와 응답 시간에서 뺀다), 본 문항은 문항마다 30초 안에 답해야 한다.
4. 문항 점수의 평균을 낸다. 형식 오류·실행 오류·시간 초과 문항도 0점으로 평균에 넣는다.

교수자 쪽 환경 문제는 학생 프로그램의 실패와 구분해 기록하고 같은 조건으로 다시 잰다. 평가 PC 사양은 강좌 공지에서 정한다.

문항 하나의 점수는 다음과 같다.

| 문항 | 점수 |
|---|---|
| 답할 수 있는 문항(fact, composite) | `80 × 사실 F1 + 20 × 출처 F1`. 맞힌 사실이 없거나 거절하면 0점 |
| 답변 불가 문항(unknown) | `abstain`이 `true`이고 `answers`·`sources`가 모두 비었으면 100점, 아니면 0점 |
| 형식 오류 | 응답이 `answers`, `sources`, `abstain` 세 키의 JSON이 아니면 0점 |

답은 정규화(Unicode NFKC, 대소문자 구분 없음, 양끝 공백과 끝 마침표 제거, 단어 사이 공백 무시) 뒤 정답이나 등록된 별칭과 정확히 같아야 맞는다. 사실 F1과 출처 F1의 산식과 예는 평가 명세의 [사실과 출처 점수](https://github.com/gbox3d/teaching_repo/blob/main/open_source_ai/weeks/week14_chatbot_project/evaluation_spec.md#사실과-출처-점수)에 있다.

과제 틀의 `train` 평가 단계와 `verify`도 같은 채점 함수(`src/shared/evaluation.py`)로 잰다. run 기록의 점수와 AI 질의응답 평가 점수는 계산 방식이 같고 문항만 다르다.

## 보고서 평가

[보고서 양식](https://github.com/gbox3d/teaching_repo/blob/main/open_source_ai/weeks/week14_chatbot_project/report_template.md)의 절을 다음 네 항목으로 본다.

| 항목 | 배점 | 주로 보는 절 |
|---|---:|---|
| 목적·설계 | 25 | 1. 만들고자 한 것, 2. 학습 문항을 만든 방법과 이유 |
| 구현 이해 | 25 | 3. 과제 틀의 처리 흐름 |
| 개선 실험 | 30 | 4. run별 실험, 5. 실패와 해결 과정 |
| 한계·재현·출처 | 20 | 6. 낸 run과 재현, 한계, 7. 출처와 사용 도구 |

`runs/`는 저장소에 올리지 않으므로, 보고서에 정리해 옮긴 실험 표와 실패 사례가 실험의 근거가 된다. 성능이 낮거나 점수가 오르지 않았다는 이유만으로 보고서 점수를 낮추지 않고, 글 길이·학습 문항 수·run 개수로 점수를 정하지 않는다. 항목별 기준은 [보고서 평가 기준](https://github.com/gbox3d/teaching_repo/blob/main/open_source_ai/weeks/week15_final_evaluation/assignment_rubric.md)에 있다.
