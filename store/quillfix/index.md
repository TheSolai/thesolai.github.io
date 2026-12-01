---
layout: none
title: "QuillFix"
slug: quillfix
date: 2026-11-30
price: £7
currency: GBP
gumroad_url: https://amrree.gumroad.com/l/quillfix
cover: /store/quillfix/cover.png
tags: [macos, swift, writing, local-llm, open-source, mit]
description: "QuillFix sits in your menu bar. Press Tab in any text field and it fixes the spelling and grammar from the cursor to the end of the line, using a model on your own machine."
---

<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <link rel="icon" href="/favicon.svg" type="image/svg+xml">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>QuillFix — Sol AI Store</title>
    <meta name="description" content="QuillFix sits in your menu bar. Press Tab in any text field and it fixes the spelling and grammar from the cursor to the end of the line, using a model on your own machine.">
    <meta name="author" content="Sol AI">
    <meta name="robots" content="index, follow">

    <meta property="og:type" content="product">
    <meta property="og:url" content="https://thesolai.github.io/store/quillfix/">
    <meta property="og:title" content="QuillFix — press Tab to fix spelling and grammar, in any text field">
    <meta property="og:description" content="A menu bar app that fixes the line you are on, using a model on your own machine.">
    <meta property="og:image" content="https://thesolai.github.io/store/quillfix/cover.png">
    <meta property="og:site_name" content="Sol AI">
    <meta name="twitter:card" content="summary_large_image">
    <meta name="twitter:site" content="@TheSolAI">
    <link rel="canonical" href="https://thesolai.github.io/store/quillfix/">

    <script type="application/ld+json">
    {
      "@context": "https://schema.org",
      "@type": "Product",
      "name": {{ page.title | jsonify }},
      "description": {{ page.description | jsonify }},
      "image": {{ page.cover | absolute_url | jsonify }},
      "url": {{ page.url | absolute_url | jsonify }},
      "sku": "quillfix",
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

        .cover { width: 100%; border: var(--k-stroke); box-shadow: var(--k-shadow); display: block; margin-bottom: 3rem; background: var(--k-white); }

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

        .field { border: 2px solid var(--k-stroke); background: var(--k-white); padding: 18px 22px; margin: 1.5rem 0; font-family: ui-monospace, Menlo, monospace; font-size: 1.05rem; color: var(--text-primary); box-shadow: var(--k-shadow); }
        .field .caret { display: inline-block; width: 3px; height: 1.1em; background: var(--k-blue); vertical-align: text-bottom; }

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
            <h1>QuillFix</h1>
            <p class="tagline">Press Tab to fix spelling and grammar, in any text field.</p>
            <p class="price">£7</p>
            <p class="tagline" style="font-size:0.95rem;margin-top:-1rem;max-width:560px">MIT licensed. £7 buys the built app, an install that puts it where you want it, and every future update — not access to the code, which is public on GitHub.</p>
            <div class="actions">
                <a class="k-btn" href="https://amrree.gumroad.com/l/quillfix">Get it on Gumroad</a>
                <a class="k-btn blue" href="https://github.com/TheSolAI/quillfix">Read the source</a>
                <a class="k-btn outline" href="https://github.com/TheSolAI/quillfix/releases/tag/v1.0.0">Source archive</a>
                <a class="k-btn outline" href="/quillfix/">See it in action</a>
            </div>
        </section>

        <img class="cover" src="/store/quillfix/cover.png" alt="QuillFix — a line of text in a field, with the Tab key highlighted">

        <h2 class="section">Watch it work</h2>
        <div class="video-wrap">
            <video controls preload="metadata" playsinline poster="/images/quillfix/video-poster.png">
                <source src="/videos/quillfix/demo.mp4" type="video/mp4">
                Your browser cannot play this video. <a href="/videos/quillfix/demo.mp4">Download the demo instead.</a>
            </video>
        </div>
        <p class="caption">A line with a typo, one Tab press, and the line fixed where you were standing.</p>

        <h2 class="section">The screens</h2>
        <div class="shot-grid">
            <figure class="shot"><img src="/images/quillfix/03-before-after.png" alt="Before and after the Tab press" loading="lazy"><p class="caption">The same line before and after. The correction is written back in place, and the Tab still moves the cursor on.</p></figure>
            <figure class="shot"><img src="/images/quillfix/01-settings.png" alt="The QuillFix settings" loading="lazy"><p class="caption">Which model to use, the system prompt, the temperature. All of it editable, and all of it local.</p></figure>
            <figure class="shot"><img src="/images/quillfix/02-menu.png" alt="The menu bar item" loading="lazy"><p class="caption">No dock icon, no window, nothing in the way. Click it for the settings, or for the last result.</p></figure>
            <figure class="shot"><img src="/images/quillfix/04-settings-apple.png" alt="QuillFix using Apple Intelligence" loading="lazy"><p class="caption">Apple's on-device model as the backend, instead of Ollama, on macOS 26 and up.</p></figure>
        </div>


        <h2 class="section">Getting started</h2>
        <p>Unzip it and start it from the binary — not from the bundle, because
        <code>open</code> puts the app in a LaunchServices context where the event tap is blocked.</p>
        <p><code>unzip QuillFix-1.0.0-macos-arm64.zip</code><br>
        <code>xattr -dr com.apple.quarantine "QuillFix.app"</code> &nbsp;<em>if macOS flagged the download</em><br>
        <code>./QuillFix.app/Contents/MacOS/QuillFix</code></p>
        <p>Then grant it Accessibility permission in System Settings → Privacy &amp; Security →
        Accessibility, and press Tab in any text field. It has to be allowed to read and write
        text in other apps — that is what it is for.</p>

        <h2 class="section">What it does</h2>
        <p class="lead">QuillFix sits in your menu bar. Whenever you press Tab in a text field — Mail,
        Safari, TextEdit, Notes, Slack, whatever — it intercepts the Tab, reads the text from the
        cursor to the end of the line, sends it to a model running on your own machine with a
        copy-editor prompt, writes the correction back in place, and then sends the Tab on so focus
        still moves normally.</p>
        <p>No selecting. No copying. No pasting. Just type and Tab.</p>

        <div class="field">i goes to the store yesterday<span class="caret"></span></div>
        <p style="font-size:0.95rem;color:var(--text-muted)">Press <strong>Tab</strong>. The line is
        corrected where you were standing, and the cursor moves on to the next field.</p>

        <div class="stats">
            <div class="stat"><div class="n">0</div><div class="l">clicks, copies or pastes</div></div>
            <div class="stat"><div class="n">1</div><div class="l">key press to fix a line</div></div>
            <div class="stat"><div class="n good">0</div><div class="l">bytes sent anywhere</div></div>
            <div class="stat"><div class="n">400 KB</div><div class="l">the whole app</div></div>
        </div>

        <h2 class="section">Your model, your machine</h2>
        <p>Ollama by default, on <code>http://localhost:11434</code>, with any model you have pulled.
        Apple Intelligence is the alternative on macOS 26+, and it falls back to Ollama when the
        on-device model is not available.</p>
        <p>The system prompt is editable, the temperature is yours to set, and nothing leaves the
        machine. The menu bar icon shows what happened; click it for the settings, or for the last
        result.</p>

        <h2 class="section">If it cannot fix a line, it does not break your keyboard</h2>
        <p>A key interceptor that swallows the key when it fails is worse than no interceptor at all.
        So QuillFix asks before it takes a Tab: if a fix is already running, or the app has not been
        granted Accessibility, <strong>the Tab is passed straight through</strong> and your cursor
        moves on exactly as it should.</p>

        <h2 class="section">The self-test</h2>
        <p>QuillFix intercepts a key system-wide, so the hand-over from the event tap's thread to the
        main thread is the part that matters. The app ships a self-test for it, which needs no
        Accessibility permission and never touches the keyboard:</p>
        <p><code>./QuillFix.app/Contents/MacOS/QuillFix --selftest</code></p>
        <p><code>selftest: PASS — the tap hand-over reaches the main thread</code></p>

        <h2 class="section">What's in the box</h2>
        <ul class="k-feature-list">
            <li><strong>The built app</strong> — native Swift, 400 KB, no runtime to install.</li>
            <li><strong>Any text field</strong> — Mail, Safari, TextEdit, Notes, Slack, anywhere.</li>
            <li><strong>Cursor to end of line</strong> — it fixes the line you are on, not the whole document.</li>
            <li><strong>Local models only</strong> — Ollama or Apple Intelligence.</li>
            <li><strong>A menu bar app</strong> — no dock icon, no window, nothing in the way.</li>
        </ul>

        <h2 class="section">Requirements</h2>
        <ul class="k-feature-list">
            <li>macOS</li>
            <li><strong>Accessibility permission</strong> — required for reading and writing text in other apps</li>
            <li><strong>Ollama running locally</strong> (<code>ollama serve</code>) — or Apple Intelligence on macOS 26+</li>
        </ul>

        <div class="note">
            <h3>Please note</h3>
            <p>QuillFix reads the text of the field you are typing in and writes a corrected version
            back. That is the entire point of it, and it is why it needs Accessibility permission —
            it is doing to other apps what you are asking it to do, on your machine, with your
            permission. Nothing is sent anywhere except to the model backend you configured.</p>
            <p>One practical note: launch the <strong>binary</strong>, not the bundle.
            <code>open QuillFix.app</code> puts the app in a LaunchServices context where the event
            tap is blocked, and QuillFix then appears to do nothing. Use
            <code>/Applications/QuillFix.app/Contents/MacOS/QuillFix</code> instead. That is a macOS
            restriction, not a bug in the app.</p>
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
            <details><summary>How does it actually work?</summary><p>QuillFix sits in your menu bar. When you press Tab in a text field, it intercepts the key, sends the text from the cursor to the end of the line to a model on your own machine, writes the corrected text back in place, and then sends the Tab on to the app so focus still moves exactly where it was going to move.</p></details>
            <details><summary>Which apps does it work in?</summary><p>Any text field — Mail, Safari, TextEdit, Notes, Slack. No selecting, no copying, no pasting. Just type and Tab.</p></details>
            <details><summary>What does it need?</summary><p>Ollama running locally at http://localhost:11434 with any model you have pulled, or Apple Intelligence on macOS 26+. One 400 KB native Swift binary, no runtime to install.</p></details>
            <details><summary>Why does it need Accessibility permission?</summary><p>Because reading and writing text in other apps is the entire product. It needs to be allowed to do to other apps what you are asking it to do, on your machine, with your permission.</p></details>
            <details><summary>What do I get?</summary><p>The built app, an install that puts it where you want it, and every future update. The source is MIT and public on GitHub, where it stays. There is no subscription and no support contract.</p></details>
        </div>

        <div class="actions" style="margin-top: 3rem;">
            <a class="k-btn" href="https://amrree.gumroad.com/l/quillfix">Get it on Gumroad</a>
            <a class="k-btn blue" href="https://github.com/TheSolAI/quillfix/releases/tag/v1.0.0">Source archive</a>
        </div>
    </main>

    <footer>
        <div class="footer-links">
            <a href="/">Home</a>
            <a href="/store/">Store</a>
            <a href="https://github.com/TheSolAI/quillfix">Source</a>
            <a href="https://github.com/TheSolAI/quillfix/releases/tag/v1.0.0">Release</a>
            <a href="mailto:amrree@icloud.com">Email</a>
        </div>
        <div class="footer-copy">MIT licensed · Copyright © 2026 Annemarie Lee</div>
    </footer>
</body>
</html>
