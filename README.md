# ENAFOR AI-Enhanced SIEM/SOAR Security Pipeline

[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![Docker](https://img.shields.io/badge/docker-required-blue.svg)](https://www.docker.com/)
[![MITRE ATT&CK](https://img.shields.io/badge/MITRE-ATT%26CK-red.svg)](https://attack.mitre.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

> **Internship Project @ ENAFOR Algeria, Hassi Messaoud**
>
> AI-powered security monitoring and threat detection pipeline integrating ML anomaly detection with existing SIEM/SOAR infrastructure.

---

## 🎯 Project Overview

This project implements an **AI-enhanced security operations pipeline** for ENAFOR's existing SIEM/SOAR infrastructure in Hassi Messaoud, Algeria. The solution combines machine learning-based anomaly detection with adversary simulation capabilities to strengthen enterprise security posture.

### Research Themes Addressed

| Theme                                        | Focus Area                                                               | Implementation                                             |
| -------------------------------------------- | ------------------------------------------------------------------------ | ---------------------------------------------------------- |
| **AI Monitoring, Control & Red-Teaming**     | Stress-test AI behaviors, reveal blindspots, automated anomaly detection | CALDERA adversary simulation + ML monitoring pipeline      |
| **AI-Assisted Cybersecurity Tools**          | ML-based threat detection, pattern recognition, anomaly detection        | Isolation Forest on Wazuh alerts, automated classification |
| **Secure AI Deployment & Defense Hardening** | ML pipeline security, data privacy, model hardening                      | Containerized deployment, SSL/TLS, least-privilege access  |

### Key Capabilities

- 🔍 **Real-time Log Analysis**: Wazuh agents collect Windows/Linux endpoint telemetry
- 🤖 **ML Anomaly Detection**: Isolation Forest algorithm identifies suspicious patterns
- 🎭 **Red Team Simulation**: CALDERA executes MITRE ATT&CK techniques for testing
- 🚨 **Automated Response**: TheHive SOAR platform for incident management
- 📊 **Synthetic Dataset Pipeline**: CIC-IDS-2017 + UNSW-NB15 for model training

---

## 🏗️ Architecture

```
┌─────────────────────────────────────────────────────────────────────────────────┐
│                    ENAFOR SECURITY OPERATIONS CENTER                             │
│                      Hassi Messaoud, Algeria                                     │
├─────────────────────────────────────────────────────────────────────────────────┤
│                                                                                  │
│  ┌─────────────────────────────────────────────────────────────────────────┐    │
│  │                     DATA COLLECTION LAYER                                │    │
│  │  ┌─────────────┐   ┌─────────────┐   ┌─────────────┐   ┌─────────────┐  │    │
│  │  │  Windows    │   │   Linux     │   │  Network    │   │  FortiGate  │  │    │
│  │  │  + Sysmon   │   │   Servers   │   │  Devices    │   │  Firewall   │  │    │
│  │  │  + Wazuh    │   │  + Wazuh    │   │             │   │             │  │    │
│  │  └──────┬──────┘   └──────┬──────┘   └──────┬──────┘   └──────┬──────┘  │    │
│  └─────────┼─────────────────┼─────────────────┼─────────────────┼─────────┘    │
│            └─────────────────┴────────┬────────┴─────────────────┘               │
│                                       ▼                                          │
│  ┌─────────────────────────────────────────────────────────────────────────┐    │
│  │                           WAZUH SIEM STACK                               │    │
│  │  ┌─────────────────┐  ┌─────────────────┐  ┌─────────────────┐          │    │
│  │  │  Wazuh Manager  │  │  Wazuh Indexer  │  │ Wazuh Dashboard │          │    │
│  │  │   :1514-1515    │  │     :9200       │  │     :443        │          │    │
│  │  └────────┬────────┘  └────────┬────────┘  └─────────────────┘          │    │
│  └───────────┼────────────────────┼────────────────────────────────────────┘    │
│              │                    │                                              │
│              │                    ▼                                              │
│  ┌───────────┴──────────────────────────────────────────────────────────────┐   │
│  │                    ★ ML ANOMALY DETECTION ENGINE ★                        │   │
│  │                                                                           │   │
│  │   ┌─────────────┐   ┌─────────────┐   ┌─────────────────────────────┐    │   │
│  │   │ Query Wazuh │ → │  Isolation  │ → │    Anomaly Classification   │    │   │
│  │   │   Indexer   │   │   Forest    │   │ (0=Normal, 1=Anomaly)       │    │   │
│  │   └─────────────┘   └─────────────┘   └─────────────────────────────┘    │   │
│  │   Scripts: anomaly_detection.py, forward_to_thehive.py                    │   │
│  └───────────────────────────────────┬──────────────────────────────────────┘   │
│                                      ▼                                           │
│  ┌─────────────────────────────────────────────────────────────────────────┐    │
│  │                         THEHIVE SOAR PLATFORM                            │    │
│  │   ┌─────────────────┐  ┌─────────────────┐  ┌─────────────────┐         │    │
│  │   │  Alert Inbox    │  │  Case Manager   │  │  Playbooks      │         │    │
│  │   │     :9000       │  │                 │  │                 │         │    │
│  │   └─────────────────┘  └─────────────────┘  └─────────────────┘         │    │
│  └─────────────────────────────────────────────────────────────────────────┘    │
│                                                                                  │
│  ┌─────────────────────────────────────────────────────────────────────────┐    │
│  │                    CALDERA RED TEAM FRAMEWORK                            │    │
│  │   ┌─────────────────┐  ┌─────────────────┐  ┌─────────────────┐         │    │
│  │   │  C2 Server      │  │  Sandcat Agent  │  │  ATT&CK TTPs    │         │    │
│  │   │     :8888       │  │                 │  │  Simulation     │         │    │
│  │   └─────────────────┘  └─────────────────┘  └─────────────────┘         │    │
│  └─────────────────────────────────────────────────────────────────────────┘    │
│                                                                                  │
└─────────────────────────────────────────────────────────────────────────────────┘
```

---

## 📋 Project Actions & Goals

### Actions Completed

| #   | Action                                                       | Status | Evidence                                               |
| --- | ------------------------------------------------------------ | ------ | ------------------------------------------------------ |
| 1   | Inventory and analyze enterprise datasets (synthetic copies) | ✅     | `dataset project/` - CIC-IDS-2017 + UNSW-NB15 analysis |
| 2   | Generate synthetic mock data with clean, versioned datasets  | ✅     | 7.6M+ records processed, Parquet format                |
| 3   | Select/adapt ML models (feature engineering, training)       | ✅     | Random Forest (90.65% accuracy) + Isolation Forest     |
| 4   | Validate models with robustness tests                        | ✅     | Cross-validation, 36 attack categories                 |
| 5   | Design secure deployment architecture                        | ✅     | Docker containers, SSL/TLS, secrets management         |
| 6   | Integrate AI with SIEM/SOAR workflows                        | ✅     | Wazuh → ML → TheHive pipeline                          |
| 7   | Harden surrounding systems                                   | ✅     | Sysmon config (50+ ATT&CK techniques)                  |
| 8   | Produce documentation and runbooks                           | ✅     | README.md, OVERVIEW.md, deployment guide               |

### Goals Achieved

| #   | Goal                                   | Metric                               |
| --- | -------------------------------------- | ------------------------------------ |
| 1   | Working AI model on synthetic datasets | 90.65% accuracy, 0.9718 ROC-AUC      |
| 2   | Secure deployment pipeline             | Containerized, SSL/TLS enabled       |
| 3   | SIEM/SOAR integration                  | Automated Wazuh → TheHive forwarding |
| 4   | Adversarial resistance                 | CALDERA red team validation          |
| 5   | Documented, repeatable processes       | Full runbook below                   |

---

## 📦 Components

| Component           | Version | Purpose                         | Port(s)                    |
| ------------------- | ------- | ------------------------------- | -------------------------- |
| **Wazuh Manager**   | 4.14.1  | Log collection, rule processing | 1514, 1515, 514/udp, 55000 |
| **Wazuh Indexer**   | 4.14.1  | Log storage (OpenSearch)        | 9200                       |
| **Wazuh Dashboard** | 4.14.1  | Visualization                   | 443                        |
| **TheHive**         | Latest  | SOAR platform                   | 9000                       |
| **Elasticsearch**   | 7.17.10 | TheHive backend                 | 9201                       |
| **CALDERA**         | 5.x     | Red team framework              | 8888                       |
| **Sysmon**          | Latest  | Windows telemetry               | N/A                        |

---

## 🚀 Complete Implementation Workflow

### Prerequisites

```powershell
# Required software
- Windows 10/11 or Windows Server
- Docker Desktop with WSL2 enabled
- Python 3.8+
- Git
- 8GB+ RAM, 50GB+ disk space
```

### Step 1: Clone the Repository

```powershell
git clone https://github.com/Bendaoud-Bilal/enafor_siem-soar_ai_pipeline.git
cd enafor_siem-soar_ai_pipeline
```

### Step 2: Deploy Wazuh SIEM Stack

```powershell
# Navigate to Wazuh single-node deployment
cd wazuh-docker\single-node

# Generate SSL certificates (first time only)
docker-compose -f generate-indexer-certs.yml run --rm generator

# Start Wazuh stack (wait 3-5 minutes)
docker-compose up -d

# Verify containers are running
docker-compose ps
```

**Access Wazuh Dashboard:** https://localhost:443

- Username: `admin`
- Password: `SecretPassword`

### Step 3: Deploy TheHive SOAR Platform

```powershell
# Navigate to TheHive directory
cd ..\..\thehive

# Start TheHive + Elasticsearch
docker-compose up -d

# Verify containers
docker-compose ps
```

**Access TheHive:** http://localhost:9000

- Default: `admin@thehive.local` / `secret`

### Step 4: Install Wazuh Agent on Windows Endpoints

```powershell
# Install the Wazuh agent MSI
msiexec /i wazuh-agent-4.14.1-1.msi /q WAZUH_MANAGER="localhost"

# Start the agent service
NET START WazuhSvc

# Verify agent is running
sc query WazuhSvc
```

### Step 5: Install and Configure Sysmon

```powershell
# Navigate to Sysmon directory
cd Sysmon

# Download Sysmon from Microsoft (if not present)
# https://docs.microsoft.com/en-us/sysinternals/downloads/sysmon

# Install with MITRE ATT&CK-mapped configuration
.\sysmon64.exe -accepteula -i sysmonconfig.xml

# Verify Sysmon is running
sc query Sysmon64
```

### Step 6: Start CALDERA Red Team Framework

```powershell
# Navigate to CALDERA directory
cd caldera

# Activate the pre-configured virtual environment
.\venv\Scripts\activate

# Start CALDERA server (no --build flag needed)
python server.py --insecure
```

**Access CALDERA:** http://localhost:8888

- Red Team: `admin` / `admin`
- Blue Team: `blue` / `admin`

> **Note:** The Go version warning can be ignored - pre-built agents are included.

### Step 7: Run ML Anomaly Detection

```powershell
# Return to project root
cd ..

# Install Python dependencies (if not using venv)
pip install opensearch-py pandas pyod

# Run anomaly detection on Wazuh alerts
# Script: anomaly_detection.py
python anomaly_detection.py

# Output: anomaly_results.csv
```

### Step 8: Forward Anomalies to TheHive

```powershell
# Update API key in forward_to_thehive.py first
# Get API key from TheHive: User Settings → API Keys

# Run the forwarder
# Script: forward_to_thehive.py
python forward_to_thehive.py
```

### Step 9: Execute Red Team Simulation

1. Open CALDERA: http://localhost:8888
2. Navigate to **Agents** → Deploy a Sandcat agent on target
3. Navigate to **Operations** → Create new operation
4. Select an adversary profile (e.g., "Discovery")
5. Run the operation
6. Monitor alerts in Wazuh Dashboard

### Step 10: Verify End-to-End Pipeline

```powershell
# Check all services are running
docker ps

# Expected containers:
# - single-node-wazuh.manager-1
# - single-node-wazuh.indexer-1
# - single-node-wazuh.dashboard-1
# - thehive-elasticsearch-1
# - thehive-thehive-1

# Check ports are listening
netstat -an | findstr "443 9000 9200 8888 1514"
```

---

## 📁 Project Structure

```
enafor_siem-soar_ai_pipeline/
├── README.md                    # This file
├── OVERVIEW.md                  # Detailed project analysis
├── anomaly_detection.py         # ML detection script
├── forward_to_thehive.py        # SOAR integration script
├── anomaly_results.csv          # Detection output
├── root-ca.pem                  # SSL certificate
├── wazuh-agent-4.14.1-1.msi     # Windows agent installer
│
├── wazuh-docker/                # Wazuh SIEM deployment
│   └── single-node/
│       ├── docker-compose.yml
│       ├── generate-indexer-certs.yml
│       └── config/
│
├── thehive/                     # TheHive SOAR deployment
│   └── docker-compose.yml
│
├── caldera/                     # MITRE CALDERA framework
│   ├── server.py
│   ├── requirements.txt
│   ├── venv/                    # Pre-configured Python venv
│   ├── conf/
│   │   ├── default.yml
│   │   └── local.yml
│   └── plugins/
│       ├── sandcat/             # Go-based agent
│       ├── stockpile/           # ATT&CK abilities
│       └── magma/               # Vue.js UI (pre-built)
│
├── Sysmon/                      # Windows endpoint config
│   └── sysmonconfig.xml         # 50+ ATT&CK techniques
│
└── dataset project/             # ML model training
    ├── dataset project-README.md
    └── dataset project-overview.md
```

---

## 🔧 Configuration Reference

### Wazuh Credentials

| Service         | Username  | Password          |
| --------------- | --------- | ----------------- |
| Wazuh Indexer   | admin     | SecretPassword    |
| Wazuh API       | wazuh-wui | MyS3cr37P450r.\*- |
| Wazuh Dashboard | admin     | SecretPassword    |

### CALDERA Credentials

| Role      | Username | Password |
| --------- | -------- | -------- |
| Red Team  | admin    | admin    |
| Blue Team | blue     | admin    |

### API Endpoints

| Service       | Endpoint                  | Auth       |
| ------------- | ------------------------- | ---------- |
| Wazuh Indexer | https://localhost:9200    | Basic Auth |
| Wazuh API     | https://localhost:55000   | Basic Auth |
| TheHive       | http://localhost:9000/api | API Key    |
| CALDERA       | http://localhost:8888/api | API Key    |

---

## 🐛 Troubleshooting

### CALDERA Won't Start

```powershell
# Use the pre-configured venv
cd caldera
.\venv\Scripts\activate
python server.py --insecure

# Don't use --build flag (Vue UI is pre-built)
```

### Wazuh Agent Not Connecting

```powershell
# Check agent service
sc query WazuhSvc

# Test connectivity to manager
Test-NetConnection -ComputerName localhost -Port 1514

# Check agent logs
Get-Content "C:\Program Files (x86)\ossec-agent\ossec.log" -Tail 50
```

### TheHive API 401 Error

1. Login to TheHive: http://localhost:9000
2. Go to User Settings → API Keys
3. Generate new API key
4. Update `forward_to_thehive.py` with new key

### Docker Containers Failing

```powershell
# Check container logs
docker logs single-node-wazuh.manager-1

# Ensure enough resources
docker system df
docker stats
```

---

## 📚 Dataset Project Reference

The ML model was trained on synthetic datasets based on:

| Dataset      | Records | Attack Categories                             |
| ------------ | ------- | --------------------------------------------- |
| CIC-IDS-2017 | ~2.8M   | DDoS, DoS, PortScan, Brute Force, Web Attacks |
| UNSW-NB15    | ~2.5M   | Fuzzers, Exploits, Reconnaissance, Backdoors  |

**Model Performance:**

- Test Accuracy: **90.65%**
- ROC-AUC: **0.9718**
- Features: 16 (flow duration, byte count, protocol encoding)

See `dataset project/` for full analysis.

---

## 👤 Author

**Bendaoud Bilal**

Internship @ ENAFOR Algeria, Hassi Messaoud

---

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

## 🔗 References

- [Wazuh Documentation](https://documentation.wazuh.com/)
- [TheHive Project](https://thehive-project.org/)
- [MITRE CALDERA](https://caldera.mitre.org/)
- [MITRE ATT&CK Framework](https://attack.mitre.org/)
- [CIC-IDS-2017 Dataset](https://www.unb.ca/cic/datasets/ids-2017.html)
- [UNSW-NB15 Dataset](https://research.unsw.edu.au/projects/unsw-nb15-dataset)
