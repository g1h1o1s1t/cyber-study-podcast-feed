# DDCA-012 — One Cycle or Many

- **Topic:** Digital Design and Computer Architecture, episode 12
- **Audio:** `audio/ddca/DDCA-012.mp3`
- **Sources:** [`sources/ddca/DDCA-012.md`](../../sources/ddca/DDCA-012.md)
- **Panel:** Dan (host), Claire, Maggie, Graham, Pete

## Learning objectives
1. Split a processor into state, datapath, and control.
2. Walk a load word through the single-cycle datapath, and add up its delay.
3. Explain what the multicycle design shares, and what it has to add.
4. Work out an average CPI from an instruction mix.
5. Show why the book's multicycle machine comes out slower than its single-cycle one.

## Show notes
- **State** (what the machine must remember): program counter, 32 registers, memory. Start by drawing those, then add the logic between them.
- **Time = instructions × CPI × clock period.**

**Single-cycle load, with the book's delays (Table 7.6), in ps**

| Step | Delay |
|---|---|
| Program counter clock-to-Q | 30 |
| Fetch the instruction (memory read) | 250 |
| Read the register | 150 |
| ALU adds base and offset | 200 |
| Read the data (memory read) | 250 |
| Mux picks the result | 25 |
| Register file setup | 20 |
| **Total** | **925** |

**Multicycle:** clock = 30 + 25 + 250 + 20 = **325 ps** (one memory read, plus overhead).

| Instruction | Share (book's mix) | Cycles | Share × cycles |
|---|---|---|---|
| Loads | 25% | 5 | 1.25 |
| Stores | 10% | 4 | 0.40 |
| Branches | 11% | 3 | 0.33 |
| Jumps | 2% | 3 | 0.06 |
| R-type | 52% | 4 | 2.08 |
| **Average CPI** | | | **4.12** |

- **100 billion instructions:** single-cycle 92.5 s; multicycle 4.12 × 325 ps = 1,339 ps each, so 133.9 s.
- **Ours:** to tie, the multicycle CPI would have to be 925 ÷ 325 = 2.85. Its quickest instruction takes 3 cycles, or 975 ps. With these delays, it can't win on any program.
- **What multicycle saves:** two adders and a second memory. **What it adds:** five holding registers, bigger muxes, and a state machine for control.

## Script
**DAN:** There's a small ferry that crosses the river where my sister lives. It takes four cars. The fellow who runs it used to leave every ten minutes, whether he was full or not, because ten minutes is what it takes when there's a truck aboard. I asked him what he did when it was only a bicycle. "Same thing," he said. "I wait for the truck that isn't there."

**DAN:** Welcome to The Panel. I'm Dan. Digital Design and Computer Architecture, episode twelve: One Cycle or Many. Claire.

**CLAIRE:** Good evening. Tonight we build a processor. We've got all of the parts now. And then we build the same one again, in a cleverer way, and we find out something a little embarrassing.

**DAN:** Maggie.

**MAGGIE:** I love this one. It's the chapter where the clever idea loses.

**DAN:** Graham.

**GRAHAM:** I've waited eleven episodes for that sentence.

**DAN:** And Pete.

**PETE:** If we're building a processor, I've got a spare slot. Next to the bread.

**DAN:** Three topics. First, what you draw before you draw anything else. Second, a machine that does everything in one tick. And third, a machine that takes its time, and what that costs.

*[chime]*

**DAN:** I knew a set designer in summer stock. Before he drew one wall, he'd go to the empty stage and put down chairs. Just chairs. Wherever somebody in the play would have to stop and think. "Once you know where they're sitting," he said, "the walls draw themselves." Claire, where are the chairs?

**CLAIRE:** The chairs are the state. It's everything the machine's got to remember from one tick to the next. And for our MIPS, it's a short list. The program counter, which says where you are. The thirty-two registers. And the memory.

**DAN:** Nothing else?

**CLAIRE:** Nothing else that the programmer can see. So you draw those first, with space between them. And everything that goes in the space is combinational logic, that's working out what the chairs should hold next.

**MAGGIE:** That's straight from episode four. Next-state logic, state register, output logic. A processor's a finite state machine that got out of hand.

**CLAIRE:** The part that carries the numbers is called the datapath. Thirty-two wires wide, with the registers, and the A-L-U, and the muxes. And the part that says which way the muxes point is called the control.

**PETE:** Signalmen!

**CLAIRE:** A whole yard full of signalmen. And the control unit is the person who telephones them. It looks at six bits of the instruction, the opcode, and it says, "It's a load, everyone. You go left, you go right, and you, get ready to write."

**DAN:** And how do you decide how good a machine is, once you've built it?

**MAGGIE:** One sum. How many instructions, times how many ticks each one takes, times how long a tick is. That's the running time. Anyone who gives you just one of those three numbers is selling something.

**CLAIRE:** The middle one's called C-P-I. Cycles per instruction.

**DAN:** So if somebody says to me, "Mine has a faster clock"...

**MAGGIE:** You say, "That's nice. And how many ticks?"

*[chime]*

**DAN:** My grandfather made soup on Sundays, and nobody was allowed to touch a spoon until the last person had been served. We were eleven. If you were the first, you sat and looked at it. He thought that was manners. I thought that it was cold soup. Claire. The machine that does it all in one tick.

**CLAIRE:** It's called the single-cycle processor. One instruction goes in at the start of the tick, and it's completely finished at the end. C-P-I is one. Exactly one, always. It's the simplest thing you can build. Let's take one instruction through it, and I'd like it to be a load, because a load goes everywhere.

**DAN:** Remind us what a load does.

**CLAIRE:** It says, "take the address in this register, add a small offset, go to memory there, and bring back what you find." So. The clock ticks. The program counter comes out with the address of the instruction. We go to the instruction memory, and read it.

**MAGGIE:** Thirty picoseconds for the counter to speak up, and two hundred and fifty for the memory. These are the book's numbers.

**CLAIRE:** Now we've got the instruction. One piece of it says which register has the base address. So we read the register file.

**MAGGIE:** A hundred and fifty. We're at four hundred and thirty.

**CLAIRE:** At the same time, the sixteen-bit offset's been stretched to thirty-two bits. The A-L-U adds the two together.

**MAGGIE:** Two hundred. Six hundred and thirty.

**CLAIRE:** And that's an address. Go to the data memory, and read what's there.

**MAGGIE:** Another two hundred and fifty. Eight hundred and eighty.

**CLAIRE:** Now a mux picks that, instead of the A-L-U's answer. And it's got to be sitting at the register file, before the next tick.

**MAGGIE:** Twenty-five for the mux, and twenty for the setup. Nine hundred and twenty-five picoseconds. You see? Clock-to-Q, plus logic, plus setup.

**GRAHAM:** It has followed me home, as promised.

**DAN:** And what about an add? It doesn't go to the data memory.

**CLAIRE:** No. An add could be finished two hundred and fifty picoseconds sooner. But there's only one clock, and it can't have different ticks for different instructions. So the tick has to be long enough for the slowest one. And the add sits there with its soup.

**PETE:** So the bicycle's waiting for the truck.

**MAGGIE:** Every time. And there's a second thing. If it all happens in one tick, you can't use any part twice. So you need an adder for the next program counter, and another adder for the branch address, and the A-L-U. And one memory for instructions, and another one for data, because you've got to read both in the same tick.

**DAN:** That's a lot of hardware sitting about.

**CLAIRE:** It is. Now, adding a new instruction to it's rather pleasant. You ask, "Do the wires I've got already go where I need?" For add-immediate, they do. You only need a new line in the control table. For a jump, they don't, so you put in one more mux and tell it when to turn.

**MAGGIE:** That's how it always goes. First you try to do it with a phone call to the signalmen. Then, if you must, you lay some track.

*[chime]*

**DAN:** So one day, the man with the ferry got himself a notebook. He wrote down how long it really took him. Bicycles, two minutes. Cars, five. The truck, ten. And he said, "I'll leave when I'm done." I saw him that autumn, and I asked him how it was going. He said, "I'm a great deal more reasonable. And I'm getting fewer people across." Claire. I didn't understand it either.

**CLAIRE:** You will. This is the multicycle processor. Instead of one long tick, you use several short ones. Each step gets its own tick. Fetch it. Read the registers. Do the sum. Go to memory. Write it back. And if an instruction doesn't need a step, it doesn't take it.

**DAN:** That's the notebook.

**CLAIRE:** So a load takes five ticks. A store's four. An add is four. And a branch or a jump's just three.

**MAGGIE:** And since the steps are at different times, you can use the same part twice. One memory. In the first tick, you read the instruction out of it. In the fourth, you read the data. And one A-L-U. It works out the next program counter while nobody else needs it, and then the branch address, and then the real sum.

**DAN:** So two adders are gone, and a memory.

**CLAIRE:** But now you've got to remember things between the ticks. What was the instruction? What did the registers say? What did the A-L-U get? So there are five extra registers, tucked in between, that the programmer never sees.

**PETE:** Paper plates.

**CLAIRE:** Paper plates, yes. And the control's harder. It used to be a table. "It's a load, so everybody do this." Now it's, "It's a load, and it's step three, so everybody do that." So it's a state machine.

**MAGGIE:** Circles and arrows. Fetch, decode, and then it splits. Loads go down this road, branches go down that one. And at the end, they all come back to fetch.

**DAN:** It sounds much better.

**MAGGIE:** Doesn't it? Everyone thinks so. Now let's do the sum. What's the clock?

**CLAIRE:** The slowest step is a trip to memory. That's thirty for the clock-to-Q, twenty-five for a mux, two hundred and fifty for the memory, and twenty for setup. Three hundred and twenty-five picoseconds.

**DAN:** So that's nearly three times faster than nine hundred and twenty-five.

**MAGGIE:** It is. How many ticks?

**CLAIRE:** It depends on the mix. The authors use a well-known set of test programs. About a quarter of the instructions are loads, and those take five. Ten percent are stores, at four. Eleven percent are branches, and two percent are jumps, and those are three. And the rest, fifty-two percent, are things like add. Four each.

**MAGGIE:** You multiply each one by its share, and add them up. It comes to four point one two ticks for each instruction, on average.

**DAN:** So four point one two, times three twenty-five.

**MAGGIE:** One thousand three hundred and thirty-nine picoseconds. For an average instruction. And the simple machine, the one with the cold soup?

**DAN:** Nine hundred and twenty-five. For every one.

**GRAHAM:** So the stupid one wins.

**MAGGIE:** By a lot! For a hundred billion instructions, the simple machine takes ninety-two and a half seconds. The clever one takes almost a hundred and thirty-four.

**PETE:** I feel seen.

**DAN:** But how? It only does what it needs to.

**CLAIRE:** There are two reasons. The first is that the steps aren't equal. Memory takes two hundred and fifty, but reading the registers takes only a hundred and fifty. Every step gets a tick that's long enough for the memory. So all of the quick steps waste some time.

**MAGGIE:** It's the bicycle and the truck again. You've only moved the problem. It used to be between the instructions, and now it's between the steps.

**CLAIRE:** And the second reason is that you pay the entry fee every time. Clock-to-Q, and setup. Fifty picoseconds. The simple machine pays it once for each instruction. This one pays four or five times.

**MAGGIE:** I did one more sum. To break even, it'd need to average two point eight five ticks for each instruction. And what's the shortest instruction it's got?

**DAN:** Three ticks.

**MAGGIE:** Three. So with these numbers, there isn't a program in the world that it wins on. Not even one that's nothing but jumps.

**GRAHAM:** I'd like that framed.

**DAN:** Then why would anyone build it?

**CLAIRE:** Because it's cheap. It's got fewer adders, and one memory. When hardware was very expensive, that mattered more than anything. And if you've got instructions of wildly different sizes, like the old house in the hills, it lets each of them take the time that it needs. In the early days a lot of machines were built that way.

**MAGGIE:** And you need the idea. Chop the work into steps, and put registers in between. It's just that he's done the chopping, and hasn't collected the prize yet. Look at it. While the load's off at memory, what's the A-L-U doing?

**DAN:** Nothing.

**MAGGIE:** And the register file?

**DAN:** Nothing.

**CLAIRE:** So what if the next instruction got on, while this one was only halfway across?

**DAN:** A second ferry.

**CLAIRE:** Five of them. Next time.

*[chime]*

**DAN:** That's our evening. Three things to carry home. First: draw the chairs. A processor's the program counter, the registers, and the memory, and some logic in between that decides what happens next. The datapath carries the numbers, and the control telephones the signalmen.

**DAN:** Second: the single-cycle machine does one instruction in every tick, and the tick has to fit the slowest one. That's the load. Counter, memory, registers, A-L-U, memory, mux, and setup. Nine hundred and twenty-five picoseconds, and everyone waits for the truck.

**DAN:** Third: the multicycle machine takes short ticks, and only as many as it needs. It saves you hardware. But the steps aren't equal, and it pays the entry fee every time, so the average instruction's slower. Always do the whole sum. Instructions, times ticks, times how long a tick is.

**PETE:** Progress report. The toaster now has a processor. It can do anything. It's decided to do it one slice at a time.

**DAN:** Next time, five ferries at once, and what happens when they bump. Goodnight, Graham.

**GRAHAM:** Goodnight. I shall be waiting for the truck.
