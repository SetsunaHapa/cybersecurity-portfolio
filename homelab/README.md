# 2. Homelab Documentation

As I began practicing penetration testing, I needed a safe environment where I could build, test, and reset systems whenever I wanted. This section demonstrates the engineering behind my Proxmox homelab: a Kali Linux VM, a dedicated lab network, and firewall segmentation that protects my home network. The same infrastructure later became the foundation for [defensive monitoring with Wazuh](../tools/wazuh-defensive-monitoring.md).

**Learning Timeline:** [Stage 2 — Homelab Build](../README.md#learning-timeline).

All details here are intentionally architectural. Network addresses, hostnames, credentials, and implementation-specific configuration are not published.

## How the Lab Was Built

1. **Virtualization:** I used Proxmox VE to host multiple virtual machines on one system, making it possible to create and restore environments without dedicated hardware for each one.
2. **Isolation:** I created a separate virtual network for lab systems so experimental traffic would stay away from my personal devices.
3. **Testing workstation:** I set up a Kali Linux VM as the environment for authorized assessments and training platforms.
4. **Segmentation:** I applied firewall rules to restrict traffic between the lab and the home network.
5. **Documentation and expansion:** I recorded changes privately, documented exercises in my [learning journal](../learning-journal/README.md), and extended the lab to support security monitoring.

## Architecture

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

This logical diagram is a placeholder and can be refined as the lab evolves. See the [Wazuh documentation](../tools/wazuh-defensive-monitoring.md) for details of the monitoring design.

## Components

| Component | Role |
| --- | --- |
| Proxmox host | Runs the Proxmox VE hypervisor and hosts the lab's virtual machines, virtual bridges, and firewall controls. |
| Isolated lab network | A dedicated virtual network segment for security practice, separate from the home network. |
| Kali Linux VM | The workstation used for authorized assessments and training exercises on systems within scope. |
| Lab target systems | Training systems and services used to study misconfigurations, detection, and remediation. |
| [Wazuh SIEM/XDR](../tools/wazuh-defensive-monitoring.md) | Collects security events from monitored hosts and presents alerts and dashboards for investigation. |

## Firewall Segmentation

Firewall rules separate the isolated lab segment from the home network. The intended security boundaries are:

- **Lab to home network:** Block connections initiated from the lab toward personal devices and home services.
- **Home network to lab:** Allow only the administrative access needed to manage the environment.
- **Proxmox management:** Restrict hypervisor management to trusted administrative paths. Lab workloads should not have administrative access to the host.
- **Monitoring:** Permit only the specific traffic required for security telemetry, so monitoring does not create a general route between segments.
- **Outbound access:** Allow the lab to reach the internet for updates and authorized training platforms without granting access to the home network.
- **Within the lab:** Keep assessment activity limited to the systems included in the current exercise.

These boundaries are reviewed by checking that permitted connections work and that prohibited connections are blocked. Publishing detailed firewall rules would reveal unnecessary information about the environment, so only the design principles are documented here.

## Operating Practices

- Take snapshots before significant changes or exercises so systems can be restored.
- Apply updates to the hypervisor and virtual machines, and limit services to those that are needed.
- Use separate credentials for lab systems and personal accounts.
- Review firewall behavior after changes to virtual networks or virtual machines.
- Reset training systems after exercises and remove temporary data that is no longer needed.

## Change History

The detailed change history is maintained in my private **Homelab Revision Log**. Each revision records the issue, the previous state, the changes made, the reason for the change, verification results, and steps to revert. The log and its links are kept private because they contain implementation details.

## Future Plans

I plan to expand this section with sanitized summaries of completed improvements, such as additional monitoring coverage and lessons learned from reviewing security alerts.

---

[Previous: 1. Professional Pentest Report](../pentest-reports/README.md) · [Back to Home](../README.md) · [Next: 3. Writeups That Show Thinking](../learning-journal/README.md)
