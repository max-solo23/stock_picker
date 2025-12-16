# Stock Picker

`stock_picker` is a small CLI that uses an LLM-driven, agent-style workflow to:
1) find 2–3 currently trending public companies in a given sector,
2) research each one from recent news/search results,
3) pick a single “best” candidate and write a short decision report.

It writes its artifacts to `output/` and can optionally send the final pick via Pushover.

## Installation

Ensure you have Python >=3.10 <=3.13 installed on your system. This project uses [uv](https://github.com/astral-sh/uv) for dependency management.

First, if you haven't already, install uv:

```bash
pip install uv
```

Next, navigate to your project directory and install the dependencies:

```bash
uv sync
```

## Configuration

Create a local env file:

```bash
cp .env.example .env
```

Set at least:
- `OPENAI_API_KEY` (LLM access)
- `SERPER_API_KEY` (search tool)

Optional (push notification on final decision):
- `PUSHOVER_USER`
- `PUSHOVER_TOKEN`

## Customizing

- Modify `src/stock_picker/config/agents.yaml` to define your agents
- Modify `src/stock_picker/config/tasks.yaml` to define your tasks
- Modify `src/stock_picker/crew.py` to add your own logic, tools and specific args
- Modify `src/stock_picker/main.py` to add custom inputs for your agents and tasks

## Running the Project

To kickstart your crew of AI agents and begin task execution, run this from the root folder of your project:

```bash
uv run stock_picker
```

## Outputs

Default output files:
- `output/trending_companies.json`
- `output/research_report.json`
- `output/decision.md`

This example, unmodified, will run the create a `report.md` file with the output of a research on LLMs in the root folser

## Notes

- Don’t commit secrets: `.env` is ignored; use `.env.example` as the template.
