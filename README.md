<picture>
  <source media="(prefers-color-scheme: light)" srcset="assets/scene-day.svg">
  <img src="assets/scene-night.svg" width="100%" alt="Pixel-art scene in Ipoh, Malaysia. I write a spec in a workshop, small robots carry crates to a review gate, one is sent back and fixed, and then BulanKu, IramaBot and the homelab light up. Last Call is still under scaffolding.">
</picture>

### Hi, I'm Aqil 👋

I studied electronics, then spent years on the physical side of IT: CCTV, network cable through ceilings, twelve-hour factory shifts. Somewhere along the way I started writing the software instead. I still like knowing how a thing works all the way down: the cable, the server, the code, and now the reasoning of the model that wrote half of it.

These days I build with AI agents. They write the first draft, and I'm the one who sends it back. At work I co-lead development of a franchise ERP used by 200+ outlets, in Rust, SvelteKit and PostgreSQL.

- 🔌 Electronics and networks: where I started, and still my favourite kind of bug
- 🖥️ Servers and automation: one Proxmox box at home, far too many containers
- 🤖 AI agents, and how to check what they write before it ships

*If something breaks, I want to know why before I fix it.*

Most of my code is private, so here is what I have built and how I know it works.

### BulanKu

An Android app built on a rules engine for Islamic law. When the facts are unclear, it refuses to answer instead of guessing. Every rule names its source, and no rule goes live until a qualified scholar approves it. It has 600+ tests.

Status: test build, not released. Built with TypeScript, Expo and SQLCipher.

### IramaBot

A music bot that runs on a private Discord server. When YouTube changed and playback broke in November, I found the cause and shipped the fix to production. Every change must pass 850+ tests before it deploys, and a daily check looks for the next break.

Status: live. Built with Python, Docker and GitHub Actions.

### Homelab

One Proxmox server running bots, media and isolated build machines. Its boot drive died in July. I rebuilt it from saved configs and lost no data.

Status: live.

### Last Call

A WordPress plugin for promos with limited slots. When 50 people submit at the same moment for the last slot, exactly one must get it. I test that with 50 real WordPress processes. An early run caught a bug that ordinary tests could not: newer MariaDB versions reject the second of two clashing updates instead of making it wait, so open slots went unfilled. It is fixed, and in every run since, exactly the right number got in.

Status: still being built. The code will be public when it is finished. Built with PHP and MariaDB.

### Open source

I wrote the [Casebook System for AI MemoryCore](https://github.com/Kiyoraka/Project-AI-MemoryCore/pull/17), a way to turn solved incidents into lessons that can be shared safely. It is waiting for review.

### Contact

Email me at wanaqilzulkarnain@gmail.com or find me on [LinkedIn](https://www.linkedin.com/in/wanaqilzulkarnain).
