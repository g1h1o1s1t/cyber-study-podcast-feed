# SECPLUS-010 — Endpoint and Mobile Security

- **Topic:** Security+ SY0-701, Lesson 10
- **Objectives:** 2.5, 4.1 (mobile, ICS/SCADA), 4.5 (OS security, EDR/XDR, FIM, UBA)
- **Audio:** `audio/security-plus/SECPLUS-010.mp3`
- **Sources:** [`sources/security-plus/SECPLUS-010.md`](../../sources/security-plus/SECPLUS-010.md)
- **Panel:** Dan (host), Claire, Maggie, Graham, Pete

## Learning objectives
1. Name and apply the mitigation techniques in objective 2.5.
2. Use Group Policy (linking GPOs to OUs), SELinux, allow lists, and file integrity monitoring to enforce configuration.
3. Compare antivirus, EDR, XDR, HIDS/HIPS, and UEBA.
4. Harden ICS/SCADA with segmentation and data diodes.
5. Compare mobile deployment models (BYOD, COPE, CYOD, COBO), MDM, and the risks of each connection method.

## Show notes
- **2.5 mitigations:** segmentation, access control, application allow list, isolation, patching, encryption, monitoring, least privilege, configuration enforcement, decommissioning, hardening.
- **Hardening:** encryption, endpoint protection, host-based firewall, HIPS, disable unused ports and protocols, change defaults, remove unnecessary software.
- **Group Policy:** a GPO linked to an OU applies to the users and computers in that OU. To target one department, put its accounts in their own OU and link the GPO there.
- **SELinux:** mandatory access control for Linux.
- **FIM:** alerts when important system files change.
- **EDR** watches and responds on endpoints · **XDR** correlates endpoints, network, cloud, and email · **UEBA** baselines user and device behavior.
- **Data diode:** lets data flow in only one direction.
- **Mobile models:** BYOD (employee owns) · COPE (company owns, personal use allowed) · CYOD (employee picks from a company list) · COBO (company owns, business only).
- **Connection risks:** evil twin Wi-Fi, Bluetooth pairing, NFC, tethering.

## Script
**DAN:** In the days of sail, every ship carried a ship's surgeon. He was not expected to prevent the battle, or the storm, or the fever that came aboard at the last port. He was expected to keep each sailor, one at a time, alive long enough for the ship to reach home. There's something of that in endpoint security. The network may be breached. The perimeter may be gone. And still, on every desk and in every pocket, there's a single machine that must be kept well.

**DAN:** Welcome back to The Panel. Three topics. The mitigation techniques the exam lists, and hardening. Configuring and watching endpoints, including Group Policy, which cost us a question. And mobile devices, which are endpoints that wander off. Pete?

**PETE:** I asked our IT department how to start the antivirus. They said, just cough on the monitor.

**GRAHAM:** Please don't cough on the monitors.

**DAN:** Claire, objective two point five.

**CLAIRE:** Objective two point five is a list of mitigation techniques, and it's worth knowing by name. Segmentation: dividing the network so a problem can't spread. Access control: permissions and access control lists. An application allow list: only approved software is allowed to run, and everything else is blocked by default. Isolation: cutting a system off entirely, for instance an infected laptop. Patching. Encryption. Monitoring. Least privilege. Configuration enforcement: making sure systems stay matched to their baseline. Decommissioning: retiring systems properly, so they don't linger. And hardening techniques.

**MAGGIE:** And the allow list deserves a moment. A block list says, "these programs are forbidden," and hopes it thought of everything. An allow list says, "only these programs may run," and nothing else gets a chance. The first is a list of known troublemakers. The second is a guest list.

**GRAHAM:** Then the hardening techniques the exam names. Encryption, full disk and removable media. Installing endpoint protection. A host-based firewall, and a host-based intrusion prevention system. Disabling ports and protocols that aren't needed, including physical ports, like unused USB. Changing default passwords. And removing unnecessary software, because every program you don't need is attack surface you're keeping for no reason.

**DAN:** And the special cases?

**CLAIRE:** Industrial control systems need strict segmentation, strong authentication, and sometimes a unidirectional gateway, also called a data diode. It lets data flow in only one direction, out of the control network to be monitored, for instance, but never back in. Physics, not configuration, enforces it. And for embedded systems and real-time operating systems, which often can't be patched or hardened much, the best defense is choosing devices with good security from the start, and isolating them.

*[chime]*

**DAN:** A household runs on rules: who locks the door, who banks the fire, when the lamps go out. In a large household, those rules must be written down, and handed to each servant in turn. In a Windows domain, the written rules are called Group Policy. Graham.

**GRAHAM:** Group Policy Objects, GPOs, are collections of settings: password rules, which software may run, whether USB drives are allowed, what the desktop looks like, and a great deal more. A GPO is linked to a container in Active Directory, usually an organizational unit, an OU, and it applies to the users and computers inside that container. So the way to apply settings to one department only is to organize that department's accounts into their own OU, and link the GPO there.

**CLAIRE:** That Group Policy scenario was the practice question. An administrator needs to enforce specific access rights for only the marketing department, on an Active Directory network. The most effective answer was linking a GPO to the organizational unit containing the marketing users. Not editing every account by hand, and not a policy for the whole domain.

**MAGGIE:** The GPO is the letter. The OU is the mailbox. If you want only marketing to read it, put it in marketing's mailbox.

**PETE:** Group Policy is the only policy in the whole office that everybody actually follows. Mostly because nobody gets a choice.

**CLAIRE:** On the Linux side, the exam names SELinux, Security-Enhanced Linux, which adds mandatory access control. Even the root user is limited by its policies. And file integrity monitoring, FIM, watches important system files and alerts when one changes unexpectedly. If an attacker replaces a system program with his own version, FIM notices.

**DAN:** And watching the endpoints in real time.

**GRAHAM:** Traditional antivirus matches files against signatures of known malware. Useful, and limited. Endpoint detection and response, EDR, goes further. It records what happens on the endpoint, processes, network connections, file changes, and looks for suspicious behavior, then lets responders investigate, and isolate the machine remotely if needed. Extended detection and response, XDR, joins EDR's data with data from the network, the cloud, email, and identity systems, so an attack can be followed across all of them.

**MAGGIE:** EDR watches each house on the street. XDR reads all the houses' diaries at once, and notices that the same stranger visited every one of them.

**CLAIRE:** Then user behavior analytics, UBA, or user and entity behavior analytics, UEBA. It learns what's normal for each user and device, and flags what isn't. A user who normally logs in from Georgia, during the day, suddenly logs in from overseas at three in the morning and starts copying the payroll files. And host-based intrusion detection and prevention, HIDS and HIPS, which watch an individual system for signs of attack, and in the prevention case, block them.

*[chime]*

**DAN:** There's an old saying among shepherds that the sheep that stays with the flock is everyone's concern, but the one that wanders is the shepherd's alone. Phones and tablets wander. They go to coffee shops, airports, and other countries, and every so often they're left behind in a taxi. Maggie.

**MAGGIE:** First, who owns the thing, because the exam asks. Bring your own device, BYOD: the employee owns it, and uses it for work. Cheapest for the company, hardest to control. Corporate owned, personally enabled, COPE: the company owns it, but lets the employee use it personally too. Choose your own device, CYOD: the employee picks from a list of company-approved models. And corporate owned, business only, COBO: the company owns it, and it's for work alone. The most control, and the least popular.

**PETE:** I brought my own device to the office potluck. They said a tablet doesn't count as a side dish.

**CLAIRE:** Then mobile device management, MDM, is the central tool for controlling all of those mobile devices. It enforces passcodes and encryption, pushes apps and settings, and can locate, lock, or remotely wipe a lost device. On personally owned devices, it often keeps work data in a separate, managed container, so a remote wipe removes the company's data without touching the family photos.

**GRAHAM:** Full device encryption is expected on every mobile device. Modern phones encrypt by default once a passcode is set. And removable storage, like a memory card, should be encrypted as well.

**DAN:** And the many ways a phone talks to the world.

**CLAIRE:** The exam lists them with their risks. Cellular: generally the most secure, though subject to things like SIM swapping. Wi-Fi: watch for rogue access points and the evil twin, a fake network with the same name as a real one, set up to intercept traffic. Bluetooth: keep devices non-discoverable, and be careful what you pair with. Near-field communication, NFC, used for tap-to-pay, works only at a few centimeters, which helps, but it's still a radio. And tethering, sharing a phone's connection as a hotspot, can create an unmanaged path around the company's network controls.

**MAGGIE:** An evil twin is the oldest trick there is. Somebody hangs up a sign with your inn's name on it, a little closer to the road, and serves your guests bad whiskey.

**GRAHAM:** And location services. GPS, and indoor positioning. Geofencing uses location to trigger rules, for example, disabling the camera while the device is inside a secure facility, or allowing login only from the office. And location can also leak: photos often carry GPS coordinates in their metadata, which can reveal where someone lives or works.

*[chime]*

**DAN:** That's our evening. Three things to carry home. First: know the two point five mitigations by name, and remember that an allow list permits only what's approved, while a block list forbids only what's known. Data diodes let industrial data flow one way only. Second: to apply settings to one department, put its accounts in their own OU, and link the GPO there. EDR watches and responds on each endpoint, XDR correlates across everything, and UEBA notices behavior that isn't normal. And third: BYOD is theirs, COPE is ours but shared, CYOD is theirs from our list, COBO is ours alone. MDM can lock and wipe, and an evil twin is a fake network wearing a real one's name. The ship's surgeon, I'm told, rarely won any medals. But he usually brought most of the crew home. Pete, close us out.

**PETE:** Why did the computer refuse to download the file? It didn't want to catch anything.

**GRAHAM:** Goodnight, everyone.
