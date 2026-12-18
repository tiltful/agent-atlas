# History-informed capability discovery

Use this workflow when a user explicitly asks the agent to infer useful skills, tools, or workflows from prior conversations or work history.

Conversation history is an optional source of task evidence. It is not a requirement for using Atlas, and it must never be treated as blanket permission to inspect every conversation or connected account.

## 1. Establish scope and access

- Confirm that the user wants history-based analysis. A request to assess a project alone does not authorize searching unrelated personal conversations.
- Use only history the active host actually makes available and the scope the user authorized (for example, this conversation, a named project thread, or a stated date range).
- Do not claim access to chats, files, or accounts that are not available. Ask for an export or selected excerpts only if they are necessary and the user wants to provide them.
- Prefer summaries and recurring work patterns over copying raw conversation text.
- Do not put private transcripts, personal identifiers, credentials, private project details, or sensitive personal information into the Atlas repository or catalog. Keep user-specific findings in the current response or an explicitly approved private project artifact.

## 2. Extract capability signals, not a biography

Look for repeated or clearly planned workflows, such as:

- Tasks the user returns to across separate sessions.
- Multi-step processes that repeatedly require research, implementation, testing, or operational follow-through.
- Friction points where the agent lacks current documentation, repository access, browser control, domain expertise, or a repeatable procedure.
- Work the user explicitly says they want to automate or delegate in the future.
- Existing skills, scripts, connectors, and conventions that already solve part of the workflow.

For each signal, record a short, non-sensitive description, approximate recurrence (one-off, recurring, or explicitly planned), confidence, and the task outcome. Do not infer a need solely from a topic mention, a single hypothetical question, or a one-time curiosity.

Separate:
- **Recurring workflow** — a repeated process with stable steps; a good skill/workflow candidate.
- **Project knowledge** — durable architecture, commands, constraints, or conventions; usually belongs in project instructions or documentation, not a generic skill.
- **External access need** — live data or actions in another service; may require a connector, API, MCP server, or CLI rather than a skill.
- **Agent-host capability** — native feature, hook, subagent, memory, or permission surface; check the exact host before proposing an external package.
- **One-off task** — solve directly; do not create a reusable component without evidence of reuse.

## 3. Map signals to capability gaps

For each candidate workflow:

1. Describe the intended outcome independently of any product or skill name.
2. Map it to existing IDs in `registry/capabilities.json`; propose a new capability ID only if the vocabulary genuinely lacks one.
3. Check what the active agent already provides natively.
4. Inspect the user's existing project instructions, installed skills, agents, MCP servers, connectors, scripts, and workflows where authorized.
5. Identify the smallest missing capability and the correct integration form using the decision table in the consumption protocol.
6. Search Atlas and the wider ecosystem. Verify candidates against canonical, current upstream sources; do not treat history mentions, marketplace popularity, or a registry match as proof of suitability.

## 4. Prioritize without overfitting

Recommend a candidate only when it has a clear expected benefit. Consider recurrence, user-stated intent, time or quality saved, confidence, setup/maintenance cost, compatibility, security, and overlap.

Use these labels:
- **Strong candidate** — recurring or explicitly planned workflow, clear gap, low ambiguity.
- **Worth exploring** — plausible repeated need, but host capability or candidate fit is not yet established.
- **Do not add** — one-off curiosity, already covered natively, project-specific knowledge better stored elsewhere, or benefit does not justify maintenance.

Do not turn every interest into a skill. Prefer a small set of high-leverage procedures over a large collection of shallow topic prompts.

## 5. Return a reviewable proposal

For each recommended item, report:

| Field | What to include |
| --- | --- |
| Workflow | Concise, non-sensitive description of the repeated task |
| Evidence | Recurrence class and brief examples; avoid verbatim private excerpts |
| Gap | What the current agent/project cannot reliably do |
| Best form | Skill, project instruction, agent, MCP/connector, hook, script, or no addition |
| Candidate | Exact upstream source, or state that discovery is still needed |
| Value | Expected benefit and why it is worth maintaining |
| Risks | Compatibility, permissions, data exposure, license, maintenance, uncertainty |
| Decision | Strong candidate, worth exploring, or do not add |

Group related tasks into one coherent skill only when they share a stable procedure. Split skills when their triggers, dependencies, permissions, or users differ materially.

Ask the user to confirm the proposed priorities before creating or installing anything. Adding a candidate to Atlas is separate from installing it into the user's environment.

## 6. Keep the process repeatable

When useful, rerun the analysis after a meaningful change in the user's projects or workflows. Compare with the previous approved gap report, remove obsolete recommendations, and avoid re-proposing rejected items without new evidence.

The durable output should normally be a concise gap report, not a stored transcript. If the user wants a persistent personal capability profile, keep it in a private, user-controlled location and record only the minimum information necessary.
