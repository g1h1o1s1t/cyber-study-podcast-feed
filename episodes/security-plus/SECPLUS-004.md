# SECPLUS-004 — Identity and Access Management

- **Topic:** Security+ SY0-701, Lesson 4
- **Objectives:** 4.6 (with 1.2 AAA)
- **Audio:** `audio/security-plus/SECPLUS-004.mp3`
- **Sources:** [`sources/security-plus/SECPLUS-004.md`](../../sources/security-plus/SECPLUS-004.md)
- **Panel:** Dan (host), Claire, Maggie, Graham, Pete

## Learning objectives
1. Identify authentication factors and tell real multifactor authentication from two of the same factor.
2. Compare password policies, biometrics (FAR, FRR, CER), hard and soft tokens, and passwordless authentication.
3. Match DAC, MAC, RBAC, ABAC, and rule-based access control to scenarios; apply least privilege and privileged access management.
4. Explain directory services, Kerberos, SSO, federation, SAML, OAuth, and OpenID Connect.

## Show notes
- **Factors:** something you know, have, are, and somewhere you are. MFA means different categories, not two passwords.
- **Biometrics:** FAR (false acceptance, Type II) is the dangerous one; FRR (false rejection, Type I) is the annoying one; CER is where they cross.
- **Tokens:** hard (smart card, OTP fob, FIDO security key) vs. soft (SMS code, push notification, authenticator app). SMS is the weakest.
- **Access models:** DAC = owner decides · MAC = labels and clearances · RBAC = job roles · ABAC = attributes and context · rule-based = system-wide rules.
- **PAM:** just-in-time permissions, password vaulting, ephemeral credentials, zero standing privilege.
- **Federation:** SAML = XML assertions, mostly enterprise web SSO · OAuth = authorization (delegated access, tokens) · OpenID Connect = authentication on top of OAuth.

## Script
**DAN:** In the old Venetian republic, there was a mouth carved in stone, set into the wall of the ducal palace, into which any citizen could slip an accusation. It is a beautiful and terrible object. But what interests me about Venice is the other half of the arrangement: the guards at the water gate, who had to decide, every night, by lantern light, whether the man stepping off the boat was who he said he was. A face. A ring. A word spoken softly. That ancient problem, who are you, and what may you touch, is what we now call identity and access management. We have better lanterns. The problem is the same.

**DAN:** Welcome back to The Panel. Three topics tonight. Authentication, proving who you are. Access management, deciding what you may do. And identity management at scale: directories, single sign-on, and federation. Pete, you've been fidgeting.

**PETE:** I tried to set a new password today, but it kept getting rejected. Turns out it was insecure. Poor thing just didn't have the confidence.

**GRAHAM:** And we're away.

**DAN:** Claire, the factors.

**CLAIRE:** Authentication factors come in categories. Something you know: a password or a PIN. Something you have: a smart card, a token, a phone. Something you are: a fingerprint, a face, your voice. And somewhere you are: your location, judged by GPS or by the network address you're coming from. Multifactor authentication means combining factors from different categories.

**MAGGIE:** And here's the trap. A password plus a security question is not multifactor. That's two things you know. It's like locking your front door, and then locking it again with the same key. The exam will offer it, dressed up, and hope you're tired.

**DAN:** Passwords, then. The exam lists several policy settings.

**GRAHAM:** Length, complexity, reuse, expiration, and age. Length is the strongest of them, by a considerable margin. Complexity means mixing character types. Reuse is controlled by keeping a history of old passwords so they can't come back. Expiration forces a change after a period. And minimum age stops someone from cycling through a dozen changes in a minute just to get back to his favorite. One honest footnote: current NIST guidance favors long passwords and checks against lists of known-breached passwords, and it advises against forcing routine changes without a reason. The exam still expects you to know what each setting does.

**CLAIRE:** And password managers are the practical answer to all of those password rules. A vault, protected by one strong master password, that generates and fills a different, random password for every site. Then there's passwordless authentication, where the account is tied to a key pair stored on a device, and you unlock that device with a fingerprint or a PIN. No password ever crosses the network. Passkeys work this way. Attestation is the device proving it's a genuine, trustworthy authenticator.

**DAN:** Biometrics, carefully, because the error rates come up every time.

**CLAIRE:** Biometric systems make two kinds of errors. The false rejection rate, FRR, is when the system refuses the right person. That's a Type One error, and it's annoying. The false acceptance rate, FAR, is when the system lets in the wrong person. That's a Type Two error, and it's dangerous. Tune the system to be stricter, and FAR goes down while FRR goes up. The point where the two rates are equal is the crossover error rate, CER, and a lower CER means a more accurate system.

**MAGGIE:** Rejecting the right man is an inconvenience. Welcoming the wrong one is a story in the newspaper. If a question asks which error is the bigger security risk, it's false acceptance.

**DAN:** Tokens, then. Hard and soft.

**GRAHAM:** Hard tokens are physical objects. A smart card with a chip and a certificate. A key fob that shows a one-time code. And a security key that plugs in or taps, using the FIDO standards. Soft tokens are delivered to something you already own: a code sent by text message, a push notification to an app, or an authenticator app that generates codes on its own. The one-time codes come in two kinds. Time-based codes change every thirty seconds or so. Counter-based codes change each time they're used.

**CLAIRE:** And the ranking of second factors matters. Text message codes are the weakest second factor, because phone numbers can be hijacked, through a SIM swap, for example. Authenticator apps are better. Hardware security keys are the strongest, because they're resistant to phishing. They check which website is asking before they answer.

*[chime]*

**DAN:** Proving who you are is only the first gate. Once inside, a person must be told which rooms are his, and which are not. Graham, the access control models.

**GRAHAM:** There are five on the list. Discretionary access control, DAC: the owner of a resource decides who gets access. Your own files on your own computer work this way. Flexible, and only as careful as the owner. Mandatory access control, MAC: the system decides, using labels on data and clearances on people. Top Secret data, Secret clearance, no entry, and the owner can't override it. That's the military and intelligence model.

**CLAIRE:** Role-based access control, RBAC: permissions are attached to job roles, and people are placed into roles. A nurse gets the nurse role. In practice, roles are often built with security groups. Attribute-based access control, ABAC: decisions use attributes of the person, the resource, and the situation, all at once. A doctor, viewing a record for a patient in her own department, from a hospital device, during her shift. It's the most fine-grained.

**MAGGIE:** And rule-based access control: the system applies rules set by an administrator to everyone. A firewall's rule list is the classic example. So is "no logins on weekends." The trick is that rule-based and role-based are both abbreviated R-B-A-C. Read the words, not the letters.

**DAN:** A short examination. Data is labeled Secret, and only users with a matching clearance may read it, no matter who created it.

**CLAIRE:** That's mandatory access control.

**DAN:** The file's creator grants read access to two colleagues.

**MAGGIE:** Discretionary.

**DAN:** Access is allowed only to managers in the finance department, from a company laptop, during business hours.

**GRAHAM:** Attribute-based. Several attributes, judged together.

**DAN:** Now, least privilege, and the life of an account.

**CLAIRE:** Least privilege means giving each person the minimum access needed to do the job, and no more. The opposite tendency is called privilege creep, or authorization creep: someone moves from job to job inside a company, collecting permissions, and never giving any back. Provisioning is setting up a new account, and it starts with identity proofing, confirming that the person is who they claim to be before you issue anything. Deprovisioning is removing access when someone leaves or changes roles, and doing it promptly.

**MAGGIE:** An account that outlives its employee is a ghost with a key. Turn off the ghost.

**GRAHAM:** And accounts can be restricted by circumstance. Location-based rules, by network or geography. Time-of-day restrictions. And impossible travel detection: a user who logs in from Atlanta, and twenty minutes later from Singapore, is either very fast or not one person.

**DAN:** And the most powerful accounts get their own discipline.

**CLAIRE:** Privileged access management, PAM. Administrator accounts are the crown jewels, so the goal is zero standing privilege: nobody holds admin rights all the time. Three tools on the exam. Just-in-time permissions, where elevated rights are granted for a short window and then expire. Password vaulting, where admin passwords live in a vault and are checked out, logged, and often changed after each use. And ephemeral credentials, created for one task and then destroyed.

**PETE:** I heard about a hacker who brought a ladder to work. He was going for privilege escalation.

**GRAHAM:** And just-in-time access is the policy that takes the ladder away again afterward.

*[chime]*

**DAN:** There was a time when a person carried one key for every door in his life, and the ring grew heavier every year. Then someone thought to make a single key that the other doors agreed to honor. That is single sign-on, and the agreements between the doors are federation. Maggie, start with the directory.

**MAGGIE:** A directory service is the big address book of the organization: users, computers, groups, and their attributes, all in one database. The protocol used to read and write it is LDAP, the Lightweight Directory Access Protocol. Entries have names built from pieces: common name, organizational unit, domain components. C-N equals Bob, O-U equals Marketing, D-C equals the company, D-C equals com.

**GRAHAM:** Windows domains add something worth knowing for later. Group Policy Objects, GPOs, which push settings to computers and users. A GPO is linked to an organizational unit, an OU, and applies to everything inside it. So if you want a setting for the marketing department only, you put marketing's accounts in their own OU, and link the GPO there. That came up on a practice exam, and we'll return to it in the endpoint episode.

**DAN:** Kerberos, then.

**CLAIRE:** Kerberos is the single sign-on protocol inside Windows domains. The central piece is the key distribution center, the KDC. When you log in, its authentication service gives you a ticket-granting ticket, a TGT. When you want to use a file server or an application, you present the TGT to the ticket-granting service, and it gives you a service ticket for that one resource. You never send your password to the file server at all. Tickets have timestamps, so clocks must stay in sync.

**PETE:** Kerberos is named after the three-headed dog that guards the gates of the underworld. Which is also how I'd describe our help desk on a Monday morning.

**GRAHAM:** I won't argue.

**DAN:** And beyond the organization's own walls?

**CLAIRE:** That's federation. Two separate organizations agree to trust each other's identities. The identity provider, the IdP, authenticates the user and vouches for her. The service provider, the SP, accepts that and grants access. Three standards. SAML, the Security Assertion Markup Language, passes signed assertions written in XML, and it's the workhorse of enterprise web single sign-on. OAuth is about authorization, not authentication. It lets you give one application limited access to your data in another, without handing over your password. When a photo printing site asks to read your cloud photo album, that's OAuth. It uses tokens, often JSON web tokens. And OpenID Connect adds an authentication layer on top of OAuth, so a site can actually learn who you are. "Sign in with" buttons on consumer websites mostly use it.

**MAGGIE:** So SAML: XML, enterprise. OAuth: permission, not identity. OpenID Connect: identity, built on OAuth. If the question says "authorize a third-party app to access an API," think OAuth.

**PETE:** I tried single sign-on at a speed-dating event. I walked up to every table and said, you've already been authenticated.

**GRAHAM:** And how did that go?

**PETE:** Access denied, across the board.

**DAN:** The exam also uses the word interoperability here: the ability for different systems and vendors to work together, which is the whole point of shared standards like these.

*[chime]*

**DAN:** That's our evening. Three things to carry home. First: multifactor means different categories, know, have, are, somewhere. A password and a security question are one factor, twice. False acceptance is the dangerous biometric error. Second: the access models. Discretionary, the owner decides. Mandatory, labels and clearances. Role-based, the job. Attribute-based, the whole situation. Rule-based, the administrator's rules for everyone. And keep admin rights just-in-time, vaulted, and temporary. And third: Kerberos uses tickets, SAML speaks XML, OAuth grants permission, and OpenID Connect proves identity. The guards at the water gate would have understood every word of it. Pete, close us out.

**PETE:** My password hint used to be "nice try." It worked beautifully, until I forgot the password, and the hint just laughed at me.

**GRAHAM:** Goodnight, everyone.
