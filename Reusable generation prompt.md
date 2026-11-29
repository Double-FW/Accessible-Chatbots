C24 | Reusable generation prompt

Tags: prompt_template. Dependencies: C00.

Create [design specification / code / both] for [chatbot task and audience].
Stack and installed versions: [values or unknown].
Presentation: [embedded / non-modal / modal; breakpoint differences].
Features: [streaming, cards, files, voice, authentication, handoff, others].
Design system, languages, supported environments and retention: [values].
Use [chatbot_RAG.md](chatbot_RAG.md) as the accessibility specification.
Retrieve C00,C01,C02,C20 plus task/feature chunks; recursively expand dependencies, visiting each ID once.
For a full chatbot follow C23's complete-chatbot route. If retrieval is not
available, apply the whole supplied file. Do not silently drop applicable rules.
State material assumptions. Produce the requested artifact with semantic
components, state transitions, focus/announcement ownership and recovery.
Use tested native patterns and constrained output rendering. Distinguish WCAG
baseline, additional delivery requirements and research targets. Include a
compact chunk-ID acceptance checklist and tests for affected behaviour.
Report executed checks separately from checks still required; never invent
AT results, user validation or conformance. Keep commentary concise; do not
reprint this knowledge base. Ask only about unknowns that block a safe design.
