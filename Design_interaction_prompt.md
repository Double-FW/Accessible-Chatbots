# Design an accessible chatbot interaction

Use this prompt with the [project input template](Accessible_Branded_Chatbot_Generation_Prompt_Template.md). Supply the customer task, host, presentation at each breakpoint, enabled features, framework, SDK, brand tokens, languages and supported environments where known. Record assumptions that affect the design.

## Prompt

Design the named journey in the existing host. Retrieve the four core chunks and the applicable feature routes in C23, following dependencies recursively. Use the linked methodology and test records. Cite the source revision. Describe the intended experience first in language a designer can use to review the proposal.

Produce one behaviour contract per distinct presentation. Identify the component, accessible name and role, actions available through supported inputs, and who owns focus and announcements. For each state transition record the initiating event, visible feedback, nonvisual feedback, focus and reading position, recovery action and observable acceptance outcome. Include the idle, pending, successful, interrupted and failed states where applicable. For competing events, specify which update wins and how repeated events are handled.

Map each acceptance outcome to a test and evidence method. Identify where disabled customer research is needed. Record assumptions about unconfirmed host or SDK behaviour. Return the contract before generating implementation code.

## Worked acceptance example

Given a customer is reading an earlier answer, when a new reply finishes, keep keyboard focus and the current reading position. Show a persistent “New reply” control linked to the reply. One owner announces availability once. Activating the control deliberately takes the customer to the new reply. Check the shipped host with keyboard and screen reader, including a second reply arriving before the first is reviewed. Use C06, C07, T16, T21 and U03 to distinguish implementation checks from observed reading effort.
