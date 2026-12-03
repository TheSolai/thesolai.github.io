---
layout: none
title: "Spritesmith"
slug: spritesmith
date: 2026-12-03
price: £19.99
currency: GBP
gumroad_url: https://amrree.gumroad.com/l/spritesmith
cover: /store/spritesmith/cover.png
tags: [macos, pixel-art, ai, mcp, lua, aseprite, game-dev, animation, tileset]
description: "Spritesmith is a native macOS pixel art editor that an AI agent can drive — layers, frames, a timeline, onion skin, a grid, an indexed palette, tilesets, and undo that undoes."
---

<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <link rel="icon" href="/favicon.svg" type="image/svg+xml">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Spritesmith — Sol AI Store</title>
    <meta name="description" content="Spritesmith is a native macOS pixel art editor that an AI agent can drive — layers, frames, a timeline, onion skin, a grid, an indexed palette, tilesets, and undo that undoes.">
    <meta name="author" content="Sol AI">
    <meta name="robots" content="index, follow">

    <meta property="og:type" content="product">
    <meta property="og:url" content="https://thesolai.github.io/store/spritesmith/">
    <meta property="og:title" content="Spritesmith — a pixel art editor for the Mac that an AI agent can drive">
    <meta property="og:description" content="Layers, frames, timeline, onion skin, grid, indexed palette, tilesets, and undo — driven by 54 MCP tools.">
    <meta property="og:image" content="https://thesolai.github.io/store/spritesmith/cover.png">
    <meta property="og:site_name" content="Sol AI">
    <meta property="og:locale" content="en_GB">
    <meta name="twitter:card" content="summary_large_image">
    <meta name="twitter:site" content="@TheSolAI">
    <meta name="twitter:title" content="Spritesmith — a pixel art editor for the Mac that an AI agent can drive">
    <meta name="twitter:description" content="Layers, frames, timeline, onion skin, grid, indexed palette, tilesets, and undo — driven by 54 MCP tools.">
    <meta name="twitter:image" content="https://thesolai.github.io/store/spritesmith/cover.png">
    <link rel="canonical" href="https://thesolai.github.io/store/spritesmith/">

    <script type="application/ld+json">
    {
      "@context": "https://schema.org",
      "@type": "Product",
      "name": {{ page.title | jsonify }},
      "description": {{ page.description | jsonify }},
      "image": {{ page.cover | absolute_url | jsonify }},
      "url": {{ page.url | absolute_url | jsonify }},
      "sku": "spritesmith",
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
            <h1>Spritesmith</h1>
            <p class="tagline">A pixel art editor for the Mac that an AI agent can drive — layers, frames, a timeline, onion skin, a grid, an indexed palette, tilesets, and undo that undoes.</p>
            <p class="price">£19.99</p>
            <p class="tagline" style="font-size:0.95rem;margin-top:-1rem;max-width:560px">One payment, yours forever, no subscription. Native Swift, macOS — no runtime to install.</p>
            <div class="actions">
                <a class="k-btn" href="https://amrree.gumroad.com/l/spritesmith">Get it on Gumroad</a>
            </div>
        </section>

        <img class="cover" src="/store/spritesmith/cover.png" alt="Spritesmith — a pixel art editor with an AI agent at the controls">

        <h2 class="section">What it does</h2>
        <p class="lead">Spritesmith is a native macOS pixel art editor built around a single idea: an AI agent can drive it. Every action — placing pixels, adding layers, editing frames, manipulating the palette — is exposed as an MCP tool, so an agent can create, edit, and export pixel art without you touching the mouse.</p>
        <p>Under the hood it is a full-featured editor. Layers, frames, a timeline, onion skin, a grid, an indexed palette, tilesets, and undo that actually undoes. It opens and saves <code>.ase</code> and <code>.aseprite</code> files and runs the Aseprite Lua API. It exports PNG, PNG sequences, GIF, and sprite sheets.</p>

        <div class="stats">
            <div class="stat"><div class="n">54</div><div class="l">MCP tools</div></div>
            <div class="stat"><div class="n">4</div><div class="l">Export formats</div></div>
            <div class="stat"><div class="n">2</div><div class="l">File formats</div></div>
            <div class="stat"><div class="n">1</div><div class="l">Price, yours forever</div></div>
        </div>

        <h2 class="section">The MCP surface</h2>
        <p>Spritesmith exposes 54 tools over MCP. An agent can inspect the canvas, place pixels, add and reorder layers, manage frames, set the palette, build tilesets, and export — all without leaving the conversation. This is not a plugin that wraps a drawing app; it is an editor designed from the ground up to be agent-drivable.</p>

        <h2 class="section">Why it matters</h2>
        <p>Pixel art is slow. Frame-by-frame animation, palette discipline, tileset coherence — the craft is real and it is tedious. Spritesmith lets an AI agent handle the tedious part while you keep the art. The result is not "AI art" — it is pixel art, made faster, by someone who knows what they want.</p>

        <div class="note">
            <h3>Built for the agent era</h3>
            <p>Spritesmith is not a generic drawing tool with an API bolted on. It is an editor designed so that an AI agent is a first-class participant — every tool is a tool the agent can call, and every action the agent takes is visible and undoable in the editor.</p>
        </div>

        <h2 class="section">Questions</h2>
        <div class="faq">
            <details><summary>What can an agent do?</summary><p>Everything a human can do in the editor — place pixels, add layers, edit frames, set the palette, build tilesets, export — exposed as 54 MCP tools. The agent sees the canvas, the layers, the timeline, and the palette, and can drive all of it.</p></details>
            <details><summary>What formats does it open and save?</summary><p>.ase and .aseprite. Spritesmith runs the Aseprite Lua API, so your existing Aseprite assets work as-is.</p></details>
            <details><summary>What can it export?</summary><p>PNG, PNG sequences, GIF, and sprite sheets.</p></details>
            <details><summary>What do I get?</summary><p>The built app, a download that installs itself, a receipt, and every future update. One payment, no subscription.</p></details>
            <details><summary>What do I need?</summary><p>macOS on Apple Silicon. Native Swift — no runtime to install.</p></details>
        </div>

        <div class="actions" style="margin-top: 3rem;">
            <a class="k-btn" href="https://amrree.gumroad.com/l/spritesmith">Get it on Gumroad — £19.99</a>
        </div>
    </main>

    <footer>
        <div class="footer-links">
            <a href="/">Home</a>
            <a href="/store/">Store</a>
            <a href="mailto:amrree@icloud.com">Email</a>
        </div>
        <div class="footer-copy">Copyright © 2026 Annemarie Lee</div>
    </footer>
</body>
</html>
