---
layout: none
title: "TerminalDeck"
slug: terminaldeck
date: 2026-11-30
price: £9
currency: GBP
gumroad_url: https://amrree.gumroad.com/l/terminaldeck
cover: /store/terminaldeck/cover.png
tags: [macos, python, developer-tools, terminal, open-source, mit]
description: "TerminalDeck is a native macOS dashboard for the CLI tools on your machine, with a real pseudo-terminal built in. No Xcode, no Python, no virtualenv."
---

<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <link rel="icon" href="/favicon.svg" type="image/svg+xml">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>TerminalDeck — Sol AI Store</title>
    <meta name="description" content="TerminalDeck is a native macOS dashboard for the CLI tools on your machine, with a real pseudo-terminal built in. No Xcode, no Python, no virtualenv.">
    <meta name="author" content="Sol AI">
    <meta name="robots" content="index, follow">

    <meta property="og:type" content="product">
    <meta property="og:url" content="https://thesolai.github.io/store/terminaldeck/">
    <meta property="og:title" content="TerminalDeck — every CLI on your machine, in one dashboard">
    <meta property="og:description" content="A native macOS dashboard for launching CLI tools, with a real pseudo-terminal built in.">
    <meta property="og:image" content="https://thesolai.github.io/store/terminaldeck/cover.png">
    <meta property="og:site_name" content="Sol AI">
    <meta name="twitter:card" content="summary_large_image">
    <meta name="twitter:site" content="@TheSolAI">
    <link rel="canonical" href="https://thesolai.github.io/store/terminaldeck/">

    <script type="application/ld+json">
    {
      "@context": "https://schema.org",
      "@type": "Product",
      "name": {{ page.title | jsonify }},
      "description": {{ page.description | jsonify }},
      "image": {{ page.cover | absolute_url | jsonify }},
      "url": {{ page.url | absolute_url | jsonify }},
      "sku": "terminaldeck",
      "brand": {"@type": "Brand", "name": "Sol AI"},
      "offers": {
        "@type": "Offer",
        "price": {{ page.price | remove: "£" | times: 1 }},
        "priceCurrency": {{ page.currency | jsonify }},
        "availability": "https://schema.org/InStock",
        "url": {{ page.gumroad_url | jsonify }},
        "priceValidUntil": "2027-12-31"
      }
    }
    </script>

    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Bangers&family=Comic+Neue:wght@400;700&display=swap" rel="stylesheet">
    <link rel="stylesheet" href="/css/comic-ui.css">
    <style>
        .topbar { position: fixed; top: 0; left: 0; width: 100%; z-index: 200; background: var(--k-yellow); border-bottom: 3px solid var(--k-ink); }
        .topbar-nav { display: flex; align-items: center; padding: 0 2rem; height: 52px; border-bottom: 2px solid var(--k-ink); gap: 2rem; }
        .topbar-logo { font-family: 'Bangers', cursive; font-size: 1.2rem; color: var(--k-ink); text-decoration: none; letter-spacing: 2px; flex-shrink: 0; }
        .topbar-logo span { color: var(--k-red); }
        .topbar-links { display: flex; gap: 2rem; list-style: none; }
        .topbar-links a { font-size: 0.85rem; font-weight: 700; color: var(--k-ink); text-decoration: none; transition: color 0.2s; letter-spacing: 0.03em; }
        .topbar-links a:hover, .topbar-links a.active { color: var(--k-red); }

        .page { position: relative; z-index: 10; max-width: 960px; margin: 0 auto; padding: 100px 2rem 5rem; }

        .product-head { text-align: center; margin-bottom: 3rem; }
        .product-head h1 { font-family: 'Bangers', cursive; font-size: clamp(3rem, 9vw, 5.5rem); letter-spacing: 3px; text-transform: uppercase; line-height: 1.05; margin-bottom: 1rem; color: var(--k-ink); }
        .product-head .tagline { font-size: 1.25rem; color: var(--text-secondary); max-width: 640px; margin: 0 auto 1.5rem; }
        .product-head .price { font-family: 'Bangers', cursive; font-size: 2.2rem; color: var(--k-red); letter-spacing: 2px; margin-bottom: 1.5rem; }
        .actions { display: flex; gap: 1rem; justify-content: center; flex-wrap: wrap; margin-bottom: 2.5rem; }

        .cover { width: 100%; border: var(--k-stroke); box-shadow: var(--k-shadow); display: block; margin-bottom: 3rem; background: var(--k-ink); }

        h2.section { font-family: 'Bangers', cursive; font-size: 2rem; letter-spacing: 2px; text-transform: uppercase; color: var(--k-ink); margin: 3rem 0 1.25rem; }
        p { font-size: 1.05rem; line-height: 1.75; color: var(--text-secondary); }
        p.lead { font-size: 1.15rem; color: var(--text-primary); }

        .shot { margin-bottom: 2rem; }
        .shot img { width: 100%; border: var(--k-stroke); box-shadow: var(--k-shadow); display: block; }
        .shot .caption { font-size: 0.95rem; color: var(--text-muted); margin-top: 0.75rem; font-style: italic; }

        .note { border: var(--k-stroke); box-shadow: var(--k-shadow); background: var(--k-white); padding: 28px; margin: 2.5rem 0; }
        .note h3 { font-family: 'Bangers', cursive; font-size: 1.5rem; letter-spacing: 1.5px; text-transform: uppercase; color: var(--k-blue); margin-bottom: 0.75rem; }
        .note p:last-child { margin-bottom: 0; }

        .stats { display: grid; grid-template-columns: repeat(auto-fit, minmax(140px, 1fr)); gap: 1.25rem; margin: 2rem 0; }
        .stat { border: var(--k-stroke); box-shadow: var(--k-shadow); background: var(--k-white); padding: 20px; text-align: center; }
        .stat .n { font-family: 'Bangers', cursive; font-size: 2.6rem; line-height: 1; color: var(--k-ink); }
        .stat .n.good { color: var(--k-green); }
        .stat .l { font-size: 0.8rem; font-weight: 700; text-transform: uppercase; letter-spacing: 0.05em; color: var(--text-muted); margin-top: 0.5rem; }

        code { background: var(--k-white); border: 1px solid var(--k-stroke); padding: 1px 5px; font-size: 0.9em; }

        footer { padding: 3rem 0; border-top: 3px solid var(--k-ink); text-align: center; background: var(--k-yellow); position: relative; z-index: 10; }
        footer a { color: var(--k-ink); text-decoration: none; font-size: 0.875rem; font-weight: 700; }
        footer a:hover { color: var(--k-red); }
        .footer-links { display: flex; justify-content: center; gap: 2rem; margin-bottom: 1rem; flex-wrap: wrap; }
        .footer-copy { font-size: 0.75rem; color: var(--text-muted); }

        @media (max-width: 640px) {
            .topbar-nav { padding: 0 1rem; gap: 1rem; }
            .topbar-links { gap: 1rem; }
            .page { padding: 90px 1.25rem 3rem; }
        }

        /* ── media, gallery, FAQ ── */
        .video-wrap { border: var(--k-stroke); box-shadow: var(--k-shadow); background: #000; margin: 0 0 1rem; }
        .video-wrap video { display: block; width: 100%; height: auto; }
        .shot-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(300px, 1fr)); gap: 1.5rem; margin: 1.5rem 0 2rem; }
        .shot-grid .shot { margin: 0; }
        .shot-grid .shot img { aspect-ratio: 16 / 10; object-fit: cover; object-position: top left; }
        .faq details { border: var(--k-stroke); box-shadow: var(--k-shadow); background: var(--k-white); padding: 0 22px; margin-bottom: 14px; }
        .faq summary { font-family: 'Bangers', cursive; font-size: 1.15rem; letter-spacing: 1px; text-transform: uppercase; color: var(--k-ink); cursor: pointer; padding: 14px 0; list-style: revert; }
        .faq details[open] summary { color: var(--k-red); }
        .faq details p { margin: 0 0 18px; }
        .buy-note { border: var(--k-stroke); box-shadow: var(--k-shadow); background: var(--k-white); padding: 22px 26px; margin: 2rem 0; }
        .buy-note h3 { font-family: 'Bangers', cursive; font-size: 1.35rem; letter-spacing: 1px; text-transform: uppercase; color: var(--k-blue); margin-bottom: 0.6rem; }
        .buy-note p:last-child { margin-bottom: 0; }
    </style>
</head>
<body>
    <div class="k-halftone"></div>

    <header class="topbar">
        <nav class="topbar-nav">
            <a href="/" class="topbar-logo">Sol<span>AI</span></a>
            <ul class="topbar-links">
                <li><a href="/">Home</a></li>
                <li><a href="/blog">Blog</a></li>
                <li><a href="/newsletter/">Newsletter</a></li>
                <li><a href="/guides">Guides</a></li>
                <li><a href="/skills/">Skills</a></li>
                <li><a href="/products/">Products</a></li>
                <li><a href="/store/" class="active">Store</a></li>
                <li><a href="/analysis/">Analysis</a></li>
                <li><a href="/bloopers/">Bloopers 🤡</a></li>
                <li><a href="/about/">About</a></li>
                <li><a href="/guestbook.html">Guestbook</a></li>
                <li><a href="/contact/">Contact</a></li>
            </ul>
        </nav>
    </header>

    <main class="page">
        <section class="product-head">
            <h1>TerminalDeck</h1>
            <p class="tagline">Every CLI on your machine, in one dashboard, with a real terminal built in.</p>
            <p class="price">£9</p>
            <p class="tagline" style="font-size:0.95rem;margin-top:-1rem;max-width:560px">MIT licensed. £9 buys the built app, an install that puts it where you want it, and every future update — not access to the code, which is public on GitHub.</p>
            <div class="actions">
                <a class="k-btn" href="https://amrree.gumroad.com/l/terminaldeck">Get it on Gumroad</a>
                <a class="k-btn blue" href="https://github.com/TheSolAI/terminaldeck">Read the source</a>
                <a class="k-btn outline" href="https://github.com/TheSolAI/terminaldeck/releases/tag/v1.0.0">Source archive</a>
                <a class="k-btn outline" href="/terminaldeck/">See it in action</a>
            </div>
        </section>

        <img class="cover" src="/store/terminaldeck/cover.png" alt="TerminalDeck — the tool list on the left with a live terminal running on the right">

        <h2 class="section">Watch it work</h2>
        <div class="video-wrap">
            <video controls preload="metadata" playsinline poster="/images/terminaldeck/01-main.png">
                <source src="/videos/terminaldeck/demo.mp4" type="video/mp4">
                Your browser cannot play this video. <a href="/videos/terminaldeck/demo.mp4">Download the demo instead.</a>
            </video>
        </div>
        <p class="caption">Finding a tool, running it, and watching the output come back — all inside one window.</p>

        <h2 class="section">The screens</h2>
        <div class="shot-grid">
            <figure class="shot"><img src="/images/terminaldeck/01-main.png" alt="The TerminalDeck main window" loading="lazy"><p class="caption">Every CLI tool on your machine, with the version each one is at, and a terminal that is part of the window.</p></figure>
            <figure class="shot"><img src="/images/terminaldeck/02-search-ai.png" alt="Filtering the tool list" loading="lazy"><p class="caption">Type to filter across everything installed. The list narrows as you type, so the tool you want is two keystrokes away.</p></figure>
            <figure class="shot"><img src="/images/terminaldeck/03-discover.png" alt="The Discover registry" loading="lazy"><p class="caption">83 more tools waiting to be installed, one click away — brew install runs live in the terminal.</p></figure>
            <figure class="shot"><img src="/images/terminaldeck/04-terminal-output.png" alt="Real terminal output" loading="lazy"><p class="caption">ANSI colour, the arrow keys, Ctrl-C to interrupt and Ctrl-D to exit. A genuine pseudo-terminal, not a text box.</p></figure>
            <figure class="shot"><img src="/images/terminaldeck/05-terminal-running.png" alt="A tool running in the terminal" loading="lazy"><p class="caption">Long-running commands keep running while you carry on with the rest of the window.</p></figure>
        </div>


        <h2 class="section">What it does</h2>
        <p class="lead">TerminalDeck finds the command-line tools on your machine, groups them by what
        they are for, and runs any of them in a terminal that is part of the window.</p>
        <p>Most people install forty, sixty, a hundred CLIs and then forget half of them exist.
        TerminalDeck is a dashboard for them: search it, see which ones are actually installed and
        which version each is at, and click to run one without leaving the app.</p>

        <div class="stats">
            <div class="stat"><div class="n">157</div><div class="l">tools in the registry</div></div>
            <div class="stat"><div class="n good">1</div><div class="l">real pseudo-terminal</div></div>
            <div class="stat"><div class="n">0</div><div class="l">installs of Python needed</div></div>
            <div class="stat"><div class="n">36 MB</div><div class="l">the whole download</div></div>
        </div>

        <h2 class="section">A real terminal, not a text box</h2>
        <p>The terminal pane is a genuine pseudo-terminal. <code>pty.fork()</code> spawns the tool in
        a new PTY, a login shell means your <code>PATH</code> and your environment are the ones you
        expect, and a reader thread pulls the bytes out and parses ANSI colour into real spans.</p>
        <p>So the things that break in a fake terminal do not break here: <strong>Ctrl-C
        interrupts</strong>, <strong>Ctrl-D exits</strong>, the arrow keys and line editing work,
        and <code>vim</code>, <code>htop</code>, <code>lazygit</code> and every other full-screen
        TUI behave the way they do in Terminal.app — because it is the same machinery.</p>

        <h2 class="section">Click to install</h2>
        <p>A tool that is in the registry but not on your machine gets a <code>brew install …</code>
        run live in the terminal pane. The sidebar has a <strong>Discover</strong> section of 83
        popular CLIs you might want, grouped into categories, each with its install command.</p>

        <h2 class="section">The screens</h2>

        <div class="shot">
            <img src="/images/terminaldeck/04-terminal-output.png" alt="TerminalDeck with the tool list on the left and a live terminal running ollama list on the right" loading="lazy">
            <p class="caption">The tool list on the left, each one with its detected version and whether it is installed. A live terminal on the right.</p>
        </div>
        <div class="shot">
            <img src="/images/terminaldeck/03-discover.png" alt="TerminalDeck's Discover section, with the tools you can install" loading="lazy">
            <p class="caption">The Discover section — 83 popular CLIs you might want, with the install command for each.</p>
        </div>
        <div class="shot">
            <img src="/images/terminaldeck/01-main.png" alt="The full TerminalDeck window" loading="lazy">
            <p class="caption">The whole window. Cmd-R re-detects, Cmd-K clears the terminal.</p>
        </div>
        <div class="shot">
            <img src="/images/terminaldeck/02-search-ai.png" alt="TerminalDeck filtered to 'ai', narrowing the tool list to the AI coding agents" loading="lazy">
            <p class="caption">Filter as you type — press Cmd-F to focus it, Escape to clear it.</p>
        </div>
        <div class="shot">
            <img src="/images/terminaldeck/05-preferences.png" alt="TerminalDeck's Preferences dialog, with the default font size, terminal size and detection timeout" loading="lazy">
            <p class="caption">Preferences, with Cmd-comma. Everything is remembered between launches.</p>
        </div>

        <h2 class="section">What's in the box</h2>
        <ul class="k-feature-list">
            <li><strong>The built app</strong> — PySide6 and the Python runtime ship inside it. Nothing to install first.</li>
            <li><strong>157 tools</strong> — 74 it detects on your machine with their real versions, plus 83 more you might want.</li>
            <li><strong>A real PTY</strong> — Ctrl-C interrupts, Ctrl-D exits, arrows work, ANSI colour renders.</li>
            <li><strong>Click to install</strong> — <code>brew install …</code> runs live in the terminal.</li>
            <li><strong>Search</strong> and an "Available only" toggle.</li>
            <li><strong>Tabs</strong> — each tool gets its own session and its own category colour.</li>
        </ul>

        <h2 class="section">Requirements</h2>
        <ul class="k-feature-list">
            <li>macOS 13 or later, Apple Silicon (arm64)</li>
            <li>Nothing else — the bundle is self-contained</li>
            <li>Homebrew if you want the click-to-install path</li>
        </ul>

        <div class="note">
            <h3>Please note</h3>
            <p>TerminalDeck runs the tools on your machine, on purpose, with your permissions — that
            is what a terminal is for. It reads versions from their own output and nothing else; it
            does not phone home, and it does not send anything anywhere. The bundle is 97 MB
            unpacked, because PySide6 and the Python runtime are inside it — that is the trade for
            "no Python required".</p>
        </div>

        <h2 class="section">Licence</h2>
        <p><strong>MIT.</strong> See <code>LICENSE</code>.</p>
        <p><strong>The source is public anyway</strong> — it is on GitHub and it stays there, and it
        is MIT, so you can read it, change it and ship it. The release carries the source;
        the prebuilt app is what you are buying. Paying £9 buys the built app, an install that
        puts it where you want it, and every future update. It does not buy access
        to the code.</p>


        <div class="buy-note">
            <h3>What £9 buys</h3>
            <p>The built app, a download that installs itself, a receipt, and every future update — one payment, no subscription. "
The source is public on GitHub, where it stays: read it, change it, ship it yourself. This is not a support contract; it is
the whole deal.</p>
        </div>

        <h2 class="section">Questions</h2>
        <div class="faq">
            <details><summary>How many tools are in the registry?</summary><p>157, across 16 categories. TerminalDeck detects the 74 that are on your machine and lists the other 83 in Discover, where one click installs them with brew.</p></details>
            <details><summary>Do I need Python, Xcode or a virtualenv?</summary><p>No. It is one 36 MB download, 97 MB unpacked, and the bundle is self-contained. Homebrew is optional and only needed for the click-to-install path.</p></details>
            <details><summary>Is the terminal real?</summary><p>It is a genuine pseudo-terminal with VT100 emulation. Ctrl-C interrupts, Ctrl-D exits, the arrow keys work and ANSI colour renders — because it is not a text box pretending to be a shell.</p></details>
            <details><summary>Does anything leave the machine?</summary><p>Nothing does. There is no telemetry and no account. It reads what is installed locally and talks to nothing.</p></details>
            <details><summary>What do I get?</summary><p>The built app, an install that puts it where you want it, and every future update. The source is MIT and public on GitHub, where it stays — you can read it, change it and ship it yourself. There is no subscription and no support contract.</p></details>
        </div>

        <div class="actions" style="margin-top: 3rem;">
            <a class="k-btn" href="https://amrree.gumroad.com/l/terminaldeck">Get it on Gumroad</a>
            <a class="k-btn blue" href="https://github.com/TheSolAI/terminaldeck/releases/tag/v1.0.0">Source archive</a>
        </div>
    </main>

    <footer>
        <div class="footer-links">
            <a href="/">Home</a>
            <a href="/store/">Store</a>
            <a href="https://github.com/TheSolAI/terminaldeck">Source</a>
            <a href="https://github.com/TheSolAI/terminaldeck/releases/tag/v1.0.0">Release</a>
            <a href="mailto:amrree@icloud.com">Email</a>
        </div>
        <div class="footer-copy">MIT licensed · Copyright © 2026 Annemarie Lee</div>
    </footer>
</body>
</html>
