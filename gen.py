#!/usr/bin/env python3
import csv
import urllib.parse as U
from pathlib import Path

ROOT = Path(__file__).resolve().parent
S = {}
for r in csv.reader((ROOT / "stats.tsv").open(), delimiter="\t"):
    stars = int(r[1]) if len(r) > 1 and r[1] != "" else None
    forks = int(r[2]) if len(r) > 2 and r[2] != "" else None
    S[r[0]] = {
        "stars": stars,
        "forks": forks,
        "lic": r[3] if len(r) > 3 and r[3] else "none",
        "lang": r[4] if len(r) > 4 and r[4] else "none",
        "push": r[5] if len(r) > 5 else "",
        "archived": (r[6] == "1") if len(r) > 6 else False,
    }

LICNAME = {"NOASSERTION": "Custom", "none": "None", "OTHER": "Custom"}
AS = "2026-11-26"
ACTIVE_SINCE = "2026-10-27"

RELATED_ALL = [
    ("Awesome Craft", "Awesome-Craft", "A curated list of open-source, self-hostable alternatives to popular SaaS tools."),
    ("Awesome Craft 3DPrinting", "Awesome-Craft-3DPrinting", "A curated list of open-source 3D printing tools, including slicers, firmware, printer hosts, CAD and model tools, mesh repair, printer designs, resin tools and AI print-failure detection."),
    ("Awesome Craft Agents", "Awesome-Craft-Agents", "A curated list of open-source chat apps, coding agents, self-hosted agent bots, workflow automation and image-generation UIs."),
    ("Awesome Craft AI", "Awesome-Craft-AI", "A curated list of open-source, self-hostable AI runtimes, servers, Hugging Face libraries and related infrastructure."),
    ("Awesome Craft BSC", "Awesome-Craft-BSC", "A curated list of verified open-source clients, SDKs, dev tools and protocol code for BNB Smart Chain and opBNB."),
    ("Awesome Craft Copilot", "Awesome-Craft-Copilot", "A curated list of open-source tools for Microsoft 365 Copilot, including the Agents Toolkit, declarative agents, Copilot Studio, Graph connectors, the Agents SDK, samples and prompt libraries."),
    ("Awesome Craft Creative", "Awesome-Craft-Creative", "A curated list of open-source creative apps, including the storytold Craft App Suite and tools for photo, video, animation, 3D, audio and design."),
    ("Awesome Craft CUDA", "Awesome-Craft-CUDA", "A curated list of open-source CUDA learning material, kernel libraries, tooling and portability projects."),
    ("Awesome Craft Cybersecurity", "Awesome-Craft-Cybersecurity", "A curated list of open-source cybersecurity tools, including recon and scanning, web app testing, vulnerability and secrets scanning, SIEM and detection, network monitoring and IDS, cloud and container security, forensics, threat intelligence and AI security."),
    ("Awesome Craft DeepSeek", "Awesome-Craft-DeepSeek", "A curated list of official DeepSeek repositories and open-source harnesses, serving engines, eval tools and fine-tuning stacks that work with DeepSeek models."),
    ("Awesome Craft DevOps", "Awesome-Craft-DevOps", "A curated list of open-source, self-hostable alternatives to popular DevOps and hosting SaaS tools."),
    ("Awesome Craft DNA", "Awesome-Craft-DNA", "A curated list of open-source tools for DNA, genomics and synthetic biology."),
    ("Awesome Craft Dynamics365", "Awesome-Craft-Dynamics365", "A curated list of open-source tools for Microsoft Dynamics 365, Dataverse and Power Platform, including admin toolboxes, PCF controls, CLI and ALM, SDKs, testing, starter kits and data migration."),
    ("Awesome Craft Ethereum", "Awesome-Craft-Ethereum", "A curated list of verified open-source Ethereum clients, SDKs, dev frameworks, wallets and security tools."),
    ("Awesome Craft EV", "Awesome-Craft-EV", "A curated list of open-source software and hardware for electric vehicles and charging."),
    ("Awesome Craft Gemini", "Awesome-Craft-Gemini", "A curated list of open-source tools around Google Gemini and NotebookLM, including official CLIs and SDKs, cookbooks, the Agent Development Kit, NotebookLM alternatives, podcast generators and unofficial NotebookLM tooling."),
    ("Awesome Craft GitHub", "Awesome-Craft-GitHub", "A curated list of open-source tools for GitHub and GitHub Copilot, including the gh CLI and extensions, GitHub Actions, Octokit SDKs, the GitHub MCP server, Copilot SDK and CLI, prompt collections, Copilot alternatives, Probot apps, self-hosted runners and GitHub Pages tooling."),
    ("Awesome Craft Hardware", "Awesome-Craft-Hardware", "A curated list of open-source tools for PCB, FPGA, ASIC and chip design."),
    ("Awesome Craft Hyperliquid", "Awesome-Craft-Hyperliquid", "A curated list of verified open-source SDKs, node tools, analytics and community libraries for the Hyperliquid ecosystem."),
    ("Awesome Craft Jarvis", "Awesome-Craft-Jarvis", "A curated list of open-source tools to run a personal JARVIS-style AI assistant locally, including dashboards, agent runtimes, voice, MCP connections and memory."),
    ("Awesome Craft Malaysia", "Awesome-Craft-Malaysia", "A curated list of open-source tools useful to Malaysian SMEs, with verified MyInvois support called out separately."),
    ("Awesome Craft Mars", "Awesome-Craft-Mars", "A curated list of open-source tools and open data for Mars missions and settlement planning."),
    ("Awesome Craft Neuro", "Awesome-Craft-Neuro", "A curated list of open-source tools for brain-computer interfaces, electrophysiology and neurotechnology."),
    ("Awesome Craft Robotics", "Awesome-Craft-Robotics", "A curated list of open-source robotics software and hardware, including Microduck, Unitree SDKs, open humanoids, arms, simulation and middleware."),
    ("Awesome Craft Salesforce", "Awesome-Craft-Salesforce", "A curated list of open-source tools for Salesforce development, including CLI and DX tools, Lightning Web Components, Apex frameworks, DevOps and CI, data tools, client libraries and AI integrations."),
    ("Awesome Craft SAP", "Awesome-Craft-SAP", "A curated list of open-source tools for SAP landscapes, including ABAP tooling, CAP plugins, OpenUI5 and Fiori tools, BTP SDKs, connectors, testing, CI/CD and community samples."),
    ("Awesome Craft SecondBrain", "Awesome-Craft-SecondBrain", "A curated list of open-source tools for a personal second brain, including knowledge apps, LLM memory layers, RAG over notes, capture tools, MCP servers and knowledge graphs."),
    ("Awesome Craft Solana", "Awesome-Craft-Solana", "A curated list of verified open-source Solana clients, SDKs, frameworks, explorers and program libraries."),
    ("Awesome Craft Space", "Awesome-Craft-Space", "A curated list of open-source tools for spaceflight and rockets, covering orbit simulation, telemetry, launch data and more."),
    ("Awesome Craft Starlink", "Awesome-Craft-Starlink", "A curated list of open-source tools for Starlink and other LEO satellite internet systems."),
    ("Awesome Craft Web3", "Awesome-Craft-Web3", "A curated list of open-source DEX protocol code, self-custody software, indexers, frameworks and Blockchain infrastructure."),
]

TITLE = "Awesome Craft Cybersecurity"
SLUG = "Awesome-Craft-Cybersecurity"
TAGLINE = "A curated list of open-source cybersecurity tools, including recon and scanning, web app testing, vulnerability and secrets scanning, SIEM and detection, network monitoring and IDS, cloud and container security, forensics, threat intelligence and AI security."
SVG = "craft-cybersecurity.svg"
SVG_ALT = "Pixel-art workshop with a shield cabinet, a packet scope and a lock-and-log board on a workbench, labelled CRAFT CYBER"
LEAD = (
    "Open-source tools can now cover a large part of a security workflow: recon and scanning, "
    "web application testing, vulnerability and secrets scanning, SIEM and detection, network "
    "monitoring and intrusion detection, cloud and container security, forensics and malware "
    "analysis, threat intelligence, and testing of LLM applications. Offensive tools in this "
    "list are for authorized testing only: use them only on systems you own or have explicit "
    "permission to test. Autonomous security-testing agents such as PentAGI are listed in "
    "Awesome Craft Agents, not here. Every GitHub entry below was checked on 2026-11-26. "
    "Check each project's licence before you use it. Some projects use a custom or source-available "
    "licence rather than an OSI licence, some mix licences in one tree, and some have a paid "
    "edition alongside the open-source code; those cases are flagged in the entry text."
)
LICENCE_NOTE = (
    "Read each project licence before you use it. Some tools use a custom or source-available "
    "licence rather than an OSI licence, including the Nmap Public Source License, the WPScan "
    "Public Source License, Elastic License 2.0, the Volatility Software License, the "
    "Detection Rule License and the Llama Community License. Mixed-licence repositories and open-core projects with a paid "
    "edition are also flagged in the entry text."
)

C = [
    (
        "Recon and scanning",
        None,
        [
            (
                "Amass",
                "owasp-amass/amass",
                "OWASP project for network mapping of attack surfaces and external asset discovery, using open-source information gathering and active reconnaissance. The licence file is Apache 2.0. Use only on systems you own or have permission to test.",
            ),
            (
                "httpx",
                "projectdiscovery/httpx",
                "Fast, multi-purpose HTTP toolkit for running multiple probes, built on retryablehttp and designed to keep results reliable as thread counts increase. Use only on systems you own or have permission to test.",
            ),
            (
                "Impacket",
                "fortra/impacket",
                "Collection of Python classes for working with network protocols, with low-level access to packets and protocol implementations such as SMB and MSRPC, plus example tools. Originally created by SecureAuth and now maintained by Fortra's Core Security. The licence is a slightly modified Apache Software License 1.1. Use only on systems you own or have permission to test.",
            ),
            (
                "Masscan",
                "robertdavidgraham/masscan",
                "Internet-scale port scanner whose README describes it as able to scan the entire Internet in under 5 minutes, with usage similar to Nmap. Use only on systems you own or have permission to test.",
            ),
            (
                "Metasploit Framework",
                "rapid7/metasploit-framework",
                "Open-source exploitation framework released under a 3-clause BSD licence, with some bundled third-party components under other licences. Use only on systems you own or have permission to test.",
            ),
            (
                "Nmap",
                "nmap/nmap",
                "Network mapper for host discovery, port scanning and service detection, with the Zenmap graphical front-end. This GitHub repository is a mirror of the official Subversion tree. It is released under the Nmap Public Source License, which the README says is based on but not compatible with GPLv2, and a commercial OEM licence is also offered. Use only on systems you own or have permission to test.",
            ),
            (
                "Nuclei",
                "projectdiscovery/nuclei",
                "Fast, customizable vulnerability scanner that uses a YAML-based DSL to find issues in applications, APIs, networks, DNS and cloud configurations. Use only on systems you own or have permission to test.",
            ),
            (
                "Subfinder",
                "projectdiscovery/subfinder",
                "Passive subdomain discovery tool that returns valid subdomains for a site from online sources. Use only on systems you own or have permission to test.",
            ),
        ],
    ),
    (
        "Web app testing",
        None,
        [
            (
                "Feroxbuster",
                "epi052/feroxbuster",
                "Fast, simple, recursive content discovery tool written in Rust. The README says official downloads come from this GitHub repository and from a commercial site at feroxbuster.pro, and that feroxbuster.com is not affiliated. Use only on systems you own or have permission to test.",
            ),
            (
                "ffuf",
                "ffuf/ffuf",
                "Fast web fuzzer written in Go, used for content discovery, virtual-host discovery and parameter or POST-data fuzzing. Use only on systems you own or have permission to test.",
            ),
            (
                "Gobuster",
                "OJ/gobuster",
                "Directory, file, DNS and virtual-host brute-forcing tool written in Go, with additional modes such as S3, GCS, TFTP and fuzzing. This snapshot last saw a push on 2026-01-13. Use only on systems you own or have permission to test.",
            ),
            (
                "Katana",
                "projectdiscovery/katana",
                "Web crawling and spidering framework with standard and headless modes, JavaScript parsing, form filling, scope control and configurable input and output. Use only on systems you own or have permission to test.",
            ),
            (
                "sqlmap",
                "sqlmapproject/sqlmap",
                "Penetration testing tool that automates detection and exploitation of SQL injection flaws and takeover of database servers. The licence is GPLv2 or later with additional clarifications, and the licence file also offers commercial licences for embedding. Use only on systems you own or have permission to test.",
            ),
            (
                "WPScan",
                "wpscanteam/wpscan",
                "WordPress security scanner for testing the security of WordPress sites. It is dual-licensed under the WPScan Public Source License, which is not an OSI licence; commercialization requires a commercial licence. Use only on systems you own or have permission to test.",
            ),
            (
                "ZAP",
                "zaproxy/zaproxy",
                "Zed Attack Proxy (ZAP), a free and open source web application scanner for finding vulnerabilities during development, testing and manual penetration testing. Use only on systems you own or have permission to test.",
            ),
        ],
    ),
    (
        "Vulnerability, dependency and secrets scanning",
        None,
        [
            (
                "detect-secrets",
                "Yelp/detect-secrets",
                "Tool for detecting and preventing secrets in code. This snapshot last saw a push on 2026-04-02.",
            ),
            (
                "Gitleaks",
                "gitleaks/gitleaks",
                "Tool for finding secrets such as API keys and credentials in Git repositories and other sources.",
            ),
            (
                "Grype",
                "anchore/grype",
                "Vulnerability scanner for container images and filesystems.",
            ),
            (
                "OSV-Scanner",
                "google/osv-scanner",
                "Vulnerability scanner written in Go that uses vulnerability data from osv.dev.",
            ),
            (
                "OWASP Dependency-Check",
                "dependency-check/DependencyCheck",
                "Software composition analysis utility that detects publicly disclosed vulnerabilities in application dependencies. The repository was previously published as jeremylong/DependencyCheck, which is now archived.",
            ),
            (
                "Semgrep",
                "semgrep/semgrep",
                "Lightweight static analysis tool for many languages, used to find bug variants with patterns that look like source code. The repository is licensed under LGPL 2.1.",
            ),
            (
                "Syft",
                "anchore/syft",
                "CLI tool and Go library for generating a Software Bill of Materials from container images, filesystems and archives, with output formats including CycloneDX, SPDX and Syft JSON. It is designed to work with the Grype vulnerability scanner.",
            ),
            (
                "Trivy",
                "aquasecurity/trivy",
                "Security scanner for container images, filesystems, Git repositories, virtual machine images and Kubernetes, covering vulnerabilities, misconfigurations, secrets, licences and SBOMs.",
            ),
            (
                "TruffleHog",
                "trufflesecurity/trufflehog",
                "Tool for finding, verifying and analysing leaked credentials. The open-source project is licensed under AGPL-3.0. The README also describes a paid TruffleHog Enterprise product.",
            ),
        ],
    ),
    (
        "SIEM, detection and response",
        None,
        [
            (
                "IRIS",
                "dfir-iris/iris-web",
                "Web-based collaborative platform for incident responders to share technical details during investigations. The README describes the current version as v3.0.0-beta.1.",
            ),
            (
                "osquery",
                "osquery/osquery",
                "SQL-powered operating system instrumentation, monitoring and analytics framework for Linux, macOS and Windows. Contributions are dual-licensed under Apache 2.0 and GPL 2.0.",
            ),
            (
                "Security Onion",
                "Security-Onion-Solutions/securityonion",
                "Linux distribution for threat hunting, enterprise security monitoring and log management, bundling interfaces for alerting, dashboards, hunting, PCAP, detections and case management with tools such as osquery, CyberChef, Elasticsearch, Suricata and Zeek. The repository licence file is Elastic License 2.0, which is not an OSI licence. The README also describes a paid Security Onion Pro edition with additional enterprise features.",
            ),
            (
                "Sigma",
                "SigmaHQ/sigma",
                "Repository of generic detection and threat-hunting rules in the Sigma format, a generic signature format for SIEM systems. The Sigma specification is public domain; the rules are released under the Detection Rule License (DRL) 1.1, which is not an OSI licence.",
            ),
            (
                "Velociraptor",
                "Velocidex/velociraptor",
                "Endpoint visibility and collection framework for digital forensics and incident response, licensed under AGPL-3.0.",
            ),
            (
                "Wazuh",
                "wazuh/wazuh",
                "Open-source security platform for unified XDR and SIEM protection of endpoints and cloud workloads. The tree is mixed-licence: the engine is AGPL-3.0 or later, some shared libraries are GPL-2.0 or AGPL-3.0-or-later, and the rest is GPL-2.0.",
            ),
        ],
    ),
    (
        "Network monitoring and IDS",
        None,
        [
            (
                "Arkime",
                "arkime/arkime",
                "Large-scale network analysis and packet capture system that stores and indexes traffic in standard PCAP format, with a web interface and APIs for browsing, searching and exporting. The project was previously published as Moloch.",
            ),
            (
                "Snort 3",
                "snort3/snort3",
                "Network intrusion detection and prevention engine. The licence file is GPL 2.0, with a project-specific preamble.",
            ),
            (
                "Suricata",
                "OISF/suricata",
                "Network intrusion detection, intrusion prevention and network security monitoring engine developed by the Open Information Security Foundation and the Suricata community.",
            ),
            (
                "tcpdump",
                "the-tcpdump-group/tcpdump",
                "Command-line tool for network monitoring and data acquisition, using libpcap. The licence file is a BSD licence.",
            ),
            (
                "Wireshark",
                "wireshark/wireshark",
                "Network traffic analyser for Linux, macOS, BSD, other Unix-like systems and Windows, with the TShark command-line companion and editcap for capture-file conversion.",
            ),
            (
                "Zeek",
                "zeek/zeek",
                "Network security monitoring platform that analyses traffic and produces structured logs, previously known as Bro. The licence file is a BSD-style licence.",
            ),
        ],
    ),
    (
        "Cloud and container security",
        None,
        [
            (
                "Cedar",
                "cedar-policy/cedar",
                "Implementation of the Cedar policy language for writing and enforcing authorization policies in applications, including the cedar-policy crate, a CLI and a language server.",
            ),
            (
                "Checkov",
                "bridgecrewio/checkov",
                "Static analysis tool for finding misconfigurations and vulnerabilities at build time in infrastructure as code, container images and open-source packages.",
            ),
            (
                "Falco",
                "falcosecurity/falco",
                "Cloud-native runtime security tool for Linux that detects and alerts on abnormal behaviour and potential threats in real time, using kernel events such as syscalls and optional Kubernetes metadata. It is a CNCF graduated project, originally created by Sysdig.",
            ),
            (
                "kube-bench",
                "aquasecurity/kube-bench",
                "Checker that tests whether a Kubernetes cluster is deployed according to security best practices in the CIS Kubernetes Benchmark.",
            ),
            (
                "Kyverno",
                "kyverno/kyverno",
                "Kubernetes-native policy engine for platform engineering teams that validates, mutates, generates and cleans up resources using admission controls and background scans, and can verify container image signatures.",
            ),
            (
                "Open Policy Agent",
                "open-policy-agent/opa",
                "Open-source, general-purpose policy engine that enables unified, context-aware policy enforcement across the stack. It is a CNCF graduated project.",
            ),
            (
                "OpenFGA",
                "openfga/openfga",
                "High-performance authorization and permission engine inspired by Google Zanzibar, with HTTP and gRPC APIs and optional storage backends including PostgreSQL and MySQL.",
            ),
            (
                "Pacu",
                "RhinoSecurityLabs/pacu",
                "Amazon Web Services exploitation framework for testing the security of AWS environments. This snapshot last saw a push on 2026-03-24. Use only on accounts you own or have permission to test.",
            ),
            (
                "Prowler",
                "prowler-cloud/prowler",
                "Open-source cloud security tool that automates security and compliance checks across cloud environments. This repository hosts Prowler OSS, the CLI and local server. The README also points to Prowler Cloud.",
            ),
            (
                "Tracee",
                "aquasecurity/tracee",
                "Linux runtime security and forensics tool that uses eBPF.",
            ),
        ],
    ),
    (
        "Forensics and malware analysis",
        None,
        [
            (
                "capa",
                "mandiant/capa",
                "FLARE team's open-source tool for identifying capabilities in executable files.",
            ),
            (
                "CyberChef",
                "gchq/CyberChef",
                "Web app for encryption, encoding, compression and data analysis, described in the README as a cyber Swiss army knife.",
            ),
            (
                "Ghidra",
                "NationalSecurityAgency/ghidra",
                "Software reverse engineering framework from the National Security Agency.",
            ),
            (
                "radare2",
                "radareorg/radare2",
                "UNIX-like reverse engineering framework and command-line toolset. Most of the tree is licensed under LGPLv3; some dependencies and plugins use other licences, including GPL.",
            ),
            (
                "The Sleuth Kit",
                "sleuthkit/sleuthkit",
                "Library and collection of command-line digital forensics tools for investigating volume and file system data. There is no single root licence file; licenses/README.md describes a mix of the IBM Public License 1.0 and the Common Public License 1.0.",
            ),
            (
                "Volatility 3",
                "volatilityfoundation/volatility3",
                "Memory forensics framework for analysing runtime state from memory samples. It is released under the Volatility Software License 1.0, a custom copyleft licence that is not an OSI licence.",
            ),
            (
                "YARA",
                "VirusTotal/yara",
                "Pattern-matching tool for identifying and classifying malware and other files from textual or binary patterns.",
            ),
        ],
    ),
    (
        "Threat intelligence",
        None,
        [
            (
                "Caldera",
                "mitre/caldera",
                "Automated adversary emulation platform from MITRE, used to run security exercises against a network.",
            ),
            (
                "IntelOwl",
                "intelowlproject/IntelOwl",
                "Open-source platform for managing threat intelligence at scale, licensed under AGPL-3.0.",
            ),
            (
                "MISP",
                "MISP/MISP",
                "Open-source threat intelligence and sharing platform, licensed under AGPL-3.0.",
            ),
            (
                "OpenCTI",
                "OpenCTI-Platform/opencti",
                "Open cyber threat intelligence platform. The Community Edition is licensed under Apache 2.0; the Enterprise Edition uses a separate OpenCTI Enterprise Edition licence, and source files are marked accordingly.",
            ),
            (
                "Yeti",
                "yeti-platform/yeti",
                "Threat intelligence platform for organizing observables, indicators of compromise and threat knowledge.",
            ),
        ],
    ),
    (
        "AI security",
        None,
        [
            (
                "DeepTeam",
                "confident-ai/deepteam",
                "Open-source red teaming framework for LLM systems that simulates attacks such as jailbreaking, prompt injection and multi-turn exploitation to uncover vulnerabilities in agents, RAG pipelines and chatbots. The README says the project has moved into the deepeval.red_team module of DeepEval and that this package will be deprecated on 30 January 2027. Use only on systems you own or have permission to test.",
            ),
            (
                "garak",
                "NVIDIA/garak",
                "LLM vulnerability scanner. Use only on systems you own or have permission to test. Autonomous security-testing agents such as PentAGI are listed in Awesome Craft Agents.",
            ),
            (
                "Giskard",
                "Giskard-AI/giskard-oss",
                "Open-source evaluation, red-teaming and test-generation library for LLM agents, including a vulnerability scanner and RAG evaluation in giskard-scan. The repository was previously published as giskard-ai/giskard. The README says Giskard v2 remains available but is no longer actively maintained. Use only on systems you own or have permission to test.",
            ),
            (
                "Guardrails AI",
                "guardrails-ai/guardrails",
                "Python framework that runs input and output guards in an application to detect, quantify and mitigate specific types of risks, and that can also generate structured data from LLMs.",
            ),
            (
                "Langfuse",
                "langfuse/langfuse",
                "Open-source AI engineering platform for agent evaluations and observability, including tracing, prompt management and cost tracking. It can be self-hosted or used as Langfuse Cloud. The core is MIT-licensed; content under the ee directories uses a separate commercial Enterprise license, so this is an open-core project.",
            ),
            (
                "LlamaFirewall",
                "meta-llama/PurpleLlama",
                "Framework in Meta's PurpleLlama repository for detecting and mitigating AI-centric security risks across LLM chat and multi-step agent operations, with scanners for prompt injection, alignment, generated code and custom regex filters. The LlamaFirewall directory is licensed under MIT. The repository root uses the Llama 3.2 Community License, which is not an OSI licence, and Prompt Guard 2 model files in the same tree use the Llama 4 Community License, which is also not an OSI licence.",
            ),
            (
                "Model Signing",
                "sigstore/model-transparency",
                "Sigstore project, developed with the Open Source Security Foundation, for signing and verifying machine-learning models so a downloaded version can be checked against a trusted identity. The licence file is Apache 2.0.",
            ),
            (
                "ModelAudit",
                "promptfoo/modelaudit",
                "Static security scanner for AI and ML model files that detects malicious code, potential backdoor indicators and vulnerabilities without loading or executing the model.",
            ),
            (
                "ModelScan",
                "protectai/modelscan",
                "Open-source scanner from Protect AI that looks for unsafe code in serialized machine-learning models. It supports H5, Pickle and SavedModel formats used with PyTorch, TensorFlow, Keras, scikit-learn and XGBoost.",
            ),
            (
                "NeMo Guardrails",
                "NVIDIA-NeMo/Guardrails",
                "Open-source toolkit for adding programmable guardrails to LLM-based conversational applications. The repository was previously published as NVIDIA/NeMo-Guardrails. The licence file is Apache 2.0.",
            ),
            (
                "OpenTelemetry GenAI conventions",
                "open-telemetry/semantic-conventions-genai",
                "Semantic conventions for generative AI, including spans, metrics and events for GenAI clients, MCP and provider-specific conventions. The repository extends the core OpenTelemetry Semantic Conventions.",
            ),
            (
                "Phoenix",
                "Arize-ai/phoenix",
                "AI observability platform for tracing, evaluation, datasets and prompt experimentation. The README says the software is licensed under the Elastic License 2.0, which is not an OSI licence. Arize also offers a managed Arize AX product.",
            ),
            (
                "PickleScan",
                "mmaitre314/picklescan",
                "Security scanner that detects Python Pickle files performing suspicious actions, such as calling eval.",
            ),
            (
                "PIGuard",
                "leolee99/PIGuard",
                "Official implementation of the ACL 2025 paper on a prompt-injection guardrail that aims to reduce over-defense on benign inputs. The repository's last public push was on 4 December 2025.",
            ),
            (
                "Presidio",
                "data-privacy-stack/presidio",
                "Context-aware PII identification and anonymization SDK for text, images and structured data, with predefined or custom recognizers. The project has moved from microsoft/presidio to a community-governed repository under Data Privacy Stack. The licence is MIT.",
            ),
            (
                "promptfoo",
                "promptfoo/promptfoo",
                "Tool for testing prompts, agents and RAG systems, including red teaming and vulnerability scanning for AI applications, with command-line and CI/CD integration. Use only on systems you own or have permission to test.",
            ),
            (
                "PyRIT",
                "microsoft/PyRIT",
                "Open-source AI red-teaming toolkit from Microsoft for testing generative AI systems with automated scans, adaptive multi-turn attacks and a web UI. The repository was previously published as Azure/PyRIT, which is now archived. Use only on systems you own or have permission to test.",
            ),
        ],
    ),
]

INTRO = {
    "Recon and scanning": "Host discovery, port scanning, subdomain enumeration, HTTP probing, attack-surface mapping, and exploitation frameworks used after a scan. Offensive tools in this section are for authorized testing only.\n",
    "Web app testing": "Proxies, scanners, fuzzers and crawlers for finding vulnerabilities in web applications, including WordPress and SQL injection tools. Use these only on systems you own or have permission to test.\n",
    "Vulnerability, dependency and secrets scanning": "Scanners for known vulnerabilities in containers, filesystems and application dependencies, plus tools that detect leaked secrets in source code and Git history.\n",
    "SIEM, detection and response": "Open-source platforms and rule formats for logging, detection, endpoint collection and incident response. Some entries use a source-available or mixed licence, and those cases are flagged in the entry text.\n",
    "Network monitoring and IDS": "Packet capture, traffic analysis and intrusion detection or prevention engines.\n",
    "Cloud and container security": "Posture scanning, runtime detection and Kubernetes benchmark checks, policy and authorization engines, plus an AWS exploitation framework for authorized testing.\n",
    "Forensics and malware analysis": "Memory and disk forensics, reverse engineering frameworks, pattern matching for malware, and a browser-based data encoding workbench. Some entries use a custom or mixed licence, and those cases are flagged in the entry text.\n",
    "Threat intelligence": "Platforms for collecting, sharing and operationalising threat intelligence, plus an automated adversary-emulation framework.\n",
    "AI security": "Scanners, red-teaming toolkits, evaluation libraries, guardrail frameworks, model-file scanners and observability tools for LLM and agent applications. Red-teaming tools in this section are for authorized testing only. Autonomous security-testing agents such as PentAGI are listed in Awesome Craft Agents. General policy engines such as Open Policy Agent, Cedar, OpenFGA and Kyverno are listed under Cloud and container security, and SBOM tools such as Syft are listed under Vulnerability, dependency and secrets scanning.\n",
}

RELATED = [item for item in RELATED_ALL if item[1] != SLUG]

CATS = []
seen = set()
for n, _, _ in C:
    if n not in seen:
        CATS.append(n)
        seen.add(n)

def k(n):
    if n >= 1e6:
        return f"{n/1e6:.2f}M"
    if n >= 1000:
        return f"{n/1000:.1f}k"
    return str(n)


def anchor(n):
    return n.lower().replace(",", "").replace(" ", "-").replace(":", "")


def fact(text):
    return f'<span class="ev-fact">{text}</span>'


def estimate(text):
    return f'<span class="ev-est">{text}</span>'


def related_section():
    lines = [
        "## Related lists\n",
        "Other lists in the Awesome Craft series:\n",
    ]
    for name, repo, desc in RELATED:
        if not desc.endswith("."):
            desc += "."
        lines.append(f"- [{name}](https://github.com/EdisonTKPcom/{repo}) - {desc}")
    lines.append("")
    return "\n".join(lines) + "\n"


def item_url(repo):
    return f"https://github.com/{repo}"


def star_badge(repo):
    return f"![Stars](https://img.shields.io/github/stars/{repo}?style=flat-square&label=%E2%AD%90)"


tools = []
kind = {}
for n, _, ts in C:
    for t in ts:
        tools.append(t)
        kind[t[1]] = n

missing = [t[1] for t in tools if t[1] not in S]
if missing:
    raise SystemExit(f"missing stats for: {missing}")
repos = [t[1] for t in tools]
dupes = [repo for repo in repos if repos.count(repo) > 1]
if dupes:
    raise SystemExit(f"duplicate repos: {sorted(set(dupes))}")

# Alphabetical check within each category
for n, _, ts in C:
    names = [t[0].lower() for t in ts]
    if names != sorted(names):
        raise SystemExit(f"not alphabetical in {n}: {names}")

starred = [t for t in tools if S[t[1]]["stars"] is not None]
forked = [t for t in tools if S[t[1]]["forks"] is not None]
tot = sum(S[t[1]]["stars"] for t in starred)
forks = sum(S[t[1]]["forks"] for t in forked)
langs = sorted({S[t[1]]["lang"] for t in tools if S[t[1]]["lang"] not in ("", "none")})
dated = [t for t in tools if S[t[1]]["push"]]
active = sum(1 for t in dated if S[t[1]]["push"] >= ACTIVE_SINCE)
n_cats = len(CATS)
no_stars = [t[1] for t in tools if S[t[1]]["stars"] is None]
no_forks = [t[1] for t in tools if S[t[1]]["forks"] is None]
no_push = [t[1] for t in tools if not S[t[1]]["push"]]
archived = [t for t in tools if S[t[1]]["archived"]]

o = []
o.append(
    f"""<div align="center">

# {TITLE} [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

> {TAGLINE}

<img src="assets/{SVG}" alt="{SVG_ALT}" width="100%">

![Tools](https://img.shields.io/badge/tools-{len(tools)}-6366f1?style=for-the-badge)
[![Categories](https://img.shields.io/badge/categories-{n_cats}-0ea5e9?style=for-the-badge)](#contents)
[![Combined stars](https://img.shields.io/badge/combined_stars-{k(tot)}-f59e0b?style=for-the-badge&logo=github)](#-leaderboard)
[![Stars](https://img.shields.io/github/stars/EdisonTKPcom/{SLUG}?style=for-the-badge&color=22c55e)](https://github.com/EdisonTKPcom/{SLUG}/stargazers)
[![Last commit](https://img.shields.io/github/last-commit/EdisonTKPcom/{SLUG}?style=for-the-badge&color=ec4899)](https://github.com/EdisonTKPcom/{SLUG}/commits/main)

</div>

{LEAD}

## Contents
"""
)
o += ["- [Dashboard](#dashboard)"] + [f"- [{n}](#{anchor(n)})" for n in CATS]
o += [
    "- [Related lists](#related-lists)",
    "- [Star history](#star-history)",
]
o.append("\n## Dashboard\n")
o.append(
    f"""<style>
.ev-fact{{border-bottom:3px solid #0f172a;padding-bottom:1px}}
.ev-goal{{border-bottom:3px dashed #0f172a;padding-bottom:1px}}
.ev-est{{border-bottom:3px dotted #0f172a;padding-bottom:1px}}
</style>

<table>
<tr>
<td align="center"><h2>{fact(str(len(tools)))}</h2>listed projects</td>
<td align="center"><h2>{fact(str(n_cats))}</h2>categories</td>
<td align="center"><h2>{estimate(k(tot))}</h2>combined GitHub stars</td>
<td align="center"><h2>{estimate(k(forks))}</h2>combined forks</td>
<td align="center"><h2>{estimate(f"{active}/{len(dated)}")}</h2>pushed in the last 30 days</td>
<td align="center"><h2>{fact(str(len(langs)))}</h2>languages</td>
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

- Star counts, fork counts, licences and archived flags are {fact("FACT")} values from each project's public GitHub repository page on {AS}. The unauthenticated GitHub REST API was rate-limited on the machine that built this snapshot, so those pages were used instead of `GET /repos`.
- Last-push dates are {fact("FACT")} values from each repository's commits Atom feed on {AS}. Existence of every GitHub URL was checked with `git ls-remote`.
- Primary languages are {fact("FACT")} values from the shields.io GitHub linguist language badge on {AS}. Repositories with no detectable language are omitted from the language count.
- Combined stars ({estimate(k(tot))}) and combined forks ({estimate(k(forks))}) are {estimate("ESTIMATE")}s: the arithmetic sum of those per-repository FACT counts, with no weighting and no unique-user deduplication. A person who stars two projects is counted twice. The totals cover only repositories for which that field was counted ({len(starred)} of {len(tools)} entries for stars, {len(forked)} of {len(tools)} for forks).
- Pushed in the last 30 days ({estimate(f"{active}/{len(dated)}")}) is an {estimate("ESTIMATE")}: the number of listed entries whose FACT last-push date is on or after {ACTIVE_SINCE}. The denominator is the number of entries for which a date was counted.
- Language and category counts, and the licence badges, are {estimate("ESTIMATE")}s of FACT fields. Star badges next to each entry update live and may differ from this snapshot.
"""
)
top = sorted(starred, key=lambda t: -S[t[1]]["stars"])[:10]
mx = S[top[0][1]]["stars"]
o.append(
    '### 🏆 Leaderboard\n\nStar counts in this table are FACT values from the snapshot. The bars are only a visual scale.\n\n<table>\n<tr><th>Rank</th><th>Project</th><th>Kind</th><th align="right">Stars</th><th></th></tr>'
)
for i, t in enumerate(top, 1):
    s = S[t[1]]["stars"]
    bar = "█" * max(1, round(s / mx * 20))
    medal = ["🥇", "🥈", "🥉"][i - 1] if i < 4 else i
    o.append(
        f'<tr><td align="center">{medal}</td><td><b>{t[0]}</b></td><td>{kind[t[1]]}</td><td align="right">{fact(k(s))}</td><td><code>{bar}</code></td></tr>'
    )
o.append("</table>\n")
o.append("\n### Stars by category\n")
o.append(
    "These category totals are ESTIMATE sums of the per-repository FACT star counts.\n\n```mermaid\npie showData\n    title Combined GitHub stars by category"
)
for n in CATS:
    sub = [t for n2, _, ts in C if n2 == n for t in ts if S[t[1]]["stars"] is not None]
    o.append(f'    "{n}" : {sum(S[t[1]]["stars"] for t in sub)}')
o.append("```\n")
lc = {}
for t in tools:
    L = LICNAME.get(S[t[1]]["lic"], S[t[1]]["lic"])
    lc[L] = lc.get(L, 0) + 1
o.append(
    "### Licences\n\n"
    + " ".join(
        f"![{L}](https://img.shields.io/badge/{U.quote(str(L).replace('-', '--'))}-{c}-64748b?style=flat-square)"
        for L, c in sorted(lc.items(), key=lambda x: -x[1])
    )
    + "\n\nThese badge counts are ESTIMATE tallies of the SPDX identifier GitHub returned for each repository. "
    + '"Custom" or "None" means GitHub could not match a standard SPDX licence. '
    + "Where a licence file in the tree could be read, the entry text names it. "
    + LICENCE_NOTE
    + "\n"
)

i = 0
while i < len(C):
    n, part, ts = C[i]
    o.append(f"## {n}\n")
    if n in INTRO:
        o.append(INTRO[n])
    while True:
        for t in ts:
            desc = t[2]
            if not desc.endswith("."):
                desc += "."
            o.append(f"- [{t[0]}]({item_url(t[1])}) - {desc} {star_badge(t[1])}")
        o.append("")
        if i + 1 < len(C) and C[i + 1][0] == n:
            i += 1
            n, part, ts = C[i]
            continue
        break
    i += 1

o.append(related_section())
o.append(
    "## Star history\n\n"
    f"[![Star History Chart](https://api.star-history.com/chart?repos=EdisonTKPcom/{SLUG}&amp;type=Date)](https://www.star-history.com/#EdisonTKPcom/{SLUG}&Date)\n"
)
o.append(
    "## Contributing\n\nContributions welcome! Read the [contribution guidelines](contributing.md) first.\n\n"
    '<div align="center">\n\n'
    "If this list helped you find a tool, give it a ⭐ so others can find it.\n\n"
    "</div>\n"
)
(ROOT / "README.md").write_text("\n".join(o))
print(
    f"wrote README.md tools={len(tools)} stars={tot} "
    f"forks={forks} langs={len(langs)} active={active}/{len(dated)} cats={n_cats}"
)
print("no_stars", no_stars, "no_forks", no_forks, "no_push", no_push)
print("archived", [t[1] for t in archived])
for n in CATS:
    sub = [t for n2, _, ts in C if n2 == n for t in ts]
    sub_stars = sum(S[t[1]]["stars"] or 0 for t in sub)
    print(f"  {n}: {len(sub)}  stars={sub_stars}")
print("languages:", ", ".join(langs))
print("licences:", lc)
