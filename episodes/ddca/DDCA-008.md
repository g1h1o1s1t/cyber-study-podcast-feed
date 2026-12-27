# DDCA-008 — Arithmetic Blocks

- **Topic:** Digital Design and Computer Architecture, episode 8
- **Audio:** `audio/ddca/DDCA-008.mp3`
- **Sources:** [`sources/ddca/DDCA-008.md`](../../sources/ddca/DDCA-008.md)
- **Panel:** Dan (host), Claire, Maggie, Graham, Pete

## Learning objectives
1. Compare ripple-carry, carry-lookahead, and prefix adders by how their delay grows.
2. Tell logical shifts, arithmetic shifts, and rotates apart, and link shifts to multiplying and dividing by powers of two.
3. Read and write fixed-point numbers, and say when to prefer them to floating point.
4. Build a timer from a counter, and size it.
5. Explain shift registers and scan chains.

## Show notes
| Adder | Idea | Delay grows with |
|---|---|---|
| Ripple-carry | each column waits for the one before | N |
| Carry-lookahead | blocks that announce their carry early | N, but in block-sized steps |
| Prefix | combine generate/propagate in pairs, then 4s, 8s, 16s | log₂ N |

- **Our example, 64 bits:** full adder 200 ps, gate 50 ps, prefix cell 100 ps. Ripple: 64 × 200 = 12,800 ps. Prefix: 50 + 6 × 100 + 50 = 700 ps. About 18 times faster, on paper.
- In an HDL you write `+`, and the tool picks the smallest adder that's fast enough.
- **Equality:** XNOR each column, AND the results. **Less than:** subtract and check the sign (allowing for overflow).
- **Shifts, on 10110:**

| Operation | Result | Meaning |
|---|---|---|
| Logical right 1 | 01011 | unsigned 22 → 11 |
| Arithmetic right 1 | 11011 | signed −10 → −5 |
| Rotate right 1 | 01011 | the bit that falls off (0) comes back on the left |
| Left 1 | 01100 | the top bit is lost: overflow |

- An arithmetic right shift rounds down: −5 becomes −3, not −2.
- **Multiply:** N × N bits gives 2N bits. Partial products are ANDs. **Divide:** shift, try to subtract, keep it if it fits. An array divider's delay grows with N². Avoid dividing in hardware.
- **Fixed point:** an agreed binary point. 0110.1100 with 4 integer and 4 fraction bits = 6 + ½ + ¼ = 6.75. Nothing in the bits marks the point.
- **Counter:** a register plus an adder. A 50 MHz clock needs a count of 50,000,000 per second, which takes 26 bits (2²⁶ ≈ 67 million). 180 seconds takes 8 bits.
- **Shift register:** flip-flops in a row; turns serial into parallel and back. It's clocked; a *shifter* is combinational.
- **Scan chain:** in test mode, all the flip-flops join into one long shift register. To test the top bit of a 16-bit counter: shift in 16 bits, tick once, shift out 16. 33 cycles, instead of counting past 32,767.

## Script
**DAN:** The bank in our town had an old adding machine with a crank, and there was a clerk who could make it sing. He never looked at it. He'd look at you, and ask about your mother, while his hand went on without him. When they replaced it with a computer, he asked if he could look inside. He looked for a long time. Then he said, "Where's the part that adds?" And they told him it was too small to see. I believe that hurt his feelings.

**DAN:** Welcome back to The Panel. I'm Dan. Digital Design and Computer Architecture, episode eight: Arithmetic Blocks. Claire.

**CLAIRE:** Good evening. Tonight we stock the shelves. These are the parts that you'll reach for again and again.

**DAN:** Maggie.

**MAGGIE:** If you were here for the last series, you've met the adder and the A-L-U. So I'll be skipping ahead to the parts you haven't met.

**DAN:** Graham.

**GRAHAM:** I do my sums on paper. It's very low power.

**DAN:** And Pete.

**PETE:** The toaster needs to know when three minutes are up. I've been standing next to it, counting out loud.

**DAN:** Three topics. First, how to add quickly, when "quickly" really matters. Second, shifting, dividing, and numbers with a point in them. And third, counters and shift registers, which will let Pete sit down.

*[chime]*

**DAN:** In the village where I was born, there was a telephone tree. If the river rose, the mayor would call two people. Each of those would call two more. My great-uncle thought that this was foolishness. In his day, he said, one man had walked from house to house, and knocked. And how long did it take, I asked him. "All night," he said, with great satisfaction. There were sixty-four houses. With the telephones, it was done in six calls. Claire.

**CLAIRE:** That's the difference between a ripple-carry adder and a prefix adder. In a ripple adder, each column waits for the carry from the one before it. The man walks from house to house. Twice as many bits means that it takes twice as long.

**MAGGIE:** We fixed some of that last series, with carry lookahead. Quick review. A column generates a carry if both bits are ones. It propagates a carry if at least one of them is. If you know those two facts, you don't have to wait.

**CLAIRE:** And you can say the same of a block. This whole block generates a carry. This whole block would pass one along. In a carry lookahead adder, you make blocks of, say, four columns. The carry hops from block to block. It's quicker, but it's still a walk. He's only knocking on every fourth door.

**DAN:** And the prefix adder's the telephone tree.

**CLAIRE:** Yes. Take the columns in pairs, and work out generate and propagate for each pair. Then join the pairs into fours. The fours into eights. Eights into sixteens. All of it's going on at the same time, all along the adder. The number of steps isn't the number of bits. It's the log, base two, of the number of bits.

**DAN:** Numbers?

**CLAIRE:** Sixty-four bits. In the ripple adder, let's say two hundred picoseconds for each column. That's twelve thousand eight hundred. In the prefix adder, there's one gate to begin with, at fifty. Then six levels, at a hundred each. Then one more gate at the end. Seven hundred picoseconds.

**GRAHAM:** Eighteen times faster.

**MAGGIE:** On paper. In real life the wires get long, and it's a bit less impressive. And it takes a lot more hardware. But nearly every fast processor has an adder like this in it somewhere.

**PETE:** So the prefix adder's a rumor at a family wedding. Two people know. Four people know. Eight people know. And then it's reached my grandmother, and it's a carry-out.

**DAN:** Must I draw all of that?

**CLAIRE:** No. In a hardware language, you write a plus sign. The tool knows all three designs. You tell it how fast you need it to be, and it picks the cheapest one that's quick enough.

**MAGGIE:** Which is the right way around. Don't buy a fast adder. Buy one that's fast enough.

*[chime]*

**DAN:** My father wrote large sums in the margin of the newspaper, and he had a way of dividing by ten that seemed like magic to me when I was five. He'd just move the point. He wouldn't explain it. "You push the number over," he'd say, "and it gets smaller." I tried this with the furniture. Claire.

**CLAIRE:** It works in binary, too, except that each move is a factor of two. Push the bits to the left by one place, and you've doubled the number. Push them to the right, and you've halved it. The circuit that does it is called a shifter. It's a row of muxes, and it doesn't need a clock.

**MAGGIE:** But when you shift to the right, there's an empty space on the left. What do you put into it? That's where people lose points.

**CLAIRE:** There are three answers. A logical shift puts in a zero. An arithmetic shift puts in a copy of the sign bit. And a rotate brings back the bit that just fell off the other end.

**DAN:** Show me.

**CLAIRE:** Five bits. One-zero-one-one-zero. If that's unsigned, it's twenty-two. If it's two's complement, it's minus ten. Now shift it right by one place. Logical: zero-one-zero-one-one. That's eleven. Half of twenty-two.

**DAN:** And arithmetic?

**CLAIRE:** One-one-zero-one-one. That's minus five. Half of minus ten. So they're both correct. They're answering for two different readings of the same bits.

**MAGGIE:** Unsigned, use logical. Signed, use arithmetic. And here's the little trap. Take minus five, and do an arithmetic shift again. Half of minus five is minus two and a half. You get minus three. It always rounds down, not toward zero. If you're dividing negative numbers in C, you'll get minus two. Same question, two answers.

**GRAHAM:** I once spent a month looking for a missing penny. I believe I've just been told where it was.

**DAN:** And real multiplication? Real division?

**CLAIRE:** Multiplying is AND gates and adders. For each bit of one number, you AND it with the whole of the other number, and shift it over, and add up all the rows. If you multiply two numbers of thirty-two bits, you need sixty-four bits for the answer.

**MAGGIE:** And division's the expensive one. You take it one bit at a time. Does it fit? Subtract, and look at the sign. If it's negative, put it back. Each of those subtractions has to finish before the next one starts. If you double the number of bits, it takes four times as long.

**CLAIRE:** The authors' advice is to use it as little as you can.

**PETE:** That's also my family's advice about division. You wouldn't believe what happened over the lasagna.

**DAN:** And how does one write a half?

**CLAIRE:** The simplest way is called fixed point. You just agree on where the point is. Say that we have eight bits, and we agree that the first four are the whole part, and the last four are the fraction. The places after the point are worth a half, a quarter, an eighth, and a sixteenth.

**DAN:** For example?

**CLAIRE:** Zero-one-one-zero, point, one-one-zero-zero. The whole part's six. The fraction's a half, and a quarter. Six and three quarters.

**MAGGIE:** And there's no point in the hardware. I didn't mean it like that. I mean that nothing in the bits says where the point goes. It's an agreement. If you and I don't agree, then my six and three quarters is your hundred and eight.

**GRAHAM:** Bits have no meaning until we agree on how to read them. I believe I said that at the end of the last series.

**CLAIRE:** Floating point's the other way. It's like scientific notation. The number carries its own exponent, so the point can move. It has a far greater range. But it needs more hardware, and it's slower.

**MAGGIE:** So for audio, or video, or a motor, where you know about how big the numbers are, people often use fixed point. It's cheap, it's quick, and the adder doesn't even know that you're doing it.

*[chime]*

**DAN:** At the mill they counted sacks with a notched wheel. For every sack, the wheel would click round one tooth. When it had gone all the way around, a bell rang. The boy who sat beside it wasn't required to count. He was only required to be awake when the bell rang, and I'm told that even this was sometimes too much. Claire.

**CLAIRE:** That's a counter. It's a register, with an adder. On every tick of the clock, take what you've got, and add one. When it reaches the top, it rolls over to zero.

**DAN:** Then Pete can sit down.

**CLAIRE:** Let's see. Say the toaster's clock runs at fifty megahertz. That's fifty million ticks per second. So the first counter counts up to fifty million, and then says "one second," and starts again. How many bits does it need?

**MAGGIE:** Find the first power of two that's big enough. Two to the twenty-fifth is about thirty-three million. That's too small. Two to the twenty-sixth is sixty-seven million. So, twenty-six bits.

**CLAIRE:** And the second counter counts the seconds. Three minutes is a hundred and eighty. That fits in eight bits. When it gets there, it raises the "done" wire, for the state machine.

**PETE:** I counted out loud for three weeks. And I kept losing my place, because Graham would say numbers at me.

**GRAHAM:** Forty-one.

**MAGGIE:** Don't use a comparison to make a new clock, by the way. Use it as an enable. One clock for everybody, and the second counter only moves when it's told to.

**DAN:** And the other machine? The one for lining things up?

**CLAIRE:** A shift register. Take a row of flip-flops, and connect each one's output to the next one's input. On every tick, the bits all move along one place. So if they come in one at a time, on a single wire, then after eight ticks you've got all eight of them, side by side.

**DAN:** Serial into parallel.

**CLAIRE:** And you can go the other way. Load eight at once, and send them out one at a time. That's how a chip can talk over one wire.

**MAGGIE:** The names are too close. A shifter has no clock. It moves the whole number, by any amount, all in one go. A shift register's clocked, and moves by one place on each tick. The first is arithmetic. The second's a queue.

**CLAIRE:** And the shift register has a secret second life. Think about testing a chip. It's got thousands of flip-flops inside, and you can't see them. Suppose that you want to check that the top bit of a sixteen-bit counter works. How long would you have to wait?

**DAN:** Until it had counted all the way up to it.

**CLAIRE:** Thirty-two thousand, seven hundred and sixty-eight ticks. For a thirty-two bit counter, it'd be over two billion. So the designers add a test mode. In test mode, all the flip-flops forget their jobs, and link up into one long shift register. It's called a scan chain.

**MAGGIE:** So you shift in any state you like. For the sixteen-bit counter, you put in a zero, and then fifteen ones. Sixteen ticks. Then let it run normally for one tick. Then shift out the answer. Sixteen more. Thirty-three ticks, instead of thirty-two thousand.

**GRAHAM:** So at a given signal, everybody in the building stops what they're doing, joins hands, and files out past the inspector.

**PETE:** We did that in elementary school. It was called a fire drill, and I also came out one place behind where I went in.

*[chime]*

**DAN:** That's our evening. Three things to carry home. First: a ripple adder walks from house to house, and a prefix adder's a telephone tree. One grows with the number of bits, and the other with the log of it. But write a plus sign, and only pay for as much speed as you need.

**DAN:** Second: shift left to double, and right to halve. If it's unsigned, bring in a zero. If it's signed, bring in the sign. It rounds down. Division's slow, so avoid it. And in fixed point, the point is only a promise between friends.

**DAN:** Third: a counter is a register that adds one. Work out the power of two that covers it. A shift register's a queue, that turns a line into a row, and a row into a line. And a scan chain is the fire drill.

**PETE:** Progress report. I'm sitting down.

**DAN:** Next time, how to remember a great deal, cheaply. And a chip that can become any circuit you like. Goodnight, Graham.

**GRAHAM:** Forty-two. Goodnight.
