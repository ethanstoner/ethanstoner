# Ethan Stoner

**I build and run software end to end: cloud infrastructure, full-stack web apps and AI pipelines.**<br>
Computer Science at Cal State San Marcos. Open to software, cloud and AI internships, and part-time work.

**[Portfolio](https://ethanstoner.dev)** &nbsp;·&nbsp; **[Resume (PDF)](https://ethanstoner.dev/Ethan_Stoner_Resume.pdf)** &nbsp;·&nbsp; **[LinkedIn](https://linkedin.com/in/eastoner)** &nbsp;·&nbsp; **[Email](mailto:ethanstoner08@gmail.com)**

- **107 pull requests merged** into 58 open-source projects with 862,000+ combined stars, including Astro, pandas and Black.
- **187 paid orders in seven weeks** at SpinBanner, the 3D logo video shop I founded and run alone.
- **~120 AWS resources provisioned with Terraform** to deploy a multi-provider GenAI gateway end to end.
- **1.57x faster LLM decoding** than my first version, at 16k context on an RTX 4090, by finding and removing KV-cache copies.

## Tech stack

<p>
  <picture><source media="(prefers-color-scheme: dark)" srcset="assets/tech/python-dark.svg"><img src="assets/tech/python-light.svg" width="72" height="64" alt="Python"></picture>
  <picture><source media="(prefers-color-scheme: dark)" srcset="assets/tech/typescript-dark.svg"><img src="assets/tech/typescript-light.svg" width="72" height="64" alt="TypeScript"></picture>
  <picture><source media="(prefers-color-scheme: dark)" srcset="assets/tech/javascript-dark.svg"><img src="assets/tech/javascript-light.svg" width="72" height="64" alt="JavaScript"></picture>
  <picture><source media="(prefers-color-scheme: dark)" srcset="assets/tech/aws-dark.svg"><img src="assets/tech/aws-light.svg" width="72" height="64" alt="AWS"></picture>
  <picture><source media="(prefers-color-scheme: dark)" srcset="assets/tech/terraform-dark.svg"><img src="assets/tech/terraform-light.svg" width="72" height="64" alt="Terraform"></picture>
  <picture><source media="(prefers-color-scheme: dark)" srcset="assets/tech/cloudflare-dark.svg"><img src="assets/tech/cloudflare-light.svg" width="72" height="64" alt="Cloudflare"></picture>
  <picture><source media="(prefers-color-scheme: dark)" srcset="assets/tech/docker-dark.svg"><img src="assets/tech/docker-light.svg" width="72" height="64" alt="Docker"></picture>
  <picture><source media="(prefers-color-scheme: dark)" srcset="assets/tech/linux-dark.svg"><img src="assets/tech/linux-light.svg" width="72" height="64" alt="Linux"></picture>
  <picture><source media="(prefers-color-scheme: dark)" srcset="assets/tech/github-actions-dark.svg"><img src="assets/tech/github-actions-light.svg" width="72" height="64" alt="GitHub Actions"></picture>
  <picture><source media="(prefers-color-scheme: dark)" srcset="assets/tech/postgresql-dark.svg"><img src="assets/tech/postgresql-light.svg" width="72" height="64" alt="PostgreSQL"></picture>
  <picture><source media="(prefers-color-scheme: dark)" srcset="assets/tech/sqlite-dark.svg"><img src="assets/tech/sqlite-light.svg" width="72" height="64" alt="SQLite"></picture>
  <picture><source media="(prefers-color-scheme: dark)" srcset="assets/tech/pytorch-dark.svg"><img src="assets/tech/pytorch-light.svg" width="72" height="64" alt="PyTorch"></picture>
  <picture><source media="(prefers-color-scheme: dark)" srcset="assets/tech/hugging-face-dark.svg"><img src="assets/tech/hugging-face-light.svg" width="72" height="64" alt="Hugging Face Transformers"></picture>
  <picture><source media="(prefers-color-scheme: dark)" srcset="assets/tech/onnx-dark.svg"><img src="assets/tech/onnx-light.svg" width="72" height="64" alt="ONNX"></picture>
  <picture><source media="(prefers-color-scheme: dark)" srcset="assets/tech/anthropic-dark.svg"><img src="assets/tech/anthropic-light.svg" width="72" height="64" alt="Anthropic API"></picture>
  <picture><source media="(prefers-color-scheme: dark)" srcset="assets/tech/fastapi-dark.svg"><img src="assets/tech/fastapi-light.svg" width="72" height="64" alt="FastAPI"></picture>
  <picture><source media="(prefers-color-scheme: dark)" srcset="assets/tech/nextjs-dark.svg"><img src="assets/tech/nextjs-light.svg" width="72" height="64" alt="Next.js"></picture>
  <picture><source media="(prefers-color-scheme: dark)" srcset="assets/tech/react-dark.svg"><img src="assets/tech/react-light.svg" width="72" height="64" alt="React"></picture>
  <picture><source media="(prefers-color-scheme: dark)" srcset="assets/tech/nodejs-dark.svg"><img src="assets/tech/nodejs-light.svg" width="72" height="64" alt="Node.js"></picture>
  <picture><source media="(prefers-color-scheme: dark)" srcset="assets/tech/stripe-dark.svg"><img src="assets/tech/stripe-light.svg" width="72" height="64" alt="Stripe"></picture>
  <picture><source media="(prefers-color-scheme: dark)" srcset="assets/tech/playwright-dark.svg"><img src="assets/tech/playwright-light.svg" width="72" height="64" alt="Playwright"></picture>
  <picture><source media="(prefers-color-scheme: dark)" srcset="assets/tech/pytest-dark.svg"><img src="assets/tech/pytest-light.svg" width="72" height="64" alt="pytest"></picture>
</p>

## Experience

**[SpinBanner](https://spinbanner.com)**, Founder & Solo Engineer · 2026 – Present

<a href="https://spinbanner.com"><img align="right" width="320" src="assets/projects/spinbanner.webp" alt="SpinBanner 3D logo video: a spinning red tile between two hands"></a>

- A Python pipeline renders logos as looping 3D videos in Blender on the GPU, then captions and schedules them: 780+ automated TikTok posts on an account with 118M+ views.
- The shop runs on Cloudflare Workers and Stripe. Each order is reviewed, rendered on a home GPU and checked again before delivery.<br clear="right">

**Freelance Web Developer**, 4 paid clients, all live · 2026

- Moved a caramel shop off Squarespace to a custom Square store and migrated its 189 subscribers: [cherylscaramels.com](https://cherylscaramels.com).
- Replaced a band's paid Wix plans with a site its manager edits, a PayPal shop and a newsletter: [rivermistband.com](https://rivermistband.com).
- Moved eight live sites' email to Amazon SES (DKIM, DMARC) after a shared sending cap blocked client mail.

**Riffyx Labs**, Engineering Mentee · 2025 – 2026

- Deployed AWS's [multi-provider GenAI gateway reference design](https://github.com/aws-solutions-library-samples/guidance-for-multi-provider-generative-ai-gateway-on-aws): ECS Fargate, RDS, ALB, WAF, Bedrock Guardrails and PII masking.

**Roblox UGC**, Independent Creator · 2025 – Present

- 15,800+ sales in the past year, 12,000+ of them 3D items and emotes from my own AI pipelines.

## Open source

Five of my merged pull requests. **[See all of them](https://ethanstoner.dev/open-source)**

| Project | Stars | What I fixed |
|:--|:--|:--|
| [Astro](https://github.com/withastro/astro/pull/17861) | 64.9k | Fallback routes corrupted any path segment that started with the locale code. |
| [pandas](https://github.com/pandas-dev/pandas/pull/67406) | 50.9k | `qcut` never validated `q`: a bad bin count raised the wrong error, or none at all. |
| [Black](https://github.com/psf/black/pull/5411) | 42.4k | Formatting from a notebook crashed: it assumed every stdout has a `.buffer`. |
| [raylib](https://github.com/raysan5/raylib/pull/6187) | 36.1k | `MatrixCompose` read back components it had just overwritten, giving wrong rotations. |
| [Prefect](https://github.com/PrefectHQ/prefect/pull/22980) | 24.4k | Restored a retry backoff that callers had silently lost: jitter ignored the doubling. |

## Projects

**[Local LLM Lab](https://github.com/ethanstoner/local-llm-lab)** · Python, PyTorch, CUDA

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/projects/local-llm-lab-dark.webp"><img align="right" width="320" src="assets/projects/local-llm-lab-light.webp" alt="Decode speed by prompt length: 30.2 tokens per second at 16k tokens, against 19.1 before the change"></picture>

**Finding out why a 7B model slows down on long prompts.** A roofline built from measured hardware ceilings traced it to KV-cache copies, and a new attention path removed them.<br clear="right">

**[Curb Cut Project](https://curbcutproject.org)** · TypeScript, Cloudflare Workers, axe-core

<a href="https://curbcutproject.org"><img align="right" width="320" src="assets/projects/curb-cut.webp" alt="Curb Cut Project home page"></a>

**A WCAG 2.2 accessibility scanner and a published study.** Of 70 local nonprofit homepages, 66 had a detectable failure. The [data and methods](https://github.com/ethanstoner/curbcut-research) are open.<br clear="right">

**[kvstore](https://github.com/ethanstoner/kvstore)** · Java 21, AI-assisted

<a href="https://github.com/ethanstoner/kvstore"><img align="right" width="320" src="assets/projects/kvstore.webp" alt="A key written with redis-cli is still there after kvstore is killed and restarted"></a>

**A Redis-compatible database engine: ~105K writes/s and ~120K reads/s** (JMH). It uses its own LSM-tree storage engine, and standard Redis clients connect without changes.<br clear="right">

**[Tempo](https://github.com/ethanstoner/tempo-chess)** · C++20, PyTorch, AI-assisted

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/projects/tempo-dark.webp"><img align="right" width="320" src="assets/projects/tempo-light.webp" alt="Tempo's score against Stockfish 19 rose from 36% to 70% at the 2800 setting"></picture>

**A chess engine rated 2976 against Stockfish 19's strength-limited levels.** Its neural-network evaluation was trained in PyTorch on 120M self-play positions. [Play it on Lichess](https://lichess.org/@/prospedplayer).<br clear="right">

**[bytepair](https://github.com/ethanstoner/bytepair)** · Rust, Python, AI-assisted

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/projects/bytepair-dark.webp"><img align="right" width="320" src="assets/projects/bytepair-light.webp" alt="Encoding speed: bytepair 32 to 45 MB/s, tiktoken 20.5, Hugging Face tokenizers 2 to 3"></picture>

**GPT-4's tokenizer, 1.6–2.2x faster than tiktoken** with identical output over 7.46M tokens. It also trains a vocabulary 3.2–4.9x faster than Hugging Face.<br clear="right">

## Education

**Cal State San Marcos**, B.S. Computer Science · Fall 2026 – 2030 (expected)<br>
**Anthropic**, 24 Claude Academy badges, including Claude API, Bedrock, MCP and Claude Code · 2026 ([verify](https://ethanstoner.dev/certifications))
