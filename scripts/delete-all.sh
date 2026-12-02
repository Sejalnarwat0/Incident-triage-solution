#!/bin/bash
# delete-all.sh — Remove all incident triage resources in reverse import order
# Usage: chmod +x scripts/delete-all.sh && ./scripts/delete-all.sh

source venv/Scripts/activate

echo "============================================================"
echo "  Incident Triage — Delete All Resources"
echo "============================================================"

# Remove in reverse order (agents first, then flow, then tools, then KB)

echo ""
echo "[1/7] Removing coordinator agent..."
orchestrate agents remove -n incident_triage_coordinator --kind native || true

echo ""
echo "[2/7] Removing orchestration flow..."
orchestrate tools remove -n incident_triage_orchestration || true

echo ""
echo "[3/7] Removing specialist agents..."
orchestrate agents remove -n summary_specialist --kind native || true
orchestrate agents remove -n remediation_engineer --kind native || true
orchestrate agents remove -n runbook_specialist --kind native || true
orchestrate agents remove -n first_responder --kind native || true

echo ""
echo "[4/7] Removing tools..."
orchestrate tools remove -n update_support_ticket || true
orchestrate tools remove -n query_support_ticket || true
orchestrate tools remove -n execute_remediation_action || true
orchestrate tools remove -n create_support_ticket || true

echo ""
echo "[5/7] Removing knowledge base..."
orchestrate knowledge-bases remove -n incident_runbooks || true

echo ""
echo "============================================================"
echo "  All resources removed."
echo "============================================================"
