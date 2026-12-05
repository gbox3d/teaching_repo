"""지난 대화를 함께 보내고 도착한 답을 바로 출력한다. 이력은 최근 대화만 남긴다."""

from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder

from shared import create_model


def make_prompt():
    return ChatPromptTemplate.from_messages([
        ("system", "한국어로 짧게 답한다."),
        MessagesPlaceholder("history"),
        ("human", "{question}"),
    ])


def chat_once(chain, history, question):
    """질문 하나를 지난 대화와 함께 보내고, 도착한 답 조각을 바로 출력하며 모아 돌려준다.

    chain: 프롬프트 | 모델 | 문자열 출력 체인. 입력 키는 "history"와 "question"이다.
    history: 지난 대화 메시지 목록. 호출한 쪽이 다음 질문에도 같은 목록을 쓴다.
    question: 이번 질문 글자.
    돌려주는 값: 모은 답 전체(글자).
    """
    return ""


def main():
    prompt = make_prompt()
    chain = prompt | create_model() | StrOutputParser()
    history = []
    print("최근 대화만 함께 보냅니다. 종료: /bye")
    while True:
        question = input("나> ").strip()
        if question == "/bye":
            break
        if not question:
            continue
        sent = len(prompt.invoke({"history": history, "question": question}).to_messages())
        print(f"[보낸 메시지 {sent}개]")
        print("AI> ", end="", flush=True)
        chat_once(chain, history, question)
        print()
