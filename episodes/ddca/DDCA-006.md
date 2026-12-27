# DDCA-006 — Describing Hardware in Words

- **Topic:** Digital Design and Computer Architecture, episode 6
- **Audio:** `audio/ddca/DDCA-006.mp3`
- **Sources:** [`sources/ddca/DDCA-006.md`](../../sources/ddca/DDCA-006.md)
- **Panel:** Dan (host), Claire, Maggie, Graham, Pete

## Learning objectives
1. Say what an HDL is for, and tell simulation from synthesis.
2. Compare SystemVerilog and VHDL at a high level, and behavioral with structural style.
3. Recognize the idioms for combinational logic, a mux, and a register.
4. Explain why statement order doesn't matter between concurrent assignments.
5. Choose between blocking and nonblocking assignment, and avoid accidental latches.

## Show notes
- **HDL:** a description of hardware, not a list of steps. Sketch the blocks first.
- **Simulation:** apply inputs, check outputs. **Synthesis:** turn the text into gates (a netlist). Not everything that simulates can be synthesized.
- **SystemVerilog:** began as Verilog (1984); an IEEE standard from 1995. **VHDL:** from the US Department of Defense (1981); IEEE standard in 1987; more verbose. Learn one and the other follows.
- **Behavioral:** what it does. **Structural:** how it's wired from smaller modules.

```systemverilog
// combinational: the heater from episode 2
module heater(input  logic lever, bread, manual,
              output logic heat);
  assign heat = lever & (bread | manual);
endmodule

// a 2:1 mux
assign y = s ? d1 : d0;

// a register with asynchronous reset
always_ff @(posedge clk, posedge reset)
  if (reset) q <= 4'b0;
  else       q <= d;

// a synchronizer: two flip-flops
always_ff @(posedge clk) begin
  n1 <= d;
  q  <= n1;
end
```

- **Numbers:** `4'b1010` = size, base, value. `z` = floating, `x` = unknown.
- **Nonblocking `<=`:** all right-hand sides are read first, then everything updates together. **Blocking `=`:** one after another, like software.
- **The synchronizer written with `=`** in the same order collapses into one flip-flop.
- **House rules:** (1) registers: `always_ff` with `<=`. (2) simple combinational logic: `assign`. (3) complicated combinational logic: `always_comb` with `=`. (4) never assign the same signal in two places.
- **Accidental latch:** if a combinational block doesn't give an output a value in every case, the tool has to remember the old one. Cover every case, use `default`, or set a value at the top.

## Script
**DAN:** I was once asked to describe a house to a man who meant to build it. I started at the front door. "You go in," I said, "and then you turn left, and then there's the stair." He put down his pencil. He said, "You're telling me how to walk around in it. I need to know what's there." I hadn't realized, until then, that those were two different things. A walk happens in order. A house is all there at once.

**DAN:** Welcome back to The Panel. I'm Dan. Digital Design and Computer Architecture, episode six: Describing Hardware in Words. Claire.

**CLAIRE:** Good evening. That story's the most important thing I'll say all night, and you've already said it.

**DAN:** Maggie.

**MAGGIE:** If you can program, tonight's going to feel familiar. That's the danger.

**DAN:** Graham.

**GRAHAM:** I've read specifications all my life. I look forward to one that turns into something.

**DAN:** And Pete.

**PETE:** I tried describing my toaster in words. It came out as a complaint.

**DAN:** Three topics. First, what a hardware description language is, and the two things that you do with it. Second, the phrases that you'll use every day. And third, two traps that catch nearly everyone, once.

*[chime]*

**DAN:** In the drafting office where my father worked, there were forty men at forty tables, and each one drew by hand. If the customer wanted the window moved, they drew it again. One day a man came through with a machine, and they all stood around, and no one spoke. My father said that the thing he minded wasn't losing the drawing. It was finding out how little of the work had been the drawing. Claire.

**CLAIRE:** The same thing happened with chips. For years, people drew every gate. By the nineteen nineties, they'd found out that they got far more done if they wrote down what the logic should do, and let a program find the gates. The language for that is called a hardware description language. H-D-L.

**DAN:** And there are two of them.

**CLAIRE:** Two main ones. SystemVerilog, and V-H-D-L. SystemVerilog grew out of Verilog, which a company made in nineteen eighty-four, for simulation. V-H-D-L came out of the Department of Defense, a few years earlier.

**GRAHAM:** I've read about this one. The V stands for V-H-S-I-C, which stands for Very High Speed Integrated Circuit. It's an acronym with another acronym inside of it.

**PETE:** That's how you know that the government was there.

**MAGGIE:** V-H-D-L makes you say more. SystemVerilog lets you say less, and it lets you get away with more. The ideas are the same. The authors put the two side by side, all the way through. Pick one, and you'll read the other within a week. Which one? Whichever they use where you're going to work.

**DAN:** And what do you do with it, once you've written it?

**CLAIRE:** Two things. Simulation, and synthesis. In simulation, you give the design some inputs, and you check what comes out. It's how you find mistakes, before you've spent any money. In synthesis, a tool reads your text, and turns it into real gates and wires. The list it makes is called a netlist.

**MAGGIE:** And not everything that simulates can be built. You can write "print a message," or "wait for ten nanoseconds," and the simulator's perfectly happy. There's no gate that prints a message.

**CLAIRE:** So you keep to a part of the language that you know can turn into hardware.

**GRAHAM:** What does a mistake cost, if you miss it?

**CLAIRE:** For a modern chip, a fix can cost over a million dollars, and several months. And the famous one is much worse. In the nineteen nineties, one processor had a flaw in how it divided. The recall cost four hundred and seventy-five million.

**GRAHAM:** So it wasn't very good at division, but it was superb at subtraction.

**PETE:** Hey. That's my chair.

**DAN:** Claire, you said the house was the most important thing.

**CLAIRE:** The commonest beginner's mistake is to think that you're writing a program. You aren't telling a machine what to do next. You're describing a thing, and every part of it is there all the time, all working at once.

**MAGGIE:** So draw it first. On paper, with boxes. This is a register, this is some logic, this is a state machine. Then write down what you drew. If you can't picture the hardware, you won't like what the tool builds for you.

*[chime]*

**DAN:** When I learned a little Italian, for a trip, my teacher wouldn't give me any grammar. She gave me phrases. "The bill, please." "Where is the train?" "This is not my suitcase." She said that nobody had ever missed a train for the want of a subjunctive. In three weeks I could manage a whole day, as long as it was a day that involved trains, and suitcases. Claire.

**CLAIRE:** The authors teach it in the same way. They call the phrases idioms. There's a standard way to say each kind of hardware, and the tool recognizes it. If you invent your own way, it might simulate, and still build the wrong thing.

**DAN:** Then teach me to order dinner.

**CLAIRE:** First, everything's in a module. It's a box, with a name, and a list of what goes in, and what comes out.

**MAGGIE:** There are two styles for what's inside the box. Behavioral: you say what it does. Structural: you say which smaller boxes are in it, and how they're wired up. You'll use both. Structural is just hierarchy again.

**CLAIRE:** Now, the phrases. Simple logic: assign. Assign heat, equals, lever, and, bread or manual. That one line is the circuit we worked so hard on in episode two. And you don't have to simplify it. The tool does the Karnaugh map for you.

**PETE:** I spent a week on those donuts.

**CLAIRE:** Second phrase, a choice. There's a question mark that means: if the select's one, take this, or else take that. And what hardware is that?

**PETE:** It's the signalman. It's a mux.

**CLAIRE:** It is. Whenever you write a choice, picture a mux. And the third phrase is the register. Always, at the positive edge of the clock, Q gets D. That's a flip-flop. It's nearly the same sentence that I made you memorize.

**MAGGIE:** Copies D to Q on the rising edge, and remembers at all other times. The "remembers" part is automatic. If you don't say what happens, it keeps what it had.

**CLAIRE:** To add a reset, you say: if reset, Q gets zero. Otherwise Q gets D. And if you want the reset to act immediately, you add it to the list of things that it listens for.

**MAGGIE:** That's the whole difference between synchronous and asynchronous reset. Is the reset in the list, or not. One word.

**DAN:** What about the order that I write them in?

**CLAIRE:** If you've got several assign statements, the order doesn't matter. They're all true, all the time. If I say that A is B plus one, and then on the line below I say what B is, that's fine.

**MAGGIE:** And that's where programmers get a cold feeling. In a program, line two happens after line one. Here, line two is just another wire.

**GRAHAM:** I find it restful. It's like a list of house rules, and not a list of chores.

**CLAIRE:** One small thing about numbers. You usually write the size first, then the base, and then the value. Four bits, binary, one-zero-one-zero. Because in hardware, you can't be vague about how wide something is. Every bit's a wire, and somebody has to pay for it.

**DAN:** And our two letters, from the party line?

**CLAIRE:** They're in there. Z means floating. And X means that the simulator doesn't know. When your simulation starts, and you haven't reset anything, every register shows an X.

**MAGGIE:** And X spreads. One unknown goes into an adder, and the whole answer's unknown. The first time you run a simulation, and it's nothing but red X's, don't panic. You forgot to press reset.

*[chime]*

**DAN:** In our school there was a game at the end of the year, where each child passed a gift to the one on the right. If the teacher blew a whistle, and everyone passed at once, then every child ended up with something new. But one year she had us do it one at a time, starting at the left. The first child gave his gift to the second. And the second, who now had only that in his hands, passed it on to the third. You can see where it's going. Only one gift went all the way around, and twenty children cried. Claire.

**CLAIRE:** That's the first trap, and it's the hardest thing in this chapter. There are two kinds of assignment. One's written with an equals sign. That's called blocking. It goes in order, one line after another, and each line sees what the last one did. The other's written with a small arrow. It's called nonblocking. Everyone looks first. And then they all change at once.

**DAN:** The whistle.

**CLAIRE:** The whistle. Now take the synchronizer from last week. Two flip-flops in a row. You write: the middle gets D, and Q gets the middle. With the arrow, on each tick, the middle takes the new D. And Q takes the old middle. There are two flip-flops. It's correct.

**MAGGIE:** Now change the arrows to equals signs. The middle becomes D. And then Q becomes the middle, but the middle's already D. So Q becomes D in a single tick. One of your flip-flops has vanished.

**GRAHAM:** So the waiting room's gone.

**MAGGIE:** The waiting room's gone, and your code still looks right. It'll probably even pass a simple test.

**PETE:** All of that from an equals sign. In my house, that'd be the wrong kind of milk.

**DAN:** So how do I choose?

**CLAIRE:** There are four rules, and you can put them on the wall. One: for registers, use always-F-F, and the arrow. Two: for simple logic, use assign. Three: for complicated logic, use always-comb, and the equals sign. Four: don't assign the same signal in two different places.

**MAGGIE:** Arrow for registers. Equals for logic. One owner for each signal. That'll get you through nearly everything.

**CLAIRE:** And the second trap's an accidental latch. Suppose that you're describing plain logic. You say, if the lever's down, the light's on. And you stop there.

**DAN:** It seems clear enough.

**CLAIRE:** What's the light if the lever's up?

**DAN:** Off. Surely.

**CLAIRE:** You didn't say that. And the rule is that if you don't say, it keeps the old value. So the tool has to remember the old value. And to remember, it needs memory. It gives you a latch. You asked for logic, and you've got a light that turns on, and never goes off.

**MAGGIE:** So cover every case. Every if has an else. Every case statement has a default. Or, put a safe value at the top of the block, and change it further down when you need to. And read your warnings. If the tool says "inferred latch," and you weren't expecting one, stop right there.

**GRAHAM:** In my trade, it's the form that has a box for "yes," and nothing for "no." And ten years later there are four hundred people in the system, and nobody can say why.

**PETE:** So if you don't say what happens, it just keeps on doing what it did before. That's not a latch, that's my uncle on the couch.

**DAN:** And if I'm careful, may I use latches on purpose?

**CLAIRE:** You may. But most modern designs use flip-flops nearly everywhere. If you really want a latch, there's an idiom for that too, so that everyone can see you meant it.

*[chime]*

**DAN:** That's our evening. Three things to carry home. First: you're describing a house, and not a walk through it. Everything's there at once. Simulation finds your mistakes, and synthesis turns your words into gates. And draw it before you write it.

**DAN:** Second: learn the phrases. Assign is plain logic. A question mark is the signalman. And "at the rising edge, Q gets D" is a register. If you use the usual phrase, you'll get the usual hardware.

**DAN:** Third: two traps. Arrow for registers, so everyone passes the gift on the whistle. Equals for logic. One owner for each signal. And say what happens in every case, or you'll get a latch that you never asked for.

**PETE:** Progress report. My toaster is now eleven lines long. It's the shortest thing I've ever written, and the only one that gets warm.

**DAN:** Next time, we write down the porter's card, and then we hire someone to try and break it. Goodnight, Graham.

**GRAHAM:** Goodnight. Default: goodnight.
