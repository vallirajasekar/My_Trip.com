import os
import certifi
import operator
import uuid

from dotenv import load_dotenv

# ============================================================
# Load Environment Variables
# ============================================================

load_dotenv()

# SSL certificates for external APIs such as OpenAI/Tavily
os.environ["SSL_CERT_FILE"] = certifi.where()
os.environ["REQUESTS_CA_BUNDLE"] = certifi.where()


# ============================================================
# Imports
# ============================================================

from typing import TypedDict, Annotated

import psycopg
from psycopg.rows import dict_row

from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.postgres import PostgresSaver

from langchain_core.messages import (
    AnyMessage,
    HumanMessage,
    AIMessage,
    SystemMessage,
)

from langchain_openai import ChatOpenAI

from tools.tavily_tool import tavily_search
from tools.flight_tool import search_flights


# ============================================================
# Database Configuration
# ============================================================

def get_database_url():
    database_url = os.getenv("DATABASE_URL")

    if not database_url:
        raise ValueError(
            "DATABASE_URL is missing. "
            "Please add DATABASE_URL to your .env file."
        )

    return database_url


# ============================================================
# OpenAI Configuration
# ============================================================

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

if not OPENAI_API_KEY:
    raise ValueError(
        "OPENAI_API_KEY is missing. "
        "Please add it to your .env file."
    )


llm = ChatOpenAI(
    model="gpt-5.6",
    api_key=OPENAI_API_KEY,
)


# ============================================================
# LangGraph State
# ============================================================

class TravelState(TypedDict):
    messages: Annotated[list[AnyMessage], operator.add]

    user_query: str

    flight_results: str

    hotel_results: str

    itinerary: str

    llm_calls: int


# ============================================================
# Flight Agent
# ============================================================

def flight_agent(state: TravelState):

    query = state["user_query"]

    print("✈️ Flight Agent: Searching flights...")

    flight_data = search_flights(query)

    return {
        "flight_results": flight_data,

        "messages": [
            AIMessage(
                content="Flight results fetched."
            )
        ],

        "llm_calls": state.get("llm_calls", 0) + 1,
    }


# ============================================================
# Hotel Agent
# ============================================================

def hotel_agent(state: TravelState):

    query = f"Best hotels for {state['user_query']}"

    print("🏨 Hotel Agent: Searching hotels...")

    hotel_results = tavily_search(query)

    return {
        "hotel_results": hotel_results,

        "messages": [
            AIMessage(
                content="Hotel information fetched."
            )
        ],

        "llm_calls": state.get("llm_calls", 0) + 1,
    }


# ============================================================
# Itinerary Agent
# ============================================================

def itinerary_agent(state: TravelState):

    print("🧠 Itinerary Agent: Creating itinerary...")

    prompt = f"""
Create a complete travel itinerary.

User Query:
{state['user_query']}

Flight Results:
{state['flight_results']}

Hotel Results:
{state['hotel_results']}

Requirements:

- Create a practical itinerary.
- Make it budget-aware.
- Organize the trip day-by-day.
- Consider travel time between locations.
- Include important attractions.
- Avoid unrealistic schedules.
- Clearly mention assumptions where information is unavailable.
"""

    response = llm.invoke(
        [
            SystemMessage(
                content="You are an expert travel planner."
            ),

            HumanMessage(
                content=prompt
            ),
        ]
    )

    return {
        "itinerary": response.content,

        "messages": [
            response
        ],

        "llm_calls": state.get("llm_calls", 0) + 1,
    }


# ============================================================
# Final Response Agent
# ============================================================

def final_agent(state: TravelState):

    print("📝 Final Agent: Generating final response...")

    final_prompt = f"""
Generate the final travel response for the user.

User Request:
{state['user_query']}

Flights:
{state['flight_results']}

Hotels:
{state['hotel_results']}

Itinerary:
{state['itinerary']}

Format the final answer beautifully using these sections:

1. Trip Summary
2. Flight Information
3. Hotel Suggestions
4. Day-by-Day Itinerary
5. Estimated Budget
6. Final Recommendations

Important:

- Be clear and practical.
- Use the available flight information.
- Use the available hotel research.
- Do not invent flight prices.
- Mention that live flight API data may not provide ticket prices if pricing is unavailable.
- Clearly distinguish estimates from confirmed information.
- Keep the response useful for real travel planning.
"""

    response = llm.invoke(
        [
            SystemMessage(
                content=(
                    "You are a professional AI travel "
                    "booking assistant."
                )
            ),

            HumanMessage(
                content=final_prompt
            ),
        ]
    )

    return {
        "messages": [
            response
        ],

        "llm_calls": state.get("llm_calls", 0) + 1,
    }


# ============================================================
# Build LangGraph
# ============================================================

graph = StateGraph(TravelState)


# Add nodes
graph.add_node(
    "flight_agent",
    flight_agent
)

graph.add_node(
    "hotel_agent",
    hotel_agent
)

graph.add_node(
    "itinerary_agent",
    itinerary_agent
)

graph.add_node(
    "final_agent",
    final_agent
)


# ============================================================
# Graph Flow
# ============================================================

graph.add_edge(
    START,
    "flight_agent"
)

graph.add_edge(
    "flight_agent",
    "hotel_agent"
)

graph.add_edge(
    "hotel_agent",
    "itinerary_agent"
)

graph.add_edge(
    "itinerary_agent",
    "final_agent"
)

graph.add_edge(
    "final_agent",
    END
)


# ============================================================
# PostgreSQL + LangGraph Checkpointer
# ============================================================

DATABASE_URL = get_database_url()

print("======================================")
print("PostgreSQL Configuration")
print("======================================")
print(f"DATABASE_URL loaded: {bool(DATABASE_URL)}")


# Create PostgreSQL connection
_conn = psycopg.connect(
    DATABASE_URL,
    autocommit=True,
    row_factory=dict_row,
)


print("✅ PostgreSQL connection established")


# Create LangGraph PostgreSQL checkpointer
checkpointer = PostgresSaver(_conn)


# Create LangGraph checkpoint tables
checkpointer.setup()


print("✅ LangGraph PostgreSQL checkpointer initialized")


# Compile graph with PostgreSQL persistence
travel_graph = graph.compile(
    checkpointer=checkpointer
)


print("✅ Travel LangGraph compiled")
print("======================================")


# ============================================================
# Run Travel Agent
# ============================================================

def run_travel_agent(
    user_input: str,
    thread_id: str | None = None,
):

    # Create a new conversation/thread if one wasn't provided
    if not thread_id:

        thread_id = (
            f"user_{uuid.uuid4().hex}"
        )

    print()
    print("======================================")
    print("Starting Travel Agent")
    print(f"Thread ID: {thread_id}")
    print("======================================")


    # LangGraph configuration
    config = {
        "configurable": {
            "thread_id": thread_id
        }
    }


    # Initial graph state
    initial_state = {

        "messages": [
            HumanMessage(
                content=user_input
            )
        ],

        "user_query": user_input,

        "flight_results": "",

        "hotel_results": "",

        "itinerary": "",

        "llm_calls": 0,
    }


    # Execute LangGraph
    result = travel_graph.invoke(
        initial_state,
        config=config,
    )


    # Final answer
    final_answer = (
        result["messages"][-1].content
    )


    print("======================================")
    print("Travel Agent Completed")
    print("======================================")


    return {

        "thread_id": thread_id,

        "answer": final_answer,

        "flight_results": result.get(
            "flight_results",
            ""
        ),

        "hotel_results": result.get(
            "hotel_results",
            ""
        ),

        "itinerary": result.get(
            "itinerary",
            ""
        ),

        "llm_calls": result.get(
            "llm_calls",
            0
        ),
    }