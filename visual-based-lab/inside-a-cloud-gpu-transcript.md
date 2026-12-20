# How One Cloud GPU Turns 10 MW of Power Into AI

**Type:** Standalone YouTube Visual Transcript
**Companion visual:** `visual-based-lab/inside-a-cloud-gpu.html`
**Runtime target:** ~3–3.5 minutes (~429 spoken words)

---

## Opening

Every week now, it feels like there's a new headline about massive AI data centers going up somewhere. Towns are suddenly debating power grids, electricity bills are climbing, and in some places local communities are even protesting new builds before the ground is broken.

The reason is simple: AI didn't just make software smarter. It quietly turned software into a heavy industrial energy problem, because those workloads run on thousands of power-hungry GPUs stacked side by side around the clock.

One cloud GPU doesn't burn 10 megawatts by itself—it only uses around 300 watts. To keep that one GPU powered, cooled, and online 24/7, it sits inside a 10-megawatt machine—enough electricity to power a town of 8,000 homes. Let's trace how 10 MW steps all the way down to one fingernail-sized chip.

Let me visually show this to make it easy for us to understand.

---

## Visual Walkthrough

At the building scale, 10 megawatts comes straight in from the grid and immediately splits in two. About 6.6 megawatts—two thirds—goes to the compute hall, while 3.4 megawatts—roughly a third—goes to chillers and airflow just to push cold air under the floor and pull hot exhaust back out the ceiling.

That 6.6 megawatts feeds around 220 server racks lined up across the floor. Step inside one single rack, like Rack 04, and you're looking at 30 kilowatts—roughly the continuous power of 25 homes packed into a single tall cabinet.

Inside that rack, around 20 servers share the power rails and network switches. Zoom into one server and the draw drops to 1.5 kilowatts—about the same as a single microwave—split across four 300-watt GPUs, the CPU, memory, and a wall of high-speed fans blasting air straight across the board.

Pull out one hand-sized GPU card and you're down to 300 watts. Most of what you're looking at isn't even compute—it's copper heat pipes, cooling fins, spinning fans, and fast local memory sitting right beside the processor so data doesn't have to travel far.

Finally, zoom into the fingernail-sized chip at the center, where roughly 250 watts turns directly into AI math across parallel compute units. And that number moves with the work: when the chip stays busy and fed, it draws 250 watts at 74 degrees; leave it waiting on data, and it drops to 65 watts doing almost nothing; overflow its local memory, and it stops cold at 40 watts.

So that's what people are really arguing about when a new AI data center hits the news. You aren't just plugging in one chip—you're building a whole 10-megawatt power and cooling machine around it.
