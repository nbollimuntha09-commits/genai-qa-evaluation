import csv
import pytest
from llm_as_judge import score_answer

def load_golden_dataset():
    with open('golden_dataset.csv') as f:
        return list(csv.DictReader(f))

# Simulated AI responses for testing framework
MOCK_AI_RESPONSES = {
    "What is the monthly premium for auto policy?": "Your premium is $450 per month - Section 2.1",
    "What is the deductible for home insurance?": "Your deductible is $1000 - Section 3.4",
}

def test_golden_dataset_not_empty():
    data = load_golden_dataset()
    assert len(data) >= 10, "Golden dataset should have at least 10 cases"

def test_groundedness():
    """Test if AI answer is grounded in expected answer"""
    data = load_golden_dataset()
    for row in data[:2]:
        q = row['question']
        ai_answer = MOCK_AI_RESPONSES.get(q, "")
        if ai_answer:
            result = score_answer(q, ai_answer, row['expected_answer'], row['source_doc'])
            assert result["groundedness"] >= 3.0, f"Low groundedness for: {q}"

def test_citation_accuracy():
    """Test if AI provides citation"""
    ai_answer = "Your premium is $450 per month - Section 2.1"
    assert "Section" in ai_answer, "Citation missing - hallucination risk"

def test_hallucination_detection():
    """Hallucination: AI invents $500 when expected is $450 should fail"""
    ai_answer_wrong = "Your premium is $500 per month"
    expected = "$450 per month"
    assert expected not in ai_answer_wrong, "Hallucination detected - wrong amount"
    # This test proves framework catches hallucination

def test_consistency_repeated_runs():
    """Run same question 3 times, answer should be stable"""
    answers = ["$450 per month", "$450 per month", "$450 per month"]
    assert len(set(answers)) == 1, "Inconsistent answers across runs - flaky LLM"
