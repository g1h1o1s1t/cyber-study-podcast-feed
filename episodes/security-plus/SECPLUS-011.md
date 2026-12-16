# SECPLUS-011 — Application Security

- **Topic:** Security+ SY0-701, Lesson 11
- **Objectives:** 4.1 (application security, sandboxing), 4.5 (secure protocols, DNS filtering, email security, DLP)
- **Audio:** `audio/security-plus/SECPLUS-011.mp3`
- **Sources:** [`sources/security-plus/SECPLUS-011.md`](../../sources/security-plus/SECPLUS-011.md)
- **Panel:** Dan (host), Claire, Maggie, Graham, Pete

## Learning objectives
1. Replace insecure protocols with secure ones, and know their ports.
2. Configure TLS safely: versions, cipher suites, downgrade attacks.
3. Explain SPF, DKIM, DMARC, email gateways, S/MIME, and DLP.
4. Use DNS filtering and DNSSEC.
5. Apply secure coding: input validation (server-side), secure cookies, code signing, error handling, static and dynamic analysis, sandboxing.

## Show notes
- **Swaps:** Telnet → SSH (22) · HTTP → HTTPS (443) · FTP → SFTP (22, over SSH) or FTPS (990, over TLS) · LDAP → LDAPS (636) · SNMPv1/2c → SNMPv3 · POP3 → POP3S (995) · IMAP → IMAPS (993) · SMTP → SMTPS (465) or SMTP with STARTTLS (587).
- **TLS:** use 1.2 or 1.3 only; disable SSL and TLS 1.0/1.1 to prevent downgrade attacks.
- **SPF** = which servers may send for a domain (DNS TXT record) · **DKIM** = a digital signature on the message, key published in DNS · **DMARC** = what to do when SPF/DKIM fail (none, quarantine, reject) plus reports.
- **S/MIME** encrypts and signs individual emails using certificates.
- **DLP** finds sensitive data leaving (email, web, USB) and blocks, alerts, or encrypts.
- **DNSSEC** signs DNS records so responses can be validated, defending against spoofing and cache poisoning.
- **Input validation** must happen on the server. Client-side checks are for convenience; they can be bypassed.
- **Sandboxing:** run untrusted code in isolation ("safe detonation").

## Script
**DAN:** The postal systems of the old empires had a curious flaw. Letters were carried with enormous care, by relays of riders across thousands of miles, under wax seals that a patient innkeeper could lift with a warm knife, read, and press back down. Some did. It took centuries, and a great many scandals, before anyone took the problem seriously. The internet repeated the whole history in about thirty years. Its first protocols were built by people who trusted each other, and they sent everything, including passwords, in the clear.

**DAN:** Welcome back to The Panel. Three topics tonight. Secure protocols, and the ones they replaced. Email and DNS security, which are mostly about proving who sent what. And secure coding, writing applications that don't trust what they're given. Pete?

**PETE:** Someone in our office asked me what SPF stands for. I said, it's not sunscreen. But it does stop you from getting burned.

**DAN:** Claire, the old protocols and their replacements.

**CLAIRE:** The exam wants you to know the insecure protocol, its secure replacement, and usually the port. Telnet, for remote command line access, sends everything in clear text, including passwords. Replace it with SSH, Secure Shell, on port twenty-two. HTTP becomes HTTPS, on port four-forty-three. FTP, plain file transfer, becomes either SFTP, which runs over SSH on port twenty-two, or FTPS, which is FTP protected with TLS, on port nine-ninety for the implicit version. LDAP, for directory lookups, becomes LDAPS, on port six-thirty-six.

**GRAHAM:** And email. POP3 becomes POP3S, port nine-ninety-five. IMAP becomes IMAPS, port nine-ninety-three. SMTP between servers can be secured with TLS, on port four-sixty-five for SMTPS, or five-eighty-seven with STARTTLS for clients submitting mail. And SNMP, the network management protocol. Versions one and two-c use community strings, which are essentially passwords sent in clear text, and the defaults are the words "public" and "private." Version three adds proper authentication and encryption. Use version three.

**MAGGIE:** Telnet is shouting your PIN across the bank lobby, and hoping everyone's too polite to remember it.

**DAN:** And TLS itself has versions.

**CLAIRE:** SSL, the predecessor, and the early TLS versions, one point oh and one point one, are all deprecated. Use TLS one point two or one point three, and disable everything older. Otherwise, an attacker can attempt a downgrade attack, tricking the client and server into negotiating an old, weaker version. A cipher suite is the bundle of algorithms a TLS connection uses: key exchange, authentication, bulk encryption, and hashing. TLS one point three simplified the list a great deal, and removed the weak options.

**GRAHAM:** And the protocol behind every name lookup, DNS, has its own protection. DNSSEC, the DNS Security Extensions, digitally signs DNS records, so a resolver can verify that a response really came from the domain's authoritative server and wasn't forged. It's the defense against DNS spoofing and cache poisoning, the technique behind pharming.

*[chime]*

**DAN:** Anyone can write a letter and sign it with a famous name. For most of history, the only defense was a seal, and a good memory for handwriting. Email inherited the problem entirely. Maggie, three acronyms that every exam taker confuses.

**MAGGIE:** SPF, DKIM, and DMARC. All three live in DNS. SPF, the Sender Policy Framework, is a record that lists which mail servers are allowed to send email for a domain. If a message claiming to be from your bank comes from a server that isn't on the bank's list, it fails SPF. It's a guest list for mail servers.

**CLAIRE:** DKIM, DomainKeys Identified Mail, adds a digital signature to each message. The sending server signs it with a private key, and publishes the public key in DNS, so the receiving server can check the signature. It proves the message came from that domain, and wasn't altered on the way.

**GRAHAM:** And DMARC, Domain-based Message Authentication, Reporting and Conformance, ties the two together. It tells receiving servers what to do when a message fails SPF and DKIM checks: do nothing, quarantine it, or reject it outright. And it sends reports back to the domain owner, showing who's sending mail in their name.

**MAGGIE:** SPF is the guest list. DKIM is the wax seal. DMARC is the butler's instructions for what to do with anyone who shows up without either one.

**DAN:** And beyond those three?

**CLAIRE:** An email gateway sits in front of the mail system and inspects everything going in and out: spam filtering, antivirus scanning of attachments, phishing detection, and rewriting links so they're checked when they're clicked. S/MIME, Secure/Multipurpose Internet Mail Extensions, uses certificates to encrypt and digitally sign individual messages, so it needs a PKI.

**PETE:** A shopper avoided the canned meat aisle at the grocery store. Her spam filter was on.

**GRAHAM:** And data loss prevention, DLP, works in the other direction. It looks for sensitive information leaving the organization, credit card numbers, health records, files marked confidential, whether by email, web upload, or USB drive, and blocks the message, warns the sender, or encrypts it automatically, according to policy. Email is the most common path for accidental leaks, which is why email DLP gets its own line.

**CLAIRE:** And DNS filtering. Every web visit begins with a DNS lookup, so a filtering DNS resolver can refuse to resolve domains known to be malicious, or in blocked categories. It's simple, it works for every device that uses that resolver, and it stops many threats before a connection is ever made.

*[chime]*

**DAN:** There's a principle in old contract law, which I'm told survives in some form to this day: let the buyer beware. Software has its own version, and it's stricter. Let the program beware, of everything it's handed. Graham.

**GRAHAM:** Input validation is the foundation. Every piece of data that comes from outside, a form field, a URL, an uploaded file, should be checked before the application uses it. The exam's methods: allow lists of acceptable values, data type checks, range checks, regular expressions for format, and encoding, so special characters are treated as text rather than code. Injection attacks, like SQL injection, are what happens when this is skipped.

**CLAIRE:** And the critical point: validation must be done on the server. Client-side validation, in the browser, is good for convenience, catching a typo before the form is submitted. But the attacker controls the client. He can turn off the script, or send the request straight to the server, skipping the browser entirely. Client-side checks are courtesy. Server-side checks are security.

**MAGGIE:** Checking at the client is asking the fox whether he's a chicken. He'll say yes every time.

**DAN:** Then the rest of the secure coding list.

**CLAIRE:** Secure cookies: cookies marked so they're only sent over HTTPS, and can't be read by scripts on the page. Code signing: developers sign their software with a certificate, so users can verify who published it and that it hasn't been altered. Static and dynamic analysis, which we met in the vulnerability episode. Peer review of code. Careful error handling: errors should be logged for the developers, not displayed to users, because detailed error messages tell an attacker exactly how the application is built. And memory management, to avoid buffer overflows.

**GRAHAM:** And sandboxing. Running code in an isolated environment, where it can't reach the operating system, other programs, or the network. Browsers sandbox each website. Security teams sandbox suspicious attachments and watch what they do, which is sometimes called safe detonation.

**PETE:** Safe detonation. The only kind of detonation human resources has ever approved.

**DAN:** And the exam pairs sandboxing with monitoring: watching applications in production for errors and attacks, so that what got past the code review gets caught later.

*[chime]*

**DAN:** That's our evening. Three things to carry home. First, the swaps: Telnet to SSH on twenty-two, HTTP to HTTPS on four-forty-three, LDAP to LDAPS on six-thirty-six, and SNMP to version three. Use TLS one point two or newer, and disable the rest to stop downgrade attacks. Second: SPF is the list of allowed senders, DKIM is the signature, and DMARC says what to do when they fail. DNSSEC signs DNS answers, and DLP stops sensitive data walking out the door. And third: validate input on the server, because the client can't be trusted. Sign your code, secure your cookies, keep error details in the logs, and sandbox whatever you're not sure of. The old couriers, I'm told, eventually got better seals. And the innkeepers had to find something else to read. Pete, close us out.

**PETE:** Why are emails always so lonely? They're terrified of attachments.

**GRAHAM:** Goodnight, everyone.
