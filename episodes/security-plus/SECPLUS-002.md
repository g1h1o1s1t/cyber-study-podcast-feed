# SECPLUS-002 — Threat Actors, Attack Surfaces, and Social Engineering

- **Topic:** Security+ SY0-701, Lesson 2
- **Objectives:** 2.1, 2.2
- **Audio:** `audio/security-plus/SECPLUS-002.mp3`
- **Sources:** [`sources/security-plus/SECPLUS-002.md`](../../sources/security-plus/SECPLUS-002.md)
- **Panel:** Dan (host), Claire, Maggie, Graham, Pete

## Learning objectives
1. Distinguish vulnerability, threat, and risk.
2. Compare threat actors (nation-state, unskilled attacker, hacktivist, insider, organized crime, shadow IT) by attributes and motivations.
3. Name the threat vectors in objective 2.2, including open service ports and unsecure networks.
4. Identify each social engineering technique from a short scenario.

## Show notes
- **Most capable actor:** the nation-state, usually running an advanced persistent threat (APT), with the most funding, patience, and reach, digital and physical.
- **Insider:** defined by authorized access, not by where the attack happens. Can be malicious or unintentional.
- **Shadow IT:** systems the IT department doesn't know about or approve. Listed as a threat actor in 2.1.
- **Open service ports:** every listening port is attack surface. SMTP (TCP 25), if left as an open relay, gets abused for spam, spoofing, and phishing.
- **Unsecure networks:** on open Wi-Fi, connect, then start a VPN before doing anything else.
- **Social engineering vocabulary:** phishing (email), vishing (voice), smishing (SMS), pretexting (a believable story), BEC (impersonating an executive or vendor), watering hole (infect a site the target visits), typosquatting (look-alike domain), brand impersonation, pharming (DNS redirection), misinformation vs. disinformation (honest error vs. deliberate lie).

## Script
**DAN:** Every castle in history was built with a particular enemy in mind. And more often than not, it fell to a different one. The wall was raised against the army from the north, and the gate was opened, one quiet evening, by a cook who had been promised a little money and a better life. This is the oldest lesson in our trade, and we keep having to learn it again. Know who is coming, and by which road, and remember that the most dangerous road of all usually runs straight through a person.

**DAN:** Welcome back to The Panel. Tonight: who the attackers are and what they want; the doors and windows they come through, which the exam calls threat vectors; and the art of talking your way in, which is social engineering. Claire, three words to begin.

**CLAIRE:** Vulnerability, threat, and risk. A vulnerability is a weakness, like an unpatched server or a door that doesn't lock. A threat is the potential for someone or something to exploit that weakness. And risk is the combination: how likely it is to happen, and how bad it would be if it did.

**MAGGIE:** A rotten board on the porch is a vulnerability. Your uncle Earl, who weighs two hundred and sixty pounds and never looks where he's going, is the threat. The risk is the odds of Earl visiting this summer, multiplied by the cost of the hospital bill.

**GRAHAM:** I've met several Earls. Generally in procurement.

**DAN:** Now, the exam sorts attackers by three attributes. Graham?

**GRAHAM:** Internal or external, first. And here's the subtle part. Internal doesn't mean the attack happened inside the building. It means the person has, or had, authorized access. A former employee attacking from his kitchen table is still an insider. Second, resources and funding: a teenager with a laptop, or a government budget. And third, sophistication and capability: does this actor download someone else's tools, or write new ones?

**CLAIRE:** Then the threat actors themselves. There are six on the list. An unskilled attacker, what people used to call a script kiddie, runs tools other people built and doesn't fully understand them. A hacktivist is motivated by a cause, political or philosophical, and often wants attention more than money. Organized crime is in it for profit, well funded, and operates across borders where the law struggles to follow. An insider threat has legitimate access and misuses it, on purpose or by accident.

**MAGGIE:** And then there's shadow IT, which always surprises people, because it isn't really a villain. It's Brenda in marketing who signed up for a free file-sharing site because the approved one was too slow. Nobody in IT knows it exists, so nobody is protecting it.

**PETE:** Brenda is an insider threat now?

**MAGGIE:** Brenda is shadow IT. Brenda means well. That's what makes her dangerous.

**DAN:** And the sixth actor sits at the top of the list.

**CLAIRE:** The sixth threat actor is the nation-state. Attached to a country's military or intelligence services, with the most money, the most time, and the most capability of anyone on the list. They're the ones most associated with the advanced persistent threat, or APT. Advanced, because they can build their own tools and exploits. Persistent, because they get in and stay in, sometimes for years, quietly. They're after espionage and strategic advantage, and they can use non-digital means too: human agents, bribery, physical access.

**GRAHAM:** Which is the question someone at this table missed on a practice exam. If the question asks who represents the pinnacle of capability, the one who might use both digital and non-digital means, the answer is the state-sponsored APT. Not organized crime, however well dressed.

**MAGGIE:** Nation-states also like a false flag. They'll leave clues that point at somebody else. It's the cyber equivalent of tracking mud through the house in your brother's boots.

**DAN:** And what drives them all?

**CLAIRE:** The motivations on the exam are: data exfiltration, espionage, service disruption, blackmail, financial gain, philosophical or political beliefs, ethical reasons, revenge, disruption or chaos, and war. Match the actor to the motive. Organized crime: financial gain. Hacktivist: political beliefs. Disgruntled former employee: revenge. Nation-state: espionage, and in the worst case, war.

**PETE:** I have a question about the insider threat. I read that a security chief's two biggest worries are current employees, and former employees.

**GRAHAM:** That's not a joke, Pete. That's simply true.

*[chime]*

**DAN:** In the old cities, the tax collector counted the doors and windows of every house, because each one was an opening, and each opening could be taxed. An attacker does the same arithmetic, for a different reason. Every opening is a way in. The exam calls the total collection of openings the attack surface, and each particular road through it a threat vector. Maggie, start us at the front door.

**MAGGIE:** Message-based vectors first. Email, text messages, instant messaging. That's the big one, because a message lands right in front of a human being. Then image-based and file-based vectors: a malicious document with macros, or an image file built to exploit the program that opens it. Voice calls. And removable devices: the classic is a USB stick dropped in a parking lot with a label that says "salaries."

**PETE:** The thumb drive. A tiny little digit, driving your whole network into a ditch.

**CLAIRE:** Then the software vectors. Vulnerable software, meaning flaws in the code or the design, especially when patching is slow. And unsupported systems and applications, meaning software the vendor no longer patches at all. End of life means end of fixes. The exam also mentions client-based versus agentless: whether a tool needs software installed on the machine, or reaches it over the network.

**GRAHAM:** Then the network vectors. Unsecure networks: open wireless, a wired port in a public lobby, Bluetooth. Default credentials, the admin and password that came on the sticker and were never changed. And open service ports.

**DAN:** Let's slow down on open ports. That one cost us a question.

**GRAHAM:** Every service listening on a port is a door that's been left on the latch. The fewer open, the smaller your surface. The exam's favorite example is SMTP, the Simple Mail Transfer Protocol, which mail servers use on TCP port twenty-five. If a mail server is misconfigured as an open relay, it will forward mail for anyone. Spammers and phishers love it, because their mail now comes from your perfectly respectable server.

**PETE:** Simple Mail Transfer Protocol. Simple for the spammers, anyway.

**MAGGIE:** So if a question asks which open service port is commonly abused for spam, spoofing, or phishing, the answer is SMTP. Mail questions, mail protocol.

**DAN:** And the unsecure network question. A traveler at a hotel joins the Wi-Fi. No password, just a splash page in the browser. What's the right move?

**CLAIRE:** Connect, and then immediately bring up a VPN before doing anything else. The hotspot is open, so anyone else on it may be able to watch your traffic, or impersonate the network entirely. The VPN wraps everything in an encrypted tunnel back to a network you trust. The splash page is called a captive portal, by the way, and it is not security. It's a receptionist with a clipboard.

**GRAHAM:** Last vector: the supply chain. Your suppliers, your vendors, your managed service providers. If an attacker can't get through your front door, he may come in through theirs, especially if they have a standing key to yours.

**MAGGIE:** You can lock your own house up tight, but if the plumber keeps a copy of your key on a hook in his truck, you've got the plumber's security, not yours.

*[chime]*

**DAN:** There is a sort of person, and every village has one, who could talk a cat off a fish wagon. In our line of work, we've given that person a clinical name. Social engineering. The hacking of the human. Claire, take us through the catalog, because the exam will give you a little story and ask you to name it.

**CLAIRE:** Phishing is the general term: a fraudulent message that tries to get you to click, open, or reveal something, usually by email. Vishing is the same thing by voice, a phone call. Smishing is by SMS text message. Then there are variations aimed at particular people. Spear phishing targets a specific person. Whaling targets an executive.

**PETE:** And when the hackers lose an employee to security training, they tell each other, don't worry. There are plenty of phish in the sea.

**GRAHAM:** I find it remarkable how many of these you have prepared.

**MAGGIE:** Next: impersonation, which is just pretending to be someone else, like the help desk, or a delivery driver. Pretexting is the story that makes the impersonation believable. "Hi, I'm from the IT contractor, I'm here about the printer ticket from Tuesday." The detail is what sells it. A good lie always brings a clipboard.

**CLAIRE:** Business email compromise is impersonating, or actually taking over, the email account of an executive or a trusted vendor, and then asking for something valuable. "Please wire the payment to our new bank account." Brand impersonation is faking a well-known company's look and logo, to make the phishing more convincing.

**GRAHAM:** Then the ones that work on the web. Typosquatting is registering a domain that's one slip of the finger away from the real one. A missing letter, or two letters swapped. A watering hole attack doesn't go after the target directly at all. It compromises a website the target is known to visit, like an industry forum, and waits for them to come and drink.

**MAGGIE:** Pharming is related, but sneakier. Instead of tricking you into clicking the wrong link, it corrupts the name lookup, the DNS, so that typing the right address takes you to the wrong place. You did everything right, and you still ended up at the wrong house.

**CLAIRE:** And last, misinformation and disinformation. Misinformation is false information spread by someone who believes it. Disinformation is false information spread deliberately, to deceive. The difference is intent.

**DAN:** A short examination. An employee gets a call from someone claiming to be from the bank's fraud department, asking her to read back the code that was just texted to her phone.

**MAGGIE:** Vishing. A phone call. And a little pretexting for good measure.

**DAN:** An attacker registers a domain that's the company's name with the letters "r" and "n" side by side, where the real name has the letter "m."

**GRAHAM:** Typosquatting. At a glance, r-n looks very much like m. That's rather the point.

**DAN:** Attackers compromise a professional association's website, knowing the target company's engineers visit it every week.

**CLAIRE:** That's a watering hole attack.

**PETE:** I'd like the record to show that "watering hole" is the only attack named after a place I'd actually like to visit.

*[chime]*

**DAN:** That's our evening. Three things to carry home. First: insider means authorized access, not location, and the most capable actor of all is the nation-state running an advanced persistent threat. Second: every open port is attack surface, and SMTP left as an open relay is the classic example of a port abused for spam and phishing. On open Wi-Fi, connect, then start the VPN. And third: social engineering is named by channel and by trick. Phishing is email, vishing is voice, smishing is text, pretexting is the story, and a watering hole waits for you to come to it. The castle, it turns out, is rarely taken by its walls. Pete, close us out.

**PETE:** If you get an email from a prince offering you a fortune, remember. Royalty doesn't usually need your gift card number.

**GRAHAM:** Goodnight, everyone.
