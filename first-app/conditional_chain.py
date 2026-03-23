from langchain_ollama import ChatOllama
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import PydanticOutputParser
from pydantic import Field, BaseModel
from dotenv import load_dotenv
from typing import Literal

load_dotenv()

model = ChatOllama(
    model="gpt-oss:120b-cloud",
    base_url="https://ollama.com"
)


class Feedback(BaseModel):
    sentiment: Literal['Positive', 'Negative'] = Field(
        description="Sentiment of the feedback")


parser = PydanticOutputParser(pydantic_object=Feedback)

template = PromptTemplate(template="Analyze the sentiment of the feedback into negative or positive \n {feedback} \n {format_instrcutions}", input_variables=[
                          "feedback"], validate_template=True, partial_variables={"format_instructions": parser.get_format_instructions()})


chain = template | model | parser
