import json
import os
from datetime import datetime


# CONFIGURATION & CONSTANTS
DATA_FILE = "mock_cloud_data.json"
REPORT_FILE = "Cloud_Audit_Report.md"

# FIPPA Compliance: Data must reside in Canadian servers
APPROVED_CANADIAN_REGIONS = ["canadacentral", "canadaeast", "ca-central-1"]


# HELPER: AUTO-GENERATE MOCK DATA
def ensure_mock_data_exists():
    """Creates a mock JSON file if one doesn't exist for easy portfolio testing."""
    if os.path.exists(DATA_FILE):
        return

    mock_data = [
        {"resource_id": "vm-web-prod-01", "type": "VirtualMachine", "region": "canadacentral", "status": "Running", "monthly_cost": 150.00},
        {"resource_id": "disk-old-backup-2024", "type": "ManagedDisk", "region": "canadacentral", "status": "Unattached", "monthly_cost": 45.00},
        {"resource_id": "db-customer-profiles", "type": "SQLDatabase", "region": "westus", "status": "Running", "monthly_cost": 420.00},
        {"resource_id": "ip-dev-sandbox-04", "type": "PublicIP", "region": "canadaeast", "status": "Unattached", "monthly_cost": 12.50},
        {"resource_id": "st-hr-analytics-archive", "type": "StorageAccount", "region": "uk-south", "status": "Running", "monthly_cost": 85.00},
        {"resource_id": "vm-test-weekend-02", "type": "VirtualMachine", "region": "canadacentral", "status": "Stopped", "monthly_cost": 0.00}
    ]
    
    with open(DATA_FILE, 'w') as f:
        json.dump(mock_data, f, indent=4)
    print(f"[*] Auto-generated mock data file: {DATA_FILE}")

# CORE LOGIC: ANALYZE ENVIRONMENT

def analyze_cloud_environment():
    """Reads the cloud data and flags waste and compliance risks."""
    print(">> Initializing BC Cloud Compliance & Cost Sentinel...")
    
    try:
        with open(DATA_FILE, 'r') as f:
            resources = json.load(f)
    except FileNotFoundError:
        print(f"[!] ERROR: Could not find {DATA_FILE}.")
        return None
    except json.JSONDecodeError:
        print(f"[!] ERROR: {DATA_FILE} is corrupted or invalid JSON.")
        return None

    wasted_money = 0.0
    waste_items = []
    compliance_risks = []
    
    # Scan every resource in the environment
    for item in resources:
        name = item.get("resource_id", "Unknown")
        res_type = item.get("type", "Unknown")
        region = item.get("region", "Unknown")
        status = item.get("status", "Unknown")
        cost = item.get("monthly_cost", 0.0)
        
        # RULE 1: Cost Optimization (Find orphaned disks and IPs)
        if status == "Unattached":
            waste_items.append({"name": name, "type": res_type, "cost": cost})
            wasted_money += cost
            
        # RULE 2: Data Residency / FIPPA Compliance
        if region not in APPROVED_CANADIAN_REGIONS:
            compliance_risks.append({"name": name, "type": res_type, "region": region})

    return {
        "waste_items": waste_items,
        "total_savings": wasted_money,
        "compliance_risks": compliance_risks,
        "total_scanned": len(resources)
    }

# REPORTING: GENERATE MARKDOWN

def generate_markdown_report(audit_results):
    """Creates a professional Markdown report for IT Management."""
    if not audit_results:
        return

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    with open(REPORT_FILE, 'w', encoding='utf-8') as f:
        f.write(f"# ☁️ Cloud Optimization & Compliance Report\n")
        f.write(f"**Audit Date:** {timestamp}\n")
        f.write(f"**Resources Scanned:** {audit_results['total_scanned']}\n\n")
        
        f.write(f"## Cost Optimization Opportunities\n")
        if audit_results['waste_items']:
            f.write(f"> **Total Potential Monthly Savings: ${audit_results['total_savings']:.2f}**\n\n")
            f.write("| Resource ID | Type | Monthly Wasted Cost |\n")
            f.write("|-------------|------|---------------------|\n")
            for item in audit_results['waste_items']:
                f.write(f"| `{item['name']}` | {item['type']} | ${item['cost']:.2f} |\n")
        else:
            f.write(" No unattached or wasted resources found.\n")
            
        f.write(f"\n## Data Residency & FIPPA Risks\n")
        f.write("*Note: Public sector data must reside in approved Canadian regions.*\n\n")
        
        if audit_results['compliance_risks']:
            f.write("| Resource ID | Type | Flagged Region |\n")
            f.write("|-------------|------|----------------|\n")
            for risk in audit_results['compliance_risks']:
                f.write(f"| `{risk['name']}` | {risk['type']} | **{risk['region']}** |\n")
        else:
            f.write(" All resources are securely hosted within Canadian boundaries.\n")

    print(f">> Audit Complete! Report generated: {REPORT_FILE}")

# MAIN EXECUTION
if __name__ == "__main__":
    ensure_mock_data_exists()
    results = analyze_cloud_environment()
    if results:
        generate_markdown_report(results)
