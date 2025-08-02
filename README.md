# FinRobot ADK - An ADK based FinRobot implementation that involves multiple agents

This project contains an ADK (Agent Development Kit) agent that fetches and analyzes 10-K reports from the SEC to provide comprehensive financial analysis.

## Setup

1. Create a virtual environment:
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   ```

2. Install dependencies:
   ```bash
   pip install google-adk google-generativeai
   ```

3. Configure your API keys:
   - Set `GOOGLE_API_KEY` environment variable for Google Generative AI

## Usage

### ADK Web Interface

To invoke the expert investor agent from the ADK web interface, use this prompt:

```
With the tools you've been provided, write an annual report based on GOOG's 2024 10-K report, and format it into a PDF.

Please follow these instructions carefully:

Explain your working plan before you begin any analysis. Use tools one by one for clarity, especially when requesting instructions or data. Perform all file operations within the directory "/Users/junjungu/Projects/FinRobot_ADK/multi_tool_agent/report". Display any generated image in the chat as soon as it is created. 

Competitors analysis: Strictly follow my prompt. Use only data from the financial metrics table. Do not repeat or reuse similar sentences from other sections; delete any such sentences. Classify each statement into the appropriate section. The final sentence must discuss how Google's performance over these years and across these metrics might justify or contradict its current market valuation (as reflected in the EV/EBITDA ratio). 

Paragraph length requirements: Each paragraph on the first page (business overview, market position, and operating results) should be between 150 and 160 words. Each paragraph on the second page (risk assessment and competitors analysis) should be between 500 and 600 words. Do not generate the PDF until all these requirements are explicitly fulfilled. Inline the summarized content for each section of the annual report.
```

## Agent Configuration

The agent is configured with:
- **Model**: `gemini-2.5-flash` (Google Generative AI)
- **Tools**: 
  - MCP Toolset for SEC data access
  - File summarization tool
- **Timeout**: 100 seconds for MCP connections

## Project Structure

```
FinRobot_ADK/
├── multi_tool_agent/
│   ├── agent.py          # Main agent configuration
│   └── report/           # Output directory for reports
├── .venv/                # Virtual environment
└── README.md            # This file
```
