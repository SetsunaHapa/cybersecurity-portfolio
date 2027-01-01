# Robert's Cybersecurity Portfolio

**I'm Robert, an aspiring penetration tester and security operations center (SOC) analyst, and this portfolio shows how I'm learning to find security weaknesses and then detect them from a defender's point of view.**

![Focus: Offense to Defense](https://img.shields.io/badge/Focus-Offense%20to%20Defense-blue) ![Google Cybersecurity Certificate](https://img.shields.io/badge/Google%20Cybersecurity-Certificate%20Completed-green) ![License: MIT](https://img.shields.io/badge/License-MIT-lightgrey)

## Explore the Portfolio

| Section | What you'll find |
| --- | --- |
| [1. Professional Pentest Report](pentest-reports/README.md) | How I communicate security findings, business impact, and fixes. Includes a [template and fictional example](pentest-reports/REPORT-TEMPLATE.md). |
| [2. Homelab Documentation](homelab/README.md) | My personal lab: virtual computers, a separate practice network, and firewall protection. |
| [3. Writeups That Show Thinking](learning-journal/README.md) | My reasoning during practice exercises, especially what failed and what I learned. |
| [4. Tools Written & Tools Used](tools/README.md) | My own tools and a growing list of security tools I'm learning, including [Wazuh defensive monitoring](tools/wazuh-defensive-monitoring.md). |
| [5. Certifications & Rankings](certifications/README.md) | My completed, current, and planned education and certifications, plus training platform rankings. |
| [6. Overall Summary Timeline](#learning-timeline) | How my learning progresses from one stage to the next. |

## 6. Overall Summary Timeline

<a id="learning-timeline"></a>

**Why offense, then defense:** I chose to start with penetration testing (authorized testing that looks for security weaknesses) because understanding how systems are compromised helps me understand what defenders need to watch for.

```mermaid
flowchart TD
    S1["Stage 1: Hack The Box<br/>Beginner to harder challenges"] --> S2["Stage 2: Homelab Build<br/>Isolated personal lab"]
    S2 --> S3["Stage 3: Writeups<br/>Attempts, failures, and findings"]
    S3 --> S4["Stage 4: Tools and Defense<br/>Original tools and Wazuh"]
    S4 --> S5["Stage 5: Certifications and Rankings<br/>Google to RISE BSc to Security+"]
```

<!-- TODO: Replace [Date] placeholders with actual dates or date ranges. Add new stages as your learning continues. -->

1. **Stage 1 — Hack The Box: From Beginner to Harder Challenges** · *[Date]*
   - Started with Starting Point, the beginner series on Hack The Box (HTB), an online platform for legal hacking practice, and am progressing toward harder challenges, known as "boxes."
   - **Why:** I wanted guided challenges first so I could learn a repeatable approach before attempting less structured problems.
   - **What this proves:** I can approach a security assessment systematically.
   - **Related section:** [Professional Pentest Report](pentest-reports/README.md).

2. **Stage 2 — Building My Homelab** · *[Date]*
   - Built a personal lab on Proxmox (software for running multiple virtual computers on one machine), with a Kali Linux security workstation on a separate network.
   - **Why:** Training platforms provide ready-made challenges, but I also wanted an environment I could configure, break, and restore myself.
   - **What this proves:** I can build, isolate, and maintain infrastructure for security work.
   - **Related section:** [Homelab Documentation](homelab/README.md).

3. **Stage 3 — Documenting My Reasoning** · *[Date]*
   - Documented what I tried, what failed, what worked, and what I learned from each exercise.
   - **Why:** Reaching a solution wasn't enough; writing about my mistakes helps me repeat a sound process and explain it to others.
   - **What this proves:** I can explain technical decisions and learn from mistakes.
   - **Related sections:** [Writeups That Show Thinking](learning-journal/README.md) and [Professional Pentest Report](pentest-reports/README.md).

4. **Stage 4 — Building Tools and Learning Defense** · *[Date]*
   - Began writing tools to organize my work and studying defensive monitoring, starting with Wazuh, a platform that collects and analyzes security events.
   - **Why:** Automating repetitive notes saves time, and my documented exercises gave me known activity to compare against the evidence a defender sees.
   - **What this proves:** I can build useful tools and connect suspicious activity to detection and fixes.
   - **Related section:** [Tools Written & Tools Used](tools/README.md).

5. **Stage 5 — Certifications and Rankings** · *[Date]*
   - Structured learning alongside hands-on practice: Google Cybersecurity Professional Certificate (completed), RISE cybersecurity Bachelor of Science (in progress), and CompTIA Security+ and related certifications (planned after the degree).
   - **Why:** I wanted to build from a broad introduction to deeper formal study, then use that knowledge to prepare for industry certifications.
   - **What this proves:** I pair practical experience with structured education.
   - **Related section:** [Certifications & Rankings](certifications/README.md).

<!-- Add the next stage here: **Stage 6 — [Title]** · *[Date]*. -->

## About Me

I learn by practicing, building my own environment, and writing down what happened. Over time, I've expanded that work to include the defensive perspective.

<!-- TODO: Add your preferred professional contact details and a short personal background. -->

> **Why:** I'm interested in both penetration testing and SOC analyst roles because the two sides inform each other: one finds weaknesses, and the other detects and responds to attacks.

## How I Choose What to Publish

> **Why:** I prioritize quality over quantity because I'd rather show a few pieces of work that I can explain in depth.

- **Original work:** I don't fill this portfolio with copied (forked) repositories that contain no original contributions.
- **Analysis over screenshots:** Each entry should explain what I did, why I did it, and what I learned. I don't post collections of screenshots without analysis.
- **Supporting credentials:** Certifications and rankings support the practical work; they don't replace it.

## Ethics and Scope

> **Why:** I want this portfolio itself to demonstrate responsible security practices, so I limit both the systems I test and the details I publish.

- I test only systems I own or systems I have explicit authorization to test, and only within the agreed scope.
- I never post flags, the hidden values used to prove that a training challenge was solved.
- For Hack The Box, I publish writeups only for retired machines, which are no longer part of the active rotation, to preserve the challenge for other learners.
- Before publishing, I remove network addresses, computer names, credentials, personal information, and other sensitive details.
- Everything in this repository is intended for education and professional documentation.

## Status

This repository is a starting structure that I'll fill in as I complete and publish new work. Bracketed text marks placeholders, and fictional examples are clearly labeled.

## Glossary

| Term | Meaning |
| --- | --- |
| Penetration testing (pentesting) | Authorized testing to find security weaknesses before malicious attackers do. |
| SOC | Security operations center: a team that monitors systems and responds to security incidents. |
| SIEM | Security information and event management: software that collects logs and raises security alerts. |
| SOAR | Security orchestration, automation, and response: software that coordinates and automates incident response. |
| EDR / XDR | Endpoint detection and response / extended detection and response: software that detects and investigates threats on computers or across several types of systems. |
| Telemetry | Activity data collected from computers, applications, and networks. |
| Firewall segmentation | Rules that control which traffic can pass between separate networks. |

## License

[MIT License](LICENSE)
