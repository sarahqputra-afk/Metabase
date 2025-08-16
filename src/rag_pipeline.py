from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain.prompts import PromptTemplate
from langchain_community.llms import HuggingFaceHub
from langchain.chains import RetrievalQA
from config import config


def create_rag_chain():
    """
    Creates the RAG chain for question answering.
    """
    # Initialize embeddings
    embeddings = HuggingFaceEmbeddings(
        model_name=config.EMBEDDING_MODEL_NAME,
        model_kwargs={'device': 'cpu'}
    )

    # Load the vector store
    vector_store = Chroma(
        persist_directory=config.VECTOR_STORE_PATH,
        embedding_function=embeddings
    )

    # Initialize the retriever
    retriever = vector_store.as_retriever()

    # Initialize the LLM from Hugging Face Hub
    llm = HuggingFaceHub(
        repo_id=config.REPO_ID,
        model_kwargs={"temperature": 0.1, "max_length": 512},
        huggingfacehub_api_token=config.HUGGINGFACE_API_TOKEN
    )

    # Create a prompt template
    prompt_template = """
    Use the following pieces of context to answer the question at the end.
    If you don't know the answer, just say that you don't know, don't try to make up an answer.
    Answer strictly from the provided context.

    {context}

    Question: {question}
    Answer:
    """
    PROMPT = PromptTemplate(
        template=prompt_template, input_variables=["context", "question"]
    )

    # Create the RAG chain
    rag_chain = RetrievalQA.from_chain_type(
        llm=llm,
        chain_type="stuff",
        retriever=retriever,
        chain_type_kwargs={"prompt": PROMPT},
        return_source_documents=True
    )

    return rag_chain


if __name__ == "__main__":
    # For testing purposes
    rag_chain = create_rag_chain()
    question = "What are the key performance indicators for the hotel?"
    result = rag_chain({"query": question})
    print("Question:", question)
    print("Answer:", result["result"])
    print("Source documents:", result["source_documents"])
