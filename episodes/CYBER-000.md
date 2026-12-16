# CYBER-000 — Sample: Is the Perimeter Dead?

- **Topic:** Cybersecurity (format sample / trailer)
- **Audio:** `audio/CYBER-000.mp3` (about 2.5 minutes)
- **Sources:** [`sources/CYBER-000.md`](../sources/CYBER-000.md)
- **Panel:** Dan (host), Claire, Maggie, Graham, Pete

## Learning objectives
1. Explain the core idea of zero trust: no implicit trust based on network location.
2. Distinguish zero trust from defense in depth, and explain why they complement each other.
3. Describe lateral movement and why both approaches aim to limit it.

## Show notes
A short sample of the panel format. The panel debates whether "the perimeter is dead," lands on zero trust plus defense in depth, and identifies lateral movement as the shared target. The full episode would continue with the CIA triad and patch management.

## Script
**DAN:** Welcome to The Panel. I'm Dan, and with me are Claire, Maggie, Graham, and Pete. Three topics this week: whether the network perimeter is dead, the CIA triad, and why patching is still so hard. Claire, let's start with you. Zero trust. Is the perimeter really dead, or is that a vendor slogan?

**PETE:** Before she answers, can I just say, zero trust is the first security model that matches my personality.

**GRAHAM:** We've been on the air for twenty seconds, Pete.

**CLAIRE:** Zero trust is part vendor slogan and part real security idea, and the security idea is sound. Zero trust says you never trust a request just because it comes from inside the network. You verify every user and every device, every time, and you give them the least access they need. NIST wrote it up as Special Publication 800-207, so it's not just marketing.

**MAGGIE:** I'd push back on "the perimeter is dead," though. Firewalls didn't go anywhere. What changed is that the perimeter stopped being the only thing you rely on. That's defense in depth. Layers, so when one fails, the next one catches it.

**PETE:** Layers. So defense in depth is basically security lasagna.

**MAGGIE:** Most people use an onion for that one.

**PETE:** Even better. Get through one layer, and there's another one waiting to make the attacker cry.

**GRAHAM:** Annoyingly, that's correct. The castle wall was never the problem. The problem was that once you were past the gate, everyone assumed you belonged there. Attackers would phish one laptop, and then wander the halls for months.

**PETE:** In fairness to the castle-and-moat model, it is literally medieval.

**DAN:** So lateral movement is really what zero trust is going after.

**CLAIRE:** Yes, stopping lateral movement is exactly what zero trust is for. Segment the network, require strong authentication, and keep checking. If an attacker lands on one machine, they shouldn't be able to reach everything else from it.

**MAGGIE:** Fine, I'll concede that. But zero trust doesn't mean you throw out the firewall.

**GRAHAM:** Nobody is throwing out the firewall, Maggie. We're just no longer letting it do all the work.

**DAN:** All right. Next up, the CIA triad.

**PETE:** Which, for the record, is not a spy agency. Although it does keep secrets.

**DAN:** Thank you, Pete.

*[chime: skip to closing]*

**DAN:** That's the show. Three things to take with you. Zero trust means verify every request, not just the ones from outside. Defense in depth means layered controls, like Pete's onion, so no single failure sinks you. And lateral movement is what both of them are trying to stop. Pete, anything to close us out?

**PETE:** Just that I'd tell you a UDP joke, but I'm not sure you'd get it.

**GRAHAM:** Goodnight, everyone.
