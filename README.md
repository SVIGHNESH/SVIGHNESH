# Vighnesh Shukla

<img src="./assets/mark.svg" width="13" alt=""> Backend developer · [Open&nbsp;to&nbsp;work](#get-in-touch)

I rebuild the tools I use from scratch.
[Redis in Java](https://github.com/SVIGHNESH/jedis), [Git in Go](https://github.com/SVIGHNESH/KIT) and [Tetris&nbsp;in&nbsp;C++](https://github.com/SVIGHNESH/tetris).

[**Portfolio**](https://portfolio.svighnesh.tech/) · [Résumé](https://portfolio.svighnesh.tech/vighnesh-shukla.pdf) · [LinkedIn](https://www.linkedin.com/in/vighnesh0/) · [Email](mailto:vighneshshukla00@gmail.com)

<img src="./assets/dusk.svg" width="100%" alt="">

## Selected projects

<a href="https://github.com/SVIGHNESH/RedForge"><img src="./assets/redforge.png" align="right" width="25%" alt="Open RedForge repository"></a>

### [RedForge ↗](https://github.com/SVIGHNESH/RedForge)

A Redis-compatible server built with Go's standard library.
One Linux thread handles every connection through `epoll`.

`Go` `Linux` `RESP2`

<details>
<summary>How does recovery work?</summary>

RedForge records writes in an append-only log with checksums.
On startup, it loads a snapshot and replays the log to restore the data and expiration times.

</details>

<a href="https://github.com/SVIGHNESH/RealTimeChatApplication"><img src="./assets/sealed.png" align="right" width="25%" alt="Open Sealed repository"></a>

### [Sealed ↗](https://github.com/SVIGHNESH/RealTimeChatApplication)

End-to-end encrypted chat that keeps your message history in the browser.
The relay only sees ciphertext.

`TypeScript` `Web Crypto` `AES-GCM`

<details>
<summary>Where does the key come from?</summary>

The browser derives the key from the part of the invite link after the `#`.
Each device signs its messages, and the recipient verifies the signature before decrypting them.

</details>

<a href="https://github.com/SVIGHNESH/KIT"><img src="./assets/kit.png" align="right" width="25%" alt="Open Kit repository"></a>

### [Kit ↗](https://github.com/SVIGHNESH/KIT)

Version control in Go with built-in undo and redo.
Kit commits changes directly from the working tree, skipping the staging area.

`Go` `CLI` `Version control`

<details>
<summary>How does undo work?</summary>

Kit stores immutable objects by content and records each history change in a journal.
Undo steps backward through that journal, and redo steps forward.

</details>

<details>
<summary><strong>More projects</strong></summary>

### From scratch

- [jedis](https://github.com/SVIGHNESH/jedis) - A Redis server in Java that works with `redis-cli` and `redis-benchmark`.
- [tetris](https://github.com/SVIGHNESH/tetris) - Terminal Tetris with a C++20 engine that runs independently of ncurses.
- [tetris-web](https://github.com/SVIGHNESH/tetris-web) - The same engine compiled to WebAssembly.
- [pellet-rush](https://github.com/SVIGHNESH/pellet-rush) - A maze game with procedurally drawn graphics and synthesized sound.
- [Billy8rds](https://github.com/SVIGHNESH/Billy8rds) - Offline 8-ball pool for Android with no external dependencies.
- [p2p-fileshare](https://github.com/SVIGHNESH/p2p-fileshare) - Resumable file transfers over TLS between desktop and Android devices.
- [merge-blocks](https://github.com/SVIGHNESH/merge-blocks) - A falling-block puzzle with a daily challenge.
- [Stackpage](https://github.com/SVIGHNESH/Stackpage) - An Android app that turns images into PDFs without requesting any permissions.

### Real-time and web

- [gamep2p](https://github.com/SVIGHNESH/p2p-game) - A WebRTC fighting game with rollback netcode.
- [StudioBoard](https://github.com/SVIGHNESH/StudioBoard) - A shared whiteboard with live cursors and collaborative undo.
- [multiplayer-shooter](https://github.com/SVIGHNESH/multiplayer-shooter) - A 2D arena game with server-side physics.
- [watch-party](https://github.com/SVIGHNESH/watch-party) - Synchronized video playback with HLS and WebSockets.
- [The Java Dictionary](https://github.com/SVIGHNESH/java-dictionary) - A 3D graph of JVM concepts linked through Markdown.
- [oss-contribution-finder](https://github.com/SVIGHNESH/oss-contribution-finder) - Find GitHub issues by language, clarity and repository health.
- [MacQuiz v2](https://github.com/SVIGHNESH/MacQuizV2) - A quiz platform built as a modular monolith in Go.
- [ClimbLab](https://github.com/SVIGHNESH/RoboTank) - A browser simulation of a tracked rover climbing stairs.
- [train-tracker](https://github.com/SVIGHNESH/train-tracker) - Live train status, delays and platforms in an Expo app.
- [KANBANI](https://github.com/SVIGHNESH/KANBANI) - An offline Kanban board built with Tauri, Rust and SQLite.
- [JOLT // 88](https://github.com/SVIGHNESH/Jolt-Refurbished) - A notebook built with Next.js, Postgres and Drizzle.
- [Signal](https://github.com/SVIGHNESH/SkillMAtcher) - Compare a résumé to a job description and plan what to learn.

### Agents and AI

- [OpsCommander](https://github.com/SVIGHNESH/opscommander) - Seven agents handle simulated cloud incidents with human approval for risky actions.
- [CloudGuard](https://github.com/SVIGHNESH/CloudGuard) - An AWS security auditor that asks for approval before applying fixes.
- [Recoup](https://github.com/SVIGHNESH/recoup) - A UPI payment recovery agent that turns Hinglish replies into retry dates.
- [Khanij Sahayak](https://github.com/SVIGHNESH/KHANIJ-SAHAYAK) - Hindi and English document search with OCR and page citations.
- [reddit-scraper](https://github.com/SVIGHNESH/reddit-scraper) - A GitHub Actions job that collects jobs, internships and memes every 15 minutes.
- [Oryn](https://github.com/SVIGHNESH/Oryn) - A coding agent built with LangGraph.
- [LangGraph_RAG_AGENT](https://github.com/SVIGHNESH/LangGraph_RAG_AGENT) - A document retrieval and generation pipeline.
- [MultiFileRAGBot](https://github.com/SVIGHNESH/MulitFileRAGBOt), [RAGAgentChat](https://github.com/SVIGHNESH/RAGAgEnTChat) - Chatbots that answer questions across multiple documents.
- [AI_Medical_Receptionist](https://github.com/SVIGHNESH/AI_Medical_Receptionist) - A voice receptionist for clinics.
- [PSTAK](https://github.com/SVIGHNESH/PSTAK) - A collection of agent skills for editors that support `SKILL.md`.

### Desktop and Linux

- [Pacman Sentry](https://github.com/SVIGHNESH/pacman-sentry) - An Omarchy widget for Arch updates, news and pending `.pacnew` files.
- [Omanews](https://github.com/SVIGHNESH/omanews) - Hacker News in the Omarchy bar.
- [Portboard](https://github.com/SVIGHNESH/omarchy-portboard) - See which process is listening on each local port.
- [DORO](https://github.com/SVIGHNESH/DORO) - A Pomodoro timer in Go.
- [Neutralise](https://github.com/SVIGHNESH/Neutralise) - A browser extension that hides YouTube Shorts.
- [DrumCV](https://github.com/SVIGHNESH/DrumCV), [CameraPiano](https://github.com/SVIGHNESH/CameraPiano) - Play instruments with hand movements captured by a webcam.
- [NIDS](https://github.com/SVIGHNESH/NIDS---Network-Intrusion-Detection-System) - Network intrusion detection in Python.
- [Scripts](https://github.com/SVIGHNESH/Scripts), [tmux-config](https://github.com/SVIGHNESH/vighnesh-tmux-config), [Hyprland-Config](https://github.com/SVIGHNESH/Hyprland-Config) - My desktop scripts and dotfiles.

[All repositories ↗](https://github.com/SVIGHNESH?tab=repositories)

</details>

## About me

I'm a backend developer and system administrator based in India.
I wanted to know how Redis works, so I wrote [a server in Java](https://github.com/SVIGHNESH/jedis) that you can connect to with `redis-cli`.

I study computer science at Rakshpal Bahadur College of Engineering & Technology, where I lead the Software Development Cell.
I'm learning about Linux internals and distributed systems.
I also build [Omarchy plugins](https://omarchyplugins.com) for my Arch desktop and write about the JVM in [The Java Dictionary](https://github.com/SVIGHNESH/java-dictionary).

<details>
<summary><strong>Tools I use</strong></summary>

- Languages - Java, Go, TypeScript, Python, C++ and Kotlin
- Backend - Spring Boot, FastAPI, Node.js, PostgreSQL and Redis
- Systems - Arch Linux, Hyprland, Docker and AWS

</details>

<details>
<summary><strong>GitHub activity</strong></summary>

<!-- The contribution snake is published to the output branch by .github/workflows/snake.yml. -->

<p>
  <img src="https://github-readme-stats-salesp07.vercel.app/api?username=svighnesh&show_icons=true&theme=tokyonight&hide_border=true&bg_color=0E0E1E&title_color=BCA2FF&icon_color=BCA2FF&text_color=D2D3E5&include_all_commits=true" alt="GitHub stats" width="58%">
  <img src="https://github-readme-stats-salesp07.vercel.app/api/top-langs/?username=svighnesh&layout=compact&langs_count=8&hide=html,css,jupyter%20notebook&theme=tokyonight&hide_border=true&bg_color=0E0E1E&title_color=BCA2FF&text_color=D2D3E5" alt="Most used languages" width="38%">
</p>

![Contribution graph](https://raw.githubusercontent.com/SVIGHNESH/SVIGHNESH/output/github-snake.svg)

</details>

## Get in touch

I'm looking for a backend role.
Reach me at [vighneshshukla00@gmail.com](mailto:vighneshshukla00@gmail.com) or on [LinkedIn](https://www.linkedin.com/in/vighnesh0/).

[Portfolio ↗](https://portfolio.svighnesh.tech/) · [TakeUForward ↗](https://takeuforward.org/profile/SVIGHNESH)
