# 2. Homelab Documentation

This is my personal lab for practicing cybersecurity and system administration. I started with offensive security to learn how systems are compromised and am moving into defensive monitoring to learn how to detect that activity.

**Why:** I built an isolated environment so I can test and reset intentionally vulnerable systems without putting my home network at risk.

**Learning Timeline:** [Stage 2 — Homelab Build](../README.md#learning-timeline).

## Homelab Infrastructure

> **Why:** I put the travel router at the top because it is the edge device that all traffic passes through before reaching the lab from the internet. The tree follows traffic from the internet through the router to Proxmox and then to its virtual machines and containers.

```text
Internet
└── Travel router running OpenWrt (network edge / gateway)
    ├── WireGuard (VPN remote access)
    ├── AdGuard Home (network-wide DNS filtering / ad-block)
    └── Proxmox VE (virtualization server)
        ├── Kali Linux VM (security testing; Metasploit, SecLists)
        ├── Metasploitable 2 VM (vulnerable practice target — planned)
        ├── OPNsense VM (firewall / lab network segmentation)
        ├── Docker host (Linux container)
        │   └── Portainer (Docker management)
        │       └── Managed containers
        │           ├── Jellyfin (media streaming)
        │           ├── Radarr (movie automation)
        │           ├── Sonarr (TV automation)
        │           ├── Prowlarr (media search sources)
        │           ├── qBittorrent (download client)
        │           └── Watchtower (automatic updates)
        └── Wazuh (planned)
```

The router connects Proxmox to the network, and Proxmox hosts the virtual machines and containers below it. Portainer manages the services shown beneath it; those services run as separate Docker containers on the same Docker host.

### Travel Router and Its Services

> **Why:** Running remote access and network-wide filtering on the router places both at the gateway, separate from the Docker host.

- **Travel router** — A travel router running OpenWrt (open-source router firmware); the physical gateway that controls traffic between the internet, my home network, and Proxmox.
- **WireGuard** — Encrypted virtual private network (VPN) for secure remote access to the lab.
- **AdGuard Home** — Filters DNS lookups (which translate website names into network addresses), blocking ads and trackers across the network.

### Proxmox Virtual Machines and Hosts

> **Why:** I run separate systems on one server so each has a specific role and can be maintained or restored independently.

- **Proxmox VE** — Sits behind the travel router and runs all virtual machines (VMs) and containers directly on the server, giving me one central platform.
- **Kali Linux VM** — Dedicated security-testing system for Hack The Box (online security training); includes Metasploit, a security-testing framework, and SecLists, a collection of reference wordlists.
- **Metasploitable 2 VM — planned lab target** — Intentionally vulnerable system for authorized practice and learning how to fix weaknesses.
- **OPNsense VM** — Firewall that isolates the lab network from my home network.
- **Docker host** — Linux container running Docker, which packages each application into its own lightweight container.
- **Wazuh (planned)** — See the [tools catalog](../tools/README.md#defensive-tools).

### Docker Containers Managed with Portainer

> **Why:** I use one web interface to manage several connected services, which gives me system-administration practice. The media containers store data on a separate network-attached storage (NAS) device to keep media off the server's own storage.

| Container | Why / utility |
| --- | --- |
| Portainer | Web interface for managing the Docker containers from one place. |
| Jellyfin — media | Streams my media library without relying on a cloud service. |
| Radarr — media | Organizes and automates my movie library. |
| Sonarr — media | Tracks and automates my TV series library. |
| Prowlarr — media | Manages searchable media sources and supplies them to Radarr and Sonarr. |
| qBittorrent — media | Downloads media for the library. |
| Watchtower — maintenance | Automatically updates Docker containers to keep services patched. |

The media containers are not security tools; I include them to show broader Linux, container, networking, and storage administration skills.

## Network Separation

> **Why:** I separate networks so a compromised or misconfigured lab system can't easily reach my personal devices.

- **Travel router** — Provides the first layer of control at the network edge before traffic reaches Proxmox.
- **OPNsense VM** — Adds a second layer inside Proxmox, separating the virtual lab network from the home network; see the firewall rules below.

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
