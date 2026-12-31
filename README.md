# Ghassan Gaidi

**Forward Deployed Engineer** — Rust, Python, TypeScript. I ship backend APIs, developer tooling, and security systems from spec to CI.

Author of [`parrot-audit`](https://crates.io/crates/parrot-audit) (diff-scoped mutation testing, 81 stars) and [`Null`](https://github.com/ghassan-gaidi/Null) (post-quantum terminal messenger, 5/5 Tamarin handshake lemmas proven in CI), plus live TypeScript/Python SDKs on npm and PyPI.

[ghassan.tech](https://ghassan.tech) · [LinkedIn](https://linkedin.com/in/ghassan-gaidi-4637b3319) · [gg2574@proton.me](mailto:gg2574@proton.me) · [PGP](#contact)

> Graduating June 2027 (ICT, Université de Carthage). Available 20–30 h/wk now for internships or contracts; full-time from June 2027. Bizerte, Tunisia (UTC+1), remote or relocation.

---

## Flagship proof

### [parrot](https://github.com/ghassan-gaidi/parrot) — Rust · `crates.io/crates/parrot-audit`
Tests go green when they assert on mocks, mirror the implementation, or skip changed branches. Parrot parses only your Git diff with `tree-sitter` and mutates the changed lines to prove what your suite actually catches.

```text
  ✖ SURVIVED  MUT_ARITH  src/pricing.ts:22  in applyDiscount()
    arithmetic: * becomes /
    hint  no test pins the numeric result of this computation
    --- a/src/pricing.ts
    +++ b/src/pricing.ts
    @@ line 22 @@
    -    return price * discount;
    +    return price / discount;
    tests  tests/pricing.test.ts > keeps the discount bounded
```

Run locally: `cargo install --locked parrot-audit && parrot`

- **Engineering trade-off:** `1.2.0` used filesystem hardlinks for isolated mutation runs, which leaked in-place test writes back into the repo; `1.2.1` replaced hardlinks with real temp copies, an RAII restore guard, and a separate 180 s `cargo test --no-run` compile budget so slow Rust rebuilds do not count as test timeouts.
- **Evidence:** [60-PR evaluation (0/24 false positives on 1.2)](https://github.com/ghassan-gaidi/parrot/blob/main/docs/EVALUATION.md) · [Benchmarks vs `cargo-mutants` (1.07 s vs 3.34 s)](https://github.com/ghassan-gaidi/parrot/blob/main/docs/BENCHMARKS.md) · [crates.io (`1.2.1`)](https://crates.io/crates/parrot-audit) · [Docs](https://ghassan-gaidi.github.io/parrot/)
- **What it doesn't do yet:** Feature-gated Rust tests (`--features kv` in `rust-lang/log#727`, where 8 of 17 survivors in the 23-PR study were scope-caused) require explicit `--cargo-features` / `--all-features` flags on `main` rather than automatic inference from `#[cfg(feature = ...)]` in the diff (and are unreleased on `crates.io` `1.2.1`). Cold-start Vitest runs take 5.08 s on a 6-mutant fixture (above the 3 s target).

### [Null](https://github.com/ghassan-gaidi/Null) — Rust · Cryptography & Tamarin
A serverless, RAM-only terminal messenger that pads every wire frame to 2,048 bytes and proves its handshake properties in CI.

```text
$ cargo run --locked --bin null -- --peer loopback
[null] transports ready; elected path: tor
[null] HSM: software-ram (Tier 1) (isolates_keys=false)
[null] loopback demo: handshake → frames → shaper → decrypt
[null] handshake complete (3DH deniable + ML-KEM-1024)
[bob] ping
[alice] pong
```

- **Engineering trade-off:** Split Tamarin verification assume-guarantee rather than modeling the whole protocol in one file. `handshake.spthy` proves 5/5 lemmas in CI (`root_secrecy`, `kci_initiator`, and `mutual_agreement` for pinned `--verified` peers), while default deniable mode omits responder signatures by design—making deniable-responder KCI false by construction.
- **Evidence:** [CI & Supply-Chain Workflows](https://github.com/ghassan-gaidi/Null/actions) · [Tamarin Models (`handshake.spthy`)](https://github.com/ghassan-gaidi/Null/blob/main/model/README.md) · [Security Posture](https://github.com/ghassan-gaidi/Null/blob/main/docs/security-posture.md) · [Docs](https://ghassan-gaidi.github.io/Null/)
- **What it doesn't do yet:** `model/ratchet.spthy` times out (120–300 s) on DH-equality unification inside `Recv`, so ongoing ratchet secrecy rests on 132 tests, KATs, and fuzzing rather than a machine-checked proof. `--control-port` ephemeral `ADD_ONION` provisioning is experimental (static hidden services are the verified Tor path), and there is no third-party audit.

---

## Shipped products

- **[neura](https://github.com/ghassan-gaidi/neura)** ([live](https://neura-blond.vercel.app) · [`neura-api` npm](https://www.npmjs.com/package/neura-api) · [`neura-api-python` PyPI](https://pypi.org/project/neura-api-python/))
  Managed memory API for AI agents: 24 Next.js 16 routes (38 handlers), Supabase/pgvector (1024d HNSW), Voyage AI to Gemini embedding fallback, SHA-256 hashed API keys, HMAC-signed webhook retries, and Base USDC settlement via x402 (`0.3.0` on npm and PyPI).
  *Constraint:* Rate limiting (`100 req/min`) is in-memory per serverless instance rather than shared across replicas; live, 0 external paid users.

- **[drops.codes](https://github.com/ghassan-gaidi/drops.codes)** ([live](https://dropscodes.vercel.app))
  No-signup file sharing up to 500 MB on Next.js 16, Supabase, and Backblaze B2 (`eu-central-003`), with 11 in-browser viewers behind a format dispatcher, 8 public API v1 handlers, and Dodo Payments billing wired.
  *Constraint:* No CI workflow in the repo yet; anonymous 500 MB uploads carry storage cost exposure, and the Build & Host HTML/JS publisher needs sandbox isolation before untrusted public traffic (live, 0 paid users).

- **[Dominion](https://github.com/ghassan-gaidi/Dominion)** ([live (`crypto-empire-ten.vercel.app`)](https://crypto-empire-ten.vercel.app) · [`@Crypt0Emp1reBot`](https://t.me/Crypt0Emp1reBot))
  Python 3.11 / Flask 3 crypto market broadsheet (server-rendered Jinja2, no JS UI framework) and dual-mode Telegram bot sharing 54 REST routes, SQLite caching, public Ethereum RPC reads, Polar.sh webhook verification, and 5 GH Actions cron workflows.
  *Constraint:* SQLite blocks multi-instance horizontal scaling for alert and subscription state, and legacy deployment URLs still carry the `crypto-empire` slug (live, 0 paid subscribers).

- **[stm32-kicad-library](https://github.com/ghassan-gaidi/stm32-kicad-library)**
  Reproducible Python stdlib pipeline normalizing ST `.ioc`/XML, modm-devices, and KiCad geometry into 3,283 concrete MCU symbols across 30 KiCad 10 family libraries, 243 board symbols, and 31 measured footprints (`verify` CI green).

---

## Security & engineering notes

- **Security posture:** Disclosure policies and scope boundaries for my repositories live in [`parrot/SECURITY.md`](https://github.com/ghassan-gaidi/parrot/blob/main/SECURITY.md) and [`Null/SECURITY.md`](https://github.com/ghassan-gaidi/Null/blob/main/SECURITY.md). Private vulnerability reports I have submitted under program NDA are not linked publicly here.
- **Open problems I'm debugging:** (1) Tamarin `.oracle` heuristics for DH-equality unification inside hashed message keys in `Null`'s `ratchet.spthy`; (2) auto-inferring Cargo `#[cfg(feature = ...)]` flags from the diff in `parrot` instead of requiring `--cargo-features`.
- **Stack (backed by pinned repos):** Rust · Python · TypeScript · SQL · Next.js · Flask · Supabase / pgvector · Tamarin Prover · tree-sitter · GitHub Actions.
- **Education & languages:** Licence in ICT, Université de Carthage (Faculté des Sciences de Bizerte), expected June 2027. Arabic (fluent) · French (conversational) · English (IELTS C1).

---

## Contact

[ghassan.tech](https://ghassan.tech) · [github.com/ghassan-gaidi](https://github.com/ghassan-gaidi) · [linkedin.com/in/ghassan-gaidi-4637b3319](https://linkedin.com/in/ghassan-gaidi-4637b3319) · [gg2574@proton.me](mailto:gg2574@proton.me)

`PGP: A060 94AB E482 FB77 C67F F0F2 1266 E7E4 3803 2BD1`
