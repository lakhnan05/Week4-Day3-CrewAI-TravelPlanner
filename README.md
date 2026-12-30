# CrewAI Travel Planner

A simple command-line travel planning demo built with [CrewAI](https://docs.crewai.com/). It asks for a city, sends that city to an AI travel agent, and returns exactly three suggested places to visit along with the best time to visit each one.

## Requirements

- Python 3.10 or later
- An OpenAI API key

## Installation

Clone the repository and enter the project directory:

```bash
git clone https://github.com/lakhnan05/Week4-Day3-CrewAI-TravelPlanner.git
cd Week4-Day3-CrewAI-TravelPlanner
```

Create and activate a virtual environment:

```bash
python -m venv .venv
```

Windows (PowerShell):

```powershell
.venv\Scripts\Activate.ps1
```

macOS/Linux:

```bash
source .venv/bin/activate
```

Install the dependencies:

```bash
pip install -r requirements.txt
```

## Configuration

Create a `.env` file in the project root:

```dotenv
OPENAI_API_KEY=your_openai_api_key
```

The application uses `gpt-4o-mini` by default. To use another OpenAI model supported by your account, add:

```dotenv
OPENAI_MODEL=your_model_name
```

Keep `.env` private and do not commit API keys.

## Usage

Run the planner from the project root:

```bash
python travel_planner.py
```

Enter the city you want to explore when prompted. The agent will return a numbered list of three places and a short note about when to visit.

Example:

```text
-----Travel Planner-----

Which city your want to expore: Paris

1. Eiffel Tower - Visit in spring or early fall for pleasant weather.
2. Louvre Museum - Visit year-round; weekdays are usually less crowded.
3. Luxembourg Gardens - Visit from late spring through early fall.
```

## Project Structure

```text
travel_planner.py  # Interactive CrewAI travel planner
requirements.txt  # Python dependencies
README.md          # Project documentation
```

## Dependencies

- `crewai` - Agents, tasks, crews, and LLM integration
- `crewai-tools` - Additional CrewAI tooling
- `python-dotenv` - Loads configuration from `.env`
