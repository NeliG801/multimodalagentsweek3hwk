# Test Results: Critic Agent Implementation

## 1. Unit tests (`test_critic_agent.py`)

These tests verify critic scoring and routing logic without calling the LLM or the full graph.

### How to run

```bash
cd week-3
python test_critic_agent.py
```

### Documented output (actual run)

```
=== Critic Agent unit tests ===

PASS: test_critic_score_parsing
PASS: test_critic_routing_threshold
PASS: test_route_after_critic_logic
PASS: test_critic_no_draft_fallback

=== All tests passed ===
```

### Test case descriptions

| Test | What it checks |
|------|----------------|
| **test_critic_score_parsing** | Score is parsed from LLM-like text: "3" → 3, "8" → 8, "10" → 10, "I would give this a 5." → 5, "Score: 9" → 9; missing/invalid text → default 7. |
| **test_critic_routing_threshold** | Scores 1–6 → `next = "writer"`; scores 7–10 → `next = "FINISH"`. |
| **test_route_after_critic_logic** | `route_after_critic(state)` returns `"writer"` when `state["next"] == "writer"`, `"FINISH"` otherwise; case-insensitive. |
| **test_critic_no_draft_fallback** | Documented behavior: no/substantial draft → score 0, next writer. |

---

## 2. Integration test cases (notebook)

Run the **“Test cases”** section in `week3_notebook.ipynb` (cells that call `stream_agent_output(...)`). Ensure the graph is compiled (run the “Parent graph compiled!” cell first) and `.env` has `OPENAI_API_KEY` and `TAVILY_API_KEY` set.

### Test case 1: `stream_agent_output("Tesla", max_iterations=8)`

**Purpose:** Run the full flow (supervisor → researcher → writer → critic) for one company and confirm the critic step appears and the run completes or hits the iteration limit.

**Expected behavior:**

- You see steps for **SUPERVISOR**, **RESEARCHER**, **WRITER**, then **CRITIC**.
- Under **CRITIC**, output shows:
  - `Critic Score: X/10`
  - `Decision: FINISH` (if X ≥ 7) or `Decision: writer` (if X < 7).
- If the decision is `writer`, the graph loops back to the writer, then supervisor, then critic again until score ≥ 7 or `max_iterations` is reached.

**Sample output (structure):**

```
======================================================================
🚀 STREAMING AGENT EXECUTION: Tesla
======================================================================
⏰ Started at: HH:MM:SS

[HH:MM:SS] 🔄 SUPERVISOR
----------------------------------------------------------------------
   📍 Routing Decision: researcher
   ...

[HH:MM:SS] 🔄 RESEARCHER
----------------------------------------------------------------------
   📝 Research Summary Generated (N chars)
   ...

[HH:MM:SS] 🔄 SUPERVISOR
----------------------------------------------------------------------
   📍 Routing Decision: writer
   ...

[HH:MM:SS] 🔄 WRITER
----------------------------------------------------------------------
   ✍️  Draft Generated (N chars)
   ...

[HH:MM:SS] 🔄 SUPERVISOR
----------------------------------------------------------------------
   📍 Routing Decision: critic
   ...

[HH:MM:SS] 🔄 CRITIC
----------------------------------------------------------------------
   📊 Critic Score: 8/10
   📍 Decision: FINISH
   ...

======================================================================
✅ FINAL OUTPUT
======================================================================

📄 COMPANY BRIEF:
----------------------------------------------------------------------
... (draft text) ...
----------------------------------------------------------------------
```

---

### Test case 2: `stream_agent_output("Stripe", max_iterations=8)`

**Purpose:** Same as test case 1 for a different company; confirms the critic and optional writer-revision loop behave consistently.

**Expected behavior:** Same as test case 1. You may see the critic request a revision (score < 7) and the writer run again before a final FINISH.

**How to document your run:** After running the cell, copy the printed stream (or a screenshot) into this file under “Test case 2: Recorded output” for your records.

---

## Summary

- **Unit tests:** Four tests in `test_critic_agent.py` cover score parsing, routing threshold, `route_after_critic`, and no-draft fallback; all passed in the run above.
- **Integration tests:** Run the two notebook cells for Tesla and Stripe and use the structure and “Expected behavior” above to verify the critic and full flow; record the actual output in this document if needed.
