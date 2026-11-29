
from agno.agent import Agent
from agno.models.openai import OpenAIChat
from agno.models.groq import Groq
from agno.tools.duckduckgo import DuckDuckGoTools
from agno.tools.yfinance import YFinanceTools

import os
from dotenv import load_dotenv
load_dotenv()

os.environ["OPENAI_API_KEY"]=os.getenv("OPENAI_API_KEY")
os.environ["GROQ_API_KEY"]=os.getenv("GROQ_API_KEY")

agent=Agent(
    model=Groq(id="openai/gpt-oss-120b"), #Brain (Model)
    description="You are an assistant please reply based on the question",
    #tools=[DuckDuckGoTools()], # Hands (Tools)
    #tools=[YFinanceTools()],
    tools=[YFinanceTools(), DuckDuckGoTools()],  # Hands (Tools)
    markdown=True
)

agent.print_response("What is the current price of Apple stock?")
