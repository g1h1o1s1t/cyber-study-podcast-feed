# SECPLUS-001 — Fundamental Security Concepts

- **Topic:** Security+ SY0-701, Lesson 1 and the rest of objective 1.2
- **Objectives:** 1.1, 1.2
- **Audio:** `audio/security-plus/SECPLUS-001.mp3`
- **Sources:** [`sources/security-plus/SECPLUS-001.md`](../../sources/security-plus/SECPLUS-001.md)
- **Panel:** Dan (host), Claire, Maggie, Graham, Pete

## Learning objectives
1. Define confidentiality, integrity, availability, and non-repudiation, and match attacks to the property they hit.
2. Separate authentication, authorization, and accounting in a scenario.
3. Explain the NIST CSF 2.0 functions and what a gap analysis produces.
4. Label any control with both its category (managerial, operational, technical, physical) and its type (preventive, detective, corrective, directive, deterrent, compensating).
5. Identify physical security measures, the four sensor types, and the four deception technologies.

## Show notes
- **Hash vs. signature:** a hash proves integrity; a digital signature (a hash encrypted with a private key) adds non-repudiation.
- **Two labels per control:** the category is how it's implemented; the type is what it does. Read the question to see which one it wants.
- **Training:** the official material calls it operational (implemented by people). Some third-party guides call it managerial.
- **Sensors:** infrared = heat · pressure = weight · microwave = radio reflection · ultrasonic = sound echo. Microwave + infrared together make a dual-technology sensor.
- **Deception:** honeypot (decoy system) · honeynet (decoy network) · honeyfile (decoy file) · honeytoken (decoy data or credential).

## Script
**DAN:** There is a particular kind of quiet that settles over an office building at night. The last employee has gone home, and the first intruder has not yet arrived. In that quiet, the locks keep their own counsel. The firewall reads its rules from the top down, like a clerk who has never once been thanked. And the logs go on writing themselves into the dark, faithfully, for an audience of no one. I had a quotation from Mark Twain prepared for this moment, but the Bureau of Accurate Attribution has confiscated it, on the grounds that he never said it. So you will have to make do with me.

**DAN:** Welcome to The Panel. I'm Dan, and this is our first Security Plus episode. Around the table tonight: Claire, who explains things properly. Maggie, who doubts them. Graham, who has seen it all before and would prefer not to see it again. And Pete, who has brought jokes, although nobody asked him to.

**PETE:** Somebody had to.

**DAN:** Three topics. First, the old goals of security: confidentiality, integrity, availability, and their two companions, non-repudiation and triple-A. Second, security controls, and the two different labels the exam pins on every one of them. Third, the rest of objective one point two: physical security, and the gentle art of deception.

**DAN:** Every civilization that ever kept anything has worried about three things. Whether the wrong people could see it. Whether someone had changed it while no one was looking. And whether, on the day it was needed, it would be there at all. The Romans worried about it with wax seals. The monasteries worried about it with chained books and locked chests. And we, being modern, worry about it with a great many more acronyms. We call it the CIA triad.

**PETE:** Confidentiality, integrity, and availability. Which is funny, because that's also what my last performance review said I needed to work on.

**GRAHAM:** Two of the three, surely.

**PETE:** I'm not saying which two.

**DAN:** Claire. Properly, please.

**CLAIRE:** Confidentiality means only authorized people can read the information. Integrity means the data is stored and transferred as intended, and any change to it is authorized. Availability means the people who are allowed to use it can actually reach it when they need it. Nearly every control, every attack, and every question on this exam traces back to one of those three.

**MAGGIE:** And the exam loves to ask which one an attack hits. Ransomware is a thief who doesn't want your silver. He only wants you to pay to get your own front door back. So that's availability first. If he copies your files on the way out, before he locks them, then confidentiality is gone too. And somebody quietly changing the numbers in a payroll database? That's integrity.

**GRAHAM:** I would not wish to overstate it, but a denial-of-service attack is availability, and nothing else. Nobody has taken anything. Nobody has altered anything. One simply cannot get in. There's a certain dignity in that, I suppose.

**DAN:** There is a fourth word that keeps company with the three.

**CLAIRE:** Non-repudiation. It means a person can't deny they created or sent something. The classic example is a digital signature. If a message is signed with my private key, and only I hold that key, I can't credibly claim I never sent it.

**PETE:** Non-repudiation. The security term for when you hit reply-all, and there's no taking it back.

**MAGGIE:** That's... actually not wrong.

**CLAIRE:** Here's the trap with non-repudiation, though. A plain hash does not give you non-repudiation. A hash proves the file hasn't changed. That's integrity. But anybody can compute a hash. It's the signature, the hash encrypted with a private key, that ties the file to one particular person.

**DAN:** So a hash is integrity. A signature is integrity, plus non-repudiation.

**CLAIRE:** Exactly. Hashing gives you integrity, and signing adds non-repudiation. Keep that pair together.

**DAN:** Next. Triple-A.

**PETE:** Authentication, authorization, and accounting. Do they send a tow truck if your password breaks down on the highway?

**GRAHAM:** Only if you've kept up your membership.

**MAGGIE:** The order matters, so let's walk it. Authentication is proving who you are: a password, a token, a fingerprint. Authorization is what you're allowed to do once you're in: this folder, but not that one. Accounting is the record of what you actually did: the logs, the audit trail, the timestamps. A man's word is good, but a log is better, because a log doesn't get nervous.

**CLAIRE:** And the exam writes scenarios that blur authentication, authorization, and accounting together. If a user logs in perfectly well but can't open the finance share, that's authorization, not authentication. If the question is about proving, later, who deleted a file, that's accounting.

**GRAHAM:** I'd only add that triple-A isn't reserved for people. Machines authenticate too. A server proving who it is with a certificate is still authentication. It simply doesn't complain about it.

**DAN:** The objectives also mention authorization models and identity management, and we'll give those their own evening in the identity episode. For now, three questions. Who are you? What may you do? And what did you do?

**DAN:** Last piece of this topic. In some other, better-funded universe, there is surely a Ministry of Frameworks, with a waiting room and a ticket machine. In ours, we have NIST. Graham?

**GRAHAM:** A framework is a structured picture of what good security looks like, so that one isn't inventing it from scratch. The one you'll hear most is the NIST Cybersecurity Framework. Version two point oh has six functions: Govern, Identify, Protect, Detect, Respond, and Recover. Govern is the newcomer. It arrived in twenty twenty-four.

**CLAIRE:** And a gap analysis is simply comparing where you are against where the framework says you ought to be. Current state, target state, and the list of differences between them. That list becomes your plan.

**MAGGIE:** So if a question describes an organization measuring itself against a standard to find out what's missing, the answer is gap analysis. Not a risk assessment. Not an audit. Gap analysis.

**PETE:** Gap analysis. Also what I do every morning when I look at the coffee pot.

*[chime]*

**DAN:** A control is a promise made in advance. It says: when the trouble comes, this is what will stand in its way. Some of those promises are made of steel, some of software, and some of nothing more than a sentence in a policy that someone, somewhere, will one day be asked to sign. Graham, I'm told this is where people lose points without ever noticing.

**GRAHAM:** It is, because the exam gives every control two separate labels, and people mix up the two lists. The first label is the category. How is the control implemented? There are four: managerial, operational, technical, and physical.

**CLAIRE:** Managerial controls give oversight. Think of a risk assessment, or the process for deciding which controls to put in place. Operational controls are carried out mainly by people, like security guards and training programs. Technical controls live in hardware, software, or firmware: firewalls, antivirus, operating system permissions. And physical controls protect the premises and the hardware: locks, fences, alarms, lighting, cameras.

**MAGGIE:** A warning, though. Different study guides file a few items in different drawers. Some third-party guides call awareness training managerial. The official CompTIA material calls training operational. When two study guides disagree, at least one of them is wrong, and on exam day, it's the one that isn't CompTIA's. If it's carried out mainly by people, it's operational.

**DAN:** That's the category. And the second label?

**GRAHAM:** The type. Sometimes called the function. That's about what the control does, and when it acts. Preventive controls stop something before it happens. Detective controls notice it while it's happening, or afterward. Corrective controls repair the damage and return things to normal after an incident.

**CLAIRE:** Then there are three more control types. Directive controls tell people what they're supposed to do: a policy, an acceptable use agreement, a standard operating procedure. Deterrent controls discourage an attacker in the mind, without physically stopping him: warning signs, visible cameras, bright lighting. And compensating controls stand in for the control you're supposed to have, when you can't have it.

**PETE:** So a deterrent control is a sign that says beware of the dog, when what you actually own is a goldfish.

**GRAHAM:** Annoyingly, that's a perfect example. The sign stops nothing. It merely invites a second thought.

**DAN:** Compensating, slowly, because it's the one people guess at.

**MAGGIE:** Say you've got an old manufacturing system that can't be patched. The vendor went out of business years ago, and the machine runs a production line you can't stop. The standard says patch it. You can't. So you put it on its own isolated network segment, with tight firewall rules, and you watch it like a hawk. That isolation is a compensating control. It's a substitute that gets you to roughly the same protection by a different road.

**PETE:** So a compensating control is security duct tape.

**MAGGIE:** Planned, documented, and approved duct tape. That's the whole difference. If nobody wrote it down and signed it, it's just duct tape, and duct tape has never once passed an audit.

**DAN:** Now we put the two labels together, because the exam surely will.

**CLAIRE:** Every control gets one of each. A firewall is technical in category, and preventive in type. A security camera is physical, and detective. If it's mounted where people can see it, it's a deterrent as well. An acceptable use policy is managerial, and directive. And restoring from a backup after ransomware is corrective.

**GRAHAM:** The trick question goes like this. It describes a control, then offers four answers drawn from both lists at once: technical, preventive, physical, detective. So one must read the question for what it actually asks. If it asks for the type, they want preventive, detective, corrective, and the rest. If it asks for the category, they want managerial, operational, technical, or physical.

**DAN:** A short examination, then. A company installs bright floodlights, and posts signs warning that the property is monitored. What type of control?

**MAGGIE:** Deterrent.

**DAN:** A legacy server can't support the required encryption, so the company confines it to a single isolated vee-lan, reachable only through a jump box, with extra logging. Type?

**CLAIRE:** That's a compensating control.

**DAN:** An intrusion detection system alerts the security team to a port scan.

**GRAHAM:** Detective. It raises its hand. It doesn't intervene. If it blocked the scan, it would be an intrusion prevention system, and that would be preventive.

**DAN:** Very good. And before we leave controls, the course asks who keeps all these promises.

**CLAIRE:** Briefly, then, the security roles and teams. The chief information officer or chief security officer carries overall responsibility. An information systems security officer handles the technical side, day to day. The security operations center, the SOC, watches and responds around the clock. An incident response team takes over when something actually goes wrong. And Dev-Sec-Ops means building security into development and operations from the very beginning, rather than bolting it on at the end.

*[chime]*

**DAN:** I remember a building. Or perhaps I only remember being told about one, which at my age amounts to the same thing. It had a night guard who knew every sound it made: the radiators, the elevator settling, the particular complaint of the third stair. He said that a building, if you listen long enough, will tell you when someone is in it who shouldn't be. These days, we don't ask the guard to listen quite so hard. We give the building ears of its own. Maggie, start us with the walls.

**MAGGIE:** The exam names specific items, so know them by name. Bollards are short, stubborn posts that keep a vehicle from driving through the front entrance. An access control vestibule is a small room with two doors, where only one can be open at a time, so it lets one person through per badge. That's what stops tailgating. Then there's fencing, lighting, video surveillance, security guards, and access badges.

**GRAHAM:** The vestibule used to be called a mantrap. You'll still hear it in the field, usually from people of my vintage. The exam says access control vestibule.

**DAN:** And then the ears. The sensors. Which, I'm told, is a question someone at this table missed on a practice exam.

**PETE:** Not me. I don't even know what a microwave sensor is. Has the break room microwave been guarding us this whole time?

**CLAIRE:** A different microwave, Pete. Let's take all four, because the exam describes a sensor and asks you to name it. Infrared sensors detect heat. More exactly, changes in heat, like a warm body crossing a cool room. Pressure sensors detect weight: a mat under the carpet, or a sensor set into the floor. Microwave sensors send out pulses of microwave radio and measure what bounces back, rather like radar. And ultrasonic sensors send out sound above the range of human hearing, and listen for the echo.

**MAGGIE:** So the giveaway words are these. Heat means infrared. Weight means pressure. Radio and reflection mean microwave. Sound and echo mean ultrasonic.

**GRAHAM:** And microwave is often paired with infrared, in what's called a dual-technology sensor. Both must trip before the alarm will sound, which spares everyone a great many false alarms at three in the morning. Microwave also suits large spaces, like a parking lot or a fenced yard.

**PETE:** Let me get this straight. Microwave sees you with radio waves. Ultrasonic hears you with sound. Infrared feels the warmth of your body. And pressure simply waits, patiently, for you to step on it.

**DAN:** That's rather beautiful, Pete. And easy to remember.

**PETE:** I'll be here all week. Unless a pressure sensor finds me first.

**DAN:** Last, the gentle art of deception. Claire?

**CLAIRE:** Deception technologies are decoys. The idea is to waste an attacker's time and get early warning, because no legitimate user should ever touch them. A honeypot is a single decoy system that looks real, a fake server, say. A honeynet is a whole network of honeypots, so it feels like a real environment. A honeyfile is a fake file with a tempting name, passwords, or salary data, that raises an alert the moment someone opens it. And a honeytoken is fake data, a fake login or a fake database record, that alerts you as soon as someone tries to use it.

**MAGGIE:** What makes them so valuable is that any touch at all is suspicious. Your ordinary monitoring has to sort the honest traffic from the crooked. A honeytoken doesn't. Nobody should ever log in with that account, so if somebody does, you have your answer.

**GRAHAM:** Which returns us, rather tidily, to where we began. A honeytoken is a detective control, in the technical category. It all connects, in the end. It usually does.

**PETE:** So a honeypot is where you leave something sweet out to catch a hacker. Like leaving out cookies. Not browser cookies. Actual cookies.

**GRAHAM:** Please don't leave actual cookies in the server room.

*[chime]*

**DAN:** That's our evening. Three things to carry home with you. First: a hash proves integrity, but a digital signature adds non-repudiation, because it binds the data to a private key. Second: every control wears two labels. A category for how it's built, and a type for what it does. Read the question to see which one is wanted. And third, the sensors. Infrared is heat, pressure is weight, microwave is radio reflection, and ultrasonic is sound. The building, it turns out, still listens. We've simply taught it how. Pete, close us out.

**PETE:** Just remember, the A in CIA stands for availability. Which is more than I can say for Graham on a Friday afternoon.

**GRAHAM:** Goodnight, everyone.
