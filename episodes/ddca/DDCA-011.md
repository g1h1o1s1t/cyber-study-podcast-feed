# DDCA-011 — Just Enough C

- **Topic:** Digital Design and Computer Architecture, episode 11
- **Audio:** `audio/ddca/DDCA-011.mp3`
- **Sources:** [`sources/ddca/DDCA-011.md`](../../sources/ddca/DDCA-011.md)
- **Panel:** Dan (host), Claire, Maggie, Graham, Pete

## Learning objectives
1. Say what C hides from you, and what it doesn't.
2. Avoid the classic operator traps: `=` and `==`, `&` and `&&`, and integer division.
3. Explain a pointer as an address, and use `&` and `*`.
4. Explain why arrays and pointers go together, and why C doesn't check the ends.
5. Use malloc and free, and name what goes wrong when you don't.

## Show notes
- **Variables** have a type (how many bytes, and how to read them), a name, and an address. A local variable you haven't set holds **garbage**, not zero.
- **True** is anything that isn't zero.

| You wrote | You get | You may have meant |
|---|---|---|
| `if (x = 5)` | sets x to 5; always true | `if (x == 5)` |
| `4 & 3` | 0 (bit by bit: 100 and 011) | `4 && 3`, which is 1 (both nonzero) |
| `7 / 2` | 3 (integers drop the fraction) | `7 / 2.0`, which is 3.5 |
| a `case` without `break` | falls through to the next case | add `break` |

- **Setting and clearing bits:** `x | (1 << 3)` sets bit 3; `x & ~(1 << 3)` clears it. If x = 0b0101, setting bit 3 gives 0b1101.
- **Pointers:** `&x` is the address of x. `*p` is what's at address p.
- **Functions get copies.** To let a function change your variable, give it the address.
- **Arrays:** the name acts as the address of element 0. `a[i]` means `*(a + i)`; C multiplies by the element size for you. A 10-element array runs from 0 to 9. **Nothing checks.**
- **Strings** end with a zero byte. "toast" needs 6 bytes, not 5.
- **Heap:** `malloc` borrows memory, `free` gives it back. Forgetting is a leak. Using it after `free` is a bug and a classic security hole.
- **Habits:** compile with warnings on, start everything at a known value, name your constants, build in small pieces.

## Script
**DAN:** The man who taught me carpentry had two boxes of tools. The first one was for apprentices. Everything in it had a guard on it. The second box he kept on a high shelf. One day he took it down, and he opened it, and he said, "These will do exactly what you tell them. That's the only thing wrong with them." I've still got all ten fingers. I was very careful how I told them.

**DAN:** Welcome to The Panel. I'm Dan. Digital Design and Computer Architecture, episode eleven: Just Enough C. Claire.

**CLAIRE:** Good evening. That second box is the C language. It's about as close to the machine as you can get, while still being able to read what you've written.

**DAN:** Maggie.

**MAGGIE:** I've got a list tonight. It's all of the ways it can hurt you. It's a long list, but there are only about six ideas in it.

**DAN:** Graham.

**GRAHAM:** A language named after a letter of the alphabet. One presumes they were in a hurry.

**DAN:** And Pete.

**PETE:** I tried C last weekend. My first program said "Hello, world." The second one said "Segmentation fault." I don't feel like the world wrote back.

**DAN:** Three topics. First, variables, and a few small marks that will trick you. Second, pointers. Take your time with those. And third, borrowing memory, and giving it back.

*[chime]*

**DAN:** When I moved into my first apartment, there was a drawer in the kitchen, and I didn't open it for a month. When I did, it had things in it. A key, half a candle, and a bus ticket from a town I'd never heard of. I'd thought of it as my empty drawer. It had never been empty. It just hadn't been mine. Claire.

**CLAIRE:** That's the first lesson in C, and it catches everybody. When you make a variable, you're getting a drawer. It's a spot in memory, with a name on it. And if you don't put something into it, it's got whatever the last person left there.

**DAN:** Not zero?

**MAGGIE:** Not zero. Maybe zero. That's what makes it so nasty. It might be zero on your machine all week, and then the bus ticket on the day of the demonstration.

**CLAIRE:** So always give a variable its first value on the line where you make it. And the variable has a type, which says how big the drawer is, and how to read what's inside. A "char" is one byte. An "int" is usually four bytes. A "double" is eight, and holds a fraction.

**DAN:** Now, you said there were some small marks.

**MAGGIE:** Here's number one. In C, a single equals sign doesn't ask anything. It means "put this in there." If you want to ask whether two things are equal, it's two equals signs.

**CLAIRE:** So suppose you want to say, "if the temperature's five, sound the alarm." And you only type one equals sign. What you've really said is, "make the temperature five. And if five is true, sound the alarm."

**DAN:** Is five true?

**CLAIRE:** In C, anything that isn't zero is true. So yes. The alarm goes off every single time, and what's more, you've changed the temperature.

**PETE:** So one equals sign is an order, and two is a question. That's also how my mother uses my name. Once, it's an order. Twice...

**GRAHAM:** Twice, Pete, I suspect it's still an order.

**MAGGIE:** Number two. "And." There are two of them, as well. One ampersand works bit by bit. That's a row of AND gates. Two ampersands asks, are both of these things true?

**CLAIRE:** Take four and three. In binary that's one-zero-zero, and zero-one-one. There's no place where they've both got a one. So four, single ampersand, three, is zero. But with two ampersands, it's, "Is four true? Yes. Is three true? Yes." So the answer is one. The same numbers, and the opposite answers.

**DAN:** Are you ever going to want the single one?

**CLAIRE:** All the time, if you work with hardware. If you want to turn on just bit three, and leave its neighbors alone, you OR with a one that's been shifted along three places. To turn it off, you AND with everything except that. We're going to use that a lot in episode fifteen, when we start to drive real pins.

**MAGGIE:** Number three. Division. Seven divided by two.

**GRAHAM:** Three and a half.

**MAGGIE:** Three. They're both integers, so you get an integer. It doesn't round, either. It throws the half away. If you want the half, one of them has to have a decimal point.

**PETE:** That's how my brother splits a check.

**MAGGIE:** And number four. There's a thing called a switch statement, where you say, "in case it's one, do this. In case it's two, do that." If you forget to say "break" at the end of a case, it does that one, and then keeps on going, right through the next.

**CLAIRE:** It's like a building with no doors between the rooms. You come in at the right one. Then you've got to be told to leave.

**DAN:** And will the machine tell me when I've done any of these?

**MAGGIE:** The compiler will, for a lot of them, if you ask it. Turn on the warnings. All of them. And then read them. A warning's not the machine being fussy, it's a friend with a hand on your sleeve.

*[chime]*

**DAN:** There's a letter in our family that never got delivered. My great-uncle had addressed it perfectly. Street, number, town. But the house had been pulled down two years earlier. And the postman wrote on the envelope, "The address is correct. There is nothing there." I've always thought that was a complete short story. Claire, pointers.

**CLAIRE:** That's lovely, because the whole thing's in it. A pointer is an address. That's all it is. It's a variable, and what's inside the drawer is the number of another drawer.

**DAN:** Then why's everyone so frightened of them?

**CLAIRE:** I think it's the punctuation. There are two marks. The ampersand in front of a variable means "the address of." And the star in front of a pointer means "go to that address, and get what's there." So, ampersand: where do you live? Star: go and knock.

**MAGGIE:** And yes, it's the same ampersand as "and," and the same star as "times." They were short of keys.

**DAN:** Why would I want the address of something, when I've got the something?

**CLAIRE:** Here's why. When you call a function in C, it gets copies. So say you write one to swap two numbers. You give it A and B. It makes copies, it swaps the copies beautifully, it comes back, and your A and B haven't moved.

**PETE:** It's rearranged the photographs of the furniture.

**CLAIRE:** That's just right. If you want it to move the furniture, don't give it a photograph. Give it the address of the house. You pass a pointer to A, and a pointer to B, and then it can go there and swap the real things.

**GRAHAM:** And if one gives it the wrong address?

**MAGGIE:** Then it'll go to the wrong house, and it'll move the furniture there. It never checks. If you're lucky, the operating system notices that you've got no business on that street, and it kills your program. That's a segmentation fault. That was your second letter, Pete.

**PETE:** So the world did write back.

**MAGGIE:** It did. And if you're unlucky, the address belongs to you, but it's another variable. And something that has nothing to do with it breaks an hour later.

**CLAIRE:** If a pointer isn't pointing at anything yet, set it to zero. That's called a null pointer. It means "no address." Then you can ask, before you knock.

**DAN:** Where do arrays come in?

**CLAIRE:** An array's a row of the same kind of thing, side by side. And the name of the array, when you use it, turns into the address of the first one. So "item five of the list" means "start at the address of the list, go along five, and knock."

**MAGGIE:** And it does the times four for you. Do you remember item seven being at twenty-eight along? In C, you just say plus seven. It knows how big an int is.

**CLAIRE:** So the first one's number zero, since it's zero steps along. And if there are ten, then they're numbered zero to nine.

**MAGGIE:** And there's no number ten. And if you ask for number ten, does it stop you?

**DAN:** I've a feeling it doesn't.

**MAGGIE:** It goes along ten, and it knocks. Whoever's there. If you read it, you get rubbish. If you write to it, you've just scribbled on the neighbors. A whole branch of computer security comes from that one missing check. It's called a buffer overflow.

**CLAIRE:** And strings are the most common way to do it. A string's an array of characters, and it ends with a zero. So the word "toast" has five letters, but it takes six bytes. If you only make room for five, the zero goes next door.

**GRAHAM:** So every word carries a small nothing at the end, and it's the nothing that keeps it from talking forever. I've known people who could use one.

**DAN:** And if I want to keep a few different things together? A name, and a number?

**CLAIRE:** That's called a structure. It's a tray with labeled compartments. So a toast order could have a name, a darkness, and a number of slices, and you can hand over the whole tray. Or, more often, the address of the tray, since it's less to carry.

*[chime]*

**DAN:** Our town library used to have a card in the back of each book, with everyone's names on it. When the old librarian retired, she gave a little speech. She said that in thirty-one years nobody had ever stolen a book. "They've only borrowed them," she said, "for a very long time." Claire. Borrowing.

**CLAIRE:** So far, all of our variables have been on the stack. That's the pile of plates from last time. A function gets some room when it starts, and it all goes away when it ends. You don't need to think about it. But sometimes you don't know how much you'll need until the program's running. Or you want something to last longer than the function that made it.

**DAN:** So you ask for some.

**CLAIRE:** You ask the heap. The function's called "malloc," for memory allocate. You tell it how many bytes, and it gives you back an address. And when you're done with it, you call "free," and give the address back.

**MAGGIE:** And that's it. Two rules. You check that you did get some, because it can say no. And you give it back once. Not never, and not twice.

**DAN:** What happens if it's never?

**MAGGIE:** That's a memory leak. The program borrows a bit every minute, and never brings any back. On your desk, for ten seconds, who cares? In a machine that's got to run for three years in a hospital, it'll run out on some Tuesday, and nobody will know why.

**PETE:** So a leak isn't something getting out. It's you, not letting it go back.

**MAGGIE:** It's a pile of library books behind your couch.

**CLAIRE:** And the other one is worse. You give it back, but you keep the address in your pocket. And later on, you use it.

**DAN:** The great-uncle's letter.

**CLAIRE:** Worse than that, because by now somebody's built a new house there. You write to it, and you're writing in a stranger's living room. It's called "use after free," and attackers love it. So once you've freed something, set the pointer to null.

**GRAHAM:** I can't help noticing that this language gives you a great deal of freedom, and expects you to have been brought up well.

**MAGGIE:** That's C. It's what the man said about the second box. It'll do exactly what you tell it.

**DAN:** Then why use it at all? There are languages with the guards on.

**CLAIRE:** Because of what we're doing. When you've got a tiny processor with a few thousand bytes of memory, and you need to change bit three of the register that runs the heater, you want to be able to say precisely that. In C you can point at address so-and-so, and change that one bit, and know what the machine's going to do. For big programs with a lot of strangers typing into them, you might very well want a language with guards.

**MAGGIE:** So, habits. Here's my short list. Give everything a starting value. Turn on the warnings. Don't leave strange numbers lying about in the code. If the toast takes a hundred and eighty seconds, don't type a hundred and eighty in nine places. Give it a name at the top, "toast seconds," and use that.

**CLAIRE:** They call those "magic numbers." Because nobody can tell where they came from, and everybody's afraid to touch them.

**MAGGIE:** And build it in small pieces, and test each one before you go on. If you write four hundred lines, and then try it for the first time, you won't have a bug. You'll have a family of them, and they'll be covering for each other.

**PETE:** We had a family like that at the end of our street. Nobody ever saw anything.

**DAN:** And when it still goes wrong?

**CLAIRE:** Print things out. Ask the program where it is, and what it thinks it's got. Or use a debugger, and walk through it a line at a time. Don't sit and stare at the code, and try to believe it.

**MAGGIE:** People don't read what they wrote. They read what they meant.

*[chime]*

**DAN:** That's our evening. Three things to carry home. First: a new drawer isn't empty, so put something in it. One equals sign is an order, and two is a question. One ampersand is a row of gates, and two is a yes or no. And seven divided by two is three.

**DAN:** Second: a pointer's an address. Ampersand: where do you live? Star: go and knock. Functions get photographs of the furniture, unless you give them the address. Arrays start at zero, nobody's guarding the far end, and a string always has a little nothing to finish it off.

**DAN:** Third: what you borrow with malloc, you give back with free. Once. Then throw away the address. Name your numbers, turn on the warnings, and build in small pieces.

**PETE:** Progress report. The toaster's software compiles. There were sixty-one warnings. I've made some new friends.

**DAN:** Next time, back under the lid. We build the machine that runs all this, and then we build it again. Goodnight, Graham.

**GRAHAM:** Goodnight. I shall free myself. Once.
