from langgraph.graph import StateGraph, END
from langchain_groq import ChatGroq
from langchain_community.tools.tavily_search import TavilySearchResults
from app.rag import retrieve
from dotenv import load_dotenv
from typing import TypedDict
import os
import json
import re

load_dotenv()

llm = ChatGroq(model="llama-3.3-70b-versatile", api_key=os.getenv("GROQ_API_KEY"), temperature=0.3)
search_tool = TavilySearchResults(max_results=3, api_key=os.getenv("TAVILY_API_KEY"))

class PlacementState(TypedDict):
    company: str
    rag_context: str
    web_context: str
    analytics: str
    roadmap: str
    final: dict

def rag_agent(state: PlacementState) -> PlacementState:
    docs = retrieve(state["company"])
    state["rag_context"] = "\n".join(docs) if docs else "No RAG data found."
    return state

def web_search_agent(state: PlacementState) -> PlacementState:
    try:
        results = search_tool.invoke(f"{state['company']} SDE interview experience India 2024 DSA rounds salary")
        state["web_context"] = str(results)[:2000]
    except:
        state["web_context"] = "Web search unavailable."
    return state

def analytics_agent(state: PlacementState) -> PlacementState:
    prompt = f"""Based on this data about {state['company']}:
RAG: {state['rag_context'][:500]}
Web: {state['web_context'][:500]}

Generate analytics in JSON:
{{
  "difficulty_score": 8,
  "avg_rounds": 4,
  "success_rate": "15%",
  "salary_distribution": [
    {{"range": "8-12 LPA", "count": 5}},
    {{"range": "12-18 LPA", "count": 20}},
    {{"range": "18-25 LPA", "count": 35}},
    {{"range": "25-35 LPA", "count": 25}},
    {{"range": "35-50 LPA", "count": 12}},
    {{"range": "50+ LPA", "count": 3}}
  ],
  "dsa_heatmap": [
    {{"name": "Arrays", "weight": 90}},
    {{"name": "Trees", "weight": 85}},
    {{"name": "Graphs", "weight": 80}},
    {{"name": "DP", "weight": 75}},
    {{"name": "Strings", "weight": 70}},
    {{"name": "Heaps", "weight": 60}},
    {{"name": "Backtracking", "weight": 55}},
    {{"name": "Linked List", "weight": 50}},
    {{"name": "Tries", "weight": 45}},
    {{"name": "Bit Manipulation", "weight": 40}}
  ],
  "top_topics": ["Arrays", "DP", "Graphs"],
  "hiring_trend": "Increasing"
}}
Return only JSON."""
    
    response = llm.invoke(prompt)
    try:
        match = re.search(r'\{.*\}', response.content, re.DOTALL)
        state["analytics"] = match.group() if match else '{}'
    except:
        state["analytics"] = '{}'
    return state

def roadmap_agent(state: PlacementState) -> PlacementState:
    prompt = f"""Create a personalized roadmap for {state['company']} preparation.
Based on: {state['rag_context'][:500]}

Return JSON only:
{{
  "30_days": ["topic1", "topic2", "topic3"],
  "60_days": ["topic4", "topic5", "topic6"],
  "90_days": ["topic7", "topic8", "topic9"]
}}"""
    
    response = llm.invoke(prompt)
    try:
        match = re.search(r'\{.*\}', response.content, re.DOTALL)
        state["roadmap"] = match.group() if match else '{}'
    except:
        state["roadmap"] = '{}'
    return state

def synthesis_agent(state: PlacementState) -> PlacementState:
    analytics = json.loads(state["analytics"]) if state["analytics"] else {}
    roadmap = json.loads(state["roadmap"]) if state["roadmap"] else {}
    
    prompt = f"""You are a placement expert. Synthesize this data for {state['company']}:

RAG Knowledge Base:
{state['rag_context'][:600]}

Web Search Results:
{state['web_context'][:600]}

Analytics: {state['analytics'][:300]}

Return ONLY this JSON:
{{
  "company": "{state['company']}",
  "hiring_status": "Active - On-campus/Off-campus",
  "rounds": ["Round 1", "Round 2", "Round 3", "Round 4"],
  "dsa_topics": ["Arrays", "Graphs", "DP", "Trees", "Strings"],
  "difficulty": "Hard",
  "salary_range": "25 - 45 LPA",
  "interview_tips": ["tip 1", "tip 2", "tip 3"],
  "confidence_score": 85,
  "sources_count": 5,
  "hiring_trend": "Increasing",
  "success_rate": "15%",
  "avg_rounds": 4,
  "interview_snippets": [
    "Candidate was asked to implement LRU cache",
    "System design question on URL shortener",
    "Behavioral: Tell me about a time you failed"
  ],
  "roadmap": {json.dumps(roadmap) if roadmap else '{{"30_days": ["Arrays", "Linked Lists"], "60_days": ["Graphs", "DP"], "90_days": ["System Design", "OS"]}}'}
}}"""

    response = llm.invoke(prompt)
    try:
        match = re.search(r'\{.*\}', response.content, re.DOTALL)
        state["final"] = json.loads(match.group()) if match else {}
    except:
        state["final"] = {}
    return state

def build_graph():
    graph = StateGraph(PlacementState)
    graph.add_node("rag", rag_agent)
    graph.add_node("web_search", web_search_agent)
    graph.add_node("analytics", analytics_agent)
    graph.add_node("roadmap", roadmap_agent)
    graph.add_node("synthesis", synthesis_agent)

    graph.set_entry_point("rag")
    graph.add_edge("rag", "web_search")
    graph.add_edge("web_search", "analytics")
    graph.add_edge("analytics", "roadmap")
    graph.add_edge("roadmap", "synthesis")
    graph.add_edge("synthesis", END)

    return graph.compile()

placement_graph = build_graph()

def run_placement_pipeline(company: str) -> dict:
    result = placement_graph.invoke({
        "company": company,
        "rag_context": "",
        "web_context": "",
        "analytics": "",
        "roadmap": "",
        "final": {}
    })
    return result["final"]
