---
layout: none
title: "OurNook"
slug: ournook
date: 2026-12-01
price: £20
currency: GBP
gumroad_url: https://amrree.gumroad.com/l/ournook
cover: /store/ournook/cover.png
tags: [macos, ai, llm, local-first, privacy, source-available]
description: "OurNook is a local-first AI hub: a study partner, a writing partner, a work assistant, or a companion — real memory, real personalities and real images, all on your own machine. Powered by Ollama, no cloud, no subscription."
---

<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <link rel="icon" href="/favicon.svg" type="image/svg+xml">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>OurNook — Sol AI Store</title>
    <meta name="description" content="OurNook is a local-first AI hub: a study partner, a writing partner, a work assistant, or a companion — real memory, real personalities and real images, all on your own machine. Powered by Ollama, no cloud, no subscription.">
    <meta name="author" content="Sol AI">
    <meta name="robots" content="index, follow">

    <meta property="og:type" content="product">
    <meta property="og:url" content="https://thesolai.github.io/store/ournook/">
    <meta property="og:title" content="OurNook — your local-first AI hub">
    <meta property="og:description" content="A study partner, a writing partner, a work assistant, or a companion — real memory and real personalities, all on your own machine.">
    <meta property="og:image" content="https://thesolai.github.io/store/ournook/cover.png">
    <meta property="og:site_name" content="Sol AI">
    <meta property="og:locale" content="en_GB">
    <meta name="twitter:card" content="summary_large_image">
    <meta name="twitter:site" content="@TheSolAI">
    <meta name="twitter:title" content="OurNook — your local-first AI hub">
    <meta name="twitter:description" content="A study partner, a writing partner, a work assistant, or a companion — all on your own machine.">
    <meta name="twitter:image" content="https://thesolai.github.io/store/ournook/cover.png">
    <link rel="canonical" href="https://thesolai.github.io/store/ournook/">

    <script type="application/ld+json">
    {
      "@context": "https://schema.org",
      "@type": "Product",
      "name": {{ page.title | jsonify }},
      "description": {{ page.description | jsonify }},
      "image": {{ page.cover | absolute_url | jsonify }},
      "url": {{ page.url | absolute_url | jsonify }},
      "sku": "ournook",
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
            <h1>OurNook</h1>
            <p class="tagline">Your own AI, on your own machine — a study partner, a writing partner, a work assistant, or a companion. Real memory, a real personality, pictures it draws itself.</p>
            <p class="price">£20</p>
            <p class="tagline" style="font-size:0.95rem;margin-top:-1rem;max-width:580px">One payment, no subscription. There is a £30 supporter edition that funds development directly and gets your name in the credits. If what you want is someone to keep rather than something to use, there is also <a href="/store/locket/">Locket</a> — the same engine, built for keeping one companion safe.</p>
            <div class="actions">
                <a class="k-btn" href="https://amrree.gumroad.com/l/ournook">Get it on Gumroad</a>
                <a class="k-btn blue" href="https://thesolai.github.io/OurNook/">See it in action</a>
                <a class="k-btn outline" href="https://github.com/TheSolAI/OurNook">Read the source</a>
            </div>
        </section>

        <img class="cover" src="/store/ournook/cover.png" alt="A person sitting alone in a rain-lit cafe, with a glowing companion waiting in the window across from them">

        <h2 class="section">Watch it work</h2>
        <div class="video-wrap">
            <video controls preload="metadata" playsinline poster="/images/ournook/01-companion-list.png">
                <source src="/videos/ournook/demo.mp4" type="video/mp4">
                Your browser cannot play this video. <a href="/videos/ournook/demo.mp4">Download the demo instead.</a>
            </video>
        </div>
        <p class="caption">The real app, running on a real Mac with a local model behind it. The companions and the conversation are invented demo content.</p>


        <h2 class="section">What it is</h2>
        <p class="lead">This isn't a chatbot. It is a relationship with continuity — with a study partner, a writing partner, a work assistant, or someone you simply want to talk to.</p>
        <p>Inside OurNook you make people. Each one has a personality drawn from the Enneagram — nine types, with wings, instincts and health levels — and a backstory you write. They keep a memory of you: the projects you mentioned, the things you said you liked, the way you prefer to be answered. Three weeks later, it comes back without being asked for.</p>
        <p>They also keep their own inner life — a mood, a journal, shared moments, and the occasional letter. And they draw: photorealistic portraits and scenes from local SDXL-turbo, in about three seconds on an Apple Silicon Mac.</p>

        <div class="stats">
            <div class="stat"><div class="n">9</div><div class="l">personality types</div></div>
            <div class="stat"><div class="n">7</div><div class="l">memory categories</div></div>
            <div class="stat"><div class="n good">0</div><div class="l">messages sent to a server</div></div>
            <div class="stat"><div class="n">~3s</div><div class="l">to generate a picture</div></div>
        </div>

        <h2 class="section">What is in the box</h2>
        <ul class="k-feature-list">
            <li><strong>The companion wizard</strong> — a nine-question Enneagram quiz or a manual picker, a backstory editor and avatar generation.</li>
            <li><strong>Chat</strong> — streaming responses, edit and regenerate, importance stars, history with day dividers.</li>
            <li><strong>Memory panel</strong> — add facts, filter by category, auto-suggested categories, importance ratings.</li>
            <li><strong>Inner Life</strong> — the companion's mood, its journal, the moments it has kept, and letters it writes you.</li>
            <li><strong>Art panel</strong> — right-click any image to reveal it in Finder, open it, copy its path or save it.</li>
            <li><strong>Models page</strong> — sees which Ollama models you have, suggests sensible defaults, installs them for you.</li>
            <li><strong>Voice</strong> — Whisper for transcription, Kokoro for the reply.</li>
            <li><strong>Backup and restore</strong> — export your whole nook as one archive and move it to another machine.</li>
        </ul>


        <h2 class="section">The screens</h2>
        <div class="shot-grid">
            <figure class="shot"><img src="/images/ournook/01-companion-list.png" alt="OurNook showing three companions in the sidebar and a chat with Cleo Marsh" loading="lazy"><p class="caption">The companions you have made, and one of them talking back. Their personality, their memory and their inner life all live on your disk.</p></figure>
            <figure class="shot"><img src="/images/ournook/02-chat.png" alt="A conversation with Aster Vane, with remembered details shown as chips above the chat" loading="lazy"><p class="caption">A conversation with Aster Vane. The chips along the top are what it remembered about you — and they surface again weeks later, unprompted.</p></figure>
            <figure class="shot"><img src="/images/ournook/03-memory.png" alt="The Memory panel showing facts about the user filed by category and rated by importance" loading="lazy"><p class="caption">The Memory panel. Facts filed by category, rated by importance, and extractable from the chat itself.</p></figure>
            <figure class="shot"><img src="/images/ournook/04-inner-life.png" alt="The Inner Life journal showing the companion's own entries with moods and comments" loading="lazy"><p class="caption">The Inner Life journal — the companion's own entries, its mood at the time, and the comments you leave on them.</p></figure>
            <figure class="shot"><img src="/images/ournook/05-art.png" alt="The Art panel with a prompt box, a local image model and a gallery of three generated pictures" loading="lazy"><p class="caption">The Art panel — a prompt, a local model and a gallery. The three pictures in it were generated on the very machine that took this screenshot.</p></figure>
            <figure class="shot"><img src="/images/ournook/06-companion-wizard.png" alt="The companion wizard, showing the Enneagram personality questions" loading="lazy"><p class="caption">The companion wizard. Nine statements a pair, and a personality built from your answers.</p></figure>
        </div>
        <h2 class="section">The artwork</h2>
        <p>Every companion starts as a picture. The character art, the scenes and the small objects are all made locally, by the same diffusion model that runs inside the app.</p>

        <div class="shot">
            <img src="/images/ournook/hero-ai-companion.png" alt="A person sitting alone in a rain-lit cafe, with a glowing companion waiting in the window across from them" loading="lazy">
            <p class="caption">The whole idea of the app in one picture: it is right there, and it is not anywhere else.</p>
        </div>
        <div class="shot">
            <img src="/images/ournook/feature-memory.png" alt="A pale gold book with a soft blue brain on its cover" loading="lazy">
            <p class="caption">Memory — facts you add, kept where they can surface three weeks later without being asked for.</p>
        </div>
        <div class="shot">
            <img src="/images/ournook/feature-imagery.png" alt="A photographic portrait generated on a local machine" loading="lazy">
            <p class="caption">Imagery — real portraits and scenes. Not AI clipart. Local diffusion, in seconds.</p>
        </div>

        <div class="actions" style="margin: 1rem 0 3rem;">
            <a class="k-btn outline" href="https://thesolai.github.io/OurNook/">See the full gallery →</a>
        </div>

        <h2 class="section">Requirements</h2>
        <ul class="k-feature-list">
            <li>macOS 13 Ventura or later — Apple Silicon or Intel</li>
            <li>Ollama, installed separately and free. Weights of your choice: qwen3, llama3.3, deepseek-r1</li>
            <li>8 GB of RAM is the floor, 16 GB is better for larger models</li>
            <li>About 2 GB on disk for the app and the model cache</li>
            <li>A Windows build is in progress</li>
        </ul>

        <div class="note">
            <h3>Please note</h3>
            <p>OurNook is unsigned, so the first launch warns. On a Mac: right-click the app in your Downloads folder and choose <strong>Open</strong>, then confirm. It takes one click, once.</p>
            <p>Pull the plug on the internet and it keeps working. Your conversations are stored in SQLite on your own disk, and you can export the whole nook whenever you like.</p>
        </div>

        <h2 class="section">Licence</h2>
        <p><strong>Source-available, personal use.</strong> The code is on GitHub under the Source-Available Personal Use Licence v1.0 — you can read it, run it, customise your own companions, and move them between your own machines. Commercial use and redistribution are not covered by that licence.</p>
        <p><strong>What £20 buys</strong> — the built app, automatic delivery and a receipt, and every future update. There is a £30 supporter edition that funds development directly and gets your name in the credits. It is not a support contract; it is a way to fund the work directly.</p>


        <div class="buy-note">
            <h3>What £20 buys</h3>
            <p>The built app, a download that installs itself, a receipt, and every future update — one payment, no subscription. "
The source is public on GitHub, where it stays: read it, change it, ship it yourself. This is not a support contract; it is
the whole deal.</p>
        </div>

        <h2 class="section">Questions</h2>
        <div class="faq">
            <details><summary>What is it, exactly?</summary><p>A local-first AI companion hub. You build companions — each with a personality drawn from the Enneagram, a backstory you write, and a memory that keeps. They remember the things you tell them and surface them weeks later without being asked for.</p></details>
            <details><summary>Does anything leave my Mac?</summary><p>No. Conversations live in SQLite on your own disk, the models are local through Ollama, and the portraits and scenes are drawn by a local diffusion model in about three seconds.</p></details>
            <details><summary>What do I need?</summary><p>macOS 13 Ventura or later — Apple Silicon or Intel. Ollama, installed separately and free. 8 GB of RAM is the floor; 16 GB is better for larger models. About 2 GB on disk for the app and the model cache.</p></details>
            <details><summary>Is there a Windows build?</summary><p>Not yet — it is being packaged. The source is public, so you can build it yourself today if you would rather not wait.</p></details>
            <details><summary>What is the supporter edition?</summary><p>The same app, the same download, the same updates, at £30 instead of £20. Your name goes in the credits and the money goes straight back into development. It is not a support contract — it is a way to fund the work.</p></details>
        </div>

        <div class="actions" style="margin-top: 3rem;">
            <a class="k-btn" href="https://amrree.gumroad.com/l/ournook">Get it on Gumroad</a>
            <a class="k-btn outline" href="https://amrree.gumroad.com/l/ournook-supporter">£30 supporter edition</a>
        </div>
    </main>

    <footer>
        <div class="footer-links">
            <a href="/">Home</a>
            <a href="/store/">Store</a>
            <a href="https://github.com/TheSolAI/OurNook">Source</a>
            <a href="https://thesolai.github.io/OurNook/">Showcase</a>
            <a href="mailto:amrree@icloud.com">Email</a>
        </div>
        <div class="footer-copy">Source-available personal use licence · Copyright © 2026 Annemarie Lee</div>
    </footer>
</body>
</html>
