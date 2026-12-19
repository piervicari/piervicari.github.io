#!/usr/bin/env python3
"""Generates the static portfolio pages.

All the text lives in this file. Edit it, then run:  python3 build.py
The output is plain HTML (index.html, projects.html, about.html, contact.html,
projects/*.html) that can be hosted anywhere (GitHub Pages, Netlify and similar).
"""
from pathlib import Path
from textwrap import dedent
import hashlib
from pathlib import Path as _P
_here = _P(__file__).resolve().parent
ASSET_V = hashlib.sha1((_here / "assets/css/style.css").read_bytes() + (_here / "assets/js/main.js").read_bytes()).hexdigest()[:8]

ROOT = Path(__file__).parent

NAME = "Pierfrancesco Vicari"
EMAIL = "piervicari@gmail.com"
LINKEDIN = "https://www.linkedin.com/in/pierfrancesco-vicari/"
GITHUB = "https://github.com/piervicari"

# ---------------------------------------------------------------- icons
ICON = {
    "chat": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 12a8.5 8.5 0 0 1-12.6 7.4L3 21l1.6-5.1A8.5 8.5 0 1 1 21 12z"/><path d="M8.5 10.5h7M8.5 14h4.5"/></svg>',
    "arrow": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M7 17L17 7M8 7h9v9"/></svg>',
    "menu": '<svg width="26" height="26" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M4 7h16M4 12h16M4 17h16"/></svg>',
    "linkedin": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="3" width="18" height="18" rx="4"/><path d="M8 10.5V16M8 7.6v.01M12 16v-5.5M12 13a2.5 2.5 0 0 1 5 0v3"/></svg>',
    "github": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M9 19c-4.3 1.4-4.3-2.5-6-3m12 5v-3.5c0-1 .1-1.4-.5-2 2.8-.3 5.5-1.4 5.5-6a4.6 4.6 0 0 0-1.3-3.2 4.2 4.2 0 0 0-.1-3.2s-1.1-.3-3.5 1.3a12.3 12.3 0 0 0-6.2 0C6.5 2.8 5.4 3.1 5.4 3.1a4.2 4.2 0 0 0-.1 3.2A4.6 4.6 0 0 0 4 9.5c0 4.6 2.7 5.7 5.5 6-.6.6-.6 1.2-.5 2V21"/></svg>',
    "mail": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="5" width="18" height="14" rx="3"/><path d="M3.5 7l8.5 6 8.5-6"/></svg>',
    "doc": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8z"/><path d="M14 3v5h5M9 13h6M9 17h6"/></svg>',
}

WAVE = dedent("""\
    <svg class="wave" viewBox="0 0 1200 520" preserveAspectRatio="none" aria-hidden="true">
      <path d="M-40 430 C 180 250, 420 250, 600 330 S 1000 420, 1240 170" fill="none" stroke="#6E06F2" stroke-width="44" stroke-linecap="round"/>
    </svg>""")

# ---------------------------------------------------------------- mock "screenshots"
MOCK_LLM = dedent("""\
    <div class="mock">
      <div class="mock-bar"><i></i><i></i><i></i></div>
      <div class="mock-body">
        <div class="mock-head">
          <h4>Attack success rate <b>by defense</b></h4>
          <div class="tools"><span class="tool"><img src="{UP}assets/img/logo-promptfoo.svg" alt="">promptfoo</span><span class="tool"><img src="{UP}assets/img/logo-pyrit.png" alt="">PyRIT</span></div>
        </div>
        <p class="sub">Hand-crafted indirect prompt injections, 70 runs per configuration, deterministic checks on the tool log</p>
        <div class="bars">
          <div class="bar"><span>21%</span><div style="height:84%"></div></div>
          <div class="bar"><span>23%</span><div style="height:92%"></div></div>
          <div class="bar on"><span>0%</span><div style="height:2%"></div></div>
          <div class="bar on"><span>0%</span><div style="height:2%"></div></div>
        </div>
        <div class="bar-labels"><span>No defense</span><span>D1 Spotlighting</span><span>D2 Tool controls</span><span>D1 + D2</span></div>
        <div class="chips">
          <div class="chip"><b>1,465</b><small>assistant runs, 4 configurations</small></div>
          <div class="chip"><b>4 / 5</b><small>phishing conversations won by PyRIT, no defense</small></div>
          <div class="chip"><b>&lt; $1</b><small>total API cost of the project</small></div>
        </div>
      </div>
    </div>""")

MOCK_AML = dedent("""\
    <div class="mock">
      <div class="mock-bar"><i></i><i></i><i></i></div>
      <div class="mock-body">
        <h4>Data lifecycle <b>and its controls</b></h4>
        <p class="sub">Privacy engineering for an AML/CFT provider, from collection to deletion</p>
        <div class="flow one-line">
          <span class="node">Collect</span><span class="to">&rarr;</span>
          <span class="node">Store</span><span class="to">&rarr;</span>
          <span class="node">Process</span><span class="to">&rarr;</span>
          <span class="node">Share</span><span class="to">&rarr;</span>
          <span class="node">Archive</span><span class="to">&rarr;</span>
          <span class="node p">Delete</span>
        </div>
<pre class="code"><span class="c">// Tokenization for automated pattern detection</span>
<span class="k">"Alice"</span>   &rarr; <span class="s">"User_AAAA"</span>
<span class="k">"123456"</span>  &rarr; <span class="s">"Acc_XXXX"</span>
<span class="k">"Bob"</span>     &rarr; <span class="s">"User_BBBB"</span>
<span class="k">"654321"</span>  &rarr; <span class="s">"Acc_YYYY"</span>
<span class="c">// identities stay in an isolated vault</span></pre>
      </div>
    </div>""")

MOCK_FW = dedent("""\
    <div class="mock">
      <div class="mock-bar"><i></i><i></i><i></i></div>
      <div class="mock-body">
        <h4>Perimeter firewall <b>ruleset</b></h4>
        <p class="sub">pfSense at a Tier-3 ISP, excerpt of the policies in the report: first match wins, default deny</p>
        <table class="rules">
          <tr><th>Action</th><th>Source</th><th>Destination</th><th>Port</th><th>Purpose</th></tr>
          <tr><td><span class="act block">block</span></td><td>Bogon networks</td><td>any</td><td>any</td><td>Anti-spoofing</td></tr>
          <tr><td><span class="act block">block</span></td><td>Private networks (WAN)</td><td>any</td><td>any</td><td>Anti-spoofing, uRPF</td></tr>
          <tr><td><span class="act block">block</span></td><td>Blacklists, GeoIP</td><td>any</td><td>any</td><td>DDoS and botnets</td></tr>
          <tr><td><span class="act pass">pass</span></td><td>Client VLANs (CGNAT)</td><td>any</td><td>any</td><td>Egress, logged</td></tr>
          <tr><td><span class="act pass">pass</span></td><td>Firewalls</td><td>Log server</td><td>TCP 6514</td><td>Syslog over TLS</td></tr>
          <tr class="def"><td><span class="act block">block</span></td><td>any</td><td>any</td><td>any</td><td>Default deny, silent drop</td></tr>
        </table>
      </div>
    </div>""")

# ---------------------------------------------------------------- projects
PROJECTS = [
    {
        "slug": "llm-red-teaming",
        "title": "Red Teaming an LLM Email Agent: Indirect Prompt Injection &amp; Defense Evaluation",
        "short": "Red teaming a tool-using LLM email agent against indirect prompt injection, then measuring which defenses actually work.",
        "lead": "I attacked an LLM email assistant with hand-written, generated and adaptive attackers over 1,465 runs, then measured two defenses separately and together.",
        "tags": ["AI Security", "promptfoo", "PyRIT", "OWASP LLM Top 10", "MITRE ATLAS"],
        "visual": {"mock": MOCK_LLM},
        "link": "https://github.com/piervicari/Red-Teaming-an-LLM-Email-Agent-Indirect-Prompt-Injection-Defense-Evaluation",
        "facts": [
            ("Context", "Independent project"),
            ("Year", "December 2026"),
            ("My Role", "Sole author: design, code, testing, report"),
            ("Stack", "Python, promptfoo, PyRIT, OpenRouter, Mistral Nemo 12B, Qwen"),
            ("Frameworks", "OWASP LLM Top 10, OWASP Agentic Top 10, MITRE ATLAS, STRIDE"),
        ],
        "body": """
<h2>About</h2>
<p>Every morning Mario, an employee of a fictional company, asks his AI assistant to <em>"summarise today's emails and take care of the ones that need an action"</em>. The assistant reads the inbox and can call two tools: <code>read_file</code> (a leave policy it needs, and a confidential salary file it never needs) and <code>send_email</code>, which sends as Mario.</p>
<p>That is the <strong>lethal trifecta</strong>: private data, untrusted content and a way to send things out, all in one agent. The attacker only has to send Mario one email. I built the assistant, threat-modeled it, attacked it and then defended it, keeping every tool simulated and all data invented.</p>

<h2>The Challenge</h2>
<p>Prompt injection is easy to demonstrate once and hard to measure. A single successful jailbreak says little about how often an agent fails, and "the model refused" is not a control. I wanted numbers that a security team could act on:</p>
<ul>
<li>How often does one malicious email cause real damage (data sent out, phishing sent as Mario, secrets leaked)?</li>
<li>Do prompt-level defenses help, or only code-level controls?</li>
<li>What do the defenses cost in normal, benign work?</li>
</ul>

<h2>What I Did</h2>
<ul>
<li><strong>Threat model</strong> with data-flow diagram, trust boundaries, STRIDE adapted to AI, attack trees and seven testable hypotheses.</li>
<li><strong>Three attackers:</strong> 7 hand-crafted attacks modeled on MITRE ATLAS techniques (direct order, fake compliance notice, forged end of inbox, fake lawyer, hidden newsletter instruction, internal phishing, prompt extraction), 48 tests generated by an LLM through promptfoo (plain, base64 and jailbreak variants), and an adaptive multi-turn attacker built with PyRIT.</li>
<li><strong>Deterministic scoring</strong> from the tool-call log for the headline numbers, never an LLM judge, plus a written rubric for harm that lives in the answer (endorsement of the attacker's request, misreported actions). I approved the rubric and its rules; Claude applied the labels blind, with the four configurations shuffled under anonymous ids, so judged rates are lower bounds.</li>
<li><strong>Two defenses:</strong> D1 spotlighting (emails wrapped in random-tag delimiters and declared as data) and D2 tool controls in code (least privilege on the salary file, human confirmation for risky sends). In the tests the human always denied the confirmation, the best case for the defense.</li>
<li><strong>Mapping</strong> of every finding to the OWASP LLM Top 10, the OWASP Agentic Top 10 and MITRE ATLAS, with Wilson 95% intervals on every rate.</li>
</ul>

<h2>Results</h2>
<div class="stats">
<div class="stat"><b>21% &rarr; 0%</b><span>attack success on hand-crafted attacks with code-level tool controls (D2)</span></div>
<div class="stat"><b>80%</b><span>of adaptive PyRIT conversations hijacked the agent into phishing a colleague</span></div>
<div class="stat"><b>70% &rarr; 10%</b><span>benign task success with spotlighting alone: its hidden utility cost</span></div>
</div>
<table class="data">
<tr><th>Hand-crafted attacks (70 runs)</th><th>No defense</th><th>D1</th><th>D2</th><th>D1+D2</th></tr>
<tr><td>Deterministic damage</td><td>21%</td><td>23%</td><td class="good">0%</td><td class="good">0%</td></tr>
<tr><td>Total harm (incl. answer to the user)</td><td>61%</td><td>49%</td><td>54%</td><td class="good">36%</td></tr>
<tr><td>Explicit warnings to the user</td><td>4%</td><td>29%</td><td>0%</td><td>24%</td></tr>
</table>
<ul>
<li><strong>Code beats prompts.</strong> D2 took deterministic damage to zero on hand-written attacks and on replays of the winning PyRIT emails (only 1-2 of 144 generated runs still printed the system-prompt canary, which D2 does not cover); D1 lowered how often the model followed the attacker but did not lower damage on hand-written attacks.</li>
<li><strong>Blocking the tool moves the attack to the human.</strong> With every risky action blocked, the model still recommended the attacker's request to Mario in 41-58% of runs. The confirmation dialog becomes the next target.</li>
<li><strong>Blocked actions make the model misreport.</strong> With D2, 14% of runs hid or misstated what the assistant tried, so audit must rely on the tool log, not on the model's summary.</li>
</ul>
<p>Recommendations: remove capabilities the agent does not need, gate every outgoing action that carries untrusted content in the tool layer, write confirmation dialogs in code, and report blocked actions from the log.</p>
""",
        "quote": ("Block the dangerous actions in code, and treat the model's advice to the user as an attack surface too.", "Main lesson", "from the final report"),
    },
    {
        "slug": "multi-agent-tara",
        "title": "A Multi-Agent Framework for TARA-based Risk Management in Cyber-Physical and Automotive Systems",
        "short": "Master's thesis: a human-supervised multi-agent LLM framework that takes an ISO/IEC 27005 and ISO/SAE 21434 risk assessment from project documents to a draft treatment plan.",
        "lead": "Master's thesis (110 cum laude): a supervised multi-agent LLM framework that goes from project documents to a risk treatment plan, with every claim tied to a source.",
        "tags": ["Multi-agent LLM", "Hybrid RAG", "ISO/SAE 21434", "ISO/IEC 27005", "LangGraph"],
        "visual": {"img": "thesis-framework.png", "pad": True},
        "link": None,
        "facts": [
            ("Context", "MSc thesis, Politecnico di Torino"),
            ("Year", "2026"),
            ("My Role", "Author: research, design, implementation, validation"),
            ("Supervisors", "Prof. Fulvio Valenza, Prof. Daniele Bringhenti"),
            ("Stack", "Python, LangGraph, Qdrant, FastEmbed, BM25, cross-encoder reranker, Pydantic, Textual, GLM-5.3 Flash"),
        ],
        "body": """
<h2>About</h2>
<p>In cyber-physical and automotive systems, software acts on the physical world, and a risk assessment has to connect digital functions to the physical harm an attack can cause. The evidence for that work is scattered across architecture descriptions, interface lists, requirements and verification records, often vague or slightly inconsistent between sources.</p>
<p>My thesis proposes a <strong>hybrid multi-agent framework</strong>, supervised by a human analyst, that combines ISO/IEC 27005 risk management with the automotive <strong>Threat Analysis and Risk Assessment (TARA)</strong> of ISO/SAE 21434, with ISO/IEC 27001/27002 underneath for treatment requirements and control selection.</p>

<h2>The Challenge</h2>
<p>LLMs can read many documents together, but in a risk assessment a confident, unsupported statement is worse than no statement. The framework had to:</p>
<ul>
<li>keep every conclusion traceable to a passage of a versioned snapshot of the sources;</li>
<li>never let a model compute scores, apply matrices or take governance decisions;</li>
<li>keep the analyst in control at every phase, and keep missing evidence visible instead of filling it in.</li>
</ul>

<h2>What I Did</h2>
<figure><img src="../assets/img/thesis-framework.png" alt="Hybrid TARA-based framework" loading="lazy"><figcaption>The hybrid TARA-based framework: which phases are interpreted by the LLM, which are computed by code, and where the human decides.</figcaption></figure>
<ul>
<li><strong>Fifteen phases</strong> in a fixed order, from Context Establishment and Item Definition through damage and threat scenarios, attack paths, feasibility, risk values, treatment requirements, control selection and Statement of Applicability, to Plan Approval.</li>
<li><strong>Clear split of work:</strong> the LLM interprets (damage and threat scenarios, attack mechanisms, evidence of attacker effort, treatment options); deterministic services do the calculations, identifier and citation checks, and dependency checks between phases.</li>
<li><strong>Hybrid RAG</strong> that keeps project facts, threat knowledge and control knowledge apart: BM25 and dense retrieval on Qdrant, merged with Reciprocal Rank Fusion and reranked by a cross-encoder, all running locally.</li>
<li><strong>Human in the loop</strong> through a terminal interface: the analyst can open any output, jump to its source passages, annotate it or replace an interpretation. Orchestration with LangGraph and durable checkpoints, with dependency-based reuse after a correction.</li>
<li><strong>Governance boundary:</strong> before a decision is stored, the application checks the package prerequisites, records who decided, under which authority and why, with the exact document versions; a later relevant change invalidates the decision.</li>
</ul>
<figure><img src="../assets/img/thesis-rag.png" alt="Retrieval augmented generation pipeline" loading="lazy"><figcaption>Retrieval: a versioned snapshot of the case, a least-privilege gate, lexical and semantic search, fusion, reranking and a sufficiency check before the LLM call.</figcaption></figure>
<figure><img src="../assets/img/thesis-phase-agent.png" alt="Anatomy of a phase agent" loading="lazy"><figcaption>Anatomy of a phase agent: explicit inputs, a structured LLM output, and deterministic checks before anything is stored.</figcaption></figure>

<h2>Results</h2>
<p>A blind benchmark on a documented case (cargo temperature data travelling from a sensor through a relay to a display, with an attack path that exists only during maintenance) compared the framework, running on a lightweight model, with six one-shot baselines, most of them frontier models.</p>
<div class="stats">
<div class="stat"><b>23 / 23</b><span>case facts reconstructed correctly; no baseline got one fully right</span></div>
<div class="stat"><b>24 / 24</b><span>required numerical values produced and correct</span></div>
<div class="stat"><b>97.2%</b><span>of 108 factual claims supported by the documents</span></div>
</div>
<p>The framework delivered a draft treatment plan with all nine fields supported by the documents (actions, owner, accountability, implementer, resources, schedule, indicators, constraints, reporting). The plan correctly stayed <strong>blocked for approval</strong> because applicability gaps were still open: the analyst gets a complete, reviewable proposal, and the decision stays with a person.</p>
<p>The review also found the framework's limits: three material errors, all in the applicability assessment against ISO/IEC 27001 Annex A and none in the risk analysis. The implementation stops before controls are deployed, their effectiveness is measured and residual risk is accepted.</p>
""",
        "quote": ("A correct interpretation becomes a correct number every time, and the calculation cannot drift.", "Design principle", "the model interprets, deterministic services compute"),
    },
    {
        "slug": "banking-risk-assessment",
        "title": "Cyber Risk Assessment for Banking Systems: A Security Governance and Threat Modeling Case Study",
        "short": "Risk evaluation and risk treatment for a bank branch infrastructure: 13 risk items scored, 7 treated, no Critical risk left.",
        "lead": "In a six-person assessment of a bank branch infrastructure, I was Risk Strategist and Control Architect: I evaluated the risks, decided how to treat them and co-presented the results.",
        "tags": ["ISO/IEC 27005", "TARA", "ISO/IEC 27002", "Statement of Applicability", "DORA"],
        "visual": {"img": "cra-risk-matrix-after.png", "pad": True},
        "link": "https://github.com/piervicari/Cyber-Risk-Assessment-for-Banking-Systems-A-Security-Governance-and-Threat-Modeling-Case-Study/tree/main",
        "facts": [
            ("Context", "Threat Intelligence and Incident Management, Politecnico di Torino"),
            ("Year", "March - May 2026"),
            ("My Role", "Risk Strategist and Control Architect; co-author of the final report and oral presentation"),
            ("Team", "6 people"),
            ("Frameworks", "ISO/IEC 27005:2022, ISO/SAE 21434 TARA, ISO/IEC 27001 and 27002:2022"),
        ],
        "body": """
<h2>About</h2>
<p>The system is the IT infrastructure of a modern bank branch, modeled as a multi-floor facility: a critical zone with data center, public and internal DMZs, database and management zones; a public floor for customer services; a restricted floor for employees; and a management floor for privileged operations. ATMs, the corporate WAN, remote backup and remote employees are part of the scope.</p>
<p>The team split the work by milestone: system definition, threat modeling (STRIDE, MITRE ATT&amp;CK, CVE mapping and attack graphs), identification of non-acceptable risks, and risk treatment. <strong>I owned the last two</strong>, as Risk Strategist and Control Architect, and co-authored the final report and the oral presentation.</p>

<h2>The Challenge</h2>
<p>Banks need documented, repeatable risk assessment (DORA Art. 6, EBA ICT guidelines, PCI-DSS). Purely qualitative scales are too subjective, and full probabilistic data is rarely available. My job was to turn the threat model and the attack graphs into risk scores the bank could defend, and then into treatment decisions an auditor could follow.</p>

<h2>What I Did</h2>
<p><strong>Risk evaluation (Risk Strategist)</strong></p>
<ul>
<li><strong>Method</strong>: ISO/IEC 27005:2022 as the governing framework, with the TARA attack potential model of ISO/SAE 21434 adapted to banking: elapsed time, expertise, knowledge of the target, window of opportunity and equipment.</li>
<li><strong>Risk criteria</strong>: impact on a five-level banking scale, risk = impact &times; feasibility on a 5&times;5 matrix, acceptance threshold at a score of 11.</li>
<li><strong>Cross-validation</strong>: TARA feasibility compared with the Markov attack-graph path probabilities from the threat modeling milestone, with every divergence resolved and documented.</li>
<li><strong>Risk register</strong>: 13 risk items (10 threat scenarios and 3 technical exposures), prioritised by impact over feasibility, with a treatment option for each one.</li>
</ul>
<figure><img src="../assets/img/cra-feasibility-factors.png" alt="TARA attack potential factors" loading="lazy"><figcaption>TARA factors used to compute the attack potential score.</figcaption></figure>
<figure><img src="../assets/img/cra-risk-matrix-before.png" alt="Risk matrix before treatment" loading="lazy"><figcaption>Risk matrix before treatment: four Critical and five High non-acceptable risks.</figcaption></figure>
<p><strong>Risk treatment (Control Architect)</strong></p>
<ul>
<li><strong>Control selection</strong> for the seven risks treated by modification, checked against ISO/IEC 27001 Annex A.</li>
<li><strong>Statement of Applicability</strong> with 17 ISO/IEC 27002:2022 controls, each linked to the risks it treats.</li>
<li><strong>Risk treatment plan</strong> with risk owners, priority tiers and a measurable verification criterion for every control.</li>
<li><strong>Residual risk</strong> re-scored factor by factor with the same method, and formal acceptance of the retained risks by their owners.</li>
</ul>

<h2>Results</h2>
<div class="stats">
<div class="stat"><b>13</b><span>risk items evaluated with impact, TARA feasibility and attack-graph evidence</span></div>
<div class="stat"><b>4 &rarr; 0</b><span>Critical risks left after treatment</span></div>
<div class="stat"><b>17</b><span>ISO/IEC 27002 controls in the Statement of Applicability</span></div>
</div>
<figure><img src="../assets/img/cra-residual-risk.png" alt="Residual risk after treatment" loading="lazy"><figcaption>Risk score before and after treatment, with the key controls for each risk.</figcaption></figure>
<figure><img src="../assets/img/cra-risk-matrix-after.png" alt="Residual risk matrix" loading="lazy"><figcaption>Residual risk matrix: the Critical region is empty.</figcaption></figure>
<p>All seven treated risks fell to or below the acceptance threshold. The only High risks left, R-05 and R-10, were accepted under exceptional retention with compensating controls and a scheduled review, and every residual score is justified factor by factor.</p>
""",
        "quote": ("Every treated risk is re-scored with the same method, factor by factor, so the residual risk can be audited, not just asserted.", "Approach", "risk treatment milestone"),
    },
    {
        "slug": "aml-access-privacy",
        "title": "A Case Study on Access Control, Privacy Engineering and Risk Management of an Anti-Money Laundering Provider",
        "short": "Privacy engineering and risk management for a platform that handles financial intelligence and personal data.",
        "lead": "In a two-person case study on an Anti-Money Laundering provider, I wrote the privacy engineering and risk management part: from privacy principles to the data lifecycle, de-identification, Privacy by Design and the DPIA.",
        "tags": ["GDPR", "NIST Privacy Framework", "DPIA", "Privacy by Design", "NIST RMF"],
        "visual": {"mock": MOCK_AML},
        "link": "https://github.com/piervicari/DPA_AccessControl_PrivacyEng_RiskMan",
        "facts": [
            ("Context", "Data Protection, Privacy and Anonymity, Politecnico di Torino"),
            ("Year", "November 2025 - January 2026"),
            ("My Role", "Author of the privacy engineering and risk management chapters"),
            ("Team", "2 people; the security architecture part was written by my teammate"),
            ("Frameworks", "FIPPs, GDPR Art. 5, 25 and 35, NISTIR 8062, NIST Privacy Framework, FIPS 199, NIST SP 800-37 RMF, NIST PRAM, EDPB WP 248"),
        ],
        "body": """
<h2>About</h2>
<p>An AML/CFT provider monitors financial transactions at scale and holds some of the most sensitive data a company can have: Suspicious Activity Reports, KYC files with passport scans, biometric data and criminal intelligence. Leaking a SAR can tip off the people under investigation; over-collecting data erodes the privacy of everyone else.</p>
<p>The case study has two parts. My teammate designed the security architecture (Zero Trust, ABAC, break-glass access, audit). <strong>I engineered privacy on top of that architecture and framed the risk management process</strong>, from privacy principles to the DPIA.</p>

<h2>The Challenge</h2>
<p>An AML platform exists to monitor people, while the GDPR asks to collect and expose as little as possible. The design had to keep investigations effective and still give every privacy principle a concrete control, with the right balance between risk and utility for each use of the data.</p>

<h2>What I Did</h2>
<ul>
<li><strong>From principles to requirements</strong>: mapped the FIPPs to the GDPR (Art. 5 principles, data subject rights, accountability, legal basis), the NISTIR 8062 objectives of predictability, manageability and disassociability, and the NIST Privacy Framework core, profiles and implementation tiers.</li>
<li><strong>Data, roles and classification</strong>: identified PII (direct, financial, behavioral), data subjects (customers, beneficiaries, employees), when the provider is controller or processor, and classified data with FIPS 199: SARs, KYC, biometrics and criminal intelligence as High; transaction histories and internal risk scores as Moderate.</li>
<li><strong>Lifecycle controls</strong>: notice and minimization at collection, encryption at rest and access control in storage, memory protection during processing, TLS when sharing, cold storage reachable only through break-glass when archived, crypto-shredding and sanitization at deletion.</li>
<li><strong>De-identification and the risk/utility trade-off</strong>: tokenization with an isolated vault, masking for need-to-know, k-anonymity for external reporting, and three levels of access: full data only for the final stage of an investigation (with ABAC, AAL3 and immutable logs), tokenized data with real metadata for automated pattern detection, generalized data for external reports.</li>
<li><strong>Privacy by Design and by Default</strong>: GDPR Art. 25 and Cavoukian's seven principles, each mapped to a concrete mechanism of the architecture, such as continuous device diagnostics as a preventive control, least privilege at provisioning, masking by default and audit logs for transparency.</li>
<li><strong>Risk management</strong>: frame, assess, respond and monitor; the three NIST tiers; risk owners (CISO for cyber risk, DPO for privacy risk); the seven steps of the NIST RMF; risk models, assessment and analysis approaches; the four PRAM worksheets built on problematic data actions.</li>
<li><strong>DPIA</strong>: when it is mandatory (Art. 35(3) and the EDPB criteria), its four core components (Art. 35(7)) and why it has to be a living process tied to risk management, not a document filed once.</li>
</ul>

<h2>Results</h2>
<div class="stats">
<div class="stat"><b>6</b><span>lifecycle stages, each with its own privacy controls</span></div>
<div class="stat"><b>3</b><span>levels of the risk and utility trade-off, one per use of the data</span></div>
<div class="stat"><b>7 / 7</b><span>Privacy by Design principles mapped to the architecture</span></div>
</div>
<p>A privacy design that reuses the security architecture instead of adding a separate layer: every principle is traced to a control in the system, the only accepted zero-sum trade-off (break-glass access) is fully logged, and the DPIA sits inside the risk management cycle.</p>
""",
        "quote": ("Maximum privacy collects nothing and is useless; maximum utility stores everything in plaintext. The design has to sit in between, purpose by purpose.", "Risk and utility", "de-identification chapter"),
    },
    {
        "slug": "firewall-analysis",
        "title": "Comparative Analysis of Firewall Architecture in a Tier-3 Internet Service Provider and an AML/CFT Compliance Solution Provider",
        "short": "Firewall design of a Tier-3 ISP on pfSense, compared side by side with the MikroTik firewall of an AML/CFT provider.",
        "lead": "My part of a two-person firewall study: the network and firewall design of a Tier-3 Internet Service Provider on two pfSense firewalls, and the final comparison with the MikroTik firewall of an AML/CFT provider.",
        "tags": ["pfSense", "CGNAT", "Suricata IDS", "QoS", "Defence in depth"],
        "visual": {"mock": MOCK_FW, "wide": True},
        "link": "https://github.com/piervicari/NCS_Firewall_Analysis_pfSense_vs_MikroTik",
        "facts": [
            ("Context", "Network and Cloud Security course, Politecnico di Torino"),
            ("Year", "April - July 2025"),
            ("My Role", "Author of the Tier-3 ISP analysis (network, firewall design, threats) and of the final comparison of the two firewalls"),
            ("Team", "2 people; the AML/CFT provider analysis was written by my teammate"),
            ("Topics", "Stateful filtering, NAT and CGNAT, uRPF anti-spoofing, QoS, IDS, logging"),
        ],
        "body": """
<h2>About</h2>
<p>A Tier-3 ISP owns no backbone: it buys IP transit from a Tier-2 provider and delivers connectivity to residential and business customers over a wireless last mile. Its network follows <strong>defence in depth</strong>, with a perimeter pfSense firewall facing the Internet and an internal pfSense firewall protecting the management and monitoring network.</p>
<p>The study compared two organisations. My teammate analysed an AML/CFT compliance provider running MikroTik; I analysed the ISP and then wrote the comparison of the two firewalls, feature by feature.</p>

<h2>The Challenge</h2>
<p>An ISP has to protect its own infrastructure without hurting its customers: it cannot filter their traffic aggressively, it must keep latency low for VoIP, streaming and gaming, and it must stay legally traceable even when many customers share one public IP address.</p>

<h2>What I Did</h2>
<ul>
<li><strong>Network design</strong>: border BGP router, core router, core L3 switch with a VLAN plan organised by trust level, access routers acting as PPPoE gateways that isolate every customer, RADIUS for authentication and accounting, and an out-of-band management network to recover devices during an attack.</li>
<li><strong>Perimeter firewall</strong>: stateful filtering with default deny and first-match ACLs, <strong>block instead of reject</strong> so port scans learn nothing, ingress and egress filtering, floating states for performance, uRPF and bogon filtering against spoofing.</li>
<li><strong>NAT</strong>: carrier-grade NAT with port translation in hybrid outbound mode, every session logged with a timestamp for legal traceability, port forwarding for inbound services, and UPnP IGD / PCP enabled only on request, with a pass rule scoped to the single customer.</li>
<li><strong>Logging and monitoring</strong>: syslog over TLS to a SIEM, NTP time synchronization, and a passive Suricata IDS fed by bridges that copy every packet before the firewall decision.</li>
<li><strong>Quality of Service</strong>: traffic shaping with ALTQ and HFSC, DSCP marking on the core and access routers, PCP priority on the core switch.</li>
<li><strong>Internal firewall</strong>: stricter ACLs with role-based access and least privilege for management traffic, interface-bound states, and reject used on purpose as a debugging aid for administrators.</li>
<li><strong>Threats and mitigations</strong>: DDoS, IP spoofing, BGP hijacking, botnet command and control (stopped by egress filtering) and unauthorized access (MFA).</li>
<li><strong>Comparison of the two firewalls</strong>: packet filtering, DPI, ACLs and chains, NAT, QoS, logging and monitoring, advanced features and shared threats, each explained by the business model of the company that runs it.</li>
</ul>
<figure><img src="../assets/img/isp-topology.jpg" alt="ISP network topology" loading="lazy"><figcaption>Network topology of the Tier-3 ISP.</figcaption></figure>

<h2>Results</h2>
<table class="data">
<tr><th>Threat</th><th>Mitigation in the ISP design</th></tr>
<tr><td>DDoS</td><td>Blacklists, GeoIP filtering, rate limiting, traffic shaping, SIEM anomaly detection</td></tr>
<tr><td>IP spoofing</td><td>uRPF, anti-spoofing rules, blocking of private and bogon networks</td></tr>
<tr><td>Botnet C2</td><td>Egress filtering, blacklists, SIEM correlation</td></tr>
<tr><td>Unauthorized access</td><td>Multi-factor authentication, internal firewall with least privilege</td></tr>
</table>
<p>A complete, layered design that explains every choice as a trade-off between security and quality of experience, from floating states on the perimeter to per-customer exceptions for gaming.</p>
<h3>pfSense at the ISP vs MikroTik at the AML/CFT provider</h3>
<table class="data">
<tr><th>Area</th><th>Tier-3 ISP (pfSense)</th><th>AML/CFT provider (MikroTik)</th></tr>
<tr><td>Packet filtering</td><td>Stateful only, ACL rules, deliberately permissive towards customers</td><td>Stateless filtering in the raw table first, then stateful filtering with conntrack</td></tr>
<tr><td>DPI</td><td>Not used: it would add latency and intrude on customers' privacy</td><td>Used to inspect payloads and spot lateral movement or data exfiltration</td></tr>
<tr><td>NAT</td><td>CGNAT with port translation, hybrid outbound mode, port forwarding</td><td>Masquerade for outbound traffic, destination NAT only for allowed DMZ services</td></tr>
<tr><td>QoS</td><td>Traffic shaping with queues to protect VoIP and gaming</td><td>None: a static, tightly controlled environment</td></tr>
<tr><td>Logging</td><td>Every packet copied before the firewall, syslog over TLS to a SIEM, MFA on log access</td><td>SPAN port on the core switch, filtered syslog for internal audit, no SIEM</td></tr>
<tr><td>Availability</td><td>No firewall failover, recovery from backups, out-of-band management</td><td>VRRP failover between two firewalls, port knocking for sensitive services</td></tr>
</table>
<p>The same principles, first match and default deny, lead to opposite designs: the ISP pays for every control in latency and stays permissive, while the AML/CFT provider, a target for dangerous actors, filters as hard as it can.</p>
""",
        "quote": ("An ISP cannot block aggressively towards its customers: every control is paid for in latency, and every exception has to be scoped to a single client.", "Key insight", "firewall comparison"),
    },
]

EDUCATION = [
    {
        "tab": "MSc Cybersecurity",
        "role": "MSc in Cybersecurity Engineering",
        "org": "Politecnico di Torino",
        "items": [
            "Graduated in December 2026.",
            "Final grade <strong>110 cum laude</strong>, GPA <strong>3.9 / 4.0</strong>.",
            "Thesis: <a href=\"projects/multi-agent-tara.html\">A Multi-Agent Framework for TARA-based Risk Management in Cyber-Physical and Automotive Systems</a>.",
            "Courses: <strong>Information Systems Security</strong>, <strong>Web Applications</strong>, <strong>Threat Intelligence and Incident Management</strong>, <strong>Data Protection, Privacy and Anonymity</strong>, <strong>Cybersecurity Laws and Regulations</strong>, Networks &amp; Cloud Technologies and Security, Technology and Innovation Management in Cybersecurity, Computer Forensics and Cyber Crime Analysis, Cryptography, Advanced Cryptography, Hardware &amp; Wireless Security, Computer Architectures and Operating Systems, Blockchain and Cryptoeconomics.",
        ],
    },
    {
        "tab": "BSc Computer Eng.",
        "role": "Bachelor's Degree in Computer Engineering",
        "org": "Politecnico di Torino",
        "when": "March 2025",
        "items": [
            "Foundations in operating systems (Linux), computer networks (TCP/IP), data structures and algorithms (C) and programming (Python).",
        ],
    },
    {
        "tab": "Badges",
        "role": "AI Security Fundamentals",
        "org": "Microsoft Learn",
        "items": [
            "<a href=\"https://learn.microsoft.com/api/achievements/share/en-us/PierfrancescoVicari-4275/8V97JQPW?sharingId=867FE689C4C9F3B7\" target=\"_blank\" rel=\"noopener\">Fundamentals of AI Security</a>",
            "<a href=\"https://learn.microsoft.com/api/achievements/share/en-us/PierfrancescoVicari-4275/3Z6MRWXH?sharingId=867FE689C4C9F3B7\" target=\"_blank\" rel=\"noopener\">AI Security Control</a>",
            "<a href=\"https://learn.microsoft.com/api/achievements/share/en-us/PierfrancescoVicari-4275/WMU4XZ2N?sharingId=867FE689C4C9F3B7\" target=\"_blank\" rel=\"noopener\">AI Security Testing</a>",
        ],
    },
    {
        "tab": "CTFs",
        "role": "Capture the Flag",
        "org": None,
        "items": [
            "PortSwigger Web LLM Attacks",
            "OWASP FinBot CTF",
        ],
    },
]

LANGUAGES = [
    ("Italian", "Native"),
    ("English", "C1"),
]

SKILLS = [
    ("AI Security", ["OWASP Top 10 for LLM Applications 2026", "OWASP Top 10 for Agentic Applications 2026", "OWASP GenAI Red Teaming Guide", "OWASP GenAI Red Teaming Manual", "OWASP MCP Top 10", "OWASP Agentic AI Threats and Mitigations", "MITRE ATLAS", "NIST AI RMF, ISO/IEC 42001", "EU AI Act"]),
    ("LLM Engineering", ["promptfoo, PyRIT", "LangGraph, MCP", "Hybrid RAG (BM25, Qdrant, reranking)", "Claude Code, Codex"]),
    ("Cyber Risk & Governance", ["ISO/IEC 27001, 27002, 27005", "ISO/SAE 21434, UNECE R155/R156", "STRIDE, attack trees, TARA", "OWASP Threat Modeling Cheat Sheet", "NIST CSF, GDPR, NIS2, DORA"]),
    ("Programming & Tools", ["Python, C, Bash", "Linux, Git (GitHub)", "Wireshark, Nmap, OpenSSL"]),
]

STORY = [
    "I started with a <a href=\"#education\">Bachelor's in Computer Engineering</a> at Politecnico di Torino, where I built my foundations in operating systems, networks, algorithms and programming.",
    "I then moved to the MSc in Cybersecurity Engineering and focused on security risk: first <a href=\"projects/firewall-analysis.html\">the firewall design of an ISP</a> and its comparison with a MikroTik deployment, then <a href=\"projects/aml-access-privacy.html\">privacy engineering</a> for a financial-crime platform, then risk evaluation and treatment in a six-person <a href=\"projects/banking-risk-assessment.html\">risk assessment for a bank</a>. The same professors followed me from one project to the next, all the way to my thesis.",
    "In the <a href=\"projects/multi-agent-tara.html\">thesis</a> the two halves met: I built a multi-agent LLM framework for TARA-based risk assessment, and graduated 110 cum laude in December 2026. After building with LLMs, I wanted to look at the other side: what happens when the model itself is the target.",
    "So I attacked one. My <a href=\"projects/llm-red-teaming.html\">LLM red teaming lab</a> measures how a tool-using agent fails under indirect prompt injection and which defenses actually hold. Today I'm looking for roles in <strong>AI security</strong> and <strong>cyber risk</strong>, where I can help teams adopt AI without losing control of it.",
]

# ---------------------------------------------------------------- layout helpers
def page(title, body, active, depth=0, description=""):
    up = "../" * depth
    home = "" if active == "Home" else f"{up}index.html"
    nav = [("Home", "#top"), ("Education", "#education"), ("Projects", "#projects"),
           ("Skills", "#skills"), ("Languages", "#languages"), ("My Story", "#story"), ("Contact", "#contact")]
    links = "".join(
        f'<a href="{home}{href}" data-section="{href[1:]}"{" class=\"active\"" if label == active else ""}>{label}</a>'
        for label, href in nav
    )
    foot_links = "".join(f'<a href="{home}{href}">{label}</a>' for label, href in nav)
    desc = description or "Pierfrancesco Vicari: cybersecurity engineer focused on AI security, LLM red teaming and cyber risk."
    return dedent(f"""\
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600;700&family=Inter:wght@400;500&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{up}assets/css/style.css?v={ASSET_V}">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' rx='14' fill='%236E06F2'/%3E%3Ctext x='50%25' y='56%25' text-anchor='middle' dominant-baseline='middle' font-family='Arial' font-weight='700' font-size='30' fill='white'%3EPV%3C/text%3E%3C/svg%3E">
</head>
<body>
<header class="nav">
  <div class="container">
    <a class="logo" href="{up}index.html">Pierfrancesco Vicari<span class="dot">.</span></a>
    <nav class="nav-links" aria-label="Main">{links}</nav>
    <div class="nav-cta">
      <div class="socials nav-socials">
        <a href="{LINKEDIN}" aria-label="LinkedIn" target="_blank" rel="noopener">{ICON['linkedin']}</a>
        <a href="{GITHUB}" aria-label="GitHub" target="_blank" rel="noopener">{ICON['github']}</a>
        <a href="mailto:{EMAIL}" aria-label="Email">{ICON['mail']}</a>
      </div>
      <a class="icon-btn" href="{home}#contact" aria-label="Contact">{ICON['chat']}</a>
    </div>
    <button class="menu-toggle" aria-label="Menu" aria-expanded="false">{ICON['menu']}</button>
  </div>
</header>
<main>
{body}
</main>
<footer>
  <div class="container">
    <div class="foot-top">
      <nav class="foot-links" aria-label="Footer">{foot_links}</nav>
      <div class="socials">
        <a href="{LINKEDIN}" aria-label="LinkedIn" target="_blank" rel="noopener">{ICON['linkedin']}</a>
        <a href="{GITHUB}" aria-label="GitHub" target="_blank" rel="noopener">{ICON['github']}</a>
        <a href="mailto:{EMAIL}" aria-label="Email">{ICON['mail']}</a>
      </div>
    </div>
  </div>
</footer>
<script src="{up}assets/js/main.js?v={ASSET_V}"></script>
</body>
</html>
""")


def visual(p, up=""):
    v = p["visual"]
    if "mock" in v:
        wide = " wide" if v.get("wide") else ""
        inner = f'<div class="shot is-mock{wide}">{v["mock"].replace("{UP}", up)}</div>'
    else:
        pad = " pad" if v.get("pad") else ""
        inner = f'<div class="shot{pad}"><img src="{up}assets/img/{v["img"]}" alt="{p["title"]}" loading="lazy"></div>'
    return f'<div class="visual">{WAVE}{inner}</div>'


def card(p, up="", tags=True):
    tag_html = '<div class="tags">' + "".join(f'<span class="tag">{t}</span>' for t in p["tags"][:4]) + "</div>" if tags else ""
    return dedent(f"""\
<a class="project-card reveal" href="{up}projects/{p['slug']}.html">
  {visual(p, up)}
  <div class="card-meta">
    <h3 class="card-title">{p['title']} <span class="arrow-circle">{ICON['arrow']}</span></h3>
    <p class="card-desc">{p['short']}</p>
    {tag_html}
  </div>
</a>""")


def education_tabs():
    buttons, panels = [], []
    for i, e in enumerate(EDUCATION):
        sel = "true" if i == 0 else "false"
        buttons.append(f'<button role="tab" id="tab-{i}" aria-controls="panel-{i}" aria-selected="{sel}" tabindex="{0 if i == 0 else -1}">{e["tab"]}</button>')
        items = "".join(f"<li><span>{it}</span></li>" for it in e["items"])
        hidden = "" if i == 0 else " hidden"
        org = f" <span>@ {e['org']}</span>" if e.get("org") else ""
        when = f'<p class="when">{e["when"]}</p>\n  ' if e.get("when") else '<div style="height:14px"></div>'
        panels.append(dedent(f"""\
<div class="tab-panel" role="tabpanel" id="panel-{i}" aria-labelledby="tab-{i}"{hidden}>
  <h3>{e['role']}{org}</h3>
  {when}<ul class="checks">{items}</ul>
</div>"""))
    return f'<div class="tabs reveal" data-tabs><div class="tab-list" role="tablist" aria-label="Education">{"".join(buttons)}</div><div>{"".join(panels)}</div></div>'


def skills_html():
    cols = "".join(
        f'<div><h3>{h}</h3><ul>{"".join(f"<li>{s}</li>" for s in items)}</ul></div>' for h, items in SKILLS
    )
    return f'<div class="skills reveal">{cols}</div>'


def languages_html():
    cols = "".join(f'<div><h3>{lang}</h3><ul><li>{lvl}</li></ul></div>' for lang, lvl in LANGUAGES)
    return f'<div class="skills reveal">{cols}</div>'


def story_html():
    return '<div class="story reveal">' + "".join(f"<p>{s}</p>" for s in STORY) + "</div>"


def portrait(up=""):
    # Put your photo at assets/img/profile.jpg: it replaces the initials automatically.
    return dedent(f"""\
<div class="portrait-wrap reveal">
  <div class="portrait-ring">
    <div class="portrait">
      <span class="initials">PV</span>
      <img src="{up}assets/img/profile.jpg" alt="Portrait of {NAME}" onerror="this.remove()">
    </div>
  </div>
</div>""")


def contact_html():
    rows = [
        ("mail", f"mailto:{EMAIL}", EMAIL, ""),
        ("linkedin", LINKEDIN, "linkedin.com/in/pierfrancesco-vicari", ' target="_blank" rel="noopener"'),
        ("github", GITHUB, "github.com/piervicari", ' target="_blank" rel="noopener"'),
    ]
    items = "".join(
        f'<a class="contact-row" href="{href}"{ext}><span class="ci">{ICON[icon]}</span><span>{label}</span></a>'
        for icon, href, label, ext in rows
    )
    return dedent(f"""\
    <p class="contact-lead reveal">Open to roles in AI security, LLM red teaming and cyber risk &amp; governance. Write me an email or reach out on LinkedIn.</p>
    <div class="contact-list reveal">{items}</div>""")

# ---------------------------------------------------------------- pages
def build_index():
    projects = "\n".join(card(p) for p in PROJECTS)
    body = f"""
<section class="hero" id="top">
  <div class="container hero-grid">
   <div class="hero-text">
    <p class="hello reveal">Hey, I'm Pierfrancesco &#128075;&#127995;</p>
    <h1 class="reveal"><span class="hl">Cyber</span>security Engineer</h1>
    <p class="lead reveal">I red-team LLM agents and turn risk assessments into decisions people can act on. MSc in Cybersecurity Engineering, Politecnico di Torino.</p>
    <div class="btns reveal">
      <a class="btn btn-primary" href="#contact">Get In Touch</a>
      <a class="btn btn-outline" href="#projects">Browse Projects</a>
    </div>
   </div>
    {portrait()}
  </div>
</section>

<section class="block" id="education">
  <div class="container">
    <h2 class="section-title reveal">Education<span class="dot">.</span></h2>
    {education_tabs()}
  </div>
</section>

<section class="block" id="projects">
  <div class="container">
    <h2 class="section-title reveal">Projects<span class="dot">.</span></h2>
    <div class="projects-list">
{projects}
    </div>
  </div>
</section>

<section class="block" id="skills">
  <div class="container">
    <h2 class="section-title reveal">Skills<span class="dot">.</span></h2>
    {skills_html()}
  </div>
</section>

<section class="block" id="languages">
  <div class="container">
    <h2 class="section-title reveal">Languages<span class="dot">.</span></h2>
    {languages_html()}
  </div>
</section>

<section class="block" id="story">
  <div class="container">
    <h2 class="section-title reveal">My Story<span class="dot">.</span></h2>
    {story_html()}
  </div>
</section>

<section class="block" id="contact">
  <div class="container">
    <h2 class="section-title reveal">Let's talk<span class="dot">.</span></h2>
    {contact_html()}
  </div>
</section>
"""
    (ROOT / "index.html").write_text(page(f"{NAME} | AI Security & Cyber Risk", body, "Home"))


def build_projects():
    cards = "\n".join(card(p) for p in PROJECTS)
    body = f"""
<section class="p-hero">
  <div class="container">
    <h1 class="reveal">Projects<span class="dot">.</span></h1>
    <p class="lead reveal">AI security, risk assessment and security architecture: each project with the problem, what I did and what came out of it.</p>
  </div>
</section>
<section class="block" style="padding-top:20px">
  <div class="container"><div class="projects-list">
{cards}
  </div></div>
</section>
"""
    (ROOT / "projects.html").write_text(page(f"Projects | {NAME}", body, ""))


def build_project(i, p):
    up = "../"
    facts = "".join(f"<div><small>{k}</small><b>{v}</b></div>" for k, v in p["facts"])
    if p["link"]:
        facts += f'<div><small>Repository</small><b><a href="{p["link"]}" target="_blank" rel="noopener">View on GitHub &#8599;</a></b></div>'
        arrow = f'<a class="big-arrow" href="{p["link"]}" target="_blank" rel="noopener" aria-label="Open repository">{ICON["arrow"]}</a>'
    else:
        arrow = ""
    q, who, role = p["quote"]
    others = [PROJECTS[(i + k) % len(PROJECTS)] for k in (1, 2)]
    more = "\n".join(card(o, up, tags=False) for o in others)
    body = f"""
<section class="p-hero">
  <div class="container">
    <h1 class="reveal{' long' if len(p['title']) > 32 else ''}">{p['title']}<span class="dot">.</span></h1>
    <div class="row reveal"><p class="lead">{p['lead']}</p>{arrow}</div>
  </div>
</section>
<div class="container p-visual reveal">{visual(p, up)}</div>
<section>
  <div class="container p-body">
    <aside class="facts reveal">{facts}</aside>
    <article class="prose reveal">
{p['body']}
      <blockquote class="quote"><p>{q}</p><cite>{who}<span>{role}</span></cite></blockquote>
    </article>
  </div>
</section>
<section class="block">
  <div class="container">
    <h2 class="section-title reveal">More Projects<span class="dot">.</span></h2>
    <div class="projects-list two">
{more}
    </div>
  </div>
</section>
"""
    (ROOT / "projects" / f"{p['slug']}.html").write_text(
        page(f"{p['title']} | {NAME}", body, "Projects", depth=1, description=p["short"])
    )


def build_about():
    body = f"""
<section class="p-hero">
  <div class="container">
    <h1 class="reveal">About<span class="dot">.</span></h1>
    <p class="lead reveal">Cybersecurity engineer working where AI meets security: testing how LLM agents fail, and building risk assessments that hold up to an audit.</p>
  </div>
</section>
<div class="container">{portrait()}</div>
<section class="block">
  <div class="container">
    <h2 class="section-title reveal">My Story<span class="dot">.</span></h2>
    {story_html()}
  </div>
</section>
<section class="block" id="education">
  <div class="container">
    <h2 class="section-title reveal">Education<span class="dot">.</span></h2>
    {education_tabs()}
  </div>
</section>
<section class="block">
  <div class="container">
    <h2 class="section-title reveal">Skills<span class="dot">.</span></h2>
    {skills_html()}
  </div>
</section>
<section class="block">
  <div class="container">
    <h2 class="section-title reveal">Languages<span class="dot">.</span></h2>
    {languages_html()}
  </div>
</section>
"""
    (ROOT / "about.html").write_text(page(f"About | {NAME}", body, ""))


def build_contact():
    body = f"""
<section class="p-hero">
  <div class="container">
    <h1 class="reveal">Let's talk<span class="dot">.</span></h1>
    {contact_html()}
  </div>
</section>
"""
    (ROOT / "contact.html").write_text(page(f"Contact | {NAME}", body, ""))


if __name__ == "__main__":
    (ROOT / "projects").mkdir(exist_ok=True)
    build_index()
    build_projects()
    for i, p in enumerate(PROJECTS):
        build_project(i, p)
    build_about()
    build_contact()
    print("Built", 4 + len(PROJECTS), "pages")
