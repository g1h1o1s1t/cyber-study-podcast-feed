# CYBR 6400 – Digital Forensics

**Term:** Spring 2027, Term 1 (Jan 13 – Mar 8, 2027) · **Episode prefix:** `CYBR6400`

## About the course
Digital forensics investigative basics, examination techniques and criteria, and hands-on labs. Graduate students complete a forensics project that requires rigorous, reproducible methods.

## Pre-class reading
Start with NIST SP 800-86 and Carrier's file-system chapters, then practice on CFReDS images in Autopsy.

| Resource | Where | Use it for |
|---|---|---|
| NIST SP 800-86, *Guide to Integrating Forensic Techniques into Incident Response* | Free | The collection → examination → analysis → reporting process |
| NIST SP 800-61 Rev. 3 (April 2025) | Free | Where forensics sits inside incident response under CSF 2.0 |
| Brian Carrier, *File System Forensic Analysis* | O'Reilly | How FAT, NTFS and ext store and delete data |
| William Oettinger, *Learn Computer Forensics*, 2nd ed. | O'Reilly | A full investigation, acquisition to report |
| Ligh, Case, Levy & Walters, *The Art of Memory Forensics* | O'Reilly | Memory acquisition and Volatility; Part I (ch. 1–4) before class |
| NIST CFReDS practice images | Free | Disk, memory and mobile images with documented contents |
| Autopsy / The Sleuth Kit | Free tool | Practice against a CFReDS image before week 1 |
| Cliff Stoll, *The Cuckoo's Egg* | Libby audiobook | A real investigation built from logs and evidence handling |

## Episode plan
Built from the concepts most likely to be hard. Three topics per episode.

| ID | Episode | Topics |
|---|---|---|
| CYBR6400-001 | The Forensic Process | SP 800-86's four phases · where forensics fits in incident response (SP 800-61r3) · the three rules: work on a copy, verify integrity, document every step |
| CYBR6400-002 | Inside NTFS | the MFT, its mirror, and MFT records · resident vs. non-resident data · slack, unallocated space, and why "deleted" doesn't mean gone |
| CYBR6400-003 | Timestamps and Timelines | the four NTFS timestamps (modified, accessed, MFT changed, created) · `$STANDARD_INFORMATION` vs. `$FILE_NAME` and spotting faked times · UTC vs. local time and building a clean timeline |
| CYBR6400-004 | Windows Artifacts | registry hives · ShellBags and Prefetch · LNK files and Jump Lists |
| CYBR6400-005 | Reading Raw Hex | little-endian values · MBR partition tables · GPT |
| CYBR6400-006 | Memory Forensics | order of volatility and acquisition · Volatility basics · what memory shows that disk doesn't |
| CYBR6400-007 | Reports That Hold Up | hash verification · chain of custody · a report someone else can reproduce |

## Episodes
- [CYBR6400-001 – The Forensic Process](../../../episodes/msism/cybr-6400-digital-forensics/CYBR6400-001.md)
- [CYBR6400-002 – Inside NTFS](../../../episodes/msism/cybr-6400-digital-forensics/CYBR6400-002.md)
- [CYBR6400-003 – Timestamps and Timelines](../../../episodes/msism/cybr-6400-digital-forensics/CYBR6400-003.md)
- [CYBR6400-004 – Windows Artifacts](../../../episodes/msism/cybr-6400-digital-forensics/CYBR6400-004.md)
- [CYBR6400-005 – Reading Raw Hex](../../../episodes/msism/cybr-6400-digital-forensics/CYBR6400-005.md)
- [CYBR6400-006 – Memory Forensics](../../../episodes/msism/cybr-6400-digital-forensics/CYBR6400-006.md)
- [CYBR6400-007 – Reports That Hold Up](../../../episodes/msism/cybr-6400-digital-forensics/CYBR6400-007.md)
