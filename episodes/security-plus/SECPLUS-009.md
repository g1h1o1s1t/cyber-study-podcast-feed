# SECPLUS-009 — Network Security Capabilities

- **Topic:** Security+ SY0-701, Lesson 9
- **Objectives:** 4.1, 4.5
- **Audio:** `audio/security-plus/SECPLUS-009.mp3`
- **Sources:** [`sources/security-plus/SECPLUS-009.md`](../../sources/security-plus/SECPLUS-009.md)
- **Panel:** Dan (host), Claire, Maggie, Graham, Pete

## Learning objectives
1. Establish, deploy, and maintain secure baselines (CIS Benchmarks, STIGs, configuration management, SCAP).
2. Harden switches, routers, and servers; plan wireless with site surveys and heat maps.
3. Compare WEP, WPA2, and WPA3 (SAE), personal vs. enterprise authentication, and NAC.
4. Write firewall rules correctly: top-down, first match, implicit deny.
5. Compare IDS/IPS types and detection methods, and choose between agent-based web filtering and a centralized proxy.

## Show notes
- **Baselines:** CIS Benchmarks and DISA STIGs. Puppet, Chef, and Ansible push and enforce them; SCAP tools check compliance.
- **Network device hardening:** change default credentials, disable unused services and ports, use SSH not Telnet, apply ACLs, log centrally.
- **Wireless:** WEP and WPS are broken. WPA2 uses a pre-shared key; WPA3 replaces it with SAE, which resists offline password guessing. Enterprise mode uses 802.1X with RADIUS.
- **Firewall rules:** processed top-down; the first match wins; anything unmatched hits the implicit deny. Put specific rules above general ones.
- **IDS/IPS:** host-based (HIDS/HIPS) vs. network-based (NIDS/NIPS). Signature-based (known patterns) vs. anomaly/behavioral (deviations from normal; NBAD, UEBA).
- **Web filtering:** agent-based (software on each device, so policy follows the user anywhere) vs. centralized proxy (one place for policy and reports across all sites).

## Script
**DAN:** In the eighteenth century, the Royal Navy discovered that a ship's crew could be kept alive on long voyages by an unglamorous list of rules. Keep the decks scrubbed, the water barrels sealed, and a measure of citrus in every man's ration. None of it was heroic. Most of it was dull. And it saved more sailors than any battle ever did. Tonight's first subject is the security equivalent of scrubbing the decks. The exam calls it a secure baseline.

**DAN:** Welcome back to The Panel. Three topics. Baselines and hardening, including wireless. Firewalls and intrusion detection, and the order of the rules. And web filtering, which cost us two questions on a practice exam. Pete?

**PETE:** I asked my firewall for its favorite movie quote. It said, you shall not pass. Then it blocked the rest of the conversation.

**DAN:** Claire.

**CLAIRE:** A secure baseline is a standard set of configuration settings for a type of system: which services run, which ports are open, password rules, logging, encryption, and so on. The exam describes three steps. Establish the baseline, usually starting from a trusted source. The two you should know are the CIS Benchmarks, from the Center for Internet Security, and the STIGs, Security Technical Implementation Guides, from the Defense Information Systems Agency. Then deploy it to every system. And then maintain it, because systems drift over time as people make changes.

**GRAHAM:** Configuration management tools do the deploying and the enforcing: Puppet, Chef, and Ansible are the common names. They describe the desired state, and keep putting systems back into it. And SCAP, the Security Content Automation Protocol, is the standard way to check, automatically, whether systems actually match the baseline.

**MAGGIE:** A baseline written down and never checked is just a wish list with a cover page.

**DAN:** Hardening, then. Network devices first.

**GRAHAM:** For switches and routers, the exam's list is sensible and short. Change the default credentials. Disable services and ports that aren't used. Manage them with secure protocols, SSH rather than Telnet, HTTPS rather than plain HTTP, SNMP version three rather than the old versions. Apply access control lists. Send logs somewhere central. Use port security. And physically lock the equipment away. Servers follow the same pattern: remove what isn't needed, patch, least privilege, host firewall, logging, and anti-malware.

**CLAIRE:** Then wireless, which starts before you install anything. A site survey measures the radio environment, and a heat map shows signal strength across the floor plan, so access points can be placed to cover the building, without spilling too far into the parking lot.

**MAGGIE:** Then the encryption, and the exam wants the order. WEP is old and broken. Don't use it. WPS, the push-button setup, is also weak and should be turned off. WPA2 is still common. In its personal mode, everyone shares a pre-shared key, and an attacker who captures the handshake can try guessing the passphrase offline, as fast as his computer allows.

**CLAIRE:** WPA3 fixes that offline guessing problem. In personal mode, it replaces the pre-shared key exchange with SAE, Simultaneous Authentication of Equals, which resists that kind of offline guessing, and gives forward secrecy. In enterprise mode, both WPA2 and WPA3 use eight-oh-two-dot-one-X, with each user authenticating individually through RADIUS, using EAP, instead of everyone sharing one password.

**PETE:** Simultaneous Authentication of Equals. The only place in the whole building where everyone's treated as equals.

**GRAHAM:** And network access control, NAC, checks devices before letting them onto the network: is the device known, is its antivirus current, is it patched? Devices that fail can be refused, or put in a quarantine network. NAC can use an agent installed on the device, or be agentless, checking from the network side. Agents see more. Agentless is easier to deploy, especially for guests.

*[chime]*

**DAN:** There's an old story about a palace guard who was given a list of orders, read from the top. The first line said: admit anyone wearing a uniform. The second line said: no one may enter the treasury. A thief in a borrowed uniform walked straight in, and the guard was later found to have obeyed his orders perfectly. Graham, the order of the rules.

**GRAHAM:** A firewall's rule set is an access control list, and it's processed from the top down. The firewall compares each packet to the first rule, then the second, and so on, and the first rule that matches decides what happens. It doesn't keep reading. So a broad "allow" near the top will override a careful "deny" further down, exactly like the palace guard. That was a practice question, and it's a favorite on the exam.

**CLAIRE:** So the rule of thumb is: specific rules above general rules. Block the one bad address first, then allow the wider network. And at the very bottom sits the implicit deny: anything that matched no rule at all is dropped. Many administrators add an explicit "deny all" at the bottom anyway, so it gets logged.

**MAGGIE:** The order of a firewall's rules is like the order of a will. Get it wrong, and the right instructions are still in there. They just don't count.

**DAN:** Then intrusion detection and prevention.

**CLAIRE:** IDS and IPS sensors come in two placements. Host-based, HIDS or HIPS, runs on one computer and watches its files, logs, and processes. Network-based, NIDS or NIPS, watches traffic on a network segment. Detection, alerting only, versus prevention, which sits inline and blocks. Snort and Suricata are the open-source names you may see.

**GRAHAM:** And the detection methods. Signature-based detection compares activity to known attack patterns. It's accurate for known attacks, and blind to new ones. Anomaly-based, or behavioral, detection learns what normal looks like, and flags deviations. It can catch new attacks, but it produces more false positives. Trend analysis looks for changes over time. Network behavior and anomaly detection, NBAD, applies this to traffic. And user and entity behavior analytics, UEBA, applies it to people and accounts: a user who suddenly downloads ten thousand files at two in the morning.

**MAGGIE:** Signature-based knows every criminal's face in the post office. Anomaly-based just notices the fellow who's acting funny, whoever he is.

**DAN:** A short examination. A new attack, never seen before, generates traffic quite unlike the network's normal pattern. Which detection method is most likely to catch it?

**CLAIRE:** Anomaly-based detection, also called behavioral detection. Signature-based detection has no signature for that new attack yet.

**DAN:** A firewall has a rule allowing all traffic from the internal network at position one, and a rule denying one compromised internal host at position five. What happens to that host's traffic?

**GRAHAM:** It's allowed. Rule one matches first. The deny never gets a look in. Move the specific rule to the top.

*[chime]*

**DAN:** And now the last subject, which is really about where the gatekeeper stands. In a castle, he stands at the gate. But what happens when half the household lives somewhere else entirely, and the gate is a hundred miles away? Claire, web filtering.

**CLAIRE:** A web filter controls which websites users can reach. It blocks malicious sites, phishing pages, and inappropriate content, and it enforces the acceptable use policy. The techniques on the exam: URL scanning, which checks addresses against lists. Content categorization, which sorts sites into categories like gambling or malware, so whole categories can be blocked. Block rules. And reputation, scoring sites by how trustworthy they've been. Many filters also decrypt and inspect HTTPS traffic, since most of the web is encrypted.

**GRAHAM:** And then the two deployment styles, which is where the practice questions went. Agent-based filtering installs software on each user's device. The filter travels with the laptop, so the same policy applies whether the user is in the office, at home, or in a hotel in another country. A centralized proxy is one filter, or one service, that all traffic passes through, so policy is managed in one place, and reports are consolidated across the whole organization.

**MAGGIE:** So read the question for the clue. If the scenario is about remote employees, and the advantage is consistent policy enforcement wherever the user happens to be, that's agent-based. The policy goes where the laptop goes. If the scenario is about standardizing filtering across branch offices, with one consolidated view of the reports, that's a centralized proxy.

**CLAIRE:** And agent-based filtering and centralized proxies are often combined. A cloud-based proxy service can act as the central point, with a small agent on each laptop sending its traffic there, wherever it is.

**PETE:** My web filter put my browsing history into a category of its own. It's called "concerning."

**GRAHAM:** I suspect that's the category most of us end up in, Pete.

*[chime]*

**DAN:** That's our evening. Three things to carry home. First: baselines come from CIS Benchmarks and STIGs, get pushed out by tools like Ansible and Puppet, and get checked with SCAP. WEP and WPS are broken, WPA3 uses SAE, and enterprise wireless uses RADIUS. Second: firewall rules run top down, first match wins, and the implicit deny catches whatever's left. Put the specific rule above the general one. Signature-based detection knows the old attacks, anomaly-based notices the new ones. And third: an agent-based web filter follows the user anywhere, and a centralized proxy gives you one place for policy and reports across every branch. The Royal Navy, I'm told, kept up the citrus ration for generations. Dull things, done every day, are what keep a crew alive. Pete, close us out.

**PETE:** Why did the hacker's hiking trip end early? He ran into a firewall. And honestly, it had very good boundaries.

**GRAHAM:** Goodnight, everyone.
