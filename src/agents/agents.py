from langchain_google_genai import GoogleGenerativeAI
from dotenv import load_dotenv
from src.tools.tools import web_search, scrape_data
from langchain.agents import create_agent
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

load_dotenv()

# INITIALIZATION MODEL
llm = GoogleGenerativeAI(
  model = "gpt-4o-mini",
  temperature = 0.1
)

#Agent 1: web Search Agent
def build_search_agent():
  return create_agent(
    model=llm,
    tools=[web_search]

  )

#Agent 1: web Search Agent
def build_search_agent():
  return create_agent(
    model=llm,
    tools=[web_search]

  )

#Agent 2: Reader Agent
def build_reader_agent():
  return create_agent(
    model = llm,
    tools=[scrape_data]
  )




