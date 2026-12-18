<!-- ====================================================== -->
<!--                 ZENTRIX ANIMATED README                -->
<!-- ====================================================== -->

<div align="center">
<p align="center">
  <img src="static/logo.png" width="150" alt="ZENTRIX Logo">
</p>
<img src="https://readme-typing-svg.demolab.com?font=Orbitron&weight=900&size=38&duration=1800&pause=700&color=00E5FF&center=true&vCenter=true&width=700&height=80&lines=ZENTRIX;CYBER+DEFENSE+SYSTEM;THREAT+INTELLIGENCE" alt="Animated ZENTRIX title">

<img src="https://readme-typing-svg.demolab.com?font=Share+Tech+Mono&size=19&duration=2200&pause=700&color=00E6B8&center=true&vCenter=true&width=700&height=50&lines=SEE+THREATS.+STOP+ATTACKS.+STAY+SECURE.;SMART+CYBERSECURITY+PLATFORM.;YOUR+DIGITAL+DEFENSE+STARTS+HERE." alt="Animated ZENTRIX tagline">

<img src="https://capsule-render.vercel.app/api?type=rect&color=0:020617,50:063B65,100:020617&height=5&section=header" width="100%">

<img src="https://img.shields.io/badge/PYTHON-3.10%2B-00D9FF?style=for-the-badge&logo=python&logoColor=white">
<img src="https://img.shields.io/badge/FLASK-WEB%20FRAMEWORK-477BFF?style=for-the-badge&logo=flask&logoColor=white">
<img src="https://img.shields.io/badge/SCAPY-NETWORK%20SECURITY-A855F7?style=for-the-badge">
<img src="https://img.shields.io/badge/LICENSE-MIT-00E6B8?style=for-the-badge">

<br>

<img src="https://komarev.com/ghpvc/?username=Gopalakrishnan008&repo=ZENTRIX&style=for-the-badge&color=00D9FF" alt="Repository views">

**A modular cybersecurity dashboard built with Python and Flask.**

Designed to demonstrate core SOC analyst and authorized penetration-testing workflows in a modern security interface.

</div>

---

<div align="center">

<img src="https://readme-typing-svg.demolab.com?font=Orbitron&weight=700&size=23&duration=2000&pause=800&color=00E5FF&center=true&vCenter=true&width=650&height=45&lines=INITIALIZING+SECURITY+SYSTEM...;MONITORING+NETWORK+ACTIVITY...;ANALYZING+SECURITY+EVENTS...;THREAT+DETECTION+ACTIVE..." alt="Animated system status">

</div>

## ⚡ SYSTEM OVERVIEW

<div align="center">

<img src="https://capsule-render.vercel.app/api?type=rect&color=0:020617,50:075985,100:020617&height=3&section=header" width="100%">

| 🔍 SECURITY MONITORING | 🧠 THREAT INTELLIGENCE | 🚨 INCIDENT RESPONSE |
|:---:|:---:|:---:|
| Network Scanning | Threat Detection | Alert Management |
| Packet Analysis | Log Analysis | Security Reporting |
| File Monitoring | SHA-256 Verification | Scan History |

</div>

## ✨ FEATURES

<div align="center">

<img src="https://readme-typing-svg.demolab.com?font=Orbitron&weight=700&size=20&duration=2200&pause=700&color=00D9FF&center=true&vCenter=true&width=600&height=40&lines=9+INTEGRATED+SECURITY+MODULES;ONE+UNIFIED+CYBER+DEFENSE+PLATFORM" alt="Animated feature heading">

</div>

| Module | Description |
|---|---|
| 🔍 **Port Scanner** | TCP connect scanning against IPv4/IPv6 targets, 1–1024 port range limit and service detection. |
| 📡 **Packet Sniffer** | Live IP packet capture via Scapy with interface auto-detection and privilege guidance. |
| 📋 **Log Analyzer** | Upload and analyze logs for failed logins, errors and suspicious patterns. |
| 🔐 **File Integrity Monitor** | SHA-256 baseline hashing with file modification and deletion detection. |
| 🧠 **Threat Detection Engine** | SOC-style rules for Port Scan, Brute Force, Excessive ICMP and File Tampering. |
| 🚨 **Alert Manager** | Create, filter, resolve and paginate security alerts. |
| 📄 **PDF Reports** | Eight-section professional security reports. |
| 📚 **Scan History** | Searchable and filterable audit trail across modules. |
| 📊 **Dashboard** | Statistics, threat levels, open alerts and recent activity. |

---

## 🔐 SECURITY FEATURES

<div align="center">

<img src="https://readme-typing-svg.demolab.com?font=Orbitron&weight=700&size=19&duration=2000&pause=800&color=00E6B8&center=true&vCenter=true&width=600&height=40&lines=SECURITY+CONTROLS+ENABLED;APPLICATION+PROTECTION+LAYER" alt="Security heading">

</div>

- 🛡️ CSRF protection on every HTML form using Flask-WTF.
- 🔍 Server-side input validation.
- 🔒 Path traversal prevention on report downloads.
- ⚙️ Graceful error handling.
- 🚨 Threat and alert deduplication using 24-hour fingerprinting.

---

## ⚙️ INSTALLATION

### 📋 Requirements

- Python 3.10+
- Windows: [Npcap](https://npcap.com/) for packet capture.
- Linux/macOS: libpcap for packet capture.

### 🚀 Setup Instructions

**1. Clone the repository**

```bash
git clone https://github.com/Gopalakrishnan008/ZENTRIX.git
cd ZENTRIX
```

**2. Create a virtual environment**

```bash
python3 -m venv venv
```

**3. Activate the environment**

macOS/Linux:

```bash
source venv/bin/activate
```

Windows:

```bash
venv\Scripts\activate
```

**4. Install dependencies**

```bash
python -m pip install -r requirements.txt
```

**5. Start ZENTRIX**

```bash
python app.py
```

<div align="center">

<img src="https://readme-typing-svg.demolab.com?font=Orbitron&weight=700&size=19&duration=2000&pause=800&color=00E6B8&center=true&vCenter=true&width=550&height=40&lines=SYSTEM+READY;ACCESS+YOUR+SECURITY+DASHBOARD" alt="Animated dashboard status">

### 🌐 APPLICATION ACCESS

[http://127.0.0.1:5000](http://127.0.0.1:5000)

</div>

> ⚠️ Packet capture requires appropriate privileges and packet-capture support. On macOS, configure access to the capture interface rather than automatically running the entire Flask application as root.

---

## 🏗️ PROJECT ARCHITECTURE

<div align="center">

<img src="https://readme-typing-svg.demolab.com?font=Orbitron&weight=700&size=20&duration=2200&pause=700&color=477BFF&center=true&vCenter=true&width=600&height=40&lines=MODULAR+SECURITY+ARCHITECTURE;ENGINEERED+FOR+EXTENSIBILITY" alt="Architecture heading">

</div>

```text
ZENTRIX/
│
├── app.py
├── config.py
├── requirements.txt
├── README.md
│
├── database/
│   └── database.py
│
├── modules/
│   ├── alert_manager.py
│   ├── integrity_monitor.py
│   ├── log_analyzer.py
│   ├── packet_sniffer.py
│   ├── port_scanner.py
│   ├── report_generator.py
│   └── threat_engine.py
│
├── templates/
│   ├── base.html
│   ├── dashboard.html
│   ├── scanner.html
│   ├── sniffer.html
│   ├── logs.html
│   ├── integrity.html
│   ├── threats.html
│   ├── alerts.html
│   ├── reports.html
│   └── history.html
│
├── static/
│   ├── logo.png
│   ├── css/style.css
│   └── js/script.js
│
├── database/
│   └── database.db
│
├── uploads/
└── reports/
```

---

## 📸 APPLICATION SCREENSHOTS

<div align="center">

<img src="https://readme-typing-svg.demolab.com?font=Orbitron&weight=700&size=22&duration=2200&pause=800&color=00D9FF&center=true&vCenter=true&width=650&height=45&lines=EXPLORE+THE+ZENTRIX+INTERFACE;VISUAL+SECURITY+INTELLIGENCE" alt="Animated screenshots heading">

</div>

### 📊 01 — Security Dashboard

![Dashboard](screenshots/Dashboard.png)

### 📡 02 — Packet Sniffer

![Packet Sniffer](screenshots/PacketSniffer.png)

### 🌐 03 — Captured Packets

![Captured Packets](screenshots/CapturePacket.png)

### 🔐 04 — File Integrity Monitor

![File Integrity Monitor](screenshots/Filename_Modifies.png)

### 🧠 05 — Threat Detection

![Threat Detection](screenshots/Threat_detection_on_fileName_Change.png)

### 🚨 06 — Alert Center

![Alert Center](screenshots/AlertCenter.png)

### 📄 07 — PDF Report Generation

![Report Generation](screenshots/Report_Generation.png)

### 📑 08 — Generated PDF Page 1

![PDF Page 1](screenshots/pdfPage1.png)

### 📑 09 — Generated PDF Page 2

![PDF Page 2](screenshots/PDFPage2.png)

### 📚 10 — Scan History

![Scan History](screenshots/History.png)

---

## 📖 USAGE GUIDE

### 🔍 01. Port Scanner

1. Navigate to Port Scanner.
2. Enter an authorized target IP address.
3. Configure the start and end ports.
4. Click **Run Scan**.

### 📡 02. Packet Sniffer

1. Navigate to Packet Sniffer.
2. Select a network interface.
3. Configure packet count and timeout.
4. Click **Start Capture**.

### 📋 03. Log Analyzer

1. Navigate to Log Analyzer.
2. Upload a `.log` or `.txt` file.
3. Analyze suspicious patterns and errors.

### 🔐 04. File Integrity Monitor

1. Navigate to Integrity Monitor.
2. Enter a folder path.
3. Create the initial SHA-256 baseline.
4. Run subsequent scans to detect changes.

### 🧠 05. Threat Detection

1. Collect telemetry using the available modules.
2. Navigate to Threat Detection.
3. Click **Evaluate Rules**.
4. Review detected threats and alerts.

### 📄 06. PDF Reports

1. Navigate to Reports.
2. Click **Generate PDF**.
3. Download the eight-section security report.

---

## 🔮 FUTURE IMPROVEMENTS

- [ ] User authentication (login/logout).
- [ ] Real-time WebSocket dashboard updates.
- [ ] REST API endpoints.
- [ ] Docker container support.
- [ ] Email/webhook alert notifications.
- [ ] Custom detection rule editor.
- [ ] Scheduled security scans.
- [ ] Multi-user role support.
- [ ] CSV exports.
- [ ] VirusTotal and Shodan integrations.

---

## 📜 LICENSE

MIT License — see [LICENSE](LICENSE).

---

## ⚠️ DISCLAIMER

This project is intended for **educational purposes and authorized security testing only**.

Always obtain written permission before scanning or capturing traffic on networks you do not own or administer.

---

<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:020617,50:075985,100:020617&height=130&section=footer" width="100%">

<img src="static/logo.png" width="100" alt="ZENTRIX Logo">

<img src="https://readme-typing-svg.demolab.com?font=Orbitron&weight=900&size=25&duration=2000&pause=700&color=00E5FF&center=true&vCenter=true&width=600&height=50&lines=ZENTRIX;SEE+THREATS;STOP+ATTACKS;STAY+SECURE" alt="Animated ZENTRIX footer">

**Built with Python · Flask · Scapy · ReportLab**

</div>