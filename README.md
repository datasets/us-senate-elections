How often is a Senate seat really up for grabs? Less often than election-night coverage suggests. Of 841 contested Senate general elections from 1976 to 2024 that can be measured, only 146, about one in six, had a gap of less than 5 points between the top two candidates, and 379, almost half, had a gap of 20 points or more. (These are general-election gaps; where a runoff followed, it is a separate round.) This dataset has the votes for every candidate in MIT's file of Senate elections in that period, state by state, with the leader's margin in each race.

## What stands out

- **Close races are rare.** About six Senate general elections a cycle have a top-two gap under 5 points, out of the 33 to 37 on the ballot. The median gap is about 17 points.
- **1980 was the exception.** Thirteen general elections had a top-two gap under 5 points as Republicans took the Senate with Reagan; no cycle since has had more than 10.
- **The closest of all.** In Minnesota in 2008 Al Franken led Norm Coleman by 312 votes out of 2.9 million (0.01 points), after a recount. Harry Reid (Nevada, 1998) and Maria Cantwell (Washington, 2000) both won by under 0.1 points (Reid by 401 votes in MIT's count, 428 after Nevada's recount).
- **Georgia's runoffs.** In January 2021 Jon Ossoff and Raphael Warnock won both of Georgia's seats in runoffs, by 1 and 2 points, giving Democrats control of the Senate.

## Data

- `data/close-races-by-year.csv`: for each election year, how many contested general elections there were (leaving out the four flagged below), how many had a top-two gap under 5 points and of 20 or more, and the median margin.
- `data/senate-races.csv`: one row per race and round with the total vote, the leader and runner-up with their party and share, the margin between them and a note where the source can't give a valid margin.
- `data/senate-candidates.csv`: votes for every candidate on every ballot line, as in the source (3,945 rows).

## Method

- **Margins** are the leader's votes minus the runner-up's, as a share of all votes cast, in percentage points (from the vote counts, so it can differ by 0.01 from the difference of the rounded shares). Votes for a candidate on several ballot lines (as in New York) are added together first, and the candidate's party is that of their main line. Unnamed scattered votes count in the total but not as a candidate.
- **Rounds.** The November election and, where one was held and is in the source, the runoff each get a row: Georgia 1992, 2008, 2021 (for 2020) and 2022. In 1992 Wyche Fowler led in November but Paul Coverdell won the runoff. MIT codes Georgia's 1992 and 2008 November votes as "pre" and their runoffs as "gen"; they are relabelled here.
- **Left out of the summary.** Four races are kept but flagged, because the source can't give a valid margin: Louisiana 2002, 2014 and 2016, where MIT's rows mix November and December runoff votes (and two 2014 runoff counts carry a stray leading 1), and Alaska 2022, which used ranked-choice voting and has only first choices in the source. Twelve uncontested races (one vote in the source, or a single named candidate) have no margin. In top-two states (California, Washington) the runner-up can be of the same party as the winner.
- **Coverage.** MIT's file has 1976 to 2024 but not every special election: Alabama's December 2017 special is missing.
- **Parties** are MIT's simplified party (Democrat, Republican, Libertarian, Other). Independents such as Bernie Sanders and Angus King are Other, and so are a few candidates whose party is missing in the source (in Wyoming 2020 and Alaska 2022).
- **Counts** are official returns from the Clerk of the House, and for recent years from state election sites; some counts from 2018 on are marked unofficial.

## Source and licence

MIT Election Data and Science Lab, 2017, [U.S. Senate statewide 1976–2024](https://doi.org/10.7910/DVN/PEJ5QU), Harvard Dataverse, version 8.0, retrieved 12 December 2026 (checksums in `archive/PROVENANCE.md`).

Licence: [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/). Please cite: MIT Election Data and Science Lab, U.S. Senate statewide 1976–2024, Harvard Dataverse, doi:10.7910/DVN/PEJ5QU.

This is a frozen snapshot of version 8.0. MIT updates the Dataverse file after elections.
