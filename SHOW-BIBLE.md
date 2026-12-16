# The Panel — show bible

## Format
- Host + 4 panelists. Three topics per episode, each opened by the host.
- Target 15–25 minutes. Close with "three things to carry home" (study recap).
- Content rating: PG. No profanity, crude or suggestive humor, innuendo, politics, religion, or jokes about real people or companies.
- Accuracy first: the style never bends a definition. Exam terms are stated plainly, in the exam's own wording.

## Writing style
A blend of four literary flavors, in original prose (never quoting or imitating actual passages):
- **Victor Hugo:** Dan opens each topic with a short, sweeping digression that gives the subject some history and moral weight (wax seals, monasteries, night guards). Keep it to a few sentences.
- **Kazuo Ishiguro:** restraint and quiet reflection. Graham's understatement ("I would not wish to overstate it"); Dan's half-remembered stories; endings that land softly.
- **Mark Twain:** folksy, aphoristic wit, mostly from Maggie ("A man's word is good, but a log is better, because a log doesn't get nervous").
- **Jasper Fforde:** playful meta-humor and absurd bureaucracy ("the Bureau of Accurate Attribution", "the Ministry of Frameworks"), plus Pete's puns.

## Production
- **Music:** original drum-kit and slap-bass intro (plays under Dan's first lines), outro, and a short bumper at each `[chime]` topic change. Source: `feed/compose_music.py`.
- **Laughter:** a canned laugh after every Pete line, chosen at random from the clip folder; clips named `rare-*` (the baby laugh) come up a quarter as often. The next speaker comes in over the laugh's tail.
- **Pacing:** each sentence gets its own speed: quick reactions faster, long or acronym-heavy sentences slower, Dan's openings slower, a beat before Pete's punchline, plus a small jitter (within about ±12% of each voice's base). Pauses between sentences and speakers vary.

## Cast (voice)
- DAN (am_santa) — host and narrator. Literary openings, keeps it moving, recaps at the end; reuses Pete's best joke as a memory hook.
- CLAIRE (bf_isabella) — the explainer. Clear, precise definitions, standards and frameworks. Always names her subject: no bare "a little of both," "exactly," "four of them," or one-word answers. Restate the noun ("There are four cloud deployment models"; "That's mandatory access control").
- MAGGIE (af_sky) — the pushback. Challenges overstatements, names common misconceptions, Twain-ish one-liners. (Replaced Marcus, Dec 2026.)
- GRAHAM (bm_george) — dry British skeptic. Real-world framing, understatement, groans at Pete.
- PETE (am_onyx) — always trying to land a pun or joke about the current topic, delivered deadpan.

## Pete's rules
- Every joke is about the topic on the table, ideally one that doubles as a memory hook.
- Roughly one attempt every 2–3 minutes, so the jokes don't take over.
- When a joke is technically off, someone corrects him. The correction is part of the lesson.
- No joke repeats across the series (see used log).

## Joke bank by topic (adapted from user-supplied sources + originals)
- Phishing: phishing season; plenty of phish in the sea; "smells phishy"; don't take the bait / stay off the hook; spam filter is an excellent fisherman; out-of-office: "gone phishing".
- Email/attachments: emails are lonely because they fear attachments; SPAM filters on in the canned-meat aisle.
- Encryption: an excavated pyramid is un-crypt-ed; heavy metal is all about the keys; "stay calm and encrypt on".
- Hashing: security teams always have something to hash out. Correction gag: Pete says passwords are encrypted, Claire: "Hashed, Pete. Hashed."
- Passwords: password lacked confidence, it was insecure; hacker's ticket to heaven, password unchanged in 2,000 years; password hint is "nice try"; strong enough to lift a dictionary (dictionary attacks); passwords are like toothbrushes, don't share them.
- Authentication / SSO: speed-dating opener is a single sign-on line.
- Access control / privilege escalation: hacker brings a ladder to reach higher privileges; hacker-turned-gardener wants root access; Java with extra privileges.
- Firewalls: the internet's bouncer; "you shall not pass"; firewall's hobby is setting boundaries; hacker's hike stopped by a firewall.
- Zero trust: first security model that matches Pete's personality; browser and firewall trust no one automatically.
- Defense in depth: security lasagna / onion layers that make the attacker cry. (used ep. sample)
- Tor / dark web: the TOR-toise; vegetable farmer uses onion routing.
- Malware: runaway robot caught with a botnet; cybercriminal who got away "ransomware"; secret agent's fashion is spyware; coughing on the monitor to start the antivirus; a bug's life.
- Insider threat: CISO's two biggest fears are current employees and former employees.
- Social engineering: math and science geeks at a party are social engineers.
- Removable media: a single digit driving a car is a thumb drive.
- Data loss: the leak a plumber can't fix is a data leak.
- DoS: the nervous server got too many requests.
- Databases / SQL: a SQL query walks into a bar, asks two tables "may I join you?"
- Networking: no place like 127.0.0.1; UDP joke, not sure you'd get it (used ep. sample); TCP joke, I'll keep telling it until you get it.
- Binary: 10 kinds of people.
- Cloud: remote office at the beach is too cloudy; the cloud is mostly Linux servers.
- Patching: don't be a sitting duck, update.
- Backups: take backups, not chances.
- Pen testing: wizards' quill testing.

## Used log
- Sample: zero trust matches my personality; security lasagna/onion; castle-and-moat is literally medieval; CIA triad isn't a spy agency; UDP joke.
- SECPLUS-001: CIA = my performance review; reply-all non-repudiation; triple-A tow truck; gap analysis coffee pot; beware of dog/goldfish (deterrent); compensating control = duct tape; break-room microwave sensor; sensor mnemonic (sees, hears, feels, waits); honeypot cookies; "A in CIA is availability, unlike Graham on Fridays".
- SECPLUS-002: phishing season / plenty of phish in the sea; current and former employees; thumb drive; SMTP simple for spammers; watering hole is a place I'd visit; prince and gift cards.
- SECPLUS-003: excavated pyramid un-crypted; "hashed, Pete"; hash things out; self-signed letter of recommendation; heavy metal keys; steganography vegetables under mashed potatoes; encrypted message is confident.
- SECPLUS-004: insecure password lacked confidence; ladder for privilege escalation; Kerberos three-headed help desk; single sign-on speed dating; password hint "nice try".
- SECPLUS-005: firewall bouncer "not on the list"; firewall's hobby is boundaries; load balancer restaurant host; jump server hops; air-gapped teenager's bedroom.
- SECPLUS-006: too cloudy at the beach; control/data/management planes; toaster in a botnet; policy engine says no to everything; cloud made of Linux, foggy.
- SECPLUS-007: take backups not chances (posture); backing up an empty folder; Goldilocks sites; UPS isn't the delivery company; backup system "better, incrementally".
- SECPLUS-008: A Bug's Life; zero-day New Year's resolutions; bug bounty; sitting duck; zero-day joke the vendor hasn't heard.
- SECPLUS-009: you shall not pass; SAE everyone is equal; web filter category "concerning"; hiker stopped by a firewall.
- SECPLUS-010: cough on the monitor for antivirus; Group Policy everyone follows; BYOD potluck side dish; computer won't download, doesn't want to catch anything.
- SECPLUS-011: SPF not sunscreen; spam filter canned meat aisle; safe detonation HR approves; emails fear attachments.
- SECPLUS-012: lessons learned meeting three incidents ago; five whys at bedtime; TV remote chain of custody; SIEM joke needs correlation; escalated with a ladder.
- SECPLUS-013: ransomware (ran somewhere); botnet catches runaway robot; nervous server too many requests; SQL query joins two tables; spyware fashion.
- SECPLUS-014: policy against excessive policies; change board impact of impact analysis; grocery list version control; technical debt paid in weekends; automated job, wrote documentation.
- SECPLUS-015: risk appetite and pie; pie insurance; NDA; quill testing; heat map risk manager.
- SECPLUS-016: data leak a plumber can't fix; right to be forgotten at reunions; phishing test gift card; "Authorized".
