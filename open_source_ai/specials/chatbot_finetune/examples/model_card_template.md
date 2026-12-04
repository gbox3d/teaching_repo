---
license: apache-2.0
language:
- ko
base_model: Qwen/Qwen2.5-0.5B-Instruct
pipeline_tag: text-generation
tags:
- gguf
- lora
---

# <모델 이름>

원광대학교 소개 질문에 공통 참고 자료를 근거로 짧은 JSON으로 답하도록 LoRA로 학습한 모델이다. 기말과제 챗봇의 하네스(<GitHub 저장소 주소>)와 함께 쓰며, 하네스가 질문과 검색한 참고 문서를 함께 보낸다.

## 내려받기

```text
ollama pull <내려받을 이름>
```

## 학습

| 항목 | 값 |
|---|---|
| 기본 모델 | `Qwen/Qwen2.5-0.5B-Instruct`, revision `7ae557604adf67be50417f59c2c2f167def9a775` |
| 방법 | LoRA(rank 16, 7개 선형층) 학습 뒤 기본 모델과 병합해 GGUF로 변환 |
| GGUF | `<파일 이름>`, <f16 또는 q8_0>, sha256 `<ex02의 GGUF sha256>` |
| 학습 예시 | <n>건(제외 <n>건) |
| 설정 | <n> epoch(<n> step), 학습률 <값> |
| 하네스 | `src/student_bot/__init__.py`, sha256 앞 12자리 `<ex02의 하네스 sha256>` |

## 학습 데이터

<학습 문항을 어떻게 모았는지 적는다. 몇 문항인지, 범주(fact·composite·unknown)별로 몇 개인지, 어느 참고 문서의 사실을 묻는지, 직접 썼는지 AI 도구로 만들어 고쳤는지.>

평가 문항(공개 20문항, 검증 문항)은 학습 문항에 넣지 않았다.

## 평가

<`uv run ex03`의 '비교 표'를 그대로 붙인다. 문항 세트, 실행 시각, Ollama 버전도 적는다.>

## 쓰는 법과 한계

- 하네스가 보내는 시스템 지시와 참고 문서가 있어야 응답 계약(`answers`, `sources`, `abstain` 세 키의 JSON)에 맞게 답한다. 일반 대화용 모델이 아니다.
- 참고 자료에 없는 사실은 답하지 않도록 학습했지만 틀릴 수 있다. <`ex03`의 실패 종류 표에서 많이 잃은 종류를 적는다.>
- 라이선스는 기본 모델 `Qwen/Qwen2.5-0.5B-Instruct`의 Apache-2.0을 따른다.
