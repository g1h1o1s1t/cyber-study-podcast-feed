# DDCA-004 — Circuits That Remember

- **Topic:** Digital Design and Computer Architecture, episode 4
- **Audio:** `audio/ddca/DDCA-004.mp3`
- **Sources:** [`sources/ddca/DDCA-004.md`](../../sources/ddca/DDCA-004.md)
- **Panel:** Dan (host), Claire, Maggie, Graham, Pete

## Learning objectives
1. Trace the SR latch, the D latch, and the D flip-flop, and say what each one fixes.
2. Add enable and reset, and tell synchronous reset from asynchronous reset.
3. State the rules for a synchronous sequential circuit and the trouble they prevent.
4. Design a finite state machine in steps, and choose a state encoding.
5. Compare Moore and Mealy machines, and factor a large machine into small ones.

## Show notes
- **Bistable:** two inverters in a loop hold one bit but have no input. (There's a third, balanced state: see episode 5.)
- **SR latch:** S = 1 sets Q to 1. R = 1 resets Q to 0. Both 0: remembers. Both 1: Q and Q′ are both 0, which makes no sense; avoid it.
- **D latch:** separates *what* (D) from *when* (CLK). Transparent while CLK = 1, opaque while CLK = 0. Level-sensitive.
- **D flip-flop:** copies D to Q on the rising edge of the clock, and remembers at all other times. Two D latches on opposite clocks.
- **Transistors:** 46 for a flip-flop from plain gates; about 20 with transmission gates.
- **Register:** N flip-flops sharing a clock. **Enable:** load only when EN = 1 (a mux recycles Q; avoid gating the clock). **Reset:** synchronous = at the next edge; asynchronous = right away.
- **Astable:** three inverters in a loop oscillate. With 1 ns each, the period is 6 ns. **Race:** the result depends on which path is faster.
- **Synchronous sequential circuit:** (1) every element is a register or a combinational circuit; (2) at least one is a register; (3) all registers get the same clock; (4) every cyclic path contains at least one register.
- **FSM design steps:** inputs and outputs → state diagram → state table → choose encodings → next-state and output equations → schematic.

**Toaster FSM (Moore).** Input: L (lever pressed), T (timer done). Output: heat, pop.

| State | Heat | Pop | Next state |
|---|---|---|---|
| Idle | 0 | 0 | Toasting if L, else Idle |
| Toasting | 1 | 0 | Popping if T, else Toasting |
| Popping | 0 | 1 | Idle |

- **Encoding:** binary needs log₂ K bits, rounded up (3 states: 2 bits). One-hot needs K bits (3 states: 3 bits) but often simpler logic.
- **Moore:** outputs depend on state only; labels in the circles. **Mealy:** outputs depend on state and inputs; labels on the arcs. Mealy often needs fewer states and responds a cycle sooner.
- **Example, "two ones in a row":** Moore 3 states, Mealy 2.
- **Factoring:** a normal/frozen mode on the toaster takes 3 × 2 = 6 states as one machine, or a 3-state machine plus a 2-state machine.

## Script
**DAN:** At the end of my grandmother's hall there was a light with two switches, one by the front door, and one at the foot of the stairs. As a child, I couldn't bear it. You couldn't look at a switch and know whether the light was on. It depended on what somebody else had done, some time earlier, at the other end of the house. She said, "Well, that's how it is with people too." I've thought about that more often than I've thought about the light.

**DAN:** Welcome back to The Panel. I'm Dan. Digital Design and Computer Architecture, episode four: Circuits That Remember. Claire.

**CLAIRE:** Good evening. Until now, if you knew the inputs, you knew the output. Tonight you'll also need to know what happened before.

**DAN:** Maggie.

**MAGGIE:** Some of this you've had, if you listened to the last series. I'll go fast over the parts you know, and slow over the parts that bite.

**DAN:** Graham.

**GRAHAM:** I remember everything. It's been a great burden to my family.

**DAN:** And Pete.

**PETE:** The toaster can heat now, but it doesn't know when to stop. It's got no idea that it's been toasting. Every moment is a brand new morning.

**DAN:** We'll give it a past. Three topics. First, how to hold on to a single bit. Second, the rules that keep a circuit with a memory from going mad. And third, the finite state machine, which is a small mind that fits on an index card.

*[chime]*

**DAN:** Two old brothers shared a bench outside the post office. If you asked the first one a question, he'd say the opposite of whatever his brother thought. And if you asked the second, he'd say the opposite of the first. You'd think there'd be no end to it. But in fact they were the most settled pair in the county. Whatever they'd decided on, the morning they first sat down, they were still saying it. Claire.

**CLAIRE:** That's two inverters in a loop. Each one feeds the other. If the first says one, the second says zero, and that makes the first say one. It's stable. And it's just as stable the other way around. Two stable states. It's called bistable, and it stores one bit.

**MAGGIE:** And it's useless, since there's no way to change it. You have to wait for the brothers to be born with the right opinion.

**CLAIRE:** So we add inputs. Swap the inverters for NOR gates, and you've an S R latch. S is for set, and R is for reset. Set makes the output a one. Reset makes it a zero. If you leave them both alone, it remembers.

**DAN:** And if I do both?

**CLAIRE:** You've asked it to be one, and zero, at the same time. Both of its outputs go to zero, and it doesn't mean anything. So don't.

**MAGGIE:** There's a second problem with it. Set tells it what to become, and it also tells it when. The two are tangled up. You'd like to separate them.

**CLAIRE:** So that's the D latch. D is the data: what. And the clock is: when. While the clock's high, the latch is transparent, and D goes right through. While the clock's low, it's opaque, and it holds.

**MAGGIE:** But transparent for half the clock is a long time to leave a window open. So put two of them in a row, on opposite clocks. When one's open, the other's shut. Now the data can only get across at the moment they swap.

**CLAIRE:** And that's the D flip-flop. Here's the sentence to memorize. A D flip-flop copies D to Q on the rising edge of the clock, and it remembers at all other times.

**DAN:** Once more, for anyone who's driving?

**CLAIRE:** It copies D to Q on the rising edge of the clock, and it remembers at all other times.

**GRAHAM:** What does all that cost?

**CLAIRE:** If you build it out of ordinary gates, it's forty-six transistors, to remember one bit. With a neater arrangement of switches, it's about twenty.

**PETE:** Forty-six, to remember one thing. I've got billions of cells up here, and I still went back to check the stove.

**MAGGIE:** Now two useful additions. An enable: only load when I tell you to. You do that with a mux at the front, that either takes in the new value, or feeds back the old one. There's a tempting way to do it, which is to put an AND gate on the clock. Don't.

**DAN:** Why not?

**MAGGIE:** Two reasons, from last week. A gate takes time, so now that clock arrives late. And a gate can glitch, so now you might get a clock tick that never happened. Keep your hands off the clock.

**CLAIRE:** And the other one's a reset. When the power comes on, nobody knows what a flip-flop's holding. So you need a way to force it to a known state. A synchronous reset waits for the next clock edge. An asynchronous reset does it immediately.

**GRAHAM:** One of them waits for the meeting. The other one walks in and turns off the lights.

*[chime]*

**DAN:** In a certain town, the council passed a rule that every rumor had to be written down and read aloud on Sunday, after the service, and at no other time. Before that, the place had been in an uproar for years. A story would go down one side of the street and come back up the other, changed, and start itself all over again. With the new rule, there were just as many rumors as ever. But they only moved once a week, and everyone heard the same one at the same moment. It became quite a peaceful town. Claire.

**CLAIRE:** That's as good a description of synchronous design as I've heard. Here's the uproar. Put three inverters in a loop. Not two. Three.

**DAN:** Three brothers on the bench.

**CLAIRE:** Say that the first one starts at zero. The next one's one, the next is zero, and that comes back around and tells the first that it should be one. So it changes. And then they all change. It never settles. If each of them takes one nanosecond, then the whole thing repeats every six.

**PETE:** That's my family trying to pick a movie. I didn't know it had a frequency.

**MAGGIE:** It's called a ring oscillator, and people do build them on purpose. But if you built one by accident, you'd have a very bad week.

**CLAIRE:** The other danger's a race. You feed an output back to an input, and there are two paths. If one path is quicker, the circuit works. If the other's quicker, it fails.

**MAGGIE:** And that's a nightmare, because it depends on the chip, and the voltage, and the weather. It works on your desk. It fails in Phoenix.

**GRAHAM:** I know that one. We call it "intermittent." It's the most expensive word in the language.

**DAN:** And the Sunday rule?

**CLAIRE:** If there's a loop, put a register in it. Then nothing gets around the loop until the clock ticks. If the clock's slow enough for everything to settle, there's no race. The discipline has four rules. One: every element's either a register, or it's combinational logic. Two: there's at least one register. Three: all the registers get the same clock. Four: every loop has at least one register in it.

**MAGGIE:** Two kinds of parts. One clock. No loop without a register. If you can say that, you've got it.

**DAN:** We've met this idea before, I think. Giving something up, so as to be able to trust the rest.

**CLAIRE:** It's the second big discipline of the book. The first one said that voltages only come in two kinds. This says that time only comes in ticks.

**GRAHAM:** So we took a world that was perfectly smooth, and chopped it up in both directions. And it's worked out rather well.

*[chime]*

**DAN:** I knew a night porter who ran a hotel from an index card. On it were three words: "Quiet," "Arrival," and "Fire." Beneath each of them he'd written what to do, and what would make him move to one of the others. He didn't need to recall the whole of the evening. He only needed to know which word he was on. He slept very well, for a man in his position. Claire.

**CLAIRE:** That's a finite state machine. Finite, because there's a fixed list of states. There's a register, that holds which state you're in. There's some logic, that takes the state and the inputs, and works out the next state. And there's some more logic, that works out the outputs.

**DAN:** Pete, may we do the toaster?

**PETE:** I'd be honored.

**CLAIRE:** Step one. What are the inputs and outputs?

**PETE:** The lever goes in, and a timer that says it's done. What comes out is the heat, and the pop.

**CLAIRE:** Step two. The states.

**PETE:** Idle. Toasting. Popping.

**CLAIRE:** Step three. For each state, what are the outputs, and what makes it leave? In idle, the heat's off, and it leaves when the lever's pressed. In toasting, the heat's on, and it leaves when the timer's done. In popping, the heat's off, the spring goes, and on the next tick, it returns to idle, whatever happens.

**MAGGIE:** Draw a circle for each state, and an arrow for each move. Then check every circle. For every possible input, is there exactly one arrow out? If there are two, it's confused. If there aren't any, you forgot something.

**DAN:** And then?

**CLAIRE:** Step four. Give each state a number, so that you can put it into flip-flops. There are two common ways. With binary encoding, three states fit in two bits. With one-hot encoding, every state gets its own bit, and exactly one's on. Three states, three bits.

**GRAHAM:** Why would anyone choose the one that takes more?

**CLAIRE:** Because the logic's often simpler. To ask, "am I toasting?" you look at one wire. You don't need to decode anything. It's more flip-flops, and fewer gates.

**MAGGIE:** Nobody can tell you which is best without trying it. That's an honest answer, and it's the right one.

**CLAIRE:** Step five. It's a truth table now. State and inputs in, next state and outputs out. You've known how to do that since episode two.

**DAN:** And there are two sorts of machine, with two names.

**CLAIRE:** Moore, and Mealy. In a Moore machine, the outputs depend only on which state you're in. In a Mealy machine, they depend on the state, and also on the inputs right now.

**MAGGIE:** When you draw it, a Moore machine has its outputs inside the circles. In a Mealy machine, they're on the arrows.

**CLAIRE:** Here's an example. You're watching a stream of bits, and you want to raise a flag when you've seen two ones in a row. The Moore machine needs three states. No ones yet. One in a row. Two in a row, flag up.

**MAGGIE:** And the Mealy machine needs just two. No ones yet, and one in a row. If I'm in the second state, and the bit that's coming in is a one, I raise the flag right now. I don't have to go somewhere else first.

**CLAIRE:** So the Mealy usually has fewer states, and it answers a cycle earlier. The price is that its output can change in the middle of a cycle, whenever the input does.

**PETE:** Moore has more states. That's it. That's the joke, and it's also the answer on the exam.

**MAGGIE:** I've got nothing to correct. It usually does.

**GRAHAM:** The porter's a Moore man. He looks at his card. A Mealy man looks at his card, and also at who's just come through the door.

**DAN:** What if the machine grows? Suppose that Pete wants another feature.

**PETE:** I do. I want a button for frozen bread. It toasts for longer.

**CLAIRE:** You could do it as one machine. Then you'd need idle, toasting, and popping for normal bread. And again, idle, toasting, and popping for frozen. Six states, and the two halves are nearly the same. Add one more option, and it's twelve.

**DAN:** Or?

**CLAIRE:** Or you use two machines. One is the toaster, with three states, just as it was. The other only remembers one thing: normal, or frozen. Two states. It tells the first one how long to wait. That's called factoring.

**MAGGIE:** Three plus two, instead of three times two. When you see a diagram where half of it is a copy of the other half, there's a second machine hiding in there, asking to be let out.

**GRAHAM:** It's how one runs an office. Don't put everything into one very complicated person.

*[chime]*

**DAN:** That's our evening. Three things to carry home. First: the S R latch can remember, but it mixes up what and when. The D latch separates them, but its window's open for too long. And the D flip-flop copies D to Q on the rising edge, and remembers at all other times.

**DAN:** Second: two kinds of parts, one clock, and no loop without a register. Rumors only move on Sundays. That's what keeps you from races, and from three brothers on a bench who never agree.

**DAN:** Third: the porter's card. List the inputs and outputs, draw the circles and arrows, number the states, and fill in the table. Moore looks only at the card. Mealy looks at the door, too. And if half of your drawing's a copy, make two small machines.

**PETE:** Progress report. My toaster knows three words. That's one more than it takes to be a cat.

**DAN:** Next time: what if someone presses the lever at the exact moment that the clock ticks? It's an innocent question, and it's caused a lot of grief. Goodnight, Graham.

**GRAHAM:** Goodnight. I'm returning to the idle state.
