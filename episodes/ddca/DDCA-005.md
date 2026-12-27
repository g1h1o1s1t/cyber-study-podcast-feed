# DDCA-005 — Setup, Hold, and Bad Luck

- **Topic:** Digital Design and Computer Architecture, episode 5
- **Audio:** `audio/ddca/DDCA-005.mp3`
- **Sources:** [`sources/ddca/DDCA-005.md`](../../sources/ddca/DDCA-005.md)
- **Panel:** Dan (host), Claire, Maggie, Graham, Pete

## Learning objectives
1. Define setup time, hold time, and aperture time, and state the dynamic discipline.
2. Calculate the shortest clock period from the setup constraint.
3. Check the hold constraint, and explain why a slower clock can't fix it.
4. Show how clock skew hurts both constraints.
5. Explain metastability and how a two-flip-flop synchronizer handles it.
6. Compare spatial and temporal parallelism using latency and throughput.

## Show notes
- **Setup time:** D must be steady for this long *before* the edge. **Hold time:** and for this long *after*. Together: the **aperture**. **Dynamic discipline:** inputs are stable during the aperture.
- **Setup constraint (max delay):** T_c ≥ t_pcq + t_pd + t_setup. **Sequencing overhead** = t_pcq + t_setup.
- **Hold constraint (min delay):** t_ccq + t_cd > t_hold. The clock period isn't in it.

**Our example (picoseconds).** Flip-flop: t_ccq 30, t_pcq 60, setup 40, hold 50. Gate: t_pd 50, t_cd 15. Longest path 6 gates, shortest path 1 gate.

| Check | Sum | Result |
|---|---|---|
| Setup | 60 + 6 × 50 + 40 | 400 ps → 2.5 GHz |
| Hold | 30 + 15 = 45, needs more than 50 | **violated** |
| Hold, one buffer added to the short path | 30 + 30 = 60 | passes |
| Setup with 20 ps skew | 420 ps | about 2.38 GHz |
| Hold with 20 ps skew | 60, needs more than 70 | violated again |

- **Skew:** T_c ≥ t_pcq + t_pd + t_setup + t_skew, and t_ccq + t_cd > t_hold + t_skew. Assume the worst case both times.
- **Metastability:** if D changes during the aperture, Q can hang between 0 and 1. No fixed time guarantees it's resolved, but the chance falls exponentially with waiting: every extra time constant τ divides it by about 2.7, and ten of them by about 22,000.
- **Synchronizer:** two flip-flops in a row. The first may go metastable; it has nearly a full cycle to settle before the second looks. If D changed during the aperture, the answer may be the old or the new value, but it's a clean one. Use one synchronizer per signal, then share its output.
- **Latency:** start to finish for one token. **Throughput:** tokens per unit time.

| Our kitchen: 4 min to slice, 6 min to toast | Latency | Throughput |
|---|---|---|
| One cook, one toaster | 10 min | 6 per hour |
| Spatial: two complete kitchens | 10 min | 12 per hour |
| Temporal: pipeline, 6-minute steps | 12 min | 10 per hour |
| Both | 12 min | 20 per hour |

## Script
**DAN:** Every family has one photograph where somebody moved. In ours, it's my cousin Peter, at a wedding, in nineteen sixty-one. Thirty people as still as stones, and at the end of the second row, a gray smear in a good suit. He'd only turned his head. He'd have been fine a second before, and he'd have been fine a second after. But it was the wrong moment, and so he's been a smear for sixty years. I think of him tonight with a good deal of affection.

**DAN:** Welcome back to The Panel. I'm Dan. Digital Design and Computer Architecture, episode five: Setup, Hold, and Bad Luck. Claire.

**CLAIRE:** Good evening. There'll be some arithmetic tonight, but it's only adding.

**DAN:** Maggie.

**MAGGIE:** If this is the only episode you listen to twice, that's fine. This is where the real designs go wrong.

**DAN:** Graham.

**GRAHAM:** I've been looking forward to the bad luck.

**DAN:** And Pete.

**PETE:** I pressed the lever, and the toaster did nothing. Then I pressed it again, exactly the same way, and it worked. I'd like somebody to tell me that it isn't me.

**MAGGIE:** It isn't you. Topic two.

**DAN:** Three topics. First, how fast can the clock go, and what goes wrong if it's too fast, or, stranger, if a path's too quick. Second, what happens when the outside world doesn't respect the clock. And third, how to get more done without making anything faster.

*[chime]*

**DAN:** The man who took that wedding photograph had a rule. "Be still when I lift my hand. And stay still until I put it down." Not only before the shutter. After it, too. People always forget the second half. They hear the click, and they think they're free. Claire.

**CLAIRE:** A flip-flop's a camera. It takes a picture of D, on the rising edge. And D has to hold still for a little while before the edge. That's called the setup time. And it has to hold still for a little while after. That's called the hold time. The two together are called the aperture.

**MAGGIE:** And the rule is called the dynamic discipline. Don't move during the aperture. What you do for the rest of the cycle is your own affair. Glitch all you like.

**CLAIRE:** Now picture two registers, with some logic in between them. The clock ticks. The first register puts out its new value. That goes through the logic. And it has to arrive at the second register, and be still, before the next tick.

**DAN:** So there are three things to add up.

**CLAIRE:** Three. The time it takes for the first flip-flop to put out its value. That's called the clock-to-Q delay. Then the propagation delay of the logic, along the critical path. And then the setup time of the second flip-flop. The clock period has to be at least that long.

**MAGGIE:** Clock-to-Q, plus logic, plus setup. Say it like a phone number.

**CLAIRE:** Let's use picoseconds. Clock-to-Q is sixty. There are six gates in the longest path, at fifty each, so that's three hundred. Setup's forty. All together, four hundred picoseconds. One divided by that is two and a half gigahertz. That's as fast as you can go.

**GRAHAM:** And a hundred of the four hundred was simply the flip-flops.

**MAGGIE:** Good ear. That's called the sequencing overhead. You pay it every cycle, no matter how little work you do. Keep it in mind for when we get to pipelines.

**DAN:** And if I run it faster than that?

**CLAIRE:** Then the second register takes its picture before the data's finished moving. You get my colleague's cousin.

**DAN:** My cousin.

**CLAIRE:** Your cousin. I apologize to the whole family. But there's an easy cure. Slow down the clock.

**MAGGIE:** And now the other one. The one that people forget. Hold. Suppose there's a path that's too fast. The clock ticks. The first register changes, and the new value races through, and it gets to the second register before that one's done taking its picture of the old value.

**DAN:** Someone's walked into the frame, before the hand came down.

**CLAIRE:** So this time, we want the fastest numbers. The soonest that the first flip-flop could start to change. That's thirty. Plus the contamination delay of the shortest path. There's one gate, so it's fifteen. That's forty-five. And the hold time's fifty.

**GRAHAM:** Forty-five's less than fifty.

**CLAIRE:** So it fails. The old value was meant to stay for fifty, and it was gone after forty-five.

**DAN:** Then slow down the clock.

**MAGGIE:** No! That's the whole point. Look at the sum. Thirty, plus fifteen, against fifty. Where's the clock period in that?

**DAN:** It isn't there.

**MAGGIE:** It isn't there. Everything happens around one single tick. You could run it at one tick per week, and it'd still fail. If you've got a setup problem, you can sell the chip as a slower one. If you've got a hold problem, you've got a very small paperweight.

**CLAIRE:** The fix is to make the short path longer. You add a buffer, a gate that does nothing but take up time. That adds another fifteen, so now it's sixty, and you're safe. But you have to do it before you make the chip.

**PETE:** So somewhere in there, there's a part whose whole job is to be slow. And it's essential. I'm going to have that printed on a card, for my manager.

**DAN:** What was the word for when the clock isn't the same everywhere?

**CLAIRE:** Skew. The clock is a wire, too, and it reaches some registers a little later than others. You have to assume the worst, both ways. Say the skew's twenty picoseconds. For setup, the second register might tick early, so you've lost twenty. The period's now four hundred and twenty. And for hold, the second register might tick late, so the old value has to stay for twenty more. We had sixty, and now we need more than seventy.

**MAGGIE:** So skew takes from you on both ends. That's why I told you, last week, to keep your hands off the clock.

*[chime]*

**DAN:** There was a hill, on the road to the coast, with a village on each side. A ball dropped at the top would go down to one of them or the other. But I had a friend who claimed that he once saw a ball stop there. Right at the crest. It sat, he said, and it trembled, for as long as it takes to lace up a boot. And then it made up its mind. No one believed him. I've since learned that he was only describing electronics. Claire.

**CLAIRE:** That's metastability. Remember the two brothers on the bench? Two stable states. But in between, there's a third one, where everything's perfectly balanced. If you change D right in the aperture, the flip-flop can land there. The output's stuck halfway, in the forbidden zone.

**DAN:** For how long?

**CLAIRE:** That's the uncomfortable part. There isn't a limit. You can't name a time, and promise that it'll be over by then. But the longer you wait, the less likely it is that it's still up there. And it drops very quickly.

**MAGGIE:** Exponentially. Every little bit of waiting cuts the odds by almost a factor of three. Wait ten of those, and you've cut them by about twenty-two thousand.

**GRAHAM:** So it isn't "never." It's "not in your lifetime, probably."

**MAGGIE:** And for a phone, that's fine. For a pacemaker, you want a few more zeros. You choose how rare.

**DAN:** But why would D ever change at the wrong time? We've just spent ten minutes making sure it doesn't.

**CLAIRE:** Inside the chip, yes. But the outside world hasn't got your clock. Somebody presses a button.

**PETE:** It was me. I was the bad luck.

**MAGGIE:** You were an asynchronous input. We've all been one.

**CLAIRE:** So this is what you do. It's called a synchronizer. You take two flip-flops, in a row, with nothing in between. The button goes to the first one. Now and then, it'll go metastable. Let it. It's got nearly a whole clock cycle to roll down one side of the hill or the other. And then the second one takes its picture.

**GRAHAM:** A waiting room. You let the visitor calm down before you bring them in to see anybody.

**MAGGIE:** Keep that. It's a waiting room. And it's one waiting room for each visitor. Here's the classic mistake. You take the button, and you wire it to two different places in your design. And each of them has its own synchronizer. And on one bad press, the first one decides it's a one, and the second one decides it's a zero.

**CLAIRE:** Because if the button moved during the aperture, either answer's acceptable. A synchronizer promises that you'll get a clean answer. It doesn't promise which one.

**MAGGIE:** So now half of the toaster thinks it's toasting, and the other half doesn't. Synchronize once. Then share the result.

**PETE:** And that's why it did nothing the first time?

**CLAIRE:** It could be. It might simply have caught the old value, and then you let go of the lever before the next tick. More likely, you had no synchronizer.

**PETE:** I had a sticker that said "press firmly."

*[chime]*

**DAN:** My sister-in-law once promised breakfast to an entire hiking club. She had one knife and one toaster, and what she had in place of a plan was optimism. By the third guest, she'd sat down on the step outside with her apron over her head. And her neighbor, who was a practical man, looked in, and said, "You don't need to be quicker, Ruth. You need a second pair of hands, or you need to stop waiting for the toaster." Claire.

**CLAIRE:** Two pieces of advice, and each of them is a kind of parallelism. Let's have some terms. Latency is how long it takes for one breakfast, from start to finish. Throughput is how many breakfasts you serve in an hour.

**DAN:** Say it takes four minutes to slice a bagel and get it ready, and six minutes to toast it.

**CLAIRE:** So the latency's ten minutes. And if she does one at a time, the throughput's six an hour. Now, a second pair of hands. A second knife, and a second toaster. It's called spatial parallelism. You make a copy of the hardware. Latency's still ten minutes. Throughput is twelve.

**MAGGIE:** It works, and it costs twice as much.

**CLAIRE:** The other idea's temporal parallelism. It's also called pipelining. While the first bagel's in the toaster, you slice the second one. You've got the same knife, and the same toaster, but now neither of them is standing idle.

**DAN:** And how many is that in an hour?

**MAGGIE:** Careful. It's set by the slowest step. The toaster takes six minutes, so you get one bagel every six minutes. That's ten an hour. It isn't twelve, because the steps aren't even. The knife finishes in four, and then waits for two.

**CLAIRE:** And because everything moves in step, each bagel now takes two steps of six minutes. So the latency has gone up, from ten to twelve.

**GRAHAM:** So any given hiker waits a little longer. And the club as a whole gets fed much sooner.

**MAGGIE:** That's pipelining in one sentence. Nobody's faster, and everybody's done.

**CLAIRE:** And you can do both. Two kitchens, each with a pipeline. That's twenty an hour.

**DAN:** Is there a catch?

**CLAIRE:** Dependencies. All of this assumes that the bagels don't care about each other. If you can't start the second one until you've tasted the first, then you're back to one at a time.

**PETE:** "How was that? Too dark? I'll adjust." I ruined a brunch like that. But it was a very well informed brunch.

**MAGGIE:** In a circuit, you make a pipeline by dropping a register into the middle of the logic. Each half's shorter, so the clock can go faster. But don't forget the overhead. Every register costs you its clock-to-Q, and its setup. Slice it too thin, and it's all overhead.

*[chime]*

**DAN:** That's our evening. Three things to carry home. First: be still before the click, and stay still after. Setup is clock-to-Q, plus logic, plus setup, and it sets your clock speed. Hold is about the shortest path, and the clock's not in it. You can cure setup by slowing down. You can't cure hold that way. And skew steals from both.

**DAN:** Second: the ball can stop at the top of the hill. If the outside world comes in at the wrong moment, a flip-flop can hang between one and zero. So give it a waiting room. Two flip-flops in a row. Synchronize once, and share the answer.

**DAN:** Third: latency is one breakfast, and throughput is the whole club. You can copy the kitchen, or keep everybody busy, or both. A pipeline goes at the pace of its slowest step.

**PETE:** Progress report. The toaster has a waiting room. It's nicer than my dentist's.

**DAN:** Next time, we stop drawing gates, and begin to write them. Goodnight, Graham.

**GRAHAM:** Goodnight. Nobody move.
