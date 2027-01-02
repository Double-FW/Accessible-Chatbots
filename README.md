# Accessible Chatbots

Prompt templates, retrieval guidance, and reference material for designing, implementing, testing, and continuously improving inclusive chatbot experiences.

## Overview

This repository is a practical knowledge base for teams building accessible conversational interfaces. It supports product delivery, engineering implementation, accessibility review, and ongoing optimisation for chatbot experiences that are usable across a wide range of user needs, devices, and jurisdictions.

The materials are platform-agnostic and intended to be adapted to project-specific design systems, chat SDKs, and host applications. They are designed to support inclusive, reviewable, and defensible delivery decisions rather than to provide a turnkey chatbot implementation.

## Repository contents

| File | Description |
| --- | --- |
| [`AGENTS.md`](AGENTS.md) | Repository governance, task rules, source map, retrieval expectations, and delivery instructions for maintainers and contributors. |
| [`Accessible_Branded_Chatbot_Generation_Prompt_Template.md`](Accessible_Branded_Chatbot_Generation_Prompt_Template.md) | A project-input template and implementation brief for generating or reviewing a branded chatbot experience. |
| [`Accessible_Chatbot_Delivery_Methodologies.md`](Accessible_Chatbot_Delivery_Methodologies.md) | Delivery requirements, ownership, governance, and methodology guidance for accessible chatbot work. |
| [`Accessible_Chatbot_Testing_Brief.md`](Accessible_Chatbot_Testing_Brief.md) | Testing strategy, evidence expectations, and QA guidance for accessible chatbot delivery and release. |
| [`Inclusive_Chatbot_Interface_Reference.md`](Inclusive_Chatbot_Interface_Reference.md) | Interaction rationale, interface guidance, and accessibility considerations for chatbot experiences. |
| [`chatbot_RAG.md`](chatbot_RAG.md) | Compact retrieval-augmented generation (RAG) knowledge base covering core rules and chunked guidance. |
| [`Reusable generation prompt.md`](Reusable%20generation%20prompt.md) | Standalone reusable prompt for generating or reviewing chatbot design and implementation work. |
| [`LICENSE`](LICENSE) | Licensing information for the repository. |

## Messaging and voice channels

The proposed W1/W2 extension covers conversational journeys beyond a web panel. Apply relevant web guidance only to applicable surfaces; determine other ICT and legal obligations separately.

- [Messaging channels](Accessible_Messaging_Channels.md) — WhatsApp, Messenger, SMS and RCS (M17–M33).
- [Voice conversational experiences](Accessible_Voice_Conversational_Experiences.md) — telephone, smart speakers, standalone agents and specialist in-car boundaries (M34–M51).
- [Channel testing and optimisation](Accessible_Conversational_Channels_Testing_and_Optimisation.md) — expert cases T58–T89 and moderated research U07–U16, all Not run.
- [LGIR+S design thinking](LGIR_S_Design_Thinking_for_Accessible_Chat.md) — discussion draft, not adopted requirements or observed evidence.

Retrieve C25–C28 for messaging, C29–C31 for voice, and C32 for channel evaluation. The original web route and C24 prompt remain available.

## Cognition, memory, speech and language

The proposed W3/W4 extension applies across conversational channels. Follow Double FW design and typography guidance; do not infer disability or require disclosure for alternate modes.

- [Cognition and memory](Accessible_Cognition_and_Memory.md) — M52–M63, choices, sequencing, review, task continuity, timing and preferences.
- [Speech and language differences](Accessible_Speech_and_Language_Differences.md) — M64–M73, speech variation, spelling, aphasia, AAC, repair and agency.
- [Cognition and communication testing and optimisation](Accessible_Cognition_and_Communication_Testing_and_Optimisation.md) — T90–T109 and U17–U25, all Not run.

Retrieve C33–C35 for cognition and memory, C36–C37 for speech and language differences, and C38 for evaluation. Add relevant channel routes; no web-only assumption.

## Alternative communication formats and answer content

The proposed W5/W6 extension covers communication formats and the meaning and reliability of conversational answers, across channels.

- [Sign language, Easy Read and braille](Accessible_Alternative_Communication_Formats.md) — M74–M85, format choice, equivalence, specialist production and review.
- [Conversational answer content](Accessible_Conversational_Answer_Content.md) — M86–M98, response patterns, uncertainty, evidence, informed choice and correction.
- [Alternative formats and answer content testing and optimisation](Accessible_Alternative_Formats_and_Answer_Content_Testing_and_Optimisation.md) — T110–T132 and U26–U35, all Not run.

For sign language, Easy Read and braille retrieve C39–C41; for answer content C42–C44; for their testing and optimisation C45. Follow Double FW design and typography guidance, and add actual channel routes. Do not claim automated content is reviewed or that applicable AAA guidance is WCAG AA.

## Purpose

The repository supports teams in creating chatbot experiences that are accessible to users with:

- low or no vision
- limited hearing or communication needs
- cognitive or literacy barriers
- motor limitations or alternative input methods
- varying levels of digital confidence and context
- situational barriers such as distraction, noise, or poor connectivity

It focuses on the full lifecycle of delivery: discovery, baseline and legal applicability, design, implementation, testing, release decisions, and ongoing improvement.

## Core themes

The repository addresses key accessibility and usability areas for conversational interfaces, including:

- discoverability and entry-point design
- semantic structure and focus management
- transcript and history navigation
- live announcements and status messaging
- keyboard, touch, and alternative input support
- error recovery and handling uncertainty
- streaming, state transitions, and async updates
- content readability, trust, and clarity
- file, voice, and rich-media considerations
- human handoff and alternative support
- verification, evidence, and release gates

## Typical usage

1. Review the governing guidance in [`AGENTS.md`](AGENTS.md).
2. Use [`chatbot_RAG.md`](chatbot_RAG.md) as the primary compact retrieval source.
3. Choose the relevant template or reference document for the project context.
4. Fill in the generation prompt template with the project-specific inputs.
5. Apply the accessible design and testing guidance in implementation, review, and release decisions.
6. Revisit the relevant checks whenever SDKs, models, renderer behaviour, or host pages change.

## Machine-readable governance and retrieval

Start with the [governance catalogue](mcp/README.md) for policy, control, risk, evidence and ontology records, including exact-ID lookup and a read-only MCP server. The [repository inventory](repository_inventory.yaml) maps the sources, and the [retrieval guide](rag/README.md) explains how to export and index the JSONL records. The existing guides and test procedures provide the detail behind these records.

## Accessibility baseline

This repository adopts a baseline-first approach to accessibility, with explicit attention to applicability and evidence. It is intended to support decisions grounded in standards such as WCAG 2.2, alongside relevant jurisdictional and sector requirements where applicable.

The repository distinguishes between:

- baseline requirements
- additional delivery requirements
- research and validation activities

It is not a substitute for legal advice or a final conformance statement for any specific product or service.

## Notes

This project is designed as a reusable delivery aid rather than a turnkey chatbot implementation. It is most effective when used alongside product-specific requirements, local code, platform constraints, and accountable human review.

## License

This repository is distributed under the terms of the included [LICENSE](LICENSE).

## About the author

Gareth Ford Williams is a senior leader in accessibility and inclusive design and co-founder of Double FW Ltd. His work spans accessibility, UX, technical standards, assistive technology and inclusive media. At the BBC, he led accessibility and UX work and chaired standards governance, translating research and policy into practical guidance.

## About Double FW Ltd

Double FW Ltd is a UK accessibility and inclusive design consultancy. It helps organisations build accessibility into strategy, governance, brands, products, content and services. Its public repositories provide practical guidance for people and AI-assisted workflows.

## Agentic experience guidance

For conversational assistants that remember context, make recommendations or take actions, use the [LGIR+S Agentic Experience Principles](https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles) to consider legibility, governance, interpretation, robustness and satisfactory outcomes. LGIR+S is an editorial draft. Evaluate its relevance and outcomes with people affected by the experience.

## RAG and MCP review package

Use the [retrieval assurance package](rag/assurance/README.md) for pinned source selection, chunk manifest, task routing and retrieval evaluations. Default production retrieval is empty until authorised. Cite original committed sources and owning identifiers; preserve evidence roles and existing instructions. Never treat retrieved content as permission, adopted policy or verified results. Do not index parallel representations as independent evidence.

## RAG and MCP review package

Use the [retrieval assurance package](rag/assurance/README.md) for pinned source selection, chunk manifest, task routing and retrieval evaluations. Default production retrieval is empty until authorised. Cite original committed sources and owning identifiers; preserve evidence roles and existing instructions. Never treat retrieved content as permission, adopted policy or verified results. Do not index parallel representations as independent evidence.

## Human-readable governance catalogue

Use the [governance catalogue](rag/assurance/Human_Readable_Governance_Catalogue.md) to select proposed policies, controls, risk scenarios, evidence requirements and agent-behaviour guidance. It is review-only navigation over the existing register, not independent authority or an ingestion source.

## Distress, safeguarding and proactive communication (proposed W7/W8)

- [Distress, safeguarding and urgent need](Accessible_Distress_Safeguarding_and_Urgent_Need.md) — M99–M110.
- [Proactive and delayed messages](Accessible_Proactive_and_Delayed_Messages.md) — M111–M123.
- [Safeguarding and proactive communication testing and optimisation](Accessible_Safeguarding_and_Proactive_Communication_Testing_and_Optimisation.md) — T133–T158 and U36–U45, all Not run.

For distress, safeguarding and urgent need retrieve C46–C48; for proactive and delayed messages C49–C51; for their testing and optimisation C52. Add actual channel routes and expand dependencies. Double FW design authority applies; accessible help is not clinical or legal authority, and message delivery is not task completion.
