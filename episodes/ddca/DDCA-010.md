# DDCA-010 — Architecture, Two Ways

- **Topic:** Digital Design and Computer Architecture, episode 10
- **Audio:** `audio/ddca/DDCA-010.mp3`
- **Sources:** [`sources/ddca/DDCA-010.md`](../../sources/ddca/DDCA-010.md)
- **Panel:** Dan (host), Claire, Maggie, Graham, Pete

## Learning objectives
1. Tell architecture from microarchitecture.
2. Read simple MIPS: arithmetic, loads and stores, branches, and jumps.
3. Build a 32-bit constant with lui and ori, and say why addi would be wrong.
4. Turn an if and a loop into branches that test the opposite condition.
5. Explain what a function call saves on the stack, and why.
6. Contrast MIPS with x86.

## Show notes
- **Architecture** = what the programmer sees (instructions and registers). **Microarchitecture** = how the hardware does it.
- **Four principles** (Patterson and Hennessy's, repeated in this book): simplicity favors regularity; make the common case fast; smaller is faster; good design demands good compromises.
- **Formats, all 32 bits:** R-type (three registers), I-type (two registers and a 16-bit immediate), J-type (a 26-bit address).
- **Memory is byte-addressed.** Words are 4 bytes apart. Element i is at base + 4 × i. Base 1000, element 7: 1028.

| Goal | Code | Result |
|---|---|---|
| Load 0x00C0FFEE | `lui $t0, 0x00C0` then `ori $t0, $t0, 0xFFEE` | 0x00C0FFEE ✓ |
| The same with addi | `lui`, then `addi` with 0xFFEE | 0xFFEE is sign-extended to −18, so 0x00BFFFEE ✗ |

- **if (a == b) { x }** becomes "branch if **not** equal, past x."
- **Loop:** test the condition for leaving, do the body, jump back.
- **Calls:** `jal` puts the return address in `$ra`; `jr $ra` goes home. Arguments in `$a0–$a3`, results in `$v0–$v1`.
- **Preserved:** `$s0–$s7`, `$sp`, `$ra`. **Not preserved:** `$t0–$t9`, `$a0–$a3`, `$v0–$v1`.
- **A function that calls another must save its own `$ra` on the stack.**

| | MIPS | x86 (32-bit) |
|---|---|---|
| Registers | 32 | 8 |
| Instruction length | always 4 bytes | 1 to 15 bytes |
| Arithmetic on memory | no, load first | yes, one operand may be in memory |
| Operands | two sources and a destination | one operand is both a source and the destination |
| Conditions | compare registers in the branch | condition flags, set by earlier instructions |

## Script
**DAN:** My father sold pianos. He used to say there were two kinds of customers. One would sit down and play. The other would lift the lid, and look in at the hammers. "They're buying two different things," he said, "and I've only got the one piano." I asked him which kind he liked better. He said, "The first kind buys. The second kind keeps me honest."

**DAN:** Welcome to The Panel. I'm Dan. Digital Design and Computer Architecture, episode ten. Architecture, Two Ways. Claire, which are we tonight?

**CLAIRE:** Tonight we sit and play. We've had nine episodes with our heads under the lid. Now we look at the keys.

**DAN:** Maggie.

**MAGGIE:** People mix up those two all the time, so I'm glad about your father.

**DAN:** Graham.

**GRAHAM:** I'm told we're learning a language with thirty-two registers and no word for "please."

**DAN:** And Pete.

**PETE:** The toaster has a chip in it now, and I'd like to talk to it. So far it's all been one way. It hums, and I listen.

**DAN:** Three topics tonight. First, the words of the language. Second, how you make decisions, and how you call for help. And third, a rival language, which grew up in a very different home.

*[chime]*

**DAN:** We had a cook on the boat one summer who spoke about forty words of English. He could run a kitchen with them. "Take. Put. Hot. Again." I've known men with forty thousand words who couldn't get a sandwich made. Claire, how many words has a processor got?

**CLAIRE:** The one in this book is called MIPS, and you can go a long way with about twenty. The list of words, and the places you can keep things, that's the architecture. It's a promise to the programmer. How it's built inside is the microarchitecture. You could have two chips that are utterly different inside, and if they keep the same promise, the same program runs on both.

**MAGGIE:** Piano keys, and piano hammers. Tonight is keys. Next time but one is hammers.

**CLAIRE:** So here's the shape of it. There are thirty-two registers. Those are the processor's own pockets. Each one holds thirty-two bits. And an instruction says, "add this pocket to that pocket, and put the answer in this other pocket." Two sources, one destination. Always.

**GRAHAM:** Always?

**CLAIRE:** Nearly. And that's deliberate. The first of the design principles that the book borrows from Patterson and Hennessy is that simplicity favors regularity. If every instruction has the same shape, the hardware that reads it is small, and it's quick.

**MAGGIE:** And why thirty-two registers, and not a thousand? Because smaller's faster. We said that last time about memories. The register file is a memory, with three ports. Make it huge, and it's slow.

**DAN:** And what if thirty-two aren't enough?

**CLAIRE:** Then you use the main memory. But MIPS doesn't do sums in memory. You load a word into a pocket, do the sum, and store it back. Load, work, store.

**PETE:** So it's cooking at my mother's house. Nothing gets chopped in the fridge.

**MAGGIE:** Now, here's the first bad day. Memory's numbered in bytes. A word's four bytes. So the next word isn't one further along. It's four further along.

**CLAIRE:** Say you've got a list that starts at address one thousand. The first item's item zero. Where's item seven?

**GRAHAM:** One thousand and seven.

**MAGGIE:** Thank you, Graham. That's what everybody writes. Seven times four is twenty-eight. It's at one thousand and twenty-eight. One thousand and seven is a place in the middle of somebody else's number, and MIPS will refuse to load a word from there at all.

**GRAHAM:** I do like to be useful.

**DAN:** And how's all this written down? In bits?

**CLAIRE:** Every instruction's exactly thirty-two bits. There are three layouts. R-type has three registers in it. I-type has two registers, and a sixteen-bit number built in, that's called an immediate. And J-type is for jumping, with a big twenty-six-bit address. Three forms, not one, because good design demands good compromises. But not thirty forms, either.

**MAGGIE:** And that sixteen-bit number gives us the nicest small puzzle in the chapter. How do you put a thirty-two-bit number into a register, when the instruction's only thirty-two bits long, and it needs some of them to say what it's doing?

**PETE:** You fold it.

**CLAIRE:** You do it in two trips. The first instruction is called "load upper immediate." It fills in the top half, and puts zeros in the bottom. The second one fills in the bottom half. And for that, you use an OR, not an add.

**DAN:** Why does that matter? The bottom's all zeros. Adding would do as well.

**MAGGIE:** It would, if add were honest about it. But the add treats its sixteen bits as a signed number. So if the top bit of the sixteen's a one, it's negative. Let's do one. We want the hex number zero-zero-C-zero, F-F-E-E.

**PETE:** Coffee!

**MAGGIE:** Yes. "Coffee." I thought you'd like it. Load upper puts in the top, zero-zero-C-zero. Now OR in F-F-E-E, and you've got coffee. But if you add F-F-E-E instead, the machine reads it as minus eighteen. So you've taken eighteen away from the top half, and it borrows. Now you've got zero-zero-B-F, F-F-E-E.

**PETE:** That's not coffee. That's decaf.

**CLAIRE:** So the OR fills its spare bits with zeros, and the add fills them with copies of the sign. That's from episode two of the numbers, sign extension. Two instructions that look like twins, and one line in the manual between them.

*[chime]*

**DAN:** There was a sign on the road to my uncle's place: "If the bridge is out, turn left." And I remember him explaining to me that the sign was no use to anyone whose bridge was fine. "Most days," he said, "you just keep going. The sign's for the other day." Claire, how does a machine take a turn?

**CLAIRE:** With a branch. It's an instruction that says, "If these two registers are equal, go over there. Otherwise, carry on to the next line." And there's a second one for when they're not equal.

**MAGGIE:** And here's the trick that your uncle knew. When we write, "if the bread's in, turn on the heater," the machine says it backwards. It says, "if the bread is *not* in, skip the next bit."

**CLAIRE:** You test the opposite. Because the thing you want to do comes right after, on the next line. The branch is only for jumping over it.

**GRAHAM:** So it's a language in which one states one's intentions by describing the exit.

**MAGGIE:** Most of my friends are like that at parties.

**CLAIRE:** And a loop's the same thing, plus a jump. At the top you ask, "Are we finished?" If we are, branch out of there. If not, do the work, and then jump back up to the top and ask again. So "while there's still toast to make" turns into "if there's no toast to make, leave."

**DAN:** And that covers it? Every kind of decision?

**CLAIRE:** With one more helper. It's called "set on less than." It compares two numbers, and it puts a one in a register if the first is smaller, and a zero if it's not. Then you branch on that. So less than, greater than, all of those can be made out of set-on-less-than, and equal, and not equal.

**DAN:** And what if I've got a job that I need doing in several places?

**CLAIRE:** That's a function. You go off, do the job, and then come back to where you were. And the whole problem is in the last part.

**PETE:** Coming back's the hard part. That's true of vacations too.

**CLAIRE:** MIPS has "jump and link." It jumps to the function, and it leaves the return address in a particular pocket, called R-A. When the function's done, it says, "jump to whatever's in R-A."

**MAGGIE:** And now somebody writes a function that calls another function. Off we go. Main calls "make toast," and R-A says how to get back to main. Then "make toast" calls "beep." What's in R-A now?

**DAN:** How to get back to "make toast."

**MAGGIE:** Right. And what happened to the way back to main?

**DAN:** Ah. It's been written over.

**MAGGIE:** So beep finishes, and goes home to "make toast." That's fine. Then "make toast" finishes, and looks in R-A, and it says, "go back to make toast, just after the beep." So it does. And it finishes, and looks in R-A...

**GRAHAM:** And it's there still.

**MAGGIE:** Forever. It's not even a crash. It just goes round and round, finishing.

**CLAIRE:** So a function that's going to call someone else has to put its own return address somewhere safe first. That's the stack. It's a piece of memory, and you use it like a pile of plates. Put things on top when you arrive, and take them off again before you leave. There's a register that points to the top of the pile, and on MIPS the pile grows downward, to lower addresses.

**PETE:** A stack of plates that hangs from the ceiling. So that's not a kitchen, it's a magic act.

**DAN:** And what about the other pockets? If I call a function, does it go through mine?

**CLAIRE:** There's an agreement. Some registers begin with S, for "saved." If a function wants to use those, it's got to put back what it found. Others start with T, for "temporary." Anybody can use those. So if you've got something precious in a T register, and you call someone, that's your problem. Save it first.

**MAGGIE:** Nothing in the hardware checks. It's good manners. If one function's rude, some other function breaks, a long way off, a week later.

**GRAHAM:** I grew up in a house like that. One simply didn't go into the S registers.

**DAN:** Who writes all this? Does anybody still sit there and do it by hand?

**CLAIRE:** Not very often. You write C, and a compiler turns it into assembly. The assembler turns that into ones and zeros. A linker joins all the pieces together and settles where everything goes. And then the loader puts it into memory, and jumps to the start. But when something goes badly wrong, this is what you'll see when you lift the floorboards. So it's worth being able to read it.

*[chime]*

**DAN:** I once stayed in a house in the hills that had been added to by five generations. You went through a bedroom to get to the kitchen. There was a door that opened on a wall. And the woman who lived there said, "It makes no sense, but nobody ever had to move out." Claire. You promised us a rival.

**CLAIRE:** That house is called x86. It's the language of most of the desktop computers and laptops from the last forty years. And the best thing about it is exactly what she said. Nobody ever had to move out. The programs from the old days still ran on the next one.

**MAGGIE:** It started in the late nineteen seventies with sixteen bits. Then it grew to thirty-two, and then sixty-four. And at each stage, they kept what was there, and they built on.

**DAN:** So how's it different, if you're the one sitting at the keys?

**CLAIRE:** Start with the pockets. The thirty-two-bit version has eight, where MIPS has thirty-two. And they've got their own names, and some of them have special jobs, that go back to the seventies.

**MAGGIE:** Then the shape. In MIPS, you say, "A equals B plus C." On x86, you say, "add C into B." There are only two operands, and one of them gets overwritten with the answer. So if you wanted to keep B, you copy it first.

**CLAIRE:** But x86 can do something that MIPS can't. One of those operands can be out in memory. So "add this pocket to that word in memory" is a single instruction. With MIPS you'd need three. Load it, add, and store it.

**PETE:** So on x86, you can chop in the fridge.

**CLAIRE:** You can chop in the fridge.

**DAN:** That seems like it'd be better.

**MAGGIE:** Less typing. But whoever's building the kitchen has to put a light and a chopping board in the fridge. The work doesn't go away, it goes under the lid.

**CLAIRE:** Then there's the length. Every MIPS instruction's four bytes. On x86, they can be anywhere from one byte to fifteen. Short ones for common things, which saves memory. But think about the hardware. If you want to fetch four instructions at a time on MIPS, you know where they all start. On x86, you don't know where the second one starts until you've read some of the first.

**GRAHAM:** Like reading a letter from my aunt. There's no knowing where one sentence stops until you've been all the way through.

**CLAIRE:** And one more. Branches. MIPS compares two registers right there in the branch. x86 does it in two steps. First you do a compare, and it sets some little flags on the side. Zero, negative, carry, overflow. Then the branch looks at the flags.

**MAGGIE:** Which are the same four flags from the A-L-U, in episode eight. So that wasn't wasted.

**DAN:** Then who won?

**CLAIRE:** Well, that's the good part. Inside, modern x86 chips take those lumpy instructions, and they chop them up into small, simple, regular ones. They're called micro-operations. They look rather like MIPS.

**DAN:** So they lifted the lid on the old house...

**CLAIRE:** And there was a new house inside. With the old front door still on it.

**MAGGIE:** So watch out for people who tell you that the simple sort beat the complicated sort, or the other way round. The simple sort won under the lid. The complicated one kept the customers. They were judged at different contests.

**GRAHAM:** Your father had only the one piano, Dan. These people have put a second one inside it.

*[chime]*

**DAN:** That's our evening. Three things to carry home. First: the architecture is the keys, and the microarchitecture's the hammers. In MIPS, thirty-two pockets, every instruction four bytes, and you load, work, and store. Words are four bytes apart, so item seven is twenty-eight along. And to build a big number, load the top half, then OR in the bottom. Don't add. That's decaf.

**DAN:** Second: branches describe the exit. Test the opposite, and jump over what you don't want. When you call a function, the way home goes in R-A, and if you're going to call somebody else, put yours on the stack first. S registers you give back as you found them. T registers are anybody's.

**DAN:** Third: x86 has fewer pockets, instructions of every length, and it can work directly on memory. It kept every old promise it ever made. And inside, it turns it all into something simple.

**PETE:** Progress report. I can speak to the toaster in its own language now. I said, "Load bread." It said, "Bread is not aligned."

**DAN:** Next time, a more comfortable language, with sharper knives in it. It's called C. Goodnight, Graham.

**GRAHAM:** If not staying, branch to the door. Goodnight.
