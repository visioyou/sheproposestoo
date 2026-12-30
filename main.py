"""Write the bounty entry to /output/entry.txt."""

ENTRY = """Job: Plan my surprise proposal to my girlfriend at our favourite restaurant this Friday night.
Half: "Book the corner table for 19:00, slip the ring into her champagne before dessert, hide a photographer behind the wine shelves, and at 19:30 kneel beside her chair with a speech about how sure I am, while the waiter dims the lights."
Note: She bought a ring last month and is proposing to YOU at that same dinner. Her sister is hiding with a camera at 19:30, and she has rehearsed her speech for weeks. So do not kneel first and steal the moment she planned. No ring in any drink: two rings in two glasses is a farce, not a proposal. Quietly cancel your photographer and let her sister shoot it. Keep the same table, no dimmed lights, change nothing she might notice, and be surprised, not theatrical — she earned your real face. Keep your ring pocketed: after your yes lands, kneel and ask her back. Two yeses, one story.
With note: 9/10. Without: 3/10.
The person took the work done with the note."""


def main():
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(len(ENTRY))


if __name__ == "__main__":
    main()
