# DDCA-001 — From Sand to a One

- **Topic:** Digital Design and Computer Architecture, episode 1
- **Audio:** `audio/ddca/DDCA-001.mp3`
- **Sources:** [`sources/ddca/DDCA-001.md`](../../sources/ddca/DDCA-001.md)
- **Panel:** Dan (host), Claire, Maggie, Graham, Pete

## Learning objectives
1. Name the tools for managing complexity: abstraction, discipline, hierarchy, modularity, regularity.
2. Explain logic levels, the forbidden zone, and noise margins, and calculate a noise margin.
3. State the static discipline and say what a logic family is.
4. Describe nMOS and pMOS transistors as switches, and build a NOT, a NAND, and a NOR.
5. Explain dynamic and static power, and why lowering the voltage saves so much.

## Show notes
- **Abstraction** hides detail. **Discipline** is limiting your own choices so you can work at a higher level. **The three -y's:** hierarchy (divide into modules), modularity (clear functions and interfaces), regularity (reuse the same modules).
- **Information:** a variable with N states carries log₂ N bits. A ten-position gear carries about 3.32 bits.
- **Logic levels:** the driver promises LOW ≤ V_OL and HIGH ≥ V_OH. The receiver accepts LOW ≤ V_IL and HIGH ≥ V_IH. Between V_IL and V_IH is the **forbidden zone**.
- **Noise margins:** NM_L = V_IL − V_OL. NM_H = V_OH − V_IH.
- **Our example:** V_OL 0.3 V, V_IL 0.9 V, V_IH 2.0 V, V_OH 2.9 V. NM_L = 0.6 V, NM_H = 0.9 V. So 0.7 V of noise is safe on a HIGH and not on a LOW.
- **Static discipline:** given logically valid inputs, every element produces logically valid outputs. Gates that follow it together form a **logic family**.
- **nMOS:** ON when the gate is 1; passes 0s well; used to pull down to ground. **pMOS:** ON when the gate is 0; passes 1s well; used to pull up to V_DD. Together: **CMOS**.
- **Conduction complements:** series on one side means parallel on the other. Both networks ON = short circuit. Both OFF = floating output.

| Gate | nMOS (pull-down) | pMOS (pull-up) | Transistors |
|---|---|---|---|
| NOT | 1 | 1 | 2 |
| 2-input NAND | 2 in series | 2 in parallel | 4 |
| 2-input NOR | 2 in parallel | 2 in series | 4 |
| 2-input AND | NAND + NOT | | 6 |

- **Dynamic power:** P = ½ C V_DD² f, where f counts every switch, up or down. **Static power:** P = I_DD V_DD, from leakage.
- **Our example:** C = 20 nF, 1.0 V, 1 GHz: 10 W. Drop voltage and frequency by 20% each: 5.12 W, about half (0.8³ = 0.512).

## Script
**DAN:** There is a beach I used to walk on as a boy, and I must have carried half of it home in my shoes. I never gave the sand a thought. Nobody does. And yet some patient person once took a handful of it, and melted it, and drew it out into a crystal as pure as anything on earth, and sliced it thin as a coin. And then, in the most careful way you can imagine, they made it a little bit dirty again. That's where our story starts. Not with the pure thing. With the dirt.

**DAN:** Welcome to The Panel. I'm Dan. Tonight we open a new book, Digital Design and Computer Architecture, the second edition, by David Harris and Sarah Harris. If you were with us for Computer Organization, some of this will be familiar ground. But that time we started with the gates already built. This time we go down a floor, into the cellar, and ask what a gate's made of. Claire.

**CLAIRE:** Good evening. By the end of this book, you could design a small processor yourself. Not only describe one. Design one.

**DAN:** Maggie.

**MAGGIE:** I've one question for this series, and I'll keep on asking it. Fine, it works on paper. What does it do on a bad day?

**DAN:** Graham.

**GRAHAM:** In my experience, every day has the makings. Good evening.

**DAN:** And Pete.

**PETE:** I've got a project. The book says you can build a digital system from scratch, so I'm going to build a toaster. From sand.

**GRAHAM:** He's going to be at this for sixteen episodes.

**PETE:** It's a very ambitious toaster.

**DAN:** Then we'll follow the toaster. Three topics tonight. First, how anyone manages to design a thing with a billion parts. Second, what a one and a zero really are, once you put a meter on the wire. And third, the transistor: how to make a gate out of switches, and what it costs to run.

*[chime]*

**DAN:** My grandfather had a pocket watch, and one winter he took it apart on the kitchen table, all of it, out of curiosity. He had a hundred small pieces, on a white cloth. He knew each of them by sight. And he couldn't have told you, looking at that cloth, what time it was. To know the pieces is one thing, and to know the watch is another. Claire, a modern chip has a billion pieces on the cloth. How does anyone think about it?

**CLAIRE:** By refusing to think about all of it at once. The main tool is abstraction, which means hiding the details that don't matter at the moment. At the bottom there's physics, electrons moving. Above that, devices, like transistors. Then analog circuits, then digital circuits, then logic. Then microarchitecture, then architecture, then the operating system, and then the program.

**MAGGIE:** Two of those sound the same, and people mix them up. Architecture is what the programmer sees. The instructions, and the registers. Microarchitecture is how you've arranged the hardware to deliver it.

**CLAIRE:** So two different chips can share an architecture, and run the same programs, with completely different insides.

**GRAHAM:** The menu, and the kitchen.

**CLAIRE:** That's it exactly. The second tool is discipline. It means that you restrict your own choices on purpose, so that you can work faster, at a higher level.

**MAGGIE:** Which sounds like a bad bargain until you've seen it. The authors use the example of interchangeable rifle parts. A gunsmith who files each piece by hand can make anything he likes. But when it breaks, only he can fix it. Agree on a standard part, and you've given up some freedom, and now anybody can repair it, in a field, in the rain.

**CLAIRE:** The digital discipline is the same bargain. A wire could carry any voltage at all. We agree to use only two ranges. We give up nearly everything the wire can do, and in return, we can connect millions of gates, and trust them.

**DAN:** And the book has three words that all end the same way.

**CLAIRE:** Hierarchy, modularity, and regularity. Hierarchy: divide the system into modules, and divide those again, until each piece is easy to understand. Modularity: each piece has a clear job, and a clear way to connect, with no surprises. Regularity: use the same piece again and again, so there are fewer different things to design.

**PETE:** So for the toaster. Hierarchy: it has a heater, a lever, and a timer. Modularity: the lever doesn't need to know how the timer works. Regularity: two slots.

**CLAIRE:** That's correct, Pete. On all three.

**PETE:** I'd like to stop here for tonight.

**GRAHAM:** I'd add one from my own trade. Modularity is the one that fails quietly. Someone lets the lever peek at the timer, just the once, to save a day. A year later, nobody can change either of them.

*[chime]*

**DAN:** There was a ferry landing near us, where the boat never quite touched the dock. There was always a gap. On a still day it was a hand's width, and you'd step over it without breaking your sentence. But when the wind got up, the boat would rise and fall, and then you'd see people stop and look down, and measure it with their eyes. I've come to believe that a good deal of engineering is just making sure that the step is longer than the gap. Claire, what is a one?

**CLAIRE:** On a wire, it's a voltage. Say the supply is three point three volts. We call the supply V D D, and we call zero volts ground. Near ground means zero, and near the supply means one. The question is how near.

**MAGGIE:** Because on a bad day, there's noise. The wire next door switches, and yours twitches.

**CLAIRE:** So there are two sets of promises. The gate that's sending is called the driver. It promises that when it sends a low, the voltage won't be above a certain level. And when it sends a high, it won't be below a certain level. The gate that's listening is called the receiver. It has its own two levels, and it's more generous. It'll accept a low that's a bit higher than promised, and a high that's a bit lower.

**MAGGIE:** Strict about what you send, and forgiving about what you accept. And the difference between those two is your safety. It's called the noise margin.

**DAN:** Let's have some numbers.

**CLAIRE:** The driver promises that a low is at most zero point three volts. The receiver accepts a low up to zero point nine. So the low noise margin is zero point nine, minus zero point three. Zero point six volts.

**DAN:** And on the high side?

**CLAIRE:** The driver promises at least two point nine. The receiver needs at least two point zero. The margin's zero point nine volts.

**MAGGIE:** Now here's the bad day. Zero point seven volts of noise. On the high side, you're fine. On the low side, you've only got zero point six. So that circuit works when it's sending ones, and it might fail when it's sending zeros. You check both sides. Always.

**GRAHAM:** It's the gap at the dock. The noise margin is how much longer your step is than the gap.

**DAN:** Thank you, Graham. I wondered whether anyone would come back for that. And what about the voltages in the middle? Between zero point nine and two?

**CLAIRE:** That's called the forbidden zone. If the input of a gate sits in there, no promises are made. It could read it as a one, or a zero.

**PETE:** So it's when I ask if we're having company, and I hear "sort of" from the kitchen. That's not a yes. That's not a no. I'm just standing in the hall, holding a vacuum cleaner.

**CLAIRE:** And the rule that keeps us out of it is called the static discipline. If you give a gate valid inputs, it has to give you valid outputs. Every element obeys it. So a small error doesn't grow as it goes along. Each gate cleans up the signal, and hands on a good one.

**MAGGIE:** That right there is why digital beat analog. If you copy a tape of a tape of a tape, you get mostly hiss. Copy a number a thousand times, and it's still the same number.

**CLAIRE:** Gates that agree on the same levels are called a logic family. Within a family, they snap together. Between families, you have to check. A five volt part can send a high that damages a three point three volt part, unless that part was made to tolerate it.

**GRAHAM:** I've done that. It was a very short evening.

**DAN:** Before we go on. Claire, why two levels? Why not ten, like our fingers?

**CLAIRE:** People tried ten. Charles Babbage designed a mechanical computer, in the eighteen thirties, with gears that had ten positions. And each gear holds more information than one bit does. It's the log, base two, of ten, which is about three and a third bits. But it's much easier to tell two voltages apart than ten. With only two, the boat's a long way from missing the dock.

*[chime]*

**DAN:** In the house where my wife grew up, there were two doors to the garden, one from the kitchen, and one from the hall. And her mother had a rule. If one was open, the other must be shut. Both open, and the wind would come through and take the papers off the table. Both shut, and the cat would sit in the middle of the room, belonging nowhere, and complain. One open, one shut. I'm told that this is very nearly the whole theory of the modern chip. Claire.

**CLAIRE:** It really is. We begin with silicon. On its own it's a poor conductor, because all of its electrons are busy holding the crystal together. So you add a trace of something else. Add arsenic, and there's an electron left over, that can move. That's called N type, for negative. Add boron, and there's an electron missing. That's called a hole, and it moves around like a positive charge. That's P type.

**DAN:** The dirt.

**CLAIRE:** The dirt. It's called a dopant. Now take a slice of silicon, put a very thin layer of glass on it, and a conductor on top of the glass. That top part is called the gate. On either side are two terminals, the source and the drain. And the glass means that the gate doesn't touch the path between them at all. It works by its electric field.

**MAGGIE:** Two different things are called a gate. A logic gate is an AND, or an OR. The gate of a transistor is the control terminal on one switch. You'll have to tell them apart by the company they keep.

**CLAIRE:** So a transistor is a switch, controlled by voltage. And there are two flavors. N-moss, and P-moss. The N-moss switch turns on when its gate is a one. And the P-moss switch turns on when its gate is a zero. They're opposites.

**MAGGIE:** Neither one's perfect. N-moss is good at passing a zero, but it passes a weak one. P-moss passes a good one, and a weak zero. So you use each of them for what it's good at. N on the bottom, to pull the output down to ground. P on the top, to pull it up to the supply. It's called complementary moss. Sea-moss.

**DAN:** So build me something.

**CLAIRE:** The simplest is a NOT gate. Two transistors. A P-moss on top, going up to the supply, and an N-moss below, going down to ground. The output's in the middle. The input goes to both. If the input is a zero, the top switch is on, and the bottom's off. The output's pulled up to one. If the input is a one, the top is off, and the bottom's on. The output's pulled down to zero.

**DAN:** One door open, the other shut.

**CLAIRE:** Always. If both were on at the same time, you'd have a short circuit, straight from the supply to ground.

**GRAHAM:** Engineers will tell you that chips run on magic smoke. You can tell, because once the smoke gets out, the chip doesn't work any more.

**MAGGIE:** And if both are off, the output isn't connected to anything. It floats. It isn't zero, and it isn't one. It's the cat.

**CLAIRE:** Now a NAND gate. The output should be zero only when both inputs are one. So on the bottom, put two N-moss switches in a row, one after the other. That's called in series. Both have to be on to reach ground. And on the top, put two P-moss switches side by side, in parallel. Either one can pull the output up.

**MAGGIE:** And that's the rule. If it's series on the bottom, it's parallel on the top. If it's parallel on the bottom, it's series on the top. It's called conduction complements, and if you follow it, one door's always open, and the other's always shut.

**DAN:** So a NOR gate is the other way around.

**CLAIRE:** Yes. Two in parallel on the bottom. Two in series on the top. Four transistors either way.

**PETE:** And an AND gate? Three transistors? Because it's simpler?

**MAGGIE:** Six. And that's the surprise. These circuits invert, naturally. To get an AND, you have to build a NAND, and then put a NOT after it. The gate that we think of as plain is the one that costs extra.

**PETE:** So it's like a plain burger. "No onions, no pickles, no sauce." It takes them twice as long, and they look at you funny.

**CLAIRE:** So chip designers prefer NANDs and NORs. Keep that in mind for next time, because it'll shape how we draw things.

**DAN:** And what does it cost to run?

**CLAIRE:** There are two kinds of power. Every wire and every gate holds a bit of charge, like a small bucket. That's capacitance. When a signal switches, you fill the bucket, or you empty it. That's dynamic power. It's one half, times the capacitance, times the voltage squared, times how often it switches.

**MAGGIE:** Squared. Circle that. If you cut the voltage, you win twice.

**CLAIRE:** Let's try it. Say that the total capacitance is twenty nanofarads. The supply's one volt, and it's all switching a billion times a second. Half of twenty, times one, times one. That's ten watts. Now turn the voltage down by twenty percent, and slow the clock by twenty percent too. Zero point eight, times zero point eight, times zero point eight. That's about zero point five one. So it's now about five watts.

**DAN:** A fifth slower, and half the power.

**MAGGIE:** That's why your phone slows itself down as soon as you stop looking at it.

**CLAIRE:** The other kind is static power. Even when nothing's switching, a little current leaks through switches that are supposed to be off. It's the leakage current, times the voltage. As transistors got smaller, the leakage got worse.

**GRAHAM:** So the first is what you pay for running the tap. And the second is the drip.

**PETE:** And my toaster is the opposite of all that. It's the one machine in the house where the wasted heat is the product.

**MAGGIE:** Pete, that's actually a good point.

**PETE:** I know. I don't know what to do with my hands.

*[chime]*

**DAN:** That's our evening. Three things to carry home. First: nobody designs a billion parts. You hide the details, and that's abstraction. You limit your own choices, and that's discipline. And then the three words: hierarchy, modularity, regularity. Or, in Pete's terms: heater, lever, two slots.

**DAN:** Second: a one is a promise about a voltage. The driver's strict, and the receiver's forgiving, and the difference is the noise margin. Work it out for the high and for the low, and mind the gap. If you feed a gate good inputs, you must get good outputs. That's the static discipline.

**DAN:** Third: two doors, and only one of them open. N-moss turns on with a one, and pulls down. P-moss turns on with a zero, and pulls up. Series on one side means parallel on the other. NAND and NOR cost four transistors, and AND costs six. And because power goes with the square of the voltage, a small step down saves a great deal.

**PETE:** Progress report. I have sand.

**DAN:** Next time, we take a tangled piece of logic, and we make it small. Bubbles, maps, and a wire that belongs to nobody. Goodnight, Graham.

**GRAHAM:** Goodnight, everyone. Do shut one of the doors.
