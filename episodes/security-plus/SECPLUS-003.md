# SECPLUS-003 — Cryptography

- **Topic:** Security+ SY0-701, Lesson 3
- **Objectives:** 1.4
- **Audio:** `audio/security-plus/SECPLUS-003.mp3`
- **Sources:** [`sources/security-plus/SECPLUS-003.md`](../../sources/security-plus/SECPLUS-003.md)
- **Panel:** Dan (host), Claire, Maggie, Graham, Pete

## Learning objectives
1. Compare symmetric and asymmetric encryption, hashing, and digital signatures, and know what each provides.
2. Explain PKI: certificate authorities, the chain of trust, CSRs, SAN and wildcard certificates, self-signed certificates, and revocation (CRL vs. OCSP).
3. Choose the right tool for protecting keys: TPM, HSM, secure enclave, key escrow.
4. Explain encryption by data state and storage level, key exchange, perfect forward secrecy, salting, key stretching, blockchain, and obfuscation.

## Show notes
- **Symmetric:** one shared key, fast, good for bulk data (AES). Problem: getting the key to the other side safely.
- **Asymmetric:** public/private key pair, slow, used for key exchange and signatures (RSA 2048+, ECC 256+).
- **Hashing:** one-way, fixed-length digest, proves integrity (SHA-256; MD5 is broken for security use).
- **Digital signature:** hash signed with the sender's private key, verified with their public key. Integrity + authentication + non-repudiation.
- **Self-signed certificate:** signed by its own key, no third-party trust. Fine for internal testing, not for the public.
- **Revocation:** CRL is a published list; OCSP asks about one certificate in real time. OCSP stapling lets the server attach the answer.
- **TPM** (chip in the computer) vs. **HSM** (dedicated, tamper-resistant appliance) vs. **secure enclave** (protected area of the processor).
- **Perfect forward secrecy:** fresh session keys each time, so stealing the server's private key later can't decrypt old sessions.
- **Salting** defeats precomputed rainbow tables; **key stretching** (PBKDF2, bcrypt) slows brute force.
- **Obfuscation:** steganography (hide it in other data), tokenization (swap it for a token), data masking (hide part of it).

## Script
**DAN:** There is a stone in a museum in London that was carved over two thousand years ago, with the same royal decree written on it three times, in three different scripts. For centuries no one could read the oldest of them. The words sat there in plain sight, perfectly preserved, and perfectly secret, until a patient man with a good deal of time and a second language worked out the key. That's cryptography in a sentence. A secret isn't a thing you hide. It's a thing you can leave out in the open, because without the key, it means nothing at all.

**DAN:** Welcome back to The Panel. Cryptography tonight, in three parts. The algorithms themselves. Public key infrastructure, the machinery of trust. And the practical solutions: where you encrypt, how keys get exchanged, and the small tricks like salting. Pete, you look like you've been waiting.

**PETE:** I've been told that cryptography is about hiding things in crypts. So I went to look at an ancient pyramid that archaeologists had just dug up. And sure enough, it was completely un-crypted.

**GRAHAM:** We are eleven seconds in.

**DAN:** Claire. The two kinds of encryption.

**CLAIRE:** Symmetric encryption uses one secret key, the same key to encrypt and to decrypt. It's fast, which makes it right for bulk data, like a whole disk or a large file. The standard you need to know is AES, the Advanced Encryption Standard, with keys of one hundred twenty-eight or two hundred fifty-six bits. The weakness is distribution. Both sides need the same key, so how do you get it to the other side without someone intercepting it?

**MAGGIE:** It's like hiding the house key under the mat. Works fine, as long as nobody else in the county knows about the mat.

**CLAIRE:** Asymmetric encryption solves that with a pair of keys: a public key you can hand to anyone, and a private key you never share. Whatever one key encrypts, only the other can decrypt. It's much slower, so it's used for small jobs: exchanging a symmetric key, and digital signatures. The names to know are RSA, with keys of two thousand forty-eight bits or more, and elliptic curve cryptography, ECC, which gets the same strength from much shorter keys, two hundred fifty-six bits or so. That makes ECC popular on phones and small devices.

**GRAHAM:** And note that key length only compares fairly within the same family. A two-hundred-fifty-six-bit ECC key and a two-thousand-forty-eight-bit RSA key aren't a contest of numbers. They're different animals.

**DAN:** Then hashing.

**CLAIRE:** A hash function turns input of any size into a fixed-length digest. It's one way, so you can't recover the input from the digest, and it should be collision resistant, meaning two different inputs shouldn't produce the same digest. Hashes prove integrity, and they're how passwords should be stored. The algorithm to know is SHA, the Secure Hash Algorithm, two fifty-six bits or better. MD5 is the old one, with only a one-hundred-twenty-eight-bit digest. Collisions have been demonstrated, so it isn't trusted for security anymore.

**PETE:** So the server keeps all our passwords encrypted.

**CLAIRE:** Hashed, Pete. Passwords are hashed, not encrypted. Encryption can be reversed with the key. A hash can't be reversed at all. That's exactly why it's used for passwords. The server never needs to know your password, only whether what you typed produces the same hash.

**PETE:** I'm sure we can hash this out.

**MAGGIE:** And there it is.

**DAN:** We met digital signatures in episode one. Let's tie them in properly.

**CLAIRE:** A digital signature combines the two ideas. The sender hashes the message, then encrypts that hash with her private key. The receiver decrypts it with her public key and compares it to his own hash of the message. If they match, he knows three things. The message wasn't changed, which is integrity. It came from the holder of that private key, which is authentication. And she can't deny sending it, which is non-repudiation.

**GRAHAM:** And the direction matters. To keep something secret, you encrypt with the recipient's public key, so only his private key can open it. To sign something, you use your own private key, so anyone with your public key can check it. Confidentiality: their public key. Signature: your private key. People reverse these under pressure.

*[chime]*

**DAN:** In the old republics, a letter of introduction was worth exactly as much as the name at the bottom of it. A stranger arrived at your door with a sealed page from a man you trusted, and on the strength of that seal you gave the stranger a bed. Public key infrastructure is that letter, made of mathematics. Claire, who writes the letters?

**CLAIRE:** A certificate authority, or CA. A digital certificate binds a public key to an identity, a person, a computer, or a website, and the CA signs it to vouch for that binding. The standard format is X.509. A certificate holds the subject's public key, who the subject is, what the certificate may be used for, how long it's valid, and the CA's signature.

**MAGGIE:** And who vouches for the CA?

**GRAHAM:** Another CA, until you run out of CAs. That's the chain of trust. At the top sits the root certificate authority. The root signs intermediate CAs, and the intermediates sign the leaf certificates that websites and users actually present. The root's own certificate is self-signed, because there's no one above it. Your browser and operating system ship with a list of roots they've decided to trust.

**DAN:** Which brings us to the certificate that cost us a question.

**CLAIRE:** A self-signed certificate is one where the subject signs its own certificate, with no CA involved. It still encrypts perfectly well. What it lacks is trust. No outside system has any reason to believe it, so browsers will warn about it. That makes it fine for internal testing and lab environments, and wrong for anything the public touches. So if a question describes a company using a certificate internally, for testing, and avoiding it publicly because external systems won't trust it, the answer is a self-signed certificate.

**PETE:** So a self-signed certificate is like a letter of recommendation I wrote for myself.

**MAGGIE:** Signed, sealed, and believed by absolutely no one.

**DAN:** How does an organization get a proper certificate?

**CLAIRE:** The organization generates its own key pair, and sends the public key to the CA in a certificate signing request, a CSR. Notice what is not sent: the private key. The private key never leaves the subject. The CA checks the identity, signs, and issues the certificate. Then two name fields. The common name, CN, is the old way of recording the server's name. The subject alternative name, SAN, is the modern way, and it can list several names in one certificate. And a wildcard certificate covers every subdomain at one level, written with an asterisk, like star dot example dot com.

**GRAHAM:** And when a certificate must die before its time, because the key was stolen, say, it's revoked. There are two ways to check. A certificate revocation list, a CRL, is a list the CA publishes of revoked certificates. You download the list and look. The Online Certificate Status Protocol, OCSP, lets you ask about one specific certificate, in real time. And with OCSP stapling, the web server fetches that answer itself and attaches it to the handshake, which saves the browser the trouble.

**MAGGIE:** CRL is reading the whole newspaper to see if your neighbor got arrested. OCSP is calling the sheriff and asking.

**DAN:** And where do we keep the keys?

**CLAIRE:** There are three kinds of key-storage hardware to tell apart. A Trusted Platform Module, a TPM, is a chip built into a computer's motherboard or processor. It stores keys for that one machine, for things like full disk encryption and checking that the boot process hasn't been tampered with. A hardware security module, an HSM, is a dedicated, tamper-resistant appliance, or a card, that generates and stores keys for many systems, like a CA's signing keys. And a secure enclave is a protected area inside the processor that keeps keys and sensitive operations isolated, even from the rest of the system.

**GRAHAM:** And key escrow is keeping a copy of keys with a trusted third party, so data can be recovered if the key is lost. The danger is obvious: whoever holds the copy can impersonate you. So recovery is often protected with M of N control. The key is split, and any three of five custodians, say, must come together to rebuild it.

**PETE:** Like a heavy metal band. It's all about the keys.

**GRAHAM:** I'm going to allow that one, because I can't think of a reason not to.

*[chime]*

**DAN:** And now, the practical part. A lock is only as useful as the door you fit it to. Maggie.

**MAGGIE:** Start with the three data states, because the exam loves them. Data at rest is sitting in storage: a disk, a database, a backup tape. Data in transit is moving across a network. And data in use is being worked on in memory, right now. Each needs a different kind of protection.

**CLAIRE:** For data at rest, there are levels. Full disk encryption protects the whole drive, often in the drive's own firmware, which is called a self-encrypting drive. Partition and volume encryption protect a part of the disk. File encryption protects individual files. And database encryption can protect the whole database, or go down to the column or the record, so the most sensitive fields get extra protection.

**GRAHAM:** And backups deserve their own mention, since a practice question went astray there. If backups must travel offsite and comply with privacy rules, the answer is to encrypt them. A tape in the back of a courier's van is data at rest, on wheels.

**DAN:** Data in transit, then. How do two strangers agree on a key?

**CLAIRE:** This is where symmetric and asymmetric work together. Asymmetric cryptography is used to agree on, or exchange, a symmetric session key. Then the fast symmetric key encrypts the actual conversation. That's what TLS does every time you visit a secure website. The classic method of agreeing on a key across an open channel is the Diffie-Hellman key exchange.

**GRAHAM:** And perfect forward secrecy is the property that a fresh, temporary key is made for each session, and then thrown away. So if an attacker records your encrypted traffic today, and steals the server's private key next year, he still can't decrypt what he recorded. The old sessions never depended on that key. In TLS one point three, every full handshake works this way.

**DAN:** Salting and key stretching. Briefly, because they're easy points.

**CLAIRE:** People choose weak, predictable passwords, so hashes alone aren't enough. An attacker can use precomputed tables of hashes, called rainbow tables, to look passwords up. A salt is a random value added to each password before it's hashed, and stored alongside it. It makes every hash unique, even for two users with the same password, and it makes precomputed tables useless. Key stretching runs the hashing many thousands of times, so every single guess costs the attacker more time. PBKDF2 and bcrypt are the names to recognize.

**MAGGIE:** Salt makes his cheat sheet worthless. Stretching makes every guess slow. Together they turn a weekend job into a lifetime.

**DAN:** Then blockchain.

**GRAHAM:** A blockchain is a list of records, called blocks, where each block includes the hash of the one before it. Change any old block, and every hash after it breaks, so tampering is obvious. When the list is shared, publicly, across many computers, it's called an open public ledger. Cryptocurrency is the famous use, but the exam only wants the idea: chained hashes, and a shared, tamper-evident record.

**DAN:** And finally, obfuscation. Hiding things in plain sight.

**CLAIRE:** Steganography hides a message inside other data, most often an image, so nobody even knows there's a message. Tokenization swaps sensitive data, like a card number, for a meaningless token, and keeps the real value in a secure vault. Data masking hides part of the data, so you see only the last four digits. The difference to remember: tokenization can be reversed by the system holding the vault. Masking is just for display.

**PETE:** Steganography. Like how kids hide their vegetables under the mashed potatoes. The broccoli is technically on the plate. You just can't see it.

**DAN:** That's a better explanation than the textbook, Pete.

*[chime]*

**DAN:** That's our evening. Three things to carry home. First: symmetric is one shared key, fast, for bulk data, and asymmetric is a key pair, slow, for key exchange and signatures. To keep a secret, use their public key. To sign, use your own private key. Second: a self-signed certificate encrypts but carries no outside trust, so it belongs in the lab, not on the public website. CRL is the published list. OCSP is the real-time question. And third: salt defeats rainbow tables, stretching slows every guess, and perfect forward secrecy means a stolen key can't unlock yesterday. The stone in the museum, I'm told, is still there. Its secret has been out for two hundred years, and still nobody has stolen it. Pete, close us out.

**PETE:** Why was the encrypted message so confident? Because nobody could read it.

**GRAHAM:** Goodnight, everyone.
