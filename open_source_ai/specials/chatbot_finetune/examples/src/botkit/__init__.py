"""기말 챗봇 과제 틀의 라이브러리. 학생은 data/의 문항을 고치고, 학습·평가·기록 절차는 여기에 둔다.

- botkit.commands: uv run으로 부르는 명령(prepare, check, train, compare, chat, verify)
- botkit.data: 문항 세트 읽기, 검사, 학습 예시 만들기
- botkit.training: 기본 모델 준비, 학습 → 병합 → GGUF 변환 → Ollama 등록, 학습 설정
- botkit.evaluation: 14주차 채점기로 모델을 재고 잃은 점수를 실패 종류로 나눈다
- botkit.runs: run 기록(runs/run-NN/)과 실험 표(runs/README.md), 두 run 비교
- botkit.harness: 하네스 파일을 실행하지 않고 MODEL 이름과 sha256을 읽는다
- botkit.ollama: 등록된 모델·올라간 모델·GGUF sha256 조회, 모델 내리기
- botkit.worker: 채점기가 띄우는 워커. 하네스의 MODEL만 바꿔 끼운다
"""
