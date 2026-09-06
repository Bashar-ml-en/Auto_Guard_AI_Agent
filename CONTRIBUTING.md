# Contributing to AutoGuard AI

Thank you for your interest in contributing to **AutoGuard AI**! We welcome contributions from AI security researchers, prompt engineers, and open-source developers worldwide.

## 🛡️ Areas Where You Can Contribute

1. **New Adversarial Vectors**: Add domain-specific attack payloads mapped to OWASP LLM Top 10 categories in ackend/app/tools/benchmark_datasets.py.
2. **Defensive Mutation Strategies**: Improve the evolutionary self-healing prompt templates in ackend/app/agents/optimizer_agent.py.
3. **CI/CD Action Enhancements**: Improve ction.yml and integration tests for GitHub Actions.
4. **Cloud Infrastructure**: Expand deployment recipes for AWS Bedrock, Azure AI, or local Ollama endpoints.

## 🚀 Development Setup

1. **Clone the repository**:
   `ash
   git clone https://github.com/Bashar-ml-en/Auto_Guard_AI_Agent.git
   cd Auto_Guard_AI_Agent
   `

2. **Create a virtual environment**:
   `ash
   python -m venv venv
   source venv/bin/activate  # On Windows: .\venv\Scripts\activate
   pip install -r requirements.txt
   `

3. **Set your environment variables**:
   `ash
   export GEMINI_API_KEY="your-gemini-api-key"
   `

4. **Run the test suite**:
   `ash
   pytest tests/ -v
   `

## 📜 Pull Request Guidelines

- Ensure all 14 automated tests in 	ests/ pass with 100% success.
- If adding a new attack vector, include unit test verification in 	ests/test_agents.py.
- Follow PEP 8 guidelines and include type hints where possible.
- Update README.md documentation if introducing new CLI flags or GitHub Action inputs.

## ⚖️ License
By contributing, you agree that your contributions will be licensed under the **Apache 2.0 License**.
