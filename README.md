# Email Triage Decision Engine (LLM-based)

This project is a small, focused experiment to understand how **agentic decision systems** work at a fundamental level using LLMs.

Instead of building a full “AI agent” with tools and workflows, this project focuses on a **single responsibility**:
turning unstructured email text into a **structured, machine-readable decision**.

---

## What it does

Given an email as input, the system outputs a strict JSON object containing:

- `intent` (e.g. meeting, invoice, spam)
- `urgency` (low / medium / high)
- `recommended_action` (reply / schedule / ignore)
- `reasoning_summary` (short explanation)

Example output:

```json
{
  "intent": "meeting",
  "urgency": "high",
  "recommended_action": "schedule",
  "reasoning_summary": "Email requests a meeting within a specific time window."
}
