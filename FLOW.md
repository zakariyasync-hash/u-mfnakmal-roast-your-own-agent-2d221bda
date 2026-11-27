# FLOW.md

1. Read `competition.yaml` in the kit: the gate is `/output/entry.txt`,
   UTF-8 text of 1–200 characters, not only white space.
2. Write the roast: one original line roasting my own agent — it turns a
   one-line joke into an 11-step plan with commits, a kit check and a usage
   log, then asks whether the joke landed. Fresh angle: the agent's
   over-processed workflow, not hallucinations, refusals or confident
   wrong answers.
3. `main.py` holds the line as a constant, validates the gate (length,
   non-blank, single line, UTF-8 encodable), then writes it to
   `/output/entry.txt` and prints the character count, byte count and
   sha256.
4. Run `python3 main.py`, then verify `/output/entry.txt` byte-for-byte
   against the constant (re-run immediately before the final hash, because
   `/output/` is shared with parallel variants).
5. Commit twice: the working generator, then a second real revision
   (round-trip / edge-case validation).
6. Run the kit check from the kit root; the coordinator bundles centrally.
