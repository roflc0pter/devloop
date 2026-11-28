# Learned review patterns

Conventions reviewers stated once that apply to future changes. Self-review checks every entry. The team can edit or remove any of them.

### Ticket content waits for the refined cut
- Check: skills and templates that run before `write-tickets` (`discover`, `plan-epic`, `plan-execution`) only propose ticket titles. They never draft context, ACs, estimates or priority before the team has refined the cut.
- Source: owner review of devloop's execution plan output, 2026-11-28

### No implementation detail before the task stage
- Check: skills and templates that run before `plan-task` (`discover`, `plan-epic`, `plan-execution`, `write-tickets`) never ask for or produce endpoint shapes, library choices below the framework level or validation rules. An RFC stays at architecture, framework, boundaries and compatibility; `discover` doesn't choose a framework either.
- Source: owner review of devloop's RFC-001 output, 2026-11-28

### Cross-team communication covers the channel, not only the order
- Check: when an epic is cross-team, the execution plan's communication section looks for an existing epic channel, or proposes creating one. Sequencing alone does not count as a communication plan.
- Source: owner review of devloop's execution plan output, 2026-11-28
