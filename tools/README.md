# 4. Tools Written & Tools Used

This page shows how I'm learning to use security tools and build my own. The tools help me find weaknesses, organize my findings, and move toward protecting systems.

**Why:** I want to understand what each tool solves, rather than collect a list of product names.

[**Plain-language glossary**](../GLOSSARY.md) · [Stage 4 of my learning timeline](../README.md#learning-timeline)

## Tools I Wrote

| Script | Why I wrote it and what I learned |
| --- | --- |
| [nmap-to-notes.py](nmap-to-notes.py) | Copying scan results by hand was slow and error-prone. This small program creates consistent notes and taught me to process structured data and hide identifying details before publishing. |

The program reads a saved report from Nmap, which discovers computers and the services they offer over a network. It reads XML (Extensible Markup Language, a structured data format) and doesn't scan anything itself.

```bash
# Print readable notes from a saved report
python3 tools/nmap-to-notes.py scan.xml

# Save notes with computer names and network addresses hidden
python3 tools/nmap-to-notes.py scan.xml --redact -o notes.md
```

## Tools I Use

This catalog grows as I learn new tools. I'll add each new tool with its purpose and what it teaches me.

### Defensive Tools

| Tool | Category | Familiarity, purpose, and growth |
| --- | --- | --- |
| OPNsense | Firewall and network segmentation (a firewall filters network traffic; segmentation splits a network into separate, walled-off zones) | **Developing.** I run OPNsense (free, open-source firewall software) on Proxmox to split my home network into separate zones — lab, everyday desktop, smart-home devices, and remote access — so a break-in in one zone can't spread to the others. I built it to contain my dedicated security-testing machine, which taught me how defenders stop an attacker from moving sideways between systems. I'm now adding live intrusion blocking (software that detects and stops attack traffic), outbound traffic rules, and sending its logs to a central monitoring platform — the same controls used in real security operations. |
| Wazuh | SIEM (security information and event management: collects activity records and alerts on suspicious behavior) | **Planned.** My study so far focuses on finding weaknesses; Wazuh will teach me how defenders detect suspicious activity from one central view. |

### Offensive and Assessment Tools

| Tool | Category | Familiarity, purpose, and growth |
| --- | --- | --- |
| Nmap | Reconnaissance (gathering information about a target) | **Beginner.** I use it to discover which connection points and services a computer exposes. It taught me to gather evidence before choosing what to investigate. |
| Kali Linux | Security-testing operating system | **Beginner.** Its built-in security tools reduce setup time. A separate Kali system keeps my testing away from everyday devices and teaches me to use a dedicated testing environment. |

### Lab and Networking Tools

| Tool | Category | Familiarity, purpose, and growth |
| --- | --- | --- |
| Proxmox VE | Running multiple virtual computers on one machine | **Developing.** This free, public software lets me restore systems after mistakes. It moved my learning from solving challenges to building and isolating systems. |
| Python | Programming and automation | **Developing.** I chose readable code that usually needs no extra software. Writing [my notes converter](nmap-to-notes.py) taught me to solve a repetitive problem myself. |
| Tailscale | Networking (private connection between devices) | **Developing.** Tailscale uses WireGuard to create encrypted connections directly between authorized devices. It gives me remote lab access without opening connections to the internet, and taught me to approve each device before allowing access. |

### AI Literacy

**AI** means artificial intelligence: software that can answer questions or write text.

| Tool | Category | Familiarity, purpose, and growth |
| --- | --- | --- |
| Grok | AI Literacy (AI assistant) | **Developing.** I use Grok for research, learning, programming help, lab management, and automation. Verifying its answers, rather than trusting them blindly, is teaching me to learn faster without introducing unchecked errors. |

---

[Previous: 3. Writeups That Show Thinking](../learning-journal/README.md) · [Back to Home](../README.md) · [Glossary](../GLOSSARY.md) · [Next: 5. Certifications & Rankings](../certifications/README.md)
