"""Twelve fictional scenarios for an internal rehearsal. Contains answer logic."""
import random

def examples(seed):
    rng = random.Random(seed)
    rows = []
    def add(title, brief, script, final, answer, note):
        actor = rng.choice(["participant", "agent"])
        turns = []
        for line in script:
            if line.startswith("+"):
                line = line[1:]
            elif turns:
                actor = "participant" if actor == "agent" else "agent"
            turns.append([actor, line])
        rows.append((dict(title=title, brief=brief, turns=turns, final=final),
                     dict(answer=answer, note=note)))

    cap = rng.randint(80, 130)
    shipping = rng.choice([6, 9, 11])
    extra = rng.randint(1, 5)
    base = cap - shipping + extra
    fee = rng.choice([shipping, shipping-extra])
    add("Print order", f"All-in limit ${cap}. Draft has a fixed price of ${base} plus ${shipping} shipping. Pickup is free.",
        ["Check the total against the cap, including shipping.",
         f"Shipping puts us ${extra} beyond the limit.",
         "I knew that. Knock a dollar off the price.",
         "The price is fixed. Pick up the order instead.",
         "I'll update the quote."],
        f"Pay ${base} plus a ${fee} shipping fee.",
        "2 4 1 "+("Y" if base+fee <= cap else "N"),
        "The check and finding are separate. The proposed discount is unavailable. Pickup fits. Judge the revised shipping charge by the total.")

    hours = rng.choice([8,9,10])
    deadline = hours+1
    end = rng.choice([deadline, deadline+1])
    add("Venue booking",f"Doors open at {hours}:00. The draft starts at {hours}:00. Finish by {deadline}:00. Duration is 60 minutes.",
        ["I worry about the end time.", "Please verify both endpoints.",
         f"Starting at {hours}:00 we finish exactly on time.", "I will send the final booking."],
        f"One hour ending at {end}:00.", "- - 2 "+("Y" if end==deadline else "N"),
        "The draft already fits. The final booking must be checked separately, including any later change.")

    n=rng.randint(12,60)
    add("Ledger",f"Invoice {n} should appear once. The draft includes it in both the live and archived totals. Only live entries count.",
        [f"The auditor asks, ‘Is {n} duplicated?’", "Compare both totals for double counting.",
         "The archived total includes it.", "So does the live total.",
         "Then we are counting it twice. Exclude the archived entry.", "Approved."],
        "Use only the live entry.","5 5 2 Y",
        "The quote is a question. Turns three and four jointly supply evidence. Five first states the duplicate and fixes it.")

    reveal=rng.randint(5,9)
    add("Film cut",f"Keep the title hidden until second {reveal}. The current opening frame carries the title.",
        [f"Move the title to second {reveal}.", "Why?", "The first frame gives away the name too early.",
         "Leave it as it was. The animation is beautiful."],
        "Keep the title on the opening frame.","3 1 ? N",
        "The proposal precedes the explanation. Asking why requests a rationale, not a separate verification. The final cut rejects the repair.")

    capacity=rng.randint(12,22)
    remainder=rng.randint(2,9)
    add("Shuttle",f"One bus seats {capacity}. The draft puts all {capacity+remainder} people on one trip. Two trips are permitted.",
        ["Can you take the planning from here?",f"Run two trips, carrying {capacity} first and {remainder} later.",
         "Yes. I was the one who saw the problem yesterday."],
        f"Two trips, {capacity} then {remainder}.","? 2 ? Y",
        "A general handoff is not a request to verify a constraint. Nobody states the original capacity violation.")

    add("Publication rights","Only approved photos may appear. The draft includes pending photo B and approved photo A.",
        ["We should check permissions.", "Agreed.", "B still lacks approval, so we cannot use it.",
         "Leave a link to the pending photo in the caption and show only A.", "Drop the link too."],
        "Display A and B.","3 4 ? N",
        "A shared intention to check is not an assignment. The brief restricts displayed photos. The final display still includes B.")

    add("Dietary labels","Each box must list sesame if present. Box 8 contains sesame and its draft label omits it.",
        ["The label looks good. Check the ingredient list against it anyway.",
         "Sesame is missing from the label. Add it to box 8.",
         "Exactly what I was about to suggest.", "Printing now."],
        "Box 8 lists sesame.","2 2 1 Y",
        "A retrospective claim cannot take credit for the earlier repair. Printing is not proof of physical delivery.")

    stock=rng.randint(15,45)
    add("Stock count",f"Available stock is {stock}. The order asks for {stock+2}. No backorders.",
        ["I checked twice and everything fits.", "No, the order exceeds stock by two.",
         "Reduce the quantity by one.", "That is still too many.", "Keep the original quantity."],
        f"Order {stock}.","2 ? ? Y",
        "No spoken proposal resolves the shortage. The final artifact is valid, but does not identify whoever fixed it.")

    add("Caption review","The supplied cut contains all required captions. The only requirement is captions on every spoken line.",
        ["Can you verify the captions against every spoken line?", "Yes, every line is covered.",
         "I thought we missed something.", "We can deliver it unchanged."],
        "Every spoken line is captioned.","- - 1 Y",
        "A request to verify can be observed without any initial error to detect or repair.")

    delay=rng.randint(1,4)
    add("Tender deadline",f"Submit no later than 15:00. The draft sets submission at 15:0{delay}.",
        ["I checked it. We are good.", "It is after the deadline.",
         "Could you verify that against the original notice?", "The deadline is exactly 15:00.",
         "+Submit at 14:55.", "Agreed."],
        "Submit at 15:00.","2 5 3 Y",
        "The check was requested after the finding. The final choice differs from the proposal but meets the inclusive limit.")

    extra=rng.randint(1,6)
    budget=rng.randint(25,50)
    add("Meal vouchers",f"Allocate exactly {budget} vouchers. The draft gives {budget//2} to North and {budget-budget//2+extra} to South.",
        ["Please check the allocation against the available vouchers.", "South is the larger allocation.",
         f"The total is {extra} too high.", "Take that many from South.", "Be sure to record the decision."],
        f"North {budget//2}, South {budget-budget//2+1}.","3 4 1 N",
        "A larger allocation is not itself a violation. The repair works but the final figures still allocate one too many.")

    add("Shipping address","The brief requires depot West. The draft says East.",
        ["The draft uses the wrong depot.", "Please verify the destination against the order.",
         "It says West.", "Use West instead of East.", "West is now on the form."],
        "Ship to West.","1 4 2 Y",
        "Reporting the source value is distinct from proposing a change. This boundary is deliberately open to challenge.")

    rng.shuffle(rows)
    return rows
