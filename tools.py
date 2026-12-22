from langchain_community.tools import WikipediaQueryRun, DuckDuckGoSearchRun
from langchain_community.utilities import WikipediaAPIWrapper
from langchain_core.tools import Tool
from datetime import datetime


def save_as_txt(data: str, filename: str = "prompt_output.txt"):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    formatted_text = f"--- Prompt Output ---\nTimestamp: {timestamp}\n\n{data}\n\n"

    with open(filename, "a", encoding="utf-8") as f:
        f.write(formatted_text)

    return f"Data successfully saved to {filename}"

save_tool = Tool(
    name="save_text_to_file",
    func=save_as_txt,
    description="Save structured generated output text to a text file"
)

search = DuckDuckGoSearchRun()

def safe_search(query: str) -> str:
    try:
        return search.run(query)
    except Exception as e:
        return f"Search failed ({type(e).__name__}). Try a different query or answer from what you already know." #If a search fails now, the agent receives that message and carries on.

search_tool = Tool(
    name="search_engine",
    func=safe_search,
    description="Search the web for information related to user query"
)

api_wrapper = WikipediaAPIWrapper(top_k_results=1, doc_content_chars_max=100)
wiki_tool = WikipediaQueryRun(api_wrapper=api_wrapper)

