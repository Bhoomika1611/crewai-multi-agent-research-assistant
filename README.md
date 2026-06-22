# AI Research Crew

A multi-agent research assistant built with CrewAI, Streamlit, and Groq. This project demonstrates how multiple specialized AI agents can collaborate to research a topic, analyze findings, and produce a student-friendly explanation.

## Key Features

- Multi-agent AI workflow with:
  - Research Agent
  - Analysis Agent
  - Teacher Agent
- Streamlit frontend for interactive topic input and results display
- Downloadable research report output
- Safe error handling for rate limits and unexpected failures

## Tech Stack

- Python 3
- Streamlit
- CrewAI
- Groq LLM (`groq/llama-3.1-8b-instant`)
- LangChain Groq integration
- python-dotenv for environment configuration

## Repository Structure

- `app.py` — Streamlit web app and UI logic
- `main.py` — Simple CLI entrypoint for running the crew once
- `crew_setup.py` — CrewAI configuration for agents and tasks
- `agents.py` — Agent definitions and LLM configuration
- `tasks.py` — Task definitions for research, analysis, and summary
- `requirements.txt` — Python dependencies

## Setup

1. Create and activate a Python virtual environment.

```bash
python -m venv .venv
.\.venv\Scripts\Activate.ps1   # PowerShell
# or
.\.venv\Scripts\activate.bat  # Command Prompt
```

2. Install dependencies.

```bash
pip install -r requirements.txt
```

3. Add your Groq API credentials to a `.env` file in the project root.

```env
GROQ_API_KEY=your_api_key_here
```

4. Confirm the environment loads correctly and the Groq key is available.

## Running the Project

### Streamlit UI

Launch the web interface:

```bash
streamlit run app.py
```

Then open the local URL shown in the terminal.

### Command-line run

Run a single topic through the AI crew:

```bash
python main.py
```

## Usage

- Enter a topic such as `Artificial Intelligence`, `Climate Change`, or `Blockchain`
- Click `Run AI Crew`
- Review the research results, analysis insights, and student-friendly explanation
- Download the generated report if desired

## Notes

- The project uses three coordinated CrewAI agents to separate research, analysis, and explanation responsibilities.
- If the Groq service hits a rate limit, the app will show a friendly error message and ask to retry later.
- Use a recent Python 3 version for best compatibility.

## Troubleshooting

- `ModuleNotFoundError`: Verify the virtual environment is active and dependencies are installed.
- `rate limit reached`: Wait a minute and retry.
- `Failed to load environment variables`: Ensure `.env` is present and your API key is configured correctly.

## License

This project does not include an explicit license file. Add one if you plan to share or publish the code.
