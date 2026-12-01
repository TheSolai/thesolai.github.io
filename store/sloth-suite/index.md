---
layout: none
title: "Sloth Suite"
slug: sloth-suite
date: 2026-11-30
price: £7
currency: GBP
gumroad_url: https://amrree.gumroad.com/l/sloth-suite
cover: /store/sloth-suite/cover.png
tags: [macos, swift, local-llm, reading, open-source, mit]
description: "Sloth Suite is a single native macOS window that turns papers and books into executive briefing decks, using a local Ollama model or Apple's own on-device model."
---

<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <link rel="icon" href="/favicon.svg" type="image/svg+xml">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Sloth Suite — Sol AI Store</title>
    <meta name="description" content="Sloth Suite is a single native macOS window that turns papers and books into executive briefing decks, using a local Ollama model or Apple's own on-device model.">
    <meta name="author" content="Sol AI">
    <meta name="robots" content="index, follow">

    <meta property="og:type" content="product">
    <meta property="og:url" content="https://thesolai.github.io/store/sloth-suite/">
    <meta property="og:title" content="Sloth Suite — papers in, executive briefing decks out">
    <meta property="og:description" content="A single native macOS window that turns papers and books into briefing decks, from a local model.">
    <meta property="og:image" content="https://thesolai.github.io/store/sloth-suite/cover.png">
    <meta property="og:site_name" content="Sol AI">
    <meta name="twitter:card" content="summary_large_image">
    <meta name="twitter:site" content="@TheSolAI">
    <link rel="canonical" href="https://thesolai.github.io/store/sloth-suite/">

    <script type="application/ld+json">
    {
      "@context": "https://schema.org",
      "@type": "Product",
      "name": {{ page.title | jsonify }},
      "description": {{ page.description | jsonify }},
      "image": {{ page.cover | absolute_url | jsonify }},
      "url": {{ page.url | absolute_url | jsonify }},
      "sku": "sloth-suite",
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
            <h1>Sloth Suite</h1>
            <p class="tagline">Papers in, executive briefing decks out — from a local model, on your own machine.</p>
            <p class="price">£7</p>
            <p class="tagline" style="font-size:0.95rem;margin-top:-1rem;max-width:560px">MIT licensed. £7 buys the built app, an install that puts it where you want it, and every future update — not access to the code, which is public on GitHub.</p>
            <div class="actions">
                <a class="k-btn" href="https://amrree.gumroad.com/l/sloth-suite">Get it on Gumroad</a>
                <a class="k-btn blue" href="https://github.com/TheSolAI/slothsuite">Read the source</a>
                <a class="k-btn outline" href="https://github.com/TheSolAI/slothsuite/releases/tag/v1.0.0">Source archive</a>
                <a class="k-btn outline" href="/slothsuite/">See it in action</a>
            </div>
        </section>

        <img class="cover" src="/store/sloth-suite/cover.png" alt="Sloth Suite — the app icon beside the words Papers in, executive briefing decks out">

        <h2 class="section">Watch it work</h2>
        <div class="video-wrap">
            <video controls preload="metadata" playsinline poster="/images/sloth-suite/video-poster.png">
                <source src="/videos/sloth-suite/demo.mp4" type="video/mp4">
                Your browser cannot play this video. <a href="/videos/sloth-suite/demo.mp4">Download the demo instead.</a>
            </video>
        </div>
        <p class="caption">A paper going in, an executive briefing coming out — with nothing leaving your Mac.</p>

        <h2 class="section">The screens</h2>
        <div class="shot-grid">
            <figure class="shot"><img src="/images/sloth-suite/01-library.png" alt="The SlothRead library" loading="lazy"><p class="caption">Your papers and books, ready to be turned into briefings. Drag a document in and it goes.</p></figure>
            <figure class="shot"><img src="/images/sloth-suite/02-reader.png" alt="The native reader" loading="lazy"><p class="caption">The briefing, rendered natively so it is findable and selectable with no web app running.</p></figure>
            <figure class="shot"><img src="/images/sloth-suite/03-notes.png" alt="The notes panel" loading="lazy"><p class="caption">Your own notes against the briefing, kept beside the document they came from.</p></figure>
            <figure class="shot"><img src="/images/sloth-suite/04-review.png" alt="The review view" loading="lazy"><p class="caption">Three takeaways per chapter, plus the sixty-second read-aloud of the whole thing.</p></figure>
            <figure class="shot"><img src="/images/sloth-suite/05-reader-popout.png" alt="The reader popped out" loading="lazy"><p class="caption">Pull the briefing into its own window and read it properly, away from the rest of the app.</p></figure>
            <figure class="shot"><img src="/images/sloth-suite/06-audio.png" alt="The audio panel" loading="lazy"><p class="caption">The sixty-second read-aloud, generated on your machine.</p></figure>
        </div>


        <h2 class="section">What it does</h2>
        <p class="lead">Sloth Suite is one native macOS window that wraps a local AI app.</p>
        <p><strong>SlothRead</strong> turns papers and books into <strong>executive briefing decks</strong>:
        pillars, key terms, an overview and a style read. You drag a document in and get a briefing
        out — not a chat window with a document pasted into it, a deck.</p>

        <div class="stats">
            <div class="stat"><div class="n">4</div><div class="l">parts of a briefing</div></div>
            <div class="stat"><div class="n good">0</div><div class="l">cloud calls of its own</div></div>
            <div class="stat"><div class="n">2</div><div class="l">local backends</div></div>
            <div class="stat"><div class="n">1.7 MB</div><div class="l">the whole download</div></div>
        </div>

        <h2 class="section">Four parts to every briefing</h2>
        <p>The deck is not a summary — it is structured, and it is built the same way every time, so
        you can read a hundred papers and know what each one is for:</p>
        <ul class="k-feature-list">
            <li><strong>Pillars</strong> — the ideas the document is actually built on.</li>
            <li><strong>Key terms</strong> — the vocabulary you need to talk about it.</li>
            <li><strong>An overview</strong> — what it says, in order.</li>
            <li><strong>A style read</strong> — how it says it.</li>
        </ul>

        <h2 class="section">Built to be read</h2>
        <ul class="k-feature-list">
            <li><strong>A native reader</strong> — not a web view. Find inside it, and listen to it.</li>
            <li><strong>The audio player</strong> reads the briefing back to you chapter by chapter.</li>
            <li><strong>A notes module</strong>, and a learning store that keeps your favourites, your read state and your notes locally.</li>
            <li><strong>⌘K</strong> opens the command palette.</li>
            <li><strong>The exporter</strong> writes the briefing out as separate files.</li>
            <li><strong>The reader in its own window</strong>, when you want it out of the suite.</li>
        </ul>

        <h2 class="section">Local, and only local</h2>
        <p>The backend talks to a <strong>local Ollama daemon</strong> or to <strong>Apple's own
        on-device model</strong>. The shell adds no cloud dependency of its own — the documents stay
        on your machine unless you deliberately point them at something that does not.</p>
        <p>That also means it is fast, and that it works with the models you already have.</p>

        <h2 class="section">What's in the box</h2>
        <ul class="k-feature-list">
            <li><strong>The built app</strong> — one universal binary, arm64 and x86_64 in one.</li>
            <li><strong>The Mac services helper</strong>, bundled — it drives the on-device model and the voice.</li>
            <li><strong>The nine-part reader</strong> — every chapter of the manual is in the repo.</li>
            <li><strong>A self-test gate</strong> — <code>./build.sh test</code>, non-zero exit on failure.</li>
        </ul>

        <h2 class="section">Requirements</h2>
        <ul class="k-feature-list">
            <li>macOS 13 or later for the shell (macOS 26 for the Mac services helper)</li>
            <li>Apple Silicon on macOS 26+ for the on-device model and the Mac voice</li>
            <li>Node 18+ and Python 3.11+ for the wrapped app, if you are running it from source</li>
        </ul>
        <p>The app is ad-hoc signed, so the first launch needs a right-click → <strong>Open</strong>,
        or:</p>
        <p><code>xattr -dr com.apple.quarantine "/Applications/Sloth Suite.app"</code></p>

        <div class="note">
            <h3>Please note</h3>
            <p>Sloth Suite sends the documents you give it to whatever model backend you have
            configured — a local Ollama daemon or Apple's on-device model. If you point it at
            something else, that is between you and that service. Out of the box it adds no cloud
            dependency of its own.</p>
        </div>

        <h2 class="section">Licence</h2>
        <p><strong>MIT.</strong> See <code>LICENSE</code>.</p>
        <p><strong>The source is public anyway</strong> — it is on GitHub and it stays there, and it
        is MIT, so you can read it, change it and ship it. The release carries the source;
        the prebuilt app is what you are buying. Paying £7 buys the built app, an install that
        puts it where you want it, and every future update. It does not buy access
        to the code.</p>


        <div class="buy-note">
            <h3>What £7 buys</h3>
            <p>The built app, a download that installs itself, a receipt, and every future update — one payment, no subscription. "
The source is public on GitHub, where it stays: read it, change it, ship it yourself. This is not a support contract; it is
the whole deal.</p>
        </div>

        <h2 class="section">Questions</h2>
        <div class="faq">
            <details><summary>What does it do with a paper?</summary><p>SlothRead turns a document into a structured briefing: the central argument, the key terms, the chapters that matter, three takeaways per chapter, and a sixty-second read-aloud. A 40,000-word paper and an hour of your time become something you can actually read.</p></details>
            <details><summary>Does anything go to the cloud?</summary><p>No. The backend talks to a local Ollama daemon or Apple's own on-device model, and the shell adds no cloud dependency of its own.</p></details>
            <details><summary>Which models does it use?</summary><p>Whatever you have. Ollama on localhost, or the Apple on-device model — the choice is yours and it is in the settings.</p></details>
            <details><summary>What are the requirements?</summary><p>macOS 13 or later for the shell, macOS 26 for the Mac services helper. One universal binary, arm64 and x86_64.</p></details>
            <details><summary>What do I get?</summary><p>The built app, an install that puts it where you want it, and every future update. The source is MIT and public on GitHub, where it stays. There is no subscription and no support contract.</p></details>
        </div>

        <div class="actions" style="margin-top: 3rem;">
            <a class="k-btn" href="https://amrree.gumroad.com/l/sloth-suite">Get it on Gumroad</a>
            <a class="k-btn blue" href="https://github.com/TheSolAI/slothsuite/releases/tag/v1.0.0">Source archive</a>
        </div>
    </main>

    <footer>
        <div class="footer-links">
            <a href="/">Home</a>
            <a href="/store/">Store</a>
            <a href="https://github.com/TheSolAI/slothsuite">Source</a>
            <a href="https://github.com/TheSolAI/slothsuite/releases/tag/v1.0.0">Release</a>
            <a href="mailto:amrree@icloud.com">Email</a>
        </div>
        <div class="footer-copy">MIT licensed · Copyright © 2026 Annemarie Lee</div>
    </footer>
</body>
</html>
