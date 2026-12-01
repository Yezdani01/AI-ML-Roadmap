# LangChain supports many types of sources.
# Loader  	        Purpose
# TextLoader	    Text files
# PyPDFLoader	    PDF documents
# CSVLoader	        CSV files
# WebBaseLoader	    Web pages
# DirectoryLoader	Multiple files in a directory
# Docx2txtLoader	Word documents
# JSONLoader	    JSON files
from langchain_community.document_loaders import PyPDFLoader

loader = PyPDFLoader("documents/python_notes.pdf")

documents = loader.load()

# print(documents)
# print(len(documents))
# print(documents[0])
# print(type(documents[0]))
# print(documents[0].page_content)
# print(documents[0].metadata)

# RecursiveCharacterTextSplitter
# LangChain provides several text splitters, but one of the most commonly used is RecursiveCharacterTextSplitter.

# ["\n\n", "\n", " ", ""]
# It tries paragraph boundaries first, then line boundaries, then spaces, and finally individual characters when necessary.

from langchain_text_splitters import RecursiveCharacterTextSplitter

text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=100
)

chunks = text_splitter.split_documents(documents)

# Method	        Input	            Output
# split_text()	    String	            List of strings
# split_documents()	List of Documents	List of Documents

# print(len(chunks))

# print(chunks[0].page_content)

# print(chunks[0].metadata)
from langchain_ollama import OllamaEmbeddings

embeddings = OllamaEmbeddings(
    model="bge-m3"
)
# They represent the semantic meaning of text numerically.

# vector = embeddings.embed_query(
#     "What is Python?"
# )

# print(len(vector))
# print(vector[:5])

# vectors = embeddings.embed_documents([
#     "Python is a programming language.",
#     "FastAPI is a Python web framework.",
#     "PostgreSQL is a relational database."
# ])

# print(len(vectors))
# print(len(vectors[0]))


# Vector database/store	        Common use
# Chroma	                    Local development and RAG applications
# FAISS	                        Efficient local vector similarity search
# Pinecone	                    Managed cloud vector database
# Qdrant	                    Self-hosted or managed vector database
# Weaviate	                    Vector search applications
# pgvector	                    Vector search inside PostgreSQL



from langchain_chroma import Chroma

# vector_store = Chroma.from_documents(
#     documents=chunks,
#     embedding=embeddings,
#     persist_directory="./chroma_db"
# )

# Also, avoid repeatedly calling from_documents() on the same data without managing document IDs, as this can create duplicate records.

vector_store = Chroma(
    persist_directory="./chroma_db",
    embedding_function=embeddings
)

query = "What are Python decorators?"

# results = vector_store.similarity_search(
#     query,
#     k = 3
# )

# print("Total documents:", len(documents))
# print("Total chunks:", len(chunks))
# print("Stored records:", vector_store._collection.count())
# print("Retrieved results:", len(results))

# for doc in results:
    
#     print(doc.page_content)
#     print(doc.metadata)


retriever = vector_store.as_retriever(
    search_type="similarity",
    search_kwargs={"k": 3}
)

# results = retriever.invoke(
#     "What are Python decorators?"
# )

# for doc in results:
#     print(doc.page_content)


from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv

load_dotenv()

model = ChatOpenAI(
    model="openai/gpt-oss-120b",
    base_url="https://api.groq.com/openai/v1"
)


prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """You are a helpful AI assistant.

        Answer the question using the provided context.
        If the answer is not available in the context,
        say that you do not have enough information.

        Context:
        {context}
        """
    ),
    (
        "user",
        "{question}"
    )
])


def format_docs(docs):
    return "\n\n".join(
        doc.page_content for doc in docs
    )


from langchain_core.runnables import RunnablePassthrough
runnable = {
        "context": retriever | format_docs,
        "question": RunnablePassthrough()
    }
chain = (
    runnable
    | prompt
    | model
    | StrOutputParser()
)


# response = chain.invoke("What is Python?")

# print(response)

while True:
    question = input("\nAsk a question: ")

    if question.lower().strip() in ["exit", "quit", "q"]:
        break

    if not question.strip():
        continue

    print("\nAI:", end = "")
    # response = chain.invoke(question)
    for chunk in chain.stream(question):
        print(chunk,end="",flush=True)

    # print("\nAI:", response)


