# Accessible speech and language differences in conversational experiences

Double FW Ltd · Version 0.1 · 1 January 2027 · Proposed guidance for maintainer review · W4

**Source revision:** [4327d35b163ba9fce80a3790ab942e3fec555957](https://github.com/Double-FW/Accessible-Chatbots/commit/4327d35b163ba9fce80a3790ab942e3fec555957). M64–M73 follow M52–M63 in [cognition and memory](Accessible_Cognition_and_Memory.md) and preserve earlier IDs. Proposed guidance, not adopted policy, tested behaviour or a conformance statement. Associated product checks are Not run. See the separate [cognition and communication testing and optimisation guide](Accessible_Cognition_and_Communication_Testing_and_Optimisation.md) for proposed procedures.

## 1. Scope and intended outcomes

A person may use speech with a stammer, dysarthria, an accent, pauses or variations in rhythm; use words differently because of aphasia; use spelling variants, dictation, symbols, a switch, text or augmentative and alternative communication (AAC). Some people use several methods. Speech production is not the same as hearing, understanding, intelligence, intent or capacity. Do not infer disability, ethnicity, age, diagnosis, emotional state or decision-making capacity from any of these differences. Do not require a person to explain why they need a different input method.

Use [voice guidance](Accessible_Voice_Conversational_Experiences.md) (M34–M51, particularly M39–M45/M51) for base turn-taking, silence, speech pacing, repair and alternative routes; [messaging guidance](Accessible_Messaging_Channels.md) (M21–M23/M31–M33) for text channels; [delivery methodologies](Accessible_Chatbot_Delivery_Methodologies.md) (M05/M09/M10/M12/M13); and [cognition and memory](Accessible_Cognition_and_Memory.md) for comprehension and continuity. This guide extends them for differences in expression and recognition; it is not speech therapy, a language assessment or a claim of medical benefit.

**Classification:** BASELINE means applicable WCAG 2.2 A/AA within its defined scope; DELIVERY means an additional proposed behaviour or process; RESEARCH means a candidate outcome needing user validation. Do not treat W3C draft user requirements, clinical/professional guidance or research as WCAG AA requirements. Existing baseline requirements remain in their owning guides. MUST and SHOULD denote proposed obligations within adopted scope. Examples are fictional and illustrative.

## 2. Respect the user's contribution

### M64 — Preserve the intended contribution across speech differences

- **User outcome:** The person can express their meaning without having to speak in a particular fluent pattern.
- **Trigger:** Repetitions, prolongations, blocks, long pauses, different speech rhythms, incomplete or revised contributions.
- **Expected behaviour:** Follow M39/M40. MUST distinguish provisional recognition, an explicit end of turn, a complete contribution and an approved action. Do not complete the person's sentence, treat repeated syllables as repeated commands, penalise disfluency or act on a guessed ending. Offer an available end-of-turn mechanism or alternative input when the recogniser cannot reliably distinguish pauses from completion. The person must be able to correct premature endpointing or resume a valid partial contribution without restarting unnecessarily. Do not require someone to change their speech to use an essential service.
- **Classification:** DELIVERY. Channels: speech input, including IVR, smart speakers and hybrid; safety-critical/in-car subject to M50. Sources: M39/M40; Cosmos chatbot clarification; DT-15; Bleakley et al. 2022; W3C NAUR.
- **Example:** “I want to… [pause] …change the appointment” is treated as a single intended request where supported. If capture ended prematurely, offer to continue or use an actual alternative route; no appointment changes yet.

### M65 — Respond to unclear recognition without judging the speaker

- **User outcome:** The person can communicate with different pronunciation, accent or speech production without being blamed or stereotyped.
- **Trigger:** Ambiguous, incomplete or inconsistent recognition, including possible dysarthric speech or accent variation.
- **Expected behaviour:** MUST treat uncertainty as a service interaction problem, not a user defect. Use the recognised meaning where sufficiently clear; ask the smallest useful neutral clarification when different interpretations matter. Distinguish no input, unavailable recognition and ambiguous meaning. Do not use an accent or disability label to impose a different mode; offer actual input choices neutrally. Do not claim language or accent coverage without testing the deployed system. Do not use a vendor confidence score by itself as proof of intent or lack of capacity.
- **Classification:** DELIVERY. Channels: speech and multimodal. Sources: M44; Cosmos chatbot clarification; DT-15; Jaddoh et al. 2022–2023; Tadimeti et al. 2022; Koenecke et al. 2020.
- **Example:** “I heard the order number as 418 or 480. Which did you mean? You can enter the number with the keypad [where available].” Avoid “Please speak properly.”

### M66 — Tolerate variations in written and multimodal input

- **User outcome:** The person can communicate using spelling variations, brief phrases, alternative grammar, dictation or supported AAC text without needless correction.
- **Trigger:** Misspelling, a fragment, alternative order of words, repeated input, dictation error or mixed input methods.
- **Expected behaviour:** SHOULD accept meaning where clear and respond to the intended task rather than policing spelling or grammar. MUST preserve the user's original contribution where necessary for review and correct only the value or interpretation with their knowledge when it matters. Do not silently normalise names, addresses, references, dates, negation or other consequential fields. Ask a focused question or offer review when meaning is uncertain. Do not require an exact phrase if the same intent can be safely established another way; disclose a genuine constrained input requirement and offer an alternative where feasible.
- **Classification:** DELIVERY. Channels: text, messaging, speech transcription, AAC-compatible and hybrid. Sources: M05/M09/M44; Cosmos chatbot clarification and form recovery; Sengupta et al. 2021; Zhao et al. 2026.
- **Example:** “I need to cancle my appt” can lead to the cancellation review without a spelling correction. If “14” may mean “40”, confirm the actual value rather than silently replacing it.

### M67 — Support clarification and expression using different methods

- **User outcome:** The person can express and verify their meaning when finding words, forming sentences or producing speech is difficult.
- **Trigger:** The person requests another way to express a choice, uses partial phrases, or a relevant intention remains unclear.
- **Expected behaviour:** SHOULD offer context-relevant keywords, meaningful choices, a suitable text/visual or other representational route, and a chance to confirm or reject an interpretation. MUST keep a genuine way to express something other than the suggested choices, including human support where offered. Do not assume a yes/no answer is reliable, reduce language to childish wording or equate expressive difficulty with limited comprehension. Acknowledge the person's agency; address them rather than defaulting to a companion. Avoid making a clinical assessment or providing an unvalidated therapy.
- **Classification:** DELIVERY. Channels: all, especially text, speech and multimodal. Sources: CP04/CP05; DT-11/DT-15; Cosmos chatbot clarification; Kagan et al. 2001; Aphasia Institute; ASHA aphasia guidance.
- **Example:** “Are you asking to change the delivery day, or to change the address? You can tell me something else.” Where available, offer written choices that can be reviewed or selected.

### M68 — Make alternative input and AAC access usable

- **User outcome:** The person can use a compatible communication method and retain control even when speech is unsuitable.
- **Trigger:** Service entry, explicit preference, unavailable recognition, repeated communication failure or changing environments.
- **Expected behaviour:** Document the actual input contracts and available speech, typed text, paste, switch/keyboard-mediated selection, keypad or relay routes as applicable. MUST preserve valid meaning, editing and turn control across supported input methods, including allowing sufficient time for composing and submitting an AAC contribution. Do not require continuous speech, acoustic recognition of synthesised speech or a companion's interpretation when a supported direct route is available. Verify any claimed AAC interoperability with the actual device, input method, operating system and client. Use M33/M51 for equivalent alternative routes; do not promise universal support or assume AAC use indicates a particular diagnosis.
- **Classification:** DELIVERY. Channels: all, according to actual capabilities. Sources: M05/M12/M39/M51; DT-12/DT-15; ASHA AAC; RCSLT AAC; W3C NAUR.
- **Example:** A user composes an answer with their chosen communication software and submits it through supported text entry. The same booking options and confirmation remain available; the bot does not prematurely submit while the user composes.

## 3. Recovery and confirmation

### M69 — Repair only the uncertain part of a contribution

- **User outcome:** The person can correct a misrecognition without repeating everything or losing correctly understood information.
- **Trigger:** A mismatch, correction, uncertainty or rejected interpretation.
- **Expected behaviour:** MUST retain validated parts, make the uncertain item identifiable, offer correction and update actual state only after the relevant meaning is established. Separate recognition from task interpretation and execution. If repeated repair fails, offer a viable alternative or handoff rather than a loop. Respect deletion and correction of personal data and avoid unnecessary playback of sensitive details. Use M44 and M56 for current context and review.
- **Classification:** DELIVERY. Channels: all. Sources: Cosmos chatbot clarification and form error recovery; DT-12; M44; W3C NAUR; Bleakley et al. 2022.
- **Example:** “I have the reference AB12 and your request to change delivery. I did not understand the new date. What date would you like?” Do not ask for the full reference and request again.

### M70 — Protect consequential values and decisions

- **User outcome:** The person's chosen action, values and conditions are accurately reflected before a consequential action is taken.
- **Trigger:** Ambiguous or revised intent, names, numbers, dates, negation, consent or a consequential service action.
- **Expected behaviour:** MUST distinguish the user's actual contribution from a suggested correction and provide an accessible review, correction and confirmation route proportionate to the consequence; use M45/M48 and C13 where relevant. A recognised phrase, repeat, pause, generated paraphrase or speech confidence score is not approval. Confirm material changes before acting. Do not require exact spoken wording or repeat the full utterance if an equivalent supported confirmation can establish intent. Apply applicable web error prevention and authentication criteria under their owning requirements.
- **Classification:** DELIVERY. Channels: all. Sources: DT-15; Cosmos showing changes and conversational clarification; M45/M48/M56; Sengupta et al. 2021.
- **Example:** “You asked not to cancel the booking. It will remain in place. Is that correct?” If the system is uncertain whether “not” was spoken, clarify before changing the booking.

### M71 — Recover through an alternative route without losing agency

- **User outcome:** The person can complete the service when their preferred communication method is not recognised or supported.
- **Trigger:** An explicit request, unavailable or unreliable recognition, failed repair, incompatible input method or unsuccessful task progress.
- **Expected behaviour:** MUST make a genuine alternative discoverable without requiring disability disclosure or a failed interaction first. Describe supported alternatives, opening hours, wait or cost where known, and the consequences of switching; do not claim immediate or guaranteed human access. With authorisation transfer only necessary relevant state and clarify what remains incomplete. Where a channel has no viable alternative, record the limitation and barrier rather than declaring success. Follow M33/M46/M47/M51; avoid recording speech or communication device data for unrelated use.
- **Classification:** DELIVERY. Channels: all. Sources: M33/M51; DT-15; Cosmos informed choice and chatbot guide; W3C NAUR; RCSLT AAC.
- **Example:** “I still cannot confirm the date. You can type it here [actual supported route], use the keypad, or contact [actual service route]. Your booking has not changed.”

### M72 — Protect communication preferences and identity

- **User outcome:** The person can choose how to communicate without judgement, profiling or unnecessary disclosure.
- **Trigger:** Preference requests, repeated repair, change of language or mode, speech samples, or proposed personalisation.
- **Expected behaviour:** MUST NOT infer disability, diagnosis, ethnicity, age, capacity or language identity from speech, spelling, pace or repair frequency. Do not require disclosure for alternative interactions or impose a simplified experience based on observed differences. Explain any intended retention or use when the user chooses a preference. Do not collect voice samples, transcripts or AAC data for model training or profiling simply because a recognition error occurred. Establish lawful and authorised data handling separately with accountable owners under M13/M47. Let users revise or stop using supported preferences.
- **Classification:** DELIVERY. Channels: all. Sources: M09/M13/M47; DT-15; Cosmos informed choice and preferences; Cognitive UX research and data plan; Koenecke et al. 2020; W3C NAUR.
- **Example:** “Would you like to type instead or continue speaking?” Do not say “You sound as if you have a speech impairment, so I have switched you to simplified mode.”

### M73 — Evaluate recognition, repair and comparable service access

- **User outcome:** The person can express their intentions and complete the task with acceptable effort, independence and satisfaction.
- **Trigger:** Designing or changing recognition, language models, endpointing, input methods, clarification, personalisation or handoff.
- **Expected behaviour:** Evaluate actual end-to-end tasks with consenting participants with relevant speech and language differences, diverse accents and familiar AAC setups. Include different languages and contexts only as supported by the service; record the scope and untested variants. Measure intended meaning, consequential value accuracy, premature turn endings, correction success, false confirmations, abandoned tasks, extra turns, effort, task time expectations and satisfaction, not word-error rate alone. Investigate subgroup barriers without inferring identities; do not substitute synthetic spelling or speech fixtures for participant evidence. Establish privacy-conscious consent and retention before recording speech or transcripts. Do not claim universal support or numerical targets absent evidence.
- **Classification:** RESEARCH. Channels: all. Sources: M16/M43; Cognitive UX research and data plan; Bleakley et al. 2022; Jaddoh et al. 2022–2023; Tadimeti et al. 2022; Koenecke et al. 2020; Sengupta et al. 2021; Zhao et al. 2026.
- **Example:** In a fictional appointment task, evaluate whether the date and intention were correctly established, whether repair retained valid input and whether a participant could choose a suitable alternate route. Do not pre-assign a successful result.

## 4. Transfer across channels

| Existing web behaviour | Transfer |
| --- | --- |
| Persistent labelled composer and editable input (C05) | Retain the intended contribution; offer available direct composition, explicit submission or correction. A voice-only service has no text caret; verify actual turn boundaries and alternatives rather than claiming equivalent editing. |
| Inline error associated with a field (C12) | Name the uncertain part in spoken or other accessible form, keep correct parts and provide a focused repair. Do not require the user to locate an unseen field. |
| Review before consequential action (C13) | Provide current values, consequence and correction through the available mode. WCAG criteria apply to actual in-scope web surfaces; delivery protections extend beyond them. |
| Focus, keyboard and screen reader interaction (C04/C05/C06) | These remain applicable on relevant surfaces. For screenless services expose turn ownership, repeat and alternate input rather than pretending web focus exists. |
| Voice is optional in web chat (C16) | In a voice-led service, plan and verify a meaningful alternative to speech and/or hearing for the complete journey (M51). |

## 5. Evidence and limits

Double FW design authority applies to all proposals. See the W3 [source register](Accessible_Cognition_and_Memory.md#7-evidence-and-source-limits) for reviewed versions of CP01–CP10, DT-11/DT-12/DT-15, cognitive research and Cosmos guidance. Additional source: [Cosmos Form Error Recovery](https://github.com/Double-FW/Cosmos-UX-Design/blob/main/journeys/form-error-recovery/guide.md) (blob f4359815, developing design guidance reviewed 1 Jan 2027); not proof of implemented or tested behaviour. Clinical and external design evidence informs adaptation only; it does not override Double FW design or establish conformance.

| External source | Date, status, strength and limits |
| --- | --- |
| [W3C Natural Language Interface Accessibility User Requirements](https://www.w3.org/TR/2022/DNOTE-naur-20220903/) (NAUR, V04/S04) | 3 Sep 2022 Group Draft Note, notably needs 12–13 and §§6.2–6.6; informative user needs, not WCAG AA, authority to collect voice data or a requirement to force retries. |
| Bleakley et al., [Exploring Smart Speaker User Experience for People Who Stammer](https://eprints.gla.ac.uk/284307/) (V07); [full accepted manuscript](https://discovery.dundee.ac.uk/ws/portalfiles/portal/90204557/bleakley2022exploring.pdf) | ACM ASSETS, 22 Oct 2022; peer-reviewed, 11 participants over three weeks. Direct evidence of experiences and barriers, not current ASR accuracy, universal pause durations or evidence for speech therapy. |
| Jaddoh, Loizides and Rana, [Interaction between people with dysarthria and speech recognition systems: A review](https://orca.cardiff.ac.uk/id/eprint/148933/1/asstech.pdf#page=2) (V08) | Online 18 Apr 2022, issue 2023; peer-reviewed review, accepted manuscript reviewed. The abstract reports 36 studies and a 2011–2020 review period, while the manuscript inclusion criteria state 2011–2022; the discrepancy is unresolved. Supports investigation of recognition barriers, not current comparisons or universal word-error thresholds. Full publisher text unavailable. |
| Tadimeti, Georgila and Traum, [Evaluation of Off-the-shelf Speech Recognizers on Different Accents in a Dialogue Domain](https://aclanthology.org/2022.lrec-1.645.pdf) | June 2022, peer-reviewed, full paper reviewed. Contextual recognition differences; no present-day model ranking or guarantee of accent coverage. |
| Koenecke et al., [Racial disparities in automated speech recognition](https://www.pnas.org/content/pnas/117/14/7684.full.pdf) | 23 Mar 2020, peer-reviewed, full paper reviewed. Five historical US recognition systems and 115 speakers; supports investigation of disparities, not inferring identity from speech or current vendor performance. |
| Kagan et al., [Training volunteers as conversation partners using Supported Conversation for Adults with Aphasia: a controlled trial](https://pubs.asha.org/doi/abs/10.1044/1092-4388%282001/051%29) | June 2001, peer-reviewed, abstract reviewed; 20 trained and 20 control volunteers. Evidence for human conversation partner strategies; not a validated AI intervention or universal method. |
| [Aphasia Institute Supported Conversation](https://www.aphasia.ca/communication-tools-communicative-access-sca/); [ASHA Aphasia](https://www.asha.org/practice-portal/clinical-topics/aphasia/), [Dysarthria in Adults](https://www.asha.org/practice-portal/clinical-topics/dysarthria-in-adults/) | Specialist/professional guidance, dates not established, accessed 1 Jan 2027. Acknowledging competence, supporting expression and verifying meaning; clinical context, not product standards or permission to diagnose. |
| [ASHA AAC](https://www.asha.org/practice-portal/professional-issues/augmentative-and-alternative-communication/) and [RCSLT AAC](https://www.rcslt.org/speech-and-language-therapy/clinical-information/augmentative-and-alternative-communication/) | Specialist/professional guidance, dates not established, accessed 1 Jan 2027. Supports user-centred communication methods and partner strategies; not product compatibility claims or a universal AAC solution. |
| Sengupta et al., [On the Robustness of Intent Classification and Slot Labeling in Goal-oriented Dialog Systems to Real-world Noise](https://aclanthology.org/2021.nlp4convai-1.7.pdf) | Nov 2021, peer-reviewed workshop paper, full text reviewed. Supports testing variations; no disability participant evidence or current accuracy guarantee. |
| Zhao et al., [Evaluating Robustness of Large Language Models Against Multilingual Typographical Errors](https://aclanthology.org/2026.acl-long.729.pdf) | July 2026, peer-reviewed proceedings, full text reviewed. Model testing on simulated multilingual typos; not user research with dyslexic people, universal robustness or an instruction to silently change input. |

WCAG 2.2 and WCAG2ICT have the distinct statuses recorded in W3 and V01/V02. Legal applicability and incorporation into law remain for W10. Evidence does not identify a universal endpoint timeout, confidence threshold, number of retries or speech accuracy threshold. Test actual supports and alternative routes; do not silently generalise platform mechanisms or clinical approaches to every product. No product tests or participant research have been undertaken for W4.
