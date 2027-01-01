# Accessible messaging channels

Double FW Ltd · Version 0.1 · 1 January 2027 · Proposed guidance for maintainer review · W1

**Source revision:** [a23ddfe3d8dbdb417972c024e2bc310737690cda](https://github.com/Double-FW/Accessible-Chatbots/commit/a23ddfe3d8dbdb417972c024e2bc310737690cda). This is proposed guidance, not adopted policy, an implementation, or evidence of conformance. All associated checks are Not run. The M17–M33 identifiers are proposed continuations of M01–M16; they do not replace existing requirements. For the proposed tests and research, use the [channel testing and optimisation guide](Accessible_Conversational_Channels_Testing_and_Optimisation.md).

## 1. Scope and intended outcomes

Apply this extension to support, transactions, information and other conversational services delivered through WhatsApp Business, Messenger, SMS or RCS, including hybrids and human handoff. A person should be able to discover the service, understand messages, respond using their preferred access method, review information, correct mistakes, recover and achieve a comparable service outcome. Do not assume the messaging application, carrier, device or assistive technology behaves uniformly.

Use the [delivery methodologies](Accessible_Chatbot_Delivery_Methodologies.md), [interface reference](Inclusive_Chatbot_Interface_Reference.md), [compact RAG](chatbot_RAG.md) and [testing brief](Accessible_Chatbot_Testing_Brief.md) for shared principles. The [LGIR+S discussion draft](LGIR_S_Design_Thinking_for_Accessible_Chat.md) supplies proposed design thinking, not independent evidence or an adopted requirement. Apply requirements at the appropriate boundary: service-generated content and decisions; transport and API; receiving application and device; connected service or handoff. Identify what each party controls and verify the combined experience.

**Classification:** BASELINE means a specifically applicable WCAG 2.2 A/AA criterion, not a blanket claim for a native messaging application or network. Apply [WCAG2ICT](https://www.w3.org/TR/wcag2ict/) as informative interpretation where relevant; determine separately applicable ICT, sector and legal obligations with an accountable owner. DELIVERY means additional behaviour or process adopted for the service (which may also be required under another applicable obligation). RESEARCH means a candidate outcome to evaluate with affected people, not a pass/fail conformance claim. Never infer disability, age or diagnosis from message content, typing speed, device, AT use or request history. Let anyone request a different presentation without disclosure.

MUST denotes a proposed delivery expectation, subject to applicability and accountable adoption; SHOULD permits a justified, evidenced alternative. The examples are fictional and illustrative, not observed output.

## 2. Channel capability and responsibility

### M17 — Establish the channel contract

- **User outcome:** The person can use the intended service without hidden dependence on unavailable platform functionality.
- **Trigger:** Commissioning, a new channel, SDK/API/client change, or capability mismatch.
- **Expected behaviour:** The service MUST record supported platform, API and client versions, devices, carrier/region where relevant, languages, relevant access modes, message types and limits, presentation ownership, interaction lifetime, delivery state meanings, privacy, costs and actual alternate routes. Check capability where the provider supports it, and verify on real devices. Record inaccessible platform behaviour, affected journeys and accountable mitigations; do not imply that a third-party limitation excuses service exclusion. Do not infer an access need from a capability signal.
- **Classification:** DELIVERY. Channels: all four, hybrids. Sources: M01/C01/C18, S01–S09, S13.
- **Example:** RCS is unavailable on the receiving device; the service offers an equivalent text route, rather than sending a rich-card interaction it cannot deliver.

### Reference capability snapshot (reviewed 1 January 2027)

| Channel | Documented capacity and behaviour | Limits of evidence |
| --- | --- | --- |
| SMS | 140-octet payload; commonly 160 GSM-7 or 70 UCS-2 code units in one segment; commonly 153/67 when using an 8-bit concatenation reference, or 152/66 with a 16-bit reference. | Carrier/provider limits, encoding and headers affect the counts. Extension characters can occupy additional units; emoji may use multiple units. Protocol reassembly is not guaranteed client usability. |
| WhatsApp Cloud API | Plain text up to 4,096 characters; interactive reply body up to 1,024; up to three predefined reply buttons. | Limits are per documented message type, not a recommended reading length. Confirm API version, client rendering, availability and media types. |
| Messenger | Text, attachments, business templates and template quick replies supported in the reviewed official material. | Current standalone quick-reply counts, text limits and presentation/lifetime not verified; check current official documentation and deployment before relying on them. |
| Google RCS for Business | 3,072 UTF-16 code units in text; 25 characters per suggestion; persistent and transient suggestions have distinct limits and client support. | Provider-specific snapshot; do not assume all RCS clients support persistence, cards or action types. Check current client capability and delivery status. |

These figures are technical constraints from S06–S09, not accessibility thresholds. Do not strip accents, necessary language characters or essential content to reduce cost. Address cost and availability explicitly where they affect equality of access.

## 3. Message content, length and sequence

### M18 — Present manageable, complete messages

- **User outcome:** The person can understand what matters and act without undue reading or memory effort.
- **Trigger:** An answer contains several topics, a decision, conditions, or lengthy explanation.
- **Expected behaviour:** Put the purpose, essential conditions and next action together. Use short paragraphs, meaningful labels and plain language; offer more detail, one step at a time, or a summary on request without losing access to the complete content. Preserve deadlines, exceptions, eligibility and consequences in shorter versions. Avoid arbitrary universal length thresholds.
- **Classification:** DELIVERY. Channels: all. Sources: M09/C11, S03, S10.
- **Example:** Prefer “You can change your appointment until Friday at 5 pm. No fee applies before that time. Reply ‘change’ or ‘details’.” Avoid “You can change it for free” with the deadline in an unrelated later message.

### M19 — Split and order messages without losing meaning

- **User outcome:** A reply stays understandable after delayed, partial, or reordered delivery.
- **Trigger:** A message exceeds the actual transport limit or a multi-message answer is intentionally chosen.
- **Expected behaviour:** Count using the provider's actual encoding and message-type limits. Do not split a grapheme cluster, escape sequence, link, amount/unit, date, instruction or condition in a way that changes its meaning. Prefer complete semantic units; where separately visible messages form a sequence, use an intelligible sequence indicator and task reference when useful. Avoid repeated long preambles and unnecessary message bursts. Distinguish a single concatenated SMS from multiple separate application messages; do not promise reassembly. If critical information is incomplete or stale, do not invite a consequential decision until it is restored. Permit a request for the complete answer or summary.
- **Classification:** DELIVERY. Channels: all, especially SMS. Sources: M02/M06/M10, C02/C06/C12, S06–S09.
- **Example:** “Booking ABC: step 1 of 2 — choose a date. No booking has been made.” Do not send a detached “you will be charged” after a decision without its applicable amount and conditions.

### M20 — Validate content length and segmentation with users

- **User outcome:** Users receive the information in a form they can understand and revisit, without excessive notifications or effort.
- **Trigger:** Selecting chat message granularity, detail defaults or automated splitting rules.
- **Expected behaviour:** Compare one complete message with shorter coherent messages using the same task information. Examine completion, recall of conditions, notification burden, loss of place and recovery using preferred AT. Evaluate with affected users before fixing a default. Allow preferences without requiring disclosure.
- **Classification:** RESEARCH. Channels: all. Sources: M16/C22, S03, S06–S09. No optimum established.
- **Example:** Compare a complete eligibility message against two coherent messages with a clear final decision point.

## 4. Choices, replies and actions

### M21 — Provide understandable and recoverable choices

- **User outcome:** The person knows what they can choose and can respond without memorising hidden commands.
- **Trigger:** The service presents a menu, suggested reply or structured choice.
- **Expected behaviour:** Name options by outcome; preserve their relationship to the question. If numbered choices are used, give the list in the current context and support repetition or a plain-language response where feasible, with an honest alternative when free text is unsupported. Avoid requiring a number alone if it could refer to more than one question. Clarify ambiguous, invalid or unexpected replies without discarding progress. Do not assume that a free-text prompt is easier than a small set of choices.
- **Classification:** DELIVERY. Channels: all; numbered text especially SMS. Sources: M05/M09/M10, S03/S04.
- **Example:** “For your delivery: 1. Change date. 2. Keep date. Reply with the number or choice.” If another question is active and “1” is ambiguous, ask which choice they mean.

### M22 — Make controls and their consequences equivalent

- **User outcome:** The person can choose an action and understand whether it sends a reply, opens a link or commits a change.
- **Trigger:** A button, quick reply, rich card, URL or other platform action is offered.
- **Expected behaviour:** Use distinctive meaningful labels and instructions. Verify the actual client, including when suggestions disappear, become inactive or are unsupported. Retain meaningful text describing the question and available choices; where interaction is not usable, provide a text or other equivalent route. Bind actions to the correct question and state. On selection, confirm what was chosen where needed. Re-evaluate a stale or superseded control rather than acting on it; use M10/C13 for consequential confirmation.
- **Classification:** DELIVERY. Channels: WhatsApp, Messenger, RCS; text equivalent may be SMS. Sources: M05/M06/M11, C05/C13/C14/C18, S07–S09.
- **Example:** A “Cancel booking” quick reply opens a review with booking reference, consequences and a way to correct or decline; a delayed tap on an expired offer does not cancel another booking.

### M23 — Avoid reliance on unavailable presentation and interaction semantics

- **User outcome:** Information and choices make sense in plain text, speech and braille, regardless of decorative formatting.
- **Trigger:** Generating headings, lists, links, emphasis or instructions.
- **Expected behaviour:** Use supported structure when available, with clear wording that survives formatting loss. Do not present raw markup or spacing-based tables that become unintelligible. Do not depend on colour, visual alignment or bold text alone to convey meaning. Test punctuation, language switching, labels, bidirectional text and link destinations on supported clients. Provide clear context before an exposed URL; do not rely on visual previews. Apply C11 and applicable web requirements to linked content.
- **Classification:** DELIVERY. Channels: all. Sources: M06/M09, C06/C11, S01–S04, S07–S09.
- **Example:** “Appointment status: confirmed” rather than a green dot alone; “Read the cancellation policy: [URL]” rather than a bare link.

## 5. Emoji, GIFs and emotional meaning

### M24 — Preserve factual and emotional meaning

- **User outcome:** The person receives the message's meaning and tone without having to interpret an emoji or GIF.
- **Trigger:** The service adds standard or custom emoji, stickers, emoticons or GIFs.
- **Expected behaviour:** Use these as contextual or expressive additions, not the sole carrier of important instructions, state or consequential choices. Use clear accompanying words; avoid excessive repetition and ambiguous cultural references. Do not ban expressive symbols indiscriminately and do not alter a person's own input unnecessarily. A user may request a text-only presentation. Do not infer their needs from their use or non-use of emoji.
- **Classification:** DELIVERY. Channels: all where symbols supported. Sources: M09/C11, S10–S12.
- **Example:** “Your booking is confirmed. Thanks for choosing us!” can accompany a celebratory emoji; sending a lone tick as confirmation is insufficient.

### M25 — Provide context-appropriate equivalents for meaningful non-text content

- **User outcome:** Someone who cannot see an image, sticker or custom emoji receives its relevant information or function.
- **Trigger:** Service-controlled web content contains a meaningful non-text item.
- **Expected behaviour:** Meet SC 1.1.1 with an appropriate text alternative or applicable exception. Decorative items must be ignorable by AT in the web implementation; describe the purpose rather than a filename or arbitrary short code. Evaluate each item in context. For native/third-party messaging, M27 applies when an authoring field or semantic alternative is unavailable.
- **Classification:** BASELINE — WCAG 2.2 SC 1.1.1 (A) for applicable web content. Channels: web surfaces associated with all four, including controlled web views. Sources: C14/T36, S01/S02, S12.
- **Example:** A meaningful custom status image conveys “Payment received” through a suitable text alternative; avoid a description of its decorative shape alone.

### M26 — Avoid flashing and uncontrolled moving content

- **User outcome:** Service-controlled web content does not expose the person to prohibited flashing.
- **Trigger:** Creating or displaying a flashing or animated visual on an applicable web surface.
- **Expected behaviour:** Meet SC 2.3.1: do not flash more than three times in any one second unless below the applicable general and red-flash thresholds. Use appropriate analysis before exposure; never recruit people to test suspected unsafe flashing. Prefer non-flashing content. Distinguish flashing from motion, and assess animation controls separately under M28.
- **Classification:** BASELINE — WCAG 2.2 SC 2.3.1 (A), where applicable. Channels: web surfaces associated with all four. Sources: C10/T30, S01/S12.
- **Example:** Use a static confirmation illustration rather than a flashing celebration.

### M27 — Mitigate client limitations for meaningful symbols and media

- **User outcome:** A third-party or limited client does not make essential information inaccessible.
- **Trigger:** Sending meaningful image, chart, sticker, custom emoji, audio, video or attachment, or when semantic alternative fields are unsupported.
- **Expected behaviour:** Supply the relevant meaning/function in adjacent ordinary text or an equivalent accessible artefact or route; custom emoji descriptions must be meaningful when supported. Verify spoken and braille output, and whether the platform exposes the authored alternative. Provide the task-relevant information and necessary values, not merely “image”. For time-based media, apply relevant media requirements to controlled web content and document the separate format scope; offer appropriate transcripts/captions/visual descriptions. An inaccessible formatting field cannot be repaired by pretending markup works. Avoid data-heavy media where an equivalent low-bandwidth route exists. Follow M11/C14–C15 for independent artefact assessment.
- **Classification:** DELIVERY. Channels: all as supported. Sources: M11, C14–C16/T36–T39/T49, S01, S04, S10–S13.
- **Example:** A GIF showing how to reset a device is accompanied by text instructions; an image of an appointment is accompanied by the date, time and action in text.

### M28 — Control motion and automatic updates where required

- **User outcome:** The person can control distracting movement and auto-updating information.
- **Trigger:** Automatically starting moving, blinking or scrolling information lasting more than five seconds and presented alongside other content, or information that starts updating automatically and is presented in parallel with other content (no five-second minimum for this branch).
- **Expected behaviour:** Apply the pause, stop or hide route (or for auto-updating information the applicable frequency control), subject to the actual conditions and essential exception in SC 2.2.2. A library of approved assets should avoid rapid or unnecessary animation; assess limitations in third-party clients with M29.
- **Classification:** BASELINE — WCAG 2.2 SC 2.2.2 (A), applicable web content. Channels: controlled web surfaces linked to messaging. Sources: C10/T30, S01/S12.
- **Example:** A looping instructional animation alongside text has an operable pause mechanism when the criterion applies.

### M29 — Use safe and adaptable animation in messaging clients

- **User outcome:** The person can receive the same message without unnecessary motion or sensory load.
- **Trigger:** Sending an animated emoji, sticker or GIF on a third-party client.
- **Expected behaviour:** Prefer static, non-flashing images, especially when autoplay, motion settings or stop controls cannot be assured. If animation is essential to meaning, assess it before dispatch and provide an equivalent static/text route. Check transparent and opaque backgrounds in light, dark and high-contrast presentations; avoid assuming transparency gives good contrast. Verify client behaviour rather than claiming the service can suppress recipient-side autoplay. Offer a text-only or non-animated service-controlled presentation without requiring diagnosis.
- **Classification:** DELIVERY. Channels: all supporting animated media, including MMS/RCS where enabled. Sources: C09/C10, S10–S12.
- **Example:** Send a static congratulatory image and warm text instead of an indiscriminate rapidly animated sticker.

### M30 — Evaluate emotional equivalence and symbol interpretation

- **User outcome:** Recipients perceive comparable reassurance, warmth, dignity and clarity without disproportionate effort or sensory burden.
- **Trigger:** Designing service tone, custom imagery or a text-only alternative.
- **Expected behaviour:** Compare messages with and without expressive symbols using actual language, context, client and AT. Ask what the message means and how it feels; distinguish preference from successful comprehension. Include screen reader, braille, cognitive and sensory access needs. Do not extrapolate from sighted author preferences to recipients.
- **Classification:** RESEARCH. Channels: all. Sources: M16/C22, S10–S12, LGIR+S discussion draft.
- **Example:** Compare a warm acknowledgement in text with the same message plus a celebratory symbol; examine whether the response feels equally respectful and clear.

## 6. History, recovery and alternative journeys

### M31 — Find previous information and recover context

- **User outcome:** The person can recover an earlier decision or fact without searching a long chat or remembering a message location.
- **Trigger:** Long history, resumed task, request for earlier details, expired or missing messages.
- **Expected behaviour:** Offer service-controlled summaries, repeat or retrieval commands for authorised context. Include task reference, confirmed decisions, current state, missing information and next step. Distinguish historical information from current verified status; do not promise retrieval where history has been deleted or privacy limits apply. Do not require native app search or scroll navigation as the only way to recover essential information.
- **Classification:** DELIVERY. Channels: all. Sources: M06/M09/M10/M13, C06/C11/C12/C19, S03/S04/S09.
- **Example:** “Your last confirmed booking is ABC, Tuesday at 10 am. We were checking a change; none was confirmed.”

### M32 — Reconcile delivery, delayed replies and uncertain outcomes

- **User outcome:** Delayed, duplicated or lost messages do not cause confusion, duplicated execution or misleading state.
- **Trigger:** Transport timeout, lost receipt, partial sequence, duplicate inbound event, stale reply or channel fallback.
- **Expected behaviour:** Distinguish accepted by provider, delivered where evidence exists, read where supported, and actual service outcome. None proves comprehension or successful action. Use message/request identifiers, correlate responses with task and version, reconcile authoritative state, deduplicate and make consequential operations idempotent where supported. Do not blindly retry or send fallback messages on uncertain delivery; follow verified provider-specific receipt/revocation rules. Where unresolved, state uncertainty and offer a way to check. Keep retry behaviour separate from consent for additional messages and disclose material expiry.
- **Classification:** DELIVERY. Channels: all. Sources: M02/M10, C02/C12/C13, S06–S09.
- **Example:** “Your change request was received, but I cannot confirm the new booking yet. Reply ‘check status’.” Do not send “Booking confirmed” based only on a transport receipt.

### M33 — Provide a usable equivalent route and protect privacy

- **User outcome:** A person can leave an unusable channel, continue an essential task and retain control of personal information.
- **Trigger:** Inaccessible client, unavailable feature, failed delivery, request for another route, sensitive information or handoff.
- **Expected behaviour:** Identify an actual usable alternative independently of the failed interaction; compare information, actions, cost, delay, authentication, support and privacy with the original service. Provide understandable entry and next steps, not a generic promise of support. Obtain appropriate consent and allow correction of any transferred summary; minimise data and avoid unsolicited disclosure in previews or shared-device notifications. Do not require disclosure or force a person to use voice. Record unresolved essential-task exclusion for accountable release review. Evaluate equivalence with the [channel testing and optimisation guide](Accessible_Conversational_Channels_Testing_and_Optimisation.md) (C17/C19/C20/C22).
- **Classification:** DELIVERY. Channels: all and connected service. Sources: M12–M16, C17/C19/C20/C22, S04/S09/S13.
- **Example:** “If these reply options are not usable, you can use the accessible booking form or contact text support. I can prepare a short summary for you to review before sharing.”

## 7. Translating web-specific rules

| Existing web rule | Messaging replacement or boundary |
| --- | --- |
| C03–C04 launcher, DOM region and modal focus | Discoverable channel entry and alternative route; do not assert control over the receiving app's focus or navigation. |
| C05 labelled composer, shortcuts and ARIA | Use supported client controls; supply clear text instructions and reply alternatives; assess platform accessibility separately. |
| C06 preserve scroll and review anchor | Enable deliberate retrieval, summaries, task references and safe re-entry. Do not promise native scroll-position control. |
| C07 live-region ownership | Manage authored message events, duplicates and bursts; test actual device announcements; do not add imaginary ARIA to native messages. |
| C08 token-stream output | Prefer complete coherent message units; distinguish a visible draft/partial answer from transport delivery; stop/recovery contracts where supported. |
| C09/C10 visual tokens and motion | Apply controlled asset design and web criteria where relevant; document client-controlled display preferences and motion. |
| C12–C13 error and transaction handling | Apply equivalent service state, correlation, confirmation and correction across delayed replies. |
| C14–C16 rich content and media | Use supported message types plus meaningful alternatives; validate the actual client and artefacts. |

## 8. Source register (reviewed 1 January 2027)

S-numbers here are local source references, not governance register identifiers. Link and paraphrase third-party material; do not reproduce the BBC article or research papers. No cited study establishes current product conformance. The sources below are not asserted to be legally mandatory for all messaging services. Refer applicability questions to the accountable owner and W10.

| Ref | Source, date and status | What it supports and what it does not |
| --- | --- | --- |
| S01 | [WCAG 2.2](https://www.w3.org/TR/2024/REC-WCAG22-20241212/), Recommendation, 12 Dec 2024 | Normative web criteria where applicable; not universal native-client law or proof of usability. |
| S02 | [WCAG2ICT](https://www.w3.org/TR/2025/NOTE-wcag2ict-22-20251211/), Group Note, 11 Dec 2025 | Informative non-web interpretation, not conformance standard. |
| S03 | [W3C Making Content Usable](https://www.w3.org/TR/2021/NOTE-coga-usable-20210429/), Working Group Note, 29 Apr 2021 | Cognitive design and memory support; not additional AA criteria or universal numeric thresholds. |
| S04 | [W3C NAUR](https://www.w3.org/TR/2022/DNOTE-naur-20220903/), Group Draft Note, 3 Sep 2022 | Natural language interface needs and mode continuity; work in progress, non-normative. |
| S05 | [EN 301 549 V4.1.1](https://www.etsi.org/deliver/etsi_en/301500_301599/301549/04.01.01_60/en_301549v040101p.pdf), published European standard, Sep 2026 | ICT requirements scoped by clause; current OJ citation not verified, not WCAG alone. W10 to verify. |
| S06 | [ETSI TS 123 040 V19.0.0](https://www.etsi.org/deliver/etsi_ts/123000_123099/123040/19.00.00_60/ts_123040v190000p.pdf), Oct 2025; [Twilio encoding guide](https://www.twilio.com/docs/glossary/what-sms-character-limit), live, accessed 1 Jan 2027 | SMS transport and encoding; not recommended comprehension lengths, guaranteed delivery or universal provider limits. |
| S07 | [Meta WhatsApp text](https://developers.facebook.com/documentation/business-messaging/whatsapp/messages/text-messages) and [reply buttons](https://developers.facebook.com/documentation/business-messaging/whatsapp/messages/interactive-reply-buttons-messages), live v27.0 documentation, accessed 1 Jan 2027 | Documented API capability and limits; not client/AT accessibility. |
| S08 | [Meta Messenger text](https://www.postman.com/meta/messenger-platform-api/request/0mu35la/text-message) and [business template v27.0](https://developers.facebook.com/docs/graph-api/reference/messenger-business-template), live documentation, accessed 1 Jan 2027 | Text and message template capability; standalone quick-reply details remain unverified; not AT results. |
| S09 | [Google RCS send messages](https://developers.google.com/business-communications/rcs-business-messaging/guides/build/messages/send), updated 22 Dec 2026; [best practices](https://developers.google.com/business-communications/rcs-business-messaging/guides/learn/best-practices), updated 21 Dec 2026 | Provider-specific capability, limits and delivery reconciliation; not all RCS implementations or proof of equivalent access. |
| S10 | Tigwell, Gorman and Menzies, [Emoji Accessibility for Visually Impaired People](https://eprints.bournemouth.ac.uk/33854/1/tigwell-gorman-menzies-CHI2020.pdf#page=1), CHI 2020, peer-reviewed; [author abstract](https://benjgorman.com/publications/emoji-accessibility) | 58 survey participants and 11 interviews; specific barriers and expression needs; no universal ban or current-client guarantee. |
| S11 | Griggio, Gorman and Tigwell, [Party Face Congratulations!](https://doi.org/10.1145/3641014), 2024, peer-reviewed; [author-hosted paper](https://pure.au.dk/ws/files/451669854/3641014.pdf) | 116 sighted participants' message-editing strategies; not recipient effectiveness. |
| S12 | Curran, Hardie and McFarlane, [BBC GEL – How to make custom emojis and GIFs accessible](https://www.bbc.co.uk/gel/features/how-to-make-custom-emojis-and-gifs-accessible), published 7 Apr 2021, organisational implementation guidance | User supplied full text; original page could not be opened independently. Supports careful use, meaningful descriptions, clarity, limiting animation and avoiding flash. Not a normative standard or empirical validation. BBC companion animated-images article remains unverified. |
| S13 | [UK Disability Unit Accessible Communication Formats](https://www.gov.uk/government/publications/inclusive-communication/accessible-communication-formats), updated 17 Jun 2026, official guidance; [RNIB accessible social media](https://www.rnib.org.uk/living-with-sight-loss/assistive-aids-and-technology/tv-audio-and-gaming/guide-to-accessible-social-media/), accessed 1 Jan 2027, practitioner guidance | Practical formats, alternatives and careful emoji use; not legal applicability or platform testing. |

## 9. Evidence and implementation boundary

Use the [channel testing and optimisation guide](Accessible_Conversational_Channels_Testing_and_Optimisation.md) for expert cases with real client/device/AT combinations, transport edge cases, deliberately stale choices, delivery uncertainty, formatting and rich media, and research comparing information, action, service and emotional equivalence. Every new case starts Not run. No platform accessibility result, participant result, legal decision or conformance claim has been made. Preserve all existing IDs and source/evidence roles. Review provider limits and client behaviour on change.
