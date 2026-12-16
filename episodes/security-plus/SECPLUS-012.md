# SECPLUS-012 — Incident Response, Forensics, and Monitoring

- **Topic:** Security+ SY0-701, Lesson 12
- **Objectives:** 4.4, 4.8, 4.9
- **Audio:** `audio/security-plus/SECPLUS-012.mp3`
- **Sources:** [`sources/security-plus/SECPLUS-012.md`](../../sources/security-plus/SECPLUS-012.md)
- **Panel:** Dan (host), Claire, Maggie, Graham, Pete

## Learning objectives
1. Put the incident response phases in order, and explain training, testing, root cause analysis, and threat hunting.
2. Apply forensic concepts: legal hold, chain of custody, acquisition, order of volatility, preservation, reporting, e-discovery.
3. Choose the right data source for an investigation, and know what packet captures can and can't show.
4. Explain SIEM collection, aggregation, correlation, alert tuning, NetFlow, and archiving.

## Show notes
- **IR phases (CompTIA):** preparation → detection → analysis → containment → eradication → recovery → lessons learned.
- **Testing:** tabletop (discussion) · simulation (practice the response, no live systems harmed).
- **Root cause analysis:** keep asking why (the "five whys") until you reach the real cause.
- **Threat hunting:** proactive searching for attackers who haven't triggered an alert.
- **Order of volatility:** CPU registers and cache → RAM → temporary files and swap → disk → remote logs → physical configuration → archives. Collect the most volatile first.
- **Preservation:** write blocker, hash the original and the image, keep a chain of custody.
- **Legal hold:** an order to preserve relevant data; normal deletion stops.
- **Packet captures** show headers, addresses, ports, timing, and unencrypted payloads. They don't show the content of properly encrypted communications.
- **SIEM:** collects, normalizes, and correlates logs; tune to cut false positives without creating false negatives.

## Script
**DAN:** When a great fire broke out in an old city, it was the bucket brigades that people remembered, passing water hand to hand toward the flames. But the cities that survived their fires were the ones that had done something far less memorable, weeks or years before. They had decided who would lead, where the water would come from, which streets would be the firebreaks, and who would ring the bell. The heroism happened on the night. The survival was arranged in advance. Incident response is the same.

**DAN:** Welcome back to The Panel. Tonight, three topics. The incident response process, from preparation to lessons learned. Digital forensics, and keeping evidence fit for a courtroom. And the data sources and tools that tell us something's wrong in the first place. Pete?

**PETE:** We had a lessons learned meeting at work last week. The main lesson we learned is that we should have held the lessons learned meeting three incidents ago.

**DAN:** Claire, the phases, in order.

**CLAIRE:** CompTIA's incident response process has seven phases. Preparation: building the team, the plan, the tools, and the communication paths before anything happens. Detection: noticing that something may be wrong, from alerts, logs, users, or outside reports. Analysis: confirming it's a real incident, working out its scope and impact, and prioritizing it. Containment: stopping it from spreading, by isolating systems or segmenting the network. Eradication: removing the cause, the malware, the compromised accounts. Recovery: restoring systems to normal and watching them closely. And lessons learned: reviewing what happened, and improving the plan.

**MAGGIE:** And the order is a favorite question. Contain before you eradicate. You put the fire out in one room before you start rebuilding the walls. Somebody always wants to skip straight to rebuilding.

**GRAHAM:** Preparation deserves a word more, because it's where the plan for communication lives. A call list of who to contact. A rule of need to know, so details don't leak. And out-of-band communication: if the attacker may be reading your email, don't coordinate the response by email. Use phones, or a separate system. And the team isn't only technical. Legal, human resources, and public relations all have a part.

**DAN:** And testing the plan.

**CLAIRE:** The exam names two methods for testing the incident response plan. A tabletop exercise: the team sits together while a facilitator presents a scenario, and everyone talks through what they'd do. No systems are touched. And a simulation, which acts the response out more realistically, sometimes with a red team playing the attacker, but still without risking production. Then, after a real incident, root cause analysis. One technique is the five whys: ask why it happened, then why that happened, and keep going until you reach the cause you can actually fix.

**PETE:** Five whys. My son does that every night at bedtime. Why do I have to go to bed? Why? Why? We rarely reach a root cause. We usually reach a cookie.

**GRAHAM:** And threat hunting is the opposite posture to incident response. Instead of waiting for an alert, hunters go looking for attackers who are already inside and haven't been detected, starting from intelligence about how particular threats behave.

*[chime]*

**DAN:** In the courts of old England, a piece of evidence was only as good as the story of its journey. Who found the letter, who carried it, who kept the key to the drawer it was locked in. Break the story anywhere, and the letter might as well never have been found. Graham, digital forensics.

**GRAHAM:** The aim is to collect and analyze evidence so that it would stand up in court, even if the case never goes there. Several terms. A legal hold is an instruction to preserve any data relevant to a legal matter. Normal deletion and rotation stop, for those records. Chain of custody is the documented record of everyone who handled a piece of evidence, when, and why, from collection to the courtroom. Any gap, and the defense will ask what happened during it.

**CLAIRE:** Then acquisition, and the order of volatility. Some evidence vanishes the moment the power is cut, so you collect the most fragile first. CPU registers and cache. Then system memory, RAM, which holds running processes, network connections, and sometimes encryption keys. Then temporary files and swap space. Then the disk itself. Then remote logs and monitoring data. Then the physical configuration and network layout. And last, archived media, like backup tapes, which will keep.

**MAGGIE:** It's like interviewing witnesses at a party. Talk to the fellow who's leaving first. The one asleep on the couch will still be there in the morning.

**GRAHAM:** And preservation. When imaging a disk, use a write blocker, a device that lets you read the drive without changing a single bit of it. Take a cryptographic hash of the original, and of the image, and show that they match. Work only on a copy, never the original. Bag and seal the physical evidence, and store it securely.

**CLAIRE:** Then reporting: an objective account of what was found, how, and what it means, written so that another examiner could repeat the work and reach the same result. And e-discovery: the process of identifying, collecting, and handing over electronically stored information for legal proceedings, searchable, and protected from tampering.

**PETE:** We have a chain of custody at home for the television remote. Nobody admits to touching it. And yet it always ends up in the couch.

**MAGGIE:** That's not a chain of custody, Pete. That's a cold case.

*[chime]*

**DAN:** A lighthouse keeper's log was a dull document. Wind from the southwest, light trimmed at dusk, a schooner passing at nine. And yet when a ship went down, the inquiry always began with the keeper's log. Logs are boring every day except the one that matters. Claire, the data sources.

**CLAIRE:** The exam lists them, and asks which one answers which question. Firewall logs: which connections were allowed or blocked, between which addresses and ports. IPS and IDS logs: which attack signatures fired. Network logs from routers and switches. Endpoint logs, from antivirus and EDR. Operating system security logs, which record logins, failed logins, and permission changes. On Windows, that's the Security log in Event Viewer. On Linux, the authentication logs. Application logs, from web servers and databases. And metadata: email headers showing the path a message took, file timestamps, web request headers.

**GRAHAM:** Then packet captures, which got away from us on a practice exam. A packet capture records the actual network traffic. It shows source and destination addresses, ports, protocols, timing, and the full contents of any unencrypted traffic. What it does not show is the content of properly encrypted communications. You'll see that a TLS session happened, between which machines, and how much data moved. You won't see what was said inside it, without the keys.

**MAGGIE:** A packet capture can tell you two people met in the park, how long they talked, and that one of them left with a heavy bag. If they whispered in code, you don't get the conversation.

**CLAIRE:** Then dashboards and automated reports, which summarize all of that log data. And vulnerability scan results, which are also a data source when you're asking whether an attacker could have used a known weakness.

**DAN:** And the tool that holds it all together.

**GRAHAM:** A SIEM, security information and event management. It collects logs from everywhere, by agents on hosts or by listening for syslog, and aggregates them in one place. It normalizes them, so a username field looks the same whether it came from a firewall or a database, and that depends on time synchronization, so events from different systems line up. Then it correlates: it applies rules that connect events across systems. Five failed logins on the VPN, followed by a success from a new country, followed by a large download. And it alerts.

**CLAIRE:** Then alert tuning. Too many false positives, and analysts drown in noise and start ignoring alerts. That's called alert fatigue. But tune too aggressively, and you create false negatives, real attacks that raise no alert. The goal is fewer false positives without more false negatives. And archiving: keep logs for long enough to investigate incidents discovered months later, and to meet legal requirements.

**MAGGIE:** A smoke alarm that goes off every time you make toast gets its battery pulled. And then the house burns down on a Tuesday.

**GRAHAM:** Two more monitoring tools the exam names. NetFlow, which records summaries of traffic, who talked to whom, on which ports, and how much, without capturing the contents. It's far lighter than full packet capture. And SNMP traps, which are alerts that network devices send on their own when something changes, like an interface going down. And SCAP, which we met in the baselines episode, for checking configurations against benchmarks.

**PETE:** I'd tell you a joke about a SIEM, but it would need to be correlated with three other jokes before anyone noticed it.

*[chime]*

**DAN:** That's our evening. Three things to carry home. First, the incident response phases, in order. Preparation, detection, analysis, containment, eradication, recovery, and lessons learned. Contain before you eradicate. Tabletops talk, simulations act. Second: in forensics, collect the most volatile evidence first, registers and memory before disk. Use a write blocker, hash everything, and never let the chain of custody break. And third: a packet capture shows who talked, when, and how much, and the contents of anything unencrypted, but not the contents of encrypted traffic. A SIEM aggregates, normalizes, and correlates, and alert tuning cuts false positives without creating false negatives. The lighthouse logs, I'm told, are still kept in archives along the coast. Someone, somewhere, still reads them. Pete, close us out.

**PETE:** Why did the incident response team bring a ladder to the meeting? They heard the issue had been escalated.

**GRAHAM:** Goodnight, everyone.
