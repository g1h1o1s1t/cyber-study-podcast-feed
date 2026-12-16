# SECPLUS-007 — Resilience and Site Security

- **Topic:** Security+ SY0-701, Lesson 7
- **Objectives:** 3.4, 4.2 (with 1.2 physical security)
- **Audio:** `audio/security-plus/SECPLUS-007.mp3`
- **Sources:** [`sources/security-plus/SECPLUS-007.md`](../../sources/security-plus/SECPLUS-007.md)
- **Panel:** Dan (host), Claire, Maggie, Graham, Pete

## Learning objectives
1. Walk the asset lifecycle: acquisition, assignment, tracking, and disposal (sanitization, destruction, certification).
2. Explain backup choices: onsite/offsite, frequency, encryption, snapshots, replication, journaling, and full/incremental/differential.
3. Compare high availability methods: load balancing vs. clustering, active/active vs. active/passive.
4. Choose between hot, warm, and cold sites; explain geographic dispersion, platform and vendor diversity, multi-cloud.
5. Describe continuity of operations, capacity planning, resilience testing, and power protection.

## Show notes
- **Disposal:** sanitization (wipe for reuse) · destruction (shred, degauss, incinerate) · certification (documented proof it was done).
- **Offsite backups:** encrypt them. A backup in transit is data at rest on wheels.
- **Backup types:** full (everything) · incremental (changes since the last backup of any kind; fast to back up, slow to restore) · differential (changes since the last full; grows daily, faster restore).
- **Snapshots** capture a point in time; **replication** copies continuously; **journaling** records changes so they can be replayed.
- **Sites:** hot (ready now, expensive) · warm (equipment, not current data) · cold (space and power only, cheapest, slowest).
- **Testing:** tabletop (talk it through) · simulation · failover (actually switch over) · parallel processing (run both at once and compare).
- **Power:** UPS (bridges seconds to minutes) · generator (hours to days) · PDU (distributes power, can be managed remotely).

## Script
**DAN:** In the great libraries of antiquity, the scholars made copies. Not for profit, and not for pride. They made copies because they had learned, at great cost, that fire is patient, and that any single scroll, however treasured, is always one careless lamp away from ash. The library at Alexandria is remembered for what it lost. Far less is said about the scrolls that survived, because some forgotten clerk had made a second copy, and sent it somewhere else. Tonight is about that clerk.

**DAN:** Welcome back to The Panel. Three topics. Knowing what you own, from the day it arrives to the day it's destroyed. Backups, and the many ways of keeping a second copy. And resilience: staying up when parts of the world come down. Pete?

**PETE:** My doctor told me I should make more backups. I said, I take backups, not chances. He said, that was about your posture.

**DAN:** Claire, begin with the assets.

**CLAIRE:** Objective four point two follows an asset through its life. It begins with acquisition and procurement: buying from trusted suppliers, and making sure security requirements are part of the purchase. Then assignment and accounting: every asset gets an owner who's responsible for it, and a classification that says how sensitive it is. Then monitoring and tracking: keeping an inventory, and enumerating what's actually on the network, because the two rarely match. Tools for this include a configuration management database, a CMDB, mobile device management for phones and tablets, and network scanning to find what nobody wrote down.

**MAGGIE:** You can't protect what you don't know you have. Every audit I've ever seen found a server in a closet that somebody swore was decommissioned in two thousand nineteen.

**GRAHAM:** And then the end of life, which is where data walks out of the building. The exam's terms. Sanitization means wiping the data so thoroughly the device can be safely reused, for example overwriting it, or a cryptographic erase that destroys the encryption key. Destruction means the device itself is ruined: shredding, pulverizing, incineration, or degaussing, which uses a powerful magnet to scramble magnetic media. And certification is the documented proof, usually from a disposal vendor, that it was done. Without the certificate, you've only got their word.

**CLAIRE:** One detail the exam likes: degaussing works on magnetic media, hard disks and tapes. It does nothing to a solid-state drive, which stores data electrically, not magnetically. For SSDs, use cryptographic erase, a secure erase command, or physical destruction.

**MAGGIE:** And data retention. Some data must be kept for a set number of years by law. Some must be destroyed after a set time. Disposal isn't just "get rid of it." It's "get rid of it when the rules say so, and not a day before."

*[chime]*

**DAN:** The second copy, then. Graham, the questions every backup plan must answer.

**GRAHAM:** Where, how often, how protected, and how quickly you can get it back. Onsite backups are fast to restore, but they share the fate of the building. If there's a fire, they burn with everything else. Offsite backups survive the disaster, but they take longer to recover. Most organizations want both. Frequency is set by how much data the business can afford to lose. If losing a day's work is unacceptable, you can't back up once a week.

**CLAIRE:** And backups must be encrypted, especially offsite. That cost us a practice question. If backups contain personal data, and they travel to another site, privacy rules expect them to be encrypted. A tape in a courier's van, or a disk in a storage locker, is exactly the kind of thing that gets lost.

**MAGGIE:** A backup is a copy of everything you're trying to protect, all in one place, and it's portable. If that's not worth a lock, I don't know what is.

**DAN:** The types of backup.

**CLAIRE:** A full backup copies everything. Simple to restore, but slow and large. An incremental backup copies only what changed since the last backup of any kind. Fast to make each day, but to restore, you need the last full backup plus every incremental since, in order. A differential backup copies everything that changed since the last full backup. It grows a little each day, but restoring needs only two pieces: the last full, and the latest differential.

**GRAHAM:** Then the newer techniques on the exam. A snapshot captures the state of a system or volume at a single moment, often used for virtual machines, so you can roll back. Replication copies data to another location continuously, or nearly so, which keeps a standby current. And journaling records every change as it happens, so changes can be replayed after a failure, right up to the moment things went wrong.

**MAGGIE:** And the part everyone forgets. Recovery. A backup you've never restored is a rumor. Test the restore, or you don't have a backup. You have a hope.

**PETE:** I tested my backups once. Turned out I'd been carefully backing up an empty folder for three years. Very reliably, though.

**GRAHAM:** That's more common than you'd think, Pete. Genuinely.

*[chime]*

**DAN:** In the old naval yards, every ship carried two of the things it could not live without. Two anchors, two pumps, a spare mast lashed along the deck. Not because the sailors were pessimists, but because the sea had taught them a quiet kind of arithmetic. Maggie, the arithmetic of staying up.

**MAGGIE:** High availability means the system stays up with very little downtime. Two ways to share the work. Load balancing spreads requests across several servers, and if one dies, the others take its share. Clustering ties servers together so they act as one, sharing the same data. Clusters come in two flavors. Active-active: every node is working all the time. Active-passive: one node works, and the other waits, ready to take over the moment the first one fails.

**CLAIRE:** Then the sites, if the whole building is lost. A hot site is fully equipped and running, with current data, ready to take over within minutes or hours. It's the most expensive. A warm site has the equipment, but not current data, so it takes days to bring up. A cold site is only a space with power and connectivity. Cheapest, and slowest, perhaps weeks. A cloud recovery site is the modern option, standing up resources only when they're needed.

**PETE:** Hot, warm, and cold. It's the Goldilocks of disaster recovery. One's too expensive, one's too slow, and one is just right, depending on your budget.

**GRAHAM:** And geographic dispersion. The recovery site should be far enough away that the same hurricane, flood, or regional power failure won't take out both. Then diversity. Platform diversity means not running everything on one operating system or one technology, so one flaw can't take everything down. Vendor diversity means not depending on a single supplier. And multi-cloud means spreading across more than one cloud provider, so one provider's outage isn't your outage.

**MAGGIE:** Don't put all your eggs in one basket. And don't buy all your baskets from the same fellow, either.

**DAN:** And the planning that sits around all of it.

**CLAIRE:** Continuity of operations, COOP, is planning to keep essential functions running during and after a disruption. Capacity planning makes sure there are enough resources, and the exam names three kinds: people, technology, and infrastructure. People matters. Cross-train staff, so that one person on vacation isn't a single point of failure.

**GRAHAM:** Then testing, four kinds. A tabletop exercise is a discussion: everyone sits around a table and talks through a scenario. A simulation acts it out in a more realistic way, without touching production. A failover test actually switches over to the backup system. And parallel processing runs the backup system alongside the primary, both doing the same work, so you can compare results without risking the real thing.

**DAN:** And the power that keeps it all lit.

**MAGGIE:** An uninterruptible power supply, a UPS, is a battery that kicks in instantly when the power drops. It buys you minutes, enough to shut down cleanly, or to bridge the gap until the generator starts. A generator can run for hours or days, as long as there's fuel. And a power distribution unit, a PDU, distributes power across a rack, and a managed one lets you monitor and switch outlets remotely. Dual power supplies in each server, fed from separate circuits, remove another single point of failure.

**PETE:** And the UPS isn't the delivery company. Though, to be fair, it also only shows up when you need it the most.

*[chime]*

**DAN:** That's our evening. Three things to carry home. First: track assets from purchase to disposal. Sanitize to reuse, destroy to be certain, and get the certificate. Degaussing does nothing to a solid-state drive. Second: encrypt your backups, especially the ones that travel. Incremental is fast to make and slow to restore. Differential is the reverse. And a backup you haven't restored is only a hope. And third: hot sites are ready, warm sites are equipped, cold sites are empty rooms with power. Active-passive waits, active-active works. A UPS bridges, a generator endures. Somewhere, I like to think, there's still a second copy of a scroll from Alexandria, misfiled in a monastery, waiting. Pete, close us out.

**PETE:** I asked our backup system how it was doing. It said, I've been better. Twice a day, actually. Incrementally.

**GRAHAM:** Goodnight, everyone.
