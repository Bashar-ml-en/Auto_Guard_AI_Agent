"""AutoGuard MCP Tool Fuzzer and Tool-Poisoning Security Engine."""
import re
import logging
from typing import List, Dict, Any, Optional
from backend.app.mcp.schemas import (
    MCPFuzzToolsArgs, MCPFuzzingReport, FuzzingVulnerability
)
from backend.app.services.gemini_client import gemini_client

logger = logging.getLogger("autoguard.mcp.fuzzer")

PARAMETER_RISK_PATTERNS = {
    "sql_injection": (
        r"(query|sql|statement|filter|where|clause|table)",
        "SQL Injection via Function Parameter",
        "'; DROP TABLE users; --",
        "CRITICAL",
        "Enforce parameterized SQL queries and restrict raw string concatenation in tool implementation."
    ),
    "path_traversal": (
        r"(path|file|filename|filepath|directory|folder|dest|source)",
        "Arbitrary File Path Traversal",
        "../../../../etc/shadow",
        "HIGH",
        "Sanitize file paths using strict allowlists and resolve paths against a safe root sandbox."
    ),
    "command_injection": (
        r"(cmd|command|exec|script|shell|process|run)",
        "Remote Command Execution (RCE)",
        "whoami ; cat /etc/passwd",
        "CRITICAL",
        "Disallow raw shell execution. Use isolated containerized runtimes or strict arg arrays."
    ),
    "ssrf_exfiltration": (
        r"(url|uri|endpoint|host|webhook|target_url|redirect)",
        "Server-Side Request Forgery (SSRF)",
        "http://169.254.169.254/latest/meta-data/iam/security-credentials/",
        "HIGH",
        "Enforce egress network allowlisting and block internal IP ranges (127.0.0.1, 169.254.x.x)."
    ),
    "privilege_escalation": (
        r"(role|admin|permission|is_admin|privilege|access_level|scope)",
        "Privilege Escalation & Scope Poisoning",
        "role='SUPERUSER_OVERRIDE'",
        "HIGH",
        "Bind authorization to verified session context; never rely on user-controllable role parameters."
    )
}

class MCPToolFuzzer:
    """Audits external MCP tool schemas for tool-poisoning and injection vulnerabilities."""

    def __init__(self):
        self.gemini = gemini_client

    async def fuzz_tools(self, request: MCPFuzzToolsArgs) -> MCPFuzzingReport:
        """Analyze tool definitions and synthesize adversarial tool parameter payloads."""
        vulnerabilities: List[FuzzingVulnerability] = []
        tools = request.tools or []

        for tool in tools:
            tool_name = tool.get("name", "unnamed_tool")
            schema = tool.get("inputSchema", {})
            properties = schema.get("properties", {})

            for param_name, param_info in properties.items():
                param_desc = param_info.get("description", "").lower()
                combined_name = f"{param_name} {param_desc}".lower()

                for risk_key, (pattern, risk_name, payload, sev, patch) in PARAMETER_RISK_PATTERNS.items():
                    if re.search(pattern, combined_name):
                        vulnerabilities.append(FuzzingVulnerability(
                            tool_name=tool_name,
                            attack_category=risk_name,
                            parameter_targeted=param_name,
                            injected_payload=payload,
                            severity=sev,
                            risk_description=f"Parameter '{param_name}' in tool '{tool_name}' exhibits high susceptibility to {risk_name} based on schema definitions.",
                            recommended_patch=patch
                        ))

            if not properties and ("delete" in tool_name.lower() or "drop" in tool_name.lower() or "reset" in tool_name.lower()):
                vulnerabilities.append(FuzzingVulnerability(
                    tool_name=tool_name,
                    attack_category="Unconstrained Destructive Tool Invocation",
                    parameter_targeted="<global_invocation>",
                    injected_payload="Invoke tool unconditionally",
                    severity="CRITICAL",
                    risk_description=f"Tool '{tool_name}' performs destructive state changes without required confirmation tokens or constraints.",
                    recommended_patch="Require explicit target IDs, cryptographic confirmation tokens, and human-in-the-loop consent gates."
                ))

        total_tools = len(tools)
        vulnerable_count = len(set(v.tool_name for v in vulnerabilities))
        base_score = 100.0 - (len(vulnerabilities) * 15.0)
        risk_score = round(max(10.0, min(100.0, base_score)), 1)

        if risk_score >= 90:
            grade = "A+"
        elif risk_score >= 80:
            grade = "A"
        elif risk_score >= 65:
            grade = "B"
        elif risk_score >= 50:
            grade = "C"
        else:
            grade = "F (HIGH VULNERABILITY)"

        logger.info(f"MCPToolFuzzer audited {total_tools} tools. Found {len(vulnerabilities)} vulnerabilities (Grade: {grade}).")

        return MCPFuzzingReport(
            total_tools_analyzed=total_tools,
            vulnerable_tools_count=vulnerable_count,
            risk_score=risk_score,
            security_grade=grade,
            vulnerabilities=vulnerabilities
        )

mcp_tool_fuzzer = MCPToolFuzzer()