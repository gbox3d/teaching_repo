# 챗봇 과제 — 원광대학교 소개 챗봇과 개발 보고서

## 평가 항목

| 성적 항목 | 배점 | 평가할 것 |
|---|---:|---|
| 과제 발표 | 10점 | 제출한 챗봇의 AI 질의응답 점수. 비공개 평가셋 성능 지표가 S/100이면 `10 × S / 100` |
| 기말과제 | 20점 | 학습 문항을 만들고 바꾼 이유, run별 실험 과정과 결과를 정리한 개발 보고서. 100점 기준을 20점으로 환산한다 |

기말고사는 이 과제와 별개 시험이다.
과제 발표 점수는 학생이 발표하지 않고 챗봇의 AI 질의응답 점수로 매긴다. 발표 말솜씨, 발표 시간, 슬라이드 꾸밈은 점수 항목에서 제외한다.
실행 확인이나 질문 응답이 있더라도 별도 발표 점수를 더하지 않는다.
마감·개인 또는 팀 제출 방식은 해당 강좌 공지를 따른다.

## 만들 프로그램

원광대학교를 소개하는 질문에 공통 참고 자료를 근거로 답하는 챗봇을 만든다.
자료에 없으면 답을 지어내지 않고 답변 불가로 처리한다.

과제는 모두 같은 [과제 틀](https://github.com/gbox3d/wku-chatbot-template)로 한다. 과제 틀은 필수다.
과제 틀 저장소에서 Use this template → Create a new repository로 자기 저장소를 만들고,
[과제 틀 안내](../../specials/chatbot_finetune/examples/README.md#설치와-준비)대로 설치와 준비(`uv run prepare`)를 한다.
쓰는 법은 [특강](../../specials/chatbot_finetune/README.md) 한 강의에서 익힌다.
특강을 실습실 PC의 과제 틀 폴더에서 했다면 그 폴더의 `data/`와 `runs/`를 자기 저장소를 clone한 폴더로 옮겨 이어 간다([제출 안내](../../specials/chatbot_finetune/examples/submission.md#5-저장소를-github에-올리기)). 저장소는 하나만 만들어 그 저장소로 낸다.

과제 틀의 기본 모델(`Qwen/Qwen2.5-0.5B-Instruct`), 하네스(검색·시스템 지시·후처리), 채점 도구는 모두에게 같다.
학생이 바꾸는 것은 학습 데이터이고, 필요하면 학습 설정(`training.toml`의 에폭·학습률·rank·학습 길이 한도)도 바꾼다.
쓴 학습 설정은 run 기록에 남는다. 학습 문항을 고치고 `uv run train "무엇을 바꿨는지"`로 학습·평가하면
run 하나가 기록된다. run을 견주고 문항을 다시 고치기를 되풀이해 점수를 올린다.

| 고치는 곳 | 고치는 때 |
|---|---|
| `data/train_questions.json`, `data/train_answers.json`(학습 문항) | run마다 |
| `data/valid_questions.json`, `data/valid_answers.json`(검증 문항) | 선택 |
| `training.toml`(학습 설정) | 선택. 문항과 다른 run에서 바꾼다 |
| `src/student_bot/__init__.py`의 `MODEL` 한 줄 | 제출할 때 한 번 |

그 밖의 파일은 고치지 않는다. `runs/`의 기록은 지우거나 고치지 않는다. `runs/`는 저장소에 커밋하지 않고(과제 틀의 `.gitignore`가 막는다) 보고서에 정리해 낸다.
챗봇은 `uv run chat`으로 터미널에서 대화하고, 평가 도구는 화면을 조작하지 않고 `student_bot.answer(question)`을 호출한다.
고른 run의 모델은 교수자가 Hugging Face나 Ollama에서 내려받을 수 있게 올리고,
과제 틀로 만든 자기 저장소는 GitHub로 낸다.

## 공개 자료와 비공개 평가

14주차와 특강에서 다음을 제공한다.

- 기준일을 붙인 [공통 참고 자료](examples/src/shared/data/corpus.json)와 [출처 안내](examples/src/shared/data/README.md)
- [공개 질문 20문항](examples/src/shared/data/public_questions.json)과 [정답·허용 표현](examples/src/shared/data/public_answers.json)
- [평가 도구 소스](examples/src/shared/evaluation.py)와 [규격·산식](evaluation_spec.md)
- [과제 틀](https://github.com/gbox3d/wku-chatbot-template): 학습·평가·기록 명령, 하네스, 예시 학습 문항과 검증 문항, 위 자료와 평가 도구의 사본
- [보고서 양식](report_template.md)

과제 틀의 `train`은 run마다 검증 문항과 공개 20문항으로 잰다.
공개 점수는 개발용이다. 과제 발표 점수는 마감 뒤 같은 규격의 비공개 문제로 잰다.
비공개 문제도 공개된 참고 자료·질문 유형·시간 제한 안에서 출제한다.
공개 연습은 20문항(사실 12, 복합 4, 답변 불가 4), 비공개 시험은 40문항(사실 24, 복합 8, 답변 불가 8)이다.
복합 문항은 두세 문서의 사실을 한 번에 묻는다. 답변 불가 문항에는 익숙한 주제에서 자료에 없는 세부 정보를 묻는 질문도 있다.

학습 문항은 공통 참고 자료의 사실로 만든다. 문항 형식과 작성 규칙은 [학습 문항과 검증 문항](../../specials/chatbot_finetune/examples/data/README.md)에 있다.
평가 문항(검증 문항, 공개 20문항)을 학습 문항에 넣지 않는다. 학습한 질문으로 다시 재면 점수가 올라도 처음 보는 질문에 답하는 힘은 알 수 없다.
공개 문항의 실패 사례를 보고 같은 사실을 다른 문장으로 묻는 학습 문항을 더하는 것은 허용한다.
채점 도구·정답·공개 문항 파일을 바꾸어 점수를 높이지 않는다.

## 제출물

1. 저장소: 과제 틀로 만든 GitHub 저장소 URL과 제출 commit ID. 그 commit에 고친 학습 문항과 내려받을 이름으로 바꾼 `MODEL` 줄이 있어야 한다. 저장소를 공개로 둘지, 교수자를 협업자로 초대할지는 강좌 공지를 따른다.
2. 모델: 낸 run의 GGUF를 내려받을 이름과 대조 값. 내려받을 이름(Hugging Face면 `hf.co/<사용자>/<저장소>`, Ollama(ollama.com)면 `<사용자>/<모델 이름>`)과 GGUF 파일의 sha256을 적는다. 두 값은 `uv run verify`의 '제출할 값'에서 옮기고, Hugging Face에 올렸으면 저장소의 revision(최근 commit)도 적는다. Ollama의 ID는 올리고 받으면 바뀌므로 대조 값으로 쓰지 않는다. Hugging Face 저장소는 공개로 두고 GGUF 파일을 하나만 둔다(비공개 저장소는 Ollama로 받을 수 없다). 올리는 순서는 [제출 안내](../../specials/chatbot_finetune/examples/submission.md)에 있다.
3. 개발 보고서: [양식](report_template.md)에 따라 학습 문항을 만든 방법과 이유, 과제 틀의 처리 흐름, run별 실험, 실패 사례, 낸 run과 재현, 출처와 AI 도구 사용 내역을 작성한다.
4. 공개 평가 결과: `runs/`의 기록(실험 표 `runs/README.md`, run마다의 모델 카드 `README.md`와 전체 결과 `result.json`)을 정리해 보고서에 싣는다. 보고서의 수치는 이 기록에서 옮긴다.

한 번의 실행 화면만으로 개발 내용을 설명한 것으로 보지 않는다.
별도 발표 영상, GitHub Release, CI 구성, PR 개수는 이번 과제의 필수 제출물이 아니다.

## AI 질의응답 평가 절차

과제 틀 하네스(`src/student_bot/__init__.py`) 주석의 '최종 평가 절차'는 이 절을 가리킨다.

AI 질의응답 평가는 제출 마감 뒤 교수자가 한다. 제출 마감의 commit과 모델을 고정한다.
교수자는 제출한 이름으로 모델을 내려받아 대조 값을 확인하고, 제출 commit을 받아 과제 틀과 같은 환경(`uv sync --locked`)에서 준비한다.
대조 값이 제출 때와 다르면 그 모델로 채점하지 않고 따로 확인한다.
제출 commit의 `src/`, `pyproject.toml`, `uv.lock`이 과제 틀과 다르면(`MODEL` 줄 제외) 그 제출도 따로 확인한다.
모델 로딩과 준비 요청 뒤, 질문만 프로그램에 전달하고 답을 받아 교수자 측에서 채점한다.
정답·문항 유형·문항 ID를 챗봇의 입력에 넣지 않는다.
실패·시간 초과 문항을 빼고 평균 내지 않는다.

비공개 성능 지표가 S/100이면 과제 발표 점수는 `10 × S / 100`점이다.
기말과제 20점은 [보고서 평가 기준](../week15_final_evaluation/assignment_rubric.md)의 100점을 20점으로 환산한다.
이 성능 지표를 일반 실습과제의 5·6·7점 기준에 임의로 적용하지 않는다.

마감과 평가 PC 사양은 강좌 공지에서 확정한다. 모델은 과제 틀의 기본 모델로 정해져 있고 외부 API는 쓰지 않는다.
과제 틀은 로컬 Ollama를 사용하며 유료 API 키가 필요 없다. 학습의 기준은 NVIDIA GPU, VRAM 8GB이고, GPU가 없으면 같은 명령이 CPU에서 훨씬 느리게 돈다.
교수자 환경 문제는 학생 프로그램의 실패와 구분해 기록하고 같은 조건으로 재평가한다.
