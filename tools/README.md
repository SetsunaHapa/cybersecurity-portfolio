# 4. Tools Written & Tools Used

After documenting my offensive practice, I began building tools to make that work more consistent and learning defensive tools to understand what my activities look like to a defender. This section demonstrates both the original tools I write and my growing familiarity with existing security tools. The shift toward defense starts here with Wazuh, which connects my earlier exercises to the alerts and telemetry a defender sees.

**Learning Timeline:** [Stage 4 — Tools and Defense](../README.md#learning-timeline), with tools used across all stages.

## Tools I Wrote

This subsection holds original tools I write to make my security work more consistent and efficient.

| Script | Description |
| --- | --- |
| [nmap-to-notes.py](nmap-to-notes.py) | Converts an existing Nmap XML report into a Markdown summary of open ports and services. |

```bash
python3 tools/nmap-to-notes.py scan.xml
python3 tools/nmap-to-notes.py scan.xml --redact -o notes.md
```

### Adding a Tool

- Include a header comment describing the purpose and usage.
- Prefer the Python standard library when it is sufficient, and document any additional dependencies.
- Include usage instructions and test the script with sample data.
- Keep raw scan files and other sensitive output out of the repository. Review generated output for identifying information before publishing.
- Credit any external code or libraries and ensure their licenses are compatible with this repository.
- Use tools only on systems and data you own or are authorized to assess.

### Ideas for Future Tools

- Summarize sanitized Wazuh alerts by rule and severity to support defensive investigations.
- Compare two sanitized scan summaries to show which services changed after remediation.
- Check draft writeups for common patterns that may indicate accidentally included sensitive information.

## Tools I Use

This is a growing catalog of security tools I become familiar with over time. I'll add tools as I encounter them and update each familiarity note as my skills develop. The notes below describe my current learning rather than claiming professional expertise. <!-- TODO: Review and adjust each familiarity note to match your experience. -->

### Defensive Tools

| Tool | Category | Familiarity / competency |
| --- | --- | --- |
| [Wazuh](wazuh-defensive-monitoring.md) | SIEM (also supports XDR) | Learning how Wazuh collects and analyzes events, and mapping offensive lab activity to defender alerts. See the [detailed defensive monitoring writeup](wazuh-defensive-monitoring.md). |
| [Add a SOAR tool] | SOAR | Not yet added. Record the tool here after beginning to learn orchestration and automated incident response. |
| [Add a dedicated EDR/XDR tool] | EDR/XDR | Not yet added. My current XDR learning is through Wazuh, listed above; record additional endpoint detection and response tools here as I learn them. |

### Offensive and Assessment Tools

| Tool | Category | Familiarity / competency |
| --- | --- | --- |
| Nmap | Reconnaissance | Beginner. Learning to identify open ports and services and to interpret scan output during authorized exercises. |
| Kali Linux | Security assessment platform | Beginner. Using Kali as the workstation for authorized assessments and training exercises in my homelab. |
| [Add an exploitation tool or framework] | Exploitation | Not yet added. Record tools here after using them in authorized labs, along with what I learned about the underlying weaknesses. |
| [Add a web application testing tool] | Web application testing | Not yet added. Record tools here after practicing with them in authorized environments. |

### Lab and Automation Tools

| Tool | Category | Familiarity / competency |
| --- | --- | --- |
| Proxmox VE | Virtualization and lab infrastructure | Developing. Building and maintaining virtual machines, separate virtual networks, and firewall segmentation for my homelab. |
| Python | Scripting and automation | Developing. Writing small utilities to organize and review assessment data, such as [nmap-to-notes.py](nmap-to-notes.py). |

### Updating the Catalog

Add a row when you start learning a new tool, and create a new category when needed. Update the familiarity note as you progress from studying a tool to using it independently, and link to any related sanitized writeup.

---

[Previous: 3. Writeups That Show Thinking](../learning-journal/README.md) · [Back to Home](../README.md) · [Next: 5. Certifications & Rankings](../certifications/README.md)
