"""자료 폴더의 모든 글을 조각으로 나눠 저장하고, 출처를 붙여 답한다."""

from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.vectorstores import InMemoryVectorStore
from langchain_text_splitters import RecursiveCharacterTextSplitter

from shared import DATA_DIR, create_embeddings, create_model

# 값은 문제의 값 표에서 옮겨 적는다
CHUNK_SIZE = None
CHUNK_OVERLAP = None
TOP_K = None
RULES = "자료에서 질문의 답을 찾아 한국어로 짧게 답한다. 자료에 답이 없을 때만 \"자료에 없습니다.\"라고 답한다."


def build_store(embeddings):
    """자료 폴더(DATA_DIR)의 .md 파일을 조각으로 나눠 출처를 붙여 저장한다.

    embeddings: 벡터 저장소에 넘길 임베딩 객체.
    돌려주는 값: (store, counts)
      store  — 조각을 넣은 InMemoryVectorStore. 조각마다 metadata 의 "source" 에 출처 글자를 넣는다.
      counts — 파일 이름(예: "myths.md")을 키로, 그 파일에서 저장한 조각 수를 값으로 하는 dict.
    """
    return None, {}


def main():
    store, counts = build_store(create_embeddings())
    for name, count in counts.items():
        print(f"{name}: 조각 {count}개")
    prompt = ChatPromptTemplate.from_messages([
        ("system", RULES),
        ("human", "자료:\n{context}\n\n질문: {question}"),
    ])
    chain = prompt | create_model() | StrOutputParser()
    print("자료 폴더의 글에 대해 물어보세요. 종료: /bye")
    while True:
        question = input("나> ").strip()
        if question == "/bye":
            break
        if not question:
            continue
        hits = store.similarity_search_with_score(question, k=TOP_K)
        context = "\n\n".join(doc.page_content for doc, _ in hits)
        print("AI>", chain.invoke({"context": context, "question": question}))
        for doc, score in hits:
            print(f"[출처] {doc.metadata['source']} {score:.3f}")
