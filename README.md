# Cyber Framework

A modular web-based penetration testing and reconnaissance framework built with **Python** and **Flask**. It automates reconnaissance and live-host verification through a dark-mode web dashboard while managing user accounts, targets, bulk URL/subdomain lists, scan history, and captured screenshots.

> **Disclaimer:** This project is intended strictly for **authorized penetration testing, security research, and educational purposes.** Only scan or assess targets you own or have explicit written authorization to test.

---

## Features

### Authentication & Access Control
- User Registration and Login
- Multi-Factor Authentication (MFA)
- Password Hashing and Session Management

### Target & Bulk Input Management
- Add and manage single targets (domains or IP addresses) with scan profiles and tags
- Bulk URL and subdomain file upload (`.txt`, `.csv`) with ANSI escape sequence stripping and URL normalization
- Multi-threaded live host and HTTP status code verification (`200`, `301`, `302`, `403`)
- Background scan execution so web requests remain responsive during heavy tasks

### Reconnaissance & Enumeration
- Nmap Port Scanning and Service Enumeration
- DNS Enumeration
- Subdomain Enumeration
- Directory Discovery
- Web Crawling / Scraping
- Automatic Screenshot Capture of Discovered Pages and Live Hosts

### History, Data & Cleanup
- SQLite persistence via SQLAlchemy ORM
- Scan History and progress tracking
- Per-scan and bulk screenshot/record cleanup tools

---

## Technology Stack

- **Backend:** Python, Flask, SQLAlchemy
- **Frontend:** HTML5, CSS3, JavaScript
- **Database:** SQLite
- **Recon & Security:** Nmap, Katana, custom Python recon/HTTP modules, MFA, password hashing

---

## Project Structure

```text
Cyber_Framework/
├── Encryption/
├── Modules/
├── docs/
│   └── screenshots/
├── static/
├── templates/
├── app.py
├── requirements.txt
├── README.md
└── .gitignore

---

## Installation

Clone the repository:

```bash
git clone https://github.com/YOUR_USERNAME/Cyber-Framework.git
cd Cyber-Framework
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate the virtual environment.

Linux/macOS:

```bash
source venv/bin/activate
```

Windows:

```cmd
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```
```Install System Recon Tools (Katana)
go install [github.com/projectdiscovery/katana/cmd/katana@latest](https://github.com/projectdiscovery/katana/cmd/katana@latest)
cd go/bin
```
```move the katana file 
sudo mv katana /usr/bin or sudo cp katana /usr/bin 
```

Run the application:

```bash
python app.py
```

Open your browser:

```
http://127.0.0.1:5000
```

---

## Workflow

1. Register an account
2. Log in
3. Configure Multi-Factor Authentication
4. Add one or more targets
5. Start reconnaissance scans
6. Monitor scan progress
7. Review scan history
8. Analyze collected information

---

## Screenshots

Add screenshots here before publishing:

## Login

![Login](docs/screenshots/login.png)

## Dashboard

![Dashboard](docs/screenshots/Dashboard.png)

## Target Management

![Target](docs/screenshots/add_target1.png)

## Scan Progress

![Progress](docs/screenshots/active_scan.png)

## Scan Results

![Results](docs/screenshots/scan_history.png)

## Nmap Results
![Nmap](docs/screenshots/nmap_scan.png)

## Subdomain Results
![Subdomains](docs/screenshots/subdomain.png)

## Dirs Results
![Dirs](docs/screenshots/dirs.png)

## Crawler Results
![Scraper](docs/screenshots/scraper.png)
---

## Future Roadmap

* AI-powered vulnerability analysis
* Automated reporting (HTML/PDF)
* Technology fingerprinting
* CVE matching
* Plugin architecture
* Scan comparison
* Docker deployment
* REST API
* Multi-user collaboration

---

## Learning Objectives

This project was developed to strengthen practical skills in:

* Python Development
* Flask Web Applications
* SQLAlchemy ORM
* Authentication & MFA
* Network Reconnaissance
* Web Security
* Secure Software Design
* Cybersecurity Automation


