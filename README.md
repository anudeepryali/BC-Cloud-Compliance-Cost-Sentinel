# ☁️ BC Cloud Compliance Cost Sentinel 


**An automated Python auditing tool designed to optimize cloud budgets and enforce British Columbia data sovereignty (FIPPA) requirements.**



## Project Overview
In modern cloud environments, resources are often spun up for testing and forgotten, leading to thousands of dollars in wasted IT budget. Furthermore, for public sector and health-tech organizations in British Columbia, hosting data outside of Canada is a direct violation of the **Freedom of Information and Protection of Privacy Act (FOIPPA/FIPPA)**.

This Python automation acts as a continuous auditing sentinel. It parses cloud environment data to identify orphaned resources (wasting money) and flags any infrastructure deployed outside of approved Canadian data centers (compliance risk), outputting a clean Markdown report for IT leadership.

## Key Features
* **Financial Waste Detection:** Automatically identifies unattached Managed Disks and unused Public IPs.
* **Data Residency Auditing:** Scans the deployment `region` of all databases and storage accounts, flagging any non-Canadian hosting locations.
* **Automated Reporting:** Generates a clean, timestamped `Cloud_Audit_Report.md` file that can be attached directly to Jira or ServiceNow tickets.
* **Zero-Config Testing:** Includes a self-generating mock data engine so the script can be tested and reviewed without requiring live Azure/AWS API credentials.

## Technology Stack
* **Language:** Python 3.x
* **Data Processing:** `json`
* **Output Generation:** Markdown (`.md`)
* **Concepts:** Cloud Optimization (FinOps), IT Compliance, Infrastructure Auditing

## How to Run (Local Testing)
This project includes a mock data generator, making it incredibly easy to test on any local machine.

1. Clone the repository:
   ```bash
   git clone [https://github.com/anudeepryali/BC-Cloud-Compliance-Cost-Sentinel.git](https://github.com/anudeepryali/BC-Cloud-Compliance-Cost-Sentinel.git)  
   
2. Navigate to the directory:
   cd BC-Cloud-Sentinel
   
3. Execute the script:
   python cloud_sentinel.py
   
The script will automatically generate mock_cloud_data.json and output the results into a newly created Cloud_Audit_Report.md file.

## 📊 Example Output Report
When executed, the script generates a report formatted like this:
* Cost Optimization Opportunities
  Total Potential Monthly Savings: $57.50
  <img width="484" height="258" alt="image" src="https://github.com/user-attachments/assets/2a39956d-920e-4719-b626-ba91c8b9cc7f" />

* Data Residency & FIPPA RisksNote: 
  Public sector data must reside in approved Canadian regions.
  <img width="429" height="242" alt="image" src="https://github.com/user-attachments/assets/3f35018c-813c-4a3c-9e7b-5a1a58e20a38" />

Created by Anudeep Ryali - Open to IT Support and System Administration roles.
