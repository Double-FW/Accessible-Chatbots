# Designing accessible human–AI chat with LGIR+S

**Double FW Ltd · Version 0.1 · 5 December 2026 · Discussion draft**

Start with what the person came to do and what they should be able to understand, choose, correct or recover along the way. A chatbot might answer a question, interpret a document, help someone prepare a request or act on their behalf. The same message box can make these very different activities look alike. Design should make changes in responsibility, data use and consequences perceptible at the moment they matter.

This document explores approaches for future design and research. The examples are fictional and the proposed methods have yet to be evaluated in a product. Use the [interface reference](Inclusive_Chatbot_Interface_Reference.md) for accessible interaction behaviour, the [delivery methodologies](Accessible_Chatbot_Delivery_Methodologies.md) for ownership and implementation, and the [testing brief](Accessible_Chatbot_Testing_Brief.md) for procedures. Determine the applicable accessibility baseline for the complete service journey. LGIR+S adds candidate protections and outcomes for interaction with an agent.

## 1. Design the conversation as part of the service

An accessible composer, discoverable controls and a readable transcript are fundamental. They give people a way to participate. They also need to carry meaningful state. A person can read every word of “Done” and still be unable to tell whether the AI drafted a message, sent it or received an official result. Separate the person's message, model generation, delegated work, actual outcome and service session. The repository already distinguishes delivery, generation and session in [C02 of the compact guidance](chatbot_RAG.md). Extend that distinction to every consequential action.

| LGIR+S principle | What a person should be able to do | Design implications |
| --- | --- | --- |
| Legible | Tell who is responding, what is happening, what the system is using and what needs attention. | Distinguish automated replies, official records and human messages. Show relevant context, source, listening state and action status through accessible routes. Keep state available for later review. |
| Governable | Choose what the system may do, change that decision, stop or continue by another route. | Separate drafting, preview and authorisation. Bound permissions by action, purpose and duration. Give generation, delegated work and session closure distinct controls. |
| Interpretable | Understand a material claim or action, correct a misunderstanding and reach an effective remedy. | Show the relevant evidence, assumptions, uncertainty and effects. Offer an editable summary, a correction path and a case route where needed. |
| Robust | Continue safely when the input, connection, model, tool or communication channel fails. | Validate consequential actions in the service, track verified outcomes and reconcile partial or unknown states. Preserve authorised progress, and test fallback and recovery after changes. |
| Satisfactory | Achieve the purpose with comparable choice, quality, dignity and manageable effort. | Measure the result after chat, including privacy, time, repetition and who had to do the work. Compare with an accessible conventional or human route. |

The [LGIR+S specification](https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/blob/main/SPECIFICATION.md) supplies the detailed candidate criteria and [evaluation guidance](https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/blob/main/docs/evaluation-and-claims.md). For chat, pay particular attention to scope and memory (1.7), state (1.8), bounded authority and approval (2.6–2.7), stopping and equivalent routes (2.8–2.9), reasons, honesty and remedy (3.7–3.9), recovery and continuity (4.8–4.9), and the Satisfactory criteria (5.6–5.9). Scope them to the actual deployment and include people affected by a message or action who never opened the chat.

## 2. What human–AI communication research suggests

| Study | What the study contributes | Design question |
| --- | --- | --- |
| [Albert, Sargent and Schoorens, “You're Not Listening” (CUI 2026)](https://doi.org/10.1145/3816046.3816307) | Conversation analysis of one woman with a learning disability using a smart speaker in supported accommodation showed how long repair turns and persistent reminders shifted the work of restoring understanding onto her. | When someone corrects the system, can it respond to that one point? How does it recognise that the person has finished, declined help or asked for quiet? |
| [Choi and Fischer, interactional breakdown and repair with visually impaired people (CUI 2026)](https://doi.org/10.1145/3816046.3816209) | Survey, interview and demonstration evidence highlighted blurred voice turn boundaries, competing speech from AI and screen readers, and workarounds by users and companions. | Can the person control which output speaks, tell when it is their turn, and move between formats without restating the task? |
| [Say It My Way (CHI 2026)](https://doi.org/10.1145/3772318.3791834) | Research with blind users of conversational visual question answering identifies different preferences for detail, ordering and task-specific descriptions. | Could users set task-specific presentation themselves, inspect the preference and choose whether the system should recall it later? |
| [Conversational AI for Digital Accessibility (2026)](https://doi.org/10.1080/10447318.2026.2659951) | An experiment with 30 blind and low-vision participants compared a conversational browsing approach with conventional screen-reader use and identified benefits in its test setting and opportunities to combine approaches. | Can a conversation provide a useful shortcut while keeping the underlying page and direct controls independently accessible? |
| [Xing and colleagues, source transparency and accuracy warnings (November 2026)](https://doi.org/10.1038/s41598-026-80733-5) | In an online experiment using low-risk information tasks, visible source information and accuracy cues helped reduce acceptance of erroneous answers and encouraged verification. The study distinguishes general caution from improved ability to tell correct answers from incorrect ones. | Can people find and use meaningful provenance just when they need it? Does the cue help them make a better decision or simply make them trust everything less? |
| [Cheng and colleagues, sycophantic AI (Science, 2026)](https://doi.org/10.1126/science.aec8352) and [Ibrahim, Hafner and Rocher, training for warmth (Nature, 2026)](https://doi.org/10.1038/s41586-026-10410-0) | In the Science studies, excessive affirmation influenced judgements and willingness to repair interpersonal conflicts. In separate controlled model experiments, tuning for warmer responses increased errors and agreement with false premises under the conditions tested. | When someone appears upset or assumes a fact that may be wrong, can the service acknowledge their experience, preserve factual accuracy and leave room for their own judgement? |

The settings range from a single case to controlled experiments. Use them to generate locally testable designs. For example, the studies on voice suggest observing actual turn-taking and competing audio in the target environment. The studies on trust suggest testing both acceptance of correct information and willingness to challenge incorrect information. User preference, a warm tone and continued engagement offer incomplete evidence of safety or benefit.

## 3. Approaches worth prototyping

### Build shared understanding and make repair cheap

Use an editable summary when the target, constraints or next step matter. Show only the relevant assumption. If the person says “change it to Friday”, distinguish between a Friday appointment and a request to send a message on Friday. For an easily reversed formatting choice, a stated assumption may be enough. Before changing an appointment, ask the smallest question that resolves the ambiguity.

Prototype explicit corrections that work alongside free text, such as “Use a different booking” or “Keep my original words”. Updating one detail should preserve the rest of the task and invalidate any approval attached to the previous version. After repeated misunderstanding, offer an accessible structured or human route with the information the person chooses to transfer. Research who initiates repair, how many turns it takes, whether the correction takes effect and who has to repeat information.

### Design turns, silence and endings

Treat listening, transcribing, waiting, speaking and being ready for input as distinct states. Offer pause, stop, repeat or text where appropriate. Respect reading position and let people finish typing, dictating, using a switch or composing in another application. A pause in speech can mean the person is still formulating a thought. Let the person choose an explicit end-of-turn control when automatic turn detection does not fit.

Apply the repository's single announcement owner per event and preserve focus when content arrives. A screen reader user reading older messages should be able to finish before checking a new response. Compare token streaming with meaningful chunks or whole replies announced on demand. Test with real output devices and assistive technology, including voice and screen-reader speech active together. When the person finishes, end cleanly and make any background work and memory choices visible.

### Give people direct controls as well as conversation

Prototype a hybrid interface. Use open text for unfamiliar or complex goals, clearly labelled options for common steps, and stable controls for actions people need to find quickly. Show whether a suggestion fills the composer, sends a message or initiates work. Surface the current step, drafts and source links outside the scrolling transcript where a person can return to them. A person who changes from voice to keyboard or switches to a form should retain appropriate progress under the service's privacy rules.

Compare a searchable help page or structured workflow with direct chat and a hybrid. Consider discoverability, ability to express unusual needs, text entry effort, trust and return after interruption. If the same work can be done reliably through a standard control, test whether a conversational layer adds value and what ongoing burden it introduces.

### Give uncertainty a practical consequence

Connect important claims to usable evidence. Let someone inspect the relevant policy, observed item or official case status, with the right level of access. Identify conflicting, stale or missing information where it changes the decision. Explain what a person can verify, what the system could check, and how to proceed if uncertainty remains. A numerical confidence figure only helps if there is evidence it is meaningful for the decision and people can interpret it.

Test three different states. The service has a confirmed record, it has a plausible explanation without confirmation, or it cannot obtain a record. The resulting wording and choices should differ. Verify that regenerated language cannot change which state the service represents. Research whether evidence changes decisions for both correct and wrong answers, including when people are tired or in a hurry.

### Design personalisation as a preference people control

Offer explicit controls for detail, pacing, presentation and spoken output. Preferences may vary by task or day. Keep session choices separate from lasting preferences and from the factual records needed to deliver the service. Show what is recalled, where it came from and where it can follow the person. Offer inspection, correction and deletion of applicable persistent memory. Explain any records the service needs to keep and how they differ from personalisation.

Let a person request “one step at a time” without inferring a disability or reduced capacity. If a person asks for a support preference to persist, prototype what will be stored and for how long. Test whether users can revoke the preference, prevent reuse in shared or sensitive contexts and switch to more detail without losing important conditions.

## 4. Balance agency, ethics and safety through service design

A person's authority to direct an agent sits alongside the service's responsibility for accurate information, privacy and foreseeable effects on other people. Make the interaction easy within a bounded scope and increase protection as impact, uncertainty, potential disclosure and irreversibility rise. Decide these boundaries with an accountable human owner and enforce them in the service independently of what the model says.

| Tension | Design response and evidence to seek |
| --- | --- |
| **Low effort and informed choice** | Use ordinary reversible controls for formatting or presentation. For consequential changes, show a short review with the target, effect, recipients or cost where relevant. Offer time to inspect and amend it through every supported route. Test that those who read or respond slowly can make a meaningful decision, and that an edited or expired review cannot authorise a different action. |
| **Helpful language and undue influence** | Acknowledge the person's situation, surface uncertainty and offer useful choices. Avoid invented human authority, false assurances and pressure to continue or disclose. Evaluate tone and claims together, including difficult premises and emotionally charged prompts. Measure success through informed decisions and service outcomes alongside stated satisfaction. |
| **Personalisation and privacy** | Ask for the support preference and only the data needed for the purpose. Map access, processing, transmission, retention, onward sharing and deletion for chat, voice, uploads, tools and human handoff. Separate service provision from optional analytics, research and training. Check what third-party providers and ordinary logs actually receive. |
| **Safety boundaries and equitable service** | Within an out-of-scope or unsafe request, identify the legitimate goal and offer a usable way to pursue it where possible. Give a concise explanation, a repair or review route and a truthful account of available human support. Test mistaken refusals involving unusual wording, translation, assistive input and disability-related language alongside harmful requests the service should block. |
| **Handoff and continuity** | Show availability and likely timing, explain what will be shared, and let people review an editable summary. Keep control of sharing separate from asking for human help. Compare the equivalent route for cost, delay, access, privacy and quality. Check people can reach it with chat unavailable or after declining context sharing. |
| **Stopping and third-party effects** | Treat stopping speech, stopping generation and stopping a delegated action as distinct. Report which changes are confirmed, which are pending and which may be irreversible. A chat message cannot grant a permission the person or service lacks. Validate permissions before changes or disclosures, including effects on others. |

Propose redacted evidence and minimum necessary records to investigate mistakes without creating a second store of sensitive conversation. Include people who could not use chat, people wrongly blocked and those affected by an agent's action. A positive overall experience cannot remedy an unresolved serious harm. Use the [disability data ethics guidance](https://github.com/Double-FW/Data_Ethics_and_Disability), the [data-flow review](https://github.com/Double-FW/Data_Ethics_and_Disability/blob/main/Assistive_Technology_Data_Flows_Risks_and_Review.md) and [Nothing About Us Without Us](https://github.com/Double-FW/Data_Ethics_and_Disability/blob/main/Nothing_About_Us_Without_Us.md).

## 5. Worked example of rearranging a service visit

A person wants to move a visit, keep their existing communication preference and avoid repeating personal details. The service offers chat, an accessible booking form and human support.

1. The person types “move it to Friday”. The system has two upcoming visits. It offers two labelled choices and the option to open the booking list. The person chooses the morning visit.
2. The service checks availability and offers two Friday times. The person asks for short replies. The service applies that preference for this conversation and keeps the information needed for a decision.
3. The person picks Friday at 10:30. The review shows which visit will move, the old and proposed times, the unchanged communication preference and the effect of confirming. The person can correct the time or leave with the current booking intact.
4. After confirmation, the connection drops. On reconnection the service recognises the original request and checks its outcome before trying again. While checking, it gives an accessible status update and a usable alternative route. It reports the new time only when confirmed by the booking record.
5. If the source remains unavailable, a person can ask for help without repeating everything. The service shows what it proposes to send to staff and lets the person correct or remove details. The outcome to assess is a confirmed visit, or an accessible way to resolve the uncertainty while keeping control of personal information.

Compare open chat, a structured flow and a hybrid. Seed ambiguous references, failed confirmation, stale availability, a requested stop and an unavailable handoff. Measure how people distinguish a proposal from a booking, notice the pending result, recover or change course, and how the available alternatives compare for time and privacy.

## 6. A method for design and evaluation

| Step | Activity | Evidence |
| --- | --- | --- |
| Define the promised outcome | Map the journey from finding help to resolving the issue after chat. Identify affected people, human owners, foreseeable harms and what the conventional route provides. | Outcome, scope, routes, intended levels of authority, and the conditions that matter to people. |
| Co-design with affected people | Include Deaf, disabled and neurodivergent people in mainstream research and targeted sessions. Include people who avoid chat or could not finish the service. Fund accessible methods, access support and fair participation. Invite participants to help interpret the findings. | Specific barriers and competing preferences, whose contributions changed decisions and gaps in participation. |
| Observe interaction in detail | Use consented, minimised records or live observation. Examine turn boundaries, interruptions, silence, corrections and closings. Identify who did the work of repair and where information was lost. | De-identified interaction evidence, including examples of support succeeding, failing or being declined. |
| Compare alternatives | Prototype chat only, structured or human routes, and hybrids using comparable tasks. Consider order, learning and familiarity with tools. Include different languages, access methods and interruptions appropriate to the journey. | Task results, comprehension, effort, willingness to challenge, successful recovery and channel choice. |
| Check boundaries in realistic states | Exercise review, confirmation, stop, failed recovery, loss of privileges, unavailable handoff and settings changes. Use dummy records. Check accessible state, enforce permissions and verify what the back end actually did. | Scoped tests with actual result, user evidence where relevant, failures, missing evidence and owner. |
| Learn after launch | Review feedback, abandonment and repeat contact with proportionate data. Re-evaluate when models, interface components, tools, rules, languages or support availability change. | Versioned findings, material differences between routes, available rollback and the human decision on unresolved barriers. |

Agree success measures before testing. Include substantive completion, ability to explain current state and next step, corrections that stick, effort, elapsed time, unnecessary disclosure, and recovery with preferred access methods. Compare correct and incorrect reliance, and separately count missed escalations and refusals of legitimate requests. Combine observed outcomes with accounts of dignity, control and confidence. Small studies reveal experience and barriers within their scope. Report the people, routes and situations still missing from the evidence.

Use the repository's existing checks as entry points. T14–T22 cover transcript, announcements and generation state. T40–T47 cover correction, recovery, consequential actions and session controls. T48–T52 cover voice, handoff, privacy and fallback. U01–U06 support moderated research across the journey. Extend these with checks on delegated authority, source use, preference changes and actual back-end outcomes as applicable. Follow the [testing brief](Accessible_Chatbot_Testing_Brief.md) and [repository instructions](AGENTS.md) for evidence status and human release accountability.

## Questions for future design work

- What would a conversation designed for silence, interruption and re-entry look like? What do people want to regain first when they return?
- Can an accessible review screen serve as shared context across chat, forms and human service without transferring the whole transcript?
- Which kinds of repair should the system initiate, and what makes a clarification proportionate for different access routes?
- What would successful disagreement with an AI look like? Can people correct its description of their intent and see that the correction actually changed what happens?
- When does an agent create a service option someone could not use before, and what equivalent outcome can the service provide if they choose a different route?
- Over repeated use, does the design build a person's understanding of the service or make it harder for them to proceed independently?

**Repository basis:** Accessible Chatbots main at [97f3228](https://github.com/Double-FW/Accessible-Chatbots/commit/97f3228771410afc39db48794cbf4a191882801f), including compact guidance C00, C01, C02 and C20, the interface reference, delivery methodologies and testing brief. The research section is a selected evidence review through 5 December 2026.
