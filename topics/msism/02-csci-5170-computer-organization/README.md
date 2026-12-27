# CSCI 5170 – Computer Organization

**Term:** Spring 2027, Term 2 (Mar 9 – May 7, 2027) · **Episode prefix:** `CSCI5170`

## About the course
Logic circuits and computer organization: Boolean algebra, combinational and sequential circuit design, registers, ALUs, data paths, instruction set architectures, memory hierarchy, and instruction-level parallelism. Graduate students complete a digital logic design project. The whole course runs in 8 weeks.

## Pre-class reading
Read *Code* in January and February, then do Nand2Tetris Part I.

| Resource | Where | Use it for |
|---|---|---|
| Charles Petzold, *Code*, 2nd ed. (2022) | O'Reilly; Libby | Relays to gates to a working CPU, one layer at a time |
| Nand2Tetris Part I (projects 1–6) | Free | Build gates, an ALU, registers, memory and a CPU in a simulator |
| Patterson & Hennessy, *Computer Organization and Design*, RISC-V ed. | O'Reilly | The standard text; check which instruction set the syllabus uses |
| Harris & Harris, *Digital Design and Computer Architecture*, RISC-V ed. | Libby; free labs and slides | Combinational and sequential logic design for the graduate project |

## Episode plan
The published series follows Patterson & Hennessy, *Computer Organization and Design*, MIPS edition, 6th ed. (O'Reilly). Check which edition the syllabus uses.

| ID | Episode | Topics |
|---|---|---|
| CSCI5170-001 | What Makes a Computer Fast | Layers of abstraction, the five parts of a computer, response time vs. throughput, the CPU time equation, the power wall, and Amdahl's Law. |
| CSCI5170-002 | Numbers in Hardware | Binary and hex, two's complement, sign extension, and how to tell a carry from an overflow. |
| CSCI5170-003 | Gates to an ALU | Truth tables, gates, and DeMorgan; decoders and multiplexers; building an ALU and a faster adder. |
| CSCI5170-004 | Sequential Logic | Clocks, latches, flip-flops, setup and hold; registers, SRAM and DRAM; finite-state machines. |
| CSCI5170-005 | Speaking MIPS | Registers, loads and stores, byte addressing; how instructions become numbers; masks, shifts, branches, and loops. |
| CSCI5170-006 | Procedures, the Stack, and Addressing | Calling conventions and the stack; large constants, branch and jump targets, the five addressing modes; compiler to loader, and atomic operations. |
| CSCI5170-007 | Multiply, Divide, and Floating Point | Shift-and-add multiplication, restoring division, Hi and Lo; IEEE 754; why floating-point order matters. |
| CSCI5170-008 | Datapath and Control | Tracing add, lw, sw, and beq through the processor; setting every control signal; single-cycle vs. multicycle timing. |
| CSCI5170-009 | Pipelining | The laundry analogy and five stages; data hazards, forwarding, and load-use stalls; branch prediction. |
| CSCI5170-010 | Exceptions and Going Wider | EPC, Cause, and precise exceptions; multiple issue and loop unrolling; out-of-order execution, renaming, and speculation. |
| CSCI5170-011 | Caches | Locality and the memory hierarchy; tag, index, and offset; associativity, write policies, average memory access time, and the three Cs. |
| CSCI5170-012 | Virtual Memory and Dependability | Page tables, the TLB, and page faults; Hamming codes and RAID; cache coherence and false sharing. |
| CSCI5170-013 | Parallel Processors | Amdahl's Law and scaling; SIMD, MIMD, multithreading, GPUs, and domain-specific chips; shared memory, message passing, and the roofline. The series finale. |

## Episodes
- [CSCI5170-001 – What Makes a Computer Fast](../../../episodes/msism/csci-5170-computer-organization/CSCI5170-001.md)
- [CSCI5170-002 – Numbers in Hardware](../../../episodes/msism/csci-5170-computer-organization/CSCI5170-002.md)
- [CSCI5170-003 – Gates to an ALU](../../../episodes/msism/csci-5170-computer-organization/CSCI5170-003.md)
- [CSCI5170-004 – Sequential Logic](../../../episodes/msism/csci-5170-computer-organization/CSCI5170-004.md)
- [CSCI5170-005 – Speaking MIPS](../../../episodes/msism/csci-5170-computer-organization/CSCI5170-005.md)
- [CSCI5170-006 – Procedures, the Stack, and Addressing](../../../episodes/msism/csci-5170-computer-organization/CSCI5170-006.md)
- [CSCI5170-007 – Multiply, Divide, and Floating Point](../../../episodes/msism/csci-5170-computer-organization/CSCI5170-007.md)
- [CSCI5170-008 – Datapath and Control](../../../episodes/msism/csci-5170-computer-organization/CSCI5170-008.md)
- [CSCI5170-009 – Pipelining](../../../episodes/msism/csci-5170-computer-organization/CSCI5170-009.md)
- [CSCI5170-010 – Exceptions and Going Wider](../../../episodes/msism/csci-5170-computer-organization/CSCI5170-010.md)
- [CSCI5170-011 – Caches](../../../episodes/msism/csci-5170-computer-organization/CSCI5170-011.md)
- [CSCI5170-012 – Virtual Memory and Dependability](../../../episodes/msism/csci-5170-computer-organization/CSCI5170-012.md)
- [CSCI5170-013 – Parallel Processors](../../../episodes/msism/csci-5170-computer-organization/CSCI5170-013.md)
