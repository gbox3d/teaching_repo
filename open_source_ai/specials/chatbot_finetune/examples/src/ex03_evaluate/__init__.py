"""같은 하네스에 모델만 바꿔 끼워 같은 문항으로 잰다. 채점은 14주차 채점기가 한다.
모델마다 문항별 결과와 실패 종류 표를, 끝에 비교 표와 기록할 값을 출력한다."""

from botkit.evaluation import compare
from botkit.harness import harness_model

COMPARE_WITH = ["wku-base"]  # 내 모델과 함께 잴 Ollama 모델. 이전에 학습한 이름을 더한다(예: "wku-lora-01").
QUESTION_SET = "valid"  # "valid"는 data/의 검증 문항, "public"은 14주차 공개 20문항


def main() -> None:
    compare([*COMPARE_WITH, harness_model()], QUESTION_SET)
