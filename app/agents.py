from langchain_groq import ChatGroq
from langchain_community.tools.tavily_search import TavilySearchResults
from langchain_classic.agents import AgentExecutor, create_react_agent
from langchain_core.prompts import PromptTemplate
from app.rag import retrieve
from dotenv import load_dotenv
import os

load_dotenv()

llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    api_key=os.getenv("GROQ_API_KEY"),
    temperature=0.7
)

search_tool = TavilySearchResults(
    max_results=3,
    api_key=os.getenv("TAVILY_API_KEY")
)

tools = [search_tool]

prompt_template = PromptTemplate.from_template("""
You are PlacementPing, an expert AI assistant helping Indian CS students prepare for placements.

You have access to the following tools:
{tools}

EXISTING KNOWLEDGE BASE (use this first before searching):
{rag_context}

Use this format strictly:
Question: the input question you must answer
Thought: think about what to do
Action: the action to take, should be one of [{tool_names}]
Action Input: the input to the action
Observation: the result of the action
... (repeat Thought/Action/Action Input/Observation as needed, max 3 times)
Thought: I now know the final answer
Final Answer: the final answer

For the company: {input}

Use the knowledge base above first. Only search web for very recent info not in knowledge base.

Synthesize into this exact JSON:
{{
  "company": "company name",
  "hiring_status": "Active/Inactive/Unknown - On-campus/Off-campus",
  "rounds": ["Round 1", "Round 2", "Round 3"],
  "dsa_topics": ["Arrays", "DP", "Graphs"],
  "difficulty": "Easy/Medium/Hard",
  "salary_range": "X - Y LPA",
  "interview_tips": ["tip 1", "tip 2", "tip 3"],
  "confidence_score": 85,
  "sources_count": 5,
  "roadmap": {{
    "30_days": ["topic 1", "topic 2"],
    "60_days": ["topic 3", "topic 4"],
    "90_days": ["topic 5", "topic 6"]
  }}
}}

{agent_scratchpad}
""")

def create_placement_agent(company: str = ""):
    rag_context = ""
    if company:
        docs = retrieve(company)
        rag_context = "\n".join(docs) if docs else "No existing data found."
    
    filled_prompt = PromptTemplate.from_template(
        prompt_template.template.replace("{rag_context}", rag_context)
    )
    
    agent = create_react_agent(llm, tools, filled_prompt)
    executor = AgentExecutor(
        agent=agent,
        tools=tools,
        verbose=False,
        max_iterations=4,
        handle_parsing_errors=True
    )
    return executor
