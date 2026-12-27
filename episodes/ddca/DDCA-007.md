# DDCA-007 — State Machines and Testbenches

- **Topic:** Digital Design and Computer Architecture, episode 7
- **Audio:** `audio/ddca/DDCA-007.mp3`
- **Sources:** [`sources/ddca/DDCA-007.md`](../../sources/ddca/DDCA-007.md)
- **Panel:** Dan (host), Claire, Maggie, Graham, Pete

## Learning objectives
1. Write a finite state machine in an HDL as three separate parts.
2. Change a Moore output into a Mealy output, and say what changes in the hardware.
3. Use parameters to make one module serve many sizes.
4. Describe three levels of testbench: stimulus only, self-checking, and test vectors.
5. Explain why exhaustive testing fails, and what to test instead.

## Show notes
- **An FSM in three parts:** (1) state register, (2) next-state logic, (3) output logic.

```systemverilog
module toaster(input  logic clk, reset, lever, done,
               output logic heat, pop);
  typedef enum logic [1:0] {IDLE, TOAST, POP} statetype;
  statetype state, nextstate;

  // 1. state register
  always_ff @(posedge clk, posedge reset)
    if (reset) state <= IDLE;
    else       state <= nextstate;

  // 2. next-state logic
  always_comb
    case (state)
      IDLE:    nextstate = lever ? TOAST : IDLE;
      TOAST:   nextstate = done  ? POP   : TOAST;
      POP:     nextstate = IDLE;
      default: nextstate = IDLE;
    endcase

  // 3. output logic (Moore: state only)
  assign heat = (state == TOAST);
  assign pop  = (state == POP);
endmodule
```

- **Mealy version:** put an input in the output line, e.g. `assign heat = (state == TOAST) & ~done;`
- **Enumerated states** let you name them and leave the encoding to the tool.
- **`default`** covers the bit patterns you don't use (here, 11).
- **Parameters:** `module mux2 #(parameter width = 8) (...)`. Same design, any width. Generate loops build repeated structure.
- **Testbench:** a module with no inputs or outputs that wraps the **device under test (DUT)**. Simulation only.
  1. *Stimulus:* apply inputs, and a person reads the waveforms.
  2. *Self-checking:* the testbench compares outputs with the expected values and complains.
  3. *Test vectors:* inputs and expected outputs live in a file; the testbench loops through it. Apply on one clock edge, check on the other.
- **Exhaustive testing:** 3 inputs = 8 cases. Two 32-bit numbers = 2⁶⁴ cases; at a billion a second, about 585 years. Pick corner cases instead: zero, one, all ones, largest, smallest, and the values just either side.
- **Where the expected answers come from matters.** If they come from your own circuit, you've only tested that it agrees with itself.

## Script
**DAN:** There was a locksmith in our town who tested every lock he sold by handing it to his daughter. She was nine. He would say, "This one can't be opened." And he'd go and have his lunch. He told my father that he had learned more from her than he had from his master, because his master had always known what the lock was supposed to do.

**DAN:** Welcome back to The Panel. I'm Dan. Digital Design and Computer Architecture, episode seven: State Machines and Testbenches. Claire.

**CLAIRE:** Good evening. Last time we learned the phrases. Tonight we'll write a whole paragraph.

**DAN:** Maggie.

**MAGGIE:** And then I get to break it. I've been looking forward to this since episode one.

**DAN:** Graham.

**GRAHAM:** I'm told that I'm to play the nine-year-old.

**DAN:** And Pete.

**PETE:** I tested the toaster myself. I pressed the lever, and there was toast. So we're done here, right?

**MAGGIE:** Oh, Pete.

**DAN:** Three topics. First, writing the porter's card in a hardware language. Second, building one design that comes in any size. And third, the testbench: how to hire a nine-year-old.

*[chime]*

**DAN:** You'll remember our night porter, and his index card. When he retired, they asked him to write it all out properly, for the next man. He took a week over it. And what he brought them was three cards. The first said, "This is how you know what the word is now." The second said, "This is how you choose the next word." And the third said, "This is what you do, under each word." They asked why he had split it up. He said, "Because they go wrong on different nights." Claire.

**CLAIRE:** Those are the three parts of every state machine, and you should write them as three separate pieces. One: the state register. It's a flip-flop with a reset. On each clock edge, the state becomes the next state. That's all it does.

**MAGGIE:** That's an always-F-F, with the arrow.

**CLAIRE:** Two: the next-state logic. It's plain combinational logic. You write it as a case statement, with one line for every state. In idle, if the lever's down, go to toasting. Otherwise, stay in idle.

**MAGGIE:** Always-comb, with the equals sign. And notice "otherwise, stay in idle." You have to say it. If you leave it out, you've got yourself a latch.

**CLAIRE:** And three: the output logic. Heat's on when the state is toasting. Pop's on when the state is popping. That's two assign statements.

**DAN:** So that's the drawing from episode four, turned into words.

**CLAIRE:** It's exactly the drawing. If someone handed you this code, you could draw the circles and arrows from it. And if someone handed you the circles and arrows, you could write this code. Going back and forth between them is a very good exercise.

**PETE:** Do I still have to choose the numbers for the states?

**CLAIRE:** No. You can give them names. Idle, toast, pop. The tool can choose the encoding for you, binary or one-hot, whichever comes out better.

**GRAHAM:** So the thing that we argued about in episode four, someone else will decide.

**MAGGIE:** But you'll know what it's deciding. Now here's a small question. We've got three states, in two bits. How many patterns do two bits have?

**DAN:** Four.

**MAGGIE:** So there's a fourth one, that isn't on the card. What does the toaster do if it wakes up in that one?

**PETE:** It says, "Who am I? What's bread?"

**MAGGIE:** That's more or less it. So you put in a default. If the state's anything that I haven't named, go to idle. Sometimes the tool will tell you that it can't happen. But a burst of noise, or a bad reset, hasn't read the tool's report.

**DAN:** And if I'd rather have a Mealy machine?

**CLAIRE:** Then you change a single line. In the output logic, you let it look at the inputs too. Heat's on when the state is toasting, and the timer isn't done. The heat goes off as soon as the timer rings, and it doesn't wait for the next tick.

**MAGGIE:** It's one small phrase in the code. But the hardware's different. Now there's a wire going straight from an input to an output, without any register in between. So if the timer glitches, the heat glitches. That's the price for being quick.

*[chime]*

**DAN:** A tailor I knew kept only one pattern for a waistcoat. Just one. It was cut from brown paper, and it hung on a nail, and where another man's pattern would have had numbers, his had letters. "C is the chest," he'd say. "W is the waist. You tell me what they are, and I'll tell you how much cloth." He'd cut for boys, and he'd cut for a man who played the tuba, all from the one sheet of paper. Claire.

**CLAIRE:** It's called a parameterized module. Suppose you've designed a mux that's eight bits wide. Then somebody needs one that's thirty-two bits wide. You could copy it, and change the numbers. But then you have two to look after. So instead, you write the width as a letter.

**DAN:** And give the number later.

**CLAIRE:** When you use it. You can put in a default, say eight. And then, each time you place one in your design, you may ask for another size. Twelve. Thirty-two. It's the same paper pattern.

**MAGGIE:** That's regularity again, from the first night. One thing to design, one thing to test, and one thing to fix.

**CLAIRE:** You can go further. There's a way to write a loop that builds hardware. It's called a generate statement. You say, for every bit, from zero up to the width, place a gate here, and wire it to the one before.

**DAN:** A loop. So it does happen in order?

**CLAIRE:** I'm glad that you asked. No. It's a loop that runs when the hardware's being built, and not when it's running. When it's done, you've got a row of gates, and they're all there at once.

**MAGGIE:** It's the difference between a recipe that says, "stir ten times," and a blueprint that says, "ten windows."

**GRAHAM:** I've lived in a house where they took it for the recipe. One window. Very well stirred.

**PETE:** So I can have a toaster with a parameter for how many slots. Default, two. My cousin's family, eight.

**CLAIRE:** That's just what it's for.

**MAGGIE:** But a warning. Test it at more than one size. A design that works for eight will sometimes fail at one, because there isn't any "one before."

**DAN:** The boy, and the man with the tuba.

*[chime]*

**DAN:** When the bridge was finished, the engineer didn't walk across it. He'd built it, and he knew just where to put his feet. He sent for a herd of cattle. They were brought down in the early morning, and they went over in no order at all, and some of them stopped in the middle, and leaned. He watched from the bank with a notebook. He said he wouldn't have trusted a bridge that had been crossed only by engineers. Claire.

**CLAIRE:** The herd of cattle is called a testbench. It's another module, written in the same language, but it isn't hardware, and it'll never be built. It has no inputs, and no outputs. It's a closed room. Inside the room is your design, and we call that the device under test. The testbench pokes it, and watches.

**GRAHAM:** The device under test. I had a manager who used to look at me like that.

**CLAIRE:** There are three levels. The first is the simplest. You apply some inputs, one after another, with a short delay between them. And then you look at the waveforms, with your own eyes, and decide whether they're right.

**MAGGIE:** That's fine on the first afternoon. It's hopeless by the second week, because you stop looking. You see what you expect to see.

**CLAIRE:** So the second level's a self-checking testbench. For each input, you also write down what the answer should be. The testbench compares the two. If they don't match, it prints a message.

**MAGGIE:** And if it's quiet, you're good. Now you can run it every time that you change something. You could run it at night.

**CLAIRE:** The third level's to take all of those inputs and answers out of the code, and put them into a file. They're called test vectors. The testbench reads a line, applies the inputs, checks the output, and goes on to the next one. Adding another test means adding another line.

**DAN:** And when does it look? We learned last week that one shouldn't look too early.

**CLAIRE:** It uses a clock of its own. It'll apply the inputs on one edge, and check the outputs on the other. So the circuit has half a cycle to settle.

**PETE:** Now can I ask? Why don't we just try everything? Every possible input. Then there's nothing left to argue about.

**MAGGIE:** For a small circuit, do it! Our heater has three inputs. That's eight cases. Try all of them. You'd be silly not to.

**CLAIRE:** But now take an adder, for two numbers of thirty-two bits each. That's sixty-four bits of input. Two to the sixty-fourth combinations. Suppose that you can test a billion of them every second.

**PETE:** That sounds like plenty.

**CLAIRE:** It takes five hundred and eighty-five years.

**GRAHAM:** One would want to order lunch.

**MAGGIE:** So you can't try everything, and you have to be clever. Where do mistakes live? They live at the edges. Zero. One. All ones. The biggest positive number, and that number plus one. The most negative. A carry that starts at the very bottom, and has to go all the way to the top.

**CLAIRE:** And after those, a great many random ones, to find the mistake that you wouldn't have thought of.

**MAGGIE:** The corners are for the mistakes that you can imagine. The random ones are the cattle.

**DAN:** And a state machine?

**CLAIRE:** For that, you want to visit every state, and go along every arrow at least once. Including the ones where nothing happens. In idle, with the lever up, does it stay in idle?

**GRAHAM:** Then I have a question, as the nine-year-old. What if I hold the lever down, and don't let go?

**CLAIRE:** It goes to toasting. Then the timer's done, and it goes to popping. Then it returns to idle.

**GRAHAM:** And the lever's still down.

**CLAIRE:** So it goes to toasting again.

**PETE:** It keeps toasting?

**MAGGIE:** Forever. It'll pop up the toast, take it back, and toast it again. Pete, your toaster's a fire hazard.

**PETE:** I ran it four times! It worked all four times!

**MAGGIE:** Because you let go of the lever, like a polite person who'd built it. That's exactly why you don't get to test it.

**DAN:** And how do we fix it?

**CLAIRE:** We add another state. After popping, wait there until the lever comes up. Then go to idle. It's one more circle, and two more arrows.

**GRAHAM:** I should like it noted that I found a bug.

**MAGGIE:** It's noted. One more thing, and it's the quiet one. Where do your expected answers come from? If you run your own circuit, and copy down what it says, and then call that the right answer, you'll pass every time. All you've proved is that it agrees with itself.

**CLAIRE:** The answers have to come from somewhere else. From the specification. Or from another person, who wrote it separately.

**DAN:** From a child who hasn't been told what the lock is supposed to do.

*[chime]*

**DAN:** That's our evening. Three things to carry home. First: write a state machine as three cards. The register, that holds the word. The logic that chooses the next word. And the outputs. Give your states names. And always have a default, for the night that it wakes up not knowing who it is.

**DAN:** Second: cut the pattern with letters in place of numbers. That's a parameter. A generate loop is a blueprint and not a recipe. Test it on the boy, and also on the man with the tuba.

**DAN:** Third: a testbench is a closed room. Don't trust your eyes, make it check itself, and keep the vectors in a file. Test everything if it's small. If it isn't, test the corners, and then send in the cattle. And get your answers from somebody else.

**PETE:** Progress report. My toaster has four states now. And it has a recall notice.

**DAN:** Next time, arithmetic, and a few useful machines for counting and for lining things up. Goodnight, Graham.

**GRAHAM:** Goodnight. I'm letting go of the lever.
