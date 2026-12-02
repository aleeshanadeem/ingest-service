# AI Engineer Role Brief: Automated Support-Ticket Routing

## 1. Problem Statement & Is AI Needed?
Northwind Logistics receives thousands of customer support tickets daily across email and chat. Currently, triage agents manually read and assign tickets to Billing, Delivery, Account, or Technical teams, creating slow response times and frequent misrouting. **Yes, AI is needed**, because customers describe issues in varied natural phrasing that static keyword rules cannot reliably classify.

## 2. Recommendation & Alternatives Considered
**Recommendation:** Deploy a **supervised machine learning text classifier** paired with a confidence threshold so uncertain tickets safely route to human triage.
* **Alternative 1 — Rule-Based Keyword Matching (Rejected):** Fast and inexpensive, but brittle. Customers phrase delivery delays or billing errors in hundreds of ways, causing high maintenance and poor accuracy.
* **Alternative 2 — Large Language Model Classification (Deferred):** Understands complex phrasing without task-specific training, but introduces higher per-ticket inference cost, network latency, and external outage risk for a standard multi-class routing problem.

## 3. Required Data
* **Training Dataset:** At least 10,000 historical support tickets containing subject, body text, submission channel, and verified final resolution team.
* **Leakage Prevention:** Post-resolution agent notes and internal closure codes must be stripped before training.

## 4. Measurable Success Metric
* **Primary Target:** Achieve **>= 95% routing precision** on auto-routed tickets while automatically resolving **>= 70% of total incoming ticket volume** (coverage), with median inference latency under 100 milliseconds.

## 5. Key Risks & Mitigations
1. **Label Noise & Concept Drift:** Historical tickets may have inaccurate team labels, or new issue types may appear after product updates, reducing accuracy over time.
2. **High-Severity Misrouting:** Urgent security or account-compromise tickets could be sent to a general queue if rare classes are not properly weighted and monitored.
3. **Training-Serving Skew:** Formatting differences between historical exports and live incoming tickets (such as email signatures or non-English text) can lower confidence scores in production.

## 6. Operational Cost Estimate
A lightweight supervised classifier runs on standard CPU servers with minimal compute cost. Ongoing operational effort consists of automated confidence monitoring, monthly retraining on audited tickets, and human agent capacity for the ~30% low-confidence tickets routed to manual review.