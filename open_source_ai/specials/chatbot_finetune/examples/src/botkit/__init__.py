"""기말 챗봇 키트의 라이브러리. 학생은 data/의 문항과 예제의 상수를 고치고, 반복되는 절차는 여기에 둔다.

- botkit.data: 문항 세트 읽기, 검사, 학습 예시 만들기
- botkit.training: 수업 전 준비(prepare), 학습 → 병합 → GGUF 변환 → Ollama 등록(train)
- botkit.evaluation: 14주차 채점기로 모델을 재고 비교(evaluate_model, compare)
- botkit.harness: 하네스 파일을 실행하지 않고 MODEL 이름과 sha256을 읽는다
- botkit.ollama: 등록된 모델·올라간 모델 조회, 모델 내리기
- botkit.worker: 채점기가 띄우는 워커. 하네스의 MODEL만 바꿔 끼운다
"""
