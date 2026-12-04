"""data/의 학습 문항으로 LoRA를 학습하고 Ollama에 등록한다. 이름은 하네스(student_bot)의 MODEL이다.
train()이 학습 문항 검사 → 학습 예시 만들기 → LoRA 학습 → 병합 → GGUF 변환 → 등록을 차례로 실행한다."""

from botkit.harness import harness_model
from botkit.training import train

EPOCHS = 3  # 학습 예시 전체를 몇 번 볼지
LEARNING_RATE = 2e-4


def main() -> None:
    train(harness_model(), epochs=EPOCHS, learning_rate=LEARNING_RATE)
