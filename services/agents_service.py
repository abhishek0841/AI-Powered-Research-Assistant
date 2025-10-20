from crewai import Crew, Agent, Task
from langchain_openai import ChatOpenAI
try:
    from langchain_core.tools import Tool   # LangChain >= 0.2
except ImportError:
    # fallback for older LangChain
    from langchain.agents import Tool
from langchain_core.messages import HumanMessage
import os, requests, re
from dotenv import load_dotenv

from langchain_core.messages import HumanMessage 
import os
import requests
from dotenv import load_dotenv

load_dotenv()

# Keys
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")                 # keep for optional OpenAI use
OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")        
FIRECRAWL_KEY = os.getenv("FIRECRAWL_KEY")

# Choose provider (prefers OpenRouter if key present)
def make_llm(temperature: float = 0.3):
    if OPENROUTER_API_KEY:
        # OpenRouter path (free-tier friendly). Pick any available model.
        return ChatOpenAI(
            api_key=OPENROUTER_API_KEY,
            base_url="https://openrouter.ai/api/v1",
            model="deepseek/deepseek-chat",  # e.g. "mistralai/mistral-7b-instruct" also works
            temperature=temperature,
        )
    elif OPENAI_API_KEY:
        # OpenAI path (uses your quota)
        return ChatOpenAI(
            openai_api_key=OPENAI_API_KEY,
            model="gpt-4o-mini",
            temperature=temperature,
        )
    else:
        raise RuntimeError(
            "No LLM key found. Set OPENROUTER_API_KEY (recommended) or OPENAI_API_KEY in your .env."
        )

extracted_links = []

# Firecrawl search (unchanged; simple GET works for demo)
def firecrawl_search(query):
    response = requests.get(
        f"https://api.firecrawl.dev/v1/search?query={query}",
        headers={"Authorization": f"Bearer {FIRECRAWL_KEY}"}
    )

    if response.status_code == 200:
        try:
            json_data = response.json()
            results = json_data.get("results", [])
            if results:
                for result in results:
                    url = result.get("url")
                    if url:
                        extracted_links.append(url)
                return response.text
        except Exception:
            pass

    # Fallback to LLM explanation via selected provider (OpenRouter/OpenAI)
    llm = make_llm(temperature=0.3)
    fallback_response = llm.invoke([
        HumanMessage(content=(
            f"Provide a concise overview of: {query}. "
            "Include definition, key features, and common use cases in bullet points."
        ))
    ])
    return fallback_response.content

# Register Firecrawl as LangChain Tool
firecrawl_tool = Tool(
    name="FirecrawlSearch",
    description="Search the web using Firecrawl API and return HTML content or a fallback LLM summary.",
    func=firecrawl_search
)

# Agents & Tasks (now use make_llm())
def setup_agents_and_tasks(query, breadth, depth):
    llm = make_llm(temperature=0.3)

    researcher = Agent(
        name="Research Agent",
        role="Web searcher and data collector",
        goal="Conduct deep recursive web research",
        backstory="Expert in online information mining and query generation",
        tools=[firecrawl_tool],
        llm=llm,
        verbose=True,
        allow_delegation=False
    )

    summarizer = Agent(
        name="Summarization Agent",
        role="Content summarizer",
        goal="Condense detailed findings into concise summaries",
        backstory="Skilled in summarizing complex texts for better understanding",
        tools=[],
        llm=llm,
        verbose=True,
        allow_delegation=True
    )

    presenter = Agent(
        name="Presentation Agent",
        role="Report formatter",
        goal="Create readable and well-structured reports",
        backstory="Experienced in generating polished documents for readers",
        tools=[],
        llm=llm,
        verbose=True,
        allow_delegation=True
    )

    task_research = Task(
        description=f"Perform deep research on: {query}. Breadth={breadth}, Depth={depth}",
        expected_output="Raw web content, source links, and extracted notes",
        agent=researcher
    )

    task_summarize = Task(
        description="Summarize the research findings into structured points.",
        expected_output="Summarized bullets categorized by topic",
        agent=summarizer
    )

    task_present = Task(
        description="Format all summaries into a professional report.",
        expected_output="A final human-readable report",
        agent=presenter
    )

    crew = Crew(
        agents=[researcher, summarizer, presenter],
        tasks=[task_research, task_summarize, task_present],
        verbose=True,
        max_steps=20,
        max_time=300
    )

    return crew, researcher, firecrawl_tool
