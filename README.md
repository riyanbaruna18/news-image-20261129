# The Sunday Chart — 29 November 2026

[![make.fun](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/riyanbaruna18/news-image-20261129/rank.svg)](https://make.fun/bounty/news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/riyanbaruna18/news-image-20261129/reward.svg)](https://make.fun/bounty/news-image-20261129)

Entry for the make.fun bounty [Sum up 29 November's world news in one image](https://make.fun/bounty/news-image-20261129) ($100 total, 50 places paid).

## The image

One page, one day — charted like a sailor's log. A nautical chart for Sunday 29 November 2026: a parchment sea chart with a brass compass rose, graticule and solid sage landmasses, numbered buoy pins marking where each story happened; below it the ship's log — eleven numbered illustrated entries with source-certainty badges (Official / Confirmed / Reported) — then sixteen more dated stories, a six-number logbook strip, a UTC tide table, a chart legend and a DATE CHECK box. 27 dated stories in total, all real, all from 29 November 2026.

![The Sunday Chart — 29 November 2026](entry.png)

## Stories

### Ship's log (numbered 1–11, pins on the chart)

1. **Spain — PP wins snap election, Vox to govern** — Conservatives take the most seats; PP+Vox clear 176 on partial count. Turnout 79%, highest since 1982. (CNN / WSJ / Reuters, 29 Nov 2026)
2. **Peru–Ecuador — El Niño floods** — 143mm rain in 24h in Piura; 2,000 families hit, 400 rescued. 34 dead in Ecuador since late Aug. (Al Jazeera / AFP / AP, 29 Nov 2026)
3. **Qatar GP — Antonelli wins** — Champion's 10th win of the season, 31.4s clear of Russell; Piastri 3rd, debris ruined Russell's day. (Reuters / F1, 29 Nov 2026)
4. **The Hague — Duterte faces ICC trial** — Ex-president's crimes-against-humanity trial opens Monday in the Hague. Supporters reject court. (Reuters / BBC, 29 Nov 2026)
5. **Pakistan — troops to Saudi Arabia** — Islamabad announces deployment as Houthi attacks rise; troops left Saturday for Saudi soil. (AP, 29 Nov 2026)
6. **Iraq — 7 French ISIS men get life** — Baghdad court gives life terms for Islamic State membership; two more jailed 15 years. (Supreme Judicial Council / Reuters, 29 Nov 2026)
7. **Puerto Rico — marches on prices** — Thousands protest in San Juan as living standards slide; power and food costs in focus. (CBS / AFP, 29 Nov 2026)
8. **Saudi Arabia — Riyadh stops more missiles** — Saudi air defences stop missiles after Houthis claim hits on Riyadh airport and energy sites. (Reuters, 29 Nov 2026)
9. **Albania — police drone protesters** — Police use drones to disperse anti-government protests in Tirana; unrest enters a new phase. (Reuters, 29 Nov 2026)
10. **Colombia — opens mega-prison** — President opens a huge new prison a week after Hegseth's visit, in a gang crackdown. (AP, 29 Nov 2026)
11. **Uganda — trials Ebola mRNA shot** — Africa's first mRNA trial against Bundibugyo Ebola aims at 224 volunteers, children included. (Reuters / Al Jazeera, 29 Nov 2026)

### More from the log (12–27)

12. **Los Angeles — aftershocks go on** — Largest M4.5 after Saturday's M5.0; no major damage. (USGS)
13. **Gaza City — MSF suspends clinic** — Services halt Sunday after staff killed Friday. (MSF)
14. **Yemen — forces hit Houthi positions** — Government offensive as UN warns of hunger. (AP)
15. **Israel — Netanyahu, Eisenkot talk unity** — PM offers to go second in unity government. (Reuters)
16. **Belarus — militia nears Lithuania** — "People's Militia" drills at the border. (AP)
17. **Hungary — lifts ban on Brovdi** — Ukrainian commander free to enter again. (AP)
18. **Paraguay — minister held, bank probe** — Ex-minister arrested in Ueno Bank collapse. (AP)
19. **India — passes delimitation bill** — Modi backs women's reservation in redraw. (AP)
20. **Ecuador — moves polling stations** — Five provinces shift vote amid floods. (AP)
21. **Philippines — 50+ lured to Russian army** — Manila probes illegal recruitment. (GMA)
22. **Philippines — VP Sara Duterte to testify 4 Dec** — In her impeachment trial, palace says. (GMA)
23. **Report — Iran used Starlink in attacks** — On US forces in the Gulf, report says. (GMA)
24. **Ukraine — eyes Kerch bridge** — Kyiv "preparing to dismantle" Crimea link. (CLAIM)
25. **Taiwan — seeks dialogue, no strings** — After local vote, Taipei urges Beijing to talk. (AP)
26. **Saudi Arabia — red warning for Khaybar** — Heavy rain alert as storms hit Tabuk. (NCM)
27. **United States — court weighs assault-weapons ban** — Supreme Court revisits ban after Sandy Hook. (AP)

Stories from other days were deliberately excluded — see the DATE CHECK box on the image.

## How it is made

`main.py` (Python 3.13, standard library only) draws the image from scratch — a hand-written PNG encoder, a 5x7 bitmap font, flat vector icons, a sea chart drawn from a land mask, a compass rose, and the full chart layout — and writes `/output/entry.png`. It reads nothing, uses no network and no clock, and is fully deterministic: two runs write byte-identical files.

Run it locally:

```sh
MAKEFUN_OUTPUT_DIR=out python3 main.py
```
