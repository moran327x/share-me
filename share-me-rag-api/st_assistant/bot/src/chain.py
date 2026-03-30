from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser


def generate_answer(question: str, context_text: str) -> str:
    """Generate final answer using LLM with retrieved context."""
    system_template = (
        "You are an answer bot. Use the provided context to answer the question. "
        "If context does not contain an answer, respond 'I don't know'."
    )

    prompt = ChatPromptTemplate.from_messages(
        [
            ("system", system_template),
            ("human", "Context:\n{context_text}\n\nQuestion: {question}")
        ]
    )

    parser = StrOutputParser()

    llm = ChatOllama(model="llama3.2:latest", temperature=0.2, keep_alive=True)

    chain = prompt | llm | parser

    result = ""
    for token in chain.invoke({"context_text": context_text, "question": question}):
        result += token

    return result.strip()

