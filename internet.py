from langchain_community.tools import DuckDuckGoSearchRun
from langchain_community.llms import Ollama
from langchain.agents import initialize_agent, AgentType

search = DuckDuckGoSearchRun()
llm = Ollama(model="phi3")  # or any model you want

# Create an intelligent agent that uses both the LLM and the web search tool
agent = initialize_agent(
    tools=[search], 
    llm=llm,
    agent=AgentType.ZERO_SHOT_REACT_DESCRIPTION,
    verbose=True
)

# Query: this will use the web if model doesn't know!
output = agent.run("What's the today's price of Wipro?")
print(output)
