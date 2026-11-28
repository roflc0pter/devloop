---
max_turns: 15
allowed_tools: [Read, Glob, Grep, Skill, Agent]
---

My PR is open and I want it reviewed before I ask my team. Run the self-review. You have no shell here, so here are the ticket and the diff.

Ticket ACs: the loans page shows a due date per active loan; overdue loans are marked.

```diff
--- a/src/loans/format.ts
+++ b/src/loans/format.ts
@@ -1,3 +1,3 @@
 export function formatDate(d: Date): string {
-  return d.toISOString().slice(0, 10);
+  return d.toLocaleDateString('en-GB', { day: 'numeric', month: 'short' });
 }
--- a/src/loans/LoansPage.tsx
+++ b/src/loans/LoansPage.tsx
@@ -12,6 +12,7 @@
   <td>{loan.title}</td>
+  <td>{formatDate(loan.dueAt)}</td>
```

`formatDate` is also used by `src/exports/csv.ts` for the loans CSV export.
