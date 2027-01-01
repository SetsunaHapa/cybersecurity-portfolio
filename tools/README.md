# 4. Tools Written & Tools Used

This section shows the tools I write and the existing security tools I'm learning. It marks the shift from offensive practice to understanding what that activity looks like to a defender, with a plan to add defensive monitoring in a later phase.

**Why:** Writing my own tools helps me solve repetitive problems in a way I understand, while learning established tools prepares me to work in the environments security teams already use.

**Learning Timeline:** [Stage 4 — Tools and Defense](../README.md#learning-timeline), with tools used across all stages.

## Tools I Wrote

> **Why:** I started with a small documentation tool because turning scan results into consistent notes was a repetitive task that didn't require judgment.

| Script | Description |
| --- | --- |
| [nmap-to-notes.py](nmap-to-notes.py) | Converts a saved Nmap report (Nmap discovers computers and the network services they offer) into readable notes. It reads Extensible Markup Language (XML) data and does not scan anything itself. |

```bash
python3 tools/nmap-to-notes.py scan.xml
python3 tools/nmap-to-notes.py scan.xml --redact -o notes.md
```

### Adding a Tool

> **Why:** I want anyone reviewing or reusing a tool to understand it and run it safely without extra setup.

- Include a header comment describing the purpose and usage.
- Prefer Python's built-in libraries when they are sufficient, and document any additional dependencies.
- Include usage instructions and test the script with sample data.
- Keep raw scan files and other sensitive output out of the repository. Review generated output for identifying information before publishing.
- Credit any external code or libraries and ensure their licenses are compatible with this repository.
- Use tools only on systems and data you own or are authorized to assess.

### Ideas for Future Tools

> **Why:** These ideas would help me spot detection gaps and verify fixes, extending my automation from documentation into defensive work.

- Summarize sanitized security alerts by type and severity to support defensive investigations.
- Compare two sanitized scan summaries to show which services changed after remediation.
- Check draft writeups for common patterns that may indicate accidentally included sensitive information.

## Tools I Use

> **Why:** I keep a growing catalog to track what I learn and why each tool matters to me. I'll add tools over time and update each familiarity note as my skills develop; the current notes don't claim professional expertise.

<!-- TODO: Review and adjust each familiarity note to match your experience. -->

### Defensive Tools

- **SIEM** (security information and event management): collects logs and raises security alerts.
- **SOAR** (security orchestration, automation, and response): coordinates and automates responses to incidents.
- **EDR / XDR** (endpoint detection and response / extended detection and response): detects threats on computers or across several types of systems.

| Tool | Category | Familiarity | Why I chose it or plan to learn it |
| --- | --- | --- | --- |
| Wazuh | SIEM | **Planned** | I plan to deploy Wazuh in a later phase to learn how to collect and analyze security events. |
| [Add a SOAR tool] | SOAR | Not yet added. | I plan to learn SOAR after SIEM because automating a response makes more sense once I understand how alerts are generated. |
| [Add a dedicated EDR/XDR tool] | EDR/XDR | Not yet added. | I want to learn how dedicated endpoint tools detect threats on individual computers. |

### Offensive and Assessment Tools

| Tool | Category | Familiarity | Why I chose it or plan to learn it |
| --- | --- | --- | --- |
| Nmap | Reconnaissance (gathering information about a target) | Beginner. Learning to identify open network ports and services and to interpret scan output during authorized exercises. | I start with Nmap because I need to know which services a system exposes before deciding what to investigate. |
| Kali Linux | Security assessment platform | Beginner. Using Kali as the workstation for authorized assessments and training exercises in my homelab. | I chose Kali because it bundles many security tools into one operating system, which reduces setup time and keeps my practice environment separate from my everyday devices. |
| [Add an exploitation tool or framework] | Exploitation (using a weakness to gain access) | Not yet added. | I'll add a tool after using it in an authorized lab, because I want to explain the underlying weakness rather than list a tool I've only read about. |
| [Add a web application testing tool] | Web application testing | Not yet added. | Web applications are a common way organizations expose services, so I plan to learn a dedicated tool and add it after authorized practice. |

### Lab and Automation Tools

| Tool | Category | Familiarity | Why I chose it |
| --- | --- | --- | --- |
| Proxmox VE | Virtualization (running multiple virtual computers on one machine) | Developing. Building and maintaining virtual machines, separate virtual networks, and firewall rules for my homelab. | I chose Proxmox because it's open source and lets me isolate and restore lab systems without dedicated hardware for each one. |
| Python | Scripting and automation | Developing. Writing small utilities to organize and review assessment data, such as [nmap-to-notes.py](nmap-to-notes.py). | I chose Python because it's readable and its built-in libraries handle common tasks such as parsing files, making my tools easy for others to run. |

### AI Literacy

> **Why:** Using AI effectively in security work requires checking its output, because an answer can sound convincing and still be wrong.

| Tool | Category | Familiarity | Why I chose it |
| --- | --- | --- | --- |
| Grok | AI Literacy (AI assistant) | Developing. Using Grok for research, learning, scripting and tool help, homelab management, and automating repetitive tasks, while verifying its output. | I use Grok across my security workflow to learn faster and reduce repetitive work, and I treat its answers as suggestions to verify rather than trust blindly. |

### Networking

> **Why:** I want to manage my homelab remotely without exposing its services directly to the internet.

| Tool | Category | Familiarity | Why I chose it |
| --- | --- | --- | --- |
| Tailscale | Networking (mesh virtual private network / zero-trust remote access) | Developing. Using Tailscale to connect securely to my homelab. | I use Tailscale, a private encrypted network that connects my devices directly using WireGuard, to access the homelab only from authorized devices without opening network ports to the internet, applying zero-trust principles (verifying every connection before granting access). |

### Updating the Catalog

> **Why:** Updating familiarity over time keeps the catalog honest and links each tool to evidence of how I used it.

Add a row when you start learning a new tool, and create a new category when needed. Update the familiarity note as you progress from studying a tool to using it independently, record why you chose it, and link to any related sanitized writeup.

---

[Previous: 3. Writeups That Show Thinking](../learning-journal/README.md) · [Back to Home](../README.md) · [Next: 5. Certifications & Rankings](../certifications/README.md)
