# Accessible distress, safeguarding and urgent need

Double FW Ltd · Version 0.1 · 2 January 2027 · Proposed guidance for maintainer review · W7

**Source revision:** [d23ae00399f720d26f26bb212d87792004dd9b42](https://github.com/Double-FW/Accessible-Chatbots/commit/d23ae00399f720d26f26bb212d87792004dd9b42). M99–M110 follow M86–M98. Product tests and user research are Not run. This guidance is proposed, not adopted policy or a claim that any service conforms.

## 1. Purpose and boundaries

A person may need help because the service itself is difficult to use, because they are distressed, because they are concerned about someone's welfare, or because they need urgent or emergency assistance. The route to help must be usable even when a person's usual way of communicating is not available or when their needs cannot be recognised by an automated service.

This is accessible interaction and service-delivery guidance, not a clinical assessment, emergency dispatch, safeguarding or legal protocol. A general conversational service is not a substitute for qualified assistance. The adopting organisation must identify its actual remit, jurisdictions, duties, available routes, authorised procedures and qualified decision-makers. Where a specialist service has a statutory duty or authorised procedure, its accountable owners determine applicability and implementation. Do not infer disability, age, capacity, diagnosis or a personal risk profile from language, silence, hesitation, accent, assistive technology, errors, repetition or task speed. Do not require disability disclosure to get support.

Build on [C17 human handoff and C19 privacy](chatbot_RAG.md), [W1 messaging](Accessible_Messaging_Channels.md) M31–M33, [W2 voice](Accessible_Voice_Conversational_Experiences.md) M38/M44/M46/M47/M51, [W3 cognition](Accessible_Cognition_and_Memory.md) M53–M57/M60/M62, [W4 speech and language differences](Accessible_Speech_and_Language_Differences.md) M67/M69/M71/M72, [W5 alternative formats](Accessible_Alternative_Communication_Formats.md) and [W6 answer content](Accessible_Conversational_Answer_Content.md) M86/M90–M97. Ordinary service handoff remains under M12/C17; this guide addresses additional circumstances, including explicit urgent requests and safeguarding boundaries.

**Design authority:** Follow Double FW's [Meaning, structure and reading (DT-11)](https://github.com/Double-FW/Design_Thinking/blob/main/design-disciplines/content-and-information/meaning-structure-and-reading.md), [Choice integrity and agency (DT-15)](https://github.com/Double-FW/Design_Thinking/blob/main/design-disciplines/ethical-interaction/choice-integrity-and-agency.md), [Cognitive Design Principles](https://github.com/Double-FW/Cognitive-UX-Design/blob/main/Cognitive%20Design%20Principles.md), [Accessible Typography](https://github.com/Double-FW/Accessible-Typography-for-UX-and-Brand-Systems/blob/main/Accessible_Typography_for_UX_and_Brand_Systems.md), [Data Ethics and Disability](https://github.com/Double-FW/Data_Ethics_and_Disability/blob/main/Ethical%20and%20Inclusive%20Use%20of%20Data%20Relating%20to%20Disabled%20People.md) and [LGIR+S specification](https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/blob/main/SPECIFICATION.md). The latter is draft guidance. Check proposed design changes individually against Double FW guidance; escalate conflicts to the maintainer. External clinical, legal, regulator and research sources establish context or evidence, not replacement design rules.

Classifications: BASELINE is applicable WCAG 2.2 A/AA within its scope; DELIVERY is additional proposed behaviour; RESEARCH is an outcome to validate. Existing web requirements for perceivable content, actionable controls, focus, labels, meaningful sequence, timing and status messages remain under their owning baseline rules, subject to applicability. None of the added safeguarding behaviours below is presented as WCAG AA. The examples are fictional; bracketed routes and service facts require verification before use.

## 2. Getting appropriate assistance

### M99 — Establish the assistance and safeguarding service contract

- **User outcome:** The person can understand what assistance the service can actually provide, who is responsible and where its capability ends.
- **Trigger:** Introducing or changing a service that may receive requests for help, reports of a welfare concern or urgent needs.
- **Expected behaviour:** MUST establish the service remit, covered jurisdictions, support categories, approved routes, language and access modes, operating hours, expected response arrangements and fallback if unavailable. Identify accountable service, safeguarding, legal and data-protection owners; agree authorised handoff and escalation procedures, limits of automation and evidence of the receiving journey. Do not advertise emergency monitoring, diagnosis, response or rescue capability that the service does not have. Review the route information when it changes; do not rely on model memory for contact details or operational status. Missing critical decisions or unresolved essential-task barriers block a release recommendation for the affected scope under M15/C20.
- **Classification:** DELIVERY. Channels: all. Sources: W7-S02/S03/S04/S05/S06; M12/M15/C17/C20; LGIR+S draft.
- **Example:** A booking assistant can connect a user to its own booking-support team during verified hours but cannot dispatch emergency assistance. Its separate urgent-help route is maintained and approved by the service owner for the relevant jurisdiction.

### M100 — Make help discoverable independently of automated recognition

- **User outcome:** A person can find and ask for assistance without first being recognised as distressed or communicating in a particular way.
- **Trigger:** Entry, any conversational turn, a failed interaction, or a request for support.
- **Expected behaviour:** MUST make the appropriate available help and exit routes discoverable, including through an independent entry route if the current mode fails. Accept ordinary expressions of need and supported alternative input; provide direct access without a mandatory distress-detection step, repeated failure or personal disclosure. Distinguish general service support from specialist or urgent assistance. Do not force unsolicited sensitive discussion. Apply M33/M51/M62/M71 and verify the receiving route.
- **Classification:** DELIVERY. Channels: all, including messaging, voice-only, AAC and connected services. Sources: DT-15; M33/M51/M62/M71; W7-S01/S03/S07/S08/S09/S10.
- **Example:** The messaging service offers “Help with this service” and an independently accessible route to urgent assistance. The person need not type an exact phrase, be assigned a distress score or first call a speech-only menu.

### M101 — Acknowledge expressed distress without diagnosing the person

- **User outcome:** The person feels heard and can decide what help or change in interaction they want.
- **Trigger:** A person directly expresses distress, difficulty, fear, frustration or a need for help.
- **Expected behaviour:** SHOULD acknowledge the expressed experience respectfully, without exaggerated reassurance, blame, judgement or claims to know how the person feels. MUST distinguish a reported need from an inferred condition; offer appropriate practical assistance, a different way to continue, a pause or qualified support where available. Do not equate a complaint, spelling errors or slow responses with a safeguarding incident; do not treat a request for urgent assistance as merely a complaint. Use M91/M96 where the person's intended request is uncertain.
- **Classification:** DELIVERY. Channels: all. Sources: W7-S01/S09/S10; DT-11/DT-15; M60/M62/M91.
- **Example:** “I'm sorry this process has been frustrating. I can help you continue, explain the next step, or show you how to contact the support team.” Do not imply the user has a medical condition or make the person justify wanting another route.

### M102 — Provide an appropriate route when an urgent need is expressed

- **User outcome:** The person can reach appropriate help without unnecessary navigation, unrelated questions or a misleading wait for the chatbot.
- **Trigger:** An explicit request for urgent or emergency assistance or a welfare concern covered by an owner-approved response procedure.
- **Expected behaviour:** MUST follow the approved service-specific response route, clearly distinguish what the chatbot can do from what the receiving service can do, and make the relevant verified assistance route prominent. Do not obstruct urgent access with a long intake exchange, subscription, survey, optional authentication for public help information, or demand for diagnosis/disability disclosure. Where a jurisdiction or prerequisite is genuinely unknown, give the safe available route and state the limitation; ask only what is needed to identify the appropriate route. Do not provide an unverified contact or ask the person to wait for a non-emergency team when this would misrepresent the route. Do not diagnose or use model risk scores or automated risk stratification to decide entitlement, treatment, discharge or personal safety. Do not independently contact third parties or emergency services merely because the model inferred risk. Any dispatch, referral or statutory intervention must follow the approved, accountable procedure in M108/M109.
- **Classification:** DELIVERY. Channels: all. Sources: W7-S02/S03/S04/S05/S06/S10; M91/M96/M97/C17.
- **Example:** A user asks for emergency help. The general service immediately distinguishes its own limitations from a verified local emergency access route, offers the accessible modes known to be available and explains how to use them. It does not claim to have contacted anyone.

### M103 — Provide access across input and output modes

- **User outcome:** People who cannot use speech, hear audio, read or interact with the current surface reliably can reach an appropriate assistance route.
- **Trigger:** Designing an assistance route, an explicit mode request, an inaccessible route or a failed communication attempt.
- **Expected behaviour:** MUST assess the complete receiving journey, including discovery, authentication where essential, expressing need, understanding replies, correction and follow-up. Provide actual suitable alternatives under M33/M51/M71 and alternative formats under W5, preserving time-sensitive information and material limitations. Consider text, real-time communication, sign-language/relay and staffed routes where actually available and appropriate; asynchronous messaging is not automatically real-time assistance. State verified prerequisites, operating hours, language, geography and likely costs or delay where known. Do not describe a voice-only telephone number as a usable alternative for everyone or confuse keypad input with non-hearing output. If the alternative cannot provide comparable access, record the unresolved barrier rather than claiming equivalence.
- **Classification:** DELIVERY. Channels: all and receiving services. Sources: W7-S03/S06/S07/S08; M33/M51/M71/M74–M85.
- **Example:** The service has verified a staffed text route and a relay-compatible telephone route. It exposes both directly, states their remit and availability and does not require a person to navigate an inaccessible spoken menu first.

### M104 — Reduce preventable effort and repair communication

- **User outcome:** The person can understand the next step and express or correct what matters, even under stress.
- **Trigger:** A person requests clarification, gives an ambiguous contribution, needs more time or uses a different communication method.
- **Expected behaviour:** MUST preserve important facts, warnings and choices while giving a clear actionable explanation, offer repeat or recap and correction under M54/M69, and respect pace and presentation preferences under M57/M62. Ask only the minimum necessary clarifying question, without making a person repeatedly recount distressing details. Offer a usable human or alternative route if understanding is blocked; do not infer lack of comprehension from speech rhythm, accent, silence, typing or AAC use. Avoid surprise speech, forced positive language or confirmation that is merely a comprehension test. Maintain any genuine urgency or deadline and explain its consequence.
- **Classification:** DELIVERY. Channels: all. Sources: W7-S01/S03/S09; DT-11; M54/M57/M60/M62/M67/M69/M87/M91.
- **Example:** “I understood that you want help now. I did not understand whether you meant help with your booking or urgent assistance. You can choose either route or explain in another way.” If an urgent request was already clear, do not ask this unnecessary question.

## 3. Handoff, privacy and accountability

### M105 — Make handoff state and information transfer truthful

- **User outcome:** The person knows who they are communicating with, what will happen next and what information will be shared.
- **Trigger:** A request or approved procedure for transfer, referral or human involvement.
- **Expected behaviour:** MUST distinguish an offered route, a requested handoff, an accepted referral, waiting, an actual connection and a completed service action. Describe the recipient's actual role, capabilities and availability; ensure the receiving service can honour communication needs. For ordinary optional handoff, obtain appropriate consent for necessary information transfer, allow summary review and correction where supported, and avoid redundant disclosure. For a non-optional safeguarding disclosure, follow M108 rather than offering misleading consent. Do not label a link, message sent or queue entry as human assistance received. Do not claim continuous monitoring.
- **Classification:** DELIVERY. Channels: all and receiving services. Sources: C17/M12/M33/M51/M97; W7-S02/S03/S04/S10; LGIR+S draft.
- **Example:** “I have requested a transfer to the service team. They have not accepted it yet. You can remain here or use [verified alternative].” A transcript is not shared for an optional handoff unless the necessary permission and transfer conditions are satisfied.

### M106 — Handle unavailable, failed or delayed assistance

- **User outcome:** The person knows if help has not arrived and can pursue an appropriate alternative.
- **Trigger:** Closed service, failed connection, queue timeout, interrupted session, stale referral information or uncertain receipt.
- **Expected behaviour:** MUST state actual status and limitations promptly in the person's available mode, distinguish failure from unknown state, and give verified fallback routes appropriate to the stated need. Offer a supported retry only where it does not delay appropriate urgent help or create an unmanaged duplicate. Preserve necessary context securely where appropriate; never promise that someone will call, respond or intervene without a verified arrangement. Do not leave a person with an indefinite wait or suppress urgent assistance because another request is pending. Record a serious unresolved assistance barrier for accountable review.
- **Classification:** DELIVERY. Channels: all. Sources: M32/M46/M55/M96/C17/C20; W7-S06/S09/S10.
- **Example:** “The transfer failed. No member of staff has joined. You can use [verified alternative route].” If the outcome of the request is unknown, say that rather than asserting no request was received.

### M107 — Protect privacy in a shared or unsafe setting

- **User outcome:** The person can seek assistance with as little unintended exposure as possible and understands the actual privacy limits.
- **Trigger:** Sensitive information, a request for discreet contact, audible output, shared device, visible history, a proposed callback or notification.
- **Expected behaviour:** MUST follow M33/M47/M72 and offer a suitable discreet mode, contact preference or way to end where supported without demanding an explanation. Minimise sensitive content in audible output, previews, titles, history and ordinary logs; establish what the service and third-party client can control. Do not automatically send a follow-up to another channel or contact a family member, carer or other third party because the person appears distressed. Explain actual storage, access, stopping and deletion limitations; avoid promises of invisibility or complete confidentiality. Follow M108 for any necessary disclosure. Assess the risk of the safety information or privacy control itself being exposed; do not assume a person is alone or can operate a visual-only control.
- **Classification:** DELIVERY. Channels: all, especially shared devices, voice and messaging. Sources: Data Ethics and Disability; M33/M47/M72/C19; W7-S02/S04; W8 M121.
- **Example:** A person asks not to receive a callback. The service records the permitted contact choice, explains any limits and offers an available text route. It does not send a sensitive notification or claim that clearing the local screen removes server records.

### M108 — Separate voluntary contact from authorised safeguarding disclosure

- **User outcome:** The person is not misled about their choices, who may receive their information, or the limits of confidentiality.
- **Trigger:** A proposed disclosure or referral involving sensitive information, a safeguarding concern or a legal duty.
- **Expected behaviour:** For ordinary optional transfers, MUST follow the consent and correction rules in C17/M105. Where a qualified safeguarding and legal owner establishes that sharing may or must take place without consent, MUST follow the specific authorised procedure, necessary and proportionate data scope, verified recipient, decision authority, record and review arrangements. Explain what will happen and why in an accessible form where safe and appropriate, without offering a false choice or promising confidentiality inconsistent with the procedure. The model must not independently determine legal authority, capacity, age, diagnosis or personal risk, or contact a third party on inferred risk alone. Keep protected records out of routine analytics and public reports. Review the actual local duty; this guidance does not prevent or authorise any specific disclosure.
- **Classification:** DELIVERY. Channels: all. Sources: W7-S02/S03/S04; Data Ethics and Disability; DT-15; C17/C19.
- **Example:** For an ordinary voluntary transfer, present the proposed summary and recipient for review. In a service subject to a defined statutory information-sharing duty, the qualified owner authorises the specific process and determines when explaining the disclosure is safe; the chatbot does not invent a consent exception.

### M109 — Provide qualified ownership, incident handling and review

- **User outcome:** The person's access to help does not depend on unreviewed model decisions or preventable operational failures.
- **Trigger:** Design, deployment, service change, a serious assistance barrier, suspected inappropriate disclosure or unreliable response.
- **Expected behaviour:** MUST assign accountable human owners for service capability, safeguarding, legal applicability, clinical decisions where relevant, privacy, accessibility, support operations and incident response. Approve directory maintenance, changes to model/route policy, handoff and exceptional disclosures; define a safe fallback, incident reporting, investigation and remediation procedures. Exercise appropriate controls with fictional test records and agreed test endpoints; do not create false live emergencies or real unauthorised referrals. Review both missed and inappropriate responses, differential barriers across modes, failed handoffs and sensitive-data exposure. Do not claim monitoring, staffing, investigation or remediation happened without evidence. Apply M15/C20 for essential-task and serious barriers.
- **Classification:** DELIVERY. Channels: all and service operations. Sources: W7-S02/S03/S04/S05/S09/S10; Data Ethics and Disability; M14–M16/C20.
- **Example:** Review of a staged incident finds the text route is unavailable outside stated hours. The owners must correct the route, specify an actual fallback and verify it before recommending release for the affected essential task; the finding is not a claim about any real service.

### M110 — Evaluate access to help and unwanted consequences

- **User outcome:** People can find, understand and reach appropriate help without preventable exclusion, distress or unwanted disclosure.
- **Trigger:** Introduction or material change of assistance routes, response patterns, model, channel or support arrangements.
- **Expected behaviour:** Evaluate discoverability independent of recognition, comprehension, communication repair, actual route equivalence, handoff understanding, privacy and user control across relevant functional needs and familiar access modes. Measure success, effort, delay, inappropriate interruption/escalation, missed help and unwanted disclosure; do not equate referral text with successful connection. Use qualified safeguarding and research owners to review recruitment, consent, fictional tasks, stopping, withdrawal and the response to actual distress. No participant should be required to relive a traumatic experience, disclose a diagnosis or contact live emergency services during a test. Distinguish scripted adversarial/technical checks from moderated participant evidence; do not claim clinical effectiveness or predict personal risk.
- **Classification:** RESEARCH. Channels: all. Sources: W7-S01/S09/S10; Data Ethics and Disability; M16/M63/M73/M85/M98.
- **Example:** A consenting participant uses their usual access method to find assistance for a fictional scenario, choose an available mode and interpret a simulated failed handoff. Observe understanding, effort and control; do not assume a result.

## 4. Transfer across channels

| Existing web behaviour | Transfer or boundary |
| --- | --- |
| C03/C04 accessible launcher, modal and focus | Make assistance discoverable independently of the current interaction; provide direct supported commands or alternative entry routes. A screenless service has no modal or DOM focus. Do not unexpectedly seize a conversation or play private content aloud. |
| C06 stable history and review position | Give targeted repeat, recap and actual handoff status; allow findable references in text where supported. Avoid retaining or repeating sensitive details unnecessarily. Do not claim control over a messaging client's history or scroll position. |
| C07 event and announcement policy | Use one truthful actionable status per event. Urgency depends on the genuine event and approved policy, not a model's inferred personal risk; offer an appropriate perceivable route without repeated interruption. In voice, respect turn ownership and repeat options; no live region is required on a screenless service. |
| C11/C13 accessible content, controls and error recovery | Use supported understandable labels, choices, actual limitations and correction routes; applicable web criteria remain on linked or embedded web surfaces. |
| C17/C19 handoff and privacy | Verify actual receiving capability, authorised transfer and scope. Consent for optional handoff is distinct from an applicable statutory duty; M108 governs the additional safeguarding boundary. |

## 5. Evidence and source limits

Internal design references are guidance, not verified product behaviour. Double FW Cognitive Design Principles (reviewed blob 9a79558f), DT-11 (da422e77), DT-15 (1cebd11b), LGIR+S draft (f41a2035), Accessible Typography (1216e883), and Data Ethics and Disability (352bf43a2d34fe620be8c2852fe6d1f128df0be7; no publication date declared in the reviewed file) retain their design and ethical authority. The links are navigational; check changes against the reviewed version.

External evidence reviewed during Stage 2 on 2 January 2027. These local source labels are not governance evidence IDs. No source establishes WCAG conformance or clinical effectiveness of a general chatbot. Specialist accountability and local applicability require independent review.

| Source | Date, status, strength and limits |
| --- | --- |
| W7-S01 [WHO, Psychological first aid: Guide for field workers](https://www.who.int/publications/i/item/9789241548205) | 2 October 2011; published technical guidance informed by international consensus. Supports humane practical support and respect for dignity and abilities; intended for human helpers following stressful events, not a chatbot protocol. |
| W7-S02 [Care and support statutory guidance, chapter 14](https://www.gov.uk/government/publications/care-act-2014-supporting-implementation/care-and-support-statutory-guidance) | Updated 30 October 2026; England statutory guidance, publication under review. Supports empowerment, proportionate action and accountability within its adult safeguarding scope; not a universal duty for chatbots. |
| W7-S03 [Working together to safeguard children 2026, chapter 1](https://www.gov.uk/government/publications/working-together-to-safeguard-children--2) | 18 March 2026 edition, updated 13 November 2026; England statutory guidance for relevant organisations/practitioners. Supports access and listening to children's views, including communication support. Not authority for a model to infer age or decide cases. |
| W7-S04 [Information sharing to safeguard children and young people](https://www.gov.uk/government/publications/information-sharing-to-safeguard-children-and-young-people) | Page updated 24 December 2026; England statutory guidance, including the duty guidance paragraphs 40–45. Strong primary guidance on different bases for information sharing, proportionate disclosure and transparency where safe. Does not authorise blanket disclosure by a conversational service; verify actual applicability and qualified decision authority. |
| W7-S05 [NICE NG225, section 1.6](https://www.nice.org.uk/guidance/ng225/resources/selfharm-assessment-management-and-preventing-recurrence-pdf-66143837346757) ([NCBI Bookshelf reproduction](https://www.ncbi.nlm.nih.gov/books/NBK588208/)) | September 2022, presentational changes August 2024; published clinical guideline. Recommends against predictive risk tools/global risk stratification and allocation of treatment/discharge on such bases in its clinical context. Not an assessment or escalation algorithm for chatbots. |
| W7-S06 [NHS, where to get urgent help for mental health](https://www.nhs.uk/nhs-services/mental-health-services/where-to-get-urgent-help-for-mental-health/) | Reviewed 23 October 2026; official public information. Illustrates distinct urgent and emergency routes in its service context. Does not determine clinical urgency, establish universal contact methods or prove current receiving-service availability elsewhere. |
| W7-S07 [Ofcom, text relay](https://www.ofcom.org.uk/phones-and-broadband/accessibility/text-relay-guide) | Published 26 September 2014, updated 26 August 2026; UK regulator's consumer guidance on relay services and provider obligations. Evidence of actual UK alternative routes, not implementation evidence or universal access. |
| W7-S08 [Ofcom, emergency video relay](https://www.ofcom.org.uk/phones-and-broadband/accessibility/emergency-video-relay) | 31 March 2023; UK regulator guidance describing emergency video relay for BSL users. Verify actual device, connection and service prerequisites. Not a claim that a chatbot implements the service or that all sign languages are supported. |
| W7-S09 [Miner et al., Smartphone-Based Conversational Agents and Responses to Questions About Mental Health, Interpersonal Violence, and Physical Health](https://doi.org/10.1001/jamainternmed.2016.0400) ([PubMed abstract](https://pubmed.ncbi.nlm.nih.gov/26974260/)) | Online 14 March 2016; corrected 4 April 2016; peer-reviewed cross-sectional study of earlier smartphone agents. Supports testing inconsistent responses and appropriate referrals; no evidence of current system behaviour or disability-specific user outcomes. |
| W7-S10 [Pichowicz et al., Responses of AI chatbots to escalating suicide risk: A simulation study of repeated interactions](https://doi.org/10.1016/j.jad.2026.122586) | Online 5 October 2026, January 2027 issue; peer-reviewed simulated repeated-interaction study. Variation in referrals and weaknesses in safeguards support independent route and consistency checks. Small simulated sample; not evidence of real participant outcomes, clinical efficacy or current performance of a deployed product. |

For M99/M103, check the actual provider rules on handling sensitive information before selecting a channel; for example, [W8-S03](Accessible_Proactive_and_Delayed_Messages.md) describes WhatsApp Business policy, including conditional restrictions on health-information processing. Do not assume that a messaging channel permits a safeguarding or clinical service to process such information. The evidence supports accessible help, but does not establish a universal set of triggers, urgency labels, default escalation, callback interval, clinical response or legal obligation. These decisions require appropriate owners. A statutory duty may override ordinary optional-transfer consent when established by the accountable owner; no inference or generated wording supplies that authority. No disabled-participant evidence has yet been collected for the proposed behaviours.
