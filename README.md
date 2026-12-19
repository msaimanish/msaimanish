<p align="center">
  <img src="https://raw.githubusercontent.com/msaimanish/msaimanish/main/aurora-header.svg" width="100%" alt="Manish — AI/ML Engineer, Agentic AI, MLOps" />
</p>

<h3 align="center">
  <img src="https://readme-typing-svg.demolab.com?font=JetBrains+Mono&weight=500&size=20&duration=2800&pause=900&color=C084FC&center=true&vCenter=true&width=850&lines=Building+intelligent+systems;Designing+agentic+workflows;Exploring+NLP%2C+RAG+%26+computer+vision;Engineering+end-to-end+ML+applications" alt="Animated typing introduction" />
</h3>

<p align="center">
  <a href="https://msaimanish.tech"><img src="https://img.shields.io/badge/Portfolio-msaimanish.tech-1E1235?style=for-the-badge&logo=vercel&logoColor=white" alt="Portfolio" /></a>
  <a href="https://github.com/msaimanish"><img src="https://img.shields.io/badge/GitHub-msaimanish-1E1235?style=for-the-badge&logo=github&logoColor=white" alt="GitHub" /></a>
  <a href="https://linkedin.com/in/msaimanish"><img src="https://img.shields.io/badge/LinkedIn-Connect-1E1235?style=for-the-badge&logo=linkedin&logoColor=white" alt="LinkedIn" /></a>
  <a href="mailto:msaimanishreddy123@gmail.com"><img src="https://img.shields.io/badge/Email-Contact-1E1235?style=for-the-badge&logo=gmail&logoColor=white" alt="Email" /></a>
</p>

<p align="center">
  <img src="https://komarev.com/ghpvc/?username=msaimanish&style=flat-square&color=6D28D9&label=PROFILE+VIEWS" alt="Profile views" />
</p>

---

## About Me

I'm a Computer Science undergraduate at **GITAM University, Hyderabad**, interested in building intelligent systems that bring together machine learning, software engineering, and infrastructure.

I work across AI-powered safety intelligence, agentic systems, NLP, and computer vision. I enjoy developing end-to-end applications—from ML pipelines and backend services to dashboards, databases, and containerized deployments.

- Building AI applications with **PyTorch, TensorFlow, and scikit-learn**
- Developing agentic workflows with **LangGraph, MCP, and LLM APIs**
- Exploring **NLP, semantic search, RAG, and computer vision**
- Building backend services with **FastAPI, Flask, and PostgreSQL**
- Working with **Docker, Kubernetes, MLflow, and cloud platforms**
- Strengthening my foundations in algorithms, operating systems, databases, and mathematics

---

## Featured Projects

### 01 · NexCord
**Agentic incident management and resolution for live events**

An agentic incident commander designed to identify scheduling and resource conflicts, analyze incidents, and propose actionable response plans.

- Designed an **observe → analyze → approve → execute → verify → recover** workflow.
- Added human approval before consequential actions, with verification after execution.
- Integrated **LangGraph** agents with a self-hosted **MCP** server for tool execution.
- Used **PostgreSQL and pgvector** for persistent application state and semantic retrieval, with an emphasis on auditability and recovery from failed actions.

**Tech:** Python · LangGraph · MCP/FastMCP · PostgreSQL · pgvector  
**Repository:** [msaimanish/NexCord](https://github.com/msaimanish/NexCord)

### 02 · SIFSentinel
**AI-powered safety intelligence platform**

An AI/NLP platform that identifies potential **Serious Injury and Fatality (SIF) precursors** in incident reports, near-misses, and unsafe-condition reports.

- Implemented SIF classification, precursor extraction, **IOGP Life-Saving Rule** mapping, and risk-based prioritization.
- Integrated sentence embeddings with **PostgreSQL/pgvector** to retrieve semantically similar historical reports.
- Developed an interactive safety analytics dashboard to help teams identify reports requiring attention.
- Containerized the Next.js frontend, FastAPI backend, PostgreSQL database, and asynchronous ML worker with **Docker Compose**.

**Tech:** Python · scikit-learn · PyTorch · FastAPI · PostgreSQL · pgvector · Next.js · Docker  
**Repository:** [msaimanish/sifsentinel-final](https://github.com/msaimanish/sifsentinel-final)

### 03 · ClassSense AI
**Real-time classroom attendance and analytics**

A facial-recognition-based system that identifies registered students, automates attendance logging, and supports natural-language attendance analytics.

- Implemented multi-face detection and deep-learning face embeddings for student recognition.
- Integrated **MediaPipe**, **TensorFlow/Keras**, and **Google Cloud Firestore** through the Firebase Admin SDK.
- Built a Flask dashboard for student registration, confidence-based attendance marking, and searchable records.
- Integrated **Gemini** for natural-language attendance analytics.

**Tech:** Python · MediaPipe · TensorFlow/Keras · Flask · Firestore · Gemini  
**Repository:** [msaimanish/ClassSense_AI](https://github.com/msaimanish/ClassSense_AI)

### 04 · Raid Relay
**AI-powered interactive raid experiences for Twitch communities**

An interactive Twitch raid experience that transforms channel handoffs into collaborative, AI-driven quests. Instead of viewers arriving in an unfamiliar stream without context, Raid Relay gives incoming raiders an immediate shared activity, helping streamers turn the first 60 seconds of a raid into an engaging community experience.

- Designed a raid-driven quest system that adapts interactions based on raid size, turning incoming viewers into a collaborative party.
- Developed an AI-powered quest generation workflow that creates contextual challenges for the receiving streamer and incoming community.
- Integrated Twitch channel and raid events to coordinate interactions across participating communities.
- Focused on reducing newcomer friction, encouraging participation, and creating memorable interactions between streamers and their audiences.

**Tech:** Python · Twitch API / EventSub · LLM APIs · Agentic AI  
**Repository:** [msaimanish/Raid-Relay](https://github.com/msaimanish/Raid-Relay)

### 05 · Forceboard
**Open-source Codeforces practice dashboard**

I built Forceboard to track my daily practice without logging solves by hand. Anyone can enter a public Codeforces handle and set their own goals.

- Turned accepted submissions into a **solve heatmap**, daily log, and progress toward Easy, Medium, and Hard targets.
- Added a daily challenge that skips solved problems and adapts to recent solve ratings, with a history of completed challenges and streaks.
- Built interactive **3D visualizations** of nine data structures, including tries, segment trees, and AVL trees.
- Added live and upcoming contests with division filters and calendar reminders.

**Tech:** JavaScript · HTML · CSS · Codeforces API · Vercel Functions  
**Repository:** [msaimanish/forceboard](https://github.com/msaimanish/forceboard) · [Live demo](https://forceboard.vercel.app)

### 06 · GHOSTNET
**Offline incident reporting for connectivity exercises**

I built GHOSTNET to explore how a report can reach a coordinator when the sender and receiver are never online together. Android phones carry encrypted reports between encounters and bring signed updates back to the sender.

- Shared a **Kotlin** protocol between the Android app and a JVM simulator.
- Built a local **FastAPI and SQLite** coordinator for reviewing reports and tracking acknowledgements.
- Added a browser replay where you can step through a dropped packet, a successful retry and the return of a review update using simulated data.

**Tech:** Kotlin · Android · Room · Python · FastAPI · SQLite · Next.js  
**Repository:** [msaimanish/ghostnet](https://github.com/msaimanish/ghostnet) · [Replay demo](https://ghostnet-rust.vercel.app/replay/) · [How I built GHOSTNET](https://msaimanish.tech/blog/how-i-built-ghostnet)

### 07 · Invoice Reviewer
**Three-way matching for supplier invoices**

A supplier bills for 50 flanges at ₹120 each. The purchase order says ₹100 each, and the warehouse received 40. I built Invoice Reviewer to catch both discrepancies and show which lines need a closer look.

- Read text PDFs in the browser or use **Gemini** to extract line items from scans.
- Match invoice lines to purchase orders, ask for confirmation on uncertain matches, and check prices and quantities against the order and goods receipts.
- Export the reviewed lines and discrepancies as CSV.

**Tech:** JavaScript · PDF.js · Node.js · Gemini · Vercel AI SDK  
**[Try the demo with sample files](https://invoice-reviewer-rose.vercel.app/)** · [Public GitHub template](https://github.com/msaimanish/invoice-reviewer-template)

---

## Currently Building

### 01 · ECHOES
**Autonomous multi-agent village simulation with persistent memory and rumour propagation**

A C++20 simulation engine where NPCs perceive events, form beliefs, remember, and influence each other through gossip, producing emergent social consequences that can be traced and replayed.

- Designed a **perceive → remember → believe → decide → act** agent loop, combining **utility AI and GOAP planning** with **A\*** navigation.
- Built a **deterministic fixed-step simulation** on an **ECS (EnTT)** with seeded randomness, an event journal, and replayable scenarios.
- Implemented **belief and rumour propagation with provenance**, tracking source, transmission chain, and confidence, so information is never treated as verified fact.
- Kept the engine authoritative: LLM and ML components only propose **typed actions**, which C++ validates before they change world state, and the game runs fully without them.
- Added a **developer inspector** for decision traces, memory retrieval, and social graphs, and evaluated behavior against rule-based baselines across seeded scenarios.

**Tech:** C++20 · EnTT · SFML 3 · SQLite · CMake · vcpkg · GoogleTest  
**Repository:** [msaimanish/ECHOES](https://github.com/msaimanish/ECHOES)

---

## Open Source

- **Matplotlib:** Contributed a documentation fix to hide the version warning banner on the development documentation pages. [PR #32543](https://github.com/matplotlib/matplotlib/pull/32543) — merged.

---

## Hackathon Projects

### Slidesmart — EduHacks
An AI-powered educational tool that turns long YouTube videos and text documents into concise, visually engaging presentation slides.

- Used **AssemblyAI** and **Azure Text Analytics** for summarization and key-phrase extraction.
- Worked on a **Stable Diffusion** image-generation pipeline and explored **WebAssembly (Wasm)** for faster inference.
- Developed the web application with **Django, Python, HTML, and CSS**.

**Tech:** Python · Django · AssemblyAI · Azure Text Analytics · Stable Diffusion · Wasm

### tPay — NewHacks
A facial-recognition payment authentication prototype designed for campus payments.

- Built a transfer-learning pipeline with **MobileNet, TensorFlow, and Keras**, trained on **3,000+ facial images** and negative samples.
- Integrated recognition into a **Django** application with an SQL database for registration, identity verification, and payment authentication.

**Tech:** Python · TensorFlow/Keras · MobileNet · Django · SQL

### Weed Detech — Harvest Hacks
A computer-vision application that identifies and localizes weeds in crop images to support targeted pesticide use.

- Developed the **Streamlit** frontend and helped integrate it with the team’s **ConvNeXt** object-detection pipeline.
- Contributed to integrating a transfer-learned model trained on **Google Cloud TPUs**, returning bounding boxes for detected weeds.

**Tech:** Python · Streamlit · Computer Vision · ConvNeXt · Google Cloud TPUs

---

## Awards & Hackathons

| Date | Event | Result | Project |
|:---|:---|:---|:---|
| **Sep 2026** | Smart India Hackathon | **Internal Round Qualifier** — qualified among 154 teams | SIFSentinel · Oil India Limited problem statement 26165 |
| **Dec 2022** | EduHacks · Major League Hacking (MLH) | **First Overall** | Slidesmart |
| **Nov 2022** | NewHacks · Major League Hacking (MLH) | **Synopsys Smart Everything Sponsor Prize** | tPay |
| **Nov 2022** | Harvest Hacks · Major League Hacking (MLH) | **2nd Place Overall** | Weed Detech |

---

## Experience & Leadership

**G-ELECTRA Tech Club — GITAM University**  
*Web Development Lead · August 2025 – August 2026*

- Led development of two websites for tech-fest promotion, event information, and participant engagement.
- Collaborated with a team to integrate interactive 3D features and build responsive web experiences.
- Improved rendering performance, UI responsiveness, and cross-device compatibility.

---

## Tech Stack

<p align="center">
  <img src="https://skillicons.dev/icons?i=py,cpp,js,ts,react,nextjs,threejs,html,css&perline=9" alt="Languages and web technologies" />
  <br />
  <img src="https://skillicons.dev/icons?i=pytorch,tensorflow,sklearn,opencv&perline=9" alt="Machine learning and computer vision" />
  <br />
  <img src="https://skillicons.dev/icons?i=fastapi,flask,django,postgres,firebase&perline=9" alt="Backend and databases" />
  <br />
  <img src="https://skillicons.dev/icons?i=docker,kubernetes,aws,gcp,linux,git,github&perline=9" alt="Infrastructure and cloud" />
</p>

<details>
  <summary><strong>Detailed technical skills</strong></summary>
  <br />

  **Languages & Web:** Python · C++ · JavaScript · SQL · HTML · CSS · Next.js · Three.js · Streamlit

  **AI / ML / NLP:** PyTorch · TensorFlow/Keras · scikit-learn · XGBoost · OpenCV · MediaPipe · NumPy · Pandas · Hugging Face · Sentence Embeddings · RAG · Computer Vision · NLP

  **Agentic AI & LLMs:** LangGraph · MCP / FastMCP · Amazon Bedrock / Nova · Gemini API

  **Backend & Databases:** FastAPI · Flask · Django · PostgreSQL · pgvector · Firestore

  **MLOps, Infrastructure & Cloud:** Git · Docker · Docker Compose · Kubernetes · Linux · MLflow · Google Cloud Platform · AWS

  **Computer Science:** Data Structures & Algorithms · Object-Oriented Programming · Operating Systems · DBMS
</details>

---

## GitHub Activity

<p align="center">
  <img height="165" src="https://github-stats-extended.vercel.app/api?username=msaimanish&show_icons=true&include_all_commits=true&bg_color=09090F&title_color=C084FC&text_color=E9D5FF&icon_color=6D28D9&hide_border=true&rank_icon=github" alt="Manish's GitHub statistics" />
  <img height="165" src="https://github-stats-extended.vercel.app/api/top-langs/?username=msaimanish&layout=compact&langs_count=8&bg_color=09090F&title_color=C084FC&text_color=E9D5FF&hide_border=true" alt="Most used programming languages" />
</p>

<p align="center">
  <img src="https://streak-stats.demolab.com?user=msaimanish&background=09090F&ring=6D28D9&fire=C084FC&currStreakLabel=C084FC&sideLabels=E9D5FF&dates=A78BFA&hide_border=true" alt="GitHub contribution streak" />
</p>

### Contribution Activity

<!-- BEGIN ACTIVITY-GRAPH -->
<picture>
  <source media="(max-width: 767px)" srcset="activity-graph-mobile.svg">
  <img src="activity-graph.svg" alt="Activity Graph" width="100%">
</picture>
<!-- END ACTIVITY-GRAPH -->

### Contribution Snake

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/msaimanish/msaimanish/output/github-contribution-grid-snake-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/msaimanish/msaimanish/output/github-contribution-grid-snake.svg" />
    <img alt="Animated GitHub contribution snake" src="https://raw.githubusercontent.com/msaimanish/msaimanish/output/github-contribution-grid-snake.svg" width="100%" />
  </picture>
</p>

---

## Education

**GITAM University — Hyderabad, India**  
Bachelor of Technology in Computer Science · **2024 – Expected April 2028**  
CGPA: **9.67/10.0**

Relevant coursework: Data Structures, Design and Analysis of Algorithms, Operating Systems, Database Management Systems, Object-Oriented Programming, Probability and Statistics, Linear Algebra, Calculus and Differential Equations.

---

<p align="center">
  <em>Building intelligent systems through machine learning, thoughtful engineering, and continuous experimentation.</em>
</p>

<p align="center">
  <img src="https://capsule-render.vercel.app/api?type=waving&color=0:09090F,50:2E1065,100:6D28D9&height=120&section=footer" width="100%" alt="Decorative footer wave" />
</p>
