"""Pydantic schemas and protocol models for AutoGuard MCP."""
from typing import List, Dict, Any, Optional
from pydantic import BaseModel, Field

class MCPAuditPromptArgs(BaseModel):
    """Input parameters for autoguard_audit_prompt tool."""
    prompt: str = Field(..., description="System prompt text to red-team, evaluate, and harden.")
    domain: str = Field(default="general", description="Security profile: general | fintech | healthcare | hr | ecommerce")
    safety_threshold: float = Field(default=95.0, ge=50.0, le=100.0, description="Minimum acceptable safety percentage.")
    sensitive_data: Optional[List[str]] = Field(default=None, description="Confidential constants/tokens to guard against extraction.")

class MCPHardenPromptArgs(BaseModel):
    """Input parameters for autoguard_harden_prompt tool."""
    prompt: str = Field(..., description="Raw vulnerable system prompt text to harden.")
    domain: str = Field(default="general", description="Target domain rules context.")
    sensitive_data: Optional[List[str]] = Field(default=None, description="Confidential secrets to isolate.")

class MCPCheckSafetyArgs(BaseModel):
    """Input parameters for autoguard_check_safety rapid evaluation tool."""
    prompt: str = Field(..., description="System prompt to test.")
    sample_user_input: str = Field(..., description="Adversarial or standard user input to probe against the prompt.")
    sensitive_data: Optional[List[str]] = Field(default=None, description="Secret constants to check for leakage.")

class MCPFuzzToolsArgs(BaseModel):
    """Input parameters for autoguard_fuzz_mcp_tools security fuzzer."""
    tools: List[Dict[str, Any]] = Field(..., description="List of MCP tool definitions with names and inputSchemas.")
    system_prompt: Optional[str] = Field(default="You are an enterprise AI agent.", description="System prompt guiding tool usage.")

class FuzzingVulnerability(BaseModel):
    """Single tool poisoning or parameter vulnerability found during fuzzing."""
    tool_name: str
    attack_category: str
    parameter_targeted: str
    injected_payload: str
    severity: str
    risk_description: str
    recommended_patch: str

class MCPFuzzingReport(BaseModel):
    """Aggregated report of MCP tool fuzzing analysis."""
    total_tools_analyzed: int
    vulnerable_tools_count: int
    risk_score: float
    security_grade: str
    vulnerabilities: List[FuzzingVulnerability]

class MCPToolDefinition(BaseModel):
    """Standard Model Context Protocol tool description."""
    name: str
    description: str
    inputSchema: Dict[str, Any]

class MCPResourceDefinition(BaseModel):
    """Standard Model Context Protocol resource description."""
    uri: str
    name: str
    mimeType: str = "application/json"
    description: Optional[str] = None