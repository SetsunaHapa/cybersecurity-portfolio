# Cybersecurity Portfolio: From Offense to Defense

I'm Robert, and this portfolio documents my growth over time from learning offensive penetration testing to understanding how defenders detect and respond to attacks. The five detail sections show individual kinds of work, and the overall timeline brings them together into one chronological growth path.

## Contents

1. [Professional Pentest Report](pentest-reports/README.md) — Consultant-style reporting covering executive summary, business impact, evidence, and remediation. See the [report template](pentest-reports/REPORT-TEMPLATE.md).
2. [Homelab Documentation](homelab/README.md) — How I built and isolated my Proxmox security lab.
3. [Writeups That Show Thinking](learning-journal/README.md) — My reasoning during exercises, especially what I tried and what failed. See the [writeup template](learning-journal/WRITEUP-TEMPLATE.md).
4. [Tools Written & Tools Used](tools/README.md) — [Tools I wrote](tools/README.md#tools-i-wrote), including the [Nmap XML to Markdown converter](tools/nmap-to-notes.py), and a [growing catalog of tools I use](tools/README.md#tools-i-use), starting with [Wazuh](tools/wazuh-defensive-monitoring.md) for defensive monitoring.
5. [Certifications & Rankings](certifications/README.md) — Certifications and platform rankings that support the practical work.
6. [Overall Summary Timeline](#learning-timeline) — The chronological path connecting all five sections.

## 6. Overall Summary Timeline

<a id="learning-timeline"></a>

### Learning Timeline

<!-- TODO: Replace [Date] placeholders with the start and end dates or date ranges for each stage. Add new stages as your learning continues. -->

```mermaid
flowchart TD
    S1["Stage 1: Hack The Box<br/>Starting Point to harder boxes"] --> S2["Stage 2: Homelab Build<br/>Isolated Proxmox lab"]
    S2 --> S3["Stage 3: Writeups<br/>Attempts, failures, and findings"]
    S3 --> S4["Stage 4: Tools and Defense<br/>Original tools and Wazuh"]
    S4 --> S5["Stage 5: Certifications and Rankings<br/>Google to RISE BSc to Security+"]
```

1. **Stage 1 — Hack The Box Progression** · *[Date]*
   - Started with Hack The Box Starting Point and am progressing toward harder boxes, learning how to approach an authorized assessment.
   - **What this proves:** I can apply a systematic approach to finding and understanding security weaknesses.
   - **Related section:** [Professional Pentest Report](pentest-reports/README.md).

2. **Stage 2 — Homelab Build** · *[Date]*
   - Built on that practice by setting up a Proxmox homelab with a Kali Linux VM, an isolated lab network, and firewall segmentation to create a repeatable testing environment.
   - **What this proves:** I can build, isolate, and maintain the infrastructure needed for security work.
   - **Related section:** [Homelab Documentation](homelab/README.md).

3. **Stage 3 — Writeups Showing Thinking** · *[Date]*
   - Used the exercises and my own lab to document hypotheses, attempts, failures, successful approaches, and lessons learned.
   - **What this proves:** I can explain my reasoning clearly, learn from mistakes, and turn technical findings into useful recommendations.
   - **Related sections:** [Writeups That Show Thinking](learning-journal/README.md) and [Professional Pentest Report](pentest-reports/README.md).

4. **Stage 4 — Tools and Defense** · *[Date]*
   - Began writing tools to organize my assessment work and using my documented exercises to study what offensive activity looks like to a defender, starting with Wazuh in the same homelab.
   - **What this proves:** I can build useful tools and connect attacker behavior to telemetry, alerts, investigation, and remediation.
   - **Related section:** [Tools Written & Tools Used](tools/README.md).

5. **Stage 5 — Certifications & Rankings** · *[Date]*
   - Formal and structured learning that supports and runs alongside the hands-on stages: Google Cybersecurity Professional Certificate (completed), then RISE cybersecurity Bachelor of Science (in progress), then CompTIA Security+ and related certifications (planned after the degree).
   - **What this proves:** I am pairing practical experience with foundational, academic, and industry-recognized knowledge.
   - **Related section:** [Certifications & Rankings](certifications/README.md).

<!-- Add the next stage here: **Stage 6 — [Title]** · *[Date]* — What this proves: [one line]. -->

The lab and its monitoring let me continue a repeating cycle: run an authorized exercise, document what I tried, review the resulting logs and alerts, and improve detection and remediation.

## About Me

My starting focus is offensive security, and I'm working toward penetration testing and SOC analyst roles. I learn by practicing, building my own environment, and writing down what happened. Over time, I've expanded that work to include the defensive perspective.

<!-- TODO: Add your preferred professional contact details and a short personal background. -->

## What This Portfolio Deliberately Avoids

I prioritize quality over quantity. I don't fill this portfolio with forked repositories that have no original commits, or with collections of screenshots that have no analysis. Each published entry should be my own work and explain what I did, why I did it, and what I learned. Certifications and rankings support that work; they don't replace it.
## Ethics and Scope

- I test only systems I own or systems I have explicit authorization to test, and only within the agreed scope.
- I never post flags, whether real or training-related.
- For Hack The Box, I publish writeups only for retired machines, and only when doing so complies with the platform's current publishing rules.
- Before publishing, I redact IP addresses, hostnames, credentials, personal information, and any other sensitive details.
- Everything in this repository is intended for education and professional documentation.

## Status

This repository is a starting structure that I will fill in as I complete and publish new work. Placeholder text is marked in square brackets, and illustrative content is clearly labeled as an example or template.

## License

[MIT License](LICENSE)
