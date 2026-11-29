# Assess a chatbot deployment

Supply the candidate and comparison builds, change list, enabled features, essential journeys, environment matrix, evidence references and accountable release owner. Record missing inputs. Use the [testing brief](Accessible_Chatbot_Testing_Brief.md) and retrieve the core chunks, C21 and M15.

| Change | Inspect in the integrated host | Starting checks |
| --- | --- | --- |
| Model or system prompt | Clarity, uncertainty, recovery and response structures across representative requests | C11, C12, C14, T32–T42 as applicable |
| Renderer | Each affected card, link, table, chart or attachment including malformed output | C14, C15 if files, T35–T39 |
| SDK | Announcement ownership, transcript position and focus across breakpoints | C18, C06, C07, T15–T22, T55 |
| Host or layout | Launcher, keyboard exit and return, modal changes, reflow and obscured focus | C03, C04, C09, T01–T07, T23–T31 as applicable |
| Enabled feature or service integration | Normal, interrupted and unavailable journeys, including the host fallback | C23 feature route, linked tests and M13 |

## Prompt

Select every applicable row and explain the affected tasks. Add project-mandated release checks. For each test give the candidate revision, environment, method, expected behaviour, actual observation, status and evidence reference. Separate automated checks, human assistive-technology observations and customer research. Start each result as Not_run. An unavailable required environment can become Blocked once the reason is recorded.

For duplicate speech after an SDK change, identify the SDK and host announcement owners. Observe one incoming reply while focus is in the composer and while reading history. Compare announcement count, persistent text and reading position. Verify the correction in each shipped presentation. Leave screen-reader outcomes Not_run until observed.

Return a release recommendation with unresolved impact, missing evidence, decision owner and a rollback trigger tied to the affected essential journey. Record who can restore the previous build and how they will verify recovery. Only record deployment or rollback as completed when the owner supplies evidence.
