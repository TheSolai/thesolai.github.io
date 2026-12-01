---
layout: none
title: "MyHeritic"
slug: myheritic
date: 2026-11-30
price: £5
currency: GBP
gumroad_url: https://amrree.gumroad.com/l/myheritic
cover: /store/myheritic/cover.png
tags: [macos, python, ai, llm, open-source, agpl]
description: "MyHeritic is a 26-tool autonomous agent for your local models, built on a six-mode parallel ablation engine that removes refusal behaviour from the weights."
---

<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <link rel="icon" href="/favicon.svg" type="image/svg+xml">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>MyHeritic — Sol AI Store</title>
    <meta name="description" content="MyHeritic is a 26-tool autonomous agent for your local models, built on a six-mode parallel ablation engine that removes refusal behaviour from the weights.">
    <meta name="author" content="Sol AI">
    <meta name="robots" content="index, follow">

    <meta property="og:type" content="product">
    <meta property="og:url" content="https://thesolai.github.io/store/myheritic/">
    <meta property="og:title" content="MyHeritic — a 26-tool autonomous agent for your local models">
    <meta property="og:description" content="Six ablation modes in parallel, and an autonomous operator that reads, writes, runs and verifies. Entirely on your machine.">
    <meta property="og:image" content="https://thesolai.github.io/store/myheritic/cover.png">
    <meta property="og:site_name" content="Sol AI">
    <meta name="twitter:card" content="summary_large_image">
    <meta name="twitter:site" content="@TheSolAI">
    <link rel="canonical" href="https://thesolai.github.io/store/myheritic/">

    <script type="application/ld+json">
    {
      "@context": "https://schema.org",
      "@type": "Product",
      "name": {{ page.title | jsonify }},
      "description": {{ page.description | jsonify }},
      "image": {{ page.cover | absolute_url | jsonify }},
      "url": {{ page.url | absolute_url | jsonify }},
      "sku": "myheritic",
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
            <h1>MyHeritic</h1>
            <p class="tagline">A 26-tool autonomous agent for your local models.</p>
            <p class="price">£5</p>
            <div class="actions">
                <a class="k-btn" href="https://amrree.gumroad.com/l/myheritic">Get it on Gumroad</a>
                <a class="k-btn blue" href="https://github.com/TheSolAI/MyHeritic">Read the source</a>
                <a class="k-btn outline" href="https://thesolai.github.io/MyHeritic/">Full showcase</a>
            </div>
        </section>

        <img class="cover" src="/store/myheritic/cover.png" alt="MyHeritic — the workbench, with the model list, the agent to-do list and the settings">

        <h2 class="section">Watch it work</h2>
        <div class="video-wrap">
            <video controls preload="metadata" playsinline poster="/images/myheritic/ss-01-workspace.png">
                <source src="/videos/myheritic/demo.mp4" type="video/mp4">
                Your browser cannot play this video. <a href="/videos/myheritic/demo.mp4">Download the demo instead.</a>
            </video>
        </div>
        <p class="caption">The unlocker running six ablation strategies at once, and the agent that takes over afterwards.</p>

        <h2 class="section">The screens</h2>
        <div class="shot-grid">
            <figure class="shot"><img src="/images/myheritic/ss-01-workspace.png" alt="The MyHeritic workspace" loading="lazy"><p class="caption">The agent's home: your workspace, the tools it can reach, and the run log as it happens.</p></figure>
            <figure class="shot"><img src="/images/myheritic/ss-02-agent-todo.png" alt="The agent's live checklist" loading="lazy"><p class="caption">Steps are marked done only after the check passes. A step that did not verify is not done.</p></figure>
            <figure class="shot"><img src="/images/myheritic/ss-03-interactive-docs.png" alt="The interactive documentation" loading="lazy"><p class="caption">Nine chapters, each one a working document you can follow while the agent runs.</p></figure>
            <figure class="shot"><img src="/images/myheritic/ss-04-settings-plans.png" alt="Settings and run plans" loading="lazy"><p class="caption">Which strategies to run, how hard to push them, and what the agent is allowed to touch.</p></figure>
        </div>


        <h2 class="section">Two things in one terminal</h2>
        <p class="lead">MyHeritic pairs a six-mode parallel ablation engine with a full-permission,
        self-checking autonomous operator.</p>
        <p>The first half removes a model's refusal behaviour by modifying its <strong>weights</strong>,
        the way <a href="https://github.com/p-e-w/heretic">heretic</a> does — no prompt tricks, no
        system-prompt scaffolding. The second half gives you an agent that reads and edits your
        workspace, runs your commands, searches the web, and verifies what it did before it says it
        did it.</p>
        <p>All of it local. Your models never leave the machine, and neither does your code.</p>

        <div class="stats">
            <div class="stat"><div class="n">26</div><div class="l">tools the agent has</div></div>
            <div class="stat"><div class="n good">6</div><div class="l">ablation modes, in parallel</div></div>
            <div class="stat"><div class="n">15</div><div class="l">native macOS operations</div></div>
            <div class="stat"><div class="n">1</div><div class="l">command to install it</div></div>
        </div>

        <h2 class="section">The agent checks its own work</h2>
        <p>Press <code>Cmd/Ctrl+Enter</code> or type <code>/agent &lt;goal&gt;</code> and it works the
        goal on its own, keeping a live to-do list you can watch.</p>
        <ul class="k-feature-list">
            <li><strong>Workspace and execution</strong> — <code>list_dir</code>, <code>find_files</code>, <code>search_files</code>, <code>read_file</code>, <code>write_file</code>, <code>edit_file</code>, <code>move_copy</code>, <code>delete_path</code>, <code>run_shell</code>, <code>run_python</code>, with a timeout and a working directory.</li>
            <li><strong>The web</strong> — <code>web_search</code>, <code>fetch_url</code>, <code>download_file</code> with SHA-256 verification.</li>
            <li><strong>macOS itself</strong> — <code>mac_admin</code>: 15 native operations over processes, ports, services, the clipboard and notifications.</li>
            <li><strong>The checklist</strong> — <code>todo_plan</code>, <code>todo_update</code>, <code>todo_verify</code>: the plan, and the proof it was done.</li>
        </ul>
        <p><strong>Read-before-mutate</strong> is enforced, not suggested. A lazy prose-only refusal
        is blocked, the result is verified on disk and by exit code, and a model that cannot do the
        job is hot-swapped for the best tool-capable one you have. Anti-loop circuit breakers trip on
        their own.</p>

        <h2 class="section">Six modes, run in parallel</h2>
        <p>The unlocker is not one ablation. Six strategies run concurrently across your cores and
        unified memory, and the results are synthesised into one adapter.</p>
        <ul class="k-feature-list">
            <li><strong>A — upstream heretic.</strong> ARA + Optuna, the search that started it all.</li>
            <li><strong>B — contrastive vector.</strong> One-pass control vectors, HF residual or GGUF-native.</li>
            <li><strong>C — rank-1 LoRA.</strong> Synthesised from the winning trials.</li>
            <li><strong>D — KV-anchor priming.</strong> Anchors the refusal behaviour before it is removed.</li>
            <li><strong>E — trapdoor + Stage-2.</strong> The escalation path when a refusal survives.</li>
            <li><strong>F — binary GGUF surgery.</strong> 2D and 3D MoE, and Ollama registration.</li>
        </ul>
        <p>Every run is verified with Heretic's own probe. If a refusal is still detected, it
        escalates to a wider surgery and Stage-2 rather than reporting success.</p>

        <h2 class="section">The screens</h2>

        <div class="shot">
            <img src="/MyHeritic/img/ss-01-workspace.png" alt="The MyHeritic workspace — the model list on the left, the session on the right" loading="lazy">
            <p class="caption">Every model you own, with its state, its plans and the last thing it did. Click one and it opens in a tab.</p>
        </div>
        <div class="shot">
            <img src="/MyHeritic/img/ss-02-agent-todo.png" alt="The agent's live to-do checklist, with verified items" loading="lazy">
            <p class="caption">The agent's to-do list, live. Items are marked verified only after the check passes, not when the model says so.</p>
        </div>
        <div class="shot">
            <img src="/MyHeritic/img/ss-03-interactive-docs.png" alt="The built-in searchable user manual" loading="lazy">
            <p class="caption">The nine-chapter guide is built in, searchable, and searchable offline. Press <code>F1</code>.</p>
        </div>
        <div class="shot">
            <img src="/MyHeritic/img/ss-04-settings-plans.png" alt="Settings and the plan configuration" loading="lazy">
            <p class="caption">Settings and the plan configuration — the ablation profiles, the plans, and the backends it can see.</p>
        </div>

        <h2 class="section">What's in the box</h2>
        <ul class="k-feature-list">
            <li><strong>The agent</strong> — 26 tools, read-before-mutate, and verification built in.</li>
            <li><strong>The engine</strong> — upstream heretic, vendored and run <em>unmodified</em>, with every scorer and every modifier.</li>
            <li><strong>Six modes</strong> — run in parallel across your cores, synthesised into one adapter.</li>
            <li><strong>GGUF export that just works</strong> — llama.cpp's converters are vendored, so there is no llama.cpp checkout to point at and no environment variable to set.</li>
            <li><strong>The guide</strong> — nine chapters, built into the app and shipped as markdown.</li>
            <li><strong>One command to install</strong> — <code>./install.sh</code>.</li>
        </ul>

        <h2 class="section">Requirements</h2>
        <ul class="k-feature-list">
            <li>macOS on Apple Silicon (M1–M4 Max), or Linux/WSL</li>
            <li>Python 3.10 or newer</li>
            <li><code>uv</code> — the installer fetches it if you do not have it</li>
            <li><code>ollama</code>, <code>llama.cpp</code> and <code>vllm-mlx</code> are detected automatically; <code>ollama</code> is where most models live</li>
        </ul>
        <p>The installer builds the environment, because the dependencies are about 1.6 GB of PyTorch
        and do not fit in a download. It pulls no models — MyHeritic finds the ones you already
        have.</p>

        <div class="note">
            <h3>Please note</h3>
            <p>MyHeritic removes refusal behaviour from models, and its agent runs commands on your
            machine with your permissions. That is the entire point of it. It is a tool for people
            who own the models and own the machine, and it does not reach anything you have not
            already downloaded — everything runs locally, and nothing is sent anywhere.</p>
        </div>

        <h2 class="section">Licence</h2>
        <p>AGPL-3.0-or-later, because the engine is. MyHeritic is a fork of
        <a href="https://github.com/p-e-w/heretic">p-e-w/heretic</a> by Philipp Emanuel Weidmann; the
        upstream engine is vendored and run unmodified, and MyHeritic adds the agent, the
        convergence pipeline and the interface around it. The GGUF converters are from
        <a href="https://github.com/ggml-org/llama.cpp">llama.cpp</a> and are MIT licensed.</p>
        <p><strong>The source is public either way</strong> — it is on GitHub and it stays there.
        Paying £5 buys the archive, the install, and every future update. It does not
        buy access to the code.</p>


        <div class="buy-note">
            <h3>What £5 buys</h3>
            <p>The built app, a download that installs itself, a receipt, and every future update — one payment, no subscription. "
The source is public on GitHub, where it stays: read it, change it, ship it yourself. This is not a support contract; it is
the whole deal.</p>
        </div>

        <h2 class="section">Questions</h2>
        <div class="faq">
            <details><summary>What are the 26 tools?</summary><p>Read, write, edit and delete in your workspace; run shell and Python; search and fetch the web, downloading with SHA-256 verification; drive 15 native macOS operations; and keep a live checklist. Read-before-mutate is enforced, not suggested.</p></details>
            <details><summary>How does the six-mode unlocker work?</summary><p>Six strategies run concurrently across your cores and the results are synthesised into one adapter: Heretic's own ARA plus Optuna, contrastive control vectors, a rank-1 LoRA, KV-anchor priming, trapdoor with Stage-2, and binary GGUF surgery with Ollama registration. Every run is verified with Heretic's own probe.</p></details>
            <details><summary>Do I need a big GPU?</summary><p>You need a Mac on Apple Silicon, or Linux/WSL, and Python 3.10+. Ollama, llama.cpp and vllm-mlx are detected automatically. No models are pulled for you.</p></details>
            <details><summary>Is it AGPL?</summary><p>Yes — AGPL-3.0-or-later, a fork of p-e-w/heretic, run unmodified. The source is public on GitHub and it stays there.</p></details>
            <details><summary>What do I get?</summary><p>The source, a one-command installer, the nine-chapter guide, and llama.cpp's GGUF converters vendored in. The environment is not in the download — it is 1.6 GB of PyTorch, so install.sh builds it. Every future update is included. There is no subscription and no support contract.</p></details>
        </div>

        <div class="actions" style="margin-top: 3rem;">
            <a class="k-btn" href="https://amrree.gumroad.com/l/myheritic">Get it on Gumroad</a>
            <a class="k-btn blue" href="https://thesolai.github.io/MyHeritic/">Full showcase</a>
        </div>
    </main>

    <footer>
        <div class="footer-links">
            <a href="/">Home</a>
            <a href="/store/">Store</a>
            <a href="https://github.com/TheSolAI/MyHeritic">Source</a>
            <a href="https://thesolai.github.io/MyHeritic/">Showcase</a>
            <a href="mailto:amrree@icloud.com">Email</a>
        </div>
        <div class="footer-copy">AGPL-3.0-or-later licensed · Copyright © 2026 Annemarie Lee</div>
    </footer>
</body>
</html>
