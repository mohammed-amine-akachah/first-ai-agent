# first-ai-agent

A first AI agent built with LangChain and Gemini: LLM, tools, memory and a ReAct agent.

## Prerequisites

- Python 3.10+
- A free Gemini API key (Google AI Studio)

## Installation

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
py -m pip install -r requirements.txt
```

Create a `.env` file at the project root:

```
GEMINI_API_KEY=your_key_here
```

## Usage

```powershell
py check_key.py        # load the API key
py llm_test.py         # test the LLM with two temperatures
py test_tools.py       # test the tools on their own
py memory_test.py      # test the conversation memory
py agent_test.py       # run the ReAct agent
py practical_test.py   # chained questions and multi-tool request
```

## Result

The agent uses two tools (`addition`, `celsius_to_fahrenheit`), keeps the conversation context in memory, and can chain several tools in a single instruction (for example: 5 + 7, then convert 12 to Fahrenheit = 53.6).
## License

MIT, see [LICENSE](LICENSE).
