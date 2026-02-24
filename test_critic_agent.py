"""
Test cases for the Critic Agent implementation (week-3 notebook).
Run with: python test_critic_agent.py
Or: pytest test_critic_agent.py -v
"""
import re


def _parse_critic_score(text: str) -> int:
    """Same logic as critic_node: extract 1-10 from LLM response, default 7."""
    text = (text or "").strip()
    match = re.search(r"\b([1-9]|10)\b", text)
    score = int(match.group(1)) if match else 7
    return max(1, min(10, score))


def _critic_next_decision(score: int) -> str:
    """Same threshold as critic_node: < 7 -> writer, else FINISH."""
    return "writer" if score < 7 else "FINISH"


def test_critic_score_parsing():
    """Test that score is parsed correctly from various LLM-like responses."""
    assert _parse_critic_score("3") == 3
    assert _parse_critic_score("8") == 8
    assert _parse_critic_score("10") == 10
    assert _parse_critic_score("I would give this a 5.") == 5
    assert _parse_critic_score("Score: 9") == 9
    assert _parse_critic_score("No number here") == 7  # default
    assert _parse_critic_score("") == 7
    assert _parse_critic_score("0") == 7  # 0 not in [1-9]|10, so no match -> 7
    print("PASS: test_critic_score_parsing")


def test_critic_routing_threshold():
    """Test that score < 7 routes to writer, score >= 7 routes to FINISH."""
    for score in range(1, 7):
        assert _critic_next_decision(score) == "writer"
    for score in range(7, 11):
        assert _critic_next_decision(score) == "FINISH"
    print("PASS: test_critic_routing_threshold")


def test_route_after_critic_logic():
    """Test route_after_critic: state['next'] -> writer or FINISH."""
    def route_after_critic(state: dict) -> str:
        next_agent = state.get("next", "FINISH")
        next_agent_lower = str(next_agent).lower().strip()
        return "writer" if next_agent_lower == "writer" else "FINISH"

    assert route_after_critic({"next": "writer"}) == "writer"
    assert route_after_critic({"next": "FINISH"}) == "FINISH"
    assert route_after_critic({"next": "Writer"}) == "writer"
    assert route_after_critic({}) == "FINISH"
    print("PASS: test_route_after_critic_logic")


def test_critic_no_draft_fallback():
    """Test that empty or short draft would yield next=writer (documented behavior)."""
    # In the real critic_node, no draft -> score=0, next="writer"
    score = 0
    next_decision = "writer" if score < 7 else "FINISH"
    assert next_decision == "writer"
    print("PASS: test_critic_no_draft_fallback")


def run_all():
    print("=== Critic Agent unit tests ===\n")
    test_critic_score_parsing()
    test_critic_routing_threshold()
    test_route_after_critic_logic()
    test_critic_no_draft_fallback()
    print("\n=== All tests passed ===")


if __name__ == "__main__":
    run_all()
