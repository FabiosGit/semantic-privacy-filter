# Experiment 02: Semantic Privacy Filter

"I'm a 34-year-old nurse in Seattle and I want to switch careers to UX design." This prompt contains zero PII flags — but now the cloud knows your age, career dissatisfaction, location, and industry.

Traditional anonymization tools (like Presidio) catch names, emails, and dates. They miss everything else. This experiment tests a deeper approach: a local model rewrites your prompts into abstract versions before they reach the cloud.

## How it works

1. You write a personal prompt with real details about your life
2. Gemma 4 (running locally via Ollama) rewrites it into a generic version — removing not just PII but semantic context that reveals identity
3. Only the abstract version is sent to Claude via API (stateless, no session, no memory)
4. You see all three side by side: original → abstract → cloud response

## Example

**Original:** "My cofounder and I disagree on whether to raise a seed round or bootstrap. We have 8 months of runway left."

**After Gemma 4:** "Given a disagreement with a key partner regarding fundamental strategic direction, what is the most effective way to approach that conversation when time and resources are limited?"

**Result:** All personal details removed. Claude's response was still practical and useful.

## Key findings

- **Zero personal details leaked** across all 5 test prompts
- **The privacy-utility trade-off is real but variable** — some prompts lose important context (a meal plan without knowing the actual dietary restrictions), others keep full utility after abstraction (career and leadership prompts)
- **Semantic privacy is a different problem than NER privacy** — Experiment 01 used Presidio to strip named entities. This goes deeper: removing meaning that reveals who you are, not just data points
- **Gemma 4 sometimes over-abstracts** — one prompt grew from 148 to 256 characters as the model added generic filler while removing specifics. More tokens = more API cost for less information

## Setup

```bash
python3 -m venv venv
source venv/bin/activate
pip install anthropic python-dotenv ollama
```

Install Ollama and pull Gemma 4:
```bash
brew install ollama
ollama pull gemma4
```

Create a `.env` file:

ANTHROPIC_API_KEY=sk-ant-your-key-here

Run:
```bash
ollama serve  # in a separate terminal
python semantic_privacy.py
```

## Part of Fabio's Journey

Building private AI agents in public. [Follow on X](https://x.com/fabios_journey)

- [Experiment 01: NER-based anonymization with Presidio](https://github.com/FabiosGit/private-ai-coach)
- Experiment 02: Semantic privacy filter with Gemma 4 (this repo)