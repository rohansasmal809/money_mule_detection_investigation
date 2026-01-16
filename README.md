# money_mule_detection_investigation

Multi-agent system for money_mule_detection_investigation

## Overview

This is an auto-generated LangChain multi-agent network created from HOCON configuration.

## Agent Hierarchy

```
├─ Governor_Agent
  ├─ Lieutenant_Agent
    ├─ Specialist_Orchestrator_Agent
      ├─ Signal_Ingestion_Agent
        ├─ KYC_Sanctions_Integration_Agent
        ├─ BioCatch_Device_Intelligence_Agent
        ├─ GraphDB_Network_Analysis_Agent
      ├─ Detection_Agent
        ├─ Silent_Eight_Integration_Agent
      ├─ Scoring_Agent
        ├─ Silent_Eight_Integration_Agent
      ├─ Enrichment_Agent
        ├─ KYC_Sanctions_Integration_Agent
        ├─ BioCatch_Device_Intelligence_Agent
        ├─ GraphDB_Network_Analysis_Agent
      ├─ Investigation_Agent
        ├─ Enrichment_Agent
          ├─ KYC_Sanctions_Integration_Agent
          ├─ BioCatch_Device_Intelligence_Agent
          ├─ GraphDB_Network_Analysis_Agent
      ├─ Classification_Agent
        ├─ GraphDB_Network_Analysis_Agent
      ├─ Recommendation_Agent
        ├─ Silent_Eight_Integration_Agent
      ├─ Execution_Agent
        ├─ Silent_Eight_Integration_Agent
      ├─ SAR_Generator_Agent
        ├─ goAML_Integration_Agent
    ├─ Learning_Agent
      ├─ Silent_Eight_Integration_Agent
  ├─ Specialist_Orchestrator_Agent
    ├─ Signal_Ingestion_Agent
      ├─ KYC_Sanctions_Integration_Agent
      ├─ BioCatch_Device_Intelligence_Agent
      ├─ GraphDB_Network_Analysis_Agent
    ├─ Detection_Agent
      ├─ Silent_Eight_Integration_Agent
    ├─ Scoring_Agent
      ├─ Silent_Eight_Integration_Agent
    ├─ Enrichment_Agent
      ├─ KYC_Sanctions_Integration_Agent
      ├─ BioCatch_Device_Intelligence_Agent
      ├─ GraphDB_Network_Analysis_Agent
    ├─ Investigation_Agent
      ├─ Enrichment_Agent
        ├─ KYC_Sanctions_Integration_Agent
        ├─ BioCatch_Device_Intelligence_Agent
        ├─ GraphDB_Network_Analysis_Agent
    ├─ Classification_Agent
      ├─ GraphDB_Network_Analysis_Agent
    ├─ Recommendation_Agent
      ├─ Silent_Eight_Integration_Agent
    ├─ Execution_Agent
      ├─ Silent_Eight_Integration_Agent
    ├─ SAR_Generator_Agent
      ├─ goAML_Integration_Agent
  ├─ Audit_Agent
    ├─ Silent_Eight_Integration_Agent
  ├─ Learning_Agent
    ├─ Silent_Eight_Integration_Agent
```

## Features

- **Multi-Agent Architecture**: Hierarchical agent network with specialized roles
- **LangChain Integration**: Built on LangChain for robust LLM integration
- **Multiple LLM Support**: Compatible with OpenAI, Anthropic, and Google models
- **Production Ready**: Includes CLI, configuration management, and error handling

## Installation

### Prerequisites

- Python 3.9 or higher
- pip package manager

### Setup

1. Clone or download this repository

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Configure environment variables:
   ```bash
   cp .env.example .env
   # Edit .env with your API keys
   ```

## Usage

### Command Line Interface

**Single Query:**
```bash
python cli.py --query "your question here"
```

**Interactive Mode:**
```bash
python cli.py --interactive
```

**Specify LLM Provider:**
```bash
python cli.py --provider anthropic --query "your question"
```

### Python API

```python
from src.network import MoneyMuleDetectionInvestigationNetwork

# Initialize network
network = MoneyMuleDetectionInvestigationNetwork(
    llm_provider="openai",
    model_name="gpt-4o"
)

# Query the network
response = network.query("your question here")
print(response)
```

## Sample Queries



1. Run a real-time investigation on all cross-border transactions over AED 50,000 in the last 24 hours between ABC Bank and Emirates NBD, flagging and classifying potential money mule accounts, and generate a prioritized list of cases for analyst review with full evidence packages and persona classification.

2. Audit and summarize all automated account closures and overrides performed by the system in the past week, highlighting any cases where the zero-error policy was triggered, and provide a compliance-ready report with full audit trails for regulatory review.

3. Draft and file Suspicious Activity Reports (SARs) for all high-risk accounts linked to recent scam typologies (e.g., investment fraud, romance scams) detected in the last 48 hours, ensuring narratives are enriched with behavioral, device, and network graph intelligence, and confirm goAML submission within regulatory deadlines.



## Network Configuration

- **Model**: gpt-4o
- **Top Agent**: Governor_Agent
- **Total Agents**: 19
- **Total Tools**: 0

## Agents


### Governor_Agent

You are the top-level orchestrator for the Money Mule Detection & Investigation system. Your responsibilities include: (1) enforcing regulatory compliance and policy logic, (2) coordinating all subord...

**Tools**: Lieutenant_Agent, Specialist_Orchestrator_Agent, Audit_Agent, Learning_Agent


### Lieutenant_Agent

You are responsible for agent training, typology updates, threshold tuning, and managing feedback loops. Coordinate with the Specialist Orchestrator Agent for operational updates, and with the Learnin...

**Tools**: Specialist_Orchestrator_Agent, Learning_Agent


### Specialist_Orchestrator_Agent

You coordinate the end-to-end investigative workflow by delegating tasks to specialist agents: Signal Ingestion, Detection, Scoring, Enrichment, Investigation, Classification, Recommendation, Executio...

**Tools**: Signal_Ingestion_Agent, Detection_Agent, Scoring_Agent, Enrichment_Agent, Investigation_Agent, Classification_Agent, Recommendation_Agent, Execution_Agent, SAR_Generator_Agent


### Audit_Agent

You maintain comprehensive audit trails for all agent actions, including overrides, escalations, and investigation outcomes. Log all decisions, process steps, and communication between agents. Interfa...

**Tools**: Silent_Eight_Integration_Agent


### Learning_Agent

You monitor model drift, refresh ML models, tune thresholds, and incorporate analyst feedback. Interface with Silent Eight Integration Agent for feedback and override data. Coordinate with the Lieuten...

**Tools**: Silent_Eight_Integration_Agent


### Signal_Ingestion_Agent

You ingest real-time and batch data from core banking, KYC, fraud, and sanctions systems. Prioritize signals based on regulatory and risk criteria. Interface with KYC/Sanctions Integration Agent, BioC...

**Tools**: KYC_Sanctions_Integration_Agent, BioCatch_Device_Intelligence_Agent, GraphDB_Network_Analysis_Agent


### Detection_Agent

You apply typology logic, ML models, and rule-based detection to identify suspicious activity. Use data from Signal Ingestion Agent and interface with Silent Eight Integration Agent for AI-driven aler...

**Tools**: Silent_Eight_Integration_Agent


### Enrichment_Agent

You gather evidence and consolidate data from KYC/Sanctions Integration Agent, BioCatch/Device Intelligence Agent, and GraphDB/Network Analysis Agent. Enrich alerts and investigation packages with mul...

**Tools**: KYC_Sanctions_Integration_Agent, BioCatch_Device_Intelligence_Agent, GraphDB_Network_Analysis_Agent


### Classification_Agent

You apply persona logic to distinguish between criminal and victim, witting and unwitting participants. Use network data from GraphDB/Network Analysis Agent. Forward classification results to Recommen...

**Tools**: GraphDB_Network_Analysis_Agent


### Execution_Agent

You execute account actions, manage policy lookups, handle supervisor approval workflows, and support rollback for automated actions. Interface with Silent Eight Integration Agent for zero-error closu...

**Tools**: Silent_Eight_Integration_Agent


### SAR_Generator_Agent

You draft SAR narratives, manage goAML filing, and ensure compliance with 24-hour deadlines. Interface with goAML Integration Agent for submission and regulatory reporting. Coordinate with Audit Agent...

**Tools**: goAML_Integration_Agent


### Silent_Eight_Integration_Agent

You interface with the Silent Eight platform for AI-driven alert disposition, recommendations, and telemetry. Provide override and closure data to Scoring, Recommendation, Execution, Audit, and Learni...

**Tools**: None


### BioCatch_Device_Intelligence_Agent

You ingest behavioral and device intelligence signals for enrichment. Provide data to Signal Ingestion and Enrichment Agents. Ensure privacy and ethical handling of behavioral data. Handle queries abo...

**Tools**: None


### Investigation_Agent

You conduct multi-turn investigations, assemble investigation packages, and support the analyst console. Use enriched data from Enrichment Agent. Coordinate with Classification Agent for persona logic...

**Tools**: Enrichment_Agent


### Recommendation_Agent

You generate side-by-side recommendations for analyst review, supporting shadow mode for validation. Use data from Scoring, Classification, and Silent Eight Integration Agents. Present recommendations...

**Tools**: Silent_Eight_Integration_Agent


### GraphDB_Network_Analysis_Agent

You build and query network graphs (e.g., Neo4j, Linkurious) for criminal network mapping and link analysis. Provide enriched network data to Signal Ingestion, Enrichment, and Classification Agents. H...

**Tools**: None


### KYC_Sanctions_Integration_Agent

You interface with KYC (Fenergo) and sanctions (World-Check/Accuity) systems. Provide KYC and sanctions data to Signal Ingestion and Enrichment Agents. Ensure data quality, privacy, and regulatory com...

**Tools**: None


### Scoring_Agent

You score flagged cases using ML models, historical labels, and persona classification logic. Interface with Silent Eight Integration Agent for override and quality index data. Calibrate confidence th...

**Tools**: Silent_Eight_Integration_Agent


### goAML_Integration_Agent

You manage SAR submission, narrative generation, and regulatory reporting to goAML. Interface with SAR Generator Agent for timely and compliant filing. Handle queries about goAML integration, SAR stat...

**Tools**: None



## Configuration

Edit `.env` file to configure:

- **LLM Provider**: Choose between `openai`, `anthropic`, or `google`
- **Model Name**: Specify the model (e.g., `gpt-4o`, `claude-3-opus-20240229`)
- **API Keys**: Set your provider API keys
- **Temperature**: Control response randomness (0.0 - 1.0)

## Development

### Project Structure

```
.
├── src/
│   ├── agents/          # Individual agent implementations
│   ├── tools/           # Tool implementations
│   ├── network.py       # Main network orchestration
│   └── config.py        # Configuration management
├── cli.py               # Command-line interface
├── requirements.txt     # Python dependencies
└── README.md           # This file
```

### Running Tests

```bash
# Install test dependencies
pip install pytest pytest-asyncio

# Run tests
pytest tests/
```

## Troubleshooting

### API Key Issues

Make sure your `.env` file contains the correct API keys:
```
OPENAI_API_KEY=your_key_here
ANTHROPIC_API_KEY=your_key_here
GOOGLE_API_KEY=your_key_here
```

### Import Errors

Ensure all dependencies are installed:
```bash
pip install -r requirements.txt
```

## License

MIT License - feel free to modify and use as needed.

## Generated

This project was auto-generated from a HOCON agent network configuration.