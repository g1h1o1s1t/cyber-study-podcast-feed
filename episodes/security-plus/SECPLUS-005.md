# SECPLUS-005 — Enterprise Network Architecture

- **Topic:** Security+ SY0-701, Lesson 5
- **Objectives:** 3.1, 3.2
- **Audio:** `audio/security-plus/SECPLUS-005.mp3`
- **Sources:** [`sources/security-plus/SECPLUS-005.md`](../../sources/security-plus/SECPLUS-005.md)
- **Panel:** Dan (host), Claire, Maggie, Graham, Pete

## Learning objectives
1. Explain segmentation with VLANs, subnets, and security zones, plus physical isolation and port security with 802.1X.
2. Weigh architecture considerations: cost, availability, resilience, patch availability, risk transference.
3. Place network appliances and explain active vs. passive, inline vs. tap, fail-open vs. fail-closed.
4. Compare firewall types, proxies, IDS vs. IPS, load balancers, and WAFs.
5. Choose secure remote access: TLS and IPsec VPNs, SSH, RDP, out-of-band management, and jump servers.

## Show notes
- **Segmentation:** dividing a network into zones so a breach in one doesn't reach the others. VLANs at layer 2, subnets at layer 3.
- **802.1X:** supplicant (the device) → authenticator (the switch or access point) → authentication server (RADIUS). EAP carries the credentials.
- **Air gap:** physically disconnected from other networks.
- **Fail-open** keeps traffic flowing (availability); **fail-closed** blocks it (confidentiality and integrity).
- **Firewalls:** packet filter (headers only) · stateful (tracks connections, layer 4) · layer 7 / NGFW (understands applications) · UTM (many functions in one box) · WAF (protects web apps from SQL injection, XSS).
- **Proxies:** forward = on behalf of internal clients going out · reverse = on behalf of internal servers, facing the internet.
- **IDS** detects and alerts (passive, often on a tap) · **IPS** blocks (inline).
- **IPsec:** AH = integrity and authentication, no encryption · ESP = encryption too · transport mode = host to host · tunnel mode = gateway to gateway.
- **Jump server:** the one hardened host admins connect through to reach servers.

## Script
**DAN:** When Baron Haussmann rebuilt Paris, he cut wide boulevards through the tangle of the medieval city. People still argue about why. Some say it was for light and air and commerce. Others say it was so that soldiers could move quickly, and barricades could not be raised across streets too broad to block. Both are probably true. Every network is like that city. Its streets are laid out for traffic, for convenience, for growth. And whether anyone intended it or not, that layout also decides how an intruder will move once he's inside.

**DAN:** Welcome back to The Panel. Tonight, the architecture of the enterprise network. How it's divided and why. The appliances that stand guard at its crossings. And how people get in from outside, safely. Pete?

**PETE:** I've been told a firewall is just the internet's bouncer. Which explains why mine keeps saying, sorry, you're not on the list.

**DAN:** Claire, the building blocks.

**CLAIRE:** Networks are divided into segments, so that hosts with the same security needs sit together, and traffic between segments can be controlled. At layer two, switches use virtual LANs, VLANs, to separate traffic logically, even when devices share the same physical switch. At layer three, the network is divided into subnets, and routers or firewalls control what passes between them. Groups of hosts with the same access requirements form security zones: one for database servers, one for employee laptops, one for public-facing web servers, and so on.

**MAGGIE:** And here's the practice question that got away. If a security officer decides to divide the network into parts, so that data is harder to reach and a breach in one part doesn't spread to the others, that's segmentation. It's not complicated. It's just walls between rooms.

**GRAHAM:** The public-facing zone has a traditional name you'll still see: the screened subnet, which used to be called the DMZ. Web servers that the internet must reach sit there, separated from the internal network, so that if one is compromised, the attacker is still outside the inner walls.

**DAN:** And at the edges of a network, the individual ports.

**CLAIRE:** Port security. The simplest kind is physical: disable switch ports that aren't in use. Then MAC filtering, which allows only known hardware addresses, though MAC addresses can be spoofed. The strong answer is IEEE eight-oh-two-dot-one-X, port-based network access control. Three roles. The supplicant is the device asking to connect. The authenticator is the switch or wireless access point, which holds the door. And the authentication server, usually RADIUS, checks the credentials. EAP, the Extensible Authentication Protocol, carries them. Until the device authenticates, the port passes nothing else.

**MAGGIE:** Supplicant knocks, authenticator holds the door, and RADIUS is the fellow in the back room with the list.

**GRAHAM:** And at the far end of the scale, physical isolation. An air-gapped system isn't connected to any other network at all. Industrial controls, classified systems. It's very secure and rather tiresome to manage, since updates have to be carried in by hand, on media, which, as we've discussed, is its own attack vector.

**DAN:** The exam also wants you to weigh designs against each other.

**CLAIRE:** The exam lists architecture considerations. Cost, up front and ongoing. Compute and responsiveness. Scalability, and ease of deployment. Availability. Resilience, and ease of recovery. Power. Patch availability, which matters a great deal for appliances whose vendor has stopped supporting them. And risk transference, handing infrastructure to a third party, like a cloud provider, along with some of the risk.

**GRAHAM:** And some of the risk is the important phrase. You can contract out the work. You can't contract out the blame.

*[chime]*

**DAN:** At every crossing in a well-run city, there's someone watching. Sometimes a soldier with a gate. Sometimes just a clerk with a ledger, writing down who passed. The exam distinguishes them carefully. Graham.

**GRAHAM:** Placement first. Controls at the borders between zones tend to be preventive: firewalls deciding what may pass. Controls inside a zone tend to be detective: sensors watching what's happening. And endpoints carry all three types: preventive, detective, and corrective.

**CLAIRE:** Then four pairs of device attributes. Active versus passive: an active control needs hosts configured to use it, or software installed. A passive one works without the hosts knowing it's there. Inline versus tap or monitor: an inline device sits in the cable path, so all traffic flows through it, and it can block. A tap, or a switch's mirror port, called a SPAN port, gives a copy of the traffic to a monitoring device, which can watch but can't stop anything.

**MAGGIE:** And fail-open versus fail-closed. When the device breaks, does traffic keep flowing, or does everything stop? Fail-open favors availability: the business keeps running, unprotected. Fail-closed favors confidentiality and integrity: nothing gets through, including your customers. A bank vault fails closed. A fire exit fails open. Neither one is wrong. They're just answering different questions.

**DAN:** Firewalls, then, from the simplest to the cleverest.

**CLAIRE:** A packet filtering firewall looks only at headers: source and destination address, protocol, and port. It applies an access control list, rule by rule. A stateful firewall, at layer four, also tracks connections, so it knows whether a packet belongs to a conversation that was properly started. A layer seven firewall understands the application itself, so it can tell real web traffic from something pretending to be web traffic on port four-forty-three. A next-generation firewall, an NGFW, combines that application awareness with things like user-based rules and intrusion prevention. And unified threat management, UTM, bundles many functions into one appliance: firewall, anti-malware, intrusion prevention, spam filtering, content filtering, VPN.

**GRAHAM:** One thing about rule lists, which we'll come back to in the network security episode. Firewalls read their rules from the top down, and they act on the first match. So a broad "allow" near the top will quietly override a careful "deny" further down. Order is everything. Most firewalls end with an implicit deny: anything not explicitly allowed is dropped.

**PETE:** So the firewall's real hobby is setting boundaries.

**MAGGIE:** Healthier than most of us.

**DAN:** Then the other appliances.

**CLAIRE:** A web application firewall, a WAF, protects web applications specifically. It inspects HTTP traffic for attacks like SQL injection and cross-site scripting. A forward proxy makes requests to the internet on behalf of internal users, so it can filter, log, and cache. A reverse proxy does the opposite: it sits in front of internal servers, accepting requests from the internet on their behalf. An intrusion detection system, IDS, watches traffic and raises alerts. It's passive, often fed from a tap. An intrusion prevention system, IPS, sits inline and can actually block.

**GRAHAM:** And a load balancer spreads requests across a pool of servers, so no one server is overwhelmed, and a failed one can be bypassed. It schedules by round robin, or by whichever server has the fewest connections, and it runs health checks to notice when a server has died. Session persistence keeps one user on the same server for the length of her visit.

**PETE:** A load balancer is basically a good restaurant host. Spreads the customers around, so no waiter cries in the kitchen.

**DAN:** A short examination. A device must be able to block attacks as they happen, so where does it go?

**MAGGIE:** Inline. And it's an IPS, not an IDS.

**DAN:** The company wants to protect its public web servers from SQL injection.

**CLAIRE:** That calls for a web application firewall.

**DAN:** Internal users' web traffic must be filtered and logged on the way out.

**GRAHAM:** A forward proxy.

*[chime]*

**DAN:** The walls are built, the gates are guarded. And then, inevitably, someone must work from a hotel, a kitchen table, or a branch office three states away. The question becomes how to bring a stranger through the wall without opening the wall. Claire.

**CLAIRE:** A virtual private network, a VPN, builds an encrypted tunnel across an untrusted network. Two shapes. Remote access, or client-to-site, connects one user to the organization. Site-to-site connects two whole networks, like a branch office and headquarters, usually between two gateways. Two main technologies. TLS-based VPNs use the same protection as secure websites, with certificates to authenticate the machines, and often RADIUS to check the user.

**GRAHAM:** And IPsec, which works at the network layer. Two protocols inside it, and the exam likes the difference. The Authentication Header, AH, signs the packet for integrity and authentication, but does not encrypt the contents. The Encapsulating Security Payload, ESP, encrypts as well. Then two modes. Transport mode protects the payload between two hosts. Tunnel mode wraps the entire original packet inside a new one, and it's used between gateways, across the internet. The keys are negotiated by IKE, the Internet Key Exchange. Version two improved support for remote access clients.

**MAGGIE:** AH is a wax seal on an open letter. Everyone can read it, but nobody can change it unnoticed. ESP puts the letter in an envelope first.

**DAN:** And for the administrators themselves?

**CLAIRE:** Remote Desktop Protocol, RDP, gives a graphical session on a Windows machine. Secure Shell, SSH, gives an encrypted command line, usually to Linux and network devices, and it can authenticate with keys instead of passwords. Both should never be left open directly to the internet.

**GRAHAM:** Which brings us to the two patterns the exam names. Out-of-band management uses a separate path, a separate network, a dedicated VLAN, or even a serial console connection, so that administration traffic never mixes with ordinary traffic, and still works when the main network is down. And a jump server, sometimes called a jump box, is one hardened host that administrators connect to first. From there, and only from there, they reach the servers they manage. The servers accept administrative connections from the jump server alone.

**MAGGIE:** It's the one door in the building with a guard. You can have a hundred rooms, but you only have to watch one hallway.

**PETE:** Finally, a server with a good set of hops.

**GRAHAM:** I don't think that one quite works, Pete.

**PETE:** It works if you say it with conviction.

**DAN:** And admins should connect from secure administrative workstations, SAWs: locked-down machines used for nothing but administration. No email, no web browsing, no games of solitaire at lunch.

*[chime]*

**DAN:** That's our evening. Three things to carry home. First: segmentation divides the network into zones with VLANs and subnets, and eight-oh-two-dot-one-X makes a device prove itself before the port opens. Supplicant, authenticator, and RADIUS. Second: inline devices can block, taps only watch. An IDS alerts, an IPS stops. Firewalls read rules top down, first match wins. Fail-open keeps the lights on, fail-closed keeps the doors shut. And third: AH signs, ESP encrypts. Tunnel mode wraps the whole packet between gateways. And administrators come in through one jump server, never straight from the street. Haussmann's boulevards are still there, by the way. They carry mostly taxis now. Pete, close us out.

**PETE:** The most secure network in the world is the one that's completely air-gapped. Which is also how my teenage son describes his bedroom.

**GRAHAM:** Goodnight, everyone.
