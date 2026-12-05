# 기말과제 — 원광대 소개 챗봇

원광대 소개 자료를 바탕으로 질문에 답하고 근거를 제시하며, 자료로 답할 수 없는 질문을 구분하는 챗봇을 개발한다. 14주차에 규칙·공개 평가셋·공개 도구를 안내하고, 15주차에 비공개 최종평가와 개발 레포트 평가를 진행한다.

## 과제 정본

과제 범위·허용 자료와 도구·제출물·제출 방법은 [14주차 과제 안내](../week14_chatbot_project/assignment_brief.md)를 따른다. 이 문서는 15주차에서 정본과 평가 문서를 연결하는 안내다.

| 내용 | 확인할 문서 |
|---|---|
| 과제 요구사항과 최종 제출 | [과제 안내](../week14_chatbot_project/assignment_brief.md) |
| 평가 함수·평가셋 구성·산식·허용 별칭·환경 | [평가 명세](../week14_chatbot_project/evaluation_spec.md) |
| 개발 내용과 실험 결과 작성 | [개발 레포트 양식](../week14_chatbot_project/report_template.md) |
| 과제 틀의 설치·준비와 학습·평가 명령 | [과제 틀 안내](../../specials/chatbot_finetune/examples/README.md) |
| 모델 올리기·`verify`·저장소 제출 순서 | [제출 안내](../../specials/chatbot_finetune/examples/submission.md) |

## 두 평가 축과 기존 배점

| 기존 항목 | 대체·유지하는 평가 내용 | 기준 |
|---|---|---|
| 발표 | AI 성능 평가로 대체 | [AI 성능 루브릭](presentation_rubric.md), 0~100 지표 |
| 레포트 | 개발 내용을 정리한 레포트를 별도로 평가 | [개발 레포트 루브릭](assignment_rubric.md), 0~100 지표 |

학교의 기존 발표·레포트 비율은 그대로 유지한다. 두 지표는 학교가 정한 각 항목의 배점에 따라 각각 환산한다. 성능 측정과 레포트의 학습 과정 평가는 구분하고, 최종 성적은 공통 채점 원칙에 따라 제출 근거를 검토한 뒤 확정한다.

## 준비에서 최종평가까지

1. 14주차에 공개한 자료와 평가 규칙을 읽는다. [과제 틀](https://github.com/gbox3d/wku-chatbot-template)에서 Use this template → Create a new repository로 자기 저장소를 만들고 `uv sync --locked`와 `uv run prepare`로 준비한다. `prepare`는 학습 전 모델의 기준 기록 `runs/run-00`을 만든다.
2. 학습 문항을 고치고 `uv run check`로 검사한 뒤 `uv run train "무엇을 바꿨는지"`로 run을 만든다. `uv run compare`로 run을 견주며 이를 되풀이하고, run마다 바꾼 학습 문항과 결과, 실패와 다음에 바꾼 것을 레포트에 기록한다.
3. 고른 run의 모델을 Hugging Face나 Ollama에 올리고, 하네스의 `MODEL`을 내려받을 이름으로 바꿔 `uv run verify`로 확인한다. 이 상태로 저장소를 push하고, 과제 정본이 정한 방법과 마감에 저장소 URL과 commit ID, 모델 이름과 GGUF sha256, 개발 레포트를 제출한다.
4. 15주차에 평가자가 확정 제출본을 같은 환경·같은 규격의 비공개 문항으로 평가한다. 공개 점수는 개선용이며 최종 성능 점수와 혼합하지 않는다.
5. 평가자는 개발 레포트를 별도로 읽고 성능 결과와 함께 학교 배점에 맞춰 검토한다.

이전 오픈소스 릴리스 패키지의 필수 목록은 이번 과제에 적용하지 않는다. 릴리스 태그, 정해진 발표 시간, 말솜씨, 발표 영상, CI 통과, commit·Issue·PR 개수는 필수 조건이나 채점 항목이 아니다. 프로그램과 개발 레포트의 구체적인 제출 항목은 위 과제 정본에만 둔다.
