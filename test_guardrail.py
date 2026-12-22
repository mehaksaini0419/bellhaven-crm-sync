"""Tests for the scrape-drop guardrail. Offline: uses a temp database."""
import os, tempfile
import config
import store

_tmp = tempfile.mkdtemp()
config.DATA_DIR = _tmp
config.DECISIONS_DB = os.path.join(_tmp, "decisions.db")

_passed = _failed = 0
def check(label, got, want):
    global _passed, _failed
    ok = got == want
    _passed += ok; _failed += (not ok)
    print(("  ok   " if ok else "  FAIL ") + label + ("" if ok else f"  (got {got!r}, want {want!r})"))

D = config.MAX_SCRAPE_DROP
print("GUARDRAIL")
check("first run (no history) passes", store.scrape_drop_problem(34, None, D), None)
check("same count passes", store.scrape_drop_problem(34, 34, D), None)
check("small drop (34 -> 28) passes", store.scrape_drop_problem(28, 34, D), None)
check("just over the limit (34 -> 27) is blocked", store.scrape_drop_problem(27, 34, D) is not None, True)
check("big drop (34 -> 20) is blocked", store.scrape_drop_problem(20, 34, D) is not None, True)
check("empty scrape (34 -> 0) is blocked", store.scrape_drop_problem(0, 34, D) is not None, True)
check("growth passes", store.scrape_drop_problem(40, 34, D), None)
check("looser limit lets a big drop through", store.scrape_drop_problem(20, 34, 0.50), None)

print("HISTORY")
check("empty db has no last count", store.last_scrape_count(), None)
store.save_scrape_count(34)
check("remembers 34", store.last_scrape_count(), 34)
# a blocked run must not save its count, so the baseline stays at 34
if store.scrape_drop_problem(5, store.last_scrape_count(), D):
    pass
check("baseline unchanged after a blocked run", store.last_scrape_count(), 34)
store.save_scrape_count(36)
check("newest good run wins", store.last_scrape_count(), 36)

print("SCRAPER")
from bs4 import BeautifulSoup
import scraper
_pages = {
    "/communities?page=1": '<a href="/communities/a">A</a><a href="/communities/b">B</a>',
    "/": '<a href="/communities">All</a><a href="/communities/findlay">New!</a><a href="/communities/a">A</a>',
    "/about": "<p>no links</p>",
}
scraper._soup = lambda url: BeautifulSoup(_pages[url.replace(config.SITE, "")], "html.parser")
check("finds a community linked only from the home page, without repeats",
      scraper._listing_slugs(), ["/communities/a", "/communities/b", "/communities/findlay"])

print("CARE TYPE")
import matcher
check("rehab maps to Skilled Nursing",
      matcher.crm_care_type({"care_offerings": ["Short-Term Rehabilitation", "Nursing"]}), "Skilled Nursing")
check("memory support maps to Memory Care",
      matcher.crm_care_type({"care_offerings": ["Memory Support"]}), "Memory Care")
check("assisted living is unchanged",
      matcher.crm_care_type({"care_offerings": ["Assisted Living"]}), "Assisted Living")

print(f"\n  {_passed} passed, {_failed} failed")
raise SystemExit(1 if _failed else 0)
