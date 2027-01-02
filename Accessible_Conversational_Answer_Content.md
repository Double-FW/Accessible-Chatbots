# Accessible conversational answer content

Double FW Ltd · Version 0.1 · 2 January 2027 · Proposed guidance for maintainer review · W6

**Source revision:** [be9fb5b66e6b2754858b49ad6ab9bd4cacbcb5b3](https://github.com/Double-FW/Accessible-Chatbots/commit/be9fb5b66e6b2754858b49ad6ab9bd4cacbcb5b3). M86–M98 follow M74–M85. Product tests and user research are Not run. This guidance is proposed, not adopted policy or a claim that any service conforms.

## 1. Purpose and boundaries

A technically accessible interface can still give an inaccessible answer. The person needs to understand what the answer means for their own goal, what is known, which conditions apply and what they can do next. Clarity must not come at the expense of accuracy, agency, brand voice or material detail.

Build on [delivery methodologies](Accessible_Chatbot_Delivery_Methodologies.md) M09/M11 and [RAG](chatbot_RAG.md) C11/C13–C15/C17; use [W1 messaging](Accessible_Messaging_Channels.md) M18–M21/M31, [W2 voice](Accessible_Voice_Conversational_Experiences.md) M36/M38/M44/M45, [W3 cognition and memory](Accessible_Cognition_and_Memory.md) M52–M56/M60–M62, [W4 speech and language differences](Accessible_Speech_and_Language_Differences.md) M67/M69/M70, and [W5 formats](Accessible_Alternative_Communication_Formats.md) M74–M85. These own the interaction, alternatives and format-specific rules; this guide adds answer-content patterns.

**Design authority:** Follow Double FW's [Meaning, structure and reading (DT-11)](https://github.com/Double-FW/Design_Thinking/blob/main/design-disciplines/content-and-information/meaning-structure-and-reading.md), [Choice integrity and agency (DT-15)](https://github.com/Double-FW/Design_Thinking/blob/main/design-disciplines/ethical-interaction/choice-integrity-and-agency.md), [Cognitive Design Principles](https://github.com/Double-FW/Cognitive-UX-Design/blob/main/Cognitive%20Design%20Principles.md), [Voice, tone and comprehension](https://github.com/Double-FW/Accessible_Branding_Systems/blob/c222a0f85f2ebf37323a1e48df92fd17aae40f00/guidance/07-language/voice-tone-and-comprehension.md), and [Accessible Typography](https://github.com/Double-FW/Accessible-Typography-for-UX-and-Brand-Systems/blob/main/Accessible_Typography_for_UX_and_Brand_Systems.md). Assess emotional, functional and technical accessibility together. External sources support evidence or evaluation, not replacement design rules. Check design changes individually; escalate conflicts for review. No universal word count, reading age, font, number of choices or confidence threshold is prescribed.

Classifications: BASELINE is applicable WCAG 2.2 A/AA in its defined scope; DELIVERY is additional proposed behaviour; RESEARCH is an outcome to validate. Existing applicable web criteria for text alternatives, meaningful structure and sequence, link purpose, headings/labels and language remain under their owning baseline rules. WCAG reading level (3.1.5) is AAA, not AA. Plain English, layered answers, comprehensible uncertainty and comparative explanations below are additional delivery behaviours. All examples are fictional, illustrate differences in content and assume the stated service facts, not evidence of a deployed service.

## 2. Answer patterns

### M86 — Give the direct answer in context

- **User outcome:** The person quickly identifies the answer to their question and any material qualification.
- **Trigger:** A clear question with sufficiently established facts.
- **Expected behaviour:** SHOULD lead with the relevant answer using the user's terminology, followed by immediately relevant qualifications and next action if needed. MUST distinguish a supported fact from a guess or an action, identify the item or timeframe when ambiguity matters, and retain material conditions. Do not introduce unrelated detail, falsely claim authority, or hide a negative answer behind reassuring tone.
- **Classification:** DELIVERY. Channels: all. Sources: CP04/CP06; DT-11; Voice, tone and comprehension; COGA; M60.
- **Poor example:** “We pride ourselves on flexibility and always do our best to support your plans.”
- **Good example:** “Yes. You can change this appointment without a fee until 5 pm on Thursday.” (Assuming the current booking rule and deadline were verified.)

### M87 — Structure summary and supporting detail without losing conditions

- **User outcome:** The person can understand the main point, choose more detail and find material information again.
- **Trigger:** A complex or long answer, or a request to shorten or simplify it.
- **Expected behaviour:** Follow M54/M60–M62. MUST retain material conditions, exceptions, costs, deadlines, consequences, negation and uncertainty in the summary where they affect the apparent meaning or decision. Group supporting detail and offer the full relevant explanation in a usable form; do not make essential details optional or require remembering an earlier message. Preserve the same meaning across revisions and formats. A language-model paraphrase is not a new source. Distinguish a simpler answer from reviewed Easy Read (M79).
- **Classification:** DELIVERY. Channels: all. Sources: CP04/CP05/CP06; DT-11; Voice, tone and comprehension; M54/M60; COGA.
- **Poor example:** “You can cancel for free.” (Omitting a deadline and later fee.)
- **Good example:** “Cancel free by 5 pm on Thursday. After that, the fee is £15, unless the service cancels the booking.” (Assuming those are the verified terms for this fictional booking.)

### M88 — Explain a procedure in an actionable sequence

- **User outcome:** The person understands what to do, in what order, and how to know whether it worked.
- **Trigger:** A how-to question or multi-step task.
- **Expected behaviour:** SHOULD present actions in meaningful order with necessary prerequisites, actual labels and observable outcomes. Separate things the person must do from things the service will do. Keep warnings at the relevant step and provide review or repeat according to channel. Do not instruct a person to use controls that do not exist or claim a completed action merely because guidance was supplied. Use M53 for interaction sequencing.
- **Classification:** DELIVERY. Channels: all. Sources: CP06; DT-11; Cosmos chatbot guide; COGA step instructions; M53.
- **Poor example:** “Submit the form as usual after updating the details.”
- **Good example:** “Open your saved application. Choose Change address, enter your new address, then select Review. Check the address before choosing Submit. Check the confirmation to verify submission. If none arrives, check the current status before trying again.” (Labels and confirmation verified in the fictional service.)

### M89 — Make comparisons meaningful and balanced

- **User outcome:** The person understands material differences and can choose according to their priorities.
- **Trigger:** Two or more relevant options, prices, plans or routes.
- **Expected behaviour:** MUST compare like with like using the same units, timeframe and criteria where possible; identify missing information and meaningful differences, including conditions and total cost where known. Do not conceal alternatives, rank by an undisclosed interest or equate a low headline cost with the lowest total cost. Apply Double FW design to any table or chart, and express equivalent relationships in a suitable nonvisual or voice presentation; use C14 and M52. Provide the relevant options without imposing a fixed count.
- **Classification:** DELIVERY. Channels: all. Sources: DT-11/DT-15; Cosmos informed choice and preferences; CP04/CP07; M52.
- **Poor example:** “Plan A is only £10. Plan B is £12. A is obviously cheaper.”
- **Good example:** “Plan A costs £10 per month plus a £12 joining fee. Plan B costs £12 per month with no joining fee. For three months A is £42 and B is £36; for twelve months A is £132 and B is £144. Which period matters to you?”

### M90 — Explain conditional answers and exceptions explicitly

- **User outcome:** The person can tell whether an answer applies to their circumstances and what to check.
- **Trigger:** Eligibility, policy exclusions, deadlines, dependencies or exceptions.
- **Expected behaviour:** MUST describe the relevant condition alongside its consequence; distinguish a general rule from an established personal result. If relevant facts are unknown, give a conditional answer or ask the minimum necessary question. Use unambiguous dates and timezones where relevant, retain exceptions including negation, and avoid assuming eligibility or requesting unnecessary sensitive details. Do not imply a general statement guarantees an individual's result.
- **Classification:** DELIVERY. Channels: all. Sources: DT-11/DT-15; Voice, tone and comprehension; CP04; M56/M60.
- **Poor example:** “You qualify for free delivery.”
- **Good example:** “Delivery is free if your order total is £30 or more after discounts, excluding delivery charges. I do not yet know your order total.”

### M91 — Clarify only where meaning affects the answer

- **User outcome:** The person can resolve ambiguity without needless disclosure, repetition or delay.
- **Trigger:** A request with multiple material interpretations, or insufficient facts for a reliable answer.
- **Expected behaviour:** MUST distinguish what is understood from what remains uncertain. Ask a focused neutral question, explain why it matters where helpful, and offer meaningful alternatives or the ability to express a different intent. Where a safe partial or conditional answer is possible, provide it rather than blocking all progress. Follow M67/M69; do not demand exact wording or diagnose the person. Do not guess consequential intent.
- **Classification:** DELIVERY. Channels: all. Sources: Cosmos chatbot clarification; CP04; DT-15; M44/M67/M69.
- **Poor example:** “I don't understand. Please give a more detailed explanation.”
- **Good example:** “Do you mean the annual membership fee, or the charge for cancelling? I can explain either, or you can tell me something else.”

### M92 — Communicate uncertainty with a reason and useful next step

- **User outcome:** The person can distinguish established information, assumptions and unknowns and decide how to proceed.
- **Trigger:** Incomplete, estimated, stale, conditional or uncertain information, or a limitation on verification.
- **Expected behaviour:** MUST make material uncertainty prominent alongside the affected claim; state its concrete basis, what is known and what remains to check, with a viable next action where available. Distinguish current authoritative information from model memory and estimates. Do not use unsupported numerical confidence, vague hedging that hides a limitation, or certainty based solely on fluent wording. Do not turn every verified answer into generic doubt. See the information states below.
- **Classification:** DELIVERY. Channels: all. Sources: NIST AI 600-1; Zhou et al.; Kim et al.; OSR; DT-11; M56.
- **Poor example:** “I'm 95% sure your delivery will arrive tomorrow.”
- **Good example:** “The carrier estimates delivery tomorrow. I cannot confirm a time because tracking has not updated since yesterday. You can check the current tracking update [actual route].”

### M93 — Explain conflicting information and avoid unsupported resolution

- **User outcome:** The person knows why sources disagree and can avoid relying on the wrong information.
- **Trigger:** Two credible sources give different values, terms, dates or instructions, or an older source disagrees with current task state.
- **Expected behaviour:** MUST identify the material disagreement, scope, dates and relevant authority of the sources, and distinguish a justified resolution from an unresolved conflict. Where the current authoritative version can be established, explain it and mark the other superseded. Otherwise state what cannot be resolved and provide an appropriate verification route; do not pick the most convenient or newest answer purely because it is newer. Do not proceed with a consequential action on an unresolved material conflict.
- **Classification:** DELIVERY. Channels: all. Sources: NIST AI 600-1; Liu et al.; M56; DT-15.
- **Poor example:** “The fee is £10.” (One source says £10 and another says £15; neither is established as authoritative.)
- **Good example:** “The help page says £10; the current booking screen says £15. I cannot establish which applies to your booking. The service team can confirm the fee [actual route]. No payment has been made.”

### M94 — Explain recommendations without restricting agency

- **User outcome:** The person can distinguish a recommendation from a requirement and evaluate alternatives.
- **Trigger:** Ranking, recommendation or suggested action.
- **Expected behaviour:** MUST explain the relevant reason and trade-offs, material assumptions and limitations. Distinguish service requirements, user-stated preferences and the service's suggestion; disclose material commercial influence if present and known, and offer relevant alternatives or no action where available. Do not infer disability, capacity or financial tolerance; do not exploit cognitive difficulty or use a recommendation as consent. Follow M52/M62 and applicable accountable decision safeguards.
- **Classification:** DELIVERY. Channels: all. Sources: DT-15; Cosmos informed choice and preferences; LGIR+S draft; Voice, tone and comprehension.
- **Poor example:** “This plan is best for you. I've selected it.”
- **Good example:** “You said you want to minimise the first month's cost. Plan B costs £12 in month one, compared with £22 for Plan A. Plan A costs less over twelve months. You can compare both or decide later. Nothing has been selected.”

### M95 — Correct a materially wrong answer visibly

- **User outcome:** The person knows what was wrong, what is now established and whether any action is affected.
- **Trigger:** The service detects an earlier material error, receives a correction or obtains changed authoritative information.
- **Expected behaviour:** MUST acknowledge the earlier answer, distinguish an error from changed circumstances, identify the corrected value and affected decision or action, and provide repair or renewed review where needed. Do not silently replace the answer or claim an action was undone without verification. Make corrections findable and available through the current accessible mode; protect privacy when repeating sensitive values. Follow M56/M69/M70.
- **Classification:** DELIVERY. Channels: all. Sources: CP04; DT-15; LGIR+S draft; NIST AI 600-1; M56.
- **Poor example:** “Your appointment is at 3 pm.” (Having previously incorrectly said 2 pm, without acknowledging the correction.)
- **Good example:** “I gave you the wrong time earlier. Your confirmed Friday appointment is at 3 pm, not 2 pm. The booking itself has not changed. Would you like me to repeat the current details?”

### M96 — Say when information or an action is unavailable

- **User outcome:** The person can understand a limitation and find a genuine route forward, without being led to believe a task is complete.
- **Trigger:** No reliable information, unsupported task, unavailable source, inaccessible render or temporary failure.
- **Expected behaviour:** MUST state the specific limitation, distinguish lack of information from a negative answer, and distinguish an unavailable capability from an unsuccessful attempt. Offer an available alternative, human support or next step under M33/M51/M71/C17, including actual constraints where known. Do not invent links, policies, opening hours, contacts, actions or a successful handoff. If no viable route exists, identify the barrier rather than provide false reassurance.
- **Classification:** DELIVERY. Channels: all. Sources: NIST AI 600-1; DT-15; M33/M51/M71; LGIR+S draft.
- **Poor example:** “Don't worry, a member of staff will contact you shortly.” (No such referral was made.)
- **Good example:** “I cannot access your refund status here. I have not contacted staff. You can check it through [actual accessible route].”

### M97 — Separate consequential information, decision and execution

- **User outcome:** The person understands an important consequence and controls whether to proceed.
- **Trigger:** An answer that could lead to a significant payment, agreement, cancellation, rights decision, or other consequential action.
- **Expected behaviour:** MUST state verified material values, conditions, uncertainty, options and actual action status together before requesting a decision. Provide review, correction, suitable confirmation and a genuine alternative or qualified support where needed. Distinguish information or recommendation from personalised professional advice and from execution; do not use a disclaimer as a substitute for reliable information or safe onward assistance. Do not execute an unresolved or unapproved action. Use M45/M48/M70/C13 and relevant applicable baseline safeguards. Safeguarding and urgent-need policies require qualified owners; this is not a clinical, legal or crisis protocol.
- **Classification:** DELIVERY. Channels: all. Sources: DT-15; Voice, tone and comprehension; LGIR+S draft; NIST AI 600-1; M45/M70.
- **Poor example:** “You're all set. Cancelling is the right choice.” (Without stating the fee, action status or obtaining a decision.)
- **Good example:** “Cancelling this booking now costs £15. You can keep it or cancel it. Nothing has been cancelled. Would you like to review the conditions before choosing?”

## 3. Evidence and information status in the answer

### M98 — Evaluate answer understanding, accuracy and agency

- **User outcome:** A person can use an answer to reach the intended outcome, understand its material conditions and uncertainty, and retain control.
- **Trigger:** Introducing or changing answer patterns, source selection, model, renderer, service rules, language, content adaptation or recommendations.
- **Expected behaviour:** Evaluate factual accuracy, whether cited evidence supports the actual claims, completeness of material conditions, ability to apply information to the task, recognition of uncertainty, appropriate reliance, correction, task success, autonomy, effort and satisfaction with consenting people with relevant functional needs and preferences. Separate expert content review, retrieval checks, actual service execution and user evidence. Do not penalise a person's preferred pace or rely on readability scores, recall tests, a fluent answer, click-through rates or synthetic users as conclusive evidence. Report subgroup barriers and untested tasks; protect personal data and do not infer disability.
- **Classification:** RESEARCH. Channels: all. Sources: Double FW cognitive research and data plan; M16/M63/M73/M85; Liu et al.; Gao et al.; Zhou et al.; Kim et al.
- **Example:** In a fictional fee comparison, check source accuracy and whether participants can choose an option that fits their stated priorities, identify the relevant condition and respond appropriately to a later correction. Do not assume a successful result.

The following are proposed information states, not confidence scores. They may overlap: a verified general rule can be conditional for a particular user; an estimate may be verified as an estimate but not as a final value. Apply M86/M90/M92/M93/M96 rather than attaching an unexplained badge to every sentence.

| State | What it means | Example wording |
| --- | --- | --- |
| Verified | The stated fact is supported by an appropriate current source or authoritative service state within the stated scope. | “The booking record confirms Friday at 3 pm.” |
| Conditional | The answer depends on a stated condition, including an unknown user-specific fact. | “If you cancel by Thursday at 5 pm, there is no fee.” |
| Estimated | A source provides a provisional value or range with a basis; final outcome is not guaranteed. | “The carrier estimates 2–4 working days.” |
| Uncertain | Material information, authority or verification is incomplete. | “I cannot verify whether the waiver applies to this booking.” |
| Conflicting | Relevant sources or records disagree and resolution may be needed. | “The two records show different deadlines.” |
| Unavailable | The service cannot obtain the information or provide the requested function. | “I cannot access the booking record here.” |

For M86–M97, attach sources where warranted by the claim, especially consequential or time-sensitive statements. Identify relevant source date/version and scope; check that the actual source supports the actual claim rather than merely containing a similar topic. Distinguish the published rule, retrieved evidence, inference, user's reported information and authoritative current task state. A citation, a matching passage or a model confidence score does not by itself establish truth. Do not invent a citation or cite inaccessible or unverified material as if checked. In voice, give a concise source attribution and offer an available repeat or reviewable reference; on text surfaces use meaningful link labels and appropriately scoped citations under existing guidance. Never place private data in a public source link. Retain uncertainty if a claim cannot be checked.

## 4. Transfer across channels

| Existing web behaviour | Transfer |
| --- | --- |
| Headings, lists, expansion and preservation of review position (C06/C11/C14) | Use actual semantics in web/native where available; in messaging bind split messages to their topic and preserve material conditions (M18/M23/M31). In screenless speech use concise orientation, meaningful grouping, targeted repeat and recap (M36/M38), not a visual scroll position or imagined expansion control. |
| Comparison tables, links and citations (C14) | Make the material relationships available through meaningful text, braille or speech; present one comparison dimension at a time where helpful and allow review of all options. Do not rely on colour, alignment or referring to an unseen link. |
| Error messages and status announcements (C12) | State what is wrong or uncertain, what remains valid and the actual action status in the available mode; avoid reading all history again or exposing sensitive data aloud. |
| Review and confirmation (C13) | Present material terms and action status in the appropriate mode with repair and confirmation. Use alternative routes where channel capability prevents informed choice. |
| Simple explanations and format choices (M60–M62) | Keep material meaning and choice; match user-selected format and actual channel, not inferred identity. Review Easy Read, sign language and specialist braille as distinct formats under W5. |

## 5. Evidence and limits

Sources reviewed 1 January 2027. These support the proposed behaviours and investigation, not proof of universal usability. Double FW design guidance takes priority; external findings do not create new baseline requirements.

| Source | Date, status, evidence strength and limits |
| --- | --- |
| Double FW [Cognitive Design Principles](https://github.com/Double-FW/Cognitive-UX-Design/blob/main/Cognitive%20Design%20Principles.md); [Familiarity, comprehension and confidence](https://github.com/Double-FW/Cognitive-UX-Design/blob/main/Familiarity_Comprehension_and_Confidence.md); [Vision, memory and cognitive screen-reader UX](https://github.com/Double-FW/Cognitive-UX-Design/blob/main/Vision_Memory_and_Cognitive_Screen_Reader_UX.md); [Cognitive accessibility user research and data plan](https://github.com/Double-FW/Cognitive-UX-Design/blob/main/Cognitive_Accessibility_User_Research_and_Data_Plan.md) | Reviewed blobs 9a79558f, 457ff97a, a84883a5, 45228916 respectively; developing practitioner/draft guidance, extensions 5 Nov 2026. CP04 clarity, CP05 redundancy, CP06 structure, CP10 control; five satisfaction domains (navigation, task completion, task time expectation, content consumption and user preference support). Not product evidence or universal timings. |
| Double FW [DT-11](https://github.com/Double-FW/Design_Thinking/blob/main/design-disciplines/content-and-information/meaning-structure-and-reading.md) and [DT-15](https://github.com/Double-FW/Design_Thinking/blob/main/design-disciplines/ethical-interaction/choice-integrity-and-agency.md) | Developing draft guidance, 19 Dec 2026, blobs da422e77/1cebd11b; meaning, choice integrity and agency. No certification or service-specific outcomes. |
| Double FW [Voice, tone and comprehension](https://github.com/Double-FW/Accessible_Branding_Systems/blob/c222a0f85f2ebf37323a1e48df92fd17aae40f00/guidance/07-language/voice-tone-and-comprehension.md) and [Accessible Typography](https://github.com/Double-FW/Accessible-Typography-for-UX-and-Brand-Systems/blob/main/Accessible_Typography_for_UX_and_Brand_Systems.md) | VOI v0.2.0, 1 Nov 2026, proposed editorial guidance, blob 20773000; typography v1.0-semantic, 18 Sep 2026, blob 1216e883. Clear meaning with personality preserved, emotional/functional/technical accessibility together; no fixed font or style prescription. |
| Double FW [Cosmos chatbot guide](https://github.com/Double-FW/Cosmos-UX-Design/blob/main/patterns/chatbots/guide.md), [Informed choice and preferences](https://github.com/Double-FW/Cosmos-UX-Design/blob/main/practices/informed-choice-and-preferences.md) | Developing design patterns, blobs 9c15d1f6/8c50590b, reviewed 1 Jan 2027; not a verified implementation. |
| Double FW [LGIR+S specification](https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/blob/main/SPECIFICATION.md); [local discussion draft](LGIR_S_Design_Thinking_for_Accessible_Chat.md) | Draft specification blob f41a2035, criteria 1.6/1.8/1.9/2.9/3.6–3.9. Local document is a discussion draft, not adopted rules or evidence. |
| W3C COGA [clear content](https://www.w3.org/WAI/WCAG2/supplemental/objectives/o3-clear-content/) and [step instructions](https://www.w3.org/WAI/WCAG2/supplemental/patterns/o4p07-step-instructions/) | 29 Apr 2021 Working Group Note (supplemental site Jan 2022), informative, supports comprehension and sequencing, no universal count or AA claim. |
| [WCAG 2.2](https://www.w3.org/TR/2024/REC-WCAG22-20241212/) | W3C Recommendation 12 Dec 2024; normative within web scope. Reading level 3.1.5 is AAA, not AA; legal applicability separate. |
| NIST [AI 600-1 Generative AI Profile](https://doi.org/10.6028/NIST.AI.600-1) | July 2024, final voluntary guidance, §2.2 reviewed; confabulation including citations, not an accessibility standard or an evaluation of this service. |
| Liu, Zhang and Liang, [Evaluating verifiability in generative search engines](https://aclanthology.org/2023.findings-emnlp.467/) | Dec 2023, peer-reviewed, four historical systems; citation precision and recall are useful checks, not current vendor ranking or proof of usability. |
| Gao et al., [Enabling large language models to generate text with citations](https://aclanthology.org/2023.emnlp-main.398/) | Dec 2023, peer-reviewed; citation completeness and correctness metrics, not proof of accessibility or truth of every cited claim. |
| Zhou et al., [Research on uncertainty and reliance](https://aclanthology.org/2024.acl-long.198/) | Aug 2024, peer-reviewed; supports investigating overconfidence and reliance, not universal calibration or wording. |
| Kim et al., [Examining the impact of large language models' uncertainty expression on user reliance and trust](https://www.microsoft.com/en-us/research/publication/im-not-sure-but-examining-the-impact-of-large-language-models-uncertainty-expression-on-user-reliance-and-trust/) | June 2024, peer-reviewed ACM FAccT, preregistered experiment with 404 participants answering medical questions with or without a fictional LLM-infused search engine; first-person uncertainty reduced overreliance in studied conditions, did not establish universal phrasing or eliminate it. |
| UK Office for Statistics Regulation [Approaches to presenting uncertainty](https://osr.statisticsauthority.gov.uk/publications/approaches-to-presenting-uncertainty-in-the-statistical-system/pages/2/) | 21 Sep 2022, official insight report, prominent qualifications for estimates, not evidence of calibrated LLM probabilities. |

Do not assume a readable or well-cited answer is correct, a short answer is understood, or uncertainty wording will resolve overreliance. The preferred degree of detail, wording, sequence and format depend on the task, user and channel and require actual evaluation. No product test or participant outcome is established here.
