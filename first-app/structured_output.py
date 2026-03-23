from langchain_ollama import ChatOllama
from pydantic import BaseModel, Field
from dotenv import load_dotenv

load_dotenv()

# Schema
class Country(BaseModel):
    name: str = Field("name of the country")
    capital: str = Field("capital of the country")


model = ChatOllama(
    model="gemini-3-flash-preview:cloud",
    base_url="https://ollama.com",
)

structured_model = model.with_structured_output(Country)

response = structured_model.invoke(
    "Tell me about Canada. Generate JSON response without any additional signs")

# country = Country.model_validate_json(response.content)
print(response)
