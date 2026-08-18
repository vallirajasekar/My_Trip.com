# ✈️ My_Trip.com — AI Travel Planner

An AI-powered travel planning application built with **LangGraph, LangChain, FastAPI, and LLMs**. My_Trip.com converts a user's natural-language travel request into a practical travel plan by coordinating multiple specialized AI agents.

The application brings together **flight research, hotel discovery, and itinerary planning** into a single agentic workflow.

---

## 🚀 Project Overview

Planning a trip often requires searching across multiple platforms for flights, hotels, destinations, and activities.

**My_Trip.com** demonstrates how an agentic AI architecture can simplify this process.

A user's request such as:

> "Plan a 3-day trip to Tokyo with a budget of $1200."

is processed through a **LangGraph-based multi-agent workflow**, where different agents handle different responsibilities before producing a final travel recommendation.


https://my-trip-com-2.onrender.com

### Core workflow

```text
User Travel Request
        │
        ▼
┌─────────────────────┐
│  Travel Request     │
│      Intake         │
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│   Flight Agent      │
│ Flight Research     │
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│    Hotel Agent      │
│ Hotel / Web Search  │
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│  Itinerary Agent    │
│ Day-by-Day Planning │
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│   Final Response    │
│     Generator       │
└──────────┬──────────┘
           │
           ▼
      Travel Plan
```

---

## ✨ Key Features

### 🤖 Multi-Agent AI Architecture

The application uses **LangGraph** to orchestrate multiple specialized agents.

Each agent has a specific responsibility rather than asking a single LLM to perform the entire task.

* ✈️ Flight Research Agent
* 🏨 Hotel Research Agent
* 🗺️ Itinerary Planning Agent
* 📝 Final Response Agent

---

### ✈️ Flight Research

The flight agent retrieves flight-related information using the **AviationStack API**.

It can be used to identify relevant flight options based on the travel request.

---

### 🏨 Hotel Research

The hotel research agent uses web search capabilities to discover accommodation options and supporting travel information.

The project uses **Tavily** for web-based research.

---

### 🗓️ AI Itinerary Planning

The itinerary agent combines the travel requirements with the information collected by the other agents and generates a practical day-by-day travel plan.

The itinerary can consider factors such as:

* Destination
* Number of days
* Budget
* Travel preferences
* Flights
* Hotels
* Activities

---

### 🧠 LangGraph Orchestration

The main intelligence of the application is the **LangGraph workflow**.

Instead of using a simple linear LLM call, the application separates responsibilities into nodes/agents and passes the required state between them.

Conceptually:

```text
                    ┌──────────────┐
                    │ User Request │
                    └──────┬───────┘
                           │
                           ▼
                    ┌──────────────┐
                    │ Flight Agent │
                    └──────┬───────┘
                           │
                           ▼
                    ┌──────────────┐
                    │ Hotel Agent  │
                    └──────┬───────┘
                           │
                           ▼
                  ┌──────────────────┐
                  │ Itinerary Agent  │
                  └────────┬─────────┘
                           │
                           ▼
                  ┌──────────────────┐
                  │ Response Agent   │
                  └────────┬─────────┘
                           │
                           ▼
                    Final Travel Plan
```

---

## 🏗️ Architecture

My_Trip.com follows an agentic application architecture:

```text
                    ┌─────────────────┐
                    │   Web Browser   │
                    └────────┬────────┘
                             │
                             ▼
                    ┌─────────────────┐
                    │     FastAPI     │
                    │     Backend     │
                    └────────┬────────┘
                             │
                             ▼
                    ┌─────────────────┐
                    │    LangGraph    │
                    │ Agent Workflow  │
                    └────────┬────────┘
                             │
              ┌──────────────┼──────────────┐
              │              │              │
              ▼              ▼              ▼
       ┌────────────┐ ┌────────────┐ ┌──────────────┐
       │   Flight   │ │   Hotel    │ │  Itinerary   │
       │   Agent    │ │   Agent    │ │    Agent     │
       └─────┬──────┘ └─────┬──────┘ └──────┬───────┘
             │              │               │
             ▼              ▼               ▼
       AviationStack      Tavily          LLM
             │              │               │
             └──────────────┼───────────────┘
                            │
                            ▼
                    ┌─────────────────┐
                    │ Final Response  │
                    │      Agent      │
                    └────────┬────────┘
                             │
                             ▼
                    ┌─────────────────┐
                    │  Travel Plan    │
                    └─────────────────┘

                    PostgreSQL
              Conversation / State
                    Persistence
```

---

## 🛠️ Technology Stack

| Technology              | Purpose                            |
| ----------------------- | ---------------------------------- |
| **Python**              | Application development            |
| **FastAPI**             | Backend API                        |
| **LangGraph**           | Multi-agent workflow orchestration |
| **LangChain**           | LLM and tool integration           |
| **Groq**                | LLM inference                      |
| **Tavily**              | Web research                       |
| **AviationStack**       | Flight information                 |
| **PostgreSQL**          | Conversation/state persistence     |
| **Jinja2**              | HTML templating                    |
| **HTML/CSS/JavaScript** | Frontend                           |

---

## 📁 Project Structure

```text
My_Trip.com/
│
├── app.py
│   └── FastAPI application entry point
│
├── backend.py
│   └── LangGraph travel planning workflow
│
├── requirements.txt
│   └── Python dependencies
│
├── static/
│   └── Frontend static assets
│
├── templates/
│   └── HTML templates
│
├── tools/
│   └── Flight and web-search integrations
│
├── .gitignore
│
└── LICENSE
```

---

## 🔄 How My_Trip.com Works

### Step 1 — User Request

The user enters a natural-language travel request.

Example:

```text
Plan a 3-day trip to Tokyo with a budget of $1200.
```

---

### Step 2 — Flight Agent

The flight agent analyzes the travel requirements and retrieves relevant flight information through AviationStack.

---

### Step 3 — Hotel Agent

The hotel agent performs web research using Tavily to identify suitable accommodation and travel information.

---

### Step 4 — Itinerary Agent

The itinerary agent uses the available information to construct a practical day-by-day plan.

Example:

```text
Day 1
- Arrive in Tokyo
- Hotel check-in
- Explore Shibuya

Day 2
- Visit Senso-ji
- Explore Asakusa
- Tokyo Skytree

Day 3
- Meiji Shrine
- Harajuku
- Return journey
```

---

### Step 5 — Final Response Agent

The final agent combines the results from the different agents and produces a clean response for the user.

This separation makes the application easier to extend with additional agents and tools.

---

## 💾 State Persistence

The application uses **PostgreSQL** to support conversation/state persistence.

This allows the travel planning workflow to maintain relevant information across interactions rather than treating every request as an isolated LLM call.

---

## 🔑 Environment Variables

Create a `.env` file in the project root:

```env
DATABASE_URL=postgresql://user:password@localhost:5432/travel_db

postgresql://sekarrock:FuVRsCTfVBXYnfGT9auCYiJqC2pNMIU4@dpg-da2258tbedkc73d6r3eg-a.oregon-postgres.render.com/agentmemory_2x7s

GROQ_API_KEY=your_groq_api_key

AVIATIONSTACK_API_KEY=your_aviationstack_api_key

TAVILY_API_KEY=your_tavily_api_key

DEFAULT_ORIGIN_IATA=DAC
```

> **Important:** Never commit API keys or secrets to GitHub.

---

## ⚙️ Prerequisites

Before running the project, install:

* Python 3.10+
* PostgreSQL
* Git

You will also need API credentials for:

* Groq
* Tavily
* AviationStack

---

## 📦 Installation

Clone the repository:

```bash
git clone https://github.com/vallirajasekar/My_Trip.com.git

cd My_Trip.com
```

Create a virtual environment:

```bash
conda create -n travel_python=3.11 -y 
```

### Windows

```bash
conda activate travel_python=3.11
```
conda create -n travel_python311 python=3.11

conda activate travel_python311
### macOS / Linux

```bash
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Configure the `.env` file and make sure PostgreSQL is running.

---

## ▶️ Running the Application

Start the FastAPI application:

```bash
python app.py
```

Open the application in your browser:

```text
http://127.0.0.1:8000/
```

---

## 🔌 API Endpoints

### Health Check

```http
GET /health
```

Example:

```bash
curl http://127.0.0.1:8000/health
```

---

### Travel Planning

```http
POST /api/travel
```

Example:

```bash
curl -X POST http://127.0.0.1:8000/api/travel \
  -H "Content-Type: application/json" \
  -d '{"message":"Plan a 3-day trip to Tokyo with a budget of $1200"}'
```

---

## 🧪 Example Use Case

### User Input

```text
Plan a 4-day trip to Singapore.

Budget: $1500
Preference: sightseeing and food
```

### Agent Workflow

```text
User
 │
 ▼
Travel Request
 │
 ├──────────────► Flight Agent
 │                    │
 │                    ▼
 │              Flight Results
 │
 ├──────────────► Hotel Agent
 │                    │
 │                    ▼
 │              Hotel Results
 │
 └──────────────► Itinerary Agent
                      │
                      ▼
                Travel Itinerary
                      │
                      ▼
                Final Response
```

### Final Output

The application produces a consolidated travel plan containing relevant flight information, hotel suggestions, and a day-by-day itinerary.

---

## 🎯 Project Objective

The primary objective of **My_Trip.com** is to demonstrate how **Agentic AI and LangGraph** can be applied to a real-world travel planning problem.

The project demonstrates:

* Multi-agent architecture
* LangGraph state management
* Tool calling
* API integration
* Web research
* LLM orchestration
* Backend API development
* Persistent conversation state
* AI-generated structured responses

---

## 🔮 Future Enhancements

Potential future improvements include:

* 💰 Real-time price comparison
* 🏨 Hotel booking integration
* ✈️ Flight booking integration
* 🗺️ Google Maps integration
* 📍 Location-aware recommendations
* 💳 Budget optimization agent
* 🌦️ Weather-aware itinerary planning
* 🍴 Restaurant recommendation agent
* 🚕 Local transportation recommendations
* 🔄 Re-planning when flight/hotel availability changes
* 🧠 User preference memory
* 📊 Travel budget tracking
* 📱 Mobile-friendly interface
* 🔐 User authentication

---

## 🤝 Contributing

Contributions and improvements are welcome.

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test the application
5. Commit your changes
6. Open a pull request

---

## 📄 License

This project is licensed under the **MIT License**.

See the `LICENSE` file for details.

---

## 👨‍💻 Author

**Valli Raja Sekar**

AI / Data Science | Generative AI | Agentic AI | LangGraph | Python

GitHub:
https://github.com/vallirajasekar

---

## ⭐ Project

If you find **My_Trip.com** useful or interesting, consider giving the repository a ⭐ on GitHub.

**My_Trip.com** is a practical demonstration of building a real-world **multi-agent AI application using LangGraph, LLMs, APIs, and persistent state.**
