<p><a href="https://www.evanyap.com/"><picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="art/header-narrow-dark.svg">
  <source media="(max-width: 600px)" srcset="art/header-narrow-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="art/header-wide-dark.svg">
  <img src="art/header-wide-light.svg" width="860" alt="Evan Yap, Singapore, SUTD. I build AI agents and measure whether they work. Headline results: 1st place at Daytona HackSprint Singapore with KenaCheck (Dec 2026), Chaperone held or blocked 100 of 107 attacks in my own red-team test, and a live count of tests passing in CI.">
</picture></a></p>

Open to **AI, software and quant internships**, part-time or remote from Feb 2027, full-time from Aug 2027 · Singapore · [Portfolio](https://www.evanyap.com/) · [LinkedIn](https://www.linkedin.com/in/evanyapzhikai/) · [Email](mailto:evanyap7@gmail.com)

**Results**
- **1st place**, Daytona HackSprint Singapore, Dec 2026, with [KenaCheck](https://github.com/evanyap7/kenacheck)
- **Top 9 of 250+ participants** (finalist), QwenWork x Hashmeta AI One-Person Company Hackathon, Dec 2026, with [Chaperone](https://github.com/evanyap7/chaperone)
- **People's Choice Award**, Indigitous #HACK SG, Nov 2026, with [Valley](https://github.com/evanyap7/Valley)
- Earlier: **2nd place**, Vietnam's Grand Challenge Hackathon, VinUniversity, May 2026, and **Top 5 of 100 entries** in Univers' [Corporate Website Revamp Challenge](https://github.com/evanyap7/univers-homepage-revamp), pitched live to the CEO

## Selected work

<p><a href="https://github.com/evanyap7/kenacheck"><picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="art/project-kenacheck-narrow-dark.svg">
  <source media="(max-width: 600px)" srcset="art/project-kenacheck-narrow-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="art/project-kenacheck-wide-dark.svg">
  <img src="art/project-kenacheck-wide-light.svg" width="860" alt="01. KenaCheck, a scam link checker for families: 1st place at Daytona HackSprint Singapore, built in one afternoon by a team of 2.">
</picture></a></p>

<a href="https://github.com/evanyap7/kenacheck"><img src="assets/kenacheck-first-place.jpg" width="860" alt="Evan Yap and Jia Wei standing under a screen that reads 1st place, JEWY, KenaCheck."></a>

A relative forwards a suspicious SingPost, DBS or OCBC message. KenaCheck opens the link in a throwaway Daytona sandbox instead of on anyone's phone, reads what the page asks for, and returns a verdict in plain English and Simplified Chinese. Qwen Cloud gives the verdict, an open model on Nosana gives a second opinion that can raise the risk but never lower it, and the result lands in a family room on Alook. Each step lights up only if that service really ran. **1st place at Daytona HackSprint Singapore** (19 Dec 2026), built and demoed the same afternoon by a team of 2; 106 of 106 tests pass in CI.<br>
[Code](https://github.com/evanyap7/kenacheck) · [Demo video](https://youtu.be/5OFc4-esvS8)

<p><a href="https://github.com/evanyap7/chaperone"><picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="art/project-chaperone-narrow-dark.svg">
  <source media="(max-width: 600px)" srcset="art/project-chaperone-narrow-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="art/project-chaperone-wide-dark.svg">
  <img src="art/project-chaperone-wide-light.svg" width="860" alt="02. Chaperone, an oversight gate for AI agents: held or blocked 100 of 107 attacks in my own red-team test, up from 40 before the fixes. Top 9 of 250+.">
</picture></a></p>

A gate that every action of a one-person company's AI agents (send, pay, delete, upload, quote) goes through first. Each decision (allow, hold for the owner, or block) is logged with `file:line` evidence in a hash-chained, append-only log. **Top 9 of 250+ participants** in the QwenWork x Hashmeta AI One-Person Company Hackathon (AI Governance track), pitched live to four judges in the final.<br>
[Code](https://github.com/evanyap7/chaperone) · [Demo video](https://youtu.be/qWG_s49Qczc)

<p><a href="https://github.com/evanyap7/telegram-personal-assistant"><picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="art/project-ego-narrow-dark.svg">
  <source media="(max-width: 600px)" srcset="art/project-ego-narrow-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="art/project-ego-wide-dark.svg">
  <img src="art/project-ego-wide-light.svg" width="860" alt="03. EGO, a money and training coach on Telegram: 33 of 33 routing cases correct on my own eval set, re-run 8 Dec 2026.">
</picture></a></p>

<a href="https://telegram-personal-assistant-sigma.vercel.app"><img src="assets/ego-voice-demo.png" width="860" alt="EGO's interactive demo. A Telegram voice memo, 'Spent 45 dollars on petrol at Shell', is transcribed, recognised as an expense and logged as SGD 45.00 under Transport, and the bot replies with a card to change the category or undo."></a>

<a href="https://github.com/evanyap7/telegram-personal-assistant"><img src="assets/ego-avatar.gif" width="112" align="left" alt="EGO's animated avatar: a cartoon character in a navy suit, red tie and sunglasses, turning its head."></a>
A money and training coach in one Telegram chat. A text, photo or voice note becomes a logged expense, a split bill, a budget check or the next set of my lifting programme. The expenses and workouts it logs come with an undo button. Sonnet orchestrates typed tools, Haiku reads payment emails and Opus steps in only when Sonnet fails.<br>
I started EGO on 31 Aug 2026, a few weeks before Meta's Muse agent came to the Mac, so it also ran my calendar, to-dos and inbox. Once Muse could work inside those apps directly, I [handed them over](https://github.com/evanyap7/telegram-personal-assistant#before-muse-and-after), deleted about 17,000 lines and kept what depends on data only EGO holds. Built solo. I re-ran the routing eval after the handoff, on 8 Dec 2026: 33 of 33 on [my own set](https://github.com/evanyap7/telegram-personal-assistant/blob/main/docs/benchmarks.md), six of them requests EGO must now leave to Muse. Before the handoff it scored 38 of 39.<br>
[Code](https://github.com/evanyap7/telegram-personal-assistant) · [Interactive demo](https://telegram-personal-assistant-sigma.vercel.app)

<br clear="left">

<p><a href="https://github.com/evanyap7/evans-trading-agent"><picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="art/project-trading-narrow-dark.svg">
  <source media="(max-width: 600px)" srcset="art/project-trading-narrow-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="art/project-trading-wide-dark.svg">
  <img src="art/project-trading-wide-light.svg" width="860" alt="04. Systematic Trading System for Webull SG: 5 strategy ideas tested. None showed an edge, and I wrote that up.">
</picture></a></p>

A ~8,000-line Python system for Webull SG. Strategies only propose; deterministic code sizes and risk-checks every order (2% daily-loss stop, 5% drawdown breaker, kill switch). I tested five ideas, including SEC Form 4 insider buying, on a walk-forward harness with deflated Sharpe and look-ahead tests. None showed an edge over buying and holding, and the write-ups say so. Live trading has been paused since 1 Oct 2026.<br>
[Code](https://github.com/evanyap7/evans-trading-agent)

<p><a href="https://github.com/evanyap7/Valley"><picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="art/project-valley-narrow-dark.svg">
  <source media="(max-width: 600px)" srcset="art/project-valley-narrow-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="art/project-valley-wide-dark.svg">
  <img src="art/project-valley-wide-light.svg" width="860" alt="05. Valley, an iOS app for shared Bible reading: 48 hours from idea to working app, as team lead with about 80% of the commits. People's Choice Award.">
</picture></a></p>

A family or church group reads one Bible plan together, each person in their own language, and everyone's reflections are translated live. Built in 48 hours at Indigitous #HACK SG 2026 by a team of 4, where it won the **People's Choice Award**; I led it and wrote about 80% of the commits. It runs fully offline on seeded data, so the live demo couldn't be broken by bad Wi-Fi.<br>
[Code](https://github.com/evanyap7/Valley) · [Demo video](https://youtu.be/yOhnSBFlQps)

<p><a href="https://github.com/evanyap7/airborne"><picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="art/project-airborne-narrow-dark.svg">
  <source media="(max-width: 600px)" srcset="art/project-airborne-narrow-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="art/project-airborne-wide-dark.svg">
  <img src="art/project-airborne-wide-light.svg" width="860" alt="06. Airborne, a voice and screen agent for the Mac: 528 tests I added, 299 Python and 229 Swift, on my fork of Freefall.">
</picture></a></p>

Hold a key, say what you want, and it clicks, types and answers inside your own Mac apps, on whichever model you pick. You can steer it while it works. It is my open source fork of [Freefall](https://github.com/walidboulanouar/freefall) by Walid Boulanouar, tuned for Claude, with cost tracking, saved routines and a voice. I added 528 tests. On 18 December it completed 16 of 18 everyday requests on the real app. Cost tracking, saved routines and the voice came later and have not been scored.<br>
[Code](https://github.com/evanyap7/airborne)

**Also:** the [Univers website revamp](https://github.com/evanyap7/univers-homepage-revamp) ([live](https://univers-homepage-revamp.vercel.app)), a 9-page, 7-language redesign that placed in the Top 5 of 100 entries in Univers' Corporate Website Revamp Challenge and was pitched live to the CEO; and an [ESG research agent](https://github.com/evanyap7/ai-research-agent) ([live](https://approved-research-agent.vercel.app)) built for energy consultants, that answers only from retrieved pages and PDFs, with cited briefs and claim checks.

## Background

BEng (Engineering Systems and Design) and MSc Technology Entrepreneurship at SUTD, and one of 6 recipients of the SUTD STEP Scholarship. Placed 2nd at Vietnam's Grand Challenge Hackathon (VinUniversity) as strategy lead for an AI anti-vishing platform ($350M TAM, 3-year financial model).

- **Univers**, AI Business Consultant Intern (Aug 2026 – Jan 2027): built the retrieval-grounded ESG research agent above for energy consultants, and modelled a client's HVAC energy consumption with a regression model.
- **EvanYapFitness**, founder (Sep 2024 – Jan 2026): grew an online coaching business to 30 paying clients.

**Stack:** Python, TypeScript, JavaScript, Swift · Next.js, React, Node.js · Claude API, Vercel AI SDK, pandas · pytest, GitHub Actions

Off-duty: HYROX and powerlifting, guitar, floorball captain, coffee.

<p><a href="data/scoreboard.json"><picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="art/scoreboard-narrow-dark.svg">
  <source media="(max-width: 600px)" srcset="art/scoreboard-narrow-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="art/scoreboard-wide-dark.svg">
  <img src="art/scoreboard-wide-light.svg" width="860" alt="Test scoreboard: the number of tests passing in each project's latest CI run, with the date of that run.">
</picture></a></p>

<sub>Counted from the log of each repo's latest CI run, and refreshed daily by <a href=".github/workflows/update-profile-art.yml">a workflow</a> that commits only when a number changes.</sub>
