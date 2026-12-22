# Bellhaven CRM Ownership Sync

**Mehak Saini**

Time spent: about 5 hours in August, plus about 1.5 hours in December

I first built this tool in August for an earlier round. This time I ran it again on the new CRM copy, found a community it had missed, and made it better.

## What it does

The tool reads the Bellhaven website, compares it with the CRM, and suggests fixes. I look at the evidence and approve or reject each one. Nothing changes in the CRM without approval.

## What I found

The website has 35 communities and the CRM had 121 accounts. The tool suggested 27 fixes:

- 11 accounts had the wrong parent or an old name
- 4 communities were missing, so I added them
- 7 were duplicates, so I marked them Inactive
- 2 needed the change of ownership rule
- 3 were not on the website, so I marked them Needs Review

The CRM now has 127 accounts, and all 35 communities are under Bellhaven. When I run the tool again, it finds nothing left to fix.

## How I matched accounts

I match on street address and zip first, because names change but addresses usually don't. If that doesn't work, I compare city, state and name. If the match is weak, a person has to check it. I don't use phone numbers, because they are often different on the website and in the CRM.

## The tricky ones

Tiffin and Marietta still owe money, so I did not move them. I kept the old accounts, created new ones under Bellhaven, and linked them.

Findlay is on the home page but not in the community list, so it was easy to miss. It owes nothing, so I moved it directly under Bellhaven.

Sandusky has two accounts at the same address and is not on the website. It looks like it was sold, so I marked it for review and did not treat it as a duplicate.

## What I improved this time

The tool now checks the home page and About page too. It also stops if the website suddenly shows over 20% fewer communities, because that probably means something is broken. If the CRM does not accept a change, the tool keeps it in the list so it is not lost.

## How I used AI

I used Claude to help write and test the code, and to check my August version. That check is how the missing Findlay page came up. I ran the tool, reviewed the evidence, and made the final decisions.

## What I would do next

I would auto-approve the very clear matches, so people only spend time on the unclear ones. I would also fix wrong addresses in the CRM and use a second source, like state licensing records, to confirm who owns each community.
