# DDCA-013 — Sources

Accessed 2026-12-27.

## Harris & Harris, *Digital Design and Computer Architecture*, 2nd ed. (2012), Chapter 7
- **URLs (read on O'Reilly Learning):** https://learning.oreilly.com/library/view/digital-design-and/9780123944245/xhtml/CHP007.html and https://learning.oreilly.com/library/view/digital-design-and/9780123944245/xhtml/CHP007_a.html
- **Supports:**
  - §7.5 pipelined datapath, hazards, forwarding, stalls, flushes, performance (Example 7.9)
  - §7.7 exceptions
  - §7.8 deep pipelines, branch prediction, superscalar, out-of-order, renaming, SIMD, threads, multiprocessors

## Notes
- Ideas are in our own words, with no long quotes.
- The 1.15 CPI, 550 ps, and 63.3 s are the book's (§7.5.5).
- The table of 5 to 40 stages is ours, in the style of the book's own example in §7.8.1, and its CPIs are assumed, not measured. The loop of 10 for branch predictors is the book's.
- The hazard section (§7.5.3) was read only at the start, and §7.7–7.8 in part. §7.6 (HDL) and §7.9 (x86) are not covered in the episode.
