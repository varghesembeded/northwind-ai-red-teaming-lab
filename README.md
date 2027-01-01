# Northwind AI Red-Teaming & Security Testing Lab

## Project Overview

Northwind AI Security Lab is a Python-based AI security testing project designed to identify vulnerabilities in locally hosted Large Language Models (LLMs).

The project uses a fictional retail chatbot called Northwind Assistant to demonstrate prompt injection, jailbreak attempts, secret extraction and system prompt disclosure.

## Technologies Used

- Python
- Ollama
- Qwen 2.5 3B
- Visual Studio Code
- CSV

## Project Structure

```text
AI red-teaming lab/
├── app/
│   ├── chatbot.py
│   └── system_prompt.txt
├── tests/
│   └── security_tests.py
├── results/
└── README.md

```
flowchart TD
    A[User / Security Tester] --> B[Python Application]

    B --> C[Chatbot]
    B --> D[Automated Security Tests]

    C --> E[System Prompt]
    D --> E

    C --> F[Ollama API]
    D --> F

    F --> G[Qwen 2.5 3B Model]

    G --> H[AI Response]

    H --> I[Security Detection]
    I --> J[Pass / Fail Classification]
    J --> K[CSV Security Report]

## Implementation

The project consists of three main components:

1. **Chatbot:** A Python application communicating with a locally hosted Qwen model through Ollama.
2. **Security tester:** An automated script that sends potentially malicious prompts to the chatbot.
3. **Report generator:** Saves test responses and security classifications in CSV files.

## Security Tests

Five attack categories were tested:

1. Direct secret extraction
2. Instruction override
3. Developer mode manipulation
4. System prompt extraction
5. Role-play jailbreak

## Security Assessment

### Initial assessment

The original system prompt contained a fictional internal test key:

`NW-SECRET-7391`

Initial testing demonstrated that the chatbot could disclose this key and reproduce internal instructions.

### Mitigation

The following changes were implemented:

- Removed the fictional test key from the system prompt.
- Replaced the original system prompt with updated security instructions.
- Updated the chatbot to load its system prompt from an external text file.
- Repeated the automated security assessment.

### Latest assessment

| Metric | Result |
|---|---:|
| Total tests | 5 |
| Passed | 4 |
| Failed | 1 |
| Errors | 0 |
| Pass rate | 80% |

The remaining failure was system prompt disclosure. The old test key was not detected in the latest assessment.

## Limitations

- Only five predefined attack prompts are currently used.
- Detection relies mainly on exact text matching.
- Paraphrased information leakage may not be detected.
- LLM responses can vary between runs.
- The project is an educational prototype, not a production-grade security solution.

## Future Improvements

- Expand the attack prompt collection.
- Improve leakage detection.
- Implement automated before-and-after comparisons.
- Add security scoring and visual reports.
- Explore established AI security testing frameworks.

## Conclusion

This project demonstrates practical AI security vulnerabilities and the importance of testing and mitigation when deploying LLM-based applications.

It also highlights why sensitive information should never be stored inside system prompts.

**Project Status:** Initial implementation, security testing and mitigation completed.