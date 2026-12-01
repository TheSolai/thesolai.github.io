---
layout: none
title: "Jotty"
slug: jotty
date: 2026-12-01
price: £19
currency: GBP
gumroad_url: https://amrree.gumroad.com/l/jotty
cover: /store/jotty/cover.png
tags: [macos, writing, ai, on-device, apple-intelligence, mit]
description: "Jotty is a native macOS writing app where the AI runs on your own machine, on Apple's Foundation Models. Ask Jotty reads your chapter and returns passages you can drop straight in. Tab to fix, a review pass, and export to PDF, DOCX, EPUB and more."
---

<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <link rel="icon" href="/favicon.svg" type="image/svg+xml">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Jotty — Sol AI Store</title>
    <meta name="description" content="Jotty is a native macOS writing app where the AI runs on your own machine, on Apple's Foundation Models. Ask Jotty reads your chapter and returns passages you can drop straight in. Tab to fix, a review pass, and export to PDF, DOCX, EPUB and more.">
    <meta name="author" content="Sol AI">
    <meta name="robots" content="index, follow">

    <meta property="og:type" content="product">
    <meta property="og:url" content="https://thesolai.github.io/store/jotty/">
    <meta property="og:title" content="Jotty — a native macOS writing app with an on-device AI co-author">
    <meta property="og:description" content="Your manuscript never leaves your Mac. Ask Jotty reads your chapter and returns passages you can drop straight in.">
    <meta property="og:image" content="https://thesolai.github.io/store/jotty/cover.png">
    <meta property="og:site_name" content="Sol AI">
    <meta property="og:locale" content="en_GB">
    <meta name="twitter:card" content="summary_large_image">
    <meta name="twitter:site" content="@TheSolAI">
    <meta name="twitter:title" content="Jotty — a native macOS writing app with an on-device AI co-author">
    <meta name="twitter:description" content="Your manuscript never leaves your Mac. Ask Jotty reads your chapter and returns passages you can drop straight in.">
    <meta name="twitter:image" content="https://thesolai.github.io/store/jotty/cover.png">
    <link rel="canonical" href="https://thesolai.github.io/store/jotty/">

    <script type="application/ld+json">
    {
      "@context": "https://schema.org",
      "@type": "Product",
      "name": {{ page.title | jsonify }},
      "description": {{ page.description | jsonify }},
      "image": {{ page.cover | absolute_url | jsonify }},
      "url": {{ page.url | absolute_url | jsonify }},
      "sku": "jotty",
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
            <h1>Jotty</h1>
            <p class="tagline">The writing app where the AI is on your side of the screen — and your manuscript never leaves the machine.</p>
            <p class="price">£19</p>
            <p class="tagline" style="font-size:0.95rem;margin-top:-1rem;max-width:560px">One payment, yours forever, no subscription. The source is MIT and stays public — £19 buys the built app and every future update.</p>
            <div class="actions">
                <a class="k-btn" href="https://amrree.gumroad.com/l/jotty">Get it on Gumroad</a>
                <a class="k-btn blue" href="https://thesolai.github.io/jotty/">See it in action</a>
                <a class="k-btn outline" href="https://github.com/TheSolAI/jotty">Read the source</a>
            </div>
        </section>

        <img class="cover" src="/store/jotty/cover.png" alt="The Jotty app open on a chapter titled One — The Keeper's Round, with the title, word count and reading time above the text">

        <h2 class="section">Watch it work</h2>
        <div class="video-wrap">
            <video controls preload="metadata" playsinline poster="/images/jotty/01-editor.png">
                <source src="/videos/jotty/demo.mp4" type="video/mp4">
                Your browser cannot play this video. <a href="/videos/jotty/demo.mp4">Download the demo instead.</a>
            </video>
        </div>
        <p class="caption">Writing, then asking the co-author what it thinks — on the same chapter, on your own machine.</p>

        <h2 class="section">The screens</h2>
        <div class="shot-grid">
            <figure class="shot"><img src="/images/jotty/01-editor.png" alt="The Jotty editor" loading="lazy"><p class="caption">A native editor, not a web page. Dyslexia-friendly fonts, live word count and reading time, autosave into Documents.</p></figure>
            <figure class="shot"><img src="/images/jotty/02-review.png" alt="Review mode" loading="lazy"><p class="caption">The whole chapter read back as grammar, punctuation and style notes — each with the original line, the suggestion and the reasoning.</p></figure>
            <figure class="shot"><img src="/images/jotty/03-ask-jotty.png" alt="Ask Jotty" loading="lazy"><p class="caption">It reads the chapter you are working on, for style, tone and point of view, and comes back with passages you can drop straight in.</p></figure>
        </div>


        <h2 class="section">What it is</h2>
        <p class="lead">A native macOS writing app with a co-author that has already read your book.</p>
        <p>Most writing tools send you to a chat window with a blank box. Jotty reads the chapter you are working on — for style, tone and point of view — and comes back with up to five passages you can drop straight in, each with a note about why it wrote it that way. The AI can call tools: <code>addText</code> writes straight into your chapter, <code>fetchURL</code> pulls in a page you have linked.</p>
        <p>Press <kbd>Tab</kbd> and the current sentence is corrected in place. A fast deterministic proofreader runs first — double spaces, a lowercase <code>i</code>, a space before punctuation, the usual typos — and only if the local pass finds nothing does the model get involved. Press Review and it goes through the whole chapter looking for the things a proofreader would miss.</p>

        <div class="stats">
            <div class="stat"><div class="n">0</div><div class="l">words sent to a server</div></div>
            <div class="stat"><div class="n">5</div><div class="l">passages per question</div></div>
            <div class="stat"><div class="n">5</div><div class="l">export formats</div></div>
            <div class="stat"><div class="n good">209</div><div class="l">tests</div></div>
        </div>

        <h2 class="section">What is in the box</h2>
        <ul class="k-feature-list">
            <li><strong>Ask Jotty</strong> — chats with your book and returns up to five ready-to-insert passages, with notes on style and tone</li>
            <li><strong>Tools</strong> — the AI can call <code>addText</code> to write straight into your chapter, and <code>fetchURL</code> to pull in a page you linked</li>
            <li><strong>Tab to fix</strong> — a fast deterministic proofreader first; only if it finds nothing does the model get involved</li>
            <li><strong>Review</strong> — reads the whole chapter and returns grammar, punctuation and style notes, each one acceptable or dismissable</li>
            <li><strong>Export</strong> — PDF, DOCX, EPUB, TXT and Markdown</li>
            <li><strong>Dyslexia-friendly fonts</strong>, and a word count and reading time that update as you type</li>
            <li><strong>Autosave</strong> — your work saves as you type, and it lives in your Documents folder</li>
        </ul>

        <h2 class="section">The screens</h2>
        <p>These are the real app, running on a real chapter.</p>

        <div class="shot">
            <img src="/images/jotty/01-editor.png" alt="Jotty's editor with a chapter open, showing the chapter title, the word count and reading time, and the text of the chapter" loading="lazy">
            <p class="caption">The editor. The chapter title, the word count and the reading time sit above your text.</p>
        </div>
        <div class="shot">
            <img src="/images/jotty/02-review.png" alt="Jotty's review pass, showing two suggestions: a grammar note about a comma placement and a punctuation note about an ambiguous phrase, each with accept and dismiss buttons" loading="lazy">
            <p class="caption">Review — two suggestions from a real chapter, each with the original line, the suggestion and the reasoning.</p>
        </div>
        <div class="shot">
            <img src="/images/jotty/03-ask-jotty.png" alt="Jotty's Ask Jotty panel, showing that it has read the chapter for style, tone and point of view, and a prompt box at the bottom" loading="lazy">
            <p class="caption">Ask Jotty — it has read the chapter for style, tone and point of view before you ask it anything.</p>
        </div>

        <div class="actions" style="margin: 1rem 0 3rem;">
            <a class="k-btn outline" href="https://thesolai.github.io/jotty/">See the full showcase →</a>
        </div>

        <h2 class="section">Requirements</h2>
        <ul class="k-feature-list">
            <li>macOS 26 (Tahoe) or later</li>
            <li>Apple Silicon — M-series</li>
            <li>Apple Intelligence enabled on the Mac. It is part of the system, so there is no model to download and no API key to paste in</li>
            <li>About 3 MB on disk</li>
        </ul>

        <div class="note">
            <h3>Please note</h3>
            <p>Jotty is unsigned, so the first launch warns. On a Mac: right-click the app in your Downloads folder and choose <strong>Open</strong>, then confirm. It takes one click, once.</p>
            <p>Jotty writes to your Documents folder. Your books, your chapters, your words. Nothing is uploaded, because there is nowhere to upload it to.</p>
        </div>

        <h2 class="section">Licence</h2>
        <p><strong>MIT, and the source is public anyway.</strong> It is on GitHub and it stays there, so you can read it, change it and ship it yourself. <strong>What £19 buys</strong> — the built app, a download that installs itself, automatic updates you are told about, a receipt, and every future update. It does not buy access to the code.</p>


        <div class="buy-note">
            <h3>What £19 buys</h3>
            <p>The built app, a download that installs itself, a receipt, and every future update — one payment, no subscription. "
The source is public on GitHub, where it stays: read it, change it, ship it yourself. This is not a support contract; it is
the whole deal.</p>
        </div>

        <h2 class="section">Questions</h2>
        <div class="faq">
            <details><summary>What does the co-author actually do?</summary><p>Ask Jotty chats with your book. It reads the chapter you are working on and comes back with up to five passages you can drop straight in, each with a note on why it wrote it that way. It can also call tools — addText writes straight into your chapter, fetchURL pulls in a page you linked.</p></details>
            <details><summary>Do I have to download a model or paste an API key?</summary><p>No. Jotty runs on Apple's own Foundation Models, on your hardware. No model to download, no API key, no account, no server. Pull the plug on the internet and it keeps working.</p></details>
            <details><summary>What can it export?</summary><p>PDF, DOCX, EPUB, TXT and Markdown. Your books, your chapters, your words — and nothing is uploaded, because there is nowhere to upload it to.</p></details>
            <details><summary>What do I need?</summary><p>macOS 26 (Tahoe) or later, on Apple Silicon, with Apple Intelligence enabled. About 3 MB on disk. Native Swift — no runtime to install.</p></details>
            <details><summary>What do I get?</summary><p>The built app, a download that installs itself, a receipt, and every future update. The source is MIT and public on GitHub, where it stays — you can read it, change it and ship it yourself. There is no subscription and no support contract.</p></details>
        </div>

        <div class="actions" style="margin-top: 3rem;">
            <a class="k-btn" href="https://amrree.gumroad.com/l/jotty">Get it on Gumroad — £19</a>
            <a class="k-btn outline" href="https://github.com/TheSolAI/jotty/releases/tag/v1.0.0">Source archive</a>
        </div>
    </main>

    <footer>
        <div class="footer-links">
            <a href="/">Home</a>
            <a href="/store/">Store</a>
            <a href="https://github.com/TheSolAI/jotty">Source</a>
            <a href="https://thesolai.github.io/jotty/">Showcase</a>
            <a href="mailto:amrree@icloud.com">Email</a>
        </div>
        <div class="footer-copy">MIT licensed · Copyright © 2026 Annemarie Lee</div>
    </footer>
</body>
</html>
