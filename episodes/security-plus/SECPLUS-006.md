# SECPLUS-006 — Cloud, Virtualization, Embedded Systems, and Zero Trust

- **Topic:** Security+ SY0-701, Lesson 6
- **Objectives:** 1.2 (zero trust), 3.1, 2.3 (virtualization and cloud vulnerabilities)
- **Audio:** `audio/security-plus/SECPLUS-006.mp3`
- **Sources:** [`sources/security-plus/SECPLUS-006.md`](../../sources/security-plus/SECPLUS-006.md)
- **Panel:** Dan (host), Claire, Maggie, Graham, Pete

## Learning objectives
1. Compare cloud deployment models and service models, and read a shared responsibility matrix.
2. Explain serverless, microservices, infrastructure as code, SDN planes, SD-WAN, and SASE.
3. Contrast virtual machines and containers, and name virtualization risks.
4. Describe embedded systems, RTOS, ICS/SCADA, and IoT risks.
5. Name the zero trust control plane and data plane components.

## Show notes
- **Service models:** IaaS (you run the OS and up) · PaaS (you run the app and data) · SaaS (you run your data and users). The customer always owns data, identities, and access.
- **Deployment:** public, private, community, hybrid. Multi-tenant vs. single-tenant.
- **Containerization:** packaging an application and its dependencies into a lightweight, portable unit that shares the host OS kernel. A VM carries a whole guest OS.
- **Virtualization risks:** VM escape (breaking out to the hypervisor), VM sprawl, resource reuse.
- **SDN planes:** control (decides), data (forwards), management (monitors and configures).
- **ICS/SCADA:** PLCs, HMIs, historians. Availability and safety come first.
- **Zero trust control plane:** adaptive identity, threat scope reduction, policy-driven access control, policy engine (decides), policy administrator (carries out the decision).
- **Zero trust data plane:** implicit trust zones, subject/system, policy enforcement point (allows or blocks the actual connection).

## Script
**DAN:** For most of history, a family's wealth lived in the house. The silver in the cabinet, the deeds in the desk, the coins under a loose board in the floor. Then came the banks, and with them a strange new kind of trust. You handed over everything you owned to people you'd never met, in a building you'd never seen the inside of, and in exchange they gave you a little book with numbers in it. It must have felt like madness. It was, in fact, mostly safer. The cloud is that same bargain, offered again, and we're all still deciding how far to trust the bank.

**DAN:** Welcome back to The Panel. Tonight, three subjects that live a little further from the server room. The cloud, and who is responsible for what. Virtualization, containers, and the small computers hidden in everything. And zero trust, done properly this time, with all its moving parts. Pete?

**PETE:** I asked whether I could work from the beach this week. They said no. Too many clouds.

**DAN:** Claire, the deployment models.

**CLAIRE:** There are four cloud deployment models. A public cloud is run by a provider and shared by many customers, which is called multi-tenant. A private cloud is used by one organization alone, single-tenant, whether it sits in their own data center or is hosted for them. A community cloud is shared by several organizations with common needs, like a group of government agencies. And a hybrid cloud mixes them, private for the sensitive work, public for the rest.

**MAGGIE:** And then the service models, which is where the exam asks who's responsible for what. Infrastructure as a service, IaaS: the provider gives you virtual machines, storage, and networking, and you manage everything from the operating system up. Platform as a service, PaaS: the provider runs the operating system and the runtime, and you bring your application and your data. Software as a service, SaaS: the whole application is theirs. You just log in and use it.

**GRAHAM:** Which leads to the responsibility matrix, sometimes called the shared responsibility model. The provider is always responsible for the physical data centers, the hardware, and the isolation between customers. The customer is always responsible for its own data, its own user accounts, and who has access to what. Everything in between shifts depending on the model. In IaaS, patching the operating system is your job. In SaaS, it's theirs.

**MAGGIE:** The provider will lock the building. Whether you leave your own front door open inside it is your business. Most cloud breaches you read about aren't the provider failing. They're a customer who left a storage bucket readable by the whole world.

**DAN:** And the newer architectures.

**CLAIRE:** Serverless computing means you write a function, and the provider runs it when it's needed, without you managing any server at all. Microservices break an application into small, independent services, each doing one job, so they can be updated and scaled separately. Infrastructure as code, IaC, means defining your servers and networks in configuration files, so they can be built automatically and identically every time, which also makes them easy to review for mistakes. And a virtual private cloud, a VPC, is your own private, isolated network segment inside a public cloud.

**GRAHAM:** Then software-defined networking, SDN. It splits a network's functions into three planes. The control plane makes the decisions: where traffic should go, and what's allowed. The data plane does the forwarding, the actual moving of packets. And the management plane is where administrators monitor and configure it all. Separating them lets the network be programmed centrally, instead of one device at a time.

**PETE:** Control plane, data plane, management plane. Finally, a lesson where I'm qualified. I've been on a great many planes.

**CLAIRE:** Two more cloud networking acronyms. SD-WAN, software-defined wide area network, connects branch offices over ordinary internet links, with central control of how traffic is routed. SASE, pronounced "sassy," secure access service edge, delivers security functions, like secure web gateways and zero trust access, from the cloud, close to wherever the user happens to be.

**MAGGIE:** And the exam's word pair: centralized versus decentralized. Centralized puts processing and control in one place, easy to manage, but a single point of failure. Decentralized spreads it out, like peer-to-peer networks or blockchain. Harder to manage, harder to kill.

*[chime]*

**DAN:** There was a time when one computer did one job, and you could put your hand on it and feel it warm. Now a single machine pretends to be twenty, and a twenty-dollar chip inside a thermostat quietly runs a little operating system of its own. Our computers have multiplied, and gone into hiding. Graham, the virtual ones first.

**GRAHAM:** A virtual machine is a complete computer in software: its own operating system, running on a hypervisor. A Type One hypervisor runs directly on the hardware, which is what data centers use. A Type Two runs on top of an ordinary operating system, like a program on your laptop. Each VM carries a whole guest operating system, so VMs are well isolated, but heavy.

**CLAIRE:** And containers are the lighter alternative. Containerization means packaging an application together with everything it depends on, its libraries and settings, into a small, portable unit. Containers share the host's operating system kernel, instead of each carrying their own, so they start in seconds and you can run many more of them. That was a practice question: packaging an application and its dependencies into a lightweight, portable unit is containerization. The tradeoff is weaker isolation than a VM, since they all share one kernel.

**MAGGIE:** A virtual machine is a whole house, with its own foundation. A container is an apartment. You've got your own front door, but you share the plumbing with everyone in the building.

**GRAHAM:** And the vulnerabilities the exam lists for virtualization. VM escape, where malware breaks out of a virtual machine and reaches the hypervisor, and from there, every other VM on the host. That's the nightmare. VM sprawl, where virtual machines are created so easily that nobody keeps track of them, and forgotten ones go unpatched. And resource reuse, where memory or storage from one tenant isn't properly cleared before another receives it.

**DAN:** And the computers in hiding?

**CLAIRE:** Embedded systems: computers built into other things, to do one job. Cars, medical devices, appliances. Many run a real-time operating system, an RTOS, built to respond within strict time limits, because a car's brakes can't wait for an update to finish. Then industrial control systems, ICS. They run factories, power plants, and water treatment. The parts to know: programmable logic controllers, PLCs, which control machinery directly. Human-machine interfaces, HMIs, the screens operators use. A data historian, which records the process data. And SCADA, supervisory control and data acquisition, which oversees systems spread over a large area, like a pipeline or a power grid.

**GRAHAM:** And in that world, the priorities are reversed. Availability and safety come first. You can't take a water treatment plant offline for a patch on a Tuesday afternoon. Which is exactly why so many of these systems are old, unpatched, and kept apart from other networks.

**MAGGIE:** Then the Internet of Things. Cameras, smart speakers, door locks, sensors, all networked. The exam's list of IoT problems is short and true. Little processing power, so little room for security. Rushed to market. Weak or default credentials. And often no way to patch them at all.

**PETE:** My toaster got recruited into a botnet. I'm not surprised. It's always been a bit of a hothead.

**GRAHAM:** And it never did make an even piece of toast.

*[chime]*

**DAN:** In the old walled cities, once you were inside the gates, you were trusted. You could walk any street. Then the cities grew past their walls, and the walls became museums. Our networks did the same. People work from home, data lives in the cloud, and the perimeter has quietly dissolved. The exam calls this deperimeterization. The answer to it is zero trust. Claire, slowly, because the exam names every part.

**CLAIRE:** Zero trust means no user, device, or request is trusted because of where it is. Every access is verified, every time, and limited to what's needed. NIST describes it in Special Publication eight-hundred two-oh-seven, and the exam divides it into two planes. The control plane is where decisions are made. The data plane is where access actually happens.

**GRAHAM:** The control plane first. Four ideas and two components. Adaptive identity: judging the user not only by password, but by context, like device health, location, and behavior. Threat scope reduction: keeping each user's possible reach small, so a compromise can't spread far. Policy-driven access control: decisions follow written policy, not habit. Then the two components. The policy engine makes the decision: allow, deny, or ask for more. And the policy administrator carries out that decision, telling the enforcement point to open or close the session.

**MAGGIE:** The engine is the judge. The administrator is the clerk who walks the verdict down the hall.

**CLAIRE:** Then the data plane. Implicit trust zones: the areas where, once access is granted, traffic is trusted. Zero trust tries to keep them as small as possible. The subject, or system: the user or device asking for access. And the policy enforcement point, the PEP, which sits in the path and actually allows or blocks the connection, on the administrator's instruction.

**DAN:** So the subject asks, the policy enforcement point holds the door, the policy engine decides, and the policy administrator passes the decision along.

**CLAIRE:** Exactly, that's the zero trust flow. The exam may describe one of those zero trust components and ask you to name it. Decides: policy engine. Executes the decision: policy administrator. Physically allows or blocks the traffic: policy enforcement point.

**PETE:** I've been told I can't use my zero trust joke again. So I'll just say: the policy engine and I have a lot in common. We both say no to almost everything, and we both need a lot of context.

**GRAHAM:** That one's actually rather good.

*[chime]*

**DAN:** That's our evening. Three things to carry home. First: in the cloud, the provider always owns the physical layer, and you always own your data, your users, and your access. IaaS leaves you the operating system, PaaS leaves you the app, SaaS leaves you the account. Second: containerization packages an application with its dependencies into a light, portable unit that shares the host's kernel, and VM escape is the virtualization nightmare. In industrial systems, safety and availability come first. And third, zero trust. The policy engine decides, the policy administrator carries it out, and the policy enforcement point holds the door. The banks, I'm told, still have vaults. They just don't keep much of anything in them anymore. Pete, close us out.

**PETE:** The cloud, they tell me, is mostly made of Linux servers. Which explains why it's always a little foggy about who's in charge.

**GRAHAM:** Goodnight, everyone.
