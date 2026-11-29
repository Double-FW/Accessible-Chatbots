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
| [Design interaction prompt](Design_interaction_prompt.md) | Produce a component and conversation behaviour contract. |
| [Deployment assessment prompt](Deployment_assessment_prompt.md) | Select regression tests and assemble release evidence. |
| [Live UX optimisation prompt](Live_UX_optimisation_prompt.md) | Investigate live signals and evaluate changes with customers. |
| [`LICENSE`](LICENSE) | Licensing information for the repository. |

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

## Choose a task

Start each task with C00, C01, C02 and C20. Add the starting records below and recursively retrieve each chunk dependency once.

<!-- task-routes:start -->
| Task | Starting records | Conditional guidance | Output |
| --- | --- | --- | --- |
| Design an interaction | C02 | Add C03 for an entry point or C04 for a modal. | Behaviour contract with observable outcomes |
| Implement a chatbot | C23 | Use the complete-chatbot route and add every enabled feature. | Integrated implementation and verification checklist |
| Assess a deployment | C20, C21, M15 | Add C18 for SDK changes and the tests for every affected feature. | Release assessment with evidence and outstanding checks |
| Investigate a live journey | C22, M16, T57 | For handoff add C17, T50 and U06. | Investigation and decision record |
<!-- task-routes:end -->

The [Hugging Face dataset](https://huggingface.co/datasets/GarethFW/accessible-chatbots) receives approved exports after merge and sync. Use `documents` for full context and prompts, `knowledge_chunks` for design rules and `catalogue` for M, T and U procedures. Download `task_routes.json` for the machine-readable navigation. The [handoff pilot](Human_handoff_pilot.md) demonstrates all three views.

## Typical usage

1. Review the governing guidance in [`AGENTS.md`](AGENTS.md).
2. Use [`chatbot_RAG.md`](chatbot_RAG.md) as the primary compact retrieval source.
3. Choose the relevant template or reference document for the project context.
4. Fill in the generation prompt template with the project-specific inputs.
5. Apply the accessible design and testing guidance in implementation, review, and release decisions.
6. Revisit the relevant checks whenever SDKs, models, renderer behaviour, or host pages change.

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
