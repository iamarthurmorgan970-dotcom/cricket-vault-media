# The Cricket Vault: growth playbook

The daily task follows this file when choosing, titling and captioning posts. The weekly review rewrites it
from the channel's real numbers: rules, the evidence for each, and what's being tested.

## How the Shorts algorithm judges us (what we optimise)

1. **Stayed rate**: engaged views ÷ views. YouTube counts a "view" from the first frame, so this is the
   share of people who saw the Short in their feed and didn't swipe away. This is the #1 signal.
2. **Average % viewed**: above 80% is good; above 100% means people rewatch (loops).
3. **Engagement per view**: likes, comments, shares, subscribers gained.
4. **Consistency**: one Short a day, at the time our audience is on.

94% of our views come from the Shorts feed (2,882 of 3,074 in 28 days), 6% from search. Winning the feed is the job.

## Current rules

- **The whole point must be readable in frame 1.** No empty charts, zeros or dashes counting up.
  Evidence (5 videos): three 17-20s build-ups kept 12-13% of feed viewers; two finished-ranking cards 21% and 30%.
- **Post one Short every day** (Deepak, 16 Nov). Gap days get almost nothing: 6 Nov 37 views,
  10 Nov 46, vs 200-1,067 on most days a new Short went out. Exception seen: 14 Nov got 289 because
  the 13 Nov McGrath card was still being pushed. Metricool posts up to 20 a month (all 20 used by
  26 Nov); past that, the daily task sends Deepak the video and upload text to upload himself.
- **Cards fill the screen: 5 rows is the target, never 2** (rule, 5 cards; channel-day views, not
  per-video). 5-row cards had the three best launch days: Rabada 1,067 (4 Nov), McGrath 598 (13 Nov),
  Akash 515 (8 Nov). 2-row cards were the two weakest card days: Arshdeep 204-322, Abhishek 38-126.
  cricket_videos.py allows 3-5; use 5 whenever 5 verified rows exist.
- **Record cards over comparisons.** Comparisons are parked (Deepak, 13 Nov). Evidence (8 Nov, 2 cards
  vs 3 others): cards 23% stayed and 100-200% viewed; build-up comparisons 13% and 53-77%.
- **The number in the hook must be small and instantly felt.** "11 balls", "19 times", "7 all out"
  beat "1,024 balls", which the viewer has to think about. Early signal (Abhishek 2,000-run card).
- **Short and loopable wins.** 6-second cards were watched 1-2 times over (Rabada 200%, Arshdeep 101%).
- **The fact must survive "no way!".** Big, simple gaps or all-time records only.
- **Match Shorts must be fresh** (within a day of the match). The week-old thriller was our worst.
- **Every caption ends with a debate question; the first comment asks a different pick-a-side
  question.** Still unproven: comments and shares have been 0 in every measured week.
- **Titles: put the record or the big number in the first 5 words.** House style, not a proven rule.
- **India-only is not required.** Best launch days: Rabada (SA), McGrath v Atherton (Aus/Eng), a
  Meghalaya first-class record. The two India T20I cards (Arshdeep, Abhishek) were the weakest.

## Content mix for next week

- Every post a 6s record card with 5 ranked rows. Ready now: McCullum's 54-ball Test hundred in his final
  match. Both ready cards from last week (fastest ODI 100s, Sooryavanshi) went out 23-27 Nov.
- Lead with the smallest, most shocking number. Old all-time records (Laker, McGrath) and minnow
  records (Ivory Coast 7, Yeshey 8/7) are both fair game; we can't yet say which does better.
- Comparisons stay parked; if one is unparked, use the 6s `versus` result card only.

## Being tested

- Posting time: posts per slot so far: 13:00 = 6, 17:30 = 5, 19:30 = 8 (5 before the card era), 21:30 = 5.
  Every slot has enough posts; none can be judged until per-video data returns (see History). 29 Nov
  rotation gives each slot weekdays it has had least. Decide on stayed rate + views in first 48h.
- **Numbered series (from 30 Nov, Deepak OK'd 29 Nov).** Every card is "Cricket Record #N", counting all
  cards ever posted (19 by 29 Nov, so the next is #20; count kind "card" in schedule_log.json + 1). On the
  card: `--follow-text "CRICKET RECORD #N · A NEW ONE EVERY DAY"` (replaces "Follow for more cricket
  records", which took subs 0 -> 7 by 16 Nov, then no data). Not in the YouTube title: the number stays first.
  Judge on subscribers per 1,000 views vs the 19 earlier cards (about 1 per 850 views up to 16 Nov).
- **On-screen question and "guess the #1" reveal**: need template changes (report 2026-11-29, proposals
  6-7). Until then: the pinned first comment asks viewers to guess or name a player who belongs on the
  list, not pick-a-side; judge on comments per post (0 so far).
- Old-record vs recent-record vs minnow-record cards: 13 cards posted 15-29 Nov, none measured yet.
- Teen-prodigy hook ("A 15-year-old...", 23 and 26 Nov): 2 posts, no data yet.

## History

- 3 Nov 2026: baseline. 3 Shorts, about 1,600 views, 5 likes, 0 comments, 0 subscribers.
- 8 Nov 2026: 3,068 views (+1,460), 0 subs. Stayed 18% (cards 23%, others 13%). Added records > comparisons.
- 15-16 Nov 2026: views 1,197 (7-12 Nov) vs 3,122; first 7 subs. Daily posting + 3-5 row cards (Deepak OK'd).
- 22 Nov 2026: 0 vidIQ credits; Metricool stuck. McGrath 598 + 289. "5 rows" made a rule.
- 29 Nov 2026: blind again: 0 vidIQ credits (renew 30 Nov 23:54 UTC), Metricool still stuck at 14 Nov views /
  16 Nov subs (7). 13 Shorts unmeasured. Rules unchanged; new time rotation. Deepak OK'd numbered-series test.
