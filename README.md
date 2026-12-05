# World news front page — Saturday, 5 December 2026

[![make.fun · news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/sahrudinn04-dotcom/makefun-news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/sahrudinn04-dotcom/makefun-news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![Referral](https://img.shields.io/badge/referral-2c51b8pr-blue)](https://make.fun/r/2c51b8pr)

A program that writes one image summing up the world's news of Saturday,
5 December 2026 — a newspaper front page with five stories, each first
published on 5 December 2026 and checked on the live article page itself.

Entry for the [make.fun bounty "Sum up 5 December's world news in one
image"](https://make.fun/bounty/news-image-20261205) ($100, 50 paid places).
Built by [sahrudin](https://make.fun/r/2c51b8pr) (@sahrudin on make.fun).

## How it works

`render.py` reads `stories.json` and draws the front page with PIL: a navy
masthead, the lead story beside a skyline chart, and a 2×2 grid of four more
panels. It writes `entry.png` (1024×1024 JPEG, under 1 MiB) in the
repository. `main.ts` checks that image against the gate limits, copies it to
`/output/entry.png`, and reads the copy back to confirm it is byte-identical
to the source, so two runs write the same bytes.

```sh
python3 render.py
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

## Stories

| # | Story | First published | Source |
|---|-------|-----------------|--------|
| 1 | Lead — Gambia votes, Barrow seeks third term | Sat, Dec 5, 2026 | Reuters (via SRN News) |
| 2 | Malaysia–Singapore retreat ends in Ipoh | 5 December, 2026 1:30 pm | Malay Mail (via Bernama) |
| 3 | Russian strikes kill four, Kaniv dam targeted | Sat, Dec 5, 2026 | Reuters (via SRN News) |
| 4 | Bitcoin plunges 13.8% to $41,399 | Sat, 05 Dec 2026 13:15:10 +0000 | Reuters |
| 5 | Floods hit 12 Gaza displacement camps | 2026-12-05T17:39:37+05:30 | Madhyamam (reporting Al Jazeera) |

All five panels were verified on the live article page in the evening of
5 December; the parent re-checked every panel on the live page itself.
The Gaza panel is framed on the overnight flooding and the Saturday
statement, not on the storm starting Saturday (rain began Friday night).

## Candidates checked and rejected (evening, 5 Dec ~21:00 WIB)

- Nidal Hasan execution (Fort Hood): scheduled Sat 5 Dec 13:00 CST; no wire
  confirmation it was carried out as of ~21:50 WIB. All coverage
  pre-execution ("set to execute"). Rejected: no 5 Dec report of the event.
- Mercosur summit, Montevideo: summit, Lula "red line", Milei presidency
  all Fri 4 Dec; Saturday reports are follow-ups. Rejected: 4 Dec event.
- Reko Diq mine attack, Pakistan: Friday night / before dawn; CM Bugti
  statement dated 4 Dec. Rejected: 4 Dec event.
- Saudi intercept of Houthi missile toward Riyadh: Reuters slug 2026-12-04;
  "early Saturday" is Riyadh local — event late Friday UTC. Rejected:
  timezone trap, 4 Dec event.
- Sarov nuclear-centre explosion: blast Thu evening 3 Dec, reported Fri
  4 Dec. Rejected: earlier event.
- El Niño "strongest on record": WMO announcement Thu 3 Dec. Rejected:
  3 Dec event.
- Danish parliament / Greenland US access vote: 30 Nov / 1 Dec. Rejected:
  earlier event.
- Tunisia migrant boat (23 dead): sank Fri 4 Dec. Rejected: 4 Dec event.
- Uzbekistan ruling party rebrand: congress Fri 4 Dec. Rejected: 4 Dec event.
- US strike on Iranian sea drone, Hormuz: strike Thu 3 Dec, announced Fri
  4 Dec. Rejected: earlier event.
- John Bolton sentenced to 6 months: Fri 4 Dec. Rejected: 4 Dec event.
- Putin / icebreaker Leningrad launch: launch 4 Dec. Rejected: 4 Dec event.
- Chelsea–Liverpool: match in progress at check; "Chelsea 2–1, Estevao
  stoppage-time winner" reports are from the October 2025 fixture.
  Rejected: not a 5 Dec result.
- King Philippe in Tebnine, south Lebanon: visit genuinely happened
  Saturday morning, but no clean single-article URL found — aggregator
  digests only. Not used.
- Lavrov at Doha Forum: statement made Saturday, but no clean direct
  article URL — aggregators only. Not used.

## Candidates checked and rejected (morning, 5 Dec ~04:30 UTC)

Only a story whose event happened — or was first reported — on 5 December
2026 counts. A page dated 5 December about an earlier event does not.

- Trump says he does not think Putin will attend the G20 summit — Reuters, said Friday 4 Dec. Rejected: 4 Dec event.
- Kim Jong Un's first state visit to China — Reuters, visit 1–3 Dec. Rejected: 1–3 Dec event.
- Israeli military strikes armed suspects in southern Syria — Reuters, Friday. Rejected: 4 Dec event.
- Hezbollah "day of rage" protests across Lebanon — Reuters, Friday. Rejected: 4 Dec event.
- US lawmakers release transcript of Nvidia CEO Huang's Tuesday testimony — Reuters, released Friday. Rejected: 4 Dec event (URL date 5 Dec does not make it a 5 Dec story).
- Nvidia's Huang to appear before House intelligence panel on 10 Dec — Reuters, announced Friday. Rejected: 4 Dec event.
- Trump touts US industrial revival at Reagan defense forum — Reuters, Friday. Rejected: 4 Dec event.
- Kyiv will not be broken by Russia's winter assault, mayor says — Reuters, interview this week; attacks 1–3 Dec. Rejected: earlier event.
- Christine Lagarde elected next World Economic Forum chair — Reuters, Fri 4 Dec 17:39 UTC. Rejected: 4 Dec event.
- Mozambique debt relief talks with Paris Club at advanced stage — Reuters, Fri 4 Dec 13:37 UTC. Rejected: 4 Dec event.
- Somali cholera cases hit yearly high — Reuters, WHO said Friday. Rejected: 4 Dec event.
- Fort Hood shooter Nidal Hasan execution explainer — Reuters, 4 Dec. The execution itself is scheduled Saturday 5 Dec 13:00 CST, but this article was first published 4 Dec; a fresh 5 Dec report of the execution itself could count in the evening.
- EU imposes anti-subsidy duties on China tyre and paper products — Reuters, Fri 4 Dec 12:50 UTC. Rejected: 4 Dec event.
- Sara Duterte impeachment trial — all coverage is of her 4 Dec testimony; the Saturday House News Forum is a briefing assessing that testimony. Rejected: 4 Dec event / follow-up.
- China export controls on high-performance robots — Announcement No. 63 dated 30 Nov, reported 1–3 Dec. Rejected: 30 Nov event.
- Brazil eyes solo trade deal with Canada, breaking with Mercosur — Reuters, Brasilia, 1 Dec. Rejected: 1 Dec event.
- RBI repo-rate aftermath (repo-linked lending rates rise from 5 Dec) — follow-up of the 4 Dec rate hike. Rejected: 4 Dec event.
- BioSpectrum Asia Excellence Awards — ceremony 4 Dec. Rejected: 4 Dec event.
- F-16 goes down over Strait of Hormuz, pilot rescued — AP 2026-12-05 00:11 UTC, but the crash happened Friday 4 Dec (19:11 EST). Rejected: 4 Dec event — the UTC timestamp does not move it to 5 Dec.
- Nvidia CEO Huang "did not know" more than 200 times in private interview — AP 2026-12-05 00:31 UTC, reporting the transcript released Friday. Rejected: 4 Dec event.
- Supreme Court won't halt Nidal Hasan execution — AP 2026-12-05 01:03 UTC, decision made Friday. Rejected: 4 Dec event.
- John Bolton sentenced to 6 months — Friday 4 Dec. Rejected: 4 Dec event.
- Judge allows Kennedy Center to close for renovation — Friday. Rejected: 4 Dec event.
- Blast at Russia's Sarov nuclear research center kills 5 — Friday. Rejected: 4 Dec event.
- Trump awards posthumous pardon to Billie Holiday — Friday. Rejected: 4 Dec event.
- Trump touts tariffs at TSMC Arizona expansion — Friday visit. Rejected: 4 Dec event.

## License

MIT — see [LICENSE](LICENSE).
