# DDCA-013 — Pipelines and Beyond

- **Topic:** Digital Design and Computer Architecture, episode 13
- **Audio:** `audio/ddca/DDCA-013.mp3`
- **Sources:** [`sources/ddca/DDCA-013.md`](../../sources/ddca/DDCA-013.md)
- **Panel:** Dan (host), Claire, Maggie, Graham, Pete

## Learning objectives
1. Explain how a pipeline raises throughput without shortening any one instruction.
2. Fix a data hazard by forwarding, and say why a load still needs a stall.
3. Explain a control hazard, a flush, and what it costs.
4. Work out a pipeline's CPI and compare the three processors.
5. Describe the next ideas: deeper pipelines, branch prediction, superscalar, out-of-order, threads, and many cores.

## Show notes
- **Five stages:** Fetch, Decode, Execute, Memory, Writeback. Registers in between. The control signals travel with their instruction.
- **Data hazard:** an instruction needs a result that isn't written yet. **Forwarding** hands it over early. A load followed at once by a user still needs a **one-cycle stall**.
- **Control hazard:** a branch isn't settled when the next instruction is fetched. Guess, and **flush** if you're wrong.

**The book's three processors, 100 billion instructions**

| | CPI | Clock | Time |
|---|---|---|---|
| Single-cycle | 1 | 925 ps | 92.5 s |
| Multicycle | 4.12 | 325 ps | 133.9 s |
| Pipelined | 1.15 | 550 ps | 63.3 s |

- **Pipelined CPI** (40% of loads stall, a quarter of branches flush, every jump flushes): 0.25 × 1.4 + 0.10 × 1 + 0.11 × 1.25 + 0.02 × 2 + 0.52 × 1 = 1.15. The gain over single-cycle is 92.5 ÷ 63.3 = 1.46, not 5.
- **Deeper isn't free (our numbers: 800 ps of logic, 50 ps overhead per stage, CPIs assumed):**

| Stages | Clock | CPI | Per instruction |
|---|---|---|---|
| 5 | 210 ps | 1.1 | 231 ps |
| 10 | 130 ps | 1.3 | 169 ps |
| 20 | 90 ps | 1.7 | 153 ps |
| 40 | 70 ps | 2.5 | 175 ps |

- **Branch predictors, a loop of 10 run over and over:** one bit of memory misses twice each time (80% right). Two bits miss once (90% right).
- **Out-of-order** machines respect true dependences (read after write). **Register renaming** removes the false ones (write after read, write after write).
- **Exceptions:** save the address in EPC and the reason in Cause, then jump to the handler.

## Script
**DAN:** Every summer our fire company does a pancake breakfast. There's a long table, and five people behind it. Plates, pancakes, butter, syrup, napkin. One year, Mrs. Kessler decided that it would be friendlier if one person took you the whole way down the table. It was friendlier. By eleven o'clock the line went out of the door, and past the pumps, and around the back of the bank.

**DAN:** Welcome to The Panel. I'm Dan. Digital Design and Computer Architecture, episode thirteen: Pipelines and Beyond. Claire.

**CLAIRE:** Good evening. Tonight we stop being friendly, and we feed more people.

**DAN:** Maggie.

**MAGGIE:** And then somebody at the end of the table needs something that somebody at the start hasn't done yet.

**DAN:** Graham.

**GRAHAM:** I'm the napkins.

**DAN:** And Pete.

**PETE:** I've been thinking about a conveyor toaster. Bread goes in at one end. It never stops. I might need a bigger kitchen.

**DAN:** Three topics tonight. First, five at once. Second, how they trip over each other. And third, everything that's been thought of since.

*[chime]*

**DAN:** The next year, we put five people back behind the table. And I timed it, since I was that sort of young man. It still took each person the same time to get down to the end. A bit longer, really, as you had to wait for the syrup. But there was a full plate coming off the end every few seconds. Claire, isn't there something odd there?

**CLAIRE:** It's the oddest part, and it's the heart of it. Nobody got their breakfast any quicker. But breakfasts came out much faster. The first is called latency, and the second's throughput. A pipeline makes the latency a bit worse, and the throughput much better.

**MAGGIE:** People write "pipelining makes each instruction faster." It doesn't. Cross it out.

**CLAIRE:** So there are five stages. Fetch the instruction. Decode it, and read the registers. Execute, which is the A-L-U. Memory, if it needs it. And write back the answer. There's a row of registers between each one and the next. On every tick, everybody moves along one place.

**DAN:** So after five ticks, all five stages are busy.

**CLAIRE:** With five different instructions. And here's something people miss. Each instruction has to carry its own orders along with it. At the decode stage, we work out, "You're a load, so you'll want to write a register, at the end." That isn't for another three ticks. So the note goes with it, from stage to stage.

**PETE:** It's pinned to its coat.

**MAGGIE:** Exactly. If you leave the note behind, then the load gets to the end, and it finds somebody else's note, and it writes to the wrong register. In real student projects, that's bug number one.

**GRAHAM:** It's how I was sent to boarding school. With a note pinned to my coat. I did arrive, but I've always wondered whose note it was.

*[chime]*

**DAN:** One year the fellow doing syrup looked down, and the plate in front of him had no pancake. The pancakes had fallen behind. He stood there, with the bottle tipped, and he had a decision to make. He's still talked about. Claire, what are the choices?

**CLAIRE:** That's called a hazard. The most common sort is when one instruction needs an answer that the one ahead of it is still working on. Say the first adds two numbers and puts the answer into register one. And the very next one wants to use register one.

**DAN:** And it's not there yet.

**CLAIRE:** It won't be written back for two more ticks. If the second one just reads register one, it gets the old value. There's no alarm. It's simply wrong.

**DAN:** So you wait?

**CLAIRE:** You could wait. That's called a stall. But look at it closely. The answer does exist. The A-L-U finished it on the last tick. It's sitting in one of those registers between the stages. It just hasn't been put away.

**PETE:** So lean over and take it!

**CLAIRE:** You lean over and take it. That's called forwarding. You put a mux in front of the A-L-U, and a bit of logic that asks, "Is the register that I want the same as the one that they're about to write?" If it is, take it directly from them.

**MAGGIE:** With one small catch. Register zero is always zero. If somebody "writes" to register zero, don't forward that. Nobody remembers until it bites.

**DAN:** And does that fix everything?

**MAGGIE:** Nearly. There's one that it can't fix. A load. It doesn't have its answer after the A-L-U stage, because all it's got then is an address. It's still got to go out to memory. So if the very next instruction needs it, there's nothing to lean over and take.

**CLAIRE:** So for that one you have to stop for one tick. You hold the first two stages where they are, and you send an empty plate down the line. It's called a bubble. Then you can forward.

**MAGGIE:** And a clever compiler will look at that gap, and find something else useful to put in it. Some other instruction that doesn't care.

**DAN:** And the second kind of trip?

**CLAIRE:** Branches. You've fetched a branch. On the next tick, you've got to fetch something. But what? You don't know yet whether you're turning.

**DAN:** So you guess.

**CLAIRE:** You guess. The simplest guess is "we're not turning," so you just keep going. If you're right, it cost you nothing. If you're wrong, you've got an instruction in the pipe that should never have been there. So you flush it. You turn it into an empty plate.

**MAGGIE:** And the sooner you find out, the fewer you throw away. So in this design, they put a little comparator right back in the decode stage. Then a wrong guess only costs one.

**DAN:** Then let's have the score. I remember ninety-two and a half seconds, and a hundred and thirty-four.

**CLAIRE:** So. The C-P-I would be one, if nothing ever tripped. The authors say that about forty percent of loads are followed right away by something that needs them. So they cost an extra tick. A quarter of the branches are guessed wrong, and all of the jumps throw one away. When you add all of that up, it's one point one five.

**MAGGIE:** And the clock's five hundred and fifty picoseconds.

**DAN:** Only five fifty? I'd have thought a fifth of nine twenty-five.

**MAGGIE:** So would everybody. But the stages aren't equal. And every one of them pays the entry fee. And that little comparator, that they moved to be helpful? It's now made the decode stage the slowest of them all.

**GRAHAM:** So a kindness to the branches is paid for by everybody.

**CLAIRE:** The authors point that out, too. They wonder whether it was a good idea. It's one of my favorite paragraphs, because it's what engineering's like. So a hundred billion instructions takes sixty-three seconds. That's about one and a half times faster than the simple machine.

**MAGGIE:** Not five times. One and a half. With five stages. When someone says "it's got five stages, so it's five times faster," ask them about the entry fee.

*[chime]*

**DAN:** The breakfast got famous. People came from two counties. So there was a committee. Somebody wanted ten people behind the table. Somebody wanted two tables. And somebody wanted to look down the line, and find the people who only wanted coffee, and let them go ahead. Claire. I believe they were all right.

**CLAIRE:** They've each invented something. Let's take them in turn. Ten people behind the table's called a deep pipeline. Chop the work finer, and the clock goes faster. Ten to twenty stages is common.

**MAGGIE:** I made up some numbers for that. Say the work takes eight hundred picoseconds, and the entry fee's fifty. With five stages, it's two hundred and ten. With twenty, it's ninety. So four times as many people, and the clock's only two and a third times faster.

**CLAIRE:** And when you guess a branch wrong, you've got a lot more plates to throw away.

**MAGGIE:** So the C-P-I goes up. In my example, twenty stages is best. And if you go to forty, it gets slower again. There's a sweet spot, and it isn't "more."

**DAN:** So guessing gets to be important.

**CLAIRE:** Very. So we guess better. At the bottom of a loop, you nearly always go round again. So guess that backward branches are taken. That's called static prediction. Better still, keep a little table of what each branch did last time.

**MAGGIE:** Say it's a loop that goes round ten times. If you only remember the last time, you get it wrong at the end, when it stops. And you're wrong again at the start of the next loop, since you remember it stopping. Two mistakes in ten.

**CLAIRE:** So you use two bits. It's a small state machine, with four states. Strongly yes, weakly yes, weakly no, and strongly no. It takes two surprises in a row to change its mind. So now there's only one mistake in ten.

**PETE:** It's got a grudge. A small one.

**CLAIRE:** And then two tables. That's superscalar. You fetch two instructions at a time, or more, and run them side by side. So the C-P-I can be *less* than one. People flip it over then, and they talk about instructions per cycle.

**MAGGIE:** When they don't depend on each other. If the second one needs the first one's answer, then it's back to one table, and somebody standing about.

**DAN:** Which brings us to the coffee people.

**CLAIRE:** Out-of-order. The processor looks ahead at a whole crowd of instructions, and it asks, "Which of you have got everything you need?" Those can go. Then at the end, it puts everything back into the proper order, so no one can tell.

**DAN:** And that's safe?

**CLAIRE:** If you're careful about who depends on whom. If I need your answer, I've got to wait. That's real. But sometimes two instructions only clash because they happen to use the same register. They've got nothing to do with one another.

**GRAHAM:** Two men called Smith, and one coat hook.

**CLAIRE:** So you give them different hooks. It's called register renaming. The chip has many more registers inside than it admits to. So the second Smith gets a hook of his own, and nobody has to wait.

**MAGGIE:** And that's the end of the easy money. Because real programs just don't have that many independent things to do at once. You could build a table for eight, and mostly you'd be serving two.

**DAN:** So then what?

**CLAIRE:** Then you stop trying to speed up one line, and you have several. One idea is to do the same thing to a lot of numbers at once. That's called SIMD. Another's threads. If one program's stuck waiting for memory, you switch to another. And then you put in more whole processors. Many cores.

**MAGGIE:** Which only helps if there's work for them. The authors said that when they wrote this, most people's programs kept two or three threads busy. So a computer with a hundred cores would be mostly a very expensive way of waiting.

**CLAIRE:** So some designs mix them. A few big, quick cores for the hard things. Lots of little ones that sip power. And some special ones, that only do graphics.

**DAN:** And if something goes badly wrong? Someone drops the syrup?

**CLAIRE:** That's an exception. An instruction nobody's heard of, or a sum that overflows. The processor writes down where it was, and why. Then it jumps to a special piece of the operating system, that knows what to do. It might tidy up, and come back. It might not.

**GRAHAM:** Where was I, and why did I stop? I ask myself that at the top of the stairs.

*[chime]*

**DAN:** That's our evening. Three things to carry home. First: a pipeline doesn't get you your breakfast sooner. It gets more breakfasts out. Fetch, decode, execute, memory, write back, and every instruction has its orders pinned to its coat.

**DAN:** Second: when you need an answer that isn't put away yet, lean over and take it. That's forwarding. A load still costs you one empty plate. For a branch, make a guess, and throw away what you shouldn't have fetched. The whole thing came out about one and a half times faster. Not five.

**DAN:** Third: more stages, better guesses, two tables, and let the coffee people go ahead. Each of them helps, and each one helps less than the last. So then you open another line.

**PETE:** Progress report. The conveyor toaster works. It's got forty slices in flight. I only wanted two.

**DAN:** Next time, the reason that all these quick machines spend so much of their lives waiting. Memory. Goodnight, Graham.

**GRAHAM:** Napkin, Dan?
