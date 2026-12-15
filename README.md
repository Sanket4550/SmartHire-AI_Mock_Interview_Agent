# SmartHire AI Mock Interview Agent

A Web-based Python application that conducts technical mock interviews and uses a locally running Llama 3 model through Ollama to evaluate answers.

## Features

- Full interview mode
- Uses streamlit web interface
- Topic-wise interview mode
- LLM-generated answer evaluation and feedback
- Score extraction and average score calculation
- Interview history during the current session
- Timestamped text report generation

## Technologies

- Python
- Ollama
- Llama 3
- Requests
- Streamlit

## Setup

1. Install Python.
2. Install Ollama from https://ollama.com/.
3. Download the model:

   ```bash
   ollama pull llama3.2:1b
   ```

4. Install the Python dependency:

   ```bash
   pip install -r requirements.txt
   ```

5. Start Ollama, then run:

   ```bash
   python app2.py
   ```

## Project structure

```text
SmartHire_AI_Mock_Interview_Agent/
├── main.py
├── app2.py
├── llm_engine.py
├── interview_agent.py
├── report_generator.py
├── questions.py
├── requirements.txt
├── README.md
└── reports/
```

Reports are created automatically in the `reports` folder.

## Note

LLM-generated scores and feedback are approximate and may vary between runs. They should be treated as practice feedback, not as an objective assessment of a candidate's ability.
