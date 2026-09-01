I lead security at a financial institution and build open source security tools in my spare time. Here is how I actually use claude.ai in that work, and the guardrails I keep around it. Security work rewards speed and breadth, and it punishes a careless paste, so both halves of this list matter.

## 1. Build a Project per framework

Make a Project for each standard you work against, CBK CORF, ISO 27001, PCI DSS, NCA ECC, and upload the control catalog and your own policies into it. Then every gap analysis, question, or mapping happens with the real controls already in context.

## 2. Draft policy, then review it against the standard

Ask Claude to draft a policy from your requirements, then in a separate pass ask it to check that draft against the specific controls it has to satisfy and list what is missing. The review pass reliably catches more than the drafting pass did.

## 3. Crosswalk frameworks

Give Claude two control sets and ask for the mapping between them with the gaps called out. It turns a week of spreadsheet work into a first draft you refine, for mappings like NCA ECC to NIST CSF, or CIS Controls to ISO 27001.

## 4. Model threats before you build

Describe a system as trust zones, components, and data flows, and ask for a STRIDE threat model. It is a fast way to get a structured first pass at what could go wrong, which you then sharpen with your own judgment and knowledge of the environment.

## 5. Write detection logic

Give Claude the behavior you want to catch and ask for the query: KQL for Sentinel, SPL for Splunk, a Sigma rule, or a YARA signature. Then test it against real data before you trust it, because a rule that looks right and matches nothing is worse than no rule.

## 6. Triage, but sanitize first

Claude is good at reading a log excerpt or an alert and explaining what it points to. Strip the real hostnames, addresses, and identifiers first, or swap in placeholders. Give it the pattern to reason about, not your live telemetry.

## 7. Never paste secrets or regulated data

No credentials, keys, tokens, customer records, or anything covered by a regulation you answer to. If a task appears to need them, it does not. Describe the shape of the data and hand it synthetic samples instead.

## 8. Turn findings into an action plan

Paste a scanner output or an assessment result and ask Claude to group it, rank it by risk, and propose an order to fix in. That is the difference between a flat list of findings and a plan a team can actually work through.

## 9. Prepare tabletop exercises

Ask for a realistic incident scenario for your sector, with injects and discussion questions. It is a quick way to build a drill for ransomware, a third party breach, or a cloud misconfiguration, tuned to how your organization actually runs.

## 10. Explain risk to the board

Ask Claude to rewrite a technical finding as a short brief for a non technical audience, with the business impact and the decision you need from them. Leadership responds to a clear ask and a clear consequence, not to a CVE number.

## 11. Keep a human in the loop

Everything Claude produces for security work is a draft for a qualified person to check. Use it to move faster and to cover more ground, not to replace the review, the testing, or the accountability that has to sit with a person.

## 12. Build tools, not just answers

When you catch yourself doing the same analysis by hand, ask Claude to help you build a small tool for it instead. A good number of the open source security tools I have shipped started as a claude.ai conversation about a task I was tired of repeating.
