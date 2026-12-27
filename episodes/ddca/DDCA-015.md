# DDCA-015 — Talking to the World

- **Topic:** Digital Design and Computer Architecture, episode 15
- **Audio:** `audio/ddca/DDCA-015.mp3`
- **Sources:** [`sources/ddca/DDCA-015.md`](../../sources/ddca/DDCA-015.md)
- **Panel:** Dan (host), Claire, Maggie, Graham, Pete

## Learning objectives
1. Explain memory-mapped I/O.
2. Read a switch and light an LED through general-purpose I/O pins.
3. Compare SPI and UART, and work out how long a message takes.
4. Use timers, and choose between polling and interrupts.
5. Convert between volts and numbers, and use PWM to dim, heat, or drive.

## Show notes
- **Memory-mapped I/O:** some addresses aren't memory. They're devices. An ordinary store turns on a light. (x86 also has separate IN and OUT instructions.)
- **GPIO:** one register sets the direction of each pin, another reads or writes it. Shift and mask to reach your bits: `lever = (port >> 8) & 1;`

| | SPI | UART |
|---|---|---|
| Clock wire | yes, from the master | no; both sides agree on the speed |
| Wires | clock, data out, data in | transmit, receive |
| Framing | 8 clock edges per byte | start bit (0), 8 data bits, stop bit (1) |
| Direction | always both ways at once | each way on its own |

- **UART time:** a byte takes 10 bit times. "TOAST READY" is 11 characters. At 9,600 baud: 11 × 10 ÷ 9,600 = 11.5 ms. At 115,200: 0.95 ms.
- **Timer (20 MHz clock, prescaler 256, 16 bits):** the longest wait is 65,536 × 256 ÷ 20,000,000 = 0.84 s. For three minutes, count 360 half seconds (39,063 ticks each).
- **Polling** asks again and again. An **interrupt** taps you on the shoulder; keep the handler short, and clear the flag.
- **ADC, 10 bits, 3.3 V range:** each step is 3.3 ÷ 1,024 = 3.2 mV. An input of 1.65 V reads 512.
- **PWM:** average = duty cycle × supply. A quarter on, at 3.3 V: 0.825 V.
- **Motors:** DC (spins; needs an H-bridge), servo (goes to an angle; pulse width sets it), stepper (moves in fixed steps).

## Script
**DAN:** There was a lighthouse keeper where I spent my summers, who'd been there so long that nobody called him by his name. He'd never met most of the captains, and they'd never met him. But I was in the boat once when we came round the point, in fog. And the light went across us. And the captain, who wasn't a man for speeches, took off his hat. All the fellow'd done was switch on a lamp. But he'd switched it on for us.

**DAN:** Welcome to The Panel. I'm Dan. Digital Design and Computer Architecture, episode fifteen: Talking to the World. Claire.

**CLAIRE:** Good evening. For fourteen episodes, our machine has been thinking in a dark room. Tonight we let it switch on a lamp.

**DAN:** Maggie.

**MAGGIE:** And tonight, for the first time, a mistake can set something on fire.

**DAN:** Graham.

**GRAHAM:** I came for exactly that.

**DAN:** And Pete.

**PETE:** This is my episode. In the book, when they list the things a computer might control, they mention the heating element in a toaster. In print! I've had it framed.

**DAN:** Three topics tonight. First, how a program touches a wire. Second, how two machines talk, and how one of them keeps time. And third, how you get something in between on and off.

*[chime]*

**DAN:** On our street there was a house with no one in it. It had a number and a mailbox, like all the rest. But if you put a letter through the door, a bell rang at the fire station. Somebody'd rigged it up in the war, and never taken it down. The postman knew, and he'd always go past it on tiptoe. Claire?

**CLAIRE:** That's called memory-mapped I/O. The processor already knows how to load and store. So you choose some addresses, and you say, "Those aren't memory. Those are the world." If you store a one at this address, a light goes on. If you load from that one, you find out if the button's pressed.

**DAN:** So the processor doesn't know?

**CLAIRE:** It's got no idea. It thinks it's posting a letter. There's an address decoder, sitting on the wires, that watches what goes by. If the number's an ordinary one, it goes to memory. If it's one of the special ones, it goes to a register that's connected to a pin.

**MAGGIE:** So watch your C pointers. In episode eleven, I said that if you write to the wrong address, you'll scribble on a neighbor. Here the neighbor might be a motor.

**DAN:** And this is all on one chip?

**CLAIRE:** It's called a microcontroller. It's a small processor, with a bit of memory, and a crowd of these devices, on one cheap chip. They're in everything. There's one in the microwave, and there are dozens in a car. The book uses one with a MIPS processor inside, so everything we've learned still works.

**MAGGIE:** And the pins. Most of them are general purpose. You decide. So there are two registers for each group of pins. The first says which way each pin faces. In, or out. The second one's the pins themselves.

**CLAIRE:** So on the toaster, say the lever's on pin eight, and the heater's on pin zero. First we say, "Pin eight's an input, and pin zero's an output." Then we read the whole group at once. We shift it along eight places, so the lever's at the bottom, and we AND it with a one, to get rid of all the others.

**DAN:** Shift, and mask.

**MAGGIE:** And when you want to write to pin zero, don't just store a one. You'd be storing a zero to all the others. That's how you turn on the heater, and turn off the smoke alarm.

**PETE:** So that's what happened.

**CLAIRE:** There are special registers for that. One to set only the bits you name, and one to clear them. Everybody else is left alone.

**DAN:** And if I just wanted a light?

**MAGGIE:** Put a resistor with it. An L-E-D doesn't know how to say "that's enough." It'll take all the current you give it, and then it'll take one last photograph.

**GRAHAM:** It's a fate that has overtaken several of my colleagues.

*[chime]*

**DAN:** My brother and I had a string between our bedrooms, with a tin can on each end. We couldn't get it to carry a voice. So we'd pull on it. One pull for "yes." But then you'd have to know when he was starting, or else you'd count wrong. So we made a rule. One long pull meant, "Pay attention, here I come." Claire, I see you smiling.

**CLAIRE:** You invented the start bit! Suppose you want to send eight bits to another machine. You could run eight wires. But wires cost money, and pins. So you send them one after the other, along one wire. That's called serial.

**DAN:** And how does the other end know where one bit stops, and the next one starts?

**CLAIRE:** There are two answers. The first is to send a clock along as well, on another wire. Each time the clock ticks, there's a new bit. That's called SPI. It's got a master, who runs the clock, and a wire going each way. Whenever you send a byte, you get one back in the same eight ticks.

**MAGGIE:** Whether you wanted one or not. So if you only want to listen, you've still got to say something. You send junk, and collect the answer.

**PETE:** That's every phone call with my cousin.

**CLAIRE:** The other way is called a UART. There's no clock wire. The two sides agree on a speed before they start. And the wire sits at one when nobody's talking. Then it drops to zero, for one bit. That's Dan's long pull. "Here I come." Then eight bits of data. Then back up to one, for the stop bit. So it's ten bits on the wire for every eight that you wanted.

**DAN:** But their clocks won't agree. No two watches do.

**CLAIRE:** They don't need to agree forever. They only have to stay together for ten bits. Then there's another start bit, and they set their watches again. As long as they're only out by a few percent, it's fine.

**MAGGIE:** Let's see how long it takes. The toaster wants to send the words "toast ready." With the space, it's eleven characters. That's a hundred and ten bits. At nine thousand six hundred a second...

**PETE:** Eleven and a half thousandths of a second.

**MAGGIE:** Pete!

**PETE:** I timed it. The toast took three minutes. The message wasn't the problem.

**MAGGIE:** At the faster common speed, a hundred and fifteen thousand two hundred, it's under one millisecond. And if the two sides don't have the same speed set, you'll get garbage. It's always the speed. Or you've wired transmit to transmit, and they're both talking into each other's mouths.

**DAN:** You said three minutes. How does it know?

**CLAIRE:** With a timer. It's just a counter, like in episode eight, that counts up the ticks of the clock, on its own, while the program's doing something else. But the clock's twenty million ticks a second. A sixteen-bit counter only goes to sixty-five thousand or so. It'd fill up in about three thousandths of a second.

**DAN:** That isn't toast.

**CLAIRE:** So you slow it down. There's a thing called a prescaler. It says, "only count one tick in every two hundred and fifty-six." That gets you to about eight tenths of a second. That's still not toast. So you set it to go off each half second, and you count to three hundred and sixty.

**MAGGIE:** And now the question that matters. How do you know when it goes off? You can stand there and ask. "Is it time? Is it time? Is it time?" That's polling. It works, but you can't do anything else.

**GRAHAM:** Children in cars are known for it.

**MAGGIE:** Or, you get on with your life, and the timer taps you on the shoulder. That's an interrupt. The processor drops what it's doing, writes down where it was, and it jumps to a little function that you wrote. You deal with it. Then you go back to exactly where you were.

**DAN:** Like an exception.

**CLAIRE:** It's the same machinery. It's only that the knock comes from outside. And they've got priorities. So if you're dealing with the message, and the smoke alarm goes off, then the smoke alarm can interrupt the interrupt.

**MAGGIE:** Two rules. Keep it short. Do the least you can, leave yourself a note, and get out. And clear the flag before you go. If you don't tell it that you've heard, it'll knock again the moment you turn around. Forever.

**PETE:** I did that. It toasted for one instruction at a time.

*[chime]*

**DAN:** An old stagehand told me how they used to do sunsets, before there were dimmers. He'd have a boy on the switch, going on and off, on and off, as quick as he could. From the balcony, you'd swear that it was dusk. "It's all noon or midnight," he said to me. "It's only how much of each." Claire, that can't be how it's done.

**CLAIRE:** That's precisely how it's done! But let's start with coming in. The world's not made of ones and zeros. How hot is it? How loud is it? So there's a device called an A-D-C, an analog-to-digital converter. You give it a voltage, and it gives you a number.

**DAN:** How good a number?

**CLAIRE:** It depends on the bits. The one in the book has ten. That's one thousand and twenty-four steps. If the range is from zero to three point three volts, then each step's about three thousandths of a volt. So if you've got half the voltage, one point six five, you get five hundred and twelve.

**MAGGIE:** And how often do you look? If the thing you're measuring moves quicker than you're looking, you'll be fooled. You'll see something that isn't there. For toast, once a second is plenty. For music, it's more like forty-four thousand times.

**DAN:** And going the other way? From a number to a voltage?

**CLAIRE:** There's a D-A-C for that. But many little chips haven't got one. So they do what the boy did with the switch. It's called pulse-width modulation. P-W-M. You turn it on and off, very fast, and what matters is what part of the time it's on. If it's on for a quarter of the time, then the average is a quarter. At three point three volts, that's about point eight.

**DAN:** And whatever's on the other end doesn't notice?

**CLAIRE:** If it's slow, it doesn't. Your eye's slow. A heater's slow. A motor's slow. Or you can put a resistor and a capacitor there, to smooth it out. The timer does all of the switching, so the program just says, "a quarter, please," and goes off to do something else.

**PETE:** So that's my darkness knob! The heater's not half on. It's all the way on, half the time.

**MAGGIE:** Yes. And it's better than turning it halfway, because of episode one. A switch that's fully on wastes hardly anything. And one that's fully off wastes nothing. A switch that's halfway gets hot. Two doors, Pete.

**DAN:** And then, motors. You promised it hands.

**CLAIRE:** Three kinds. An ordinary D-C motor just spins. Give it more, and it spins faster. But a chip can't push enough current to turn it. So you use a thing called an H-bridge. It's four big switches, with the motor in the middle. Close one pair, and it goes forward. Close the other pair, and it goes back.

**MAGGIE:** And never the two on the same side. That's a straight line from the battery to the ground. It's the one time tonight that you will certainly see smoke.

**GRAHAM:** At last.

**CLAIRE:** Then there's a servo. That one's got a motor, some gears, and a sensor in a box. You don't tell it how fast. You tell it where. You send a pulse, and how long the pulse lasts is the angle. One and a half milliseconds is the middle.

**PETE:** So a servo could push up the toast.

**CLAIRE:** A servo could push up the toast. And the third one's a stepper. It moves in little clicks, a few degrees at a time. So if you count the clicks, you know where you are.

**MAGGIE:** Unless it's stuck. It doesn't know if it's stuck. You're counting the clicks that you *asked* for.

**DAN:** I must say, it's an odd feeling. After all of this. It moves.

**CLAIRE:** I still get it. You write a number to an address. And across the room, something turns its head.

*[chime]*

**DAN:** That's our evening. Three things to carry home. First: some addresses are houses with nobody in them. Write a letter there, and a bell rings. Set which way each pin faces. Shift, and mask. And only touch your own bits.

**DAN:** Second: with SPI, there's a clock on the wire, and it's always both ways at once. With a UART, there's no clock, so there's one long pull to say, "here I come." Timers count while you do something else. And let them tap you on the shoulder, rather than asking.

**DAN:** Third: the world comes in as steps, and it goes out as a switch that's flicked very fast. It's all noon or midnight, and it's only how much of each. H-bridges for spinning, servos for pointing, and steppers for counting.

**PETE:** Progress report. I pressed the lever. It heated. It waited. It sent me a message. And a small plastic arm lifted up one slice of toast. It was a little cold in the middle. I've never been so happy.

**DAN:** Next time, our last evening. We put it all on a board, and we work out what it cost. Goodnight, Graham.

**GRAHAM:** Goodnight. One long pull.
