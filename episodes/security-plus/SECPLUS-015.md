# SECPLUS-015 — Risk Management, Third Parties, and Audits

- **Topic:** Security+ SY0-701, Lesson 15
- **Objectives:** 5.2, 5.3, 5.5
- **Audio:** `audio/security-plus/SECPLUS-015.mp3`
- **Sources:** [`sources/security-plus/SECPLUS-015.md`](../../sources/security-plus/SECPLUS-015.md)
- **Panel:** Dan (host), Claire, Maggie, Graham, Pete

## Learning objectives
1. Compare qualitative and quantitative risk analysis, and calculate SLE and ALE.
2. Use a risk register, thresholds, key risk indicators, risk tolerance, and risk appetite (expansionary, conservative, neutral).
3. Choose a risk strategy: transfer, accept (with exemption or exception), avoid, mitigate.
4. Explain BIA terms: RTO, RPO, MTTR, MTBF.
5. Manage third-party risk: assessment, selection, agreement types, monitoring, questionnaires, rules of engagement.
6. Compare internal and external audits, attestation, and penetration test types.

## Show notes
- **Qualitative:** high/medium/low, heat maps, judgment. **Quantitative:** numbers and money.
- **SLE** = asset value × exposure factor · **ALE** = SLE × ARO (annualized rate of occurrence).
- **Risk appetite:** expansionary (accepts more risk for growth) · conservative (avoids risk) · neutral (balanced).
- **Strategies:** transfer (insurance, outsourcing) · accept · avoid (stop the activity) · mitigate (add controls).
- **RTO:** how fast a system must be back · **RPO:** how much data you can lose (time since the last good backup) · **MTTR:** average time to repair · **MTBF:** average time between failures.
- **Agreements:** SLA (service levels) · MOU (informal intent) · MOA (more formal) · MSA (umbrella terms) · SOW/WO (specific work) · NDA (confidentiality) · BPA (business partnership).
- **Right-to-audit clause:** lets you audit the vendor.
- **Pen tests:** physical (tailgating, lock picking) · offensive (red team attacks) · defensive (blue team defends and is evaluated) · integrated (combined) · known / partially known / unknown environment · passive vs. active reconnaissance.

## Script
**DAN:** In the coffeehouses of seventeenth-century London, merchants met to do a strange new kind of business. A ship's owner would write down the details of a voyage, the vessel, the cargo, the route, and men who had never seen the ship would sign their names beneath it, each agreeing to bear a share of the loss if she went down. They were called underwriters, because they wrote under. They didn't know whether any particular ship would sink. They knew, roughly, how many ships did. That's the whole idea of risk management. Not knowing the future, but pricing it.

**DAN:** Welcome back to The Panel. Three topics, and three practice questions got away from us here, so we'll take our time. Risk analysis and the risk management process. Third parties, and the agreements that bind them. And audits, and the different kinds of penetration test. Pete?

**PETE:** My risk appetite is neutral. Unless there's pie involved, in which case it's highly expansionary.

**GRAHAM:** Remember that, because he's accidentally right.

**DAN:** Claire, analysis.

**CLAIRE:** Risk analysis comes in two styles. Qualitative analysis uses judgment and categories: likelihood is high, medium, or low. Impact is severe, moderate, or minor. The results are often shown on a heat map, a grid colored from green to red. Quantitative analysis uses numbers, usually money. That was a practice question: if someone is assigned to estimate the financial consequences and the probability of a breach, in actual figures, that's quantitative risk assessment.

**GRAHAM:** And the quantitative formulas. Asset value, AV, is what the asset is worth. Exposure factor, EF, is the percentage of that value lost in one incident. Multiply them, and you get the single loss expectancy, SLE: what one incident costs. The annualized rate of occurrence, ARO, is how many times a year you expect it to happen. Multiply SLE by ARO, and you get the annualized loss expectancy, ALE: what it costs you per year, on average.

**MAGGIE:** Say a server is worth a hundred thousand dollars, and a flood would destroy forty percent of its value. The SLE is forty thousand. If a flood like that happens once every four years, the ARO is a quarter, and the ALE is ten thousand dollars a year. So if somebody tries to sell you flood protection for fifty thousand a year, you thank him kindly and show him the door.

**DAN:** Then the process around the numbers.

**CLAIRE:** Risk identification comes first: finding what could go wrong. Assessments can be ad hoc, recurring, one-time, or continuous. Results go into a risk register, a document listing each risk, its likelihood and impact, its owner, and what's being done about it. A risk owner is the person accountable for a particular risk. Key risk indicators are metrics that warn when a risk is growing. And the risk threshold is the level beyond which a risk must be acted on.

**GRAHAM:** Then two terms that sound alike. Risk tolerance is how much variation from the plan the organization can live with, for a particular risk. Risk appetite is the overall amount of risk the organization is willing to take on in pursuit of its goals. The exam names three appetites. Expansionary: willing to take on more risk for growth and opportunity. Conservative: risk averse, preferring safety. And neutral: balanced between the two. The practice question described a business making careful investments, avoiding both overly risky ventures and overly cautious ones. That's neutral.

**MAGGIE:** Expansionary bets the farm. Conservative won't buy a new plow. Neutral buys the plow, but reads the warranty first.

**DAN:** And what we do about a risk.

**CLAIRE:** There are four risk management strategies. Transfer: shift the financial impact to someone else, usually by buying insurance, or by contracting the activity out. Accept: acknowledge the risk and live with it, because it's small, or because fixing it would cost more than it's worth. When accepting a risk that breaks a policy, it's documented as an exemption or an exception. Avoid: stop doing the risky thing altogether. And mitigate: reduce the likelihood or impact with controls. Whatever remains after mitigation is called residual risk. The risk before any controls is inherent risk.

**PETE:** So if I stop eating pie, that's risk avoidance. If I buy pie insurance, that's transference.

**GRAHAM:** And if you eat it anyway, knowing full well, that's acceptance. Which, I suspect, is your preferred strategy.

**DAN:** And the business impact analysis.

**CLAIRE:** A BIA identifies the critical functions of the business, and what happens when they stop. Four measures. The recovery time objective, RTO: how quickly a system must be restored after an outage. The recovery point objective, RPO: how much data loss is acceptable, measured as time. If the RPO is four hours, you need backups at least every four hours. Mean time to repair, MTTR: the average time it takes to fix something. And mean time between failures, MTBF: the average time a system runs before it fails. Higher MTBF means more reliable.

**MAGGIE:** RTO asks, how long can we be closed? RPO asks, how much of yesterday can we afford to forget?

*[chime]*

**DAN:** A merchant in the old trading houses was only as good as his partners. A dishonest shipping agent, or a careless warehouse in a far port, could ruin a fortune that took a lifetime to build. And so the merchants developed a whole vocabulary of contracts and letters, each saying a little more precisely who owed what to whom. Graham, third parties.

**GRAHAM:** Objective five point three. Vendor assessment first: checking a vendor's security before trusting them. Methods include penetration testing of the vendor, evidence of their internal audits, independent assessments by third parties, and supply chain analysis. A right-to-audit clause in the contract lets you audit the vendor yourself. Vendor selection involves due diligence, checking the vendor is what they claim to be, and watching for conflicts of interest. Questionnaires are standard security surveys sent to vendors. And vendor monitoring continues after the contract is signed.

**CLAIRE:** Then the agreement types, which the exam tests by name. A service-level agreement, SLA, sets measurable performance targets: uptime, response time, and what happens if they're missed. A memorandum of understanding, MOU, states shared intentions, and is usually not legally binding. A memorandum of agreement, MOA, is more formal, with specific responsibilities. A master service agreement, MSA, sets the general terms for an ongoing relationship, so that each new piece of work doesn't need a whole new contract. A statement of work, SOW, or work order, describes one specific job under the MSA. A non-disclosure agreement, NDA, keeps information confidential. And a business partners agreement, BPA, sets out how two businesses will work together, including sharing profits and responsibilities.

**PETE:** I signed an NDA once. I'd love to tell you all about it.

**MAGGIE:** And the rules of engagement. When a vendor is hired to test your security, the rules of engagement say exactly what's allowed: which systems, which methods, which hours, and who to call if something breaks. Without them, a penetration test and a burglary look awfully similar.

*[chime]*

**DAN:** In the old banking houses, the books were examined twice a year by the partners themselves, and once a year by an outside man, sent by the guild, who owed the bank nothing and was paid to doubt. Both were necessary. The partners knew where to look. The outsider had no reason to look away. Maggie, audits.

**MAGGIE:** Internal assessments are done by the organization's own people: compliance checks, self-assessments, and reports to an audit committee. They're cheaper and easier to repeat. External assessments are done by an independent third party, or by regulators, and they're impartial, which is why laws and contracts often require them. And attestation is a formal statement, from someone qualified, that the controls are in place and working as described. Leadership attests, or an auditor attests, and puts their name to it.

**DAN:** And penetration testing, where two more questions went astray.

**GRAHAM:** Pen testing means authorized attempts to break in, to find weaknesses before real attackers do. The exam's types. Physical penetration testing tests physical security: tailgating into the lobby, picking the lock on the server room, plugging a device into an open network jack. That was a practice question: a tester planning to tailgate into a building and then pick a lock is doing a physical penetration test.

**CLAIRE:** Offensive testing is the red team, actively attacking to find weaknesses. Defensive testing focuses on the defenders, the blue team. It evaluates how well the organization prevents, detects, and responds to attacks. The practice question asked which type focuses on assessing an organization's ability to prevent attacks, and the answer was defensive. Integrated testing combines several approaches, often red and blue teams working together, which is sometimes called purple teaming.

**GRAHAM:** And we met the environment names in the vulnerability episode. Known, partially known, and unknown environment, depending on how much the testers are told. Then reconnaissance, which comes in two kinds. Passive reconnaissance gathers information without touching the target's systems: public websites, job postings, social media, DNS records. Active reconnaissance interacts with the target directly, like scanning its network, and can be detected.

**PETE:** I've heard the wizards have their own kind of penetration testing. They call it quill testing.

**GRAHAM:** I'll allow it.

*[chime]*

**DAN:** That's our evening. Three things to carry home. First: qualitative uses categories and heat maps, quantitative uses money. SLE is asset value times exposure factor, and ALE is SLE times the annual rate. Expansionary takes risk for growth, conservative avoids it, and neutral balances the two. Transfer, accept, avoid, or mitigate. Second: RTO is how fast you must be back, RPO is how much data you can lose, MTTR is how long repairs take, and MTBF is how long things run between failures. And know your agreements: SLA for service levels, MOU for intent, MSA for the umbrella, SOW for the specific job, and NDA for secrets. And third: internal audits are your own people, external audits are independent, and attestation is someone putting their name to it. Physical pen testing is tailgating and lock picking. Offensive is the red team attacking, defensive evaluates the blue team. The coffeehouse, I'm told, became one of the largest insurance markets in the world. It still keeps the bell they once rang when a ship was lost. Pete, close us out.

**PETE:** How do you know you've found a good risk manager? Ask what the chances are that you've found one. If the answer has a heat map, you're in luck.

**GRAHAM:** Goodnight, everyone.
