# SECPLUS-014 — Security Governance, Change Management, and Automation

- **Topic:** Security+ SY0-701, Lesson 14
- **Objectives:** 1.3, 4.7, 5.1
- **Audio:** `audio/security-plus/SECPLUS-014.mp3`
- **Sources:** [`sources/security-plus/SECPLUS-014.md`](../../sources/security-plus/SECPLUS-014.md)
- **Panel:** Dan (host), Claire, Maggie, Graham, Pete

## Learning objectives
1. Tell policies, standards, procedures, and guidelines apart, and name the common policies.
2. Describe governance structures, external considerations, and data roles (owner, controller, processor, custodian/steward).
3. Walk a change through approval, impact analysis, testing, backout plan, and maintenance window, and explain why documentation and version control matter.
4. Name the use cases, benefits, and risks of automation and orchestration.

## Show notes
- **Policy** (what and why, high level, mandatory) · **standard** (specific required settings or technologies) · **procedure** (step-by-step how) · **guideline** (recommended, flexible).
- **Policies to know:** AUP, information security, business continuity, disaster recovery, incident response, SDLC, change management.
- **Data roles:** owner (accountable, classifies) · controller (decides why and how personal data is processed) · processor (processes it on the controller's behalf) · custodian/steward (manages it day to day).
- **Change management:** approval, ownership, stakeholders, impact analysis, test results, backout plan, maintenance window, SOP. Technical side: allow/deny lists, restricted activities, downtime, restarts, legacy apps, dependencies.
- **Documentation:** update diagrams, policies, and procedures with every change. An out-of-date network diagram can't support an accurate assessment.
- **Version control:** a history of every change to code, configs, and documents.
- **Automation risks:** complexity, cost, single point of failure, technical debt, ongoing supportability.

## Script
**DAN:** In the great cathedrals of medieval Europe, construction often took a century or more. The first stones were laid by masons who would never see the roof. And so, over the generations, the builders kept books: the measurements, the methods, the agreements about what could be changed and what could not. The cathedrals that stand today are mostly the ones where someone kept the books. Governance is not glamorous. It's simply the reason anything large survives the people who started it.

**DAN:** Welcome back to The Panel. Three topics. The written framework of security: policies, standards, procedures, and the people responsible for data. Change management, which cost us a question. And automation, the art of making the computer do the dull parts. Pete?

**PETE:** Our company has a policy against excessive policies. It's forty pages long.

**DAN:** Claire, the four kinds of document.

**CLAIRE:** A policy is a high-level statement of what the organization requires, and why. It's mandatory, and it changes rarely. A standard sets the specific requirements that put a policy into practice: passwords must be at least fourteen characters, data at rest must use AES-256. A procedure gives step-by-step instructions for doing a task the same way every time. And a guideline is a recommendation, helpful and flexible, but not mandatory.

**MAGGIE:** The policy says, thou shalt keep the house tidy. The standard says, beds made by eight. The procedure says, pull the sheet tight, then the blanket, then fold the corner. And the guideline says, you might try doing it before coffee.

**GRAHAM:** The exam names the common policies. The acceptable use policy, AUP: what employees may and may not do with company systems. The information security policy. Business continuity, disaster recovery, and incident response policies. A software development lifecycle policy, so security is built into development. And the change management policy. Procedures the exam names include onboarding and offboarding, and playbooks, which are step-by-step responses to particular incidents.

**DAN:** And the outside forces that shape them.

**CLAIRE:** External considerations: regulatory requirements, legal obligations, industry standards, and laws at the local, regional, national, and global level. A hospital in the United States must think about HIPAA. A company handling European residents' data must think about GDPR. A merchant taking card payments must meet PCI DSS. Policies must also be monitored and revised. A policy written five years ago, and never reread, describes a company that no longer exists.

**GRAHAM:** Then governance structures. Boards and committees that oversee security. Government entities, for public organizations. And the question of centralized versus decentralized governance: one central authority making decisions for everyone, or decisions delegated to business units. Central is consistent. Decentralized is responsive. Most organizations end up somewhere in between.

**DAN:** And the roles for data.

**CLAIRE:** The exam names four data roles. The data owner is a senior person who is accountable for the data, and decides how it's classified and who should have access. The data controller, a term from privacy law, decides why and how personal data is processed. The data processor processes personal data on the controller's behalf, a payroll company, for instance. And the data custodian, or steward, handles the data day to day: storage, backups, applying the controls the owner decided on.

**MAGGIE:** The owner decides who gets into the pantry. The custodian keeps the key on his belt and does the actual locking.

*[chime]*

**DAN:** There's a story, perhaps true, about a railway that changed the width of its tracks over a single weekend. Thousands of men moved hundreds of miles of rail, in two days, and on the Monday the trains ran. It worked because every man knew, weeks in advance, exactly which rail he would move, in what order, and what to do if it went wrong. That's change management. Graham.

**GRAHAM:** Change management is the formal process for making changes to systems without breaking them, or weakening their security. The exam's business process steps. Approval: someone with authority signs off, often a change advisory board. Ownership: someone is responsible for the change. Stakeholders: the people affected get a say, and a warning. Impact analysis: what could this change affect, and what's the risk? Test results: it's been tried somewhere other than production. A backout plan: if it goes wrong, how do we undo it? A maintenance window: an agreed time when disruption does the least harm. And standard operating procedures, for changes made often.

**CLAIRE:** Then the technical implications. Allow lists and deny lists, which may need updating when software changes. Restricted activities, things that may not be done without extra approval. Downtime, service restarts, and application restarts, which must be planned. Legacy applications, which may behave unpredictably when anything around them changes. And dependencies: changing one system may break another that relies on it, which is why the impact analysis matters.

**PETE:** I proposed a change to the change advisory board. It's been in impact analysis for eleven months. They're still assessing the impact of the impact analysis.

**DAN:** And the part that cost us a question.

**MAGGIE:** Documentation. Every change should update the documents that describe the system: network diagrams, policies, procedures. The practice question had an IT manager reviewing the network for bottlenecks, using a diagram that hadn't been updated since two major migrations and a batch of new equipment. Why does an up-to-date diagram matter? Because without it, she can't accurately assess and optimize the network as it actually is. An old map is worse than no map. At least with no map, you know you're lost.

**GRAHAM:** And version control: keeping a history of every change to code, configuration files, and documents. Who changed what, when, and why, with the ability to go back to any earlier version. It's how you find the change that broke something, and how you undo it.

**PETE:** My family uses version control for the grocery list. Every version of the list blames a different person for forgetting the milk.

*[chime]*

**DAN:** The weavers of Lyon, two centuries ago, watched with real fear as the first punched-card looms arrived, looms that could weave a pattern on their own, from a stack of cards. The machine didn't replace the weaver. It replaced the tedium, and freed the weaver for the parts that needed a human eye. Or at least, that's the hopeful version. Claire, automation.

**CLAIRE:** Objective four point seven lists use cases. User provisioning: creating accounts and assigning access automatically when someone is hired. Resource provisioning: creating servers and cloud resources from templates. Guard rails: automated checks that stop people from doing something unsafe, like making a storage bucket public. Security groups: managed automatically. Ticket creation and escalation: alerts that open tickets, and escalate them if nobody responds. Enabling and disabling services and access, for example disabling an account the moment someone leaves. Continuous integration and testing, where code is automatically built and tested with every change. And integrations and APIs, which let all of these tools talk to each other.

**GRAHAM:** And orchestration is the coordination of many automated tasks across different systems into one workflow. Automation is one machine doing one job. Orchestration is the conductor making the whole orchestra play together. A security orchestration platform might take an alert, look up the address in threat intelligence, isolate the laptop, disable the account, and open a ticket, all in a few seconds.

**DAN:** The benefits?

**MAGGIE:** Efficiency and time saving. Enforcing baselines, so systems stay configured as intended. Standard infrastructure configurations. Scaling securely, so a hundred new servers are as secure as the first. Faster reaction time. Employee retention, because people don't quit over interesting work, they quit over the same dull task done five hundred times. And the exam's phrase: a workforce multiplier. Automation lets a small team do the work of a large one.

**CLAIRE:** And the automation considerations, because the exam wants the risks as well as the benefits. Complexity: automated systems can be hard to understand and debug. Cost: building and maintaining them isn't free. Single point of failure: if the automation breaks, everything that depends on it breaks too. Technical debt: shortcuts taken in building automation pile up and must be paid down later. And ongoing supportability: someone has to maintain the scripts after the person who wrote them leaves.

**PETE:** Technical debt is like regular debt. Except the interest is paid in weekends.

**GRAHAM:** That's painfully accurate, Pete.

*[chime]*

**DAN:** That's our evening. Three things to carry home. First: a policy is the what and why, a standard is the specific requirement, a procedure is the step by step, and a guideline is the friendly advice. The owner is accountable, the controller decides the purpose, the processor does the work, and the custodian keeps it day to day. Second: change management means approval, impact analysis, testing, a backout plan, and a maintenance window. And every change updates the documentation, because an out-of-date network diagram can't support an accurate assessment. And third: automation provisions, enforces, and reacts faster than any person, and orchestration ties it all together. But it brings complexity, cost, technical debt, and a single point of failure of its own. The cathedrals, I'm told, still keep their books. There's always someone, somewhere, repairing a stone. Pete, close us out.

**PETE:** I automated my entire job last week. Then I spent the rest of the week writing documentation explaining what my automation does.

**GRAHAM:** Which, I'm afraid, is the job. Goodnight, everyone.
