# [Box Name] — [Platform]

> This template captures my reasoning during offensive practice and connects each exercise to the defensive perspective.
>
> **Why:** I follow the order of a typical assessment, then look back at the same activity as a defender. Keep one writeup per challenge machine ("box"), and never include flags (hidden challenge answers) or sensitive information.

## Box Name & Platform

> **Why:** This identifies the exercise and confirms that publishing the writeup is allowed.

| Field | Details |
| --- | --- |
| Box name | [Name] |
| Platform | [Hack The Box / TryHackMe / Personal lab] — training platforms for hands-on cybersecurity practice |
| Publication eligibility | [Confirm the Hack The Box machine is retired, meaning no longer in active rotation, or check the applicable publication rules] |
| Operating system | [Linux / Windows] |
| Difficulty | [Difficulty] |
| Date completed | [Date] |
| Time spent | [Approximate time] |

### Summary

[In a few sentences, describe the main challenge and the most important lesson.]

## Attempts and Failures

> **Why:** I put failures near the top because they show how I tested assumptions and adapted, which a list of successful steps alone wouldn't show.

> Focus on what you tried and what failed. Include unsuccessful approaches as well as the successful path.

| Order | What I tried | Why I tried it | Result | What I changed afterward |
| --- | --- | --- | --- | --- |
| 1 | [Approach] | [Hypothesis or evidence] | [What happened; note if it failed] | [How the result changed my next step] |
| 2 | [Approach] | [Hypothesis or evidence] | [What happened; note if it failed] | [How the result changed my next step] |

## Recon: Initial Discovery

> **Why:** I start with an initial overview to learn what the target exposes before spending time on detailed investigation.

- **Objective:** [What I wanted to learn about the target.]
- **What I did:** [Describe authorized discovery and the information gathered.]
- **Observations:** [Summarize relevant services or exposed functionality.]
- **Initial hypotheses:** [What I thought might be worth investigating, and why.]

## Enumeration: Detailed Investigation

> **Why:** I examine selected services in more detail so that my next steps are based on evidence rather than guesses.

- **Where I looked:** [Services, applications, or configurations examined.]
- **What I found:** [Relevant details, with sensitive information redacted.]
- **Dead ends:** [Paths that did not lead anywhere useful and why I stopped pursuing them.]
- **Decision:** [Which lead I followed and the evidence behind that choice.]

## Foothold: Initial Access

> **Why:** Understanding the first access point helps me explain the root cause and recommend a fix.

- **Underlying weakness:** [Explain the root cause.]
- **Approach:** [Describe how I tested my hypothesis and gained initial access at an appropriate level of detail.]
- **Failed attempts:** [What did not work and what I learned from it.]
- **Result:** [Describe the level of access obtained. Do not include flags.]

## Privilege Escalation: Gaining Higher-Level Access

> **Why:** I check what additional access was possible because the potential damage depends on how far an attacker could go.

- **What I reviewed:** [Local configuration, permissions, or software.]
- **Underlying weakness:** [Explain why additional privileges were available.]
- **What worked and what did not:** [Describe the outcome of each approach.]
- **Result:** [Final level of access, with proof recorded as [REDACTED].]

## Defender's Perspective

> **Why:** I include this section to connect offensive practice with the logs, alerts, and fixes a defender would use.

| Activity | What a defender could observe | Detection or prevention |
| --- | --- | --- |
| [Activity] | [Expected logs, alerts, or telemetry] | [Recommended control or remediation] |

## Lessons Learned and Failed Approaches

> **Why:** I record lessons separately so I can review them before the next exercise without rereading the whole writeup.

### What Failed

- [Unsuccessful attempt] — [Why it failed and how I recognized that.]
- [Incorrect assumption] — [What evidence corrected it.]

### What Worked

- [Successful approach] — [Why it worked.]

### Takeaways

- [Something I will do differently next time.]
- [A skill or concept I want to study further.]

### Help and References

- [Hints or resources used, with links. Do not link to content that exposes flags.]
