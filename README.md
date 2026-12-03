<img src="assets/header.svg" width="100%" alt="Hi, I'm Tùng, systems engineer">

I build high-performance, carefully crafted low-level software, from filesystems and devtools to agent harnesses for the AI age.

## What I'm building

### [Umbr](https://github.com/tung1883/umbr): orchestrate your AI agents, and prove your design holds
Running one agent is easy. Running many without losing grip on your system is the hard part. Umbr coordinates your agents, shows your architecture through specs and diagrams, and brings model checking with Quint into the loop.

### [Plain](https://github.com/tung1883/plain): a minimal phone that works
I wanted a phone that stopped stealing my attention, so I stripped it down. Then I asked: why not make it useful? Today it supports my development work, with a shell into my computer, a view of its screen and processes, a code sandbox, notes and search.

### Totality: every disk and cloud, in one fast home
A high-performance file manager written in Rust, with its own filesystem engines for APFS, FAT, exFAT and NTFS. *Going public soon.*

### More
| Project | What it does |
|---|---|
| [Stegosaur](https://github.com/tung1883/stegosaur) | Hide encrypted files inside images, audio and text |
| [Lüdd](https://github.com/tung1883/luedd) | A download manager with a desktop app, CLI and browser extension |
| [tdocs](https://github.com/tung1883/tdocs) | Man-style documentation for languages and tools, in your terminal |

## How I build

I started out wanting software to simply work. The more I built, the more I noticed that the programs I admired shared something: they felt obvious. They started fast, did what they said and didn't lose your work. Getting there was anything but obvious. It meant cutting features I liked, rereading code I thought was finished and measuring things I had only assumed. Along the way I found good teachers in the Unix tradition and in engineers like Linus Torvalds and Mitchell Hashimoto.

This is what I've come to believe.

**Simplicity is hard-won.** Complexity arrives quietly, one reasonable shortcut at a time. I fight it with small interfaces that hide real work, parts that each do one job well, and a willingness to delete. If I can't explain a design plainly, I don't understand it yet.

**Performance means staying true to the hardware.** Caches, memory, disks and syscalls behave the way they behave, whatever the abstraction promises. I design with the machine instead of against it, and I let benchmarks settle the argument: measure, find the real bottleneck, change one thing, measure again.

**Trust is earned through failure.** Disks fill up, power cuts out, input arrives broken. I treat these as ordinary events. The paths where someone could lose data get the hardest tests, and when I can't do something safely, the software should say so and stop.

**Craft lives in the details.** Naming, error messages, startup time, the small friction nobody reports. Good taste comes from reading, rewriting and caring about the part few people will ever see.

**Simple enough to understand. Fast enough to disappear. Tested enough to trust.**

## Activity
<img src="assets/numbers.svg" width="100%" alt="Contributions, active days, longest streak and merged pull requests">
<img src="assets/monthly.svg" width="100%" alt="Contributions by month">

## Tools
<img src="https://skillicons.dev/icons?i=rust,kotlin,zig,go,ts,python,c,postgres,nix,androidstudio,apple,linux,git" alt="Rust, Kotlin, Zig, Go, TypeScript, Python, C, PostgreSQL, NixOS, Android Studio, iOS, Linux, Git" />

## Get involved
Try a project, report a bug or send a pull request. I'm glad to help you get started.

Writing: [tung1883.github.io/blog](https://tung1883.github.io/blog)

## Support my work
My open-source software is free. If it helps you, you can support it on [Ko-fi](https://ko-fi.com/tung1883), [Buy Me a Coffee](https://buymeacoffee.com/tung1883) or [Patreon](https://patreon.com/tung1883). Supporters in Vietnam can [use VietQR](DONATE.md#for-supporters-in-vietnam).
