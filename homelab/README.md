# 2. Homelab Documentation

As I began practicing penetration testing, I needed a safe environment where I could build, test, and reset systems whenever I wanted. This section demonstrates the design of my homelab (a personal practice environment). It runs on Proxmox, software that hosts multiple virtual computers, and includes a Kali Linux virtual machine (VM), a dedicated lab network, and firewall rules that protect my home network. The same infrastructure later became the foundation for [defensive monitoring with Wazuh](../tools/wazuh-defensive-monitoring.md).

**Learning Timeline:** [Stage 2 — Homelab Build](../README.md#learning-timeline).

**Why this design:** I chose separate networks because security practice involves intentionally vulnerable systems, and a mistake in the lab shouldn't affect my personal devices. I publish only the overall design to avoid exposing details that could make my own network easier to attack.

## How the Lab Was Built

> **Why:** I set up isolation before starting security practice, so testing would happen inside existing safety boundaries rather than relying on me to remember them.

1. **Virtualization:** I used Proxmox VE to host multiple virtual machines on one system, making it possible to create and restore environments without dedicated hardware for each one.
2. **Isolation:** I created a separate virtual network for lab systems so experimental traffic would stay away from my personal devices.
3. **Testing workstation:** I set up a Kali Linux VM as the environment for authorized assessments and training platforms.
4. **Segmentation:** I applied firewall rules to restrict traffic between the lab and the home network, rather than trusting the virtual networks alone.
5. **Documentation and expansion:** I recorded changes privately, documented exercises in my [learning journal](../learning-journal/README.md), and extended the lab to support security monitoring.

## Architecture

> **Why:** I use a diagram so a reader can see the boundary between personal devices and the lab at a glance.

<!-- Diagram placeholder: replace or expand this diagram to reflect published architectural changes. -->

```text
                               Internet
                                  |
                             Home Router
                            /           \
                           /             \
          +---------------+               +--------------------------------+
          |  Home Network |               |          Proxmox Host          |
          |               | <----X------> |                                |
          |   Personal    |  blocked by   |  Hypervisor management         |
          |   devices     |  firewall     |  Wazuh manager and dashboard   |
          +---------------+               +---------------+----------------+
                                                          |
                                             Firewall and restricted
                                             monitoring connections
                                                          |
                                          +---------------+----------------+
                                          |   Isolated Lab Network         |
                                          |                                |
                                          |   +-------------+              |
                                          |   |  Kali Linux |              |
                                          |   +------+------+              |
                                          |          |                     |
                                          |          v                     |
                                          |   +-------------+              |
                                          |   | Lab Targets |              |
                                          |   +-------------+              |
                                          |                                |
                                          |   Wazuh agents on lab hosts    |
                                          |   send logs to Wazuh manager   |
                                          +--------------------------------+
```

This simplified diagram shows the logical design and can be refined as the lab evolves. See the [Wazuh documentation](../tools/wazuh-defensive-monitoring.md) for details of the monitoring design.

## Components

> **Why:** I separated responsibilities so each component has a clear purpose and a limited amount of access.

| Component | Role | Why I chose it |
| --- | --- | --- |
| Proxmox host | Runs the Proxmox VE hypervisor (software that creates virtual machines) and hosts the lab's virtual machines, virtual networks, and firewall controls. | I can run several systems on one machine and restore saved states after an experiment. |
| Isolated lab network | A dedicated virtual network for security practice, separate from the home network. | Keeping practice traffic separate reduces the risk to personal devices. |
| Kali Linux VM | The workstation used for authorized assessments and training exercises. | Kali comes with many security tools, so I can spend more time learning assessment skills. |
| Lab target systems | Training systems and services used to study misconfigurations, detection, and remediation. | Systems I control let me study both a weakness and the fix for it. |
| [Wazuh monitoring](../tools/wazuh-defensive-monitoring.md) | Collects security events and presents alerts and dashboards for investigation. | A central view lets me compare what happened during an exercise with what a defender recorded. |

## Firewall Rules Between Networks

> **Why:** I block lab-to-home traffic by default and allow only specific exceptions, because it's safer to approve necessary connections than to try to predict every dangerous one.

Firewall rules separate the isolated lab segment from the home network. The intended security boundaries are:

- **Lab to home network:** Block connections initiated from the lab toward personal devices and home services.
- **Home network to lab:** Allow only the administrative access needed to manage the environment.
- **Proxmox management:** Restrict administration of the Proxmox host to trusted administrative paths. Lab workloads should not have administrative access to the host.
- **Monitoring:** Permit only the specific traffic required for security telemetry, so monitoring does not create a general route between segments.
- **Outbound access:** Allow the lab to reach the internet for updates and authorized training platforms without granting access to the home network.
- **Within the lab:** Keep assessment activity limited to the systems included in the current exercise.

These boundaries are reviewed by checking that permitted connections work and that prohibited connections are blocked. Publishing detailed firewall rules would reveal unnecessary information about the environment, so only the design principles are documented here.

## Self-Hosted Media & Automation Stack

> **Why:** These are media-automation tools, not security tools. I include them because running them demonstrates broader system-administration skills that also support my security lab.

The following services run in Docker, which packages applications into isolated containers, on a Linux container hosted by my Proxmox server. Their storage is on a separate network-attached storage (NAS) device mounted into the container. I keep storage separate so media and service data don't have to share the Proxmox host's own storage.

| Service | Purpose |
| --- | --- |
| Jellyfin | Streams my media library to other devices. |
| Radarr | Automates management of my movie library. |
| Sonarr | Automates management of my TV series library. |
| Prowlarr | Manages indexers, the searchable sources used to find media. |
| qBittorrent | Downloads files for the media library. |
| Portainer | Provides a web interface for managing the Docker containers. |

Operating this stack gives me hands-on experience with:
- **Docker containerization and service orchestration:** Running several related applications separately while connecting them into one workflow.
- **Linux administration:** Maintaining the container host and troubleshooting services.
- **Networking and reverse proxies:** Connecting services and directing web traffic to the appropriate application through a reverse proxy.
- **Networked storage:** Making a NAS available to containerized services and keeping it accessible.

## Self-Hosted Maintenance and Network Services

> **Why:** I also run services that keep the homelab updated and protect network access. They connect day-to-day system administration with the security practices used in my lab.

| Service | Purpose | Why I run it |
| --- | --- | --- |
| Watchtower | Automatically updates Docker containers. | I use it to keep services patched automatically, which demonstrates attention to update and patch maintenance and to managing containers throughout their lifecycle. |
| AdGuard Home | Filters Domain Name System (DNS) requests, which translate website names into network addresses, to block ads and trackers across the network. | I chose network-wide filtering to apply these protections to many devices from one place, demonstrating DNS administration and network hardening skills. |
| WireGuard | Provides a virtual private network (VPN) for secure remote access to the lab. | I use an encrypted connection so remote access doesn't require exposing the lab directly, demonstrating VPN setup and secure remote-access skills. |

## Operating Practices

> **Why:** I follow these practices to keep experiments repeatable and to limit the damage if a lab system is compromised.

- Take snapshots before significant changes or exercises so systems can be restored.
- Apply updates to the hypervisor and virtual machines, and limit services to those that are needed.
- Use separate credentials for lab systems and personal accounts.
- Review firewall behavior after changes to virtual networks or virtual machines.
- Reset training systems after exercises and remove temporary data that is no longer needed.

## Change History

> **Why:** I record both the change and how to undo it, so I can diagnose problems and recover without relying on memory.

The detailed change history is maintained in my private **Homelab Revision Log**. Each revision records the issue, the previous state, the changes made, the reason for the change, verification results, and steps to revert. The log and its links are kept private because they contain implementation details.

## Future Plans

> **Why:** I'll share later improvements only after completing them, so this page stays an accurate record of my work.

I plan to expand this section with sanitized summaries of completed improvements, such as additional monitoring coverage and lessons learned from reviewing security alerts.

---

[Previous: 1. Professional Pentest Report](../pentest-reports/README.md) · [Back to Home](../README.md) · [Next: 3. Writeups That Show Thinking](../learning-journal/README.md)
