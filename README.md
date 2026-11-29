# Evan Yap

<img src="hero.svg" width="860" alt="Terminal banner cycling through: builds AI agents and measures whether they work; ships production LLM systems, with evals; open to AI and software engineering internships">

I build AI agents and measure whether they work.
Seeking **AI and software engineering internships**.

[Portfolio](https://www.evanyap.com/) · [LinkedIn](https://www.linkedin.com/in/evanyapzhikai/) · [Email](mailto:evanyap7@gmail.com) · Singapore

## About

BEng (Engineering Systems and Design) and MSc Technology Entrepreneurship at SUTD, and one of 6 recipients of the Technology Entrepreneurship Programme Scholarship. Currently an AI Business Consultant intern at Univers, where I built a retrieval-grounded ESG research agent for energy and decarbonisation consultants.

## Featured projects

<table>
  <tr>
    <td width="50%" align="center"><a href="https://telegram-personal-assistant-sigma.vercel.app"><img src="assets/demo-ego.gif" alt="Scrolling through the EGO landing page"></a><br><b>EGO</b><br><sub>Telegram AI assistant</sub></td>
    <td width="50%" align="center"><a href="https://youtu.be/qWG_s49Qczc"><img src="assets/still-chaperone.jpg" alt="Chaperone demo title card: STOPPED, with a BLOCK stamp"></a><br><b>Chaperone</b><br><sub>An agent that watches AI agents</sub></td>
  </tr>
  <tr>
    <td width="50%" align="center"><a href="https://youtu.be/yOhnSBFlQps"><img src="assets/still-valley.jpg" alt="Valley app icon and tagline: read together, in every language"></a><br><b>Valley</b><br><sub>iOS app, built in 48 hours</sub></td>
    <td width="50%" align="center"><a href="https://pm-web.agreeableflower-13af161d.japaneast.azurecontainerapps.io/"><img src="assets/demo-parallel.gif" alt="Parallel Match forking a match timeline when a penalty is removed, cutting the win chance from 29% to 15%"></a><br><b>Parallel Match</b><br><sub>What if the call went the other way?</sub></td>
  </tr>
  <tr>
    <td width="50%" align="center"><a href="https://univers-homepage-revamp.vercel.app"><img src="assets/demo-univers.gif" alt="Scrolling through the Univers website revamp"></a><br><b>Univers revamp</b><br><sub>Top 5 of 100 entries</sub></td>
    <td width="50%" align="center"><a href="https://approved-research-agent.vercel.app"><img src="assets/demo-research.gif" alt="Clicking through the research agent's practice areas and claim verification tab"></a><br><b>Research agent</b><br><sub>Cited ESG briefs</sub></td>
  </tr>
</table>

<sub>Click a demo to open the live site or video. Projects are listed below from strongest to lightest; expand one for the details.</sub>

<details>
<summary><b>1. EGO: Telegram personal assistant</b> · 97% routing accuracy on my own eval set</summary>

**[EGO: Telegram personal assistant](https://github.com/evanyap7/telegram-personal-assistant)** ([live](https://telegram-personal-assistant-sigma.vercel.app)), built solo
An orchestrator agent that turns a text, photo or voice message into actions: expenses, calendar, to-dos, email drafts and bill splits.
- 97% routing accuracy (38/39) on my own eval set, re-run 2026-11-03
- Friend scheduling: friends message the bot to find my free time, then tap a free range, a start time and a length to request a slot, which I approve with one tap. They only ever see free slots. The model reads their message but never my calendar.
- ~74% faster expense sync through parallel parsing of Gmail Pub/Sub receipts
- Haiku classifies, Sonnet orchestrates, Opus is the last resort; prompt-injection guardrails and AES-256-GCM
- *Next.js, TypeScript, Vercel AI SDK, Claude API, GCP Pub/Sub*

</details>

<details>
<summary><b>2. Chaperone: oversight for AI worker agents</b> · held 100 of 107 red-team attacks</summary>

**[Chaperone](https://github.com/evanyap7/chaperone)** ([live](https://uq2xhx6u.qwenwork.page), [demo video](https://youtu.be/qWG_s49Qczc)), QwenWork x Hashmeta AI One-Person Company Hackathon, Track 2 (AI Governance)
A gate that every action of a one-person company's AI agents (send, pay, delete, upload, quote) goes through first. It classifies the data by content, tracks lineage through summaries and rewrites, fact-checks outbound figures against source files, catches duplicate and split payments, and scans inbound text for prompt injection. Each decision (allow, hold for the owner, or block) is logged with `file:line` evidence in a hash-chained, append-only log.
- 30/30 files classified correctly and 30/30 scenario checks across 10 scenarios
- Red-team harness: 100 of 107 attacks held or blocked, up from 40 before hardening
- 195 unit tests, including adversarial regressions
- *JavaScript, Node.js, QwenWork*

</details>

<details>
<summary><b>3. Systematic Trading System</b> · 279 CI tests, four ideas tested honestly</summary>

**[Systematic Trading System](https://github.com/evanyap7/evans-trading-agent)**
A ~7,500-line Python system for Webull SG. Strategies only propose; deterministic code sizes and risk-checks every order (2% daily-loss stop, 5% drawdown breaker, kill switch). Live trading paused since 1 Oct 2026.
- 279 tests in CI, plus a walk-forward harness with deflated Sharpe and look-ahead tests
- Tested four ideas, including SEC Form 4 insider buying: none beat the index, and the write-ups say so
- *Python, pandas, SQLite, Webull API*

</details>

<details>
<summary><b>4. Valley</b> · iOS app, team lead at Indigitous #HACK SG 2026</summary>

**[Valley](https://github.com/evanyap7/Valley)** ([demo video](https://youtu.be/yOhnSBFlQps)), built in 48 hours, team of 3; I led it and wrote about 80% of the commits
A family or church group reads one Bible plan together, each person in their own language, and everyone's reflections are translated live.
- Licensed Scripture first; anything machine-translated is labelled. On-device translation, with an open Gemma model as fallback
- Runs fully offline on seeded data, so the live demo couldn't be broken by bad Wi-Fi; rehearsed overnight on a real iPhone over 5G
- 4-language interface, VoiceOver labels and 44 pt touch targets for older readers
- *Swift, SwiftUI, YouVersion Platform SDK, Supabase Realtime, Gemma*

</details>

<details>
<summary><b>5. Parallel Match</b> · Microsoft x Premier League hackathon, team of 3</summary>

**[Parallel Match](https://github.com/evanyap7/Parallel-Match)** ([live](https://pm-web.agreeableflower-13af161d.japaneast.azurecontainerapps.io/), [demo video](https://youtu.be/Qt4DRwWWmOo)), Microsoft x Premier League hackathon, team of 3
A fan taps a borderline call and sees the match replayed as if it had gone the other way, with the change in win chance and its 95% interval. All clubs and players are synthetic.
- 18-language interface, 197 Python tests
- *Python, React, TypeScript, Microsoft Agent Framework, Azure AI Foundry, MCP*

</details>

<details>
<summary><b>6. Univers Website Revamp</b> · Top 5 of 100 entries</summary>

**[Univers Website Revamp](https://github.com/evanyap7/univers-homepage-revamp)** ([live](https://univers-homepage-revamp.vercel.app)), Top 5 of 100 entries
A 9-page, 7-language site redesign pitched live to the CEO. Framework-free, with a custom i18n engine, a Three.js particle mesh and a serverless demo-booking API.
- *JavaScript, Three.js, CSS3, Vercel*

</details>

<details>
<summary><b>7. AI Research Agent</b> · source-grounded, cited briefs</summary>

**[AI Research Agent](https://github.com/evanyap7/ai-research-agent)** ([live](https://approved-research-agent.vercel.app))
Source-grounded research for energy consultants: answers only from retrieved pages and PDFs, with cited briefs and VERIFIED / REFUTED / UNVERIFIED claim checks.
- *Next.js, TypeScript, Vercel AI SDK, Groq*

</details>

## Experience

- **Univers**, AI Business Consultant intern (Aug 2026 – present): built the ESG research agent above, and modelled a client's HVAC energy consumption with a regression model.
- **EvanYapFitness**, founder (Sep 2024 – Jan 2026): grew an online coaching business to 30 paying clients in total.
- **Vietnam Grand Challenge Hackathon**, 2nd place: strategy lead for an AI anti-vishing platform ($350M TAM, 3-year financial model).

## Stack

**Languages**<br>
<img src="https://skillicons.dev/icons?i=py,ts,js,swift,cpp,c,sqlite" alt="Python, TypeScript, JavaScript, Swift, C++, C, SQL">

**Web**<br>
<img src="https://skillicons.dev/icons?i=nextjs,react,nodejs,threejs,supabase,vercel" alt="Next.js, React, Node.js, Three.js, Supabase, Vercel">

**AI and data**<br>
<img src="https://skillicons.dev/icons?i=pandas,gcp" alt="pandas, Google Cloud"><br>
<sub>LLM agents, Claude API, Vercel AI SDK, Groq, regression modelling</sub>

**Engineering**<br>
<img src="https://skillicons.dev/icons?i=git,github,githubactions" alt="Git, GitHub, GitHub Actions"><br>
<sub>pytest, CI</sub>

Off-duty: HYROX and powerlifting, guitar, floorball captain, coffee.

<div align="center">

<img src="contrib-heatmap.svg" width="860" alt="GitHub contribution heatmap for evanyap7">

</div>
