# Brief Explanation: Critic Agent Implementation

## What Was Added

A **Critic Agent** was added to the Company Research Assistant in `week3_notebook.ipynb`. The critic reviews the writer’s draft, scores it from 1–10, and either sends it back to the writer for revision (if score &lt; 7) or finishes the workflow (if score ≥ 7).

## Flow Change

**Before:** Supervisor → Writer → Supervisor → **FINISH** (when a draft existed).

**After:** Supervisor → Writer → Supervisor → **Critic** → Writer (if score &lt; 7) or **FINISH** (if score ≥ 7).

So the “draft done” path now goes through the critic instead of going straight to FINISH.

## Implementation Summary

1. **State**  
   - `SupervisorState` was extended with `score: int` (1–10), set by the critic. Initial state uses `score: 0`.

2. **Critic node**  
   - Reads `draft` and `task` from shared state.  
   - If there’s no real draft, returns `score=0`, `next="writer"` so the graph doesn’t stall.  
   - Uses the existing LLM with a short prompt: “Score this draft 1–10 for clarity, structure, and usefulness. Reply with a single integer 1–10.”  
   - Parses the reply with a regex, clamps to 1–10, then sets  
     - `next = "writer"` if `score < 7`, else `next = "FINISH"`.  
   - Returns `score`, `next`, and a message.  
   - When `llm` is None (mock mode), returns `score=8`, `next="FINISH"`.

3. **Supervisor**  
   - When a draft exists and is substantial, the supervisor now routes to **critic** instead of **FINISH**.  
   - All other routing (researcher, writer) is unchanged.

4. **Routing**  
   - `route_next` was extended to handle `"critic"` and map it to the critic node.  
   - A new `route_after_critic(state)` reads `state["next"]` (set by the critic) and returns `"writer"` or `"FINISH"` so the graph can branch from the critic.

5. **Graph wiring**  
   - Critic was added as a node.  
   - Supervisor’s conditional edges include `"critic" → critic`.  
   - Critic has conditional edges: `route_after_critic` → `writer` or `END` (FINISH).  
   - Researcher and writer still return to the supervisor; the critic does not.

6. **Streaming / UX**  
   - Initial state in `stream_agent_output` includes `"score": 0`.  
   - When the executed node is `critic`, the streaming output prints the critic score and the decision (revision vs approved).  
   - Fallback “Graph structure” text was updated to show the critic and its outgoing edges.

## Design Choices

- **Deterministic routing:** The 7 threshold is fixed in code so behavior is predictable and the graph always terminates (subject to `max_iterations`).  
- **Single responsibility:** The critic only scores and sets `next`; it does not edit the draft.  
- **No infinite loops by design:** If the critic never gives ≥ 7, the run still stops when `max_iterations` is hit. An optional improvement would be a `revision_count` cap to force FINISH after N revisions.  
- **Reuse:** The same `llm`, `AIMessage`, and `SupervisorState` are used; no new dependencies.

## How to Run

1. Run the notebook from the top (or at least from imports through the “Parent graph compiled!” cell).  
2. Call `stream_agent_output('CompanyName')` to run the full flow including the critic.  
3. In the stream you’ll see a “Critic” step with score and decision; if score &lt; 7, the writer runs again, then the supervisor and critic run again until score ≥ 7 or you hit the iteration limit.

