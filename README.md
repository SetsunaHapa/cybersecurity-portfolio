# Robert's Cybersecurity Portfolio

**I'm Robert, and I'm preparing for a career in cybersecurity.** This portfolio shows how I'm learning to find weaknesses in computer systems and then protect those systems.

> **Unfamiliar term?** See the **[plain-language glossary](GLOSSARY.md)**.

![Focus: Offense to Defense](https://img.shields.io/badge/Focus-Offense%20to%20Defense-blue) ![Google Cybersecurity Certificate](https://img.shields.io/badge/Google%20Cybersecurity-Certificate%20Completed-green) ![License: MIT](https://img.shields.io/badge/License-MIT-lightgrey)

## Explore the Portfolio

| Section | What you'll find |
| --- | --- |
| [1. Professional Pentest Report](pentest-reports/README.md) | How I report security test results, business impact, and fixes. Includes a [template and fictional example](pentest-reports/REPORT-TEMPLATE.md). |
| [2. Homelab Documentation](homelab/README.md) | How I build and protect my personal practice environment, including [my own devices](homelab/README.md#personal-security-posture). |
| [3. Writeups That Show Thinking](learning-journal/README.md) | How I learn from practice challenges, especially failed attempts. |
| [4. Tools Written & Tools Used](tools/README.md) | My own tools and the security tools I'm learning. |
| [5. Certifications & Rankings](certifications/README.md) | Education, certifications, and training progress. |
| [6. Overall Summary Timeline](#learning-timeline) | How my skills build over time. |

## 6. Overall Summary Timeline

<a id="learning-timeline"></a>

Each stage started with a limitation I noticed in the previous one.

**Why offense, then defense:** I began with penetration testing (authorized testing to find weaknesses) to understand how attacks happen. That knowledge now guides how I prevent and detect them.

```mermaid
flowchart TD
    S1["Stage 1: Hack The Box<br/>Beginner to harder challenges"] --> S2["Stage 2: Building My Lab<br/>Separate practice environment"]
    S2 --> S3["Stage 3: Writeups<br/>Learning from failures"]
    S3 --> S4["Stage 4: Tools and Defense<br/>Automation and protection"]
    S4 --> S5["Stage 5: Certifications and Rankings<br/>Google to RISE degree to Security+"]
```

<!-- TODO: Replace [Date] placeholders with actual dates or date ranges. -->

1. **Stage 1 — Hack The Box: From Beginner to Harder Challenges** · *[Date]*
   - Started with Starting Point, the beginner series on Hack The Box (HTB), an online platform for legal security practice.
   - **Why and growth:** I chose guided challenges because I didn't yet have a consistent way to assess a system. I'm progressing to harder challenges to investigate weaknesses more independently.
   - **Related section:** [Professional Pentest Report](pentest-reports/README.md).

2. **Stage 2 — Building My Homelab** · *[Date]*
   - Built a personal lab on Proxmox, software that runs multiple virtual computers on one machine.
   - **Why and growth:** Training platforms limited what I could change. Building my own lab taught me to configure and separate systems safely.
   - **Related section:** [Homelab Documentation](homelab/README.md).

3. **Stage 3 — Documenting My Reasoning** · *[Date]*
   - Record what I tried, what failed, and what worked.
   - **Why and growth:** Solving a challenge didn't mean I'd remember how I solved it. Writing helps me explain the cause of a weakness and recommend a fix.
   - **Related sections:** [Writeups That Show Thinking](learning-journal/README.md) and [Professional Pentest Report](pentest-reports/README.md).

4. **Stage 4 — Building Tools and Learning Defense** · *[Date]*
   - Build tools to organize my work and study defensive monitoring.
   - **Why and growth:** Manual note-taking wasted time and could introduce errors. My notes are now teaching me how defenders can detect and prevent the weaknesses I find.
   - **Related section:** [Tools Written & Tools Used](tools/README.md).

5. **Stage 5 — Certifications and Rankings** · *[Date]*
   - Google Cybersecurity Professional Certificate (completed), RISE cybersecurity Bachelor of Science (in progress), then CompTIA Security+ (a foundational cybersecurity exam) and related certifications (planned after the degree).
   - **Why and growth:** Hands-on practice can leave gaps in fundamentals. Alongside each practical stage, structured study helps me understand why protections work.
   - **Related section:** [Certifications & Rankings](certifications/README.md).

## About Me

I want to work in penetration testing or in a security operations center (SOC), a team that monitors systems and responds to attacks.

**Why:** Studying both sides helps me connect a weakness to its prevention, detection, and fix.

<!-- TODO: Add your preferred professional contact details. -->

## What I Publish

**Why:** I prefer a few original pieces I can explain in depth to many superficial entries.

- **Original work:** No copied GitHub projects without my own contributions.
- **Analysis:** Every entry explains what I did, why, and what I learned.
- **Authorization:** I test only systems I own or have explicit permission to test.
- **No spoilers:** I never post flags (hidden challenge answers). For Hack The Box, I write only about retired challenges, preserving active challenges for other learners.
- **Privacy:** I remove network addresses, computer names, sign-in details, and personal information to keep public work from exposing real systems.

## How This Portfolio Is Written

I write in plain language first and put technical detail below. Each action stays linked to its reason and what it taught me.

**Why:** Any reader should be able to follow this portfolio. If a concept can't be fully simplified, I explain as simply as possible what is being done and why it matters.

<a id="glossary"></a>

Supporting notes and future ideas are kept in [Miscellaneous](MISCELLANEOUS.md).

Some pages contain templates and bracketed placeholders for work I haven't published yet.

## License

[MIT License](LICENSE) — others may reuse this work with credit.
