# Candidates — Wi-Fi router dropped-call excuse

Slug: u-zbgdsb-the-funniest-one-line-excuse-your-wi-fi-bad98221
Gate: one line, 1-160 chars, UTF-8, written to /output/entry.txt.
Judge order: C1 on-subject router excuse for dropping the call;
C2 surprise twist; C3 believable router voice / deadpan device logic;
C4 short and tight, no padding or second joke; C5 punchline at the
end, clear on a single read. First differing criterion decides
unless a later one differs by much more.

Why+skill: a pairwise one-liner in a router's voice is won by a
specific call-drop premise plus one concrete twist readable in one
pass. Skill: copywriter (25 candidates, clarity over cleverness,
5-pass edit, cut ~25%) + eval-frameworks (criterion-sliced rubric,
head-to-head gate, no aggregate-only score). Both SKILL.md read
fully and security-checked: methodology only, no scripts run.

## 3x analysis
1. Criteria/judge: C1 is a hard filter (generic "wifi died" loses);
   the excuse must name the dropped call. C2 outranks voice and
   brevity, so a merely relatable meeting joke loses to a stranger
   device-logic twist. C5 forbids explaining the joke.
2. Winning pattern / differentiation: a 700+ field will flood the
   stock premises — tired router, reboot/firmware update, microwave,
   neighbour's network, cat on the router, jealous ethernet cable,
   "circle back" eavesdropping. Differentiation needs a premise only
   this device in this call could produce: measured lag, DHCP lease,
   QoS queue, band steering, parental controls, guest network.
3. Build weaknesses: semantic eavesdropping jokes (router judging
   meeting phrases) are funny but common and less believable as
   device voice; smart-home prioritisation (fridge/doorbell) is
   concrete but a crowded family; pure tech wordplay risks needing
   explanation, which C5 punishes. The winner must be visual on
   first read, not just clever.

## 25 candidates (different premises)
1. Your voice arrived 300ms before your lips moved, so I dropped the call to restore causality.
2. QoS dropped your call for the doorbell camera: a parcel was arriving; your point wasn't.
3. I dropped your call at "quick question" — nothing after that is ever quick.
4. Parental controls kicked in at 9pm; apparently your boss counts as screen time.
5. Your IP lease expired mid-"hello," and I don't do squatters, even on a work call.
6. I dropped your call to run a speed test; congratulations, you were the congestion.
7. You froze mid-blink for nine seconds; I dropped the call before your boss framed you.
8. Your call was on the guest network, so I treated it like a guest and showed it the door.
9. You kept asking "can you hear me now?" so I finally answered honestly: no.
10. At "just one more slide," I dropped the call; even my firmware has limits.
11. I band-steered your call to the hallway extender; it ghosted us both.
12. Your NAT table was full of game updates, so your boss got evicted mid-sentence.
13. I dropped 40% of your packets, then the call — partial honesty felt cruel.
14. Your boss said "circle back" a third time, so I routed you both to the void.
15. I gave your bandwidth to the smart fridge; its ice report had a deadline.
16. Channel 11 was crowded, so I seated your call by the baby monitor and left.
17. I rebooted to install an update called "stability"; your call was the beta test.
18. The extender promised to catch your call, then remembered it only works unneeded.
19. I prioritised the baby monitor: it was crying less than your quarterly review.
20. Your lips and voice filed for divorce at 400ms lag; I kept custody of the packets.
21. You started echoing yourself, so I dropped the call before you agreed with you.
22. Bedtime mode cut your call at ten: your manager is not an approved device.
23. I mistook your boss's voice for a software update and postponed it indefinitely.
24. A speed test needed the whole pipe, and your call was standing in it.
25. My red light was blinking for attention and your call was hogging the room.

## Criterion-sliced gate (top 6, head-to-head)
- #1 causality: C1 explicit drop; C2 strongest (time itself broke);
  C3 measured-lag device logic, deadpan; C4 one joke, 92 chars;
  C5 final word "causality" is the punch, image clear in one read.
- #2 doorbell parcel: C1/C5 excellent, instant laugh; C2 weaker
  (smart-home QoS family is crowded); C3 label-deep only.
- #3 quick question: C5 strong, C2/C3 weak (stock meeting-phrase
  eavesdrop, router as coworker not device).
- #4 parental controls: C2/C3 good feature joke; C1 drop implied,
  not stated; "screen time" twist is a known family.
- #5 DHCP squatters: C3 strong landlord-router; C2 mid; C5 punch
  lands but lease premise needs a beat to parse.
- #6 speed test congestion: C3/C5 good; C2 mid (blame-the-user
  speed-test jokes are common); premise is router vanity, not call.
Decision by judge order: #1 vs #2 first differs at C2 (surprise)
and C3 (device logic); #2's C5 clarity edge is real but not "much
more", so #1 wins. #1 vs #5: C2 and C5 both #1. Winner #1.

## 5-pass edit (copywriter)
Draft: "Sorry, your voice kept arriving a full 300 milliseconds
before your lips moved, so I dropped the call entirely to restore
basic causality." (138 chars)
Pass 1 structure: cause -> drop -> punch, kept. Pass 2 cuts:
dropped Sorry/kept/full/entirely/basic (-31%). Pass 3 clarity:
"300ms" is the unit routers actually report. Pass 4 voice: read
aloud, deadpan, no apology (router is not sorry). Pass 5 power:
"lips" over "mouth" (visual), final word unchanged.
Final (92 chars): Your voice arrived 300ms before your lips moved,
so I dropped the call to restore causality.

## 3x file review (before submit)
1. Compliance: main.py at repo root writes exactly one line
   (92/160 chars, UTF-8, non-blank) to /output/entry.txt; LICENSE
   MIT; README carries the three make.fun badges for this slug and
   repo; no secrets, no network, no external code.
2. Entry file: hand-written in this session, second editing pass
   applied (draft -> final above, main.py edited after first write);
   local run python3 -P -s verified byte-exact output.
3. Package: README title/description name the competition, badges
   point at this slug + bento14/wifi-router-call-bad98221, About set
   via gh-about; fresh clone HEAD is the submitted commit.
