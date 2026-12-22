# Research Assistant Agent

A command-line AI agent that researches a question and replies in a clean, structured format. It's built with Python, [LangChain](https://www.langchain.com/) and Google's Gemini models.

Give it a question and it can search the web, look things up on Wikipedia and save its findings to a text file. Its final answer always comes back in the same shape: a topic, a summary, a list of sources and the tools it used.

## How it works

1. You type a question.
2. The Gemini model decides which tools to use and calls them as many times as it needs.
3. It writes its answer in a fixed format, which is parsed into a `ResearchResponse` object (`topic`, `summary`, `sources`, `tools_used`).

## Project structure

| File | What it does |
| --- | --- |
| `main.py` | Sets up the model, prompt and agent, then runs it |
| `tools.py` | The agent's tools: web search, Wikipedia and save-to-file |
| `requirements.txt` | The Python packages to install |
| `.gitignore` | Keeps your API key, virtual environment and output files out of Git |

## Setup

You need Python 3.10 or newer and a free Gemini API key from [Google AI Studio](https://aistudio.google.com/apikey).

**1. Download the project**

```bash
git clone https://github.com/<your-username>/<your-repo>.git
cd <your-repo>
```

**2. Create and activate a virtual environment**

Windows (PowerShell):

```powershell
python -m venv venv
.\venv\Scripts\activate
```

macOS / Linux:

```bash
python3 -m venv venv
source venv/bin/activate
```

**3. Install the packages**

```bash
pip install -r requirements.txt
```

**4. Add your API key**

Create a file named `.env` in the project folder containing one line:

```
GEMINI_API_KEY=your_key_here
```

Never commit this file or share your key. `.gitignore` already excludes it.

## Usage

```bash
python main.py
```

Type a question when prompted. The agent prints its steps as it works, then the structured result:

```
topic='...' summary='...' sources=['...'] tools_used=['search_engine']
```

If the agent uses the save tool, it appends its output to `prompt_output.txt`.

## Customizing

- **Change the model:** edit the `model=` value in `main.py`.
- **Add a tool:** write it in `tools.py`, wrap it in `Tool(...)` with a clear description, then add it to the `tools` list in `main.py`.
- **Change the output format:** edit the `ResearchResponse` class in `main.py`.

## Troubleshooting

- **PowerShell says "running scripts is disabled":** run `Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned`, then activate the venv again.
- **Model or quota errors:** your key may not have access to the model named in `main.py`. Try another Gemini model.
- **Web search fails sometimes:** the free DuckDuckGo search can be unreliable. When a search fails, the agent is told and carries on.
- **Check the sources:** the agent writes its list of sources itself, so confirm them before relying on them.
