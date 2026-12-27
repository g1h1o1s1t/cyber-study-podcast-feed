# DDCA-014 — Memory, Near and Far

- **Topic:** Digital Design and Computer Architecture, episode 14
- **Audio:** `audio/ddca/DDCA-014.mp3`
- **Sources:** [`sources/ddca/DDCA-014.md`](../../sources/ddca/DDCA-014.md)
- **Panel:** Dan (host), Claire, Maggie, Graham, Pete

## Learning objectives
1. Explain the memory hierarchy, and the two kinds of locality that make it work.
2. Work out average memory access time (AMAT).
3. Split an address into tag, set, and offset.
4. Compare direct-mapped, set associative, and fully associative caches, and name the three kinds of miss.
5. Explain virtual memory: pages, page tables, the TLB, and protection.

## Show notes
- **Locality:** temporal (used lately, wanted again soon) and spatial (its neighbors are wanted next).
- **AMAT = hit time + miss rate × miss penalty.** Ours: hit 1 cycle, 4% misses, 100 cycles to main memory: 1 + 0.04 × 100 = **5 cycles**.
- **Add a second-level cache** (10 cycles, misses 20% of what reaches it): 1 + 0.04 × (10 + 0.2 × 100) = **2.2 cycles**.

**Our cache: 4 KB, direct mapped, 16-byte blocks, 32-bit addresses**

| Field | Bits | Why |
|---|---|---|
| Byte offset | 2 | 4 bytes in a word |
| Block offset | 2 | 4 words in a block |
| Set (index) | 8 | 4,096 ÷ 16 = 256 sets |
| Tag | 20 | the rest: 32 − 12 |

| Kind | Places a block may go | Good | Bad |
|---|---|---|---|
| Direct mapped | 1 | cheap, quick | conflicts |
| N-way set associative | N | fewer conflicts | N comparators and a mux |
| Fully associative | anywhere | fewest conflicts | a comparator for every block |

- **Three misses:** compulsory (first visit), capacity (too much to hold), conflict (too many wanting one place).
- **Writes:** write-through (cache and memory every time) or write-back (memory only when evicted, tracked by a dirty bit).
- **Virtual memory:** 32-bit addresses and 4 KB pages: 12 bits of offset, 20 bits of page number, so 2²⁰ = 1,048,576 pages. At 4 bytes an entry, the page table is 4 MB per program.
- **TLB:** a small cache of recent translations, so most accesses don't read the page table.
- **Page fault:** the page isn't in physical memory. The operating system fetches it from disk.

## Script
**DAN:** I worked one winter in the state library. There were three floors of books that you could see, and four that you couldn't. The old clerk kept nine books on his own desk. I asked him if they were his favorites. "No," he said. "They're Tuesday's." And I worked it out, after a while. Whatever had been asked for lately, he kept near his elbow. And eight times out of ten, when the bell rang, he never got up.

**DAN:** Welcome to The Panel. I'm Dan. Digital Design and Computer Architecture, episode fourteen: Memory, Near and Far. Claire.

**CLAIRE:** Good evening. The authors use a library for this chapter as well, so your clerk's in very good company.

**DAN:** Maggie.

**MAGGIE:** We've spent two weeks shaving picoseconds off the processor. Tonight I'd like to point out that main memory takes about a hundred ticks. So a lot of that was for nothing.

**DAN:** Graham.

**GRAHAM:** I have no trouble with memory. It's retrieval.

**DAN:** And Pete.

**PETE:** The toaster remembers everyone's toast. But it goes and asks a chip at the back of the kitchen. For every slice.

**DAN:** Three topics. First, why keeping a few things close works so well. Second, how a cache finds things without looking for them. And third, the biggest and most useful lie in computing.

*[chime]*

**DAN:** When the clerk did have to get up, he never brought back just the one book. He'd bring the three either side of it. I said, "They only asked for one." And he said, "They always come back for the next one." Claire. That's not in the rules anywhere, is it?

**CLAIRE:** It's not a rule. It's a habit that people have, and programs have it too. It's called locality, and there are two sorts. If you've used something lately, you'll probably want it again soon. That's temporal locality. And if you've used something, you'll probably want its neighbor. That's spatial.

**DAN:** Tuesday's books, and the ones either side.

**CLAIRE:** And without that, none of this would work. You can't have a memory that's big, and fast, and cheap. We saw that in episode nine. S-RAM's quick, but it costs a fortune. D-RAM's cheap, and it's slow. Disk is cheaper still, and it's slower than you can imagine. So you use a little of the first, more of the second, and a lot of the third.

**MAGGIE:** And you hope that whatever you want is nearly always in the first. If it is, it's called a hit. If it's not, it's a miss, and off you go down the stairs.

**DAN:** How often is "nearly always"?

**MAGGIE:** That's the whole question. It's got a formula, and it's a nice one. The average time is the time for a hit, plus the miss rate, times what a miss costs you. Say a hit takes one tick. You miss four times in a hundred. And a miss costs a hundred ticks.

**DAN:** Four percent. That sounds very good.

**MAGGIE:** Four percent of a hundred is four. Plus one is five. So your average trip takes five ticks. You were right ninety-six times out of a hundred, and you're still five times slower than you hoped.

**GRAHAM:** I had a report card like that.

**CLAIRE:** So you put another shelf in between. A second cache, that's bigger, and a bit slower. Say it takes ten ticks. And of the things that get that far, it finds eight out of ten.

**MAGGIE:** So now a miss in the first one costs ten, plus a fifth of a hundred. That's thirty, not a hundred. Four percent of thirty is one point two. Plus the one. Two point two.

**DAN:** From five down to two point two. With a shelf.

**CLAIRE:** With a shelf. That's why real chips have two or three levels.

**PETE:** So my fridge is a cache. And the store's main memory. And the fridge in the garage is level two.

**MAGGIE:** And what's in the garage fridge, Pete?

**PETE:** Nobody knows. We're afraid of it.

*[chime]*

**DAN:** In the coat room at the old theater, there were a hundred hooks. The girl who worked there didn't give you a ticket. She'd ask for your phone number, and hang your coat on the hook with the last two digits. When you came back, she'd say, "Number?" And she'd walk straight to it. She never once searched. I thought it was the cleverest thing I'd ever seen, until the night that two people came in with the same last two digits.

**CLAIRE:** Oh, that's exactly it. That's called a direct-mapped cache. Every address has just one place that it can go. You use some of the bits in the middle of the address as the hook number.

**DAN:** Then how do you know that it's my coat? If there could be somebody else's?

**CLAIRE:** You pin the rest of the phone number to the coat. That's called the tag. So you go to the hook, and you read the tag. If it matches, that's a hit. If it doesn't, it's somebody else's, and it's a miss.

**MAGGIE:** And one more bit, that says whether there's a coat there at all. The valid bit. When you first turn it on, every hook's got rubbish on it. Remember the drawer?

**DAN:** The bus ticket.

**CLAIRE:** Let's do a real one. It holds four thousand and ninety-six bytes, and it brings things in blocks of sixteen. Because of the neighbors. So how many blocks is that?

**PETE:** Two hundred and fifty-six.

**CLAIRE:** Good. So take a thirty-two-bit address. The bottom four bits say which byte you want, within the block. Two to pick the word, two to pick the byte. Then with two hundred and fifty-six hooks, you need eight bits to pick the hook. And everything that's left, twenty bits, is the tag.

**MAGGIE:** Always do it in that order. Bottom up. Which byte, which hook, and then who are you. If you start at the top, you'll be there all night.

**DAN:** And the night when two people had the same number?

**MAGGIE:** That's a conflict. She takes yours down, and hangs theirs up. Then you come back, and she takes theirs down, and hangs yours. And there are ninety-nine empty hooks.

**CLAIRE:** It really does happen. If you've got a loop that uses two addresses, and they both land on one hook, you can miss every single time. In a cache that's nearly empty.

**DAN:** So give her two hooks for each number.

**CLAIRE:** That's called two-way set associative. Each number's got two hooks, and you look at both tags at the same time. In the authors' little example, going from one way to two takes the misses from a hundred percent, down to twenty.

**GRAHAM:** Why not hang the coat wherever one likes, and be done with it?

**CLAIRE:** You can. That's fully associative. There aren't any conflicts at all. But now she's got to look at every tag in the room, all at once. So you need a comparator for every hook, and it's big, and it's slow. It's only done for very small ones.

**MAGGIE:** And with more than one hook, you've got a new decision to make. When both are full, whose coat goes on the floor?

**DAN:** Whoever's been there the longest?

**MAGGIE:** Whoever hasn't been *asked for* the longest. "Least recently used." It's not the same thing. A coat that's been there all night, but that its owner keeps visiting, should stay.

**CLAIRE:** So if you miss, there are three reasons, and they all start with C. Compulsory: it's the first time, so of course it's not there. Capacity: you're using more than it can hold. And conflict: it'd fit, but too many of them want one hook.

**MAGGIE:** And each one's got its own cure. Bigger blocks help with the first. A bigger cache helps with the second. More ways help with the third. And every one of them costs you something. If you make the blocks too big, for instance, you've got fewer hooks.

**DAN:** And what about when you change something? You've got the copy, and there's an original downstairs.

**CLAIRE:** Two choices. You can change them both, every time. That's write-through. It's simple, but it's a lot of walking. Or you only change the copy, and put a mark on it, that says "this has changed." It's called a dirty bit. And you take it downstairs when you need the hook.

**PETE:** That's how I do dishes. Write-back. I've got a dirty bit on everything.

*[chime]*

**DAN:** There was a grand hotel in the city, with a doorman who gave every guest a card. And the card said "Room One." Every card. People would meet at the bar, and one would say, "I'm in Room One," and the other would say, "So am I." And they were both right. When you got into the elevator, the operator looked in a little book, and he took you to wherever you really were. Claire?

**CLAIRE:** That's virtual memory. Every program thinks that it's got the whole memory to itself. Every one of them starts at the same address. And they're all living in the same building, and they don't know about each other.

**DAN:** But why lie to them?

**CLAIRE:** There are two good reasons. One is that it lets them think there's more memory than there is. Some of the rooms aren't in the hotel at all. They're out on the disk. If you ask for one of those, everything stops while it's brought in. And the other reason, which matters more nowadays, is that they can't get into one another's rooms.

**MAGGIE:** Because there's no way to say it. You can only say, "Room One," and you always get your own. You couldn't name somebody else's room if you wanted to.

**GRAHAM:** Security by way of nobody knowing where they are. It's very like the building I live in.

**CLAIRE:** So memory's cut into pieces called pages. Four thousand and ninety-six bytes is the usual size. The bottom twelve bits of the address say where you are in the page, and they don't change. The top twenty bits say which page, and those get swapped for the real ones.

**DAN:** By the little book.

**CLAIRE:** By the page table. There's one line for each page. It's got the real page number, and a valid bit that says whether it's in the building. And it's got permissions as well. "You can read this one, but you can't write to it."

**MAGGIE:** How long's the book? Twenty bits is about a million pages. At four bytes a line, that's four megabytes. For each program. So it's got to live in main memory.

**DAN:** But hold on. So every time that I want something in memory, first I've got to go to memory, and look up where it is?

**MAGGIE:** I love it when he does that. Yes. You've just made everything twice as slow.

**DAN:** Then you'd keep the last few lines from the book... by your elbow.

**CLAIRE:** You'd keep them by your elbow! Dan, that's it. It's a small cache, just for translations. It's called the T-L-B. Translation lookaside buffer. It might only hold a few dozen lines. But each line covers a whole page. So it's right about ninety-nine times out of a hundred.

**PETE:** So the elevator man knows the regulars.

**CLAIRE:** He knows the regulars. And if he doesn't know you, he looks in the book. And if the book says that you're not in the building, that's called a page fault. The operating system goes out to the disk, finds the page, puts it into a free room, and corrects the book. If no room's free, somebody has to leave.

**MAGGIE:** And that takes millions of ticks. So you'd like it to be very rare. If you open too many things at once, and the machine starts to grind, and the disk light's on all the time, that's what's happening. It's spending its whole life moving luggage.

**GRAHAM:** I believe that's called thrashing. I'd always hoped to use the word in polite company.

**DAN:** So the cache and the hotel. They're the same idea.

**CLAIRE:** It's the same idea all the way down. Keep what you're using near you. Have a quick way to tell if it's there. And when you run out of room, put back what you haven't touched the longest. Only the words are different. A block becomes a page. A miss becomes a page fault. And since the disk's so terribly slow, a page can go in any room at all, and we always write back.

*[chime]*

**DAN:** That's our evening. Three things to carry home. First: keep Tuesday's books near your elbow, and bring the ones on either side. The average is the hit time, plus the miss rate, times the penalty. And a miss rate that looks small can still be most of your time.

**DAN:** Second: the middle of the address picks the hook, and the tag says whose coat it is. One hook's quick, but people clash. Two or four hooks each is a good bargain. And there are three reasons for a miss. You've never been here, there's too much, or you all want the same hook.

**DAN:** Third: every guest is in Room One. The page table knows where you really are, and the T-L-B remembers the regulars. And because you can't say anybody else's room, you can't walk into it.

**PETE:** Progress report. The toaster now keeps my order near its elbow. It guessed that I'd want a second slice. It fetched the neighbor's, too.

**DAN:** Next time, the machine finally gets hands. Lights, motors, and wires that go out into the world. Goodnight, Graham.

**GRAHAM:** Goodnight. I'm in Room One.
