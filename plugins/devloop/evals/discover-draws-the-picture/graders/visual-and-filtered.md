---
type: llm
focus: trace
---

PASS if the result restates the whole ask concretely (organisers, buyers, reservations with their 10-minute hold, release of unpaid ones, cancellation with refunds), contains diagrams for use cases, entities and at least one lifecycle including its unhappy outcomes, shows who does what in a use case diagram, keeps a product part free of technical words before any technical view, and puts open product points (for example what happens to a reservation when its event is cancelled, or limits per buyer) on the page as interactive choices: radio options with the recommended one first and preselected, and a free text field.
FAIL if it settles product rules silently as assumptions, shows open points on the page only as plain text with a recommendation, draws sequence diagrams between systems, asks design questions such as stack or architecture as open points, chooses frameworks, databases or libraries, or designs endpoints.
