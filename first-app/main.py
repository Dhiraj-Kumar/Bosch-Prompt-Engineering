from langchain_ollama import ChatOllama
from dotenv import load_dotenv

load_dotenv()

model = ChatOllama(
    model="gpt-oss:120b-cloud",
    base_url="https://ollama.com"
)

# response = model.invoke("What is life?")
# print(response.content)

for chunk in model.stream("What is life?"):
    print(chunk.content, end="", flush=True)
