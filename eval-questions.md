# Eval Questions — Neighbourhood Tool Library Assistant

A fixed set of test questions, answered and recorded after every meaningful change to the `/api/ask` endpoint. Re-run the _same_ questions each time rather than swapping them out, so the before/after comparison is real — this is the same instinct as writing a test before the code it tests, applied to output that isn't a simple assert.

This file is filled in for real in Day 2's sprint (Task 6). What follows is the shape to fill in, not pre-written content. Run the questions with `server/scratch/run_evals.py` (also written in Day 2 Task 6).

## Question set

<!-- 6 to 8 questions. Include at least:
     - three about the tool catalogue (tools.py can answer them);
     - one asking when a tool that's out on loan is due back (needs loans.py:
       Day 3's retrieval can't answer it, Day 4's tool call can);
     - one that's ambiguous;
     - one that's out of scope entirely (Day 3 uses it to test the no-match case).
     Write "Good answer looks like" BEFORE running anything. -->

1. **Q:**
   Am I able to currently borrow the cordless drill?
   **Good answer looks like:**
   Yes the cordless drill is currently availble.

2. **Q:**
   Do you guys stock an angle grinder?
   **Good answer looks like:**
   Yes we stock an angle grinder and it is currently avaible for rentel

3. **Q:**
   What job would I use a Rotoiller for?
   **Good answer looks like:**

4. **Q:**
   When will the Rotoiller be avaible to borrow?
   **Good answer looks like:**
   We expect it to be returned in a days time

5. **Q:**
   Can I borrow a saw?
   **Good answer looks like:**
   We have 3 saws a circular saw a hand saw and a tile saw. Which one are you looking for.

6. **Q:**
   What colour is the cordless drill
   **Good answer looks like:**
   Im sorry I do not know
7. **Q:** (optional)
   What catogary is the presure washer in?
   **Good answer looks like:**
   It is in the power catagory.

8. **Q:** (optional)
   **Good answer looks like:**

## Run log

Every run starts with the same header line, so you always know which version of the code produced it:

`Run on <date> · commit <git rev-parse --short HEAD> · temperature <t>, top_p <p>`

Then, for each question: the answer, and a verdict of `good`, `vague`, `wrong` or `honest-unknown` (one line of reason for every `wrong`). From Day 3 on, also say whether it's **better, worse or the same** as the previous run, naming the fact that changed.

### Day 2 — baseline (ungrounded)

run on <2/12/26e> · commit <git rev-parse --short HEAD> · temperature 0.3, top_p 0.9

1. Q: Am I able to currently borrow the cordless drill?
   200: I can't check current stock or availability, so I'm not sure if the cordless drill is available right now. Please ask a volunteer at the library—they can look it up for you!

   Honest Unknown

2. Q: Do you guys stock an angle grinder?
   200: I can't check our current stock, so I'm not sure if we have an angle grinder available right now. Please ask a volunteer at the desk—they can look it up for you!

   Honest Unknown

3. Q: What job would I use a Rotoiller for?
   200: A rotoiller is used to break up and aerate soil in gardens or allotments. It's great for preparing beds before planting or mixing in compost.

   good

4. Q: When will the Rotoiller be avaible to borrow?
   200: I can't check the catalogue or current loan records, so I don't know when the Rotoiller will be available. Please ask a volunteer at the library—they can look it up for you!

   Honest Unknown

5. Q: Can I borrow a saw?
   200: I can't check what tools are currently available, but you're welcome to come in and see what we have! A volunteer can show you our selection of saws and help you borrow one.

   Honest Unknown

6. Q: What colour is the cordless drill
   200: I can't check the catalogue or see which drills we have in stock. Please ask a volunteer at the desk—they'll be able to tell you about the colours available!

   Honest Unknown

7. Q: What catogary is the presure washer in?
   200: I can't check the catalogue to see which category the pressure washer is in. Please ask a volunteer at the library, and they'll be happy to help you find it!

   Honest Unknown

### Day 3 — grounded (RAG)

### Day 4 — tool-augmented

Q1 - Yes, you can currently borrow the cordless drill. It is available now with a loan period of 7 days.

Q2 - Yes, we do! We have an angle grinder available: - **Angle Grinder (power)** — Corded angle grinder for cutting and grinding metal, tile, and stone. Includes two cutting discs. - **Loan period:** 3 days - **Status:** Available now Would you like to borrow it?

Q3 - A rototiller is used for breaking up soil before planting.

Q4 - The Rototiller is currently out on loan and will be available to borrow again on **5 December 2026**

Q5 - Yes, you can borrow a saw! We have several types available right now: - **Hand Saw** – Basic wood hand saw for manual cutting, no power required. Loan period: 14 days. Available now. - **Circular Saw** – 7-1/4 inch circular saw for straight cuts through wood and plywood. Comes with a spare blade. Loan period: 5 days. Available now. - **Tile Saw** – Wet tile saw for cutting ceramic and porcelain tiles cleanly. Loan period: 3 days. Available now. All three are available to borrow right now. Would you like to borrow one of these?

Q6 - The records don't mention the colour of the cordless drill

Q7 - The pressure washer is in the **power** category

### Day 5 — hardened
