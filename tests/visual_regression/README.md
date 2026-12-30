# WEB-025 visual checks and WEB-019 inventory

Run at the repository root with the existing Python Playwright installation,
Chromium and Git history including c35d92455b48f8e7c08a3089702cd603c5fd3ee5.
No server, network access, package installation or generated baseline is needed.

```sh
python3 -B tests/visual_regression/check.py
python3 -B tests/visual_regression/test_check.py -v
python3 -B tests/visual_regression/check.py --browser
python3 -B tests/visual_regression/check.py --strict --browser
```

- Default preflight compares static cards, titles, descriptions, links, metadata,
  project translations and hook counts to the pinned Git snapshot. Each successful
  mode also runs the WEB-030 checker and unittest discovery. Failures exit nonzero
  and stop subsequent steps. A shallow checkout missing the snapshot cannot pass.
- The fixture command generates disposable canvas WebPs and minimal HTML in a
  temporary directory. It tests the strict path and rejects malformed files,
  incorrect dimensions, excessive bytes, unsafe paths and broken attributes.
  Fixture success does not certify production artwork.
- Browser mode checks the two listings and all article pages at 320/375/430/768/1024/1280/1920 by 900,
  both themes and TR/EN/DE for overflow and heading integrity. Per language
  and theme it exercises search, keyboard filters, sort focus and six orders,
  mobile TOC, end progress, language/theme persistence and announcements.
- Strict mode requires the integrated #21 candidate including real alt dictionaries.
  It must fail on the original snapshot. It checks all original and supplemental blog covers and 9 project WebPs,
  exact dimensions, budgets, distinct bytes and all rendered references per
  language at 375 px. Use canonical local paths, including ../assets/ on articles
  or /assets/ anywhere. Card media use .card-cover and .project-media. Article
  images follow the h1 outside .content. Static fallback alt must be nonempty.
  Original assets use common dictionaries. Added posts use the approved original alt in additions.json.
- Playwright intercepts HTTP requests and serves site.invalid from the checkout.
  External resources are blocked. URL preservation does not prove reachability.
  Public HEAD results are reported separately in #22. Review licensing, scene
  accuracy, meaningful translations, image failure fallback, contrast, full
  keyboard journeys, PDF actions and physical devices in final integration QA.
