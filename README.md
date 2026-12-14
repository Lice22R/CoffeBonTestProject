# CoffeBon Test Project

An educational coffee shop website built with standalone HTML, CSS, and JavaScript.

## GitHub Pages

Publish the `main` branch from `/ (root)` in repository Settings → Pages.

Expected URL: https://lice22r.github.io/CoffeBonTestProject/

Telegram bot: https://t.me/CoffeBonBot

## Demo behavior

Open index.html directly to test the first stage. Bon Barista uses local rules
and the same KB_DATA menu, cart and checkout as the rest of the site.
No inference service or API key is required. A new chat clears preferences
but preserves the cart. Guest confirmation includes the entire cart.

Guest orders, draft and membership stay in the browser. The optional
Telegram /link flow connects one tab to a shared D1 club for up to 24 hours.
Use a new five-minute link for each login. Linked checkout syncs orders and
stamps, excluding guest contact fields. Guest stamps are not merged.
The bot uses a separate Worker and the same catalog and reward rules.

The demo counts drinks in cart line order. Every seventh club drink is free
including add-ons. One reusable cup saves 20 RUB on one paid drink per order.
The pass calculator compares 1–20 base-price drinks without other discounts.
Pass purchases are not simulated. Shop hours are illustrative.
No real orders or payments are processed.

Python bot hosting is separate from GitHub Pages. Bot credentials and databases
must remain outside this repository.

## Online chat

https://lice22r.github.io/BonBarista/ is the independent chat demo.
Run python3 build_barista.py after changing index.html and publish the
generated ../BonBarista/index.html in its own Pages repository.
Both sites share browser storage under the same origin. Use fictional data.

The online version sends complex questions, allowed item IDs and the
selected item ID to the Cloudflare Worker when the AI checkbox is checked.
The chat falls back to local rules when inference fails. Opening a file
directly disables inference. For integration testing use localhost:8000.
