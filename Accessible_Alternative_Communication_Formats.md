# Accessible alternative communication formats

Double FW Ltd · Version 0.1 · 2 January 2027 · Proposed guidance for maintainer review · W5

**Source revision:** [be9fb5b66e6b2754858b49ad6ab9bd4cacbcb5b3](https://github.com/Double-FW/Accessible-Chatbots/commit/be9fb5b66e6b2754858b49ad6ab9bd4cacbcb5b3). M74–M85 follow M01–M73. Product checks and participant research are Not run; this is not adopted policy, quality certification or a conformance claim.

## 1. Purpose, scope and authority

Sign languages, Easy Read and braille are different forms of communication, not interchangeable substitutes for one another. A person may use several formats or prefer none of them. Plan access to the whole interaction, including questions, decisions, correction, confirmation and assistance, not just the initial answer. Do not infer a person's needs, language, age, diagnosis or capacity, or require disclosure to use an available format.

Use [W1 messaging](Accessible_Messaging_Channels.md) (M18/M23/M27/M33), [W2 voice](Accessible_Voice_Conversational_Experiences.md) (M36/M38/M45/M51), [W3 cognition and memory](Accessible_Cognition_and_Memory.md) (M54/M60–M62), [W4 speech and language differences](Accessible_Speech_and_Language_Differences.md) (M67/M68/M70–M72) and [W6 answer content](Accessible_Conversational_Answer_Content.md). The [RAG](chatbot_RAG.md) C11/C14/C15/C17 and existing media, interface and delivery rules remain applicable to their original scope.

**Design authority:** Follow Double FW's [Accessible Typography for UX and Brand Systems](https://github.com/Double-FW/Accessible-Typography-for-UX-and-Brand-Systems/blob/main/Accessible_Typography_for_UX_and_Brand_Systems.md), [Cognitive Design Principles](https://github.com/Double-FW/Cognitive-UX-Design/blob/main/Cognitive%20Design%20Principles.md), [Meaning, structure and reading](https://github.com/Double-FW/Design_Thinking/blob/main/design-disciplines/content-and-information/meaning-structure-and-reading.md), and [sign-language media production guidance](https://github.com/Double-FW/Accessible-Film-TV-and-Video-Content-Production-Management/blob/main/Accessible_TV_Content_Guidance_for_Production_Teams.md#4-sign-language-access). Check each design proposal against these sources; escalate conflicts, including any external scheme's design conditions, rather than silently introducing a different font, size, layout, symbol convention or design rule. External evidence informs specialist production, quality and research. Do not misrepresent compliance with an external scheme.

**Classification:** BASELINE applies only to applicable WCAG 2.2 A/AA criteria; DELIVERY means additional proposed behaviour within the adopted scope; RESEARCH requires validation. Sign-language interpretation of prerecorded audio in synchronised media (1.2.6) and reading level (3.1.5) are AAA, not AA. Existing applicable A/AA requirements for non-text content, media, structure and reading order, language, keyboard operation, labels and status messages still apply to the relevant web surfaces; see C03–C15 and the interface reference. WCAG2ICT is informative for non-web ICT. The legal basis and service-specific scope require accountable review, not an assumption that all bots must provide every format. Examples below are fictional.

## 2. Choice and equivalence

### M74 — Make format choices discoverable

- **User outcome:** A person can find and choose a suitable communication format without explaining a disability.
- **Trigger:** Entry, an explicit preference, a format-sensitive task or a request for a different explanation.
- **Expected behaviour:** MUST describe the formats and languages actually offered, the type of support (reviewed content, live human, draft or other), availability, and how to change or return. The choice itself must be usable in an appropriate mode. If a service cannot provide a requested format, explain the limitation and a genuine alternative under M33/M51/M71. Do not require failed attempts first or automatically assign a format based on behaviour.
- **Classification:** DELIVERY. Channels: all. Sources: M62/M72; DT-15; Cabinet Office formats; WFD/WASLI; RNIB.
- **Example:** “You can read the information here, choose the reviewed Easy Read guide, or request BSL support [actual routes]. You can change your choice.”

### M75 — Preserve meaning and service outcomes across formats

- **User outcome:** A person can make the same informed choice and complete the task regardless of the available format chosen.
- **Trigger:** Explaining, translating, simplifying, transferring or updating material information.
- **Expected behaviour:** MUST preserve the relevant facts, conditions, exceptions, costs, deadlines, consequences, uncertainty, options and current status; use M54/M56/M60 and W6. Distinguish a general guide from a person's current task state. Check parity against the authoritative current content and actual actions, not word-for-word identity. Identify outdated material, allow correction and confirmation in the selected route, and offer viable support for anything it cannot convey. Do not treat a link to inaccessible information as equivalent completion.
- **Classification:** DELIVERY. Channels: all. Sources: CP04/CP05/CP06; DT-11/DT-15; Cabinet Office; WFD/WASLI; UKAAF.
- **Example:** A reviewed BSL guide describes the cancellation rule, but a person's booking has a different deadline. Provide that actual deadline and an accessible way to confirm or amend the booking; do not rely on the generic video alone.

## 3. Sign-language communication

### M76 — Offer sign-language support appropriate to language and task

- **User outcome:** A signer can obtain understandable information and communicate in their chosen language where the service offers that support.
- **Trigger:** A signed-language request or task identified for provision of signed access.
- **Expected behaviour:** MUST distinguish BSL, ASL and other sign languages, prerecorded translation, live interpretation and sign input. Verify the intended language and audience without inferring it from geography or disability. Provide reviewed signed content for stable information where adopted; for an interactive task, arrange the supported two-way route or qualified human support, stating actual availability and limits. A captioned or text-only reply is not signed communication, though it may be a chosen alternative. Use M74 for preference and M71 for handoff.
- **Classification:** DELIVERY. Channels: video-capable web, messaging, native and hybrid; accessible alternative from screenless services. Sources: Double FW sign-language production guidance; WFD/WASLI; W3C media sign languages; BDA (British Deaf Association).
- **Example:** “We have a BSL video about changing an appointment. For questions specific to your appointment, you can request a BSL conversation [actual route and hours].” Do not describe the video as an interactive interpreter.

### M77 — Commission and review signed content with relevant expertise

- **User outcome:** A person can understand the intended message and comfortably view the signing.
- **Trigger:** New or changed signed content, video delivery, interpreter or translation procurement.
- **Expected behaviour:** MUST involve suitably qualified sign-language professionals and Deaf sign-language users with the relevant language expertise in commissioning and review, including meaning, discourse context, terminology, numerical values, negation, timing and presentation. Follow the Double FW [sign-language media production guidance](https://github.com/Double-FW/Accessible-Film-TV-and-Video-Content-Production-Management/blob/main/Accessible_TV_Content_Guidance_for_Production_Teams.md#4-sign-language-access) for full signing space, framing, lighting and coordination with other content; verify actual playback and access to controls. Record the source version, language, reviewer role, review scope and expiry/change triggers. Keep personal details out of public evidence.
- **Classification:** DELIVERY. Channels: video-capable and hybrid. Sources: Double FW media; WFD/WASLI; W3C media; Hickman et al.; Tanzer et al.
- **Example:** Review a signed explanation of both the fee and its exception against the authoritative service information, then check the signing is not obscured by the chat controls on the actual client.

### M78 — Do not misrepresent automated signing or recognition

- **User outcome:** A person can trust the stated limits and choose a reliable way to communicate.
- **Trigger:** AI-assisted sign translation, avatars, generated video or sign recognition.
- **Expected behaviour:** MUST distinguish an unreviewed draft or experimental output from reviewed translation or a qualified interpreter. Do not present word-to-sign substitution, a generated avatar, or automated recognition as verified meaning or a replacement for qualified support without appropriate independent evidence and accountable review. Do not use unverified automated interpretation as sole evidence of intent, consent or consequential values. Support repair and a human or other user-chosen route, especially for consequential or urgent information. Review language, context, accuracy, privacy and rights before commissioning; do not collect signing video for unrelated training or identity profiling.
- **Classification:** DELIVERY. Channels: video-capable and hybrid. Sources: WFD/WASLI; BDA; Hickman et al.; Tanzer et al.; M70/M72.
- **Example:** An experimental sign recogniser is uncertain whether a person requested a change or a cancellation. No action is taken; offer clarification with appropriate human support or another accessible route.

## 4. Easy Read

### M79 — Distinguish Easy Read from a simpler conversational answer

- **User outcome:** A person can choose reviewed Easy Read information or a different level of explanation without being misled about quality.
- **Trigger:** A request for Easy Read, simpler wording or a different representation, or planned provision of important information.
- **Expected behaviour:** MUST distinguish reviewed Easy Read (a specific accessible format that may combine carefully chosen words and meaningful images), an AI-assisted draft awaiting review, and an unreviewed simpler answer. Do not label the latter two as quality-assured Easy Read. Offer relevant reviewed material where available and a feasible way to receive individual support or review; explain delays and preserve access to urgent or consequential information in a suitable available format. Do not assume all users with learning disabilities need Easy Read.
- **Classification:** DELIVERY. Channels: text, web, native, messaging and hybrid; spoken explanation or supported onward route for voice. Sources: Cabinet Office; Inclusion Europe; Mencap; Mencap/Google DeepMind; M60/M62.
- **Example:** “I can explain that more simply now. This is not checked Easy Read. There is also a reviewed Easy Read guide about appointments [actual link].”

### M80 — Produce, review and maintain Easy Read with intended users

- **User outcome:** The person can use information whose wording, images and organisation have been checked with relevant expertise and intended readers.
- **Trigger:** Preparation or revision of Easy Read material, including AI-assisted drafting.
- **Expected behaviour:** MUST commission appropriate Easy Read expertise and involve people who use Easy Read in reviewing whether meaning, images, sequence, choices and conditions are understandable and accurate. Keep material conditions with the relevant content and provide a route to more detail. Apply Double FW design and typography guidance; choose meaningful illustrations through review, not an automatic image for every sentence. Document source version, review and agreed change triggers. If claiming compliance with a named external scheme or using its logo, verify its actual conditions, credits and permissions and seek approval for conflicts; never claim a check occurred if it did not.
- **Classification:** DELIVERY. Channels: visual, text and hybrid. Sources: Cabinet Office; Inclusion Europe rules and logo conditions; Mencap; Sutherland and Isherwood; Buell et al.; Double FW typography and CP04–CP06.
- **Example:** Review a short explanation of a fee waiver with intended readers; check whether they identify both the fee and when it does not apply. Revise misunderstood wording or imagery, not just the appearance.

### M81 — Keep generated Easy Read drafts within review boundaries

- **User outcome:** A person receives understandable, current information without relying on unverified format labels or losing access while review is pending.
- **Trigger:** Generative rewriting, generated or selected images, translation or a change to the authoritative source.
- **Expected behaviour:** MUST compare draft meaning against the source, including conditions, exclusions, numbers, actions and uncertainty, and check imagery for accuracy and ambiguity. Keep draft and reviewed content distinct; do not reuse a review label after a material change without appropriate review. Provide a real route to current information and timely assistance rather than waiting for draft approval as the only path. AI can assist production but does not itself supply intended-user evidence or a quality certificate.
- **Classification:** DELIVERY. Channels: text, visual and hybrid. Sources: Mencap/Google DeepMind; Martínez et al.; M75/M79/M80; W6.
- **Example:** The source fee changes from £10 to £15. The previous reviewed version is marked outdated; a new draft is reviewed, and the current price and accessible help remain available in the meantime.

## 5. Braille

### M82 — Preserve access through refreshable braille

- **User outcome:** A person using a supported braille display can read and navigate messages, enter or review a response, and complete the task.
- **Trigger:** A text or native surface used with refreshable braille or a request for a braille-compatible route.
- **Expected behaviour:** MUST expose meaningful text, sender, reading order, labels, controls, updates and editable values through the actual client and supported assistive technology; follow existing C04–C07/C09–C12 and M23/M27/M68. Preserve meaning when emoji, images, formatting or visually presented controls are not conveyed. Verify actual reading, panning, navigation, entry, correction and confirmation, rather than assuming a visually readable transcript or a screen-reader speech test proves braille access. Respect supported user language and contracted/uncontracted preferences; do not force a translation table or a fixed number of cells.
- **Classification:** DELIVERY (additional braille-specific verification and behaviour; existing applicable A/AA obligations remain separately owned). Channels: web, native, messaging and hybrid with compatible AT. Sources: RNIB; Apple VoiceOver; Google TalkBack; UKAAF; M23/M27.
- **Example:** A person reviews the fee and cancellation date on a display, enters a date and corrects it using their supported input. If an important button is not exposed by the host, offer an actual equivalent route and record the limitation.

### M83 — Commission specialist braille when a separate format is needed

- **User outcome:** A person receives requested braille material in an appropriate, accurate and usable form.
- **Trigger:** Request for a braille document, physical copy, or electronic braille file where ordinary accessible text does not satisfy the agreed need.
- **Expected behaviour:** MUST establish preferred language, code, format and intended use; use appropriate braille production and proofing expertise. Distinguish ordinary text passed to AT from pre-translated electronic braille and embossed output. Verify file encoding, compatibility, translation of specialist notation, material conditions and risk of double translation for the actual reader setup. Use current relevant braille rules; do not apply physical page or cell constraints to all refreshable displays. Explain delivery timing, privacy and an accessible route to current information while waiting. Do not claim model-generated braille characters or a successful file download prove accuracy or readability.
- **Classification:** DELIVERY. Channels: output/document routes in all services where offered. Sources: UKAAF MS02 and Reading electronic braille; ICEB UEB; RNIB; C15.
- **Example:** Provide a requested specialist-produced braille version of the terms in the agreed format, with proofing and the current source version identified. Check that the electronic file is not translated a second time in the intended reading setup.

## 6. Quality, review and research

### M84 — Keep format claims, status and limitations accountable

- **User outcome:** The person knows which version of information they are using and what assistance is actually available.
- **Trigger:** Publishing, updating, retiring or switching format; host, language or generation changes.
- **Expected behaviour:** MUST maintain an owner-approved record of format, language, source version, production and reviewer roles, supported tasks, limitations, review status and change triggers. Separate review of a static asset from deployed end-to-end behaviour. Withdraw or clearly identify superseded or unreviewed content; preserve viable service access. Escalate unresolved format or legal applicability decisions to accountable owners. Do not report an unsupported format, missing evidence or an inaccessible onward route as a pass.
- **Classification:** DELIVERY. Channels: all. Sources: M13–M16; M75/M77/M80/M83; LGIR+S draft; Cabinet Office formats.
- **Example:** A revised cancellation policy invalidates the old signed and Easy Read versions. Identify what is unavailable or outdated, arrange review, and keep current conditions accessible through an agreed route.

### M85 — Evaluate equivalent access with people who use the formats

- **User outcome:** People can understand information, contribute, choose and complete a task with acceptable effort and satisfaction in their preferred format.
- **Trigger:** New or revised format, translation, client capability, media controls or onward route.
- **Expected behaviour:** Research with consenting Deaf sign-language users of the relevant language, people who use Easy Read, and braille readers using familiar tools, with accessible consent and participation. Include people with intersecting needs where appropriate. Check comprehension of material conditions, task completion, correct choices, contribution and repair, delays, autonomy, effort, privacy and satisfaction across the actual journey; do not use recall alone or infer a diagnosis. Report scope, disagreements, barriers and untested variants. Do not substitute generated artefacts, expert inspection, or simulated users for participant evidence.
- **Classification:** RESEARCH. Channels: all applicable. Sources: Double FW cognitive research and data plan; M16; Sutherland and Isherwood; Buell et al.; WFD/WASLI; UKAAF.
- **Example:** Ask participants to use their preferred format to compare two fictional appointment options, explain the material condition in a suitable way and change a choice. No outcome is presumed.

## 7. Transfer across channels

| Existing web behaviour | Transfer |
| --- | --- |
| Scroll position, semantic history and focus (C04/C06) | Keep review position on actual compatible visual or braille surfaces. On screenless voice, offer targeted repeat and recap; do not claim to provide sign language or braille through audio. Offer the supported alternative route. |
| Text alternative or captions for media (C14) | Retain applicable media alternatives; they complement, not necessarily replace, a chosen signed format. Verify signing and controls in the actual renderer. |
| Rich content rendered by the service (C14/C15) | Host messaging may not expose alt text, layout or media playback controls. Preserve meaning in available text and offer an equivalent onward route; verify actual clients, including braille. |
| Text styling and reading order (C06/C09/C11) | Follow Double FW design and user preferences on controllable surfaces; specialist braille needs its own code, format and proofing, not web typography. |
| Confirmation and help (C13/C17) | Preserve choice, material terms and actual confirmation, correction or handoff in a communicable format; a translated opening message alone does not provide an accessible task. |

## 8. Evidence and source limits

Sources reviewed 1 January 2027. Dates below are publication/update dates where established, not assumed from URL paths. Source links do not license copying third-party material into this MIT repository or its dataset.

| Source | Date, status, strength and limits |
| --- | --- |
| Double FW [sign-language production guidance](https://github.com/Double-FW/Accessible-Film-TV-and-Video-Content-Production-Management/blob/main/Accessible_TV_Content_Guidance_for_Production_Teams.md#4-sign-language-access) | v1.2-semantic, 20 Nov 2026, reviewed blob 3d0cdc55; practitioner design authority for production, not a chatbot legal obligation or evaluation result. |
| Double FW [Accessible Typography](https://github.com/Double-FW/Accessible-Typography-for-UX-and-Brand-Systems/blob/main/Accessible_Typography_for_UX_and_Brand_Systems.md); [Cognitive Design Principles](https://github.com/Double-FW/Cognitive-UX-Design/blob/main/Cognitive%20Design%20Principles.md); [Meaning, structure and reading](https://github.com/Double-FW/Design_Thinking/blob/main/design-disciplines/content-and-information/meaning-structure-and-reading.md); [Choice integrity and agency](https://github.com/Double-FW/Design_Thinking/blob/main/design-disciplines/ethical-interaction/choice-integrity-and-agency.md) | Typography v1.0-semantic, 18 Sep 2026, blob 1216e883; CP blob 9a79558f; DT-11/DT-15 developing draft guidance 19 Dec 2026, blobs da422e77/1cebd11b. Design authority; no universal font or proof of outcome. See W3 source register. |
| [WFD/WASLI statement on signing avatars](https://wfdeaf.org/wfd-wasli-issue-statement-signing-avatars/) | 14 Mar 2018, professional position; language and interpretation context, caution about replacement of qualified interpreters. Not a current product comparison or technical standard. |
| [W3C WAI sign languages and media](https://www.w3.org/WAI/media/av/sign-languages/) | Updated 17 Sep 2024, informative guidance, not normative WCAG. Supports audience language and presentation considerations, not proof of translation quality. |
| [British Deaf Association: AI and BSL discussion paper](https://bda.org.uk/ai-bsl-discussion-paper/) | 11 Apr 2025, discussion paper; Deaf-led expertise and opportunities/risks, not a final standard or blanket prohibition. |
| Hickman et al., [BSL is not for sale: a Deaf-led approach to AI procurement](https://www.crassh.cam.ac.uk/research/publications/bsl-is-not-for-sale-a-deaf-led-approach-to-ai-procurement/) | 4 Sep 2025, academic report, full report reviewed. Supports Deaf-led procurement; not legal advice or product verification. |
| Tanzer et al., [Sign-language discourse-context research](https://aclanthology.org/2024.emnlp-main.360/) | Nov 2024, peer-reviewed, publisher abstract reviewed; ASL discourse-context evidence in the studied sample, not BSL or real-time chatbot accuracy. |
| Cabinet Office [Accessible communication formats](https://www.gov.uk/government/publications/inclusive-communication/accessible-communication-formats) | Updated 17 Jun 2026, official guidance. Distinguishes Easy Read and plain English, timely format provision; not a universal design prescription or WCAG AA. |
| Inclusion Europe [Information for all](https://easy-to-read.inclusion-europe.eu/wp-content/uploads/2014/12/EN_Information_for_all.pdf) and [European logo conditions](https://easy-to-read.inclusion-europe.eu/european-logo/) | Dates not confirmed, practitioner rules and scheme conditions. Logo requires adherence to its applicable rules and checking with at least one person with intellectual disability; not a harmonised standard or automatic permission to claim compliance. |
| [Mencap Easy Read](https://www.mencap.org.uk/easy-read) | Live charity guidance, date not established. Relevant practice and human checking; not proof that every image or particular format works for every person. |
| Sutherland and Isherwood, [Systematic review of Easy Read evidence](https://doi.org/10.1111/jppi.12201) | Dec 2016, peer-reviewed systematic review, publisher abstract reviewed; 11 varied studies, mixed image findings. No universal image rule or proof of impact for chat. |
| Buell et al., [Easy Read comprehension study](https://doi.org/10.1111/jar.12666) | Mar 2020 issue (online Oct 2019), peer-reviewed, publisher abstract reviewed; 60 adults, no significant main effects of linguistic simplification or mediation, a post hoc difference between certain mediated conditions. Does not establish that Easy Read is ineffective or always effective. |
| Martínez et al., [Study of AI-assisted Easy Read adaptation](https://doi.org/10.3389/fcomp.2024.1394705) | 8 Oct 2024, peer-reviewed, methods/results reviewed. Spanish Llama2 and expert-adapter evaluation of sports regulations; not evidence of real-time reviewed Easy Read or intended-user comprehension. |
| [Mencap/Google DeepMind Easy Read Co-Creator](https://www.mencap.org.uk/what-we-do/accessibility/google-deepmind-easy-read-co-creator-tool); [launch](https://www.mencap.org.uk/press-release/nearly-half-people-learning-disability-have-missed-important-information) | 19 Nov 2026 launch, provider/charity documentation; tool shaped and tested by people with learning disabilities, human review and editing remain essential. Not independent evidence of accuracy, time savings or task outcomes. |
| [RNIB braille displays](https://www.rnib.org.uk/living-with-sight-loss/assistive-aids-and-technology/reading-and-writing/an-rnib-guide-to-braille-displays-for-blind-and-partially-sighted-people/) | Live specialist guidance, date not established, supports device-dependent input/output; not a conformance result. |
| UKAAF [MS02 braille minimum standards](https://www.ukaaf.org/wp-content/uploads/2020/03/MS02-UKAAF-Minimum-standards-Braille.pdf); [Reading electronic braille](https://www.ukaaf.org/wp-content/uploads/2020/03/Reading-Electronic-Braille.pdf) | June 2012 / 2017, specialist production guidance. Accuracy, proofing, encoding and double translation; physical constraints do not automatically apply to refreshable displays. |
| [ICEB Unified English Braille rules](https://iceb.org/publications/ueb/) | 3rd edition 2024, authoritative for UEB, not every language/code. Rulebook licensing differs from MIT; link, do not reproduce. |
| [Apple iPhone braille display guidance](https://support.apple.com/guide/iphone/use-a-braille-display-iph73b8c43/ios); [Google TalkBack braille displays](https://support.google.com/accessibility/android/answer/3535226?hl=en) and [editing](https://support.google.com/accessibility/android/answer/6007083?hl=En) | Live platform documentation, date not established. Supported input/output and preferences depend on OS, device and client; no universal app compatibility. W9 will address platform-specific behaviour. |
| [WCAG 2.2](https://www.w3.org/TR/2024/REC-WCAG22-20241212/) | W3C Recommendation 12 Dec 2024, normative in its scope. 1.2.6 and 3.1.5 AAA; applicable A/AA criteria remain distinct. No general chatbot accessibility or legal conclusion. |
| [British Sign Language Act 2022](https://www.legislation.gov.uk/ukpga/2022/34); [Equality Act 2010 s20](https://www.legislation.gov.uk/ukpga/2010/15/section/20) | UK legislation, relevant provisions extend to England, Wales and Scotland (Great Britain): BSL Act Royal Assent 28 Apr 2022, ss1–2 in force 28 June 2022, s3 marked prospective in reviewed revised text; s2 reporting excludes communications with individual members of the public. Equality Act s20 concerns reasonable adjustments within applicable scope, including accessible information formats where s20(6) applies. Neither establishes a blanket requirement for every chatbot to implement a signed or Easy Read mode; The independent Stage 6 reviewer could open BSL Act s4 and indexed primary legislative text, but direct opening of the two full cited legislative pages was blocked in that review. W10 and accountable legal review address applicability and recheck the current revised text. |

The evidence supports careful language-specific provision, specialist review and meaningful access but does not settle universal format preferences, quantitative success thresholds or equivalence of automated translation. Image effects in Easy Read studies are mixed; a peer-reviewed study that could not be opened was excluded. Actual review, device compatibility and participant understanding remain to be established.
