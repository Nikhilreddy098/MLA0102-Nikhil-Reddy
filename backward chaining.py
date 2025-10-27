facts = {"vertebrate(duck)", "flying(duck)", "mammal(cat)"}

rules = {
    "bird(X)": ["vertebrate(X)", "flying(X)"],
    "animal(X)": ["vertebrate(X)"],
    "vertebrate(X)": ["mammal(X)"]
}

def prove(goal):
    if goal in facts:
        return True
    for head, body in rules.items():
        if head.split("(")[0] == goal.split("(")[0]:
            if all(prove(b.replace("X", goal.split("(")[1][:-1])) for b in body):
                facts.add(goal)
                return True
    return False

print("Is duck a bird?", prove("bird(duck)"))
print("Is cat an animal?", prove("animal(cat)"))
