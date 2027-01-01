#!/usr/bin/env python3
# nmap-to-notes.py
# Turn a saved Nmap report into readable notes. Glossary: ../GLOSSARY.md
# Nmap discovers computers and the network services they offer.
# A port is a numbered connection point; an open port accepts connections.
#
# Why: Copying results by hand was slow and error-prone. Consistent notes
# help me find and review exposed services. This program never scans.
#
# Usage:
#   nmap -sV -oX scan.xml TARGET   # Check authorized targets; save a report
#   python3 tools/nmap-to-notes.py scan.xml
#   python3 tools/nmap-to-notes.py scan.xml -o notes.md
#   python3 tools/nmap-to-notes.py scan.xml --redact
#   python3 tools/nmap-to-notes.py - < scan.xml
#
# Requires Python 3.9 or later. Uses only built-in Python features to avoid
# extra installation.

"""Convert XML (a structured data format) into Markdown (simple formatted text)."""

import argparse
import html
import sys
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Iterable, Optional


def md(value: str) -> str:
    """Escape untrusted text for use in a Markdown table or heading."""
    # Scanned services can return arbitrary text; escaping keeps it from changing the document layout.
    value = " ".join(value.split())
    value = html.escape(value, quote=False)
    for char in ("\\", "`", "*", "_", "[", "]", "|", "#"):
        value = value.replace(char, "\\" + char)
    return value if value else "-"


def parse_nmap(data: bytes) -> ET.Element:
    """Read the saved report and reject unsupported or unsafe content."""
    # Checked files may contain unusual instructions for inserting text.
    # Refuse these instructions because reports don't need them and they
    # can be abused to disrupt processing.
    upper = data.upper()
    if b"\x00" in data or b"<!ENTITY" in upper:
        raise ValueError("unsupported XML encoding or entity declaration")
    try:
        root = ET.fromstring(data)
    except ET.ParseError as exc:
        raise ValueError(f"invalid XML: {exc}") from exc
    if root.tag != "nmaprun":
        raise ValueError("input is not an Nmap XML report (missing <nmaprun>)")
    return root


def port_sort_key(port: ET.Element) -> tuple:
    # Sort by connection number so readers can find entries consistently.
    protocol = port.get("protocol", "")
    try:
        number = int(port.get("portid", "0"))
    except ValueError:
        number = 0
    return (number, protocol)


def open_ports(host: ET.Element) -> Iterable[ET.Element]:
    # Keep only open ports, which are the services worth reviewing first.
    ports = host.find("ports")
    if ports is None:
        return []
    result = []
    for port in ports.findall("port"):
        state = port.find("state")
        if state is not None and state.get("state") == "open":
            result.append(port)
    return sorted(result, key=port_sort_key)


def describe_service(port: ET.Element, redact: bool) -> tuple:
    # Software names and versions help identify outdated or vulnerable services.
    service = port.find("service")
    if service is None:
        return ("unknown", "-", "-")
    name = service.get("name", "unknown")
    tunnel = service.get("tunnel")
    if tunnel:
        name = f"{name} ({tunnel})"
    product = service.get("product", "")
    # Extra information can contain host-specific details, so omit it when redacting.
    parts = [service.get("version", "")]
    if not redact:
        parts.append(service.get("extrainfo", ""))
    version = " — ".join(part for part in parts if part)
    return (name, product or "-", version or "-")


def render(root: ET.Element, redact: bool = False) -> str:
    hosts = root.findall("host")
    lines = ["# Nmap Scan Summary", ""]
    total_open = sum(len(list(open_ports(host))) for host in hosts)
    lines.append(f"**Hosts:** {len(hosts)} | **Open ports:** {total_open}")
    lines.append("")

    finished = root.find("runstats/finished")
    # Warn about incomplete reports so missing results aren't mistaken for safety.
    if finished is not None and finished.get("exit") not in (None, "success"):
        lines.extend(["> Warning: Nmap reported that this scan did not finish successfully.", ""])

    if not hosts:
        lines.extend(["No host results were found in this report.", ""])

    for index, host in enumerate(hosts, start=1):
        addresses = [
            address.get("addr", "")
            for address in host.findall("address")
            if address.get("addr") and address.get("addrtype") in ("ipv4", "ipv6")
        ]
        hostname_elements = host.findall("hostnames/hostname")
        hostnames = [h.get("name", "") for h in hostname_elements if h.get("name")]

        if redact:
            # Generic labels protect the identity of computers in shared notes.
            title = f"Host {index}"
        else:
            title = ", ".join(addresses) if addresses else f"Host {index}"
            if hostnames:
                title += " (" + ", ".join(hostnames) + ")"

        lines.extend([f"## {md(title)}", ""])
        status = host.find("status")
        if status is not None:
            lines.extend([f"**Status:** {md(status.get('state', 'unknown'))}", ""])

        ports = list(open_ports(host))
        if not ports:
            lines.extend(["No open ports reported.", ""])
            continue

        lines.extend([
            "| Port | Service | Product | Version |",
            "| --- | --- | --- | --- |",
        ])
        for port in ports:
            endpoint = f"{port.get('portid', '?')}/{port.get('protocol', '?')}"
            name, product, version = describe_service(port, redact)
            cells = [endpoint, name, product, version]
            lines.append("| " + " | ".join(md(cell) for cell in cells) + " |")
        lines.append("")

    if redact:
        lines.extend([
            "_Host addresses, hostnames, and service extra information were omitted. "
            "Review the remaining text before publishing._",
            "",
        ])
    else:
        lines.extend([
            "_Review and redact identifying information before publishing these notes._",
            "",
        ])
    return "\n".join(lines)


def main(argv: Optional[list] = None) -> int:
    # Let the user choose input, output, and privacy options without editing code.
    parser = argparse.ArgumentParser(
        description="Convert an Nmap -oX XML report into a Markdown summary of open ports."
    )
    parser.add_argument("input", help="Nmap XML file, or - to read from standard input")
    parser.add_argument("-o", "--output", help="write Markdown to this file instead of standard output")
    parser.add_argument(
        "--redact",
        action="store_true",
        help="replace host addresses and hostnames with generic labels and omit service extra information",
    )
    args = parser.parse_args(argv)

    try:
        if args.input == "-":
            data = sys.stdin.buffer.read()
        else:
            data = Path(args.input).read_bytes()
        root = parse_nmap(data)
        output = render(root, redact=args.redact)
        if args.output:
            destination = Path(args.output)
            # Preserve the original report so it remains available for review.
            if args.input != "-" and destination.resolve() == Path(args.input).resolve():
                raise ValueError("output file must be different from the input file")
            destination.write_text(output, encoding="utf-8")
        else:
            sys.stdout.write(output)
    except (OSError, ValueError) as exc:
        # Report a readable error and signal failure to any calling program.
        print(f"Error: {exc}", file=sys.stderr)
        return 1
    return 0


# Run only when this file is started directly, allowing reuse by other programs.
if __name__ == "__main__":
    sys.exit(main())
