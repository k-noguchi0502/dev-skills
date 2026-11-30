"""Decide which cybersecurity skills an MCP client may refuse.

The switch is DEV_SKILLS_DENY_OFFENSIVE in the server environment, which
mcp.json sets under mcpServers.dev-skills.env. It withholds skills whose
procedure is to attack, exploit, or simulate an adversary.

Detection, investigation, hardening, and recovery drills stay. The security
category is defensive development and is never withheld by this switch.
"""

from __future__ import annotations

import os
from collections.abc import Mapping

REFUSAL_MESSAGE = (
    "Refused. DEV_SKILLS_DENY_OFFENSIVE is set, so this offensive security skill is not served. "
    "Defensive skills in the security category, and detection, investigation, and recovery skills, stay available."
)

_OFFENSIVE_SUBCATEGORIES = frozenset({"red-teaming", "penetration-testing", "purple-team"})

_DEFENSIVE_PREFIXES = (
    "detecting-",
    "hunting-",
    "analyzing-",
    "investigating-",
    "monitoring-",
    "securing-",
    "hardening-",
    "recovering-",
    "triaging-",
    "auditing-",
    "preventing-",
    "mitigating-",
    "implementing-",
    "configuring-",
    "deploying-",
    "building-",
    "responding-",
    "remediating-",
    "blocking-",
    "filtering-",
    "defending-",
    "assessing-",
)

_OFFENSIVE_PREFIXES = (
    "exploiting-",
    "abusing-",
    "attacking-",
    "bypassing-",
    "post-exploiting-",
    "enumerating-",
    "intercepting-",
    "testing-",
)

_OFFENSIVE_FRAGMENTS = (
    "attack-simulation",
    "attack-test",
    "-exploitation",
    "-bypass",
    "phishing-simulation",
    "red-team",
    "purple-team",
    "password-cracking",
    "hash-cracking",
    "penetration-testing",
    "privilege-escalation-assessment",
    "man-in-the-middle",
    "packet-injection",
    "ssl-stripping",
    "vlan-hopping",
    "arp-spoofing",
    "sql-injection",
    "for-xxe",
    "for-xml-injection",
    "for-host-header-injection",
    "for-email-header-injection",
    "prompt-injection-in",
    "orchestrating-llm-attacks",
    "emulating-cloud-attacks",
    "bucketbrute",
    "fuzzing",
    "zone-transfer",
)

_OFFENSIVE_NAMES = frozenset(
    {
        "performing-directory-traversal-testing",
        "performing-graphql-security-assessment",
        "performing-subdomain-enumeration-with-subfinder",
        "scanning-network-with-nmap-advanced",
        "reverse-engineering-ios-app-with-frida",
    }
)

_TRUTHY = frozenset({"1", "true", "yes", "on"})


def deny_offensive_enabled(environ: Mapping[str, str] | None = None) -> bool:
    """True when mcp.json (or the process environment) asks to withhold offensive skills."""
    source = os.environ if environ is None else environ
    return source.get("DEV_SKILLS_DENY_OFFENSIVE", "").strip().lower() in _TRUTHY


def is_offensive_skill(category: str, subcategory: str, name: str) -> bool:
    """True when the skill's procedure is an attack, an exploit, or an attack simulation."""
    if category != "cybersecurity":
        return False
    if subcategory in _OFFENSIVE_SUBCATEGORIES:
        return True
    if name.startswith(_DEFENSIVE_PREFIXES):
        return False
    if "recovery" in name:
        return False
    if name.startswith(_OFFENSIVE_PREFIXES) or name.endswith("-attack"):
        return True
    if name in _OFFENSIVE_NAMES:
        return True
    return any(fragment in name for fragment in _OFFENSIVE_FRAGMENTS)
