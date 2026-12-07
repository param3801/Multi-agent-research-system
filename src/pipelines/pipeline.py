from src.agents.agents import build_reader_agent, build_search_agent, writer_chain, critic_chain

def run_research_pipeline(topic : str) -> dict:
  state = {}

  print("/n")
  print(" ="*50)
  print("Agent 1: Search agent is working, collecting Urls from the different website over Internet.")
  print("="*50)
  print("\n")


  search_agent = build_search_agent()
  search_result = search_agent.invoke({
    "messages":[("user",f"find recent reliable and detailed information about the topic {topic}")]

  })

  state["search_results"] = search_result['messages'][-1].content

  print("\nsearch result", state["search_results"])


  #Reader Agent

  print("/n")
  print(" ="*50)
  print("Agent 2: Reader agent is working,  from Urls scraping content of  website over Internet.")
  print("="*50)
  print("\n")

  reader_agent = build_reader_agent()
  reader_result = reader_agent.invoke({
    "messages":(["user",
                 f"based on the following search results about '{topic}',"
                 f"pick the most releavent URL and scrap it for deeper content.\n\n"
                 f"Search Results:\n{state['search_results'][:800]}"

                 ])
  })

  state['scrap_content'] = reader_result['messages'][-1].content
  print("\nScrap Content: \n", state["scrap_content"])


  #critic write

  print("/n")
  print(" ="*50)
  print("final report writting been has started based on search and scrap data.")
  print("="*50)
  print("\n")

  research_combined = (
    f"SEARCH RESULTS: \n {state['search_results']}\n\n"
    f"DETAILED SCRAPED CONTENT :\n {state['scrap_content']}"
  )
  state['report'] = critic_chain.invoke({
    "topic":topic,
    "research": research_combined
  })

  print("\n Final Report: ", state["report"])


  #critic report
  print("/n")
  print(" ="*50)
  print("final feedback is working after analysing the report.")
  print("="*50)
  print("\n")

  state['feedback'] = critic_chain.invoke({
    "report" : state['report']
  })

  print("\n critic report \n", state["feedback"])


  return state

