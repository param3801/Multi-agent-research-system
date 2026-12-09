from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_groq import ChatGroq
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
import os
from src.tools.tools import web_search, scrape_data
from langchain.agents import create_agent
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

from langchain_openrouter import ChatOpenRouter
from langchain_mistralai import ChatMistralAI





load_dotenv()
# GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
# print(GOOGLE_API_KEY)
MISTRAL_API_KEY  = os.getenv("MISTRAL_API_KEY ")
print(MISTRAL_API_KEY )

# INITIALIZATION MODEL

llm = ChatMistralAI(
    model="mistral-small-latest",
    temperature=0,
    max_retries=2,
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

writer_prompt = ChatPromptTemplate([
  ("system", "You are an export research writer. Write clear, structured and insightful reports."),
  ("human","""write a detailed research report on the topic below.

  Topic: {topic}

  Research Gathered:
  {research}

  Structure the report as:
  -Introduction
  -Key Findings (minimum 3 well-explained points)
  -Conclusion
  -Sources (list all Urls found in the research)

  Be detailed, factual and professional."""),
])

writer_chain = writer_prompt | llm | StrOutputParser()


#Critic Chain
critic_prompt = ChatPromptTemplate([
  ('system','You are sharp and constructive research critic. Be honest and specific.' ),
  ("human", """Review the research report below and evaluate it strictly.
   Report:
   {report}

   Respond in this exact formate:

   Score: x/10

   Strengths:
   - ...
   - ...

   Areas to Improve:
   - ...
   - ...

   One line verdict:
   ..."""),
])

critic_chain = critic_prompt | llm | StrOutputParser()

