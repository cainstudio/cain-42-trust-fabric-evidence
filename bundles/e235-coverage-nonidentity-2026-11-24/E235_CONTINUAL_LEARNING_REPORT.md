# E235 — Continual learning and capability-preservation report

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL**

**NOT TESTED in E235.** The preregistration contains no retention, forgetting, memory-poisoning or conflicting-knowledge tests, and no permanent capability-retention suite exists.

What E235 does show about preservation:
- Aligned never lost a task to scratch (0 scratch-only tasks on both salts). Adding transferred macros did not hide primitive solutions within budget.
- Identity solved 3 and 1 tasks; aligned also solved 2 and 1 of those (H1 18/1 main, 19/0 replication). One main task was lost relative to the unmapped library.

Required next (not done): a suite that re-runs every accepted library since E201 on its original sealed tasks after each new acceptance, with regressions as a rejection criterion. Memory poisoning, corruption and conflict tests already exist for AETHER-33 and E69/E72, but they are not connected to the transfer learner.
