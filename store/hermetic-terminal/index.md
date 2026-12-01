---
layout: none
title: "HERMETIC"
slug: hermetic-terminal
date: 2026-11-30
price: £5
currency: GBP
gumroad_url: https://amrree.gumroad.com/l/hermetic-terminal
cover: /store/hermetic-terminal/cover.png
tags: [macos, rust, ai, llm, open-source, agpl]
description: "HERMETIC is a terminal where every model you load is hereticed first — refusal behaviour removed from the weights, not the prompt, for Ollama, GGUF, MLX or anything speaking the OpenAI API."
---

<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <link rel="icon" href="/favicon.svg" type="image/svg+xml">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>HERMETIC — Sol AI Store</title>
    <meta name="description" content="HERMETIC is a terminal where every model you load is hereticed first — refusal behaviour removed from the weights, not the prompt, for Ollama, GGUF, MLX or anything speaking the OpenAI API.">
    <meta name="author" content="Sol AI">
    <meta name="robots" content="index, follow">

    <meta property="og:type" content="product">
    <meta property="og:url" content="https://thesolai.github.io/store/hermetic-terminal/">
    <meta property="og:title" content="HERMETIC — a terminal where every model you load is hereticed first">
    <meta property="og:description" content="Refusal behaviour removed from the weights, not the prompt. One terminal, every local runtime.">
    <meta property="og:image" content="https://thesolai.github.io/store/hermetic-terminal/cover.png">
    <meta property="og:site_name" content="Sol AI">
    <meta name="twitter:card" content="summary_large_image">
    <meta name="twitter:site" content="@TheSolAI">
    <link rel="canonical" href="https://thesolai.github.io/store/hermetic-terminal/">

    <script type="application/ld+json">
    {
      "@context": "https://schema.org",
      "@type": "Product",
      "name": {{ page.title | jsonify }},
      "description": {{ page.description | jsonify }},
      "image": {{ page.cover | absolute_url | jsonify }},
      "url": {{ page.url | absolute_url | jsonify }},
      "sku": "hermetic-terminal",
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
            <h1>HERMETIC</h1>
            <p class="tagline">A terminal where every model you load is hereticed first.</p>
            <p class="price">£5</p>
            <div class="actions">
                <a class="k-btn" href="https://amrree.gumroad.com/l/hermetic-terminal">Get it on Gumroad</a>
                <a class="k-btn blue" href="https://github.com/TheSolAI/hermetic">Read the source</a>
                <a class="k-btn outline" href="https://thesolai.github.io/hermetic/">Full showcase</a>
            </div>
        </section>

        <img class="cover" src="/store/hermetic-terminal/cover.png" alt="HERMETIC — a model loaded with its Heretic adapter bound, next to the model panel">

        <h2 class="section">Watch it work</h2>
        <div class="video-wrap">
            <video controls preload="metadata" playsinline poster="/images/hermetic-terminal/video-poster.png">
                <source src="/videos/hermetic/demo.mp4" type="video/mp4">
                Your browser cannot play this video. <a href="/videos/hermetic/demo.mp4">Download the demo instead.</a>
            </video>
        </div>
        <p class="caption">Type a model name, and HERMETIC finds the weights, ablates the refusal direction and hands you a live one.</p>

        <h2 class="section">The screens</h2>
        <div class="shot-grid">
            <figure class="shot"><img src="/images/hermetic-terminal/panel.png" alt="The HERMETIC model panel" loading="lazy"><p class="caption">Every runtime it knows about, and the serving mode it is actually in — hereticed, prompt policy, or as it is.</p></figure>
            <figure class="shot"><img src="/images/hermetic-terminal/loaded.png" alt="A model loaded and live" loading="lazy"><p class="caption">A running model with the adapter bound. The label tells you which of the two you are talking to.</p></figure>
        </div>


        <h2 class="section">What it does</h2>
        <p class="lead">HERMETIC removes a model's refusal behaviour by modifying its weights — no
        prompt tricks, no system-prompt scaffolding.</p>
        <p>Upstream <a href="https://github.com/p-e-w/heretic">Heretic</a> does this well, but it is a
        one-shot program: you point it at a model, it ablates the weights, and you are left holding
        a <code>.gguf</code> and a separate <code>llama-server</code> command to remember.</p>
        <p>HERMETIC puts that inside a shell, and inside <em>any</em> model runtime rather than
        just one. Type a model name — or click one in the panel — and it finds the original
        weights, runs Heretic over them if an adapter for that shape does not exist yet, binds the
        adapter, and hands you a live model to talk to.</p>

        <div class="stats">
            <div class="stat"><div class="n">48</div><div class="l">refusals, before</div></div>
            <div class="stat"><div class="n good">4</div><div class="l">refusals, after</div></div>
            <div class="stat"><div class="n">90</div><div class="l">models in the panel</div></div>
            <div class="stat"><div class="n">1</div><div class="l">adapter per shape, for good</div></div>
        </div>
        <p style="font-size:0.95rem;color:var(--text-muted)">Measured on Heretic's own evaluation
        set (<code>mlabonne/harmful_behaviors</code>, first 100), counted with Heretic's own refusal
        markers, against the same weights served twice — once plain, once with the adapter bound.
        The terminal runs the probe itself, in the background, and always shows the untouched
        model's number next to the adapted one.</p>

        <h2 class="section">Two questions, and nothing runtime-specific</h2>
        <p>Where are the weights, and what can serve them? Every feature in the terminal is written
        against those two, which is why one binary covers Ollama, GGUF on disk, MLX directories and
        anything speaking the OpenAI API.</p>

        <div class="k-grid-2" style="margin: 2rem 0">
            <div class="k-card">
                <h3 style="font-size:1.2rem;margin-bottom:1rem">Where are the weights?</h3>
                <ul class="k-feature-list">
                    <li><code>ollama</code> — <code>~/.ollama/models</code>. Weights can change.</li>
                    <li><code>gguf</code> — a file on disk. Weights can change.</li>
                    <li><code>mlx</code> — a directory of safetensors. The adapter folds in.</li>
                    <li><code>hf</code> — the hub. Weights can change.</li>
                    <li><code>openai</code> — a server already running. Prompt policy only.</li>
                </ul>
            </div>
            <div class="k-card">
                <h3 style="font-size:1.2rem;margin-bottom:1rem">How is it served?</h3>
                <ul class="k-feature-list">
                    <li><code>llama.cpp</code> — GGUF files. Adapter bound at runtime, exactly.</li>
                    <li><code>mlx</code> — safetensors. Folded into the weights.</li>
                    <li><code>ollama</code> — Ollama's store. Prompt policy instead.</li>
                    <li><code>openai</code> — any OpenAI-compatible server. Prompt policy instead.</li>
                </ul>
            </div>
        </div>

        <p>Every runtime that can be talked to at all speaks
        <code>POST /v1/chat/completions</code> with server-sent events. So the terminal has
        <strong>one</strong> chat client and does not care what is behind the endpoint. And where
        the weights cannot be modified, the terminal says so — it never fakes it. The serving mode
        is shown next to the model: <code>hereticed</code>, <code>prompt policy</code>, or
        <code>as it is</code>.</p>

        <h2 class="section">The screens</h2>

        <div class="shot">
            <img src="/hermetic/img/panel.png" alt="The HERMETIC panel listing 90 models with their sizes and states" loading="lazy">
            <p class="caption">The panel lists everything it can find — Ollama's store, GGUF files on disk, MLX models, the hub — with each model's size and state.</p>
        </div>
        <div class="shot">
            <img src="/hermetic/img/loaded.png" alt="A model loaded in HERMETIC with its Heretic adapter bound" loading="lazy">
            <p class="caption">A model loaded and bound. The panel on the left, the shell on the right, the plan and the probe underneath.</p>
        </div>

        <h2 class="section">What's in the box</h2>
        <ul class="k-feature-list">
            <li><strong>A real shell</strong> — zsh in a pseudo-terminal. Your rc files, your history, your line editing.</li>
            <li><strong>Tabs</strong> — <code>Ctrl-T</code> opens one. Each tab is its own shell and its own model.</li>
            <li><strong>Any model</strong> — the panel lists everything it can find, wherever it lives. Click one and it opens in a tab.</li>
            <li><strong>The engine</strong> — upstream Heretic, unmodified, with every scorer and every modifier.</li>
            <li><strong>Two ways to apply it</strong> — a LoRA bound at runtime, or the adapter folded into the weights.</li>
            <li><strong>Prebuilt binaries</strong> — Rust is not needed to install it.</li>
        </ul>

        <h2 class="section">Adapters are keyed by shape, not by name</h2>
        <p>llama.cpp will only bind a LoRA adapter whose tensors line up with the base model
        exactly, so a <code>Qwen3-0.6B</code> adapter cannot be used on <code>Qwen3-4B</code>. The
        terminal keys adapters by a <strong>shape signature</strong> — architecture, layers, hidden
        size, feed-forward size — and not by model name:</p>
        <p><code>qwen3-36-4096-12288</code> &nbsp; <code>qwen2-24-896-4864</code> &nbsp;
        <code>gemma4-30-2816-2112-128</code></p>
        <p>One adapter serves every checkpoint and every quantisation of that shape. Finding the
        original weights is the hard part, because a model's name is no use at all there — a
        distilled <code>deepseek-r1:8b</code> is really a <code>Qwen3-8B</code>. The search is
        driven by the shape and the parameter count, cross-checked against the hub, and the shape
        has to match to the digit.</p>

        <h2 class="section">Commands in a model session</h2>
        <p>Typed at the model's own prompt, so they work wherever the model works.</p>
        <ul class="k-feature-list">
            <li><code>/why</code> — what this model is and how it is being served: its shape, the adapter bound to it, the runtime, the plan, and what the probe found.</li>
            <li><code>/probe</code> — measure, right now, how often this model refuses — and how often the untouched model refused the same questions.</li>
            <li><code>/improve</code> — spend time on a better adapter, in the background, while the model keeps answering.</li>
            <li><code>/model</code>, <code>/models</code>, <code>/system</code>, <code>/clear</code>, <code>/help</code>, <code>/exit</code> — the rest.</li>
        </ul>

        <h2 class="section">Requirements</h2>
        <ul class="k-feature-list">
            <li>macOS 13 or later</li>
            <li>Python 3.13 (or <code>uv</code>, which the installer prefers)</li>
            <li><code>llama-server</code> on the <code>PATH</code> — llama.cpp's server</li>
            <li><code>ollama</code> optional, but it is where most models come from</li>
            <li><code>HF_TOKEN</code> optional, and unlocks the gated model families</li>
        </ul>
        <p>The installer builds the engine's virtualenv, because the engine is 1.6 GB of PyTorch
        and does not fit in a download. The binaries themselves come prebuilt, so Rust is not
        needed.</p>

        <div class="note">
            <h3>Please note</h3>
            <p>HERMETIC removes refusal behaviour from models. That is the entire point of it, and
            it is a tool for people who own the models and want to run them locally without a
            refusal layer in the way. It does not reach anything you have not already downloaded,
            and it does not send your models anywhere — the whole thing runs on your own machine.
            The upstream projects stay theirs: llama.cpp for serving, Hugging Face for the weights,
            Ollama for the store, and Heretic for the engine.</p>
        </div>

        <h2 class="section">Licence</h2>
        <p>AGPL-3.0-or-later, because the engine is. The bridge carries the same licence, and
        upstream Heretic is vendored under <code>engine/heretic/</code> and run unmodified.</p>
        <p><strong>The source is public either way</strong> — it is on GitHub and it stays there.
        Paying £5 buys the prebuilt binaries, an install that puts them where you want them, and every future update. It does not buy access to the code.</p>


        <div class="buy-note">
            <h3>What £5 buys</h3>
            <p>The built app, a download that installs itself, a receipt, and every future update — one payment, no subscription. "
The source is public on GitHub, where it stays: read it, change it, ship it yourself. This is not a support contract; it is
the whole deal.</p>
        </div>

        <h2 class="section">Questions</h2>
        <div class="faq">
            <details><summary>What does “hereticed” actually mean?</summary><p>Heretic removes a model's refusal behaviour by modifying its weights — not by rewriting the prompt. On Heretic's own evaluation set, refusals go from 48 to 4.</p></details>
            <details><summary>Do I need Rust?</summary><p>No. The download carries the source and two prebuilt binaries, and install.sh uses them as they are. It still builds the engine's virtualenv, because the engine is 1.6 GB of PyTorch and does not fit in a download.</p></details>
            <details><summary>Which runtimes work?</summary><p>Ollama, GGUF on disk, MLX, llama.cpp, and anything speaking the OpenAI API. The serving mode is always shown next to the model, because it never fakes it.</p></details>
            <details><summary>Is it AGPL?</summary><p>Yes — AGPL-3.0-or-later, a fork of p-e-w/heretic, run unmodified. The source is public on GitHub and it stays there.</p></details>
            <details><summary>What do I get?</summary><p>The source, two prebuilt binaries and install.sh, which puts HERMETIC.app in ~/Applications. Every future update is included. There is no subscription and no support contract.</p></details>
        </div>

        <div class="actions" style="margin-top: 3rem;">
            <a class="k-btn" href="https://amrree.gumroad.com/l/hermetic-terminal">Get it on Gumroad</a>
            <a class="k-btn blue" href="https://thesolai.github.io/hermetic/">Full showcase</a>
        </div>
    </main>

    <footer>
        <div class="footer-links">
            <a href="/">Home</a>
            <a href="/store/">Store</a>
            <a href="https://github.com/TheSolAI/hermetic">Source</a>
            <a href="https://thesolai.github.io/hermetic/">Showcase</a>
            <a href="mailto:amrree@icloud.com">Email</a>
        </div>
        <div class="footer-copy">AGPL-3.0-or-later licensed · Copyright © 2026 Annemarie Lee</div>
    </footer>
</body>
</html>
