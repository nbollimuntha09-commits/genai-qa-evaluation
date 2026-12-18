# GenAI QE Evaluation Framework

Self-directed Quality Engineering project to test a RAG-based chatbot for Insurance Policy Q&A.

## What I Tested
- Hallucination - Does answer add facts not in source?
- Groundedness - Is every fact supported by source doc?
- Citation Accuracy - Is citation correct?
- Answer Consistency - Same question 3x, does answer stay stable?

## Files
- `golden_dataset.csv` - 10 questions with expected answer + source
- `llm_as_judge.py` - LLM-as-Judge rubric scoring (1-5)
- `test_llm_evaluation.py` - Pytest tests for groundedness, citation, hallucination

## How to Run
pip install pytest
pytest test_llm_evaluation.py -v

## Tools Used
Python, Pytest, SQL, GitHub Actions

## Results
![Test results](Results.png)
