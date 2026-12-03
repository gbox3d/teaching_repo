"""같은 보드 상태에서 정답 호출, 모델의 제안, 실행 결과를 비교한다."""

import json
from time import perf_counter

from wleno.control import DATA_DIR, Board, validate_calls
from wleno.control.evaluation import INITIAL_LEDS, expected_leds

from shared import WLENO_HTTP_URL, WLENO_TCP_PORT, predict

from .report import print_summary, summarize


def run_case(board, case):
    question = case["query"]
    expected = case["calls"]
    target_leds = expected_leds(expected)
    print(f"\n[{case['id']}] {question}")
    print("  기대 호출:", json.dumps(expected, ensure_ascii=False))

    proposed = observed_leds = elapsed = error = None
    function_ok = exact = state_ok = False
    stage = "보드 초기화"
    try:
        for index, value in enumerate(INITIAL_LEDS):
            board.execute([{"name": "set_brightness", "arguments": {"index": index, "value": value}}])
        before = board.state()

        # 모델에는 질문만 전달한다. expected는 이 프로그램이 채점할 때 쓰는 기준이다.
        stage = "모델 요청"
        start = perf_counter()
        try:
            proposed = predict(question)
        finally:
            elapsed = perf_counter() - start

        stage = "호출 검증"
        validate_calls(proposed)
        function_ok = [call["name"] for call in proposed] == [call["name"] for call in expected]
        exact = proposed == expected  # 이름과 인자, 여러 호출의 순서까지 비교한다.

        stage = "보드 실행과 상태 조회"
        replies = board.execute(proposed)  # 빈 목록이면 보드에 명령을 보내지 않는다.
        observed_leds = board.state()["leds"]
        sensor_ok = True
        for call, reply in zip(proposed, replies, strict=True):
            if call["name"] == "read_environment":
                expected_sensor = [round(before["temperature"], 1), round(before["humidity"], 1)]
                observed_sensor = json.loads(reply["value"])
                print("  기대 온습도:", expected_sensor, "/ 관측 온습도:", observed_sensor)
                sensor_ok = sensor_ok and observed_sensor == expected_sensor
        state_ok = observed_leds == target_leds and sensor_ok
    except Exception as exc:
        error = f"{stage} 오류: {exc}"

    success = exact and state_ok and error is None
    print("  모델 제안:", "응답 없음" if proposed is None else json.dumps(proposed, ensure_ascii=False))
    print("  기대 LED:", target_leds, "/ 관측 LED:", "미측정" if observed_leds is None else observed_leds)
    print(f"  함수 선택: {function_ok} / 완전 일치: {exact} / 제어 성공: {success}")
    if elapsed is not None:
        print(f"  모델 요청 시간: {elapsed:.3f}초")
    if error is not None:
        print(" ", error)
    return {
        "language": case["language"], "function_ok": function_ok, "exact": exact,
        "state_ok": state_ok, "success": success, "error": error, "latency": elapsed,
        "no_call": expected == [], "false_call": expected == [] and bool(proposed),
    }


def main():
    source = DATA_DIR / "control_cases.json"
    cases = json.loads(source.read_text(encoding="utf-8"))
    print(f"평가 문항 {len(cases)}개: {source}")
    print(f"문항마다 LED를 {INITIAL_LEDS}로 맞춥니다. 기대 호출 []는 아무 도구도 실행하지 않는 것이 정답입니다.")
    if not cases:
        raise ValueError("평가 문항이 없습니다.")
    for case in cases:
        validate_calls(case["calls"])

    with Board(port=WLENO_TCP_PORT, http_url=WLENO_HTTP_URL) as board:
        # 예열은 모델에만 한 번 요청한다. 보드 실행과 점수 집계는 다음 반복문에서 시작한다.
        try:
            predict("Turn on LED 0")
        except Exception as exc:
            print(f"예열 요청 실패: {exc}")
        rows = []
        for case in cases:
            rows.append(run_case(board, case))
    print_summary(summarize(rows))
