# DDCA-003 — The Time It Takes

- **Topic:** Digital Design and Computer Architecture, episode 3
- **Audio:** `audio/ddca/DDCA-003.mp3`
- **Sources:** [`sources/ddca/DDCA-003.md`](../../sources/ddca/DDCA-003.md)
- **Panel:** Dan (host), Claire, Maggie, Graham, Pete

## Learning objectives
1. Use a multiplexer as a lookup table for any logic function, and halve its size with the last input.
2. Build logic from a decoder and an OR gate.
3. Define propagation delay and contamination delay, and find the critical path and the short path.
4. Explain why a circuit may be data-critical or control-critical.
5. Explain what a glitch is, find one on a K-map, and say when it matters.

## Show notes
- **Mux as lookup table:** a 2ᴺ-input mux can do any N-input function: the inputs go to the select lines, the truth table goes on the data inputs. With the last input fed to the data side (0, 1, B, or B′), a 2ᴺ⁻¹-input mux is enough.
- **Example (XOR from a 2:1 mux):** A on the select. A = 0 → pass B. A = 1 → pass B′.
- **Decoder + OR:** each decoder output is one minterm (one-hot). OR the ones you want.
- **Propagation delay t_pd:** the longest time from an input change until the output is final. Sum along the **critical path**.
- **Contamination delay t_cd:** the shortest time from an input change until any output starts to change. Sum along the **short path**.
- **Our example:** each gate has t_pd = 50 ps and t_cd = 30 ps. The longest path has 4 gates: 200 ps. The shortest has 1 gate: 30 ps.
- **Data-critical:** data arrives last, so make the data path short. **Control-critical:** the select arrives last, so make the select path short.
- **Glitch (hazard):** one input change causes the output to change more than once.
- **Our example (the mux):** Y = S′D0 + S·D1 with D0 = D1 = 1. When S falls, S·D1 turns off at once, but S′D0 waits for the inverter. Y dips to 0 for a moment.
- **On a K-map:** the change crosses from one circle to another that doesn't overlap it. Fix: add the bridging circle, D0·D1. It's redundant logically, but it holds the output up.
- **When it matters:** usually not in synchronous designs, as long as you wait out the propagation delay before looking. Changes on several inputs at once can also glitch, and extra gates can't fix them all.

## Script
**DAN:** When I was young, there was a man on our street who set his watch by the noon whistle at the mill. And the man who blew the whistle, it came out later, set his clock by the church bell. And the sexton who rang the bell used to set his by a glance across the street, at the man with the watch. For years it all worked beautifully. Everyone agreed. Nobody ever asked how long a sound takes to cross a town.

**DAN:** Welcome back to The Panel. I'm Dan. Digital Design and Computer Architecture, episode three: The Time It Takes. Claire.

**CLAIRE:** Good evening. So far, we've talked about whether a circuit's right. Tonight we ask when it's right.

**DAN:** Maggie.

**MAGGIE:** Nothing's instant. I want that on a pillow.

**DAN:** Graham.

**GRAHAM:** I arrived early, and I've been unstable ever since.

**DAN:** And Pete.

**PETE:** The toaster has a small light on the front that says it's heating. And every time I let go of the manual button, it blinks. Just once. I've decided it's winking at me.

**MAGGIE:** It isn't winking. Hold that thought until the third topic.

**DAN:** Three topics. First, two old friends, the multiplexer and the decoder, doing a job you might not expect. Second, delay: the longest wait, and the shortest. And third, Pete's blink.

*[chime]*

**DAN:** My aunt kept a recipe box, but it wasn't in any order that a cook would recognize. It was in order of what you had in the house. Eggs and no flour, here's a card. Flour and no eggs, here's another. She never worked anything out. She'd look at the shelf, and she'd pull the card. She said that thinking was for people who hadn't prepared. Claire.

**CLAIRE:** She'd built a lookup table. And you can make one from a multiplexer. Remember that a mux has several data inputs, and a select that chooses which one goes through.

**MAGGIE:** In the last series, we called him the signalman. One man, one lever.

**CLAIRE:** Normally, the data's what varies. But turn it around. Suppose that I nail the data inputs down to fixed values, ones and zeros. And I connect my variables to the select. Now each combination of the variables picks out one fixed answer.

**DAN:** The card in the box.

**CLAIRE:** So a mux with four data inputs can do any function of two variables. For an AND, you'd nail down zero, zero, zero, one. For an OR, zero, one, one, one. The wiring stays the same. Only the cards change.

**MAGGIE:** Remember this one. In a few weeks we'll get to a chip called an F-P-G-A, and this is what's inside of it. Thousands of recipe boxes, and you get to write the cards.

**CLAIRE:** And you can halve the size, with a small trick. Put only the first variable on the select. And let the second one come in on the data side. Take exclusive or. If A is zero, then the answer's just B. If A is one, the answer is B, inverted. So a two-input mux is enough.

**GRAHAM:** So some of the cards no longer say "yes" or "no." They say "ask B."

**CLAIRE:** Exactly right. And the decoder can do it as well. A decoder takes in a number, and turns on exactly one of its outputs. It's called one-hot. Each of those outputs is a minterm. One row of the truth table.

**MAGGIE:** So if you want a function, you find the rows that are ones, and OR those wires together. Done.

**PETE:** That's a talent show. Everyone stands in a row, and one light comes on. "Contestant number five!" And then the OR gate's his family, and they'd have clapped no matter what.

**CLAIRE:** It's not the smallest way, for a single function. But if you need lots of functions of the same inputs, one decoder can serve them all. That's how a read-only memory's made.

*[chime]*

**DAN:** They used to say in the army that a column moves at the speed of its slowest mule. I believe that. But I had an uncle who'd been a scout, and he said it was the fastest man that got you into trouble. He'd arrive before anyone was expecting him, and be shot at. So there are two times to know. How soon could the first one get there. And how late could the last. Claire.

**CLAIRE:** Those are the two delays. The propagation delay is the longest. You change an input, and you ask, what's the latest that the output could still be settling? The contamination delay is the shortest. You change an input, and you ask, how soon might the output start to move?

**MAGGIE:** Propagation: when's it safe to look? Contamination: how long can I trust the old answer?

**DAN:** I like that. Would you say it again?

**MAGGIE:** Propagation: when's it safe to look? Contamination: how long can I trust the old answer?

**CLAIRE:** Every gate has both of those. They come from filling and emptying those little buckets of charge. And they vary. A hot chip is slower than a cold one. A rising signal may take longer than a falling one.

**DAN:** And with a whole circuit?

**CLAIRE:** You look for paths, from the inputs to the output. The longest one is called the critical path. Add up the propagation delays along it, and that's the delay for the whole circuit. The quickest one is called the short path. Add up the contamination delays along that.

**DAN:** Numbers, please.

**CLAIRE:** Say each gate has a propagation delay of fifty picoseconds, and a contamination delay of thirty. A picosecond's a trillionth of a second. The longest path goes through four gates. Four times fifty. Two hundred picoseconds. The shortest path goes through just one. Thirty picoseconds.

**MAGGIE:** Notice that you don't mix them. Longest path, with the slow numbers. Shortest path, with the fast numbers. You're looking for the worst case at both ends.

**GRAHAM:** So for the first thirty picoseconds, the old answer's still good. After two hundred, the new answer's good. And in between?

**MAGGIE:** In between, don't look.

**PETE:** So it's a bathroom renovation.

**DAN:** If I want it to go faster, then?

**CLAIRE:** You work on the critical path, and only that. If you speed up a gate that isn't on it, the circuit doesn't finish any sooner.

**MAGGIE:** Buying a faster horse for somebody who isn't the slowest mule.

**CLAIRE:** And there's a subtle version. Take our mux again. It's got two kinds of input: the data, and the select. You can build it in several ways, and some of them are quicker from the data, and some are quicker from the select. Which is better? It depends on which of them shows up last.

**MAGGIE:** If the data's late, you call it data-critical, and you want the short path to be on the data side. If the select's late, it's control-critical. You give the shortcut to whoever's running behind.

**GRAHAM:** Which is not how we did it at school.

**DAN:** And the wires themselves?

**CLAIRE:** We're ignoring them, for now. But on a modern chip, a long wire can take as long as the gates do. We'll come back to that at the very end of the series, when signals start to bounce.

*[chime]*

**DAN:** There's a moment, when the guard changes outside a palace, that I've always watched for. The old sentry steps away. The new one's still marching up. They practice it for months, so that there won't be a gap. And there's a gap. It's only a breath long. You'd never notice it, unless you were the sort of person who was waiting for one. Claire, tell us about Pete's light.

**CLAIRE:** Pete, what's the light connected to?

**PETE:** There's a mux. If the button's not pressed, it shows me what the automatic side is doing. If I press it, it shows me what the manual side is doing. And they were both on. Heating, and heating. So I let go of the button, and it should've gone from on, to on. And it blinked.

**CLAIRE:** That's called a glitch. One input changes, and the output changes more than once. From on, to off, to on.

**MAGGIE:** A glitch isn't a bug, though. That's the first thing. The logic's right. The answer before was right, and the answer after was right.

**DAN:** So what happened in between?

**CLAIRE:** Look inside the mux. There are two AND gates. One of them watches the first side, and the other one watches the second. And an OR puts them together. The select goes straight to one of the ANDs. But for the other, it has to be inverted first. And the inverter takes time.

**DAN:** So one of them hears the news before the other does.

**CLAIRE:** When the select falls, the first sentry hears it at once, and steps down. The second doesn't hear until the news has come through the inverter. For that one moment, neither AND is on. So the OR gives you a zero.

**GRAHAM:** The changing of the guard.

**MAGGIE:** It's about one inverter long. Pete, I doubt that you could see it. You're talking about picoseconds.

**PETE:** I'm very attentive to this toaster.

**DAN:** Can one see it coming?

**CLAIRE:** You can, on a Karnaugh map. Each circle on the map is one AND gate. If you move from one square to its neighbor, and you're still inside of the same circle, then that gate stays on the whole time, and there's no gap. But if you step out of one circle, and into another, and they don't overlap, then you're between two sentries.

**DAN:** And the cure?

**CLAIRE:** Draw one more circle, across the boundary. In this case, it means both sides are on. If automatic is on, and manual is on, then the light is on, whatever the select's doing. It doesn't depend on the select at all, so it holds steady while the others change over.

**MAGGIE:** And notice what that is. It's a gate that we'd have called a waste, last week. The map said it was redundant. We've gone and put it back in, on purpose, because the smallest circuit isn't always the best behaved.

**GRAHAM:** A third sentry, who stands there and does nothing except not leave.

**PETE:** I've been training for that role my whole life.

**DAN:** So should we do that everywhere?

**MAGGIE:** No. And this is important, because people learn about glitches, and they get frightened. Most of the time, a glitch doesn't matter. You know the propagation delay. You wait that long, and then you look. Whatever it did before that is its own business.

**CLAIRE:** And you couldn't fix all of them anyway. When two inputs change at almost the same time, you can get a glitch that no extra gate will cover. So the answer isn't to build circuits that never glitch. The answer is to build a system where nobody's looking at the wrong time.

**DAN:** And who tells them when to look?

**CLAIRE:** A clock. And that's next week.

**GRAHAM:** When would it matter, then? You did say "most of the time."

**CLAIRE:** When something's listening the whole time. If the output with the glitch is itself used as a clock, or as a reset, then one small blink is a real event. Something will act on it. So don't run those signals through ordinary logic, if you can help it.

**MAGGIE:** A light that blinks is a curiosity. A reset that blinks is a phone call at three in the morning.

*[chime]*

**DAN:** That's our evening. Three things to carry home. First: a multiplexer can be a recipe box. Put the variables on the select, and the answers on the data, and it'll do any function you like. A decoder turns on one wire for each row, and you can OR together the ones that you want.

**DAN:** Second: there are two delays. Propagation: when is it safe to look? Contamination: how long can I trust the old answer? Longest path with the slow numbers, and shortest path with the fast ones. And only work on the critical path.

**DAN:** Third: a glitch is the changing of the guard. One gate lets go before the other takes hold. You can see it on the map, between two circles that don't touch, and you can cover it with a third. But mostly, you just wait until it's settled. And never let a glitch anywhere near a clock.

**PETE:** Progress report. The light doesn't blink any more. I sort of miss it.

**DAN:** Next time, we give the toaster a memory, and a mind of its own, although not a large one. Goodnight, Graham.

**GRAHAM:** Goodnight, everyone. I'll stand here a moment longer, in case the next chap's late.
