# 2. Homelab Documentation

This is my personal lab for practicing cybersecurity and system administration. I started with offensive security to learn how systems are compromised and am moving into defensive monitoring to learn how to detect that activity.

**Why:** I built an isolated environment so I can test and reset intentionally vulnerable systems without putting my home network at risk.

**Learning Timeline:** [Stage 2 — Homelab Build](../README.md#learning-timeline).

## Homelab Inventory

### Infrastructure & Virtualization

| Group | Tool | Why / utility |
| --- | --- | --- |
| Infrastructure & Virtualization | Proxmox VE | Virtualization platform installed directly on the server; runs all virtual machines and containers from one central platform. |
| Infrastructure & Virtualization | Kali Linux VM | Dedicated security-testing virtual machine for Hack The Box (online security training) and authorized offensive practice. |
| Infrastructure & Virtualization | GL.iNet router | Connects my networks to the internet and controls traffic between them. |
| Infrastructure & Virtualization | Network segmentation / firewall | Blocks traffic from the vulnerable lab network to my home and everyday systems, protecting personal devices. |

### Security & Defense

| Group | Tool | Why / utility |
| --- | --- | --- |
| Security & Defense | [Wazuh](../tools/README.md#defensive-tools) — **planned / deploying** | Security monitoring platform (SIEM) that collects system activity and turns suspicious lab activity into alerts. |

### Networking & Access

| Group | Tool | Why / utility |
| --- | --- | --- |
| Networking & Access | WireGuard | Encrypted virtual private network (VPN) for secure remote access to the lab. |
| Networking & Access | AdGuard Home | Filters DNS lookups (which translate website names into network addresses), blocking ads and trackers across the network. |

### Media & Automation

> **Why:** These are media tools, not security tools; running them gives me system-administration practice with Docker (application containers), Linux, and network storage. They run in Docker on a Linux container on Proxmox and use a separate network-attached storage (NAS) device to keep media off the server's own storage.

| Group | Tool | Why / utility |
| --- | --- | --- |
| Media & Automation | Jellyfin | Streams my media library to other devices without relying on a cloud service. |
| Media & Automation | Radarr | Organizes and manages my movie library automatically. |
| Media & Automation | Sonarr | Tracks and manages my TV series automatically. |
| Media & Automation | Prowlarr | Manages searchable media sources and connects them to Radarr and Sonarr. |
| Media & Automation | qBittorrent | Downloads media for the library. |
| Media & Automation | Portainer | Provides a web interface that makes managing Docker containers easier. |

### Maintenance

| Group | Tool | Why / utility |
| --- | --- | --- |
| Maintenance | Watchtower | Automatically updates Docker containers to keep services patched. |

## Architecture

> **Why:** The diagram shows how the practice network is separated from personal devices; internal network details are omitted for privacy.

```text
                        Internet
                           |
                      GL.iNet Router
                     /             \
                    /               \
       Home Network                  Proxmox Host
    (personal devices)             /              \
                                 /                 \
                   Media & Automation         Isolated Lab Network
                    (Docker, NAS storage)    (separated by firewall)
                                                   /          \
                                                  /            \
                                           Kali Linux VM    Lab Targets

    Wazuh monitoring (planned / deploying): collect activity from lab systems
```

## Firewall Rules Between Networks

> **Why:** I block connections from the lab to the home network by default and allow only necessary access.

| Connection | Rule |
| --- | --- |
| Lab to home network | Block connections initiated from the lab. |
| Home network to lab | Allow only the access needed for administration. |
| Proxmox administration | Restrict to trusted administrative access. |
| Monitoring | Allow only the traffic required to send security data. |
| Internet access | Allow updates and authorized training platforms without access to the home network. |

## Operating Practices

> **Why:** These habits make experiments repeatable and limit damage if something goes wrong.

- Take snapshots before major changes and reset training systems afterward.
- Apply updates, limit unnecessary services, and recheck firewall rules after network changes.
- Use separate credentials for lab systems and personal accounts.

## Change History

> **Why:** Recording changes and recovery steps lets me troubleshoot and undo mistakes.

Detailed changes are recorded in my private **Homelab Revision Log**, including the previous state, the change, verification, and recovery steps. The log stays private because it contains internal details.

---

[Previous: 1. Professional Pentest Report](../pentest-reports/README.md) · [Back to Home](../README.md) · [Next: 3. Writeups That Show Thinking](../learning-journal/README.md)
