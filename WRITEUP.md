# Bellhaven CRM Ownership Sync: Writeup

**Mehak Saini** | Time spent is given in the submission form (August: about 5 hours, plus the December work)

I first built this in August for an earlier round of this exercise. For this CRM copy I re-ran it, found something it had missed, and improved it.

**Why it matters.** A wrong parent sends billing to the wrong company. Moving an account that still owes money can break collections, and merging a sold facility switches off the new owner's record. So nothing changes without a person approving it.

**Result.** 35 communities checked against 121 accounts, 27 proposals: 4 accounts moved to Bellhaven (2 also renamed), 7 renamed only, 2 handled with the CHOW rule, 4 missing accounts created, 7 duplicates marked Inactive, and 3 flagged Needs Review. The CRM now has 127 accounts, all 35 communities sit under Bellhaven, and a re-run gives 0 proposals.

**Matching.** Street address plus zip comes first, after making both sides look the same ("Northwest"/"NW", "Pike"/"Pk"). If that fails, I use city, state and name similarity (0.86 or higher). Scores from 0.60 to 0.86 only go to a person for review. I do not match on phone, because the website and CRM show different numbers for the same facility.

**Judgment calls**
- **Tiffin and Marietta** have revenue and unpaid AR, so the SOP applies: a new account under Bellhaven, the old one left as is, linked with `chow_current_account`.
- **Findlay** is on the home page but missing from the website directory, so a scraper that reads only the directory never sees it. It has $22,000 revenue and zero AR, so it is re-parented directly.
- **Sandusky** has two accounts at one address and is not on the website. That looks like a sale, not a duplicate, so I flag it as Needs Review.
- **Duplicates** are found by address, not name. The record with the most revenue survives, then the one already under Bellhaven.

**Changed in December**
- The scraper also follows community links on the home and About pages. This is how Findlay was found.
- The run stops before writing proposals if the website shows over 20% fewer communities than the last good run.
- A failed CRM write is no longer saved as "decided".
- In a CHOW, the old account gets only `chow_current_account`. August also added a note.
- New accounts use the CRM's own care type wording.

**How I used AI.** I used Claude as a coding and checking partner. It helped write the code and tests, and checking the August version with it brought up the missing Findlay page. The decisions stayed with me: I ran the pipeline, reviewed the evidence, approved or rejected each proposal, and checked the final CRM.

**What I would do next.** Auto-approve exact single-address matches so people only see unclear ones, fix wrong addresses (Portsmouth has a wrong zip, Ashtabula has a PO box), and confirm ownership with a second source such as state licensing data.
