# DDCA-016 — Boards, Buses, and Bills

- **Topic:** Digital Design and Computer Architecture, episode 16 (the last)
- **Audio:** `audio/ddca/DDCA-016.mp3`
- **Sources:** [`sources/ddca/DDCA-016.md`](../../sources/ddca/DDCA-016.md)
- **Panel:** Dan (host), Claire, Maggie, Graham, Pete

## Learning objectives
1. Explain why fast links moved from many slow wires to a few fast serial ones.
2. Name the everyday connections inside a PC: USB, PCI Express, DDR memory, SATA.
3. Read the lines of a data sheet that matter.
4. Say when a wire becomes a transmission line, and how to stop a reflection.
5. Compare an FPGA and an ASIC by cost, and find the break-even point.

## Show notes
- **Parallel buses** hit trouble at speed: bits arrive at different times, and noise creeps in. **Serial links** use a pair of wires carrying opposite signals; the receiver looks at the difference and recovers the clock from the data.
- **PCI Express 3.0 (the book's figures):** up to 8 Gb/s per lane; 16 lanes give about 16 GB/s each way.
- **On a data sheet, find:** supply voltage, logic levels, maximum current, delays and setup time, and the "absolute maximum ratings."

| Package | Looks like | Good for |
|---|---|---|
| DIP | two rows of legs | breadboards |
| Surface mount (QFP) | fine legs on four sides | small boards |
| BGA | a grid of solder balls underneath | hundreds of connections |

- **Signals on a board travel about 15 cm per nanosecond.** A 30 cm trace takes 2 ns.
- **Rule of thumb:** treat a wire as a transmission line when its delay is more than about 20% of the edge time. A 2 ns edge: 0.4 ns, so about 6 cm.
- **Reflection coefficient:** k = (Z_T − Z₀) ÷ (Z_T + Z₀). With Z₀ = 50 Ω: open end +1; short −1; matched 0; a 100 Ω load (ours) +1/3.
- **Cost = one-time cost + units × unit cost.** Our numbers: FPGA $20 each; ASIC $1,000,000 once, then $4 each. Break-even: 1,000,000 ÷ (20 − 4) = **62,500 units**.

## Script
**DAN:** When the bridge at Miller's Crossing was finished, the engineer walked across it by himself, very early, before the ribbon and the band. I know, because I was fishing underneath. I called up, and I asked him if it was any good. He stood there a while. And he said, "The arithmetic's good. Now it has to be a bridge."

**DAN:** Welcome to The Panel. I'm Dan. Digital Design and Computer Architecture, episode sixteen. Boards, Buses, and Bills. It's the last of the series. Claire.

**CLAIRE:** Good evening. Tonight there are no new ideas about ones and zeros. It's all about what happens when ones and zeros have to live in a box, and be paid for.

**DAN:** Maggie.

**MAGGIE:** This is where it all goes wrong for people who got top marks in the other fifteen.

**DAN:** Graham.

**GRAHAM:** I have brought a checkbook. It's ornamental.

**DAN:** And Pete.

**PETE:** I brought bread. Real bread. Nobody say anything. I don't want to jinx it.

**DAN:** Three topics, one last time. First, how the big pieces talk to each other. Second, what a wire really is. And third, the bill.

*[chime]*

**DAN:** We once moved a piano up four flights, with eight men. The trouble wasn't the weight. It was the corners. Eight men can't turn a corner together. In the end, one fellow took it up by himself, in pieces, running. He was faster than the eight of us. Claire, I've never known what to do with that story.

**CLAIRE:** I've been waiting for it. In the old computers, if you wanted to move a lot of data, you used a lot of wires. Thirty-two of them, side by side. It's called a parallel bus. And it worked, until it got quick. Because the bits on thirty-two different wires don't all arrive at the same moment. So you've got to wait for the slowest, at every corner.

**DAN:** Eight men on the stairs.

**CLAIRE:** So the modern ones went the other way. They use only one pair of wires, and they run. It's serial, like the UART, but it goes billions of bits a second. There's no clock wire. The receiver works out the clock from the changes in the data.

**MAGGIE:** Why a pair, though? One wire carries the signal, and the other one carries its opposite. And the far end only looks at the difference. So if there's some noise, it hits both wires the same, and when you subtract, it's gone.

**PETE:** So that's how my sisters tell me what happened. If they're both upset, I ignore it. I only listen to the difference.

**DAN:** And what are these things called? What would I see, if I opened one up?

**CLAIRE:** On the outside, U-S-B. Before that, if you wanted to add something to your computer, you had to open the case, and move some little jumpers, and find the right cable, and set the speed. U-S-B made it one plug, that carries the power as well, and the machine asks the gadget, "Who are you?"

**MAGGIE:** One plug, that never goes in the first time.

**CLAIRE:** Inside, there's P-C-I Express. That's for graphics cards, and other hungry things. It's made out of lanes. Each lane's a serial link in each direction. If you want more, you use more lanes. The authors talk about sixteen lanes giving you sixteen gigabytes a second.

**DAN:** And the memory?

**CLAIRE:** That's still a parallel bus. It's called D-D-R, for double data rate. It moves data on the clock's way up, and on its way down as well. It's just about the last one of the eight-men-on-the-stairs kind. The board designers have to make all of the wires the same length. If you look at one, you'll see some of them wiggle.

**DAN:** I've seen that. I thought it was decoration.

**CLAIRE:** It's a wire taking the long way round, so it won't be early.

**GRAHAM:** I do that with parties.

**MAGGIE:** And then a drive has its own cable, called S-A-T-A. It used to be a ribbon as wide as your hand, with eighty wires. Now it's a little thing with seven. It's always the same story. Fewer wires, and run faster.

*[chime]*

**DAN:** When I was about nine, I shouted across the quarry, and somebody shouted back. I was very taken with it. I went every day for a week. My mother finally told me what it was. I remember that I was angry with the quarry. I'd been having a conversation. Claire.

**CLAIRE:** Hold on to that quarry. I'm going to need it in a minute. First, let me tell you how you'd put something together. The simplest way is a breadboard. It's a plastic block that's full of holes, and you push the chips and wires in.

**PETE:** Everything I've said for sixteen weeks has led up to the word "breadboard," and I'm too emotional to make the joke.

**GRAHAM:** Take your time.

**CLAIRE:** Then, when it works, you have a real board made. It's thin layers of copper and fiberglass, pressed together. The wires are printed onto it. And there's often a whole sheet of copper just for ground, and another one for power.

**MAGGIE:** And before you connect anything to anything, you read the data sheet. It's thirty pages, and it looks like it was written to keep you out. But you only need about five lines. What voltage does it want? What does it count as a one, and as a zero? How much current can it push? How slow is it? And there's a box called "absolute maximum ratings."

**DAN:** Those are what you aim for?

**MAGGIE:** Those are what kills it. People see "maximum," and they think it's a goal. It's an obituary.

**CLAIRE:** And check that the pieces speak the same language. If one chip's running at five volts, and another at three point three, does this one's "one" count as a one over there? It's the gap at the dock. Episode one, noise margins. It's come all the way back round.

**DAN:** And the quarry?

**CLAIRE:** Now the quarry. All the way through, we've drawn a wire as a line, and we've said that both ends are the same. That isn't true. A signal's got to travel. On a board, it goes about fifteen centimeters in a nanosecond. So along a foot of wire, it takes two nanoseconds. And at two gigahertz, that's four whole ticks of the clock.

**DAN:** So you've got four different bits, on one wire, at one time?

**CLAIRE:** Like trains. And when the front of a signal gets to the far end, if what's there doesn't match the wire, some of it bounces. It comes back. You've shouted, and the quarry's answered.

**MAGGIE:** Then it gets back to you, and it bounces again. So the other end sees a one, and then a sort of a dip, and then another one. If that's your clock wire, you've just been ticked twice.

**PETE:** That's the glitch!

**MAGGIE:** It's a glitch, and there's no gate that did it. You could stare at your logic for a month.

**DAN:** And what makes it match?

**CLAIRE:** Every wire's got a number, called its characteristic impedance. On a board it's typically fifty ohms, or a bit more. If you put a resistor with that same number at the end, the signal goes into it, and it never comes back. It thinks the wire's gone on forever.

**DAN:** So you hang a curtain on the quarry wall.

**CLAIRE:** You hang a curtain on the quarry wall. That's called termination. And you can put a number on the echo. It's the difference between the two, over the sum. If the end's wide open, the echo's as big as the shout. If they match, it's nothing. If the end's a hundred ohms and the wire's fifty, you get fifty over a hundred and fifty. A third of it comes back.

**MAGGIE:** But you don't have to worry about it for every wire. If the wire's short, the echo's back before you've finished shouting, and nobody hears it. So the rule is, look at how sharp the edge is. If the trip down the wire takes more than about a fifth of the edge, then treat it as a quarry.

**CLAIRE:** So for an edge that takes ten nanoseconds, it's a foot. For an edge that takes two, it's six centimeters. That's about as long as your finger.

**GRAHAM:** So it doesn't depend on how fast the clock is.

**MAGGIE:** Graham! No, it doesn't. It's the edge. You can have a clock that ticks once a second, and if the edge is sharp, it'll still echo. People get that wrong with twenty years' experience.

**GRAHAM:** I'll sit quietly now.

*[chime]*

**DAN:** The fellow who built our house kept two sets of books. My father caught him at it, and he wasn't even ashamed. He said, "This one's what it cost me to know how. And this one's what it costs me to do it again." My father said that it was the most honest thing any builder had ever told him. Claire. The bill.

**CLAIRE:** He's got it exactly. There are two kinds of cost. There's what you pay once. That's the engineers, and the masks, and the tests. It's called non-recurring. And then there's what you pay for each one you make.

**MAGGIE:** Rent the actor, or raise a duchess.

**CLAIRE:** So let's do the sum. These are our own numbers. Suppose the F-P-G-A costs twenty dollars, for each toaster, and nothing to set up. Suppose that our own chip, the A-SIC, would cost a million dollars to get going. But then they're only four dollars each.

**DAN:** Four's a lot better than twenty.

**CLAIRE:** You save sixteen, every time. So how many times do you need to save sixteen dollars, to get your million back?

**MAGGIE:** Sixty-two thousand, five hundred.

**CLAIRE:** So below that, use the F-P-G-A. Above it, make your own.

**PETE:** I'm making one.

**MAGGIE:** Then your chip would cost a million and four dollars.

**PETE:** It would be very good toast.

**DAN:** And is there anything simpler, for a man who's making one?

**CLAIRE:** There is. The microcontroller, from last time. They're a dollar or two, and you write some C. For most things, start there. If it's not fast enough, or you've got to do a lot of things at exactly the same time, use an F-P-G-A. And if you're going to sell a million of them, then you make a chip. And there are still little chips you can buy with four gates in them, for pennies, to join up all the rest.

**MAGGIE:** And the cost that nobody writes down is being late. If the duchess takes eighteen months to raise, and the show opens in six, it doesn't matter how good she is.

**GRAHAM:** And the cost of the bread?

**PETE:** Can I do it now?

**DAN:** I think that you'd better.

*[chime]*

**DAN:** For the people listening. Pete has put a toaster on the table. It isn't a handsome toaster. Claire, would you tell us what's about to happen in there?

**CLAIRE:** He's going to press the lever. A real, messy, bouncing lever. It goes through two flip-flops, in the waiting room, so nobody downstream ever sees it undecided. Then the state machine goes from idle to toasting.

**MAGGIE:** It checks that there's bread. I made him add that.

**CLAIRE:** The program reads your order, from its little memory. It writes a number to an address. The address isn't memory. It's a pin. The pin turns on a big transistor, and the wires get hot. On, and off, so many times a second. The timer's counting. And every single part of that's made out of switches, that are made out of sand.

**DAN:** Go on, Pete.

**PETE:** Here goes. Lever.

**GRAHAM:** It's humming.

**PETE:** It always hums. That's how you know it likes you.

**DAN:** While we wait. I'd like to go around the table. We've been sixteen evenings at it. What'll you each keep? Maggie.

**MAGGIE:** Clock-to-Q, plus logic, plus setup. It was in the counter, and the F-P-G-A, and the processor. If you only remember one line, have that. And do the whole sum, before you say something's faster.

**DAN:** Claire.

**CLAIRE:** That it's the same few ideas, all the way up. A mux is a signalman, and a processor's a yard full of signalmen. Two inverters in a loop is one bit, and a cache is a million of them. You never have to hold the whole thing in your head. You only have to trust the level below, and keep your promises to the one above.

**DAN:** Graham?

**GRAHAM:** That a great many clever people have worked for seventy years, so that a machine can say "yes" or "no," and mean it. I had thought that was easy. I shall be kinder to the toaster.

**DAN:** Pete.

**PETE:** I'll keep the toaster.

**DAN:** I'll tell you mine. It's the man in the gray coat, behind the brass doors. Who didn't know anybody, and only knew the numbers. I thought it was sad, back then. But somebody built that wall, you know. Somebody sat down, and worked out where every door should go, so that a boy's letter would get to his grandmother. The machine doesn't know who we are. But the people who built it had us in mind.

**PETE:** Dan. Dan! It's popped.

**DAN:** Well, look at that.

**CLAIRE:** It's golden! Pete, it's perfect.

**MAGGIE:** Both sides. I checked. It passes.

**PETE:** Final progress report. I have toast.

**GRAHAM:** May I?

**PETE:** It's yours. You're a medium. It remembered.

**DAN:** Three things to carry home, then, for the last time. First: a few wires, running, beat a crowd on the stairs. Second: a wire's a quarry. If the edge is sharp and the wire's long, hang a curtain at the end. And third: know what you pay once, and know what you pay every time.

**DAN:** That's Digital Design and Computer Architecture. From Claire, and Maggie, and Pete, and me, thank you for sitting up with us. Goodnight, Graham.

**GRAHAM:** Goodnight, Dan. Goodnight, everyone. Would somebody pass the butter?
