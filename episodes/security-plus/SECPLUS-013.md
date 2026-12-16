# SECPLUS-013 — Indicators of Malicious Activity

- **Topic:** Security+ SY0-701, Lesson 13
- **Objectives:** 2.4
- **Audio:** `audio/security-plus/SECPLUS-013.mp3`
- **Sources:** [`sources/security-plus/SECPLUS-013.md`](../../sources/security-plus/SECPLUS-013.md)
- **Panel:** Dan (host), Claire, Maggie, Graham, Pete

## Learning objectives
1. Identify each malware type in objective 2.4 from its behavior.
2. Recognize the listed indicators: account lockout, concurrent sessions, impossible travel, resource consumption, missing or out-of-cycle logs, and more.
3. Identify physical, network, password, and cryptographic attacks from a scenario.
4. Identify application attacks: injection, buffer overflow, replay, privilege escalation, forgery, directory traversal.

## Show notes
- **Malware:** virus (needs a host file and a user to run it) · worm (spreads by itself) · trojan (hides inside something wanted) · ransomware · logic bomb (waits for a condition) · rootkit (hides deep, often with system-level privileges) · spyware · keylogger (records keystrokes) · bloatware (unwanted preinstalled software).
- **Indicators:** account lockout · concurrent session usage · blocked content · impossible travel · resource consumption · resource inaccessibility · out-of-cycle logging · missing logs · published/documented (it's been reported publicly).
- **Physical:** brute force · RFID cloning · environmental (power, HVAC, fire).
- **Network:** DDoS (reflected: spoofed source; amplified: small request, huge response) · DNS attacks · evil twin / rogue AP · on-path (ARP poisoning) · credential replay (pass the hash, pass the ticket).
- **Passwords:** spraying (one common password, many accounts) vs. brute force (many passwords, one account).
- **Crypto:** downgrade · collision · birthday.
- **Application:** SQL/XML/LDAP/command injection · XSS · buffer overflow · replay · privilege escalation (vertical, horizontal) · CSRF and SSRF · directory traversal (`../`).

## Script
**DAN:** The great detectives of fiction were never really interested in the crime itself. They were interested in the small wrongness around it. A dog that didn't bark. Mud of the wrong color on a boot. A clock that was ten minutes fast. They knew that nobody can do a thing without leaving some mark of having done it, and that the mark is usually small, and usually ordinary, and usually overlooked. The exam calls these marks indicators. Tonight, we learn to see them.

**DAN:** Welcome back to The Panel. A long list tonight, so we'll take it in three parts. Malware, and the signs of it. Physical, network, password, and cryptographic attacks. And application attacks. Pete?

**PETE:** A cybercriminal stole a pile of data and escaped. The police asked where he'd gone. Nobody knew. He ransomware.

**GRAHAM:** I think we'll need a moment.

**DAN:** Claire, the malware.

**CLAIRE:** Here's the exam's list of malware types. A virus attaches itself to a host file or program, and spreads when that file is run, so it needs a person to help it along. A worm spreads by itself across the network, exploiting vulnerabilities, with no help from anyone. A trojan hides inside something the user wants, a free game, a cracked program, and does harm once installed. Ransomware encrypts files, or locks the user out, and demands payment. A logic bomb waits quietly until a condition is met, a date, or a particular employee's account being deleted, and then does its damage.

**GRAHAM:** Then the quieter ones. A rootkit hides itself deep in the system, often with the highest privileges, replacing system tools so that the usual commands can't see it. Spyware watches what the user does and reports it. Bloatware is unwanted software, often preinstalled by the manufacturer, which wastes resources and widens the attack surface. And a keylogger records keystrokes, which brings us to a practice question.

**MAGGIE:** Here's the story. A man types out a long password to sign up for a new online service. Later that day, he gets an alert that someone tried to log in to that new account from somewhere else. He never wrote the password down, never shared it, and never used it anywhere else. How did they get it? A keylogger. The only place that password ever existed outside his head was his keyboard. Keyloggers can be software, or a little hardware device plugged in between the keyboard and the computer.

**CLAIRE:** Two more malware terms worth knowing. Fileless malware runs in memory, using tools already on the system, like PowerShell, which is called living off the land. It leaves very little on disk for antivirus to find. And a remote access trojan gives an attacker control of the machine, often as part of a botnet run from a command and control server.

**PETE:** How do you catch a runaway robot? With a botnet.

**DAN:** And the indicators themselves.

**GRAHAM:** The exam lists nine, and they're mostly common sense, once named. Account lockout: an account suddenly locked by too many failed logins. Concurrent session usage: the same account logged in from two places at once. Blocked content: security tools refusing files or sites, which can mean something tried. Impossible travel: logins from two places too far apart for the time between them. Resource consumption: unexplained high processor, memory, disk, or network use. Resource inaccessibility: files or systems suddenly unavailable, which is often ransomware. Out-of-cycle logging: log entries at odd times, or from processes that don't normally log. Missing logs: gaps where logs should be, because attackers delete their tracks. And published or documented: the attack has been reported publicly, perhaps by a researcher, or because your data has appeared for sale.

**MAGGIE:** A missing log is like a page torn out of a diary. You may not know what it said, but you know somebody didn't want you to read it.

*[chime]*

**DAN:** Not every burglar picks the lock. Some take the door off its hinges. Some wait for a storm to knock out the power. And some simply copy the key, without ever touching the door at all. Maggie, physical attacks first.

**MAGGIE:** Three on the list. Brute force: physically forcing your way in, breaking a lock, a window, or a cabinet. Environmental: attacking the conditions systems need, power, cooling, or fire suppression, so equipment fails. And RFID cloning: copying the signal from a contactless badge or key fob, often from a few feet away, and making a duplicate. Badges that hold a fixed code are easy to clone. Ones with a cryptographic chip are much harder.

**CLAIRE:** Then network attacks. A distributed denial of service attack, DDoS, floods a target from many sources at once, often a botnet. Two variations. In a reflected attack, the attacker sends requests to many servers with the victim's address forged as the source, so all the replies go to the victim. In an amplified attack, those requests are chosen so that each small question produces a much larger answer, DNS and NTP being the classic examples. So a little attacker bandwidth becomes a flood.

**PETE:** Why was the web server so nervous? It was getting far too many requests.

**GRAHAM:** Then the on-path attack, formerly called man-in-the-middle. The attacker positions himself between two parties, relaying and perhaps altering what passes between them. On a local network, a common method is ARP poisoning: sending false address messages, so that computers send their traffic to the attacker's machine instead of the real router. Then DNS attacks, like poisoning a DNS cache, so a name resolves to the attacker's address. Wireless attacks, like the evil twin and rogue access points we met in the endpoint episode. And credential replay: stealing a password hash or a Kerberos ticket and reusing it directly, without ever knowing the password. Pass the hash, and pass the ticket.

**DAN:** Then the password attacks.

**CLAIRE:** There are two password attacks on the list. Brute force tries many passwords against one account, or tries every combination. It's noisy, and account lockout usually stops it, at least online. Password spraying turns that around: it tries one or two very common passwords, like the season and the year, against many different accounts. Each account sees only one failed attempt, so nothing locks out.

**MAGGIE:** Brute force is one burglar trying every key on the ring at one door. Spraying is a burglar trying the same key, once, on every door in the neighborhood.

**GRAHAM:** And the cryptographic attacks. A downgrade attack forces a connection to use an older, weaker protocol or cipher. A collision attack finds two different inputs that produce the same hash, which can be used to forge a signature. And a birthday attack is a way of finding collisions much faster than you'd expect, named after the birthday paradox: in a room of only twenty-three people, the odds are better than even that two of them share a birthday.

*[chime]*

**DAN:** And last, the attacks on applications themselves, which so often come down to one old mistake. Trusting what a stranger hands you. Claire.

**CLAIRE:** Injection attacks first. The application takes input and passes it to something else, a database, a directory, or the operating system, without checking it, and the input contains commands. SQL injection sends database commands through a form field. The classic sign is a quotation mark followed by something like "or one equals one," which makes a login check always true. LDAP injection does the same against a directory. XML injection targets applications that parse XML. Command injection gets the server to run operating system commands. And cross-site scripting, XSS, injects script into a web page, so it runs in other users' browsers.

**PETE:** A SQL query walks into a bar. Sees two tables. Walks up and says, may I join you?

**MAGGIE:** That's the oldest joke in the database, Pete. It's practically a primary key.

**GRAHAM:** Then a buffer overflow, which we met in the vulnerability episode: too much input, spilling into neighboring memory. A replay attack captures something valid, a session cookie, or an authentication token, and sends it again to gain access. Privilege escalation is gaining more rights than you should have. Vertical escalation means going up, from an ordinary user to an administrator. Horizontal escalation means moving sideways, into another user's account at the same level.

**CLAIRE:** Then the forgery attacks. Cross-site request forgery, CSRF: a malicious site causes the victim's browser to send a request to another site where the victim is already logged in, so the request carries the victim's authority. Changing an email address, or transferring money, without the victim knowing. Server-side request forgery, SSRF: the attacker tricks a server into making requests on his behalf, often to internal systems that trust the server, but would never accept a request from the outside.

**MAGGIE:** CSRF borrows your hand to sign a check. SSRF borrows the bank manager's.

**GRAHAM:** And directory traversal: requesting a file with a path that climbs out of the web folder, using dot dot slash, again and again, to reach system files that should never be served. Sometimes disguised with percent encoding, so dot dot slash becomes percent-two-e, percent-two-e, percent-two-f. In a web server log, a long run of those is a fairly clear indicator.

**DAN:** A short examination. A web server log shows a request ending with many repetitions of dot dot slash, followed by etc slash passwd.

**CLAIRE:** That's directory traversal.

**DAN:** Hundreds of accounts each show exactly one failed login, all within ten minutes, all with the same password attempted.

**MAGGIE:** Password spraying.

**DAN:** A user's logins appear from Atlanta and from Frankfurt, forty minutes apart.

**GRAHAM:** Impossible travel. Unless she's found a remarkably fast airline.

*[chime]*

**DAN:** That's our evening. Three things to carry home. First: a virus needs a host and a user, a worm spreads on its own, a trojan hides inside something wanted, and a logic bomb waits for its moment. A password that leaks without ever being written down or reused points to a keylogger. Second: reflected DDoS forges the victim's address, amplified DDoS turns small questions into big answers. Spraying tries one password on many accounts, brute force tries many passwords on one. Pass the hash replays a stolen credential without cracking it. And third: injection is untrusted input treated as commands. CSRF rides the user's session, SSRF rides the server's trust, and a long run of dot dot slash in the logs is directory traversal. The detectives were right, you know. It's always the small wrongness. Pete, close us out.

**PETE:** What's a secret agent's favorite thing to wear? Spyware. Though I'm told it's very hard to find in stores.

**GRAHAM:** Goodnight, everyone.
