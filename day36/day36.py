from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv

load_dotenv()

model = ChatOpenAI(
    model="openai/gpt-oss-120b",
    base_url="https://api.groq.com/openai/v1"
)

prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a professional Python trainer.answer in less than 25 words"),
    ("user", "Explain {topic} with a simple example.")
])

parser = StrOutputParser()

chain = prompt | model | parser

# response = chain.invoke(
#     {
#         "topic":"python loops"
#     }
# )
# responses = chain.batch([
#     {"topic": "Python loops"},
#     {"topic": "Python functions"},
#     {"topic": "Python classes"}
# ])


# for response in responses:
#     print(response)

# for chunk in chain.stream({
#     "topic": "Python loops"
# }):
#     print(chunk,end="",flush=True)
    # print(chunk.content, end="", flush=True)

response = model.invoke("What is Python?")

print(type(response))
print(response.content)


# StrOutputParser
# Python stringstr


# JsonOutputParser
# Parsed JSONdict, list, etc.


# PydanticOutputParser
# Validated objectBaseModel