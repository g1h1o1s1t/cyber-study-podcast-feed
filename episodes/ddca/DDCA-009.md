# DDCA-009 — Memory Arrays and FPGAs

- **Topic:** Digital Design and Computer Architecture, episode 9
- **Audio:** `audio/ddca/DDCA-009.mp3`
- **Sources:** [`sources/ddca/DDCA-009.md`](../../sources/ddca/DDCA-009.md)
- **Panel:** Dan (host), Claire, Maggie, Graham, Pete

## Learning objectives
1. Describe a memory array: wordlines, bitlines, depth, width, and ports.
2. Compare flip-flops, SRAM, and DRAM by transistors, speed, and upkeep.
3. Trace the ROM family from masks to Flash.
4. Explain how a memory can act as logic, and what a PLA does differently.
5. Describe what's inside an FPGA, estimate its speed, and compare it with an ASIC.

## Show notes
- **Array:** N address bits → 2ᴺ words (depth). M bits per word (width). Size = depth × width. Our example: 11 address bits, 16-bit words: 2,048 × 16 = 32,768 bits (32 Kb).
- **Read:** float the bitlines, raise one wordline, the cells drive the bitlines. **Write:** drive the bitlines hard, then raise the wordline.
- **Ports:** each port reaches one address at a time. A register file commonly has two read ports and one write port.

| Memory | Transistors per bit | Speed | Keeps data by |
|---|---|---|---|
| Flip-flop | about 20 | fast | logic gates |
| SRAM | 6 | medium | cross-coupled inverters |
| DRAM | 1 (plus a capacitor) | slow | charge; read is destructive; refresh every few milliseconds |

- **Volatile** (RAM) forgets when the power goes. **Nonvolatile** (ROM) doesn't. The names are historical: ROMs are randomly accessed too, and modern ones can be written.
- **ROM family:** mask ROM (set at the factory) → PROM (blow fuses once) → EPROM (floating gate, erase with ultraviolet light) → EEPROM and Flash (erase electrically; Flash in large blocks).
- **Memory as logic:** a 2ᴺ × M memory does any M functions of N inputs. That's a **lookup table (LUT)**.
- **PLA:** programmable ANDs, then programmable ORs. Only the products you need, not every minterm.
- **FPGA:** a grid of logic elements (each with small LUTs and flip-flops), programmable wiring, I/O elements, and often built-in memories, multipliers, and processors. The configuration is usually held in SRAM, so it's loaded at power-up.
- **Timing (figures from the book's Table A.1, for one 2012-era part):** t_pcq 199, setup 76, logic element 381, wire 246 ps. Our example at 200 MHz: (5,000 − 199 − 76) / 627 = 7.5, so at most 7 logic elements in a row.
- **FPGA vs. ASIC:** the FPGA is roughly ten times worse in speed and area than hard-wired logic, but there's no mask cost and you can change it tomorrow.

## Script
**DAN:** There's a wall in the old post office with four hundred brass doors. My grandmother had number two hundred and twelve. When I was small, I used to think there was someone behind it who remembered us. Then one day a door was open, and I looked straight through, and saw a man in a gray coat, walking along the back with a cart. He didn't know anybody. He only knew the numbers. It was a disappointment. But I've come to think that it's rather a marvel, what you can do for people without knowing who they are.

**DAN:** Welcome back to The Panel. I'm Dan. Digital Design and Computer Architecture, episode nine: Memory Arrays and F-P-G-As. Claire.

**CLAIRE:** Good evening. Tonight we go from remembering one bit, to remembering billions. And then we find out that a memory can think.

**DAN:** Maggie.

**MAGGIE:** It can't think. It can look things up very quickly. So can I.

**DAN:** Graham.

**GRAHAM:** I've brought a pencil, in case one of you forgets.

**DAN:** And Pete.

**PETE:** The toaster's going to remember how everybody likes their toast. There are nine of us. It's going to need a lot of memory, and some counseling.

**DAN:** Three topics. First, how a memory's laid out, and what holds a bit. Second, memories that keep their contents with the lights off. And third, the chip that can become any other chip.

*[chime]*

**DAN:** The man in the gray coat told me how it worked, in the end. Every row had a cord. You pulled the cord, and all the little doors along that row would open at the back together. "You never open just one," he said. "You open the row. And then you take what you came for." Claire.

**CLAIRE:** He's described a memory array. It's a grid. Each row is a word. You give it an address, and a decoder turns on exactly one line. It's called the wordline. All the cells in that row are connected at the same time, and their bits come out along the columns. Those are called the bitlines.

**DAN:** The cord, and the doors.

**CLAIRE:** How many rows? With N address bits, two to the N rows. That's the depth. How many bits in each row? That's the width. So with eleven address bits, there are two thousand and forty-eight words. If each word's sixteen bits, the whole thing holds about thirty-two thousand bits.

**MAGGIE:** Depth times width. And a "port" is one way in. If a memory has one port, you can do one thing at a time. The registers in a processor need to read two numbers and write a third in the same cycle, so they've got three ports.

**DAN:** And what's in the box?

**CLAIRE:** There are three choices. The flip-flop, that we know. It's fast, and it takes about twenty transistors for one bit. The second's called static RAM, or S-RAM. It's the two brothers on the bench, the two inverters in a loop, with two little switches to reach them. Six transistors.

**MAGGIE:** And the third is dynamic RAM, or D-RAM. One transistor. One. Next to it is a tiny bucket for charge. If the bucket's full, it's a one. If it's empty, it's a zero.

**GRAHAM:** One transistor, instead of twenty. What's the catch?

**MAGGIE:** Where shall I start? First, to read the bucket, you have to tip it out. So reading destroys it, and you've got to fill it again. Second, the bucket leaks. Every few milliseconds you have to go around and top up every bucket in the building. And third, one tiny bucket doesn't make much of a splash on a long wire, so it's slow.

**CLAIRE:** So you use each of them for what it's good at. Flip-flops for a few bits that you need at once. S-RAM for the caches. D-RAM for the main memory, where you want billions of bits, and you want them cheap.

**PETE:** In the last series I said D-RAM was me, repeating somebody's name at a party so I wouldn't forget it. I'd like to update that. I've now forgotten who it was.

**GRAHAM:** It was Susan.

*[chime]*

**DAN:** In the churchyard where my people are, there's a stone so worn that you can't make out the name. But next to it is a brass plate, that was put up the same year, and it's as clear as morning. I once asked the sexton why anyone had bothered with stone. "Stone was cheaper," he said. Then he thought for a bit. "And you can't change brass," he said. "One family found that out." Claire.

**CLAIRE:** Everything so far has been volatile. When the power goes off, it's gone. A nonvolatile memory keeps its contents. For historical reasons, those are called ROM. Read-only memory.

**MAGGIE:** And both names are terrible. RAM means random access. But you can access a ROM in any order you like. ROM means read-only. But these days, you can write to nearly all of them. So ignore the names. RAM forgets, and ROM remembers.

**CLAIRE:** The first ones really were read-only. For each bit, there either is a transistor, or there isn't, and it's decided at the factory. After that came the P-ROM, which you could write to one time. You'd blow tiny fuses.

**PETE:** One time. So there's no going back, and everybody's nervous, and somebody spent too much. It's well named. It's a prom.

**GRAHAM:** I'm ashamed to say that I saw that coming, and I did nothing.

**CLAIRE:** Then came one that you could erase, with ultraviolet light. The chip had a little glass window in it. It has a gate that isn't connected to anything at all. It floats, inside the glass. If you push some electrons onto it, with a high voltage, they're stuck there. For years.

**DAN:** And that's the brass plate.

**CLAIRE:** And then came the kind you can erase electrically. If you do it in large blocks, it's called Flash. That's what's in your phone, and on every memory stick. It was invented at Toshiba, by a man named Fujio Masuoka. He worked on it on nights and weekends, without permission.

**MAGGIE:** A twenty-five billion dollar market, when this book was written. Without permission.

**DAN:** So then, for the toaster?

**CLAIRE:** What everyone likes goes into Flash, so that it survives when Pete pulls out the plug. While it's running, it can copy that into S-RAM, and work from there.

*[chime]*

**DAN:** I once saw an actor, at a small theater, play eleven parts in a single evening. There was a hat for each. Between scenes he'd reach behind the curtain and put on another. He was a duchess, and then he was a horse. And I noticed that the audience never got confused, but the actor playing opposite him did. It takes a certain kind of person to be nobody in particular, so completely, that they can be anyone. Claire.

**CLAIRE:** That's a very good way in. First, here's the idea. We said in episode three that a mux could be a recipe box. So could a memory. Put the inputs on the address lines. At each address, store the answer. Now the memory's doing logic. It's called a lookup table.

**MAGGIE:** And you don't have to rewire anything to change it. You write different ones and zeros. The hardware's the same, and the function's new.

**CLAIRE:** There's an older cousin that's called a programmable logic array. P-L-A. It's got a row of AND gates, and a row of OR gates, and you choose the connections. It's sum of products, in silicon. A memory has to store every row of the truth table. The P-L-A only makes the products that you need.

**DAN:** And that brings us to the letters that everyone's been waiting for.

**CLAIRE:** F-P-G-A. Field programmable gate array. "In the field" just means that you can program it yourself, on your desk, after it's left the factory. Inside, there's a big grid. In each square there's a small lookup table, or a few, and some flip-flops. It's called a logic element. All around them are wires, with switches. So you program the tables, and you program the switches. And you can build any digital circuit you like, provided that it fits.

**PETE:** So it's the actor.

**CLAIRE:** It's the actor. It starts the day as nobody. You load a file, and it's a toaster. Load another file, and it's a radio.

**MAGGIE:** And that's what your H-D-L was for. You write the description. The tool turns it into gates, and packs those into lookup tables. Then it finds a place for each one, and runs wires between them. And if you change your mind, do it all again after lunch.

**GRAHAM:** And when you pull the plug?

**CLAIRE:** With most of them, it forgets. The setup's held in S-RAM. So there's usually a small Flash chip next to it, that whispers in its ear every morning, and tells it who it is.

**DAN:** How quick is it?

**CLAIRE:** Let's use the authors' numbers for a chip of their day. Every logic element, with its wire, takes about six hundred and thirty picoseconds. And the flip-flops take up about two hundred and seventy-five, for clock-to-Q and setup. Say we want to run at two hundred megahertz.

**MAGGIE:** Then the period's five thousand picoseconds. Take off the two seventy-five. That leaves about four thousand seven hundred. Divide by six thirty. It's seven and a half.

**CLAIRE:** So you may have seven logic elements in a row between registers. Not eight.

**MAGGIE:** You see? It's episode five. Clock-to-Q, plus logic, plus setup. It'll follow you around for the rest of your life.

**DAN:** Then why would anyone make another sort of chip?

**CLAIRE:** Because the actor's never as good a duchess as a duchess is. All that flexibility costs you. Next to a chip that's wired for one job, the authors say it's around ten times worse, in speed, and in space. The chip that's wired for just one job is called an A-SIC. An application-specific integrated circuit.

**MAGGIE:** But to make an A-SIC, you've got to pay for a set of masks. That could be a million dollars, before you've got a single chip. And if there's a mistake, you pay again. So if you need a hundred of something, you use an F-P-G-A. If you need ten million, you make your own.

**GRAHAM:** Rent the actor, or raise a duchess.

**CLAIRE:** And these days, many F-P-G-As have a few real duchesses built in. Blocks of memory, multipliers, sometimes a complete processor. You use those for the heavy work, and the lookup tables for everything in between.

**DAN:** For someone listening to this who has a project to do for a course?

**CLAIRE:** Then get a small F-P-G-A board. You can buy one for about the price of a textbook. Everything that we've talked about, from the gates to the state machine to the counter, you can have running on it in an evening.

**MAGGIE:** Two evenings. On the first one, you'll forget the reset.

*[chime]*

**DAN:** That's our evening. Three things to carry home. First: pull the cord, and the whole row opens. Depth is two to the number of address bits. A flip-flop's about twenty transistors, S-RAM's six, and D-RAM's one, with a leaky bucket. It must be refilled every time you read it, and every few milliseconds as well.

**DAN:** Second: RAM forgets, and ROM remembers. Fuses, then ultraviolet light, then Flash. All of the ones that you can erase have a gate that floats in glass, with some electrons trapped on it.

**DAN:** Third: a memory can be logic, if you store the answers. Do that many thousands of times, add flip-flops, and wires that you can switch, and you've got an F-P-G-A. It'll play any part, at about a tenth of the speed. Rent the actor, or raise a duchess.

**PETE:** Progress report. The toaster now runs on a chip that this morning was a radio. It's making toast. But it hums.

**DAN:** Next time, we leave the workshop, and learn the language that these machines speak. Goodnight, Graham.

**GRAHAM:** Goodnight, everyone. Goodnight, Susan.
