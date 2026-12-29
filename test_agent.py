import pytest
import agent

GOLDEN = [
    ("how do I reset my VPN password", "vpn"),
    ("how to apply for leave in HR portal", "leave"),
    ("my laptop needs a hardware ticket", "laptop"),
    ("what is the cafeteria menu today", None),
]

@pytest.mark.parametrize("question,expected", GOLDEN)
def test_golden(question, expected):
    assert agent.app.invoke({"question": question})["doc_id"] == expected

def test_tool_failure_escalates(monkeypatch):
    def fail(_):
        raise ConnectionError
    monkeypatch.setattr(agent, "search", fail)
    assert "Escalated" in agent.app.invoke({"question": "vpn"})["answer"]
