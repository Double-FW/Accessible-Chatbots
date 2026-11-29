# Human handoff pilot

## Brief

Customers ask for a person but cannot tell whether their request reached support. Use C17 with its dependencies and the core chunks. Retrieve T50 for verification and U06 for moderated research. Confirm support hours, queue states and what the receiving service can acknowledge.

## Example response from a design agent

Offer “Contact a person” before and during the conversation. Show availability before asking the customer to share details. Let them review and remove transcript content before confirming transfer. Preserve their place. Show “Request sent” after submission and “Support has accepted your request” only on acknowledgement from support. Assign one announcement owner to each status. Keep the status visible. If acknowledgement is delayed, explain the uncertainty and provide a way to check it without submitting again. When closed, give the actual alternative route and its hours.

## Release evidence

Exercise accepted, delayed, rejected and unavailable transfers in the integrated host. Check keyboard access, reading position, announcement count, consent and the receiving service acknowledgement. Record target build, environment and evidence against T50. Initial result: Not_run. Use U06 with customers to examine independent completion and whether the wait and transfer choices were understood.

## Live investigation and review

Compare acknowledged requests per submitted request with completed contacts per acknowledged request over a defined observation window. Allow for unresolved queues at the cut-off. Investigate availability and queue failures alongside customer feedback outside chat. A lower transfer count alone cannot show whether access improved.

Reviewers should be able to identify who owns each status, what establishes acceptance, how customers recover, and which outcomes still require evidence. Record any missing condition against T50 or U06 before extending the catalogue.
