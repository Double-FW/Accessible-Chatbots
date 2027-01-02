# Accessible proactive and delayed messages

Double FW Ltd · Version 0.1 · 2 January 2027 · Proposed guidance for maintainer review · W8

**Source revision:** [d23ae00399f720d26f26bb212d87792004dd9b42](https://github.com/Double-FW/Accessible-Chatbots/commit/d23ae00399f720d26f26bb212d87792004dd9b42). M111–M123 follow M99–M110. Product tests and user research are Not run. This guidance is proposed, not adopted policy or a claim that any service conforms.

## 1. Purpose and boundaries

A future message can help a person remember an intention, return to a task or understand a service change. It can also interrupt them, expose sensitive information, mislead them about an expired action or make it difficult to stop unwanted contact. The goal is useful, understandable and controllable communication, not increased engagement for its own sake.

Build on [W1 messaging](Accessible_Messaging_Channels.md) M19–M23/M31–M33, [W2 voice](Accessible_Voice_Conversational_Experiences.md) M38/M46/M47/M51, [W3 cognition and memory](Accessible_Cognition_and_Memory.md) M54–M59/M62, [W4 speech and language differences](Accessible_Speech_and_Language_Differences.md) M71/M72, [W6 answer content](Accessible_Conversational_Answer_Content.md) M86/M90/M92/M95–M97, [W7 distress and urgent need](Accessible_Distress_Safeguarding_and_Urgent_Need.md) M99–M109, and [C07/C08/C12/C13/C19](chatbot_RAG.md). M59 owns the optional memory-aid principle; M32 owns ordinary asynchronous conversation delivery and duplicate handling. This guide adds future contact, delayed delivery, control and re-entry.

**Design authority:** Follow Double FW's [Meaning, structure and reading (DT-11)](https://github.com/Double-FW/Design_Thinking/blob/main/design-disciplines/content-and-information/meaning-structure-and-reading.md), [Choice integrity and agency (DT-15)](https://github.com/Double-FW/Design_Thinking/blob/main/design-disciplines/ethical-interaction/choice-integrity-and-agency.md), [Cognitive Design Principles](https://github.com/Double-FW/Cognitive-UX-Design/blob/main/Cognitive%20Design%20Principles.md), [Prospective memory and reliable memory aids](https://github.com/Double-FW/Cognitive-UX-Design/blob/main/Prospective_Memory_and_Reliable_Memory_Aids.md), [Accessible Typography](https://github.com/Double-FW/Accessible-Typography-for-UX-and-Brand-Systems/blob/main/Accessible_Typography_for_UX_and_Brand_Systems.md), [Data Ethics and Disability](https://github.com/Double-FW/Data_Ethics_and_Disability/blob/main/Ethical%20and%20Inclusive%20Use%20of%20Data%20Relating%20to%20Disabled%20People.md) and [LGIR+S specification](https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/blob/main/SPECIFICATION.md). Check each proposed design change against Double FW's guidance. Platform, legal and research evidence supports these design decisions but does not replace them. No universal ideal frequency, spacing between messages, font or alert threshold is specified.

Classifications: BASELINE is applicable WCAG 2.2 A/AA within its actual scope; DELIVERY is additional proposed behaviour; RESEARCH is an outcome to validate. Existing applicable web timing, structure, focus, accessible controls, error recovery and status-message requirements remain under their owning baseline rules. Additional future contact and notification behaviours are not presented as WCAG AA. A device permission, an explicit contact preference, a platform opt-in and a lawful basis for processing are distinct. A preference does not by itself establish legal permission to send. The service's accountable owners determine the law and platform policy applicable to each purpose, recipient and channel. Examples are fictional and assume the specified service capability has been verified.

## 2. Communication intent and control

### M111 — Establish the purpose and delivery contract

- **User outcome:** The person can distinguish information about their task, a requested reminder, optional promotion and essential or urgent communication.
- **Trigger:** Introducing or changing a feature that sends later or initiates contact outside the person's current turn.
- **Expected behaviour:** MUST document the sender, purpose, recipient, channel, expected timing, action, expiration, privacy implications and control available for each message category. Separate transactional service updates, requested cues/reminders, promotional communication and owner-approved essential/urgent notices; categories may overlap and owners must resolve actual purpose and obligations. Do not mix promotional content into necessary service updates. Verify platform policies, application permissions, actual delivery capability and alternative routes; do not treat provider category names as legal classifications. Explain the purpose and available controls in the service entry or preference setting.
- **Classification:** DELIVERY. Channels: messaging, native and web notifications, other supported outbound channels including voice callbacks. Sources: W8-S01/S02/S03/S04/S05/S06; DT-15; M59/C19.
- **Example:** A service distinguishes “Booking updates”, “Reminders you request” and “Offers”. A necessary booking cancellation notice is not used to sell an unrelated upgrade.

### M112 — Obtain and confirm meaningful future-contact choices

- **User outcome:** The person understands and chooses the purpose, channel, recipients, timing and persistence of optional future contact.
- **Trigger:** Scheduling a reminder, enabling optional alerts or choosing to receive further contact.
- **Expected behaviour:** MUST present a deliberate understandable choice of the actual available purpose, channel and relevant timing/frequency, including declining where optional. Confirm the actual saved settings and explain how to change or stop them. Separate a one-off reminder from recurring contact, promotion and transcript retention; do not bundle unrelated consent, preselect additional purposes, infer preferences from behaviour, disability or assumed memory needs, or require disclosure to request a reminder. Check actual authorisation, legal basis and platform rules with the owner separately; distinguish a permission request and its result from a service preference.
- **Classification:** DELIVERY. Channels: all supported future contact. Sources: DT-15; Data Ethics and Disability; M59/M62/M72; W8-S01/S02/S03.
- **Example:** “Send one text reminder on Friday at 10 am? It will not subscribe you to offers.” Show the verified channel, actual timing and privacy implications if relevant. A refusal leaves the underlying task available.

### M113 — Make communication preferences, pause and stop accessible

- **User outcome:** The person can find, review, change or stop optional contact without unnecessary effort or loss of the underlying service.
- **Trigger:** An active schedule or preference, an explicit stop/change request, or re-entry after a preference change.
- **Expected behaviour:** MUST offer a clear accessible route to review and change the relevant schedule, categories, channel and persistence, including pause, resume or stopping optional contact where offered. Accept supported ordinary expressions of intent and platform opt-out mechanisms; avoid forced voice, unrelated account closure, punishment or repeated persuasion. Explain scope (one reminder, category, all optional messages or a channel), confirm what was actually changed and what remains, retain only the necessary record of suppression, and apply M119 to already pending messages. Do not require someone to receive another optional message to regain control. Do not promise that a channel controlled by another provider can be muted or deleted by the service.
- **Classification:** DELIVERY. Channels: all supported future contact and preferences surfaces. Sources: DT-15; M59/M62/M72; W8-S01/S03/S04/S05.
- **Example:** “Your weekly reminders are paused until 1 March. Booking changes will still be sent under the service's stated arrangements.” If the pause was not saved, say so and offer a recovery route.

### M114 — Support predictable timing and frequency

- **User outcome:** The person can receive useful information at an appropriate time without excessive interruption or missing a material deadline.
- **Trigger:** Scheduling, changing or repeating a proactive message, or a change of the person's chosen timezone or timing.
- **Expected behaviour:** SHOULD offer meaningful timing and frequency options where supported, including a one-off cue, grouped optional updates or no optional reminders. MUST describe the actual schedule, timezone and relevant date/deadline, distinguish quiet periods from a guarantee of delivery, and resolve ambiguous local times or daylight-saving changes under an agreed service rule. Avoid unnecessary repeated prompting, stacking duplicates or attention-maximising timing. Consider the consequence of delaying a genuinely time-sensitive update; do not promise timing precision beyond the channel contract. Do not impose a single cadence based on diagnosis, age or a general research finding.
- **Classification:** DELIVERY. Channels: all supported future contact. Sources: M20/M57/M59; Double FW prospective memory; DT-15; W8-S04/S05/S06/S07.
- **Example:** “One reminder on 15 March at 9 am UK local time, before the 5 pm submission deadline.” Where the provider can only attempt delivery at that time, describe it as an attempt rather than a guarantee.

### M115 — Respect quiet settings and interruption preferences

- **User outcome:** The person can control when and how the service interrupts them, including when using other assistive or communication technology.
- **Trigger:** An outbound message, notification priority choice, quiet period, a device permission change or user-selected mute.
- **Expected behaviour:** MUST respect the person's service choices and available platform-level notification/permission controls. Use the actual supported notification categories and ordinary priority unless an owner-approved exception applies under M122; do not intentionally circumvent a mute or quiet period by switching channels or promoting an ordinary message to urgent. Avoid unsolicited audio on shared devices. Do not claim that the service knows all device-level settings or can guarantee how the host presents a notification. Where possible provide a non-interrupting route to review missed information; if quiet controls are not supported, explain the limit and offer an available alternative.
- **Classification:** DELIVERY. Channels: native and web notifications, messaging, voice and other supported future contact. Sources: W8-S03/S04/S05; M23/M47/C07; DT-15.
- **Example:** Optional status updates remain available in the service's message history when the person pauses interruptions. The service does not send an additional text simply because the app notification was suppressed.

### M116 — Make the message meaningful without relying on memory

- **User outcome:** The person understands who sent the message, why it arrived, what it refers to and what to do next.
- **Trigger:** Delivery of a reminder, update or other proactive message.
- **Expected behaviour:** MUST identify the service and relevant task in a privacy-appropriate way, state the reason, whether action is needed, current deadline and actual next action or review route. Distinguish a reminder from a confirmed service action (M59/M97); preserve material conditions under M87/M90. Use Double FW content design, channel-appropriate structure and repeat/recap instead of depending on icon, colour, sound or remembered context alone. Provide a meaningful re-entry route under M120; avoid artificial urgency, vague calls to action, or revealing private information in a preview (M121).
- **Classification:** DELIVERY. Channels: all supported future contact. Sources: DT-11/DT-15; M31/M54/M59/M86/M87/M90; W8-S01/S03.
- **Example:** “Your saved application has not been submitted. Review it by Friday at 5 pm through [actual secure route].” The public preview can use neutral wording where sensitive context is involved.

## 3. Delivery, change and recovery

### M117 — Distinguish scheduling, sending, delivery and acknowledgement

- **User outcome:** The person knows what has happened and what remains uncertain, rather than assuming a missed or unseen message has been acted on.
- **Trigger:** Scheduling, provider acceptance, delivery receipt, acknowledgement, unavailable receipt or failure.
- **Expected behaviour:** MUST distinguish the actual evidence for each state, distinguish message delivery from service-task completion and present relevant uncertainty to the person. Use only verified status signals supported by the selected channel and provider. A scheduled event, provider message ID, device delivery indication, read indicator or notification impression does not prove that a particular person understood or acted on it. Follow M32 for lost acknowledgements and idempotent recovery; offer an accessible way to check authoritative task state. Do not infer refusal, agreement or disability from inactivity.
- **Classification:** DELIVERY. Channels: all supported future contact. Sources: W8-S06; M32/M56/M59/M92/M96/M97.
- **Example:** “Your reminder was accepted for delivery, but I cannot confirm it arrived. Your application remains a draft.” Do not describe the application as complete or the recipient as informed on this evidence.

### M118 — Reconcile delayed, expired and duplicate messages

- **User outcome:** The person can distinguish current instructions from stale ones and avoid repeating or losing an important action.
- **Trigger:** Delayed delivery, offline recovery, expired action, duplicate, reordering, changed appointment or superseded deadline.
- **Expected behaviour:** MUST bind messages to stable task/message identity and authoritative current state, define a service-appropriate lifespan and reconcile scheduled or queued content before dispatch where feasible. Use supported expiry/replacement controls only within their documented scope. At re-entry, identify changes, prevent duplicate consequential actions and make stale instructions non-actionable or provide an understandable correction and current route. Distinguish expiry of the reminder/link from the actual task deadline. A delivered copy cannot necessarily be recalled or edited; do not claim deletion. Retain material corrections in a findable form where supported.
- **Classification:** DELIVERY. Channels: all supported future contact. Sources: W8-S06; M19/M32/M55/M56/M95/C12.
- **Example:** A reminder for an earlier appointment appears after a rebooking. Opening its link displays the current appointment, explains that the earlier reminder is out of date and does not allow a duplicate booking.

### M119 — Reconcile preference changes and pending sends

- **User outcome:** The person can stop or change future contact and understand what might already be in transit.
- **Trigger:** Cancelling or rescheduling a reminder, opt-out, pause, permission revocation, channel change or concurrent send.
- **Expected behaviour:** MUST apply the latest authoritative preference and authorisation before dispatch where the service controls it, cancel or suppress pending optional sends where possible and prevent repeated sends after the change. Reconcile concurrent requests with the provider's actual cancellation and expiry capabilities; communicate the known state and limits, including messages already accepted or in flight that cannot reliably be withdrawn. An old queued message or reply must not silently reinstate contact. Do not claim an already delivered copy has been removed. Provide an accessible way to report an unwanted message and obtain accountable investigation of repeated failures.
- **Classification:** DELIVERY. Channels: all supported future contact. Sources: W8-S01/S03/S06; DT-15; M32/M59/M96.
- **Example:** “The reminder is cancelled in our service. A message already sent to the provider may still arrive; no further optional reminders are scheduled.” Use this wording only if the actual status and limits are known.

### M120 — Enable secure and understandable re-entry

- **User outcome:** The person can resume the intended task without recalling its full history, duplicating work or being sent to an inaccessible route.
- **Trigger:** Following a delayed message, link, reply, notification action or callback after interruption or expiry.
- **Expected behaviour:** MUST resolve the intended task and show actual current state under M55/M56, including changes, expiry, what is saved and what remains to do. Provide an accessible, appropriately authenticated review route; messages and links must not expose private data or bypass authorisation. Where the person cannot use the linked or prompted interaction, offer an actual comparable alternative under M33/M51. Do not auto-execute a consequential action merely because an old notification was selected; apply M45/M48/M97 and applicable web safeguards. Do not force unnecessary re-entry of information within an applicable process.
- **Classification:** DELIVERY. Channels: all and receiving surfaces. Sources: M31/M33/M38/M55/M56/M58/M97/C13/C19; DT-15; W8-S06.
- **Example:** A person opens a week-old task reminder. The service securely identifies the saved draft, explains any changed condition, and lets the person review, continue or abandon it without submitting on arrival.

### M121 — Protect privacy in previews, audio and cross-channel contact

- **User outcome:** The person can benefit from a future message without unnecessary disclosure on shared or visible devices.
- **Trigger:** A sensitive task or reminder, lock screen, wearable, screen sharing, audible announcement, shared account or contact-mode change.
- **Expected behaviour:** MUST minimise sensitive information in message titles, previews, links, audible announcements and routine logs; explain limitations of device and provider privacy controls. Offer user-chosen discreet communication methods or neutral content with a secure accessible review route where supported, preserving necessary understanding without exposing protected detail. Do not automatically switch channels, contact another person or announce private information aloud. Ensure nonvisual access is not lost by simply hiding all useful information. Apply M107/M108 when safeguarding is involved. Do not claim that a preview setting, local deletion or muted alert guarantees confidentiality.
- **Classification:** DELIVERY. Channels: all supported future contact and connected devices. Sources: Data Ethics and Disability; W8-S04/S05; M33/M47/M72/C19/M107/M108.
- **Example:** A confidential service uses a neutral notification identifying the service only where safe and directs the user to review details after appropriate authentication. The person can choose no optional reminders or a verified private route.

### M122 — Define exceptional essential or urgent communication

- **User outcome:** The person understands truly necessary communications and their available choices, without optional contact being misrepresented as unavoidable.
- **Trigger:** A proposal to send a notice despite an optional-contact pause, delay or ordinary interruption setting.
- **Expected behaviour:** MUST distinguish essential transactional notices and genuine urgent communications from optional reminders/marketing; accountable service, legal, privacy and where applicable safeguarding owners decide the lawful purpose, permitted route, timing, fallback and documented exception. Explain actual limits to stopping such notices and offer a discreet or alternative accessible mode where available. Do not classify a message as urgent solely because of model inference, engagement objectives or inferred disability; do not bypass operating-system or platform controls. Any specialised alerting capability must be separately authorised, verified and tested under actual rules, not assumed by this guide. Never mix promotion into an essential notice. For assistance use M99–M109; this is not an emergency alert protocol.
- **Classification:** DELIVERY. Channels: all supported future contact. Sources: W8-S01/S02/S03/S04/S05; W7 M99/M102/M108/M109; DT-15.
- **Example:** An owner-approved essential cancellation notice remains part of the booking service after optional offers are stopped. It explains the actual cancellation and recovery route, does not advertise a new offer, and respects the person's supported channel and privacy choices.

### M123 — Evaluate usefulness, interruption and re-entry

- **User outcome:** Future contact helps people achieve their intended outcome with acceptable effort, control, privacy and satisfaction.
- **Trigger:** Introduction or change of categories, cadence, channel, priority, controls, message content or delivery/re-entry policy.
- **Expected behaviour:** Evaluate whether people understand why contact happened, control it, remember or recover the intended task, distinguish outdated content and return successfully. Compare missed deadlines, confusion, duplicate actions, unwanted interruptions, unwanted contact/privacy exposure, effort, task success and satisfaction; include those who benefit from reminders and those who prefer fewer messages, without inferring diagnoses or comparing speed alone. Use consenting participants with relevant functional needs, familiar devices and voluntary segmentation. Separate simulated delivery failures and technical state checks from observed participant outcomes. Do not optimise solely for opens, engagement or response speed; review barriers and unintended outcomes with owners.
- **Classification:** RESEARCH. Channels: all. Sources: W8-S07; Double FW prospective memory and cognitive research/data plan; Data Ethics and Disability; M16/M63/M98.
- **Example:** Compare a chosen one-off reminder and optional grouped updates in a fictional application task. Observe whether participants can control contact, interpret delayed information and resume successfully without undue interruption; no result is assumed.

### Message states and meanings

These are proposed state distinctions, not required provider status names. A channel may support only some of them. Record the actual evidence and label a state as unknown when the signal is missing; do not promote a state on the basis of an assumption.

| State | Meaning and consequence |
| --- | --- |
| Scheduled | The service has saved an authorised request to attempt future contact. It has not necessarily sent anything. |
| Cancelled or suppressed | The service will not initiate the affected pending send under its current control. This does not prove that an in-flight or already delivered copy has been withdrawn. |
| Accepted for delivery | The provider has accepted a send request. Receipt, presentation and reading are not established. |
| Delivered or presented | A supported signal establishes the stated technical event within its scope. It does not establish the recipient's identity, comprehension or action. |
| Acknowledged | The supported mechanism records an explicit acknowledgement. It is not necessarily informed understanding, approval or completion of the underlying task. |
| Failed, expired or unknown | Evidence establishes a failure or expiry, or a reliable outcome cannot be determined. Distinguish them; provide an appropriate review or recovery route. |

The task state is independent: for example, an acknowledged reminder does not mean an application has been submitted. Delivery and task outcomes require their own evidence. These distinctions support M117–M120.

## 4. Transfer across channels

| Existing web behaviour | Transfer or boundary |
| --- | --- |
| C07 single announcement owner, persistent status and stable focus | Coordinate actual message/notification events and accessible review. Do not duplicate every provider event through additional speech or alerts. A third-party messaging client controls its own announcement behaviour; a screenless service has no DOM live region. |
| C06 preserve scroll and history position | Preserve identifiable task/message context, current state, repeat and recap. Host scroll control and durable history cannot be assumed. |
| C08/C12 stop/cancel, pending generation and errors | Distinguish stopping generation, cancelling a future send, pausing contact and ending the current task. Reconcile queued/in-flight state and actual delivery evidence; not all delivered messages can be recalled. |
| C09–C11 text, reflow, structure and typography | Apply existing Double FW design rules and applicable baseline on controlled presentations, actual supported message structure in third-party clients, meaningful spoken orientation in voice; do not claim control of host presentation. |
| C13/C19 timing, authentication and privacy | Keep stale actions and private information secure, permit accessible re-entry and confirmation; do not equate a tapped notification with consent or successful completion. |
| C17 human handoff | A scheduled callback or referral is a separate state from actual human contact. Verify capability and consent/authority; follow W7 for urgent requests and safeguarding. |

## 5. Evidence and source limits

Internal design references are guidance, not verified product behaviour: DT-11 (reviewed blob da422e77), DT-15 (1cebd11b), Cognitive Design Principles (9a79558f), prospective memory draft (b0a3edd5), LGIR+S draft (f41a2035), Accessible Typography (1216e883), Data Ethics and Disability (352bf43a2d34fe620be8c2852fe6d1f128df0be7; no declared publication date in reviewed file). Check subsequent changes against Double FW design guidance.

External evidence reviewed during Stage 2 on 2 January 2027. Local source labels are not governance evidence IDs. Vendor behaviour must be checked in the implemented versions and configurations, including assistive technology and third-party clients.

| Source | Date, status, strength and limits |
| --- | --- |
| W8-S01 [GOV.UK, direct marketing](https://www.gov.uk/marketing-advertising-law/direct-marketing) | Current official explanatory guidance reviewed 2 January 2027, no publication date established in reviewed page. Supports identifiable purpose and practical opt-out. Does not set out all legal exceptions or establish an applicable lawful basis. |
| W8-S02 [Data (Use and Access) Act 2025 factsheet: PEC Regulations](https://www.gov.uk/government/publications/data-use-and-access-act-2025-factsheets/data-use-and-access-act-factsheet-pec-regulations) | 27 June 2025; official explanatory material, including changes to the rules on electronic direct marketing by charities. Not consolidated law or verification of commencement and applicability for a given service. Detailed PECR and ICO sources could not be opened in Stage 2; W10 and the adopting organisation's legal owner must verify applicable requirements. |
| W8-S03 [WhatsApp Business Messaging Policy](https://business.whatsapp.com/policy) | Updated 1 January 2026; published platform policy on WhatsApp Business, including opt-out and initiation rules. Strong authority for that platform; not a requirement for all channels or a legal determination. Recheck current policy and approved message capability. |
| W8-S04 [Apple, change notification settings on iPhone](https://support.apple.com/en-gb/guide/iphone/iph7c3d96bab/ios) | Current published platform documentation reviewed 2 January 2027; describes preview choices, scheduled summaries and Focus. Actual presentation varies with user settings, app and OS version. Not a guarantee of privacy, delivery or user perception. |
| W8-S05 [Android, create and manage notification channels](https://developer.android.com/develop/ui/compose/notifications/channels) | Updated 24 December 2026; published developer documentation describing channels and user control. Applies to supported Android versions/configurations only; device and assistive-technology verification required. |
| W8-S06 [Firebase Cloud Messaging, set the lifespan of a message](https://firebase.google.com/docs/cloud-messaging/customize-messages/setting-message-lifespan) | Updated 18 December 2026; published developer documentation. Describes delayed storage, expiry, replacement and acceptance for delivery. FCM-specific; does not establish that a recipient received, read or understood the message, or that all pending or delivered copies can be recalled. |
| W8-S07 [Fitz et al., Batching smartphone notifications can improve well-being](https://doi.org/10.1016/j.chb.2019.07.016) ([publisher abstract](https://www.sciencedirect.com/science/article/abs/pii/S0747563219302596)) | Online 16 July 2019, December 2019 issue; peer-reviewed two-week randomised field experiment (237 participants, recruited through Mechanical Turk, using a custom Android app). Supports evaluating predictable delivery schedules and the trade-off between interruption and missed information. Does not establish the right frequency for every person, disability-specific effects or that switching off all alerts is always beneficial. |

Legal authorisation, message category, technical permission and the user's preference must be considered separately. No law, platform rule or research finding above is labelled WCAG AA. No universal notification frequency, delivery guarantee, permission to bypass quiet controls or disabled-user outcome has been established.
