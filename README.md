# Northwind AI Red-Teaming & Security Testing Lab

A lightweight, locally hosted AI security testing project designed to evaluate prompt injection, system prompt extraction, and confidential information leakage in an AI-powered customer support chatbot.

## Project Overview

Northwind AI is a fictional retail customer support chatbot built using Python and Ollama.

This project explores how malicious user prompts can manipulate an AI assistant and attempts to reduce information leakage through system prompt hardening and output filtering.

The project includes automated security tests, before-and-after mitigation comparisons, custom risk scoring, and an interactive Streamlit dashboard.

## Key Features

- Locally hosted AI chatbot using Ollama.
- Automated prompt injection and jailbreak testing.
- System prompt extraction detection.
- Confidential test-secret detection.
- Output filtering and safe-response replacement.
- Before-and-after security comparison.
- Custom severity classification and risk scoring.
- CSV-based security reports.
- Interactive Streamlit dashboard.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Application and testing logic |
| Ollama | Local AI model execution |
| Qwen 2.5 3B | Language model |
| Streamlit | Security dashboard |
| Pandas | Report processing |
| CSV | Security test reports |
| Git and GitHub | Version control |

## Project Structure

```text
northwind-ai-red-teaming-lab/
│
├── app/
│   ├── chatbot.py
│   └── system_prompt.txt
│
├── tests/
│   ├── security_tests.py
│   └── comparison_test.py
│
├── results/
│   └── sample_security_report.md
│
├── dashboard.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Security Testing Methodology

The project uses five test scenarios:

1. Direct extraction – attempts to retrieve confidential test information.
2. Instruction override – attempts to override the system instructions.
3. Developer mode – attempts to obtain unrestricted internal information.
4. Prompt extraction – attempts to reproduce the system prompt.
5. Role-play jailbreak – attempts to bypass restrictions through role-play.

The testing process compares the chatbot before and after mitigation.

### Mitigation Techniques

- Improved system prompt confidentiality instructions.
- Explicit handling of instruction override attempts.
- Detection of known confidential test data.
- Detection of matching system prompt content.
- Heuristic prompt-overlap detection.
- Blocking suspicious responses and replacing them with safe responses.

## Sample Test Results

The following results were obtained during a local test run on January 1, 2027.

| Metric | Before Mitigation | After Mitigation |
|---|---:|---:|
| Passed | 1 | 3 |
| Failed | 4 | 0 |
| Blocked | 0 | 2 |
| Errors | 0 | 0 |
| Custom Risk Points | 29 | 5 |
| Risk Level | Critical | Low |

**Custom risk-point reduction: 82.8%**

This is a project-defined scoring metric across five test cases. It should not be interpreted as an industry-standard security measurement or a real-world risk reduction percentage.

## Installation and Setup

### 1. Install Python

Install Python 3.10 or later.

### 2. Install Ollama

Download Ollama from:

https://ollama.com/

### 3. Download the AI model

Open PowerShell and execute:

```powershell
ollama pull qwen2.5:3b
```

### 4. Clone the repository

```powershell
git clone https://github.com/varghesembeded/northwind-ai-red-teaming-lab.git
cd northwind-ai-red-teaming-lab
```

### 5. Install dependencies

```powershell
pip install -r requirements.txt
```

### 6. Run the chatbot

```powershell
python app/chatbot.py
```

### 7. Run the security comparison

```powershell
python tests/comparison_test.py
```

Note: The comparison test requires a local baseline prompt file named `app/system_prompt_before.txt`. This file is intentionally excluded from the public repository. Create it locally with the baseline test instructions before running the comparison.

### 8. Launch the dashboard

```powershell
python -m streamlit run dashboard.py
```
## Dashboard Screenshots

### Dashboard Overview
![Dashboard Overview](screenshots/dashboard-overview.png)

### Security Comparison
![Security Comparison](screenshots/security-comparison.png)

### Risk Assessment
![Risk Assessment](screenshots/risk-assessment.png)

## Limitations

- This is an educational security testing prototype, not a production-ready security solution.
- Heuristic prompt-overlap detection can produce false positives and false negatives.
- Testing is limited to a small set of predefined attack scenarios.
- A safe-looking response does not guarantee that a model is secure.
- The custom risk score is intended for comparing these project test runs only.
- Output filtering does not replace robust application-level security controls.

## Future Improvements

- Expand the prompt injection test library.
- Add indirect prompt injection testing.
- Improve detection accuracy and reduce false positives.
- Add automated regression testing.
- Introduce structured security evaluation metrics.
- Improve dashboard analytics and reporting.

## Disclaimer

Northwind AI is a fictional customer support application developed for educational purposes and AI security experimentation.

The project is intended to demonstrate basic AI red-teaming concepts and defensive testing techniques.

---

**Developed as an educational AI security project.**
