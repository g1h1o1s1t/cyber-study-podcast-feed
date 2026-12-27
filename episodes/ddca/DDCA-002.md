# DDCA-002 — Simplify, Simplify

- **Topic:** Digital Design and Computer Architecture, episode 2
- **Audio:** `audio/ddca/DDCA-002.mp3`
- **Sources:** [`sources/ddca/DDCA-002.md`](../../sources/ddca/DDCA-002.md)
- **Panel:** Dan (host), Claire, Maggie, Graham, Pete

## Learning objectives
1. Use the vocabulary: literal, product, minterm, implicant, prime implicant.
2. Turn a truth table into sum-of-products form and simplify it with algebra.
3. Convert AND/OR logic to NANDs by bubble pushing.
4. Explain X and Z, contention and floating, and what a tristate buffer is for.
5. Minimize a function with a Karnaugh map, including wraparound and don't cares.

## Show notes
- **Combinational rules:** every element is itself combinational; every node is an input or connects to exactly one output; no cyclic paths.
- **Literal:** a variable or its complement. **Product / implicant:** literals ANDed together. **Minterm:** a product that includes every input. **Prime implicant:** one that can't be made any larger by dropping a literal.
- **Combining:** PA + PA′ = P. **Idempotency:** B + B = B, so a term may be used twice.
- **Our example (the heater):** lever L, bread B, manual override M.

| L | B | M | Heat |
|---|---|---|---|
| 0 | any | any | 0 |
| 1 | 0 | 0 | 0 |
| 1 | 0 | 1 | 1 |
| 1 | 1 | 0 | 1 |
| 1 | 1 | 1 | 1 |

  Heat = LB′M + LBM′ + LBM = LB + LM = L(B + M). LBM is used twice.
- **Two-level vs. multilevel:** an 8-input XOR needs 128 eight-input ANDs plus a 128-input OR in two levels, or seven 2-input XORs in a tree.
- **Bubble pushing:** start at the output and work back. Pushing a bubble through a gate swaps AND and OR and flips the bubbles on the other side. Two bubbles on one wire cancel. AND-OR becomes NAND-NAND.
- **X in a circuit:** unknown or illegal, e.g. contention (driven to 0 and 1 at once), or uninitialized in a simulator. **X in a truth table:** don't care. **Z:** floating, high impedance. Floating is not the same as 0.
- **Tristate buffer:** passes its input when enabled, floats when not. Lets many devices share a bus, one talker at a time.
- **K-map rules:** columns in Gray code order (00, 01, 11, 10). Circle only 1s; blocks of 1, 2, or 4 squares on a side; as large as possible; as few as possible; edges wrap; overlaps are fine. Keep the variables that don't change inside the circle. Don't cares may be circled if it helps.
- **Four corners** of a 4-variable map (AB across, CD down) make one circle: B′D′.

## Script
**DAN:** I once had a letter from a lawyer, four pages long. I read it at breakfast, and again at lunch, and I carried it across the road to a neighbor who understood such things. She read it standing up. Then she took a pencil, and in the margin, she wrote: "He says no." It was all there. All four pages of it. Nothing had been left out. I've kept that letter, not for what the lawyer wrote, but for what she did.

**DAN:** Welcome back to The Panel. I'm Dan. Digital Design and Computer Architecture, episode two: Simplify, Simplify. Claire.

**CLAIRE:** Good evening. Last time we made gates. Tonight we learn how to use fewer of them.

**DAN:** Maggie.

**MAGGIE:** Every gate you don't build is one that can't break, can't leak, and can't make you wait.

**DAN:** Graham.

**GRAHAM:** I've cut this introduction down to one word. Hello.

**DAN:** And Pete.

**PETE:** The toaster has requirements now. It heats when the lever's down and there's bread in it. But there's also a manual button, for when it doesn't believe me about the bread.

**DAN:** Good, we'll use it. Three topics. First, writing logic as equations, and shrinking them with algebra. Second, bubbles, and two strange letters, X and Z. And third, the Karnaugh map, which lets you simplify by looking.

*[chime]*

**DAN:** In the old days, when a traveler came to an inn, the keeper would write down every sort of guest he'd ever admit. A man with a horse, and a coin, and a letter. A man with a horse, and a coin, but no letter. He filled a whole page. And his daughter, reading it over his shoulder, said, "Father, it's just anyone with a horse and a coin." Claire, I believe that girl had a future in engineering.

**CLAIRE:** She'd found the most useful rule of the evening. But let me give you the words first. A variable, or its opposite, is called a literal. If you AND some literals together, you've got a product. And if the product includes every one of the inputs, it's called a minterm.

**MAGGIE:** A minterm is one row of the truth table. Three inputs, eight rows, eight possible minterms.

**CLAIRE:** To write the equation, take each row where the output is a one, write down its minterm, and OR them all together. It's called sum of products. It always works.

**MAGGIE:** It always works, and it's almost always too big. That's the lawyer's letter.

**DAN:** Then let's do the toaster.

**CLAIRE:** Three inputs. L, the lever's down. B, there's bread. And M, the manual button. The heater should be on for three of the eight rows. Lever and bread, without the button. Lever and the button, without bread. And all three at once.

**DAN:** So there are three minterms, and each one has three literals.

**CLAIRE:** Now the daughter's rule. If two terms are the same, except that one has a variable and the other has its opposite, then the variable doesn't matter. You can drop it. The book calls it combining. Lever, bread, no button. Lever, bread, and button. It heats either way. So that's just lever and bread.

**MAGGIE:** And the other pair. Lever, button, no bread. Lever, button, and bread. That's lever and button.

**GRAHAM:** Hold on. You've used the last one twice. The one with all three.

**MAGGIE:** Good catch, and it's allowed. In this algebra, a thing or itself is only itself. It's called idempotency. Say it twice, and it's no truer than the first time.

**PETE:** I wish that worked on my alarm.

**CLAIRE:** So the answer is: lever and bread, or lever and button. We went from three big terms to two small ones. And you can pull the lever out in front. Lever, and also bread or button. Two gates.

**DAN:** From four pages, to "He says no."

**CLAIRE:** One more word. A product that covers some of the ones is called an implicant. If you can't make it any simpler without it covering a zero, it's called a prime implicant. The smallest sum of products is always made out of prime implicants.

**MAGGIE:** Prime, as in prime numbers. You've broken it down as far as it goes.

**DAN:** Is two levels always best? A row of ANDs, then an OR?

**CLAIRE:** No. Take an exclusive or, with eight inputs. It's a one when an odd number of the inputs are ones. In two levels, that takes one hundred and twenty-eight AND gates, each with eight inputs, and then an OR gate with a hundred and twenty-eight inputs. Nothing combines. Or, you can make a little tree out of two-input exclusive ors. That takes seven.

**GRAHAM:** Seven.

**MAGGIE:** Seven. So more levels can mean a lot less hardware. And there's no formula for the best one. You try things. Or you let the software try things.

*[chime]*

**DAN:** There was a party line in our village, one telephone wire, shared by six houses. It worked on courtesy. If Mrs. Olsen was talking, you put the receiver down quietly and waited. If two people spoke at once, nobody could make out a word. And if nobody spoke at all, there was a sort of hum on the line, that wasn't silence, and wasn't speech. I used to listen to it. It sounded as if it was about to say something. Claire.

**CLAIRE:** I'll get to that wire. But first, bubbles. On a drawing, a small circle means invert. We call it a bubble. And we said last time that chips prefer NAND and NOR. People think in AND and OR. So we need a way to go back and forth.

**MAGGIE:** It's DeMorgan, but with pictures. If you push a bubble through a gate, from one side to the other, the gate changes shape. AND becomes OR, and OR becomes AND. And the bubble comes out on all the wires on the other side.

**CLAIRE:** And two bubbles on the same wire cancel, since inverting twice does nothing. So take our toaster. Two ANDs, going into an OR. Put a bubble at the output of each AND, and another at the input of the OR, on the same wires. They cancel, so nothing has changed. But look at what you've got. An AND with a bubble on its output is a NAND.

**DAN:** And the OR, with bubbles on its inputs?

**CLAIRE:** Push them through. It's an AND, with a bubble on its output. That's also a NAND. So the whole circuit is three NAND gates. AND, then OR, is the same as NAND, then NAND.

**MAGGIE:** Twelve transistors. If you'd built it with real ANDs and a real OR, it would've been eighteen. Same function. A third of it gone, and all we did was draw circles.

**PETE:** I also draw circles and call it work. It's mostly on real estate listings.

**DAN:** To read somebody else's drawing, where do I start?

**CLAIRE:** At the output, and work backward. At each gate, choose the shape that makes the bubbles cancel. By the time you reach the inputs, you can read it out loud.

**DAN:** And now, the two letters.

**CLAIRE:** Algebra only has zero and one. Real wires have two other conditions. X means unknown, or illegal. The usual cause is that two gates are both driving the same wire, one to zero, and one to one. That's called contention. The voltage lands somewhere in between, and a lot of current flows.

**GRAHAM:** Two people on the party line. With added smoke.

**MAGGIE:** And here's the trap. X has two meanings. In a circuit, X is bad news. In a truth table, X means "don't care." It means that the input could be either, and it makes no difference. One of them's an emergency, and the other's a shrug. Same letter.

**CLAIRE:** The other letter is Z. It means that nobody's driving the wire at all. It's floating. The top door's shut, and the bottom door's shut.

**PETE:** The cat!

**MAGGIE:** The cat. And this is the mistake everybody makes once. They leave an input unconnected, and assume it's a zero. It isn't a zero. It's whatever it feels like. The authors say that they've seen student circuits that worked only while the student kept a finger on the chip.

**GRAHAM:** I've supported systems like that. The finger belonged to a man named Roger, and then he retired.

**DAN:** Is there any good use for floating?

**CLAIRE:** Yes. There's a part called a tristate buffer. It has an input, an output, and an enable. When it's enabled, it passes its input along. When it isn't, it lets go of the wire. So its output can be a one, a zero, or Z. Now you can hang several chips on the same wire, and let them take turns.

**MAGGIE:** That's your party line. It's called a bus. One talks, and the rest let go. Everybody can listen. Newer machines mostly run separate wires, point to point, because it's faster. But the idea's all over the place, especially in small systems.

*[chime]*

**DAN:** Two farmers I knew owned scattered fields. One year they sat down with a map, and colored it in. And straight away, anyone could see it. "You take this whole corner, and I'll take that one." They'd been arguing over lists for ten years. The trouble had never been the land. It was that a list doesn't show you what's next to what. Claire.

**CLAIRE:** That's the whole idea behind a Karnaugh map. It's named after Maurice Karnaugh, an engineer at Bell Labs, who published it in nineteen fifty-three. It holds the same information as a truth table, but it's folded into a grid, so that rows that could combine are sitting next to each other.

**DAN:** How do you arrange that?

**CLAIRE:** By the order of the labels. If you've two variables across the top, you don't write zero-zero, zero-one, one-zero, one-one. You write zero-zero, zero-one, one-one, one-zero. Each step changes only one bit. That's called a Gray code.

**MAGGIE:** Say it with me, because it's the thing people get wrong in an exam. Zero-zero, zero-one, one-one, one-zero. If you count in the normal way, the neighbors aren't neighbors, and all the circles are wrong.

**CLAIRE:** Now put a one in each square where the output's a one. Then draw circles around blocks of ones. A block can be one, two, or four squares on a side. Never three.

**PETE:** Never three. So it's like seating at a wedding. Nobody will do a table for three.

**CLAIRE:** Make each circle as large as you can. Use as few circles as you can. And they can overlap.

**MAGGIE:** The overlap's the same trick as before. Using one term twice.

**CLAIRE:** Then read each circle. Look at which variables stay the same all through it. Keep those. If a variable changes inside the circle, drop it, because it doesn't matter.

**DAN:** Let's see the toaster on the map.

**CLAIRE:** Think of the row where the lever's down. Across the top are bread and button. Zero-zero, zero-one, one-one, one-zero. The heater is off in the first square, and on in the next three.

**DAN:** Three in a row. And I'm not allowed three.

**CLAIRE:** So draw two circles, each with two squares, that share the one in the middle. The first covers zero-one, and one-one. In both of those, the button's a one, and the bread changes. So that circle says lever and button. The second covers one-one, and one-zero. The bread's a one, and the button changes. Lever and bread. It's the same answer, and there wasn't any algebra.

**GRAHAM:** I admit, that's rather satisfying.

**MAGGIE:** Now for the odd part. The map wraps around. The last column, one-zero, and the first column, zero-zero, differ by only one bit. So they're neighbors. A circle can go off the right side, and come back on the left. Same with the top and the bottom.

**CLAIRE:** So if you roll it up in both directions, you get the shape of a donut.

**PETE:** Finally. A map I can follow.

**CLAIRE:** The famous example's the four corners. On a map with four variables, if there are ones in all four corners, then that's a single circle of four. It leaves just two variables, both inverted.

**MAGGIE:** In an exam, if you see a one sitting alone in a corner, go and check the other corners before you circle it.

**DAN:** And the don't cares?

**CLAIRE:** They're a gift. Suppose that some combination can never happen, so you don't mind what the output would be. You put an X in that square. If it helps you to make a bigger circle, then treat it as a one. If it doesn't, leave it out.

**MAGGIE:** Take a digit display. It gets four bits, and four bits can count to fifteen. But if you only ever send it zero to nine, then six of the squares are free. Just be sure about "never." Maggie's bad day. The input that can't happen will turn up one Tuesday, and your circuit's going to do something.

**GRAHAM:** I've made a decent living out of inputs that couldn't happen.

**DAN:** How far do these maps go?

**CLAIRE:** Three or four variables, comfortably. Beyond that, it's software. But a person who's done a few by hand understands what the software's looking for.

*[chime]*

**DAN:** That's our evening. Three things to carry home. First: write one minterm for each row that's a one, and OR them. Then look for pairs that differ in a single variable, and drop it. A term can be used more than once. When you can't shrink it any more, it's prime.

**DAN:** Second: to push a bubble through a gate, change its shape, and put bubbles on the other side. Two on a wire will cancel. AND then OR is the same as NAND then NAND. X in a circuit's an alarm, X in a table is a shrug, and Z is the cat. Floating is not zero.

**DAN:** Third: the map. Zero-zero, zero-one, one-one, one-zero. Circle blocks of one, two, or four. As large as possible, and as few as possible. Go around the edges, check the corners, and keep only what stays the same.

**PETE:** Progress report. My heater's down to three gates. It was going to be four, but I saw the neighbor with the pencil.

**DAN:** Next time: we've been pretending that all of this happens at once. It doesn't. Goodnight, Graham.

**GRAHAM:** Bye.
