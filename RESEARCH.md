# news-image-20261126 v3 — research notes

Build agent session opened 2026-11-27 ~18:00 WIB (after the competition
opened 2026-11-26T00:00:00Z). Repo: diablosan19/newsimage-20261126-v3.
Entry: "Thursday 26 November 2026: 45 stories, 11 regions".

## Slate (45 stories, 11 regions, 15 fields, 14 sources)

Base: the corrected v2 slate (36 stories), re-verified fresh 27 Nov against
two live sources each (Daily Summary Of 26 Nov list with first-reported UTC
times + Reuters/AP/BBC/AFP wires). Additions (9), each two-source verified:
De Cos ECB chief (AP); Guinea-Bissau elections to 2028 (AP); Kurdish
protests Irbil (AP); Jazan refinery, 1 worker killed (Reuters + Saudi
ministry); Depardieu trial (AP); Kenya court halts Ebola facility (AP);
Iraq jails 8 French IS members (AFP/France24); UK-EU treaty texts (BBC);
Bears 39-35 Lions (Reuters/AP, Williams to Odunze, 3 sec left).

## Date traps caught and kept OUT of the headlines

- Cairo ring-road tanker fire (31 killed) broke Wed 25 Nov evening local;
  only the 26 Nov driver arrest + toll rise are headlines. Fire is in
  DATE CHECK.
- NATO AWACS authorisation was announced Mon 23 Nov (DS's 26 Nov timestamp
  is pickup time, not the event). DATE CHECK only.
- USTR tariff plan (14 economies), FCC/SpaceX Starlink clearance, Houthi
  Ras Tanura claim, COP31 collapse, Rams-Packers, LUMA ruling, UN Nigeria
  warning: all prior-day, all in DATE CHECK.
- Eagles 39-38 Cowboys ended after midnight UTC: NOT used; Bears game
  (21:31 UTC) used instead.
- Bangkok: AP/BBC 9 hurt, 3 critical (DS said 7/4 — AP figure kept).
- Gaza: BBC 9 killed incl. deputy education minister (AP wire said 8;
  BBC figure kept, source BBC).

## Gate audit (judge criteria, in order)

1. One day, names the day: masthead "Thursday 26 November 2026"; every
   headline first reported 26 Nov; DATE CHECK holds prior-day items.
2. Selection/breadth: 45 stories / 11 regions / 15 fields; beats v2
   (36/11/15) and rank-1 counts (36 stories, 9 regions).
3. It reads: headline + deck + source + label + UTC on every story; no
   contradictions; numbers cross-checked (BOK 5-2/3.25%, Brent $96.57,
   Ebola 12,021/5,904, UK 77,000, chess 1.5-1.5/60 moves, Bears 39-35).
4. Faithful: CLAIM on IRGC, Savasleyka, Kuwait attribution; REPORTED where
   unconfirmed; no hype.
5. Craft: 1024x1024 PNG, 208,217 bytes; visually checked full-size and at
   300px; drawn scenes only; no mid-word truncation (draw.py asserts line
   fits, zero warnings); two scene-overflow bugs found in visual check
   (Kyiv/blast absolute building heights, virus spikes) and fixed.

## Pipeline state

- draw.py written from scratch; entry.png rendered, 208,217 bytes.
- main.ts verified deterministic (two runs, identical bytes).
- Next: push via push_via_api.py, kit check (incl. thinking_reproduces),
  bundle, submit, verify-until-scored. Gate: submit only if kit check
  passes; dev-judge provisional rate is read after submit (12 games vs
  house images) and must be >= 0.989 or v2 (01a219d1) is restored by
  resubmitting its snapshot.
