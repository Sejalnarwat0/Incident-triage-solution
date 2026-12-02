#!/bin/bash
# import-all.sh — Import all incident triage resources in dependency order
# Usage: chmod +x scripts/import-all.sh && ./scripts/import-all.sh

set -e

# Activate venv
source venv/Scripts/activate

echo "============================================================"
echo "  Incident Triage — Import All Resources"
echo "============================================================"

# Step 1: Knowledge Base
echo ""
echo "[1/7] Importing knowledge base: incident_runbooks..."
orchestrate knowledge-bases import -f knowledge-bases/incident_runbooks.yaml
echo "      Waiting for knowledge base indexing..."
sleep 10
orchestrate knowledge-bases status -n incident_runbooks || true

# Step 2: Python Tools
echo ""
echo "[2/9] Importing tool: create_support_ticket..."
orchestrate tools import -k python -f tools/create_support_ticket.py

echo ""
echo "[3/9] Importing tool: execute_remediation_action..."
orchestrate tools import -k python -f tools/execute_remediation_action.py

echo ""
echo "[4/9] Importing tool: query_support_ticket..."
orchestrate tools import -k python -f tools/query_support_ticket.py

echo ""
echo "[5/9] Importing tool: update_support_ticket..."
orchestrate tools import -k python -f tools/update_support_ticket.py

# Step 3: Specialist Agents (must be imported before the flow references them)
echo ""
echo "[6/9] Importing specialist agents..."
orchestrate agents import -f agents/first_responder.yaml
orchestrate agents import -f agents/runbook_specialist.yaml
orchestrate agents import -f agents/remediation_engineer.yaml
orchestrate agents import -f agents/summary_specialist.yaml

# Step 4: Orchestration Flow
echo ""
echo "[7/9] Importing orchestration flow: incident_triage_orchestration..."
orchestrate tools import -k flow -f tools/incident_triage_orchestration.py

# Step 5: Coordinator Agent (depends on all tools and the flow)
echo ""
echo "[8/9] Importing coordinator agent: incident_triage_coordinator..."
orchestrate agents import -f agents/incident_triage_coordinator.yaml

echo ""
echo "============================================================"
echo "  All resources imported successfully."
echo "============================================================"
echo ""
echo "To test, chat with the incident_triage_coordinator agent using:"
echo "  New incident:   'VPN connection failed for multiple users. Network. Remote operations team is blocked.'"
echo "  Ticket query:   'What is the status of ticket TKT-DEMO01?'"
echo "  Ticket update:  'Close ticket TKT-DEMO03 — set status to Resolved.'"
