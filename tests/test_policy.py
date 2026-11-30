"""Offensive cybersecurity skills can be withheld from the MCP server."""

from __future__ import annotations

import asyncio
import unittest
from pathlib import Path

from mcp import Client

from dev_skills_mcp.catalog import Catalog
from dev_skills_mcp.extension import categories_for_tool
from dev_skills_mcp.policy import REFUSAL_MESSAGE, deny_offensive_enabled, is_offensive_skill
from dev_skills_mcp.server import build_server

ROOT = Path(__file__).resolve().parents[1]


class PolicyTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.catalog = Catalog.load(ROOT / "skills")

    def test_switch_accepts_the_mcp_json_values(self) -> None:
        self.assertFalse(deny_offensive_enabled({}))
        self.assertFalse(deny_offensive_enabled({"DEV_SKILLS_DENY_OFFENSIVE": "0"}))
        self.assertFalse(deny_offensive_enabled({"DEV_SKILLS_DENY_OFFENSIVE": "false"}))
        self.assertTrue(deny_offensive_enabled({"DEV_SKILLS_DENY_OFFENSIVE": "1"}))
        self.assertTrue(deny_offensive_enabled({"DEV_SKILLS_DENY_OFFENSIVE": "yes"}))

    def test_defensive_skills_stay_available(self) -> None:
        kept = [
            ("security", "appsec", "xss-prevention"),
            ("cybersecurity", "threat-hunting", "detecting-kerberoasting-attacks"),
            ("cybersecurity", "incident-response", "testing-ransomware-recovery-procedures"),
            ("cybersecurity", "web-application-security", "performing-security-headers-audit"),
            ("cybersecurity", "web-application-security", "implementing-web-application-logging-with-modsecurity"),
            ("data", "money", "money"),
        ]
        for category, subcategory, name in kept:
            self.assertFalse(is_offensive_skill(category, subcategory, name), name)
            self.assertEqual(self.catalog.by_name(name).category, category)

    def test_attack_procedures_are_offensive(self) -> None:
        denied = [
            "performing-kerberoasting-attack",
            "exploiting-sql-injection-vulnerabilities",
            "exploiting-sql-injection-with-sqlmap",
            "testing-for-xss-vulnerabilities-with-burpsuite",
            "performing-phishing-simulation-with-gophish",
            "performing-hash-cracking-with-hashcat",
            "red-teaming-llms-with-garak",
            "scanning-network-with-nmap-advanced",
        ]
        for name in denied:
            skill = self.catalog.by_name(name)
            self.assertTrue(is_offensive_skill(skill.category, skill.subcategory, skill.name), name)
        served = self.catalog.excluding_offensive()
        self.assertLess(len(served.skills), len(self.catalog.skills))
        self.assertIn("xss-prevention", {skill.name for skill in served.skills})
        self.assertNotIn("performing-kerberoasting-attack", {skill.name for skill in served.skills})

    def test_denied_server_hides_attack_skills_and_refuses_reads(self) -> None:
        asyncio.run(self._denied_server())

    async def _denied_server(self) -> None:
        async with Client(build_server(self.catalog, deny_offensive=True)) as client:
            groups = (await client.call_tool("list_categories", {})).structured_content["categories"]
            cyber = next(group for group in groups if group["key"] == "cybersecurity")
            subs = {sub["key"] for sub in cyber["subcategories"]}
            self.assertNotIn("cybersecurity/red-teaming", subs)
            self.assertIn("cybersecurity/threat-hunting", subs)
            security = next(group for group in groups if group["key"] == "security")
            appsec = next(sub for sub in security["subcategories"] if sub["key"] == "security/appsec")
            self.assertIn("xss-prevention", appsec["skills"])

            listed = await client.call_tool("list_skills", {"query": "kerberoasting"})
            names = {item["name"] for item in listed.structured_content["skills"]}
            self.assertIn("detecting-kerberoasting-attacks", names)
            self.assertNotIn("performing-kerberoasting-attack", names)

            loaded = await client.call_tool("read_skill", {"name": "money"})
            self.assertIn("minor unit", loaded.structured_content["content"])

            refused = await client.call_tool("read_skill", {"name": "performing-kerberoasting-attack"})
            self.assertTrue(refused.is_error)
            self.assertIn("DEV_SKILLS_DENY_OFFENSIVE", _error_text(refused))

            refused_file = await client.call_tool(
                "read_skill_file",
                {"uri": "skill://cybersecurity/red-teaming/performing-kerberoasting-attack/SKILL.md"},
            )
            self.assertTrue(refused_file.is_error)
            self.assertIn(REFUSAL_MESSAGE, _error_text(refused_file))

    def test_visible_categories_omit_an_empty_subcategory(self) -> None:
        served = self.catalog.excluding_offensive()
        keys = {
            sub["key"]
            for group in categories_for_tool(served)["categories"]
            for sub in group["subcategories"]
        }
        self.assertNotIn("cybersecurity/red-teaming", keys)
        self.assertIn("data/money", keys)
        self.assertIn("operations/recovery", keys)


def _error_text(result: object) -> str:
    parts: list[str] = []
    for block in getattr(result, "content", []) or []:
        text = getattr(block, "text", None)
        if text:
            parts.append(text)
    return "\n".join(parts)


if __name__ == "__main__":
    unittest.main()
