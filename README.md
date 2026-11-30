<div align="center">

# Awesome Craft Cybersecurity [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

> A curated list of open-source cybersecurity tools, including recon and scanning, web app testing, vulnerability and secrets scanning, SIEM and detection, network monitoring and IDS, cloud and container security, forensics, threat intelligence and AI security.

<img src="assets/craft-cybersecurity.svg" alt="Pixel-art workshop with a shield cabinet, a packet scope and a lock-and-log board on a workbench, labelled CRAFT CYBER" width="100%">

![Tools](https://img.shields.io/badge/tools-75-6366f1?style=for-the-badge)
[![Categories](https://img.shields.io/badge/categories-9-0ea5e9?style=for-the-badge)](#contents)
[![Combined stars](https://img.shields.io/badge/combined_stars-1.00M-f59e0b?style=for-the-badge&logo=github)](#-leaderboard)
[![Stars](https://img.shields.io/github/stars/EdisonTKPcom/Awesome-Craft-Cybersecurity?style=for-the-badge&color=22c55e)](https://github.com/EdisonTKPcom/Awesome-Craft-Cybersecurity/stargazers)
[![Last commit](https://img.shields.io/github/last-commit/EdisonTKPcom/Awesome-Craft-Cybersecurity?style=for-the-badge&color=ec4899)](https://github.com/EdisonTKPcom/Awesome-Craft-Cybersecurity/commits/main)

</div>

Open-source tools can now cover a large part of a security workflow: recon and scanning, web application testing, vulnerability and secrets scanning, SIEM and detection, network monitoring and intrusion detection, cloud and container security, forensics and malware analysis, threat intelligence, and testing of LLM applications. Offensive tools in this list are for authorized testing only: use them only on systems you own or have explicit permission to test. Autonomous security-testing agents such as PentAGI are listed in Awesome Craft Agents, not here. Every GitHub entry below was checked on 2026-11-26. Check each project's licence before you use it. Some projects use a custom or source-available licence rather than an OSI licence, some mix licences in one tree, and some have a paid edition alongside the open-source code; those cases are flagged in the entry text.

## Contents

- [Dashboard](#dashboard)
- [Recon and scanning](#recon-and-scanning)
- [Web app testing](#web-app-testing)
- [Vulnerability, dependency and secrets scanning](#vulnerability-dependency-and-secrets-scanning)
- [SIEM, detection and response](#siem-detection-and-response)
- [Network monitoring and IDS](#network-monitoring-and-ids)
- [Cloud and container security](#cloud-and-container-security)
- [Forensics and malware analysis](#forensics-and-malware-analysis)
- [Threat intelligence](#threat-intelligence)
- [AI security](#ai-security)
- [Related lists](#related-lists)
- [Star history](#star-history)

## Dashboard

<style>
.ev-fact{border-bottom:3px solid #0f172a;padding-bottom:1px}
.ev-goal{border-bottom:3px dashed #0f172a;padding-bottom:1px}
.ev-est{border-bottom:3px dotted #0f172a;padding-bottom:1px}
</style>

<table>
<tr>
<td align="center"><h2><span class="ev-fact">75</span></h2>listed projects</td>
<td align="center"><h2><span class="ev-fact">9</span></h2>categories</td>
<td align="center"><h2><span class="ev-est">1.00M</span></h2>combined GitHub stars</td>
<td align="center"><h2><span class="ev-est">138.6k</span></h2>combined forks</td>
<td align="center"><h2><span class="ev-est">60/74</span></h2>pushed in the last 30 days</td>
<td align="center"><h2><span class="ev-fact">11</span></h2>languages</td>
</tr>
</table>

**Evidence tags**

<table>
<tr><th>Tag</th><th>Style</th><th>Meaning</th></tr>
<tr><td><span class="ev-fact">FACT</span></td><td>solid underline</td><td>A measured figure, with the source named.</td></tr>
<tr><td><span class="ev-goal">GOAL</span></td><td>dashed underline</td><td>A stated roadmap, price, ship date or plan, not a result.</td></tr>
<tr><td><span class="ev-est">ESTIMATE</span></td><td>dotted underline</td><td>A sum or count we computed from the facts.</td></tr>
</table>

This snapshot's dashboard has no GOAL figures. None of the dashboard numbers come from project roadmaps.

**Sources and method**

- Star counts, fork counts, licences and archived flags are <span class="ev-fact">FACT</span> values from each project's public GitHub repository page on 2026-11-26. The unauthenticated GitHub REST API was rate-limited on the machine that built this snapshot, so those pages were used instead of `GET /repos`.
- Last-push dates are <span class="ev-fact">FACT</span> values from each repository's commits Atom feed on 2026-11-26. Existence of every GitHub URL was checked with `git ls-remote`.
- Primary languages are <span class="ev-fact">FACT</span> values from the shields.io GitHub linguist language badge on 2026-11-26. Repositories with no detectable language are omitted from the language count.
- Combined stars (<span class="ev-est">1.00M</span>) and combined forks (<span class="ev-est">138.6k</span>) are <span class="ev-est">ESTIMATE</span>s: the arithmetic sum of those per-repository FACT counts, with no weighting and no unique-user deduplication. A person who stars two projects is counted twice. The totals cover only repositories for which that field was counted (75 of 75 entries for stars, 75 of 75 for forks).
- Pushed in the last 30 days (<span class="ev-est">60/74</span>) is an <span class="ev-est">ESTIMATE</span>: the number of listed entries whose FACT last-push date is on or after 2026-10-27. The denominator is the number of entries for which a date was counted.
- Language and category counts, and the licence badges, are <span class="ev-est">ESTIMATE</span>s of FACT fields. Star badges next to each entry update live and may differ from this snapshot.

### 🏆 Leaderboard

Star counts in this table are FACT values from the snapshot. The bars are only a visual scale.

<table>
<tr><th>Rank</th><th>Project</th><th>Kind</th><th align="right">Stars</th><th></th></tr>
<tr><td align="center">🥇</td><td><b>Ghidra</b></td><td>Forensics and malware analysis</td><td align="right"><span class="ev-fact">101.4k</span></td><td><code>████████████████████</code></td></tr>
<tr><td align="center">🥈</td><td><b>Trivy</b></td><td>Vulnerability, dependency and secrets scanning</td><td align="right"><span class="ev-fact">39.8k</span></td><td><code>████████</code></td></tr>
<tr><td align="center">🥉</td><td><b>Metasploit Framework</b></td><td>Recon and scanning</td><td align="right"><span class="ev-fact">39.7k</span></td><td><code>████████</code></td></tr>
<tr><td align="center">4</td><td><b>sqlmap</b></td><td>Web app testing</td><td align="right"><span class="ev-fact">39.1k</span></td><td><code>████████</code></td></tr>
<tr><td align="center">5</td><td><b>Langfuse</b></td><td>AI security</td><td align="right"><span class="ev-fact">37.9k</span></td><td><code>███████</code></td></tr>
<tr><td align="center">6</td><td><b>CyberChef</b></td><td>Forensics and malware analysis</td><td align="right"><span class="ev-fact">36.5k</span></td><td><code>███████</code></td></tr>
<tr><td align="center">7</td><td><b>Nuclei</b></td><td>Recon and scanning</td><td align="right"><span class="ev-fact">33.3k</span></td><td><code>███████</code></td></tr>
<tr><td align="center">8</td><td><b>Gitleaks</b></td><td>Vulnerability, dependency and secrets scanning</td><td align="right"><span class="ev-fact">31.4k</span></td><td><code>██████</code></td></tr>
<tr><td align="center">9</td><td><b>TruffleHog</b></td><td>Vulnerability, dependency and secrets scanning</td><td align="right"><span class="ev-fact">29.7k</span></td><td><code>██████</code></td></tr>
<tr><td align="center">10</td><td><b>promptfoo</b></td><td>AI security</td><td align="right"><span class="ev-fact">27.7k</span></td><td><code>█████</code></td></tr>
</table>


### Stars by category

These category totals are ESTIMATE sums of the per-repository FACT star counts.

```mermaid
pie showData
    title Combined GitHub stars by category
    "Recon and scanning" : 170706
    "Web app testing" : 122787
    "Vulnerability, dependency and secrets scanning" : 166252
    "SIEM, detection and response" : 64467
    "Network monitoring and IDS" : 39871
    "Cloud and container security" : 81510
    "Forensics and malware analysis" : 187739
    "Threat intelligence" : 31602
    "AI security" : 136452
```

### Licences

![Apache-2.0](https://img.shields.io/badge/Apache--2.0-30-64748b?style=flat-square) ![Custom](https://img.shields.io/badge/Custom-21-64748b?style=flat-square) ![MIT](https://img.shields.io/badge/MIT-13-64748b?style=flat-square) ![AGPL-3.0](https://img.shields.io/badge/AGPL--3.0-4-64748b?style=flat-square) ![GPL-2.0](https://img.shields.io/badge/GPL--2.0-2-64748b?style=flat-square) ![BSD-3-Clause](https://img.shields.io/badge/BSD--3--Clause-2-64748b?style=flat-square) ![LGPL-2.1](https://img.shields.io/badge/LGPL--2.1-1-64748b?style=flat-square) ![LGPL-3.0](https://img.shields.io/badge/LGPL--3.0-1-64748b?style=flat-square) ![not specified](https://img.shields.io/badge/not%20specified-1-64748b?style=flat-square)

These badge counts are ESTIMATE tallies of the SPDX identifier GitHub returned for each repository. "Custom" or "None" means GitHub could not match a standard SPDX licence. Where a licence file in the tree could be read, the entry text names it. Read each project licence before you use it. Some tools use a custom or source-available licence rather than an OSI licence, including the Nmap Public Source License, the WPScan Public Source License, Elastic License 2.0, the Volatility Software License, the Detection Rule License and the Llama Community License. Mixed-licence repositories and open-core projects with a paid edition are also flagged in the entry text.

## Recon and scanning

Host discovery, port scanning, subdomain enumeration, HTTP probing, attack-surface mapping, and exploitation frameworks used after a scan. Offensive tools in this section are for authorized testing only.

- [Amass](https://github.com/owasp-amass/amass) - OWASP project for network mapping of attack surfaces and external asset discovery, using open-source information gathering and active reconnaissance. The licence file is Apache 2.0. Use only on systems you own or have permission to test. ![Stars](https://img.shields.io/github/stars/owasp-amass/amass?style=flat-square&label=%E2%AD%90)
- [httpx](https://github.com/projectdiscovery/httpx) - Fast, multi-purpose HTTP toolkit for running multiple probes, built on retryablehttp and designed to keep results reliable as thread counts increase. Use only on systems you own or have permission to test. ![Stars](https://img.shields.io/github/stars/projectdiscovery/httpx?style=flat-square&label=%E2%AD%90)
- [Impacket](https://github.com/fortra/impacket) - Collection of Python classes for working with network protocols, with low-level access to packets and protocol implementations such as SMB and MSRPC, plus example tools. Originally created by SecureAuth and now maintained by Fortra's Core Security. The licence is a slightly modified Apache Software License 1.1. Use only on systems you own or have permission to test. ![Stars](https://img.shields.io/github/stars/fortra/impacket?style=flat-square&label=%E2%AD%90)
- [Masscan](https://github.com/robertdavidgraham/masscan) - Internet-scale port scanner whose README describes it as able to scan the entire Internet in under 5 minutes, with usage similar to Nmap. Use only on systems you own or have permission to test. ![Stars](https://img.shields.io/github/stars/robertdavidgraham/masscan?style=flat-square&label=%E2%AD%90)
- [Metasploit Framework](https://github.com/rapid7/metasploit-framework) - Open-source exploitation framework released under a 3-clause BSD licence, with some bundled third-party components under other licences. Use only on systems you own or have permission to test. ![Stars](https://img.shields.io/github/stars/rapid7/metasploit-framework?style=flat-square&label=%E2%AD%90)
- [Nmap](https://github.com/nmap/nmap) - Network mapper for host discovery, port scanning and service detection, with the Zenmap graphical front-end. This GitHub repository is a mirror of the official Subversion tree. It is released under the Nmap Public Source License, which the README says is based on but not compatible with GPLv2, and a commercial OEM licence is also offered. Use only on systems you own or have permission to test. ![Stars](https://img.shields.io/github/stars/nmap/nmap?style=flat-square&label=%E2%AD%90)
- [Nuclei](https://github.com/projectdiscovery/nuclei) - Fast, customizable vulnerability scanner that uses a YAML-based DSL to find issues in applications, APIs, networks, DNS and cloud configurations. Use only on systems you own or have permission to test. ![Stars](https://img.shields.io/github/stars/projectdiscovery/nuclei?style=flat-square&label=%E2%AD%90)
- [Subfinder](https://github.com/projectdiscovery/subfinder) - Passive subdomain discovery tool that returns valid subdomains for a site from online sources. Use only on systems you own or have permission to test. ![Stars](https://img.shields.io/github/stars/projectdiscovery/subfinder?style=flat-square&label=%E2%AD%90)

## Web app testing

Proxies, scanners, fuzzers and crawlers for finding vulnerabilities in web applications, including WordPress and SQL injection tools. Use these only on systems you own or have permission to test.

- [Feroxbuster](https://github.com/epi052/feroxbuster) - Fast, simple, recursive content discovery tool written in Rust. The README says official downloads come from this GitHub repository and from a commercial site at feroxbuster.pro, and that feroxbuster.com is not affiliated. Use only on systems you own or have permission to test. ![Stars](https://img.shields.io/github/stars/epi052/feroxbuster?style=flat-square&label=%E2%AD%90)
- [ffuf](https://github.com/ffuf/ffuf) - Fast web fuzzer written in Go, used for content discovery, virtual-host discovery and parameter or POST-data fuzzing. Use only on systems you own or have permission to test. ![Stars](https://img.shields.io/github/stars/ffuf/ffuf?style=flat-square&label=%E2%AD%90)
- [Gobuster](https://github.com/OJ/gobuster) - Directory, file, DNS and virtual-host brute-forcing tool written in Go, with additional modes such as S3, GCS, TFTP and fuzzing. This snapshot last saw a push on 2026-01-13. Use only on systems you own or have permission to test. ![Stars](https://img.shields.io/github/stars/OJ/gobuster?style=flat-square&label=%E2%AD%90)
- [Katana](https://github.com/projectdiscovery/katana) - Web crawling and spidering framework with standard and headless modes, JavaScript parsing, form filling, scope control and configurable input and output. Use only on systems you own or have permission to test. ![Stars](https://img.shields.io/github/stars/projectdiscovery/katana?style=flat-square&label=%E2%AD%90)
- [sqlmap](https://github.com/sqlmapproject/sqlmap) - Penetration testing tool that automates detection and exploitation of SQL injection flaws and takeover of database servers. The licence is GPLv2 or later with additional clarifications, and the licence file also offers commercial licences for embedding. Use only on systems you own or have permission to test. ![Stars](https://img.shields.io/github/stars/sqlmapproject/sqlmap?style=flat-square&label=%E2%AD%90)
- [WPScan](https://github.com/wpscanteam/wpscan) - WordPress security scanner for testing the security of WordPress sites. It is dual-licensed under the WPScan Public Source License, which is not an OSI licence; commercialization requires a commercial licence. Use only on systems you own or have permission to test. ![Stars](https://img.shields.io/github/stars/wpscanteam/wpscan?style=flat-square&label=%E2%AD%90)
- [ZAP](https://github.com/zaproxy/zaproxy) - Zed Attack Proxy (ZAP), a free and open source web application scanner for finding vulnerabilities during development, testing and manual penetration testing. Use only on systems you own or have permission to test. ![Stars](https://img.shields.io/github/stars/zaproxy/zaproxy?style=flat-square&label=%E2%AD%90)

## Vulnerability, dependency and secrets scanning

Scanners for known vulnerabilities in containers, filesystems and application dependencies, plus tools that detect leaked secrets in source code and Git history.

- [detect-secrets](https://github.com/Yelp/detect-secrets) - Tool for detecting and preventing secrets in code. This snapshot last saw a push on 2026-04-02. ![Stars](https://img.shields.io/github/stars/Yelp/detect-secrets?style=flat-square&label=%E2%AD%90)
- [Gitleaks](https://github.com/gitleaks/gitleaks) - Tool for finding secrets such as API keys and credentials in Git repositories and other sources. ![Stars](https://img.shields.io/github/stars/gitleaks/gitleaks?style=flat-square&label=%E2%AD%90)
- [Grype](https://github.com/anchore/grype) - Vulnerability scanner for container images and filesystems. ![Stars](https://img.shields.io/github/stars/anchore/grype?style=flat-square&label=%E2%AD%90)
- [OSV-Scanner](https://github.com/google/osv-scanner) - Vulnerability scanner written in Go that uses vulnerability data from osv.dev. ![Stars](https://img.shields.io/github/stars/google/osv-scanner?style=flat-square&label=%E2%AD%90)
- [OWASP Dependency-Check](https://github.com/dependency-check/DependencyCheck) - Software composition analysis utility that detects publicly disclosed vulnerabilities in application dependencies. The repository was previously published as jeremylong/DependencyCheck, which is now archived. ![Stars](https://img.shields.io/github/stars/dependency-check/DependencyCheck?style=flat-square&label=%E2%AD%90)
- [Semgrep](https://github.com/semgrep/semgrep) - Lightweight static analysis tool for many languages, used to find bug variants with patterns that look like source code. The repository is licensed under LGPL 2.1. ![Stars](https://img.shields.io/github/stars/semgrep/semgrep?style=flat-square&label=%E2%AD%90)
- [Syft](https://github.com/anchore/syft) - CLI tool and Go library for generating a Software Bill of Materials from container images, filesystems and archives, with output formats including CycloneDX, SPDX and Syft JSON. It is designed to work with the Grype vulnerability scanner. ![Stars](https://img.shields.io/github/stars/anchore/syft?style=flat-square&label=%E2%AD%90)
- [Trivy](https://github.com/aquasecurity/trivy) - Security scanner for container images, filesystems, Git repositories, virtual machine images and Kubernetes, covering vulnerabilities, misconfigurations, secrets, licences and SBOMs. ![Stars](https://img.shields.io/github/stars/aquasecurity/trivy?style=flat-square&label=%E2%AD%90)
- [TruffleHog](https://github.com/trufflesecurity/trufflehog) - Tool for finding, verifying and analysing leaked credentials. The open-source project is licensed under AGPL-3.0. The README also describes a paid TruffleHog Enterprise product. ![Stars](https://img.shields.io/github/stars/trufflesecurity/trufflehog?style=flat-square&label=%E2%AD%90)

## SIEM, detection and response

Open-source platforms and rule formats for logging, detection, endpoint collection and incident response. Some entries use a source-available or mixed licence, and those cases are flagged in the entry text.

- [IRIS](https://github.com/dfir-iris/iris-web) - Web-based collaborative platform for incident responders to share technical details during investigations. The README describes the current version as v3.0.0-beta.1. ![Stars](https://img.shields.io/github/stars/dfir-iris/iris-web?style=flat-square&label=%E2%AD%90)
- [osquery](https://github.com/osquery/osquery) - SQL-powered operating system instrumentation, monitoring and analytics framework for Linux, macOS and Windows. Contributions are dual-licensed under Apache 2.0 and GPL 2.0. ![Stars](https://img.shields.io/github/stars/osquery/osquery?style=flat-square&label=%E2%AD%90)
- [Security Onion](https://github.com/Security-Onion-Solutions/securityonion) - Linux distribution for threat hunting, enterprise security monitoring and log management, bundling interfaces for alerting, dashboards, hunting, PCAP, detections and case management with tools such as osquery, CyberChef, Elasticsearch, Suricata and Zeek. The repository licence file is Elastic License 2.0, which is not an OSI licence. The README also describes a paid Security Onion Pro edition with additional enterprise features. ![Stars](https://img.shields.io/github/stars/Security-Onion-Solutions/securityonion?style=flat-square&label=%E2%AD%90)
- [Sigma](https://github.com/SigmaHQ/sigma) - Repository of generic detection and threat-hunting rules in the Sigma format, a generic signature format for SIEM systems. The Sigma specification is public domain; the rules are released under the Detection Rule License (DRL) 1.1, which is not an OSI licence. ![Stars](https://img.shields.io/github/stars/SigmaHQ/sigma?style=flat-square&label=%E2%AD%90)
- [Velociraptor](https://github.com/Velocidex/velociraptor) - Endpoint visibility and collection framework for digital forensics and incident response, licensed under AGPL-3.0. ![Stars](https://img.shields.io/github/stars/Velocidex/velociraptor?style=flat-square&label=%E2%AD%90)
- [Wazuh](https://github.com/wazuh/wazuh) - Open-source security platform for unified XDR and SIEM protection of endpoints and cloud workloads. The tree is mixed-licence: the engine is AGPL-3.0 or later, some shared libraries are GPL-2.0 or AGPL-3.0-or-later, and the rest is GPL-2.0. ![Stars](https://img.shields.io/github/stars/wazuh/wazuh?style=flat-square&label=%E2%AD%90)

## Network monitoring and IDS

Packet capture, traffic analysis and intrusion detection or prevention engines.

- [Arkime](https://github.com/arkime/arkime) - Large-scale network analysis and packet capture system that stores and indexes traffic in standard PCAP format, with a web interface and APIs for browsing, searching and exporting. The project was previously published as Moloch. ![Stars](https://img.shields.io/github/stars/arkime/arkime?style=flat-square&label=%E2%AD%90)
- [Snort 3](https://github.com/snort3/snort3) - Network intrusion detection and prevention engine. The licence file is GPL 2.0, with a project-specific preamble. ![Stars](https://img.shields.io/github/stars/snort3/snort3?style=flat-square&label=%E2%AD%90)
- [Suricata](https://github.com/OISF/suricata) - Network intrusion detection, intrusion prevention and network security monitoring engine developed by the Open Information Security Foundation and the Suricata community. ![Stars](https://img.shields.io/github/stars/OISF/suricata?style=flat-square&label=%E2%AD%90)
- [tcpdump](https://github.com/the-tcpdump-group/tcpdump) - Command-line tool for network monitoring and data acquisition, using libpcap. The licence file is a BSD licence. ![Stars](https://img.shields.io/github/stars/the-tcpdump-group/tcpdump?style=flat-square&label=%E2%AD%90)
- [Wireshark](https://github.com/wireshark/wireshark) - Network traffic analyser for Linux, macOS, BSD, other Unix-like systems and Windows, with the TShark command-line companion and editcap for capture-file conversion. ![Stars](https://img.shields.io/github/stars/wireshark/wireshark?style=flat-square&label=%E2%AD%90)
- [Zeek](https://github.com/zeek/zeek) - Network security monitoring platform that analyses traffic and produces structured logs, previously known as Bro. The licence file is a BSD-style licence. ![Stars](https://img.shields.io/github/stars/zeek/zeek?style=flat-square&label=%E2%AD%90)

## Cloud and container security

Posture scanning, runtime detection and Kubernetes benchmark checks, policy and authorization engines, plus an AWS exploitation framework for authorized testing.

- [Cedar](https://github.com/cedar-policy/cedar) - Implementation of the Cedar policy language for writing and enforcing authorization policies in applications, including the cedar-policy crate, a CLI and a language server. ![Stars](https://img.shields.io/github/stars/cedar-policy/cedar?style=flat-square&label=%E2%AD%90)
- [Checkov](https://github.com/bridgecrewio/checkov) - Static analysis tool for finding misconfigurations and vulnerabilities at build time in infrastructure as code, container images and open-source packages. ![Stars](https://img.shields.io/github/stars/bridgecrewio/checkov?style=flat-square&label=%E2%AD%90)
- [Falco](https://github.com/falcosecurity/falco) - Cloud-native runtime security tool for Linux that detects and alerts on abnormal behaviour and potential threats in real time, using kernel events such as syscalls and optional Kubernetes metadata. It is a CNCF graduated project, originally created by Sysdig. ![Stars](https://img.shields.io/github/stars/falcosecurity/falco?style=flat-square&label=%E2%AD%90)
- [kube-bench](https://github.com/aquasecurity/kube-bench) - Checker that tests whether a Kubernetes cluster is deployed according to security best practices in the CIS Kubernetes Benchmark. ![Stars](https://img.shields.io/github/stars/aquasecurity/kube-bench?style=flat-square&label=%E2%AD%90)
- [Kyverno](https://github.com/kyverno/kyverno) - Kubernetes-native policy engine for platform engineering teams that validates, mutates, generates and cleans up resources using admission controls and background scans, and can verify container image signatures. ![Stars](https://img.shields.io/github/stars/kyverno/kyverno?style=flat-square&label=%E2%AD%90)
- [Open Policy Agent](https://github.com/open-policy-agent/opa) - Open-source, general-purpose policy engine that enables unified, context-aware policy enforcement across the stack. It is a CNCF graduated project. ![Stars](https://img.shields.io/github/stars/open-policy-agent/opa?style=flat-square&label=%E2%AD%90)
- [OpenFGA](https://github.com/openfga/openfga) - High-performance authorization and permission engine inspired by Google Zanzibar, with HTTP and gRPC APIs and optional storage backends including PostgreSQL and MySQL. ![Stars](https://img.shields.io/github/stars/openfga/openfga?style=flat-square&label=%E2%AD%90)
- [Pacu](https://github.com/RhinoSecurityLabs/pacu) - Amazon Web Services exploitation framework for testing the security of AWS environments. This snapshot last saw a push on 2026-03-24. Use only on accounts you own or have permission to test. ![Stars](https://img.shields.io/github/stars/RhinoSecurityLabs/pacu?style=flat-square&label=%E2%AD%90)
- [Prowler](https://github.com/prowler-cloud/prowler) - Open-source cloud security tool that automates security and compliance checks across cloud environments. This repository hosts Prowler OSS, the CLI and local server. The README also points to Prowler Cloud. ![Stars](https://img.shields.io/github/stars/prowler-cloud/prowler?style=flat-square&label=%E2%AD%90)
- [Tracee](https://github.com/aquasecurity/tracee) - Linux runtime security and forensics tool that uses eBPF. ![Stars](https://img.shields.io/github/stars/aquasecurity/tracee?style=flat-square&label=%E2%AD%90)

## Forensics and malware analysis

Memory and disk forensics, reverse engineering frameworks, pattern matching for malware, and a browser-based data encoding workbench. Some entries use a custom or mixed licence, and those cases are flagged in the entry text.

- [capa](https://github.com/mandiant/capa) - FLARE team's open-source tool for identifying capabilities in executable files. ![Stars](https://img.shields.io/github/stars/mandiant/capa?style=flat-square&label=%E2%AD%90)
- [CyberChef](https://github.com/gchq/CyberChef) - Web app for encryption, encoding, compression and data analysis, described in the README as a cyber Swiss army knife. ![Stars](https://img.shields.io/github/stars/gchq/CyberChef?style=flat-square&label=%E2%AD%90)
- [Ghidra](https://github.com/NationalSecurityAgency/ghidra) - Software reverse engineering framework from the National Security Agency. ![Stars](https://img.shields.io/github/stars/NationalSecurityAgency/ghidra?style=flat-square&label=%E2%AD%90)
- [radare2](https://github.com/radareorg/radare2) - UNIX-like reverse engineering framework and command-line toolset. Most of the tree is licensed under LGPLv3; some dependencies and plugins use other licences, including GPL. ![Stars](https://img.shields.io/github/stars/radareorg/radare2?style=flat-square&label=%E2%AD%90)
- [The Sleuth Kit](https://github.com/sleuthkit/sleuthkit) - Library and collection of command-line digital forensics tools for investigating volume and file system data. There is no single root licence file; licenses/README.md describes a mix of the IBM Public License 1.0 and the Common Public License 1.0. ![Stars](https://img.shields.io/github/stars/sleuthkit/sleuthkit?style=flat-square&label=%E2%AD%90)
- [Volatility 3](https://github.com/volatilityfoundation/volatility3) - Memory forensics framework for analysing runtime state from memory samples. It is released under the Volatility Software License 1.0, a custom copyleft licence that is not an OSI licence. ![Stars](https://img.shields.io/github/stars/volatilityfoundation/volatility3?style=flat-square&label=%E2%AD%90)
- [YARA](https://github.com/VirusTotal/yara) - Pattern-matching tool for identifying and classifying malware and other files from textual or binary patterns. ![Stars](https://img.shields.io/github/stars/VirusTotal/yara?style=flat-square&label=%E2%AD%90)

## Threat intelligence

Platforms for collecting, sharing and operationalising threat intelligence, plus an automated adversary-emulation framework.

- [Caldera](https://github.com/apache/caldera) - Automated adversary emulation platform from MITRE, used to run security exercises against a network. ![Stars](https://img.shields.io/github/stars/apache/caldera?style=flat-square&label=%E2%AD%90)
- [IntelOwl](https://github.com/intelowlproject/IntelOwl) - Open-source platform for managing threat intelligence at scale, licensed under AGPL-3.0. ![Stars](https://img.shields.io/github/stars/intelowlproject/IntelOwl?style=flat-square&label=%E2%AD%90)
- [MISP](https://github.com/MISP/MISP) - Open-source threat intelligence and sharing platform, licensed under AGPL-3.0. ![Stars](https://img.shields.io/github/stars/MISP/MISP?style=flat-square&label=%E2%AD%90)
- [OpenCTI](https://github.com/OpenCTI-Platform/opencti) - Open cyber threat intelligence platform. The Community Edition is licensed under Apache 2.0; the Enterprise Edition uses a separate OpenCTI Enterprise Edition licence, and source files are marked accordingly. ![Stars](https://img.shields.io/github/stars/OpenCTI-Platform/opencti?style=flat-square&label=%E2%AD%90)
- [Yeti](https://github.com/yeti-platform/yeti) - Threat intelligence platform for organizing observables, indicators of compromise and threat knowledge. ![Stars](https://img.shields.io/github/stars/yeti-platform/yeti?style=flat-square&label=%E2%AD%90)

## AI security

Scanners, red-teaming toolkits, evaluation libraries, guardrail frameworks, model-file scanners and observability tools for LLM and agent applications. Red-teaming tools in this section are for authorized testing only. Autonomous security-testing agents such as PentAGI are listed in Awesome Craft Agents. General policy engines such as Open Policy Agent, Cedar, OpenFGA and Kyverno are listed under Cloud and container security, and SBOM tools such as Syft are listed under Vulnerability, dependency and secrets scanning.

- [DeepTeam](https://github.com/confident-ai/deepteam) - Open-source red teaming framework for LLM systems that simulates attacks such as jailbreaking, prompt injection and multi-turn exploitation to uncover vulnerabilities in agents, RAG pipelines and chatbots. The README says the project has moved into the deepeval.red_team module of DeepEval and that this package will be deprecated on 30 January 2027. Use only on systems you own or have permission to test. ![Stars](https://img.shields.io/github/stars/confident-ai/deepteam?style=flat-square&label=%E2%AD%90)
- [garak](https://github.com/NVIDIA/garak) - LLM vulnerability scanner. Use only on systems you own or have permission to test. Autonomous security-testing agents such as PentAGI are listed in Awesome Craft Agents. ![Stars](https://img.shields.io/github/stars/NVIDIA/garak?style=flat-square&label=%E2%AD%90)
- [Giskard](https://github.com/Giskard-AI/giskard-oss) - Open-source evaluation, red-teaming and test-generation library for LLM agents, including a vulnerability scanner and RAG evaluation in giskard-scan. The repository was previously published as giskard-ai/giskard. The README says Giskard v2 remains available but is no longer actively maintained. Use only on systems you own or have permission to test. ![Stars](https://img.shields.io/github/stars/Giskard-AI/giskard-oss?style=flat-square&label=%E2%AD%90)
- [Guardrails AI](https://github.com/guardrails-ai/guardrails) - Python framework that runs input and output guards in an application to detect, quantify and mitigate specific types of risks, and that can also generate structured data from LLMs. ![Stars](https://img.shields.io/github/stars/guardrails-ai/guardrails?style=flat-square&label=%E2%AD%90)
- [Langfuse](https://github.com/langfuse/langfuse) - Open-source AI engineering platform for agent evaluations and observability, including tracing, prompt management and cost tracking. It can be self-hosted or used as Langfuse Cloud. The core is MIT-licensed; content under the ee directories uses a separate commercial Enterprise license, so this is an open-core project. ![Stars](https://img.shields.io/github/stars/langfuse/langfuse?style=flat-square&label=%E2%AD%90)
- [LlamaFirewall](https://github.com/meta-llama/PurpleLlama) - Framework in Meta's PurpleLlama repository for detecting and mitigating AI-centric security risks across LLM chat and multi-step agent operations, with scanners for prompt injection, alignment, generated code and custom regex filters. The LlamaFirewall directory is licensed under MIT. The repository root uses the Llama 3.2 Community License, which is not an OSI licence, and Prompt Guard 2 model files in the same tree use the Llama 4 Community License, which is also not an OSI licence. ![Stars](https://img.shields.io/github/stars/meta-llama/PurpleLlama?style=flat-square&label=%E2%AD%90)
- [Model Signing](https://github.com/sigstore/model-transparency) - Sigstore project, developed with the Open Source Security Foundation, for signing and verifying machine-learning models so a downloaded version can be checked against a trusted identity. The licence file is Apache 2.0. ![Stars](https://img.shields.io/github/stars/sigstore/model-transparency?style=flat-square&label=%E2%AD%90)
- [ModelAudit](https://github.com/promptfoo/modelaudit) - Static security scanner for AI and ML model files that detects malicious code, potential backdoor indicators and vulnerabilities without loading or executing the model. ![Stars](https://img.shields.io/github/stars/promptfoo/modelaudit?style=flat-square&label=%E2%AD%90)
- [ModelScan](https://github.com/protectai/modelscan) - Open-source scanner from Protect AI that looks for unsafe code in serialized machine-learning models. It supports H5, Pickle and SavedModel formats used with PyTorch, TensorFlow, Keras, scikit-learn and XGBoost. ![Stars](https://img.shields.io/github/stars/protectai/modelscan?style=flat-square&label=%E2%AD%90)
- [NeMo Guardrails](https://github.com/NVIDIA-NeMo/Guardrails) - Open-source toolkit for adding programmable guardrails to LLM-based conversational applications. The repository was previously published as NVIDIA/NeMo-Guardrails. The licence file is Apache 2.0. ![Stars](https://img.shields.io/github/stars/NVIDIA-NeMo/Guardrails?style=flat-square&label=%E2%AD%90)
- [OpenTelemetry GenAI conventions](https://github.com/open-telemetry/semantic-conventions-genai) - Semantic conventions for generative AI, including spans, metrics and events for GenAI clients, MCP and provider-specific conventions. The repository extends the core OpenTelemetry Semantic Conventions. ![Stars](https://img.shields.io/github/stars/open-telemetry/semantic-conventions-genai?style=flat-square&label=%E2%AD%90)
- [Phoenix](https://github.com/Arize-ai/phoenix) - AI observability platform for tracing, evaluation, datasets and prompt experimentation. The README says the software is licensed under the Elastic License 2.0, which is not an OSI licence. Arize also offers a managed Arize AX product. ![Stars](https://img.shields.io/github/stars/Arize-ai/phoenix?style=flat-square&label=%E2%AD%90)
- [PickleScan](https://github.com/mmaitre314/picklescan) - Security scanner that detects Python Pickle files performing suspicious actions, such as calling eval. ![Stars](https://img.shields.io/github/stars/mmaitre314/picklescan?style=flat-square&label=%E2%AD%90)
- [PIGuard](https://github.com/leolee99/PIGuard) - Official implementation of the ACL 2025 paper on a prompt-injection guardrail that aims to reduce over-defense on benign inputs. The repository's last public push was on 4 December 2025. ![Stars](https://img.shields.io/github/stars/leolee99/PIGuard?style=flat-square&label=%E2%AD%90)
- [Presidio](https://github.com/data-privacy-stack/presidio) - Context-aware PII identification and anonymization SDK for text, images and structured data, with predefined or custom recognizers. The project has moved from microsoft/presidio to a community-governed repository under Data Privacy Stack. The licence is MIT. ![Stars](https://img.shields.io/github/stars/data-privacy-stack/presidio?style=flat-square&label=%E2%AD%90)
- [promptfoo](https://github.com/promptfoo/promptfoo) - Tool for testing prompts, agents and RAG systems, including red teaming and vulnerability scanning for AI applications, with command-line and CI/CD integration. Use only on systems you own or have permission to test. ![Stars](https://img.shields.io/github/stars/promptfoo/promptfoo?style=flat-square&label=%E2%AD%90)
- [PyRIT](https://github.com/microsoft/PyRIT) - Open-source AI red-teaming toolkit from Microsoft for testing generative AI systems with automated scans, adaptive multi-turn attacks and a web UI. The repository was previously published as Azure/PyRIT, which is now archived. Use only on systems you own or have permission to test. ![Stars](https://img.shields.io/github/stars/microsoft/PyRIT?style=flat-square&label=%E2%AD%90)

## Related lists

Other lists in the Awesome Craft series:

- [Awesome Craft](https://github.com/EdisonTKPcom/Awesome-Craft) - A curated list of open-source, self-hostable alternatives to popular SaaS tools.
- [Awesome Craft 3DPrinting](https://github.com/EdisonTKPcom/Awesome-Craft-3DPrinting) - A curated list of open-source 3D printing tools, including slicers, firmware, printer hosts, CAD and model tools, mesh repair, printer designs, resin tools and AI print-failure detection.
- [Awesome Craft Agents](https://github.com/EdisonTKPcom/Awesome-Craft-Agents) - A curated list of open-source chat apps, coding agents, self-hosted agent bots, workflow automation and image-generation UIs.
- [Awesome Craft AI](https://github.com/EdisonTKPcom/Awesome-Craft-AI) - A curated list of open-source, self-hostable AI runtimes, servers, Hugging Face libraries and related infrastructure.
- [Awesome Craft AWS](https://github.com/EdisonTKPcom/Awesome-Craft-AWS) - A curated list of open-source tools for Amazon Web Services, including official SDKs and CLIs, infrastructure as code, local emulators, EKS and container tools, serverless frameworks, AI tooling, cost and FinOps utilities, security posture tools and learning material.
- [Awesome Craft Azure](https://github.com/EdisonTKPcom/Awesome-Craft-Azure) - A curated list of open-source Azure tools, including official SDKs and CLIs, Bicep and other infrastructure as code, Functions and Container Apps tooling, local emulators, AKS and cloud-native tools, Azure AI samples, cost and governance, and security posture tools.
- [Awesome Craft Bitcoin](https://github.com/EdisonTKPcom/Awesome-Craft-Bitcoin) - A curated list of open-source Bitcoin full nodes, Lightning implementations, wallets, libraries, explorers, hardware-wallet firmware and self-hosted node operating systems.
- [Awesome Craft BSC](https://github.com/EdisonTKPcom/Awesome-Craft-BSC) - A curated list of verified open-source clients, SDKs, dev tools and protocol code for BNB Smart Chain and opBNB.
- [Awesome Craft Canva](https://github.com/EdisonTKPcom/Awesome-Craft-Canva) - A curated list of open-source tools in the Canva ecosystem, including official Apps SDK and Connect API starter kits, Canva CLI and n8n tooling, agent skills and MCP clients, community Connect API integrations, and open-source design editors, canvas libraries and programmatic graphics tools.
- [Awesome Craft ClickUp](https://github.com/EdisonTKPcom/Awesome-Craft-ClickUp) - A curated list of open-source ClickUp tools, including API clients, CLIs, MCP servers and self-hosted project-management alternatives.
- [Awesome Craft CodeGen](https://github.com/EdisonTKPcom/Awesome-Craft-CodeGen) - A curated list of open-source code-generation tools, including open code models, DeepSeek models and tooling, coding harnesses, app and UI generators, IDE assistants, review and test generators, local serving, benchmarks and prompt collections.
- [Awesome Craft Copilot](https://github.com/EdisonTKPcom/Awesome-Craft-Copilot) - A curated list of open-source tools for Microsoft 365 Copilot, including the Agents Toolkit, declarative agents, Copilot Studio, Graph connectors, the Agents SDK, samples and prompt libraries.
- [Awesome Craft Creative](https://github.com/EdisonTKPcom/Awesome-Craft-Creative) - A curated list of open-source creative apps, including the storytold Craft App Suite and tools for photo, video, animation, 3D, audio and design.
- [Awesome Craft CUDA](https://github.com/EdisonTKPcom/Awesome-Craft-CUDA) - A curated list of open-source CUDA learning material, kernel libraries, tooling and portability projects.
- [Awesome Craft Databricks](https://github.com/EdisonTKPcom/Awesome-Craft-Databricks) - A curated list of open-source tools in the Databricks ecosystem, including Apache Spark and Delta Lake, Unity Catalog, MLflow, Mosaic training libraries, official SDKs and CLIs, SQL connectors, Terraform and dbt tooling, Databricks Labs utilities, and lakehouse interop projects.
- [Awesome Craft DeepSeek](https://github.com/EdisonTKPcom/Awesome-Craft-DeepSeek) - A curated list of official DeepSeek repositories and open-source harnesses, serving engines, eval tools and fine-tuning stacks that work with DeepSeek models.
- [Awesome Craft DesignSystem](https://github.com/EdisonTKPcom/Awesome-Craft-DesignSystem) - A curated list of open-source design-system tools, including design editors and Figma alternatives, component libraries, company design systems, design tokens, documentation workshops, Figma API and MCP tools, AI design-to-code agents and accessibility linters.
- [Awesome Craft DevOps](https://github.com/EdisonTKPcom/Awesome-Craft-DevOps) - A curated list of open-source, self-hostable alternatives to popular DevOps and hosting SaaS tools.
- [Awesome Craft DNA](https://github.com/EdisonTKPcom/Awesome-Craft-DNA) - A curated list of open-source tools for DNA, genomics and synthetic biology.
- [Awesome Craft Dynamics365](https://github.com/EdisonTKPcom/Awesome-Craft-Dynamics365) - A curated list of open-source tools for Microsoft Dynamics 365, Dataverse and Power Platform, including admin toolboxes, PCF controls, CLI and ALM, SDKs, testing, starter kits and data migration.
- [Awesome Craft Ethereum](https://github.com/EdisonTKPcom/Awesome-Craft-Ethereum) - A curated list of verified open-source Ethereum clients, SDKs, dev frameworks, wallets and security tools.
- [Awesome Craft EV](https://github.com/EdisonTKPcom/Awesome-Craft-EV) - A curated list of open-source software and hardware for electric vehicles and charging.
- [Awesome Craft GCP](https://github.com/EdisonTKPcom/Awesome-Craft-GCP) - A curated list of open-source tools for Google Cloud, including official client libraries, Terraform and Pulumi providers, the Cloud Foundation Toolkit, GKE and container tools, local emulators, Functions Framework and Cloud Run samples, data and BigQuery tools, Vertex AI and MCP tooling, security and FinOps utilities and learning material.
- [Awesome Craft Gemini](https://github.com/EdisonTKPcom/Awesome-Craft-Gemini) - A curated list of open-source tools around Google Gemini and NotebookLM, including official CLIs and SDKs, cookbooks, the Agent Development Kit, NotebookLM alternatives, podcast generators and unofficial NotebookLM tooling.
- [Awesome Craft GitHub](https://github.com/EdisonTKPcom/Awesome-Craft-GitHub) - A curated list of open-source tools for GitHub and GitHub Copilot, including the gh CLI and extensions, GitHub Actions, Octokit SDKs, the GitHub MCP server, Copilot SDK and CLI, prompt collections, Copilot alternatives, Probot apps, self-hosted runners and GitHub Pages tooling.
- [Awesome Craft GTA6](https://github.com/EdisonTKPcom/Awesome-Craft-GTA6) - A curated list of open-source tools around Grand Theft Auto, centred on the GTA V and RAGE-engine ecosystem that later GTA VI PC tooling may build on, including script hooks and SDKs, FiveM and roleplay frameworks, RAGE asset tools, map and data projects, loaders and learning material.
- [Awesome Craft Hardware](https://github.com/EdisonTKPcom/Awesome-Craft-Hardware) - A curated list of open-source tools for PCB, FPGA, ASIC and chip design.
- [Awesome Craft HomeRobot](https://github.com/EdisonTKPcom/Awesome-Craft-HomeRobot) - A curated list of open-source home robots, centred on robot vacuums, including open vacuum builds, cloud-free firmware and local control for vacuums you own, Home Assistant integrations and map cards, ROS 2 home navigation, mobile manipulators and lawn-mower robots.
- [Awesome Craft Hyperliquid](https://github.com/EdisonTKPcom/Awesome-Craft-Hyperliquid) - A curated list of verified open-source SDKs, node tools, analytics and community libraries for the Hyperliquid ecosystem.
- [Awesome Craft Hyperloop](https://github.com/EdisonTKPcom/Awesome-Craft-Hyperloop) - A curated list of open-source hyperloop student-pod software, control and BMS firmware, levitation and propulsion models, and related simulation tools.
- [Awesome Craft ImageGen](https://github.com/EdisonTKPcom/Awesome-Craft-ImageGen) - A curated list of open-source image generation tools, including open models, local UIs, libraries, LoRA trainers, ControlNet and editing, upscaling, ComfyUI node packs, and serving and acceleration.
- [Awesome Craft Jarvis](https://github.com/EdisonTKPcom/Awesome-Craft-Jarvis) - A curated list of open-source tools to run a personal JARVIS-style AI assistant locally, including dashboards, agent runtimes, voice, MCP connections and memory.
- [Awesome Craft macOS](https://github.com/EdisonTKPcom/Awesome-Craft-macOS) - A curated list of open-source macOS apps and tools, including window managers, menu bar utilities, launchers, package managers, terminals, system utilities, media tools, virtualization, Swift development and privacy tools.
- [Awesome Craft Malaysia](https://github.com/EdisonTKPcom/Awesome-Craft-Malaysia) - A curated list of open-source tools useful to Malaysian SMEs, with verified MyInvois support called out separately.
- [Awesome Craft Mars](https://github.com/EdisonTKPcom/Awesome-Craft-Mars) - A curated list of open-source tools and open data for Mars missions and settlement planning.
- [Awesome Craft Microsoft365](https://github.com/EdisonTKPcom/Awesome-Craft-Microsoft365) - A curated list of open-source tools for Microsoft 365, including Microsoft Graph SDKs and CLIs, PnP libraries, SharePoint Framework samples and tools, Teams and Office add-in tooling, Entra and Exchange admin and security-assessment tools, and learning resources.
- [Awesome Craft Monday](https://github.com/EdisonTKPcom/Awesome-Craft-Monday) - A curated list of open-source monday.com tools, including official SDKs and CLIs, the apps framework and examples, MCP servers, integrations, and self-hosted board and project-management alternatives.
- [Awesome Craft Neuralink](https://github.com/EdisonTKPcom/Awesome-Craft-Neuralink) - A curated list of open-source tools adjacent to intracortical brain-computer interfaces, including spike sorting, neural decoding, data standards and open recording hardware.
- [Awesome Craft Neuro](https://github.com/EdisonTKPcom/Awesome-Craft-Neuro) - A curated list of open-source tools for brain-computer interfaces, electrophysiology and neurotechnology.
- [Awesome Craft Notion](https://github.com/EdisonTKPcom/Awesome-Craft-Notion) - A curated list of open-source Notion tools, including official SDKs, MCP servers, exporters, renderers and self-hosted wiki and workspace alternatives.
- [Awesome Craft PersonalFinance](https://github.com/EdisonTKPcom/Awesome-Craft-PersonalFinance) - A curated list of open-source personal-finance tools, including budgeting and money trackers, plain-text and double-entry bookkeeping, investment and portfolio trackers, mortgage and housing calculators, shared expenses, tax helpers and rental management.
- [Awesome Craft QuantumComputing](https://github.com/EdisonTKPcom/Awesome-Craft-QuantumComputing) - A curated list of open-source quantum computing tools, including SDKs, simulators, compilers, error-correction libraries, quantum chemistry packages and learning repositories.
- [Awesome Craft Robotics](https://github.com/EdisonTKPcom/Awesome-Craft-Robotics) - A curated list of open-source robotics software and hardware, including Microduck, Unitree SDKs, open humanoids, arms, simulation and middleware.
- [Awesome Craft Salesforce](https://github.com/EdisonTKPcom/Awesome-Craft-Salesforce) - A curated list of open-source tools for Salesforce development, including CLI and DX tools, Lightning Web Components, Apex frameworks, DevOps and CI, data tools, client libraries and AI integrations.
- [Awesome Craft SAP](https://github.com/EdisonTKPcom/Awesome-Craft-SAP) - A curated list of open-source tools for SAP landscapes, including ABAP tooling, CAP plugins, OpenUI5 and Fiori tools, BTP SDKs, connectors, testing, CI/CD and community samples.
- [Awesome Craft SecondBrain](https://github.com/EdisonTKPcom/Awesome-Craft-SecondBrain) - A curated list of open-source tools for a personal second brain, including knowledge apps, LLM memory layers, RAG over notes, capture tools, MCP servers and knowledge graphs.
- [Awesome Craft Solana](https://github.com/EdisonTKPcom/Awesome-Craft-Solana) - A curated list of verified open-source Solana clients, SDKs, frameworks, explorers and program libraries.
- [Awesome Craft Space](https://github.com/EdisonTKPcom/Awesome-Craft-Space) - A curated list of open-source tools for spaceflight and rockets, covering orbit simulation, telemetry, launch data and more.
- [Awesome Craft Spark](https://github.com/EdisonTKPcom/Awesome-Craft-Spark) - A curated list of open-source natural-language prompt-to-app builders in the spirit of the retired GitHub Spark, including local and in-browser builders, self-hosted builder platforms, artifact and UI generators, archived legacy generators, and the sandboxes and runtimes they run on.
- [Awesome Craft Starlink](https://github.com/EdisonTKPcom/Awesome-Craft-Starlink) - A curated list of open-source tools for Starlink and other LEO satellite internet systems.
- [Awesome Craft Steam](https://github.com/EdisonTKPcom/Awesome-Craft-Steam) - A curated list of open-source tools around the Steam platform and PC gaming, including Proton and Wine compatibility, Steam Deck and SteamOS, library tools, Steamworks wrappers, the Steam Web API, dedicated servers, workshop modding and overlays.
- [Awesome Craft UFO](https://github.com/EdisonTKPcom/Awesome-Craft-UFO) - A curated list of open-source tools for sky observation and UAP-related data work, including all-sky cameras, meteor and fireball detection, aircraft and satellite identification, and planetarium software.
- [Awesome Craft Video](https://github.com/EdisonTKPcom/Awesome-Craft-Video) - A curated list of open-source video-making tools, including programmatic video, short-video automation, captions, FFmpeg tooling, cutting and assembly, screen recording and motion-graphics runtimes.
- [Awesome Craft VideoGen](https://github.com/EdisonTKPcom/Awesome-Craft-VideoGen) - A curated list of open-source video generation tools, including open text-to-video and image-to-video models, portrait animation, ComfyUI video workflows, video LoRA training, interpolation and upscaling, acceleration and evaluation.
- [Awesome Craft Web3](https://github.com/EdisonTKPcom/Awesome-Craft-Web3) - A curated list of open-source DEX protocol code, self-custody software, indexers, frameworks and Blockchain infrastructure.


## Star history

[![Star History Chart](https://api.star-history.com/chart?repos=EdisonTKPcom/Awesome-Craft-Cybersecurity&amp;type=Date)](https://www.star-history.com/#EdisonTKPcom/Awesome-Craft-Cybersecurity&Date)

## Contributing

Contributions welcome! Read the [contribution guidelines](contributing.md) first.

<div align="center">

If this list helped you find a tool, give it a ⭐ so others can find it.

</div>
