<div align="center">

<!-- ═══════════════════════════════ HEADER ═══════════════════════════════ -->
<svg width="760" height="170" viewBox="0 0 760 170" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Ghassan Gaidi">
  <defs>
    <linearGradient id="nameGrad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#DC2626"/>
      <stop offset="50%" stop-color="#f0f0f0"/>
      <stop offset="100%" stop-color="#DC2626"/>
    </linearGradient>
    <linearGradient id="ruleGrad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#DC2626" stop-opacity="0"/>
      <stop offset="50%" stop-color="#DC2626" stop-opacity="1"/>
      <stop offset="100%" stop-color="#DC2626" stop-opacity="0"/>
    </linearGradient>
  </defs>

  <text x="380" y="72" text-anchor="middle" font-family="Georgia, 'Times New Roman', serif" font-size="56" font-weight="bold" letter-spacing="6" fill="url(#nameGrad)">GHASSAN GAIDI</text>

  <line x1="120" y1="94" x2="640" y2="94" stroke="url(#ruleGrad)" stroke-width="1.5"/>

  <text x="380" y="124" text-anchor="middle" font-family="'Courier New', monospace" font-size="16" fill="#9ca3af">forward deployed engineer — embedded with teams, shipping end-to-end</text>
  <text x="380" y="150" text-anchor="middle" font-family="'Courier New', monospace" font-size="13" fill="#6b7280">Rust <tspan fill="#DC2626">·</tspan> Python <tspan fill="#DC2626">·</tspan> TypeScript</text>
</svg>

<p>
  <a href="https://ghassan.tech"><img src="https://img.shields.io/badge/ghassan.tech-DC2626?style=flat-square&logo=googlechrome&logoColor=white" alt="ghassan.tech"></a>
  <a href="mailto:gg2574@proton.me"><img src="https://img.shields.io/badge/email-gg2574%40proton.me-6b7280?style=flat-square&logo=protonmail&logoColor=white" alt="email"></a>
  <img src="https://img.shields.io/badge/location-Bizerte%2C_Tunisia-6b7280?style=flat-square" alt="Bizerte, Tunisia">
  <img src="https://img.shields.io/badge/status-%E2%9A%A1%20open%20to%20remote%20roles-00ff41?style=flat-square" alt="Open to remote roles">
</p>

</div>

---

### About

**Forward Deployed Engineer** — final-year ICT student (graduating June 2027) who embeds with a team, turns an ambiguous ask into a scoped plan, and ships the backend, APIs and integrations that make it real.

I build in **Rust, Python and TypeScript**, with a security engineer's bias toward systems that are correct by construction and verified in CI: formally modeled protocols, APIs with real auth and rate limits, and products that are deployed and used — not demoed. **Multiple verified high-severity vulnerability reports on HackerOne.** Published SDKs on **npm** and **PyPI**.

---

> ⚡ **Available for internships, part-time & contract engagements (20–30 h/wk) immediately — full-time from June 2027. Open to relocation.**

---

## How I Work

| | |
|---|---|
| **01 · Embed & scope** | Sit with the problem: users, constraints, data, edge cases. Turn vague requirements into a concrete delivery plan. |
| **02 · Ship the vertical slice** | Backend, API, integrations, UI when needed — deployed and working, early and often. |
| **03 · Harden it** | Auth, rate limits, billing, CI gates, fuzzing; formal models where correctness matters. |
| **04 · Hand over** | Docs, tests and runbooks so the team owns it after I leave. |

---

## Featured Work

<table>
<tr>
<td width="33%" valign="top">

### <a href="https://github.com/ghassan-gaidi/Null">Null</a>
<sub>Rust · Cryptography</sub>

**Post-quantum, metadata-resistant terminal messenger.** End-to-end encrypted, serverless, RAM-only — zero forensic residue.

- Hybrid **post-quantum handshake**, formally modeled in **Tamarin** and verified in CI
- **124 automated tests** + fuzzing, known-answer vectors, reproducible builds
- Ongoing PQ rekeying in a triple ratchet · deniable by default
- Multi-transport (Tor / I2P) · `clippy -D warnings` clean

[![CI](https://github.com/ghassan-gaidi/Null/actions/workflows/ci.yml/badge.svg)](https://github.com/ghassan-gaidi/Null/actions)
[![tests](https://img.shields.io/badge/tests-124%20green-00ff41?style=flat-square)](https://github.com/ghassan-gaidi/Null)
[![license](https://img.shields.io/badge/license-MIT%20%7C%20Apache--2.0-blue?style=flat-square)](https://github.com/ghassan-gaidi/Null)

</td>
<td width="33%" valign="top">

### <a href="https://github.com/ghassan-gaidi/neura">neura</a>
<sub>TypeScript · Python · Live</sub>

**Managed memory API for AI agents** — drop-in persistent memory, state, webhooks and metered payments.

- **TS + Python SDKs on npm and PyPI** (`neura-api`)
- Semantic memory search, batch ops, HMAC-signed webhooks with retry
- **USDC payments via x402** on Base · usage metering · key management dashboard
- Next.js 16 + Supabase + pgvector · deployed on Vercel

[![live](https://img.shields.io/badge/live-neura--blond.vercel.app-000?style=flat-square)](https://neura-blond.vercel.app)
[![npm](https://img.shields.io/badge/npm-neura--api-CB3837?style=flat-square&logo=npm&logoColor=white)](https://www.npmjs.com/package/neura-api)
[![PyPI](https://img.shields.io/badge/PyPI-neura--api--python-3775A9?style=flat-square&logo=pypi&logoColor=white)](https://pypi.org/project/neura-api-python/)

</td>
<td width="33%" valign="top">

### <a href="https://github.com/ghassan-gaidi/drops.codes">drops.codes</a>
<sub>TypeScript · Next.js 16 · Live</sub>

**File-sharing platform** — upload, share, track. A WeTransfer alternative with teeth.

- No-signup uploads to **500 MB**: password protection, expiry, QR codes
- **12+ in-browser viewers** — PDF, code, EPUB, spreadsheets, ZIP, torrents
- **Build & Host**: write HTML/CSS/JS in the browser, publish instantly
- Team workspaces + analytics; subscriptions via **Dodo Payments**

[![live](https://img.shields.io/badge/live-dropscodes.vercel.app-000?style=flat-square)](https://dropscodes.vercel.app)
[![Next.js](https://img.shields.io/badge/Next.js-16-000?style=flat-square&logo=nextdotjs&logoColor=white)](https://nextjs.org)
[![Supabase](https://img.shields.io/badge/Supabase-Postgres-3ECF8E?style=flat-square&logo=supabase&logoColor=white)](https://supabase.com)

</td>
</tr>
</table>

**Also shipped**

- **[Dominion](https://github.com/ghassan-gaidi/Dominion)** — live crypto-intelligence dashboard + 50+ command Telegram bot, 30+ REST endpoints, premium tiers via Polar.sh
- **[parrot](https://github.com/ghassan-gaidi/parrot)** — diff-scoped Rust CLI that audits tests and mutation-tests only the code a PR changed
- **[cyrus-relay](https://github.com/ghassan-gaidi/cyrus-relay)** — OpenAI-compatible LLM gateway with a free tier and USDC settlement
- **[route-tn](https://github.com/ghassan-gaidi/route-tn)** — offline Tunisian driving-test revision app (240 corrected exam questions)

---

## Security Research

Multiple vulnerability reports submitted on **HackerOne**, verified at **high severity** — API security, auth logic, and applied cryptography. Details are restricted by program disclosure terms.

---

## Skills

<table>
<tr>
<td width="50%" valign="top">

**Languages**
`Rust` `Python` `TypeScript` `JavaScript` `SQL`

**Backend & integration**
`REST API design` `Flask` `Next.js` `Supabase` `SQLite` `webhooks` `usage-based billing` `x402 / USDC payments`

</td>
<td width="50%" valign="top">

**Security**
`vulnerability research` `API security` `applied cryptography` `formal modeling (Tamarin)` `fuzz testing`

**Tools**
`Git` `GitHub Actions (CI)` `Linux` `Vercel` `npm` `PyPI`

</td>
</tr>
</table>

---

## Education & Languages

**Bachelor's Degree (Licence) in Information and Communication Technology** — expected June 2027
Université de Carthage, Faculté des Sciences de Bizerte

**Arabic** (fluent) · **French** (conversational) · **English** (IELTS C1)

---

<div align="center">

### GitHub activity

![Stats](https://github-readme-stats.vercel.app/api?username=ghassan-gaidi&show_icons=true&theme=dark&hide_border=true&count_private=true&include_all_commits=true&bg_color=00000000&text_color=9ca3af&title_color=ffffff&icon_color=DC2626)

![Top Langs](https://github-readme-stats.vercel.app/api/top-langs/?username=ghassan-gaidi&theme=dark&hide_border=true&count_private=true&layout=compact&bg_color=00000000&text_color=9ca3af&title_color=ffffff)

<a href="https://github.com/ghassan-gaidi/ghassan-gaidi/actions/workflows/loc-heatmap.yml">
  <img src="./assets/loc-heatmap.svg" alt="Lines of code written per day heatmap and daily additions vs deletions" width="760" />
</a>

</div>

---

<div align="center">

`$ whoami`

**ghassan.tech** · [github.com/ghassan-gaidi](https://github.com/ghassan-gaidi) · [linkedin.com/in/ghassan-gaidi](https://linkedin.com/in/ghassan-gaidi-4637b3319) · [gg2574@proton.me](mailto:gg2574@proton.me)

<sub>PGP: A060 94AB E482 FB77 C67F F0F2 1266 E7E4 3803 2BD1</sub>

</div>
