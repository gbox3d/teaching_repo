"""문항별 판정에서 전체 비율과 모델 요청 시간을 집계한다."""

from math import ceil
from statistics import mean, median


def summarize(rows):
    no_call_rows = [row for row in rows if row["no_call"]]
    times = sorted(row["latency"] for row in rows if row["latency"] is not None)
    languages = sorted({row["language"] for row in rows})
    return {
        "count": len(rows),
        "function_accuracy": mean(row["function_ok"] for row in rows),
        "call_accuracy": mean(row["exact"] for row in rows),
        "success_rate": mean(row["success"] for row in rows),
        "false_call_rate": mean(row["false_call"] for row in no_call_rows) if no_call_rows else None,
        "latency_count": len(times),
        "median_seconds": median(times) if times else None,
        "p95_seconds": times[ceil(0.95 * len(times)) - 1] if times else None,
        "error_count": sum(row["error"] is not None for row in rows),
        "by_language": {
            lang: mean(row["success"] for row in rows if row["language"] == lang)
            for lang in languages
        },
    }


def print_summary(summary):
    print(f"\n평가 요약 ({summary['count']}문항, 오류 {summary['error_count']}건)")
    print(f"  함수 선택 정확도 {summary['function_accuracy']:.1%} / "
          f"전체 호출 완전 일치율 {summary['call_accuracy']:.1%} / 제어 성공률 {summary['success_rate']:.1%}")
    if summary["false_call_rate"] is not None:
        print(f"  무호출 문항 오호출률 {summary['false_call_rate']:.1%}")
    for lang, rate in summary["by_language"].items():
        print(f"  {lang} 문항 제어 성공률 {rate:.1%}")
    if summary["latency_count"]:
        print(f"  모델 요청 시간({summary['latency_count']}건) 중앙값 {summary['median_seconds']:.3f}초 / "
              f"p95 {summary['p95_seconds']:.3f}초")
    else:
        print("  모델 요청 시간 미측정")
