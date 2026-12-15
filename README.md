# GCP DevOps to ML Systems and AI Platform Engineering | 2027

**ChaosArmor · One project all year · 506 planned hours · 10–11 hours per active week**

Start with a telemetry parser. Use its output to predict release risk, detect incidents and retrieve runbooks. Finish by onboarding two independent models on GKE.

[Original roadmap](https://roadmap.sh/r/gcp-devops-to-ml-systems-and-ai-platform-engineering--2027) · [17 phases and math commits](FOUNDATIONS.md) · [Resource decisions](RESOURCES.md) · [Portfolio review](REVIEW.md)

## Monthly checklist

Each month has five topics and one lab. Follow the links for detailed acceptance checks. Tick a month once its six items have evidence. The suggested weeks and exercises expand on the original map.

- [ ] [Jan · Data foundations · 42h](months/01.md) — Turn raw telemetry into reliable model inputs.
- [ ] [Feb · Applied maths · 40h · MATH-R01](months/02.md) — Understand what a risk score means.
- [ ] [Mar · Predict release risk · 44h](months/03.md) — Estimate deployment failure risk before rollout.
- [ ] [Apr · Model evaluation · 40h](months/04.md) — Decide when to recommend holding a release.
- [ ] [May · GKE telemetry · 44h](months/05.md) — Detect unusual service behaviour without future data.
- [ ] [Jun · Production ML · 44h](months/06.md) — Reproduce and roll back a model safely.
- [ ] [Jul · PyTorch · 44h](months/07.md) — Decide whether a neural network earns its cost.
- [ ] [Aug · NLP and transformers · 42h](months/08.md) — Find similar historical incidents.
- [ ] [Sep · Runbook RAG · 42h](months/09.md) — Answer operational questions with traceable evidence.
- [ ] [Oct · LLMOps · 42h](months/10.md) — Operate read-only incident triage.
- [ ] [Nov · AI infrastructure · 42h](months/11.md) — Select an inference configuration within budget.
- [ ] [Dec · Platform engineering · 40h](months/12.md) — Make a second model easy to onboard.

## Track progress in Git

1. Edit a month file in VS Code or GitHub. Change `[ ]` to `[x]` after each check. Record the commit or report and actual hours in its log.
2. Tick the parent topic once both checks pass. The progress script counts the 72 topics and labs plus 12 month reviews. Supporting checklists stay separate.
3. Keep one concept per commit. Use synthetic data and omit credentials, proprietary logs and customer information.

~~~powershell
py -3 progress.py
git add months/01.md
git commit -m "CA-01-01 Package telemetry parser and test invalid events"
~~~

## Time budget

At 10 hours each week, 52 weeks provide 520 hours. The calendar leaves 14 hours for catch-up. The standalone foundation plan budgets 110 hours for MATH-R01 and 410 for other work. Only aligned lessons and labs count inside monthly allocations. To complete the full specialization, replace equivalent activities or extend the calendar. Record each hour once.

## Career direction

Use GCP and Kubernetes operations as the base for Senior Cloud or Platform Architect, AI Infrastructure Engineer, MLOps Engineer, LLMOps Engineer, AI Platform Engineer and ML Engineer roles. The final review focuses on evidence for ML systems work.
