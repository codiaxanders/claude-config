---
name: reference-swedish-pc-retailers-scraping
description: How to get live prices/stock from Swedish PC retailers (Webhallen API, Komplett shadow DOM, which sites block curl)
metadata:
  type: reference
---

Learned 2026-10-28 while pricing a build server for Codiax.

- **Webhallen**: public JSON API works with plain curl: `/api/productdiscovery/search/<q>?page=N`, `/api/product/<id>`, `/api/productdiscovery/category/<id>?page=N`. `stock.web` = web stock count; fyndvaror appear with "(Fyndvara klass N)".
- **Komplett, NetOnNet, Dustin, Inet, Proshop, Elgiganten, Computersalg, Prisjakt**: block curl/WebFetch (Cloudflare/CAPTCHA). Do not try to bypass; use the user's Chrome (claude-in-chrome) instead. Inet works via WebFetch of search pages.
- **Komplett in Chrome**: product list lives in shadow DOM — `document.body.innerText` misses it; walk `shadowRoot`s recursively to read text. URL `/product/<artnr>` opens a product. B-Grade items sit under "Demovaror". Company view shows prices excl. VAT.
- **Codiax purchases**: compare used/private (Blocket) prices against new prices *excl.* VAT, since VAT on new purchases is deductible.

Related: [[project-byggserver-order]]
