"""Hugging Face 저장소의 공개 정보를 토큰 없이 읽는다. 모델 파일은 받지 않는다."""

from huggingface_hub import HfApi
from huggingface_hub.errors import HFValidationError, RepositoryNotFoundError

SHOW_TAGS = 6  # 보여 줄 태그 수
GATES = {False: "없음", "auto": "자동 승인", "manual": "수동 승인"}

api = HfApi(token=False)  # 저장된 토큰을 읽지도 보내지도 않는다


def listed(value):
    """카드 값은 글자 하나일 때도, 목록일 때도 있다."""
    if not value:
        return "카드에 없음"
    return ", ".join(value) if isinstance(value, list) else str(value)


def counted(value):
    return f"{value:,}" if value is not None else "표시 없음"


def info_lines(info):
    card = info.card_data
    license_name = listed(card.license if card else None)
    if license_name == "other" and card.license_name:
        license_name = f"other ({card.license_name})"
    tags = info.tags or []
    more = f" 외 {len(tags) - SHOW_TAGS}개" if len(tags) > SHOW_TAGS else ""
    return [
        f"저장소: {info.id}",
        f"commit: {info.sha}",
        f"라이선스: {license_name}",
        f"게이트: {GATES.get(info.gated, info.gated or '표시 없음')}",
        f"원본 모델: {listed(card.base_model if card else None)}",
        f"작업: {info.pipeline_tag or '표시 없음'}",
        f"라이브러리: {info.library_name or '표시 없음'}",
        f"다운로드: {counted(info.downloads)} (최근 30일, 확인 시점 값)",
        f"좋아요: {counted(info.likes)} (확인 시점 값)",
        f"마지막 수정: {info.last_modified:%Y-%m-%d}" if info.last_modified else "마지막 수정: 표시 없음",
        f"태그: {', '.join(tags[:SHOW_TAGS]) or '표시 없음'}{more}",
    ]


def main():
    print("Hugging Face 저장소 이름을 입력하세요. 예: Qwen/Qwen3.5-2B  종료: /bye")
    while True:
        repo_id = input("저장소> ").strip()
        if repo_id == "/bye":
            break
        if not repo_id:
            continue
        try:
            info = api.model_info(repo_id)
        except RepositoryNotFoundError:
            print("저장소를 찾지 못했습니다. 없는 이름과 비공개 저장소는 같은 오류로 돌아와 둘을 구별할 수 없습니다. 철자부터 확인하세요.")
            continue
        except HFValidationError:
            print("저장소 이름 형식이 아닙니다. 조직/이름 형식으로 입력하세요.")
            continue
        except Exception as error:  # 망 연결 실패, 요청 한도 초과 같은 그 밖의 오류
            print("Hub에서 정보를 받지 못했습니다. 인터넷 연결을 확인하고 잠시 뒤 다시 시도하세요.")
            print("  오류:", type(error).__name__)
            continue
        for line in info_lines(info):
            print(line)
