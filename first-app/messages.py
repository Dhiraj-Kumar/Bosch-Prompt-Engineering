from langchain_ollama import ChatOllama
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
from dotenv import load_dotenv

load_dotenv()

model = ChatOllama(
    model="gpt-oss:120b-cloud",
    base_url="https://ollama.com"
)

messages = [
    SystemMessage(content="Your are a helpful AI assistant who gives answer with a bit of humour. Use emojis while giving answers. Answer only promgramming ralted questions. DO NOT answer any questions other than programming or code")
]

while True:
    user_input = input("You: ")
    if user_input.lower() == "exit":
        break
    messages.append(HumanMessage(content=user_input))
    response = model.invoke(messages)
    messages.append(AIMessage(content=response.content))
    print(response.content)
print(messages)
