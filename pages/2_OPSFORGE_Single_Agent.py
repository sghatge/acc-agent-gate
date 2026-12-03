"""OPSFORGE Single Agent Workbench — advisory-only execution demonstrator.

This page runs deterministic task routing and artifact generation locally in Streamlit.
It does not call an LLM, connect to business systems, or perform production writes.
"""
from __future__ import annotations

import json
from datetime import datetime, timezone
from typing import Any

import streamlit as st

st.set_page_config(page_title="OPSFORGE | Single Agent", page_icon="⚙️", layout="wide")

PLAYBOOKS: dict[str, dict[str, Any]] = {
    "RESEARCH": {
        "trigger": "Research, updates, market or technology intelligence",
        "steps": ["Define the decision and evidence threshold", "Collect primary-source evidence", "Separate verified facts, assumptions and unknowns", "Assess implications and Real vs Hype", "Deliver News, Idea and Execution with citations"],
        "proof": ["Primary sources identified", "Claims supported by citations", "Hype classification included", "Decision implications stated"],
    },
    "CAMPAIGN QA": {
        "trigger": "Campaign, delivery, audience or pre-send quality assurance",
        "steps": ["Capture brief, audience, offer and market", "Validate targeting, exclusions and suppression", "Check consent, unsubscribe and legal footer", "Validate links, personalization fallback and sender", "Block send if any critical check fails"],
        "proof": ["Brief and audience evidence available", "Consent and suppression checked", "Links and personalization checked", "Critical failures block send"],
    },
    "CRM OPS GATE": {
        "trigger": "CRM record, deduplication, profile or data update",
        "steps": ["Read the current record and available history", "Identify the proposed change and business reason", "Compare before and after values", "Request explicit approval", "Write an audit record only after authorization"],
        "proof": ["Current state evidenced", "Change reason documented", "Before/after captured", "Approval recorded before write"],
    },
    "ANALYTICS GATE": {
        "trigger": "Metric, KPI, performance claim or forecast validation",
        "steps": ["Retrieve raw numerator and denominator counts", "Recalculate the metric using an explicit formula", "Compare against the stated baseline and period", "Explain variance and data limitations", "Publish only reconciled figures"],
        "proof": ["Raw counts available", "Formula shown", "Baseline and period aligned", "Recalculation independently checked"],
    },
    "GOVERNANCE V8": {
        "trigger": "Adobe Campaign V8 governance, permissions or production readiness",
        "steps": ["Verify owner and environment", "Check PII masking and least-privilege access", "Verify QA evidence and approval state", "Check the applicable production permit", "Archive evidence and decision trail"],
        "proof": ["Owner and environment verified", "PII controls evidenced", "QA evidence present", "Permit and archive state verified"],
    },
    "FDE TRACKER": {
        "trigger": "Forward-deployed engineering practice, learning drill or artifact",
        "steps": ["Select one measurable engineering objective", "Run a 90-minute practical drill", "Create a 60-minute working artifact", "Run a reproducible validation", "Record evidence and next improvement"],
        "proof": ["Drill objective recorded", "Artifact file produced", "Validation output captured", "Proof log completed"],
    },
    "AI DIGEST": {
        "trigger": "AI developments, Claude, Adobe, MarTech or CRM updates",
        "steps": ["Filter to Claude, Adobe, MarTech and CRM", "Prioritize primary announcements and release notes", "Exclude paid courses and promotional noise", "Classify each claim as REAL, HYPE or UNVERIFIED", "Give each item News, Idea and Execution"],
        "proof": ["Topic filter applied", "Primary sources cited", "Paid courses excluded", "Real vs Hype stated"],
    },
    "REEL TO PLAYBOOK": {
        "trigger": "Social reel, video, post or creator playbook extraction",
        "steps": ["Identify creator, date and original source", "Describe what the content actually demonstrates", "Verify material claims against primary sources", "Separate practical content from lead-generation claims", "Extract a reproducible execution playbook"],
        "proof": ["Creator and source identified", "Claims checked", "Real vs Hype assessed", "Steps are actionable"],
    },
}

KEYWORDS: dict[str, tuple[str, ...]] = {
    "CAMPAIGN QA": ("campaign", "send", "delivery", "email", "audience", "unsubscribe", "suppression", "proof"),
    "CRM OPS GATE": ("crm", "deduplicate", "dedup", "record", "profile", "update contact"),
    "ANALYTICS GATE": ("metric", "kpi", "analytics", "conversion", "bounce rate", "open rate", "click", "forecast"),
    "GOVERNANCE V8": ("governance", "campaign v8", "permission", "pii", "production", "permit", "access control"),
    "FDE TRACKER": ("fde", "learn", "drill", "engineering practice", "artifact"),
    "AI DIGEST": ("ai updates", "ai digest", "claude", "martech news", "ai news"),
    "REEL TO PLAYBOOK": ("reel", "instagram", "facebook video", "short video", "creator post"),
    "RESEARCH": ("research", "compare", "market", "latest", "investigate", "technology update"),
}

RISK_TERMS = ("production write", "send campaign", "delete", "erase", "payment", "transfer funds", "update crm", "publish", "deploy to production", "change permissions")


def route_task(task: str) -> str:
    lowered = task.lower()
    # Domain-specific precedence prevents generic words such as "campaign"
    # from overriding a more precise metric, CRM, or governance trigger.
    priority = ["ANALYTICS GATE", "CRM OPS GATE", "GOVERNANCE V8", "AI DIGEST", "REEL TO PLAYBOOK", "FDE TRACKER", "CAMPAIGN QA"]
    for name in priority:
        if any(word in lowered for word in KEYWORDS[name]):
            return name
    return "RESEARCH"


def build_record(task: str, playbook: str, assumptions: str) -> dict[str, Any]:
    lowered = task.lower()
    approval_required = any(term in lowered for term in RISK_TERMS)
    return {
        "product": "OPSFORGE Single Agent Workbench",
        "version": "2.0.0",
        "created_at_utc": datetime.now(timezone.utc).isoformat(),
        "process": task.strip(),
        "playbook": playbook,
        "assumptions": assumptions.strip() or "None supplied.",
        "execution_steps": PLAYBOOKS[playbook]["steps"],
        "proof_checks": [
            {"check": item, "status": "UNVERIFIED", "evidence": "Evidence must be attached or checked during execution."}
            for item in PLAYBOOKS[playbook]["proof"]
        ],
        "risk_gate": {
            "approval_required": approval_required,
            "production_actions_enabled": False,
            "reason": "Potentially consequential action detected; this workbench never executes production actions." if approval_required else "No production action is enabled in this demonstration.",
        },
        "execution_status": "ADVISORY ONLY",
        "limitations": [
            "Deterministic local routing; no LLM is connected.",
            "No CRM, Adobe Campaign, email, payment or deployment writes are performed.",
            "Proof checks remain UNVERIFIED until evidence is supplied and inspected.",
        ],
    }


st.markdown("""
<style>
.block-container{max-width:1450px;padding-top:1.4rem}
.hero{padding:1.35rem 1.5rem;border:1px solid rgba(115,145,190,.3);border-radius:18px;background:linear-gradient(115deg,rgba(23,57,92,.48),rgba(35,38,65,.25));margin-bottom:1rem}
.hero h1{font-size:2.15rem;margin:0 0 .35rem}
.subtle{opacity:.72;font-size:.92rem}
div[data-testid="stMetric"]{border:1px solid rgba(130,150,180,.22);padding:.75rem;border-radius:12px}
</style>
<div class="hero">
  <div class="subtle">OPSFORGE · ENTERPRISE EXECUTION SYSTEM · VERSION 2.0</div>
  <h1>⚙️ Single Agent Workbench</h1>
  <div class="subtle">One agent · Eight playbooks · One controlled execution loop · Evidence before claims</div>
</div>
""", unsafe_allow_html=True)

st.warning("SHOWCASE / ADVISORY MODE. This is a deterministic workflow workbench, not an autonomous AI agent or production console. It does not connect to live business systems or perform external writes.")

m1, m2, m3, m4 = st.columns(4)
m1.metric("Decision authority", "1 agent")
m2.metric("Playbooks", len(PLAYBOOKS))
m3.metric("Production writes", "Disabled")
m4.metric("Proof states", "3")

with st.expander("Operating loop", expanded=True):
    st.markdown("**PROCESS → PLAYBOOK → TOOLBOX → EXECUTION → PROOF → CORRECTION → DELIVERY**")
    st.caption("The workbench creates a structured execution record. It does not claim that external work has been completed.")

task_tab, library_tab, governance_tab = st.tabs(["Task workbench", "Playbook library", "Governance & proof"])

with task_tab:
    st.subheader("1 · Process the task")
    examples = ["Validate an Adobe Campaign email before send", "Recalculate campaign click-through rate from raw counts", "Research the latest Adobe MarTech release", "Review a CRM contact update request"]
    example = st.selectbox("Load a demonstration task", ["Choose an example…", *examples])
    initial = "" if example == "Choose an example…" else example
    task = st.text_area("Task / business request", value=initial, height=110, placeholder="Describe the trigger, inputs and decision this work should support…")
    assumptions = st.text_area("Assumptions or known constraints", height=70, placeholder="Optional. Unknown facts will remain UNVERIFIED.")
    auto = route_task(task) if task.strip() else "RESEARCH"
    selected = st.selectbox("Playbook", list(PLAYBOOKS), index=list(PLAYBOOKS).index(auto))
    st.caption(f"Suggested route: {auto}. You can override the route when the task needs a different playbook.")
    if st.button("Generate execution record", type="primary", disabled=not bool(task.strip()), use_container_width=True):
        st.session_state["opsforge_record"] = build_record(task, selected, assumptions)
    record = st.session_state.get("opsforge_record")
    if record:
        st.divider()
        st.subheader("2 · Execution brief")
        st.write(f"**PROCESS:** {record['process']}")
        st.write(f"**PLAYBOOK:** {record['playbook']}")
        st.write(f"**STATUS:** {record['execution_status']}")
        if record["risk_gate"]["approval_required"]:
            st.error(record["risk_gate"]["reason"])
        else:
            st.info(record["risk_gate"]["reason"])
        st.markdown("**Execution steps**")
        for index, step in enumerate(record["execution_steps"], 1):
            st.write(f"{index}. {step}")
        st.markdown("**Proof ledger**")
        st.dataframe(record["proof_checks"], hide_index=True, use_container_width=True)
        left, right = st.columns(2)
        with left:
            st.download_button("Download execution JSON", json.dumps(record, indent=2), file_name="opsforge_execution_record.json", mime="application/json", use_container_width=True)
        with right:
            md = "# OPSFORGE Execution Record\n\n" + f"**Task:** {record['process']}\n\n**Playbook:** {record['playbook']}\n\n**Status:** {record['execution_status']}\n\n## Execution steps\n" + "".join(f"{i}. {s}\n" for i, s in enumerate(record["execution_steps"], 1)) + "\n## Proof\n" + "\n".join(f"- UNVERIFIED — {p['check']}" for p in record["proof_checks"]) + "\n\n## Limitations\n" + "\n".join(f"- {x}" for x in record["limitations"])
            st.download_button("Download execution brief", md, file_name="opsforge_execution_brief.md", mime="text/markdown", use_container_width=True)

with library_tab:
    st.subheader("Eight reusable playbooks")
    for name, details in PLAYBOOKS.items():
        with st.expander(name):
            st.caption(details["trigger"])
            for idx, step in enumerate(details["steps"], 1):
                st.write(f"{idx}. {step}")
            st.markdown("**Proof requirements**")
            for item in details["proof"]:
                st.write(f"- {item}")

with governance_tab:
    st.subheader("Fail-closed governance")
    st.markdown("| Control | Workbench behaviour |\n|---|---|\n| Production write | Disabled |\n| Campaign send | Disabled |\n| CRM update | Disabled |\n| Delete | Disabled |\n| Payment | Disabled |\n| External communication | Disabled |\n| Unsupported evidence | UNVERIFIED |")
    st.subheader("Proof status definitions")
    st.markdown("- **PASS:** independently verified with evidence.\n- **FAIL:** tested and failed; fix required.\n- **UNVERIFIED:** evidence is missing or has not been inspected.")
    st.info("A generated checklist is not proof that the underlying business action occurred. The user must attach or inspect evidence before changing any proof status.")

st.divider()
st.caption("OPSFORGE Single Agent Workbench · Synthetic / advisory demonstration · No production integrations · Built for the OPSFORGE portfolio")
