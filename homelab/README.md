# 2. Homelab Documentation

This is my personal lab, where I practice setting up and protecting computers. It shows how I moved from solving ready-made challenges to building secure systems myself.

**Why:** Training platforms limited what I could change. My own isolated lab lets me experiment safely without risking personal devices.

[**Plain-language glossary**](../GLOSSARY.md) · [Stage 2 of my learning timeline](../README.md#learning-timeline)

## Homelab Infrastructure

**Why:** I put the travel router, the device connecting my network to the internet, at the top because all internet traffic passes through it before reaching the lab.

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

Reading the tree: OpenWrt is free router software; a VPN (virtual private network) provides encrypted remote access; DNS (Domain Name System) translates website names into network addresses; a VM is a virtual machine, or a computer simulated inside another computer. Docker runs applications in separate, self-contained packages called containers.

Proxmox hosts everything below it. Portainer manages the separate Docker containers shown beneath it.

### Travel Router and Its Services

**Why:** Controlling connections at the entrance lets me protect many devices at once. This taught me how to manage security across a network.

| Component | Purpose and what it teaches me |
| --- | --- |
| Travel router running OpenWrt | Controls traffic between the internet, home network, and Proxmox. Its configurable software teaches me how network boundaries work. |
| WireGuard | Provides encrypted remote access, so I don't have to expose the lab directly online. |
| AdGuard Home | Blocks ads and trackers for every device, teaching me to reduce unwanted connections across a network. |

### Proxmox Virtual Machines and Hosts

**Why:** Separate systems limit the damage if one is compromised and let me restore each independently.

| Component | Purpose and what it teaches me |
| --- | --- |
| Proxmox VE | Runs all virtual machines and containers on one physical server, teaching me to build and restore systems. |
| Kali Linux VM | Dedicated system for Hack The Box, an online security training platform. Its Metasploit security-testing framework and SecLists reference wordlists help me move from guided exercises to independent testing. |
| Metasploitable 2 VM — **planned** | Intentionally vulnerable target where I can practice finding weaknesses and checking fixes. |
| OPNsense VM | Firewall (software controlling network traffic) that separates the lab from my home network, teaching me to allow only necessary connections. |
| Docker host | A system running Linux (a free operating system) and Docker, so I can keep each application separate and learn to maintain several services. |
| [Wazuh](../tools/README.md#defensive-tools) — **planned** | Planned next step in defensive monitoring. |

### Docker Containers Managed with Portainer

**Why:** Managing connected applications gives me practice operating the kind of services that security teams protect. Media files live on a separate NAS (network-attached storage, a shared storage device), which saves space on the main server.

| Container | Purpose and what it teaches me |
| --- | --- |
| Portainer | Web interface that simplifies managing containers and noticing misconfigured services. |
| Jellyfin | Streams my own media without a cloud provider, teaching me to host and secure an application for other devices. |
| Radarr | Organizes and automates my movie library, reducing repetitive manual work. |
| Sonarr | Tracks and automates my TV library, teaching me to connect automated applications. |
| Prowlarr | Connects searchable media sources to Radarr and Sonarr, teaching me how services share information. |
| qBittorrent | Downloads media; handling files from outside sources teaches me to manage downloaded content carefully. |
| Watchtower | Updates containers automatically, reducing the time known security flaws remain unpatched. |

The media applications aren't security tools. Running them taught me Linux administration, application management, networking, and shared storage.

## Network Separation

My goal is to keep a compromised lab system from reaching personal devices. Listing and checking these rules teaches me to verify protections instead of assuming they work.

**Why:** I block lab connections to the home network by default, then allow only what's needed.

| Connection | Rule and reason |
| --- | --- |
| Lab to home network | Block connections started by the lab to protect personal devices. |
| Home network to lab | Allow only administration, limiting ways into the lab. |
| Proxmox administration | Restrict to trusted access, because Proxmox controls every virtual system. |
| Monitoring | Allow only security activity data, preventing monitoring from becoming a path between networks. |
| Internet access | Allow updates and authorized training without exposing the home network. |

The travel router controls traffic at the network entrance. OPNsense adds a second layer inside Proxmox, so protection doesn't depend on one device.

## Personal Security Posture

I apply the same isolation principles to my own devices, especially the computer holding my most sensitive information. I use VLANs (virtual local area networks), which divide one physical network into separate logical networks.

**Why:** My phone regularly joins public and work Wi-Fi, which I don't fully control. It must never provide a path into my home network, so I keep that network as restricted as possible.

### Home Network Layout

```text
Internet
└── Travel router running OpenWrt
    └── Network switch (connects wired devices)
        ├── Proxmox host (virtual computers and applications)
        ├── Desktop (most protected network segment)
        └── NAS (shared storage)
```

**Why:** Sharing one router and switch keeps the setup simple, while separate network segments limit access between devices.

### Protection Measures

| Measure | Status | Purpose and learning |
| --- | --- | --- |
| Desktop on its own VLAN, with only the access it needs | In place | Protects my primary workstation, which has the most sensitive access. |
| Norton antivirus on the desktop | Current | Detects malicious software on the device itself if network protections miss it. |
| Migration to Bitdefender for EDR (endpoint detection and response: software that detects and helps contain threats on a computer) | Planned | Adds better detection and response, extending my protection beyond basic antivirus. |
| Managed switch, which assigns wired connections to separate VLANs | Planned | Extends isolation to more physical devices. |
| Guest Wi-Fi on a fully isolated network | Planned | Prevents visitors' devices from reaching trusted systems. |
| Separate network for IoT (Internet of Things) devices and Home Assistant smart-home automation | Planned | Contains the damage if a connected home device is compromised. |

## Operating Practices and Change History

These habits make experiments repeatable and teach me to operate systems responsibly.

| Practice | Reason |
| --- | --- |
| Save snapshots (restorable copies of a virtual computer's state) before changes; reset training systems afterward | Recover quickly and remove leftover temporary data. |
| Apply updates, run only needed services, and recheck firewall rules after network changes | Reduce exposed weaknesses and catch accidental access. |
| Use separate lab and personal sign-in details | Prevent a compromised lab account from exposing personal accounts. |
| Record changes, checks, and recovery steps in my private **Homelab Revision Log** | Troubleshoot and undo mistakes without publishing internal details. |

---

[Previous: 1. Professional Pentest Report](../pentest-reports/README.md) · [Back to Home](../README.md) · [Glossary](../GLOSSARY.md) · [Next: 3. Writeups That Show Thinking](../learning-journal/README.md)
