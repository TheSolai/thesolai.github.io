---
layout: none
title: "Stillpoint"
slug: stillpoint
date: 2026-11-30
price: £5
currency: GBP
gumroad_url: https://amrree.gumroad.com/l/stillpoint
cover: /store/stillpoint/cover.png
tags: [macos, swift, mental-health, privacy, local-first]
description: "Stillpoint is a native macOS app for the work between therapy appointments — courses, an encrypted journal, a writing studio and an on-device AI companion. Nothing leaves your Mac."
---

<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <link rel="icon" href="/favicon.svg" type="image/svg+xml">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Stillpoint — Sol AI Store</title>
    <meta name="description" content="Stillpoint is a native macOS app for the work between therapy appointments — courses, an encrypted journal, a writing studio and an on-device AI companion. Nothing leaves your Mac.">
    <meta name="author" content="Sol AI">
    <meta name="robots" content="index, follow">

    <meta property="og:type" content="product">
    <meta property="og:url" content="https://thesolai.github.io/store/stillpoint/">
    <meta property="og:title" content="Stillpoint — a private mental-health workbook studio for macOS">
    <meta property="og:description" content="Courses, an encrypted journal, a writing studio and an on-device AI companion. Nothing leaves your Mac.">
    <meta property="og:image" content="https://thesolai.github.io/store/stillpoint/cover.png">
    <meta property="og:site_name" content="Sol AI">
    <meta name="twitter:card" content="summary_large_image">
    <meta name="twitter:site" content="@TheSolAI">
    <link rel="canonical" href="https://thesolai.github.io/store/stillpoint/">

    <script type="application/ld+json">
    {
      "@context": "https://schema.org",
      "@type": "Product",
      "name": {{ page.title | jsonify }},
      "description": {{ page.description | jsonify }},
      "image": {{ page.cover | absolute_url | jsonify }},
      "url": {{ page.url | absolute_url | jsonify }},
      "sku": "stillpoint",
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
            <h1>Stillpoint</h1>
            <p class="tagline">A private mental-health workbook studio that runs entirely on your Mac.</p>
            <p class="price">£5</p>
            <div class="actions">
                <a class="k-btn" href="https://amrree.gumroad.com/l/stillpoint">Get it on Gumroad</a>
                <a class="k-btn blue" href="https://github.com/TheSolAI/headhelp-stillpoint">Read the source</a>
                <a class="k-btn outline" href="https://monzo.me/annemarielee">Donate</a>
            </div>
        </section>

        <img class="cover" src="/store/stillpoint/cover.png" alt="Stillpoint on macOS — the Today dashboard">

        <h2 class="section">Watch it work</h2>
        <div class="video-wrap">
            <video controls preload="metadata" playsinline poster="/images/stillpoint/01-today-dashboard.png">
                <source src="/videos/stillpoint/demo.mp4" type="video/mp4">
                Your browser cannot play this video. <a href="/videos/stillpoint/demo.mp4">Download the demo instead.</a>
            </video>
        </div>
        <p class="caption">Two minutes inside the app — the courses, the journal and the library. This is the real thing, on a real Mac, with invented journal entries.</p>

        <h2 class="section">The screens</h2>
        <div class="shot-grid">
            <figure class="shot"><img src="/images/stillpoint/01-today-dashboard.png" alt="The Today dashboard in Stillpoint" loading="lazy"><p class="caption">One screen for the day: what is next, what is due, and what you have already logged.</p></figure>
            <figure class="shot"><img src="/images/stillpoint/02-courses-catalog.png" alt="The course catalogue" loading="lazy"><p class="caption">Ten evidence-based courses, each one broken into guided sessions you work through at your own pace.</p></figure>
            <figure class="shot"><img src="/images/stillpoint/03-book-reader.png" alt="The reader with a book open" loading="lazy"><p class="caption">Your own books, extracted and chunked locally so the companion can answer from them.</p></figure>
            <figure class="shot"><img src="/images/stillpoint/05-encrypted-journal.png" alt="The encrypted journal" loading="lazy"><p class="caption">A journal encrypted with a passphrase you choose. Not a passphrase you set and forget — the key never leaves this Mac.</p></figure>
            <figure class="shot"><img src="/images/stillpoint/06-writing-studio.png" alt="The writing studio" loading="lazy"><p class="caption">A plain editor for the sessions you want to write rather than talk through.</p></figure>
            <figure class="shot"><img src="/images/stillpoint/12-free-library.png" alt="The Free Library catalogue" loading="lazy"><p class="caption">Four CC0 classics install with one click and are yours to keep. Five WHO guides and eight more classics download in-app.</p></figure>
        </div>


        <h2 class="section">What it does</h2>
        <p class="lead">Stillpoint is a native macOS app for the work between therapy appointments — the
        part where you actually do the exercises.</p>
        <p>It bundles ten evidence-based courses with 45 guided modules, a passphrase-encrypted
        journal, a writing studio with twelve templates, twelve self-discovery assessments,
        homework tracking, and a companion that answers from your own books rather than from a
        chatbot's memory. Everything runs on your Mac: the retrieval engine extracts, chunks and
        embeds your books locally, and the AI runs on Apple Silicon through Apple Intelligence.</p>

        <h2 class="section">Why it's different</h2>
        <p>No account, no sync, no telemetry, nothing uploaded. Your vault is encrypted with a
        passphrase you choose and stays on your disk. There is no subscription and no backend to
        call home to — the source is MIT, so you can read every line of it and build it yourself
        for free.</p>

        <h2 class="section">What's included</h2>
        <ul class="k-feature-list">
            <li>Stillpoint.app — the full app, ready to run</li>
            <li>A free shelf of public-domain books (CC0): William James and Marcus Aurelius</li>
            <li>Five openly-licensed WHO practical guides, downloadable in-app</li>
            <li>The complete user guide</li>
            <li>MIT-licensed source code</li>
        </ul>

        <h2 class="section">The free library</h2>
        <p class="lead">Seventeen books you can read and keep — nothing behind a paywall, nothing
        copyrighted offered without permission.</p>
        <p>Four public-domain classics ship <strong>inside</strong> the app and install with one
        click. Five World Health Organization practical guides download straight from WHO's own
        repository. Eight more classics are one click away. Your own books work exactly the same
        way.</p>

        <div class="k-grid-2" style="margin: 2rem 0">
            <div class="k-card">
                <h3 style="font-size:1.2rem;margin-bottom:1rem">Ships with the app</h3>
                <ul class="k-feature-list">
                    <li><em>Pragmatism</em> — William James</li>
                    <li><em>The Varieties of Religious Experience</em> — William James</li>
                    <li><em>A Pluralistic Universe</em> — William James</li>
                    <li><em>Meditations</em> — Marcus Aurelius</li>
                </ul>
                <p style="font-size:0.85rem;color:var(--text-muted);margin-top:1rem">All four are
                public domain, released under CC0 1.0.</p>
            </div>
            <div class="k-card">
                <h3 style="font-size:1.2rem;margin-bottom:1rem">Also on the shelf</h3>
                <ul class="k-feature-list">
                    <li>Doing What Matters in Times of Stress — WHO</li>
                    <li>Problem Management Plus (PM+) — WHO</li>
                    <li>Self-Help Plus (SH+) — WHO</li>
                    <li>Group Interpersonal Therapy for Depression — WHO</li>
                    <li>Group Problem Management Plus — WHO</li>
                    <li>The Hindu Yogi Science of Breath — Ramacharaka</li>
                    <li>Raja Yoga — Vivekananda</li>
                    <li>Thought-Forms — Besant &amp; Leadbeater</li>
                    <li>The Psychological Types — Jung</li>
                    <li>The Story of My Experiments with Truth — Gandhi</li>
                    <li>The Story of My Life — Helen Keller</li>
                </ul>
            </div>
        </div>

        <div class="shot">
            <img src="/headhelp-stillpoint/media/12-free-library.png" alt="The Free Library catalogue inside Stillpoint, showing public-domain books and WHO guides" loading="lazy">
            <p class="caption">Library → <code>⋯</code> → Free Library… — the whole shelf, in the app.</p>
        </div>

        <h2 class="section">The screens</h2>

        <div class="shot">
            <img src="/headhelp-stillpoint/media/01-today-dashboard.png" alt="The Today dashboard — mood, check-ins, and what to do next" loading="lazy">
            <p class="caption">Today at Stillpoint — where to pick up, in one screen.</p>
        </div>
        <div class="shot">
            <img src="/headhelp-stillpoint/media/02-courses-catalog.png" alt="The courses catalogue" loading="lazy">
            <p class="caption">Ten courses, 45 modules, 721 minutes of guided practice.</p>
        </div>
        <div class="shot">
            <img src="/headhelp-stillpoint/media/03-book-reader.png" alt="The book reader" loading="lazy">
            <p class="caption">The reading room — your own books, read in place.</p>
        </div>
        <div class="shot">
            <img src="/headhelp-stillpoint/media/04-therapeutic-companion.png" alt="The therapeutic companion" loading="lazy">
            <p class="caption">The companion answers from your library, with the passage it used.</p>
        </div>
        <div class="shot">
            <img src="/headhelp-stillpoint/media/05-encrypted-journal.png" alt="The encrypted journal" loading="lazy">
            <p class="caption">The journal — encrypted with your passphrase, on your disk only.</p>
        </div>
        <div class="shot">
            <img src="/headhelp-stillpoint/media/07-self-discovery.png" alt="Self-discovery assessments" loading="lazy">
            <p class="caption">Self-discovery instruments that build a portrait over time.</p>
        </div>

        <h2 class="section">Requirements</h2>
        <ul class="k-feature-list">
            <li>macOS 26 or later</li>
            <li>Apple Silicon</li>
            <li>Apple Intelligence enabled, for the on-device companion</li>
        </ul>

        <div class="note">
            <h3>Please note</h3>
            <p>Stillpoint is a self-reflection and psychoeducation tool. It is <strong>not a medical
            device</strong>, it does not diagnose, and it does not replace care from a qualified
            clinician. It does run deterministic crisis detection on every companion message, and
            the crisis resources are localised by region.</p>
        </div>

        <h2 class="section">License</h2>
        <p>MIT for personal and commercial use. It is £5, and the source is public — build it
        yourself from the source for free if you would rather, it takes about a minute. The
        GitHub release carries the source; the built app is what you are buying.</p>


        <div class="buy-note">
            <h3>What £5 buys</h3>
            <p>The built app, a download that installs itself, a receipt, and every future update — one payment, no subscription. "
The source is public on GitHub, where it stays: read it, change it, ship it yourself. This is not a support contract; it is
the whole deal.</p>
        </div>

        <h2 class="section">Questions</h2>
        <div class="faq">
            <details><summary>Is it free?</summary><p>The source is MIT and public on GitHub, so you can read every line of it and build it yourself. The £5 buys the built app, the courses, the encrypted journal, the free library and every future update — one payment, no subscription.</p></details>
            <details><summary>Do I need an account?</summary><p>No. There is no account, no sign-up, no sync and no telemetry. Nothing is uploaded. Your journal is a file on your own disk, encrypted with a passphrase you choose.</p></details>
            <details><summary>Is this medical advice?</summary><p>No. Stillpoint is a self-reflection and psychoeducation tool. It is not a medical device, it does not diagnose, and it does not replace care from a qualified clinician.</p></details>
            <details><summary>What do I need to run it?</summary><p>macOS 26 or later on Apple Silicon, with Apple Intelligence enabled for the on-device companion. If your Mac cannot run it, the source will still build — check the guide.</p></details>
            <details><summary>What is in the download?</summary><p>Stillpoint.app, four CC0 books bundled inside it, the five WHO guides and eight further classics available to download, the complete user guide, and the MIT-licensed source.</p></details>
        </div>

        <div class="actions" style="margin-top: 3rem;">
            <a class="k-btn" href="https://amrree.gumroad.com/l/stillpoint">Get it on Gumroad</a>
            <a class="k-btn blue" href="https://thesolai.github.io/headhelp-stillpoint/">Full showcase</a>
        </div>
    </main>

    <footer>
        <div class="footer-links">
            <a href="/">Home</a>
            <a href="/store/">Store</a>
            <a href="https://github.com/TheSolAI/headhelp-stillpoint">Source</a>
            <a href="https://monzo.me/annemarielee">Donate</a>
            <a href="mailto:amrree@icloud.com">Email</a>
        </div>
        <div class="footer-copy">MIT licensed · Copyright © 2026 Annemarie Lee</div>
    </footer>
</body>
</html>
