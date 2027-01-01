# Wazuh: Defensive Monitoring

This page marks my shift from penetration testing (authorized testing to find security weaknesses) to defense. I added Wazuh to my [homelab](../homelab/README.md) to study what those same activities look like to a defender. Wazuh is a security information and event management (SIEM) platform, which collects logs and raises alerts, and also offers extended detection and response (XDR), which monitors activity across computers.

**Why Wazuh:** I chose it as my first monitoring platform because it is free and open source, can be self-hosted in my lab, and combines log collection, file-change monitoring, and configuration checks in one place.

**Learning Timeline:** [Stage 4 — Tools and Defense](../README.md#learning-timeline). This is the detailed writeup for the first SIEM entry in my [tools catalog](README.md#tools-i-use).

This page describes the architecture at a high level. The detection rules below are illustrative examples to review and tune for the environment.

<!-- TODO: Confirm that each described component matches the deployed environment before publishing. -->

## Architecture

> **Why:** I placed monitoring on the same Proxmox host to reuse existing hardware, but kept its network access restricted so monitoring wouldn't weaken the separation between networks.

```text
+----------------------------------------------------------------+
|                         Proxmox Host                           |
|                                                                |
|  +---------------------------+       +----------------------+  |
|  | Wazuh Deployment          |       | Proxmox host logs    |  |
|  | VM or container           | <---- | (optional forwarding)|  |
|  |                           |       +----------------------+  |
|  |  Wazuh Manager            |                                 |
|  |       |                   |                                 |
|  |       v                   |       Administrator             |
|  |  Wazuh Indexer            | <-------- only, from trusted    |
|  |       |                   |           management access     |
|  |       v                   |                                 |
|  |  Wazuh Dashboard          |                                 |
|  +-------------^-------------+                                 |
|                | encrypted agent communication                 |
|  ==============|================ controlled firewall path =====|
|                |                                               |
|  +-------------|---------------------------------------------+ |
|  | Isolated Lab Network                                      | |
|  |                                                           | |
|  |  +----------------+    +----------------+                 | |
|  |  | Kali Linux VM  |    | Lab Target     |                 | |
|  |  | Wazuh agent    |    | Wazuh agent    |                 | |
|  |  +----------------+    +----------------+                 | |
|  |                                                           | |
|  |  Firewall logs / optional network sensor                  | |
|  |  forwarded only to the Wazuh deployment                   | |
|  +-----------------------------------------------------------+ |
+----------------------------------------------------------------+
          No general access between the lab and the home network
```

## Components

> **Why:** Each component handles one stage of monitoring: collecting data, analyzing it, storing it, or presenting it. This separation helps me locate a problem when an alert is missing.

| Component | Role |
| --- | --- |
| Wazuh manager | Runs as a virtual machine or container on the Proxmox host, alongside the Kali Linux virtual machine (VM) but on a separate management or monitoring network. It registers agents, receives events, and evaluates detection rules. |
| Wazuh indexer | Stores and indexes security alerts and selected event data for searching. |
| Wazuh dashboard | Web interface for reviewing alerts, agent health, file integrity events, and security configuration results. Access is limited to trusted administrators. |
| Wazuh agents | Installed on monitored lab hosts, including the Kali Linux VM and lab target systems. Agents collect operating system logs and endpoint telemetry and send it to the manager. |

## Network Visibility

> **Why:** I want monitoring to see enough to detect problems without giving lab systems a path into my home network.

Monitoring is designed to preserve the isolation between the lab and the home network.

- **Agent communication:** Lab agents initiate encrypted connections to the Wazuh manager. Only the ports required for agent registration and event delivery are allowed, normally Transmission Control Protocol (TCP) ports 1515 for registration and 1514 for events.
- **Manager access to the lab:** The monitoring deployment does not route traffic between the lab and the home network. The manager itself is hardened and restricted from becoming a bridge between those segments.
- **Dashboard access:** The dashboard is reachable only through trusted administrative access, not from general lab workloads.
- **Firewall telemetry:** Where supported by the deployed components, firewall logs showing denied lab-to-home traffic can be forwarded to Wazuh. This helps identify unexpected attempts to cross the segmentation boundary.
- **Optional network sensor:** A separate sensor, such as Suricata, could inspect mirrored traffic from the isolated lab segment and forward its alerts to Wazuh. Packet contents are not required for routine host monitoring.
- **Agent health:** Disconnected agents are reviewed to find monitoring gaps.

Wazuh primarily analyzes host and log data. Visibility into network packets across the lab therefore depends on additional firewall logs or a dedicated network sensor.

## Monitored Data

> **Why:** I chose these data sources because they cover account access, system changes, and network boundaries, which are common areas defenders investigate.

| Data source | What it shows |
| --- | --- |
| Authentication logs | Successful and failed logins, account lockouts, and use of privileged accounts. |
| System and audit logs | Account creation, group membership changes, and other administrative activity. |
| File integrity monitoring | Changes to sensitive configuration files and selected system directories. |
| Security configuration assessment | Deviations from recommended operating system baselines. |
| Vulnerability detection | Known vulnerabilities associated with installed software. |
| Firewall and network sensor logs | Denied cross-segment traffic and unusual network activity within the lab. |

## Attacker Activity and What the Defender Sees

> **Why:** I organized this comparison around activities from my earlier offensive practice, because knowing what was done makes it easier to judge whether monitoring captured it.

The table below maps common activities from authorized offensive exercises to the evidence a blue team (defensive security team) can look for. The MITRE ATT&CK column refers to a public catalog of attacker techniques. These are expected signals, not a record of completed tests: actual alerts depend on agent configuration, available log sources, and enabled rules. Validate each row during an authorized lab exercise before treating it as confirmed coverage.

| Offensive activity | MITRE ATT&CK | Telemetry to collect | What Wazuh or the defender can show | What to watch for |
| --- | --- | --- | --- | --- |
| Network scanning and service discovery | T1046 — Network Service Discovery | Firewall logs; Suricata or another network sensor | Forwarded firewall events or network sensor alerts, if those sources are integrated | One source contacting many ports or hosts in a short period. Host agents alone may miss this. |
| Web application discovery | T1595.003 — Wordlist Scanning | Web server access logs collected by an agent | Web server alerts and repeated client-error patterns, depending on the ruleset | Bursts of requests, many not-found responses, or requests for unusual paths. |
| Repeated password guessing | T1110 — Brute Force | Linux authentication logs, including Secure Shell (SSH, encrypted remote login) logins; Windows Security event log | Default SSH authentication alerts and custom rule 100100 below | Multiple failed logins from one source, followed by a successful login. |
| Use of an unencrypted remote service | T1021 — Remote Services | Service authentication logs and network sensor data | Login events when the service records them; network alerts require a separate sensor | Unexpected logins, especially through legacy services; disable those services in favor of encrypted alternatives. |
| Privilege escalation (gaining higher-level access) | T1548 — Abuse Elevation Control Mechanism | Administrator command (sudo) logs, Linux audit logs, Windows Security events | Privilege-use and configuration alerts generated from collected events | Unusual use of administrative privileges or unexpected changes to privileged settings. |
| Creating accounts or changing permissions | T1136 — Create Account; T1098 — Account Manipulation | Account management logs; file integrity monitoring | Account change alerts and file integrity alerts, such as custom rule 100101 below | New users, additions to administrative groups, or changes to authentication files. |
| Persistence (keeping access over time) through scheduled tasks | T1053 — Scheduled Task/Job | Linux scheduled-task (cron and systemd) logs; Windows Security and task scheduler logs; file integrity monitoring | Alerts when scheduled-task logs or monitored configuration files show changes | Newly created or modified tasks that do not match an approved change. |
| Moving between network segments | T1021 — Remote Services | Firewall logs; authentication logs on destination hosts | Denied-traffic alerts if firewall logs are forwarded; login alerts on the destination | Any connection attempt from the isolated lab toward the home network. |
| Interfering with security tools | T1562 — Impair Defenses | Wazuh agent status and service logs | Disconnected-agent alerts | An agent that stops reporting when no shutdown or maintenance was planned. |

## Comparing an Exercise Across Both Sides

> **Why:** I record exercise times and repeat tests after changing detections, so I can confirm that an improvement actually works.

1. Record the start and end time of an authorized exercise in the [learning journal](../learning-journal/README.md), using a consistent time zone.
2. Perform the exercise only on approved lab systems.
3. Search the Wazuh dashboard for events from the same time window and affected hosts.
4. Compare the events with the writeup: which actions produced alerts, which appeared only as raw logs, and which left no visible evidence?
5. Tune detections or enable additional logging where there are gaps, then repeat the exercise to check the result.
6. Add a sanitized summary of the findings here, and include the corresponding remediation in the [penetration test report](../pentest-reports/README.md).

### Published Detection Exercises

> **Why:** I separate completed tests from expected detections, because I don't want to claim that monitoring works before verifying it.

| Exercise | Activity | Observed detection | Outcome |
| --- | --- | --- | --- |
| — | No detection exercises published yet | — | — |

## Example Alerts

> **Why:** I assign different priorities so the most concerning activity, such as a successful login after repeated failures, gets attention first.

| Scenario | Expected signal | Priority | Analyst response |
| --- | --- | --- | --- |
| Repeated failed logins | Multiple authentication failures from the same host within a short period | Medium | Check whether the activity matches a training exercise or a misconfigured service. |
| Successful login after repeated failures | A successful authentication event following several failures | High | Verify that the account owner or the exercise accounts for the login. |
| New privileged account | Creation of a user or addition of a user to an administrative group | High | Confirm that an approved change was made. |
| Sensitive file change | Modification of a monitored configuration file | Medium to high | Compare the change with the private revision history. |
| Lab traffic toward home network | Firewall denies a connection from the lab to the home network | High | Identify the source workload and confirm that segmentation still blocks the traffic. |
| Agent disconnected | A monitored host stops reporting outside a planned shutdown | Medium | Check host availability and agent connectivity. |

## Example Detection Rules

> **Why:** I built these examples on existing Wazuh rules rather than rewriting them, and used separate identifiers reserved for custom rules to avoid conflicts.

The following custom rules are examples for a Wazuh deployment. They build on Wazuh's default Secure Shell (SSH) authentication and file integrity monitoring rules. Rule IDs in the 100000–120000 range are reserved for custom rules; confirm that these IDs are unused and that the parent rules exist in the installed version before applying them.

```xml
<group name="homelab,">
  <!-- Multiple failed SSH logins from the same source -->
  <rule id="100100" level="8" frequency="5" timeframe="120">
    <if_matched_sid>5710,5716</if_matched_sid>
    <same_source_ip />
    <description>Homelab: repeated failed SSH logins from the same source</description>
    <mitre>
      <id>T1110</id>
    </mitre>
    <group>authentication_failures,</group>
  </rule>

  <!-- Changes to monitored authentication configuration -->
  <rule id="100101" level="10">
    <if_sid>550,553,554</if_sid>
    <field name="file">/etc/passwd|/etc/shadow|/etc/sudoers</field>
    <description>Homelab: sensitive authentication or privilege configuration changed</description>
    <group>syscheck,</group>
  </rule>
</group>
```

To tune alerts, test rules with sanitized sample events using `wazuh-logtest`, validate the manager configuration, and review false positives before enabling notifications. During planned exercises, record the time window so that resulting alerts can be matched to authorized activity.

## Dashboard and Investigation Workflow

> **Why:** A consistent investigation process helps me avoid jumping to conclusions and distinguish planned exercises from genuine incidents.

Suggested dashboard views:

- **Lab overview:** Agent status, alert counts by severity, and recent high-priority alerts.
- **Authentication:** Failed and successful logins over time, grouped by monitored host.
- **Integrity monitoring:** Changes to sensitive files and the hosts where they occurred.
- **Network segmentation:** Denied traffic between network segments and any network sensor alerts.

A typical investigation follows these steps:

1. Open the alert and note its time, affected host, and severity.
2. Check whether the event falls within a planned exercise or documented change.
3. Review related events from the same host and nearby time period.
4. Determine whether the alert is benign, a false positive, or activity that needs containment.
5. Record the outcome and adjust detection rules if the alert was noisy or missed relevant context.

## Maintenance and Privacy

> **Why:** Monitoring should itself be secure, and logs often contain sensitive details that shouldn't be published.

- Keep the Wazuh manager, indexer, dashboard, and agents updated.
- Enable active response features (automated actions taken in response to alerts) only after testing, so automated actions do not unexpectedly disrupt the lab.
- Set retention limits for stored logs and back up configuration securely.
- Publish only sanitized summaries. Dashboards, logs, and screenshots may contain addresses, usernames, or other sensitive information and should be redacted before sharing.

Detailed configuration changes are recorded in my private **Homelab Revision Log**.

---

[Back to Tools Written & Tools Used](README.md) · [Back to Home](../README.md)
