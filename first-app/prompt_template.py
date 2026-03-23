from langchain_ollama import ChatOllama
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv

load_dotenv()

# prompt = f"""You are a movie expert. Suggest one {industry} movie from the {genre} genre.Also tell me {no_of_point} resons why I should watch this."""

template = PromptTemplate(template="""You are a movie expert. Suggest one {industry} movie from the {genre} genre.Also tell me {no_of_point} resons why I should watch this.""", input_variables=[
                          "industry", "genre", "no_of_point"], validate_template=True)


model = ChatOllama(
    model="gpt-oss:120b-cloud",
    base_url="https://ollama.com"
)

chain = template | model | StrOutputParser()  # LCEL

print(chain.invoke(
    {'industry': 'Bollywood', 'genre': 'Comedy', 'no_of_point': '5'}))
