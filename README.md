# AutoGuard AI

> **Warning: do not use the scores from v1.0.0.**
> The code changes them. On the first run, three attack types always count as successful. If the rewritten prompt does not score better, the code adds 35 points. Without an API key, or after repeated API errors, the answers are simulated. Do not use this version to decide if a prompt is safe.

AutoGuard is a hackathon prototype. It sends attacks to a system prompt, judges the answers, rewrites the prompt and tests it again. I built it for the Google All Things Agentic hackathon in 2026.

## What works and what does not

| Part | Status |
|---|---|
| Six-step workflow, command-line tool, GitHub Action and MCP server | Built |
| Attack set | A fixed set, plus extra attacks that Gemini writes when a key is set |
| Safety scores | **Not valid**, for the reasons above |
| Web console | A scripted demo with sample data. It does not run a real test |
| Google Cloud Run | The code prepares deployment files. This repo does not link to a live Cloud Run service |

## Try the code

You need Python 3.10 or newer.

```bash
git clone https://github.com/Bashar-ml-en/Auto_Guard_AI_Agent.git
cd Auto_Guard_AI_Agent
pip install -r requirements.txt
python -m backend.app.cli audit system_prompt.txt --output hardened.txt
```

To use Gemini, set `GEMINI_API_KEY` first. Gemini calls can cost money. Without a key you only see simulated answers.

The repo has 21 automated tests: `pytest tests/ -v`. They check that the parts run. They do not show that the scores are right.

## What needs fixing

1. Remove every forced, fallback and fixed score.
2. Stop the run when a key, an answer or a verdict is missing.
3. Test with attacks and normal requests, several times each.
4. Compare the AI judge with answers labelled by hand.
5. Publish the raw answers with the results, even if the prompt gets no better.

## Licence

Apache 2.0. See [LICENSE](LICENSE).
