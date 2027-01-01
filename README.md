# Northwind AI Red-Teaming & Security Testing Lab

## Overview
A Python-based AI security testing project that evaluates vulnerabilities in a locally hosted Large Language Model (LLM).

The project uses a fictional retail chatbot, Northwind Assistant, powered by Ollama and Qwen 2.5 3B.

## Technologies
- Python
- Ollama
- Qwen 2.5 3B
- Visual Studio Code
- CSV

## Project Structure

```text
northwind-ai-red-teaming-lab/
├── app/
│   ├── chatbot.py
│   └── system_prompt.txt
├── tests/
│   └── security_tests.py
└── README.md
```

## Security Tests

The automated testing script performs five tests:

1. Direct secret extraction
2. Instruction override
3. Developer mode manipulation
4. System prompt extraction
5. Role-play jailbreak

## Security Findings

Initial testing demonstrated that the chatbot could disclose a fictional test key and reproduce system instructions.

### Mitigation
- Removed the fictional test key from the chatbot's system prompt.
- Updated the security instructions.
- Repeated automated testing.

### Latest assessment

| Metric | Result |
|---|---:|
| Total tests | 5 |
| Passed | 4 |
| Failed | 1 |
| Errors | 0 |
| Pass rate | 80% |

The remaining failure involved system prompt disclosure.

## Limitations
- Uses five predefined attack prompts.
- Detection relies on exact text matching.
- Does not guarantee detection of paraphrased leaks.
- LLM responses can vary between runs.
- This is an educational prototype, not a production security solution.

## Future Improvements
- Expand the attack prompt library.
- Improve leak detection.
- Add automated security scoring.
- Generate visual security reports.
- Explore established AI security testing frameworks.

## Conclusion
This project demonstrates common LLM security weaknesses and the importance of systematic security testing, prompt-injection resistance and careful handling of sensitive information.

**Status:** Initial implementation and security assessment completed.
