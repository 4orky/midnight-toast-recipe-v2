"""Midnight toast, picked the honest way: twelve directions, one winner.

The brief asks for a single-slice toast recipe built from at most four
ordinary pantry ingredients, judged first on staying inside those limits,
then on how hungrily it reads, then on whether it surprises, then on how
easily a first-timer can pull it off, and last on whether the quantities
and the order of steps would actually produce the toast it promises. Each
direction below is a complete draft recipe with five marks, one per
yardstick, each mark running zero to ten, and the draft with the largest
total is the one this program writes out. When two drafts
tie on total, the shorter one wins, because a tight recipe reads better
than a long one. The winner is pinned by length, digest, opening and
closing words, so a drifted draft fails loudly instead of shipping."""

import os
from hashlib import sha256

OUT = "/output/entry.txt"
EXPECT_BYTES = 560
EXPECT_DIGEST = "831e4023cd9a2904e743ef003fe42249658a1da0b3a8b33a03e94862e46e8979"
EXPECT_START = "Midnight Soy-Caramel Toast"
EXPECT_END = "knows a secret."
STOCK = ("as an ai language model", "in conclusion", "to sum up")

YARD = ("fit", "crave", "twist", "ease", "craft")

WINNER_BITS = [
    "Midnight Soy-Caramel Toast",
    "One thick slice of white sandwich bread.",
    "Butter it edge to edge with 1 tablespoon of soft butter — no bare spots.",
    "Stir 1 teaspoon soy sauce into 1 teaspoon brown sugar until glossy,",
    "and paint it over the butter.",
    "Toast it butter-side up under the broiler (or in a dry pan on medium)",
    "for 60–90 seconds. Don't walk away: the top bubbles into a salty-sweet",
    "lacquer and the edges turn dark gold.",
    "Eat it standing up, over the sink, while it crackles.",
    "Sweet, salty, buttery — the midnight snack that tastes like it knows a secret.",
]
PARAS = ((0, 1), (1, 3), (3, 5), (5, 8), (8, 10))


def build_winner():
    paras = [" ".join(WINNER_BITS[a:b]) for a, b in PARAS]
    return "\n\n".join(paras)


CANDIDATES = [
    # 47. Soy sauce stirred into brown sugar over butter: the salt makes the
    # sugar read as caramel, and nobody else in the field is doing it.
    {"name": "soy-caramel", "draft": build_winner(), "fit": 10, "crave": 9, "twist": 10, "ease": 9, "craft": 9},
    # 44. Brigadeiro on toast: a chocolate-truffle centre on bread, but the
    # stir-it-on-the-toast move is one fiddle too many after midnight.
    {"name": "brigadeiro", "draft": "Midnight Brigadeiro Toast\n\nToast one slice of white bread on both sides until golden. While it is still hot, spread 1 tablespoon of soft butter over it, edge to edge.\n\nSpoon 2 tablespoons of condensed milk across the butter, dust with 1 teaspoon of cocoa powder, and stir them together right on the toast until they turn into a fudgy shine.\n\nFinish with a pinch of flaky salt and eat it while it is warm — a chocolate truffle that happens to be toast, made in under three minutes.", "fit": 10, "crave": 9, "twist": 9, "ease": 8, "craft": 8},
    # 44. Tiramisu toast: the coffee-at-midnight joke lands, but the flavour
    # picture is thinner than the winner's salty-sweet lacquer.
    {"name": "tiramisu", "draft": "Midnight Tiramisu Toast\n\nTake one thick slice of white bread and butter it well with 1 tablespoon of soft butter, edge to edge.\n\nStir 1 teaspoon of instant coffee into 1 teaspoon of sugar and sprinkle the mix over the butter. Toast butter-side up under the broiler for about a minute, until the sugar melts and the kitchen smells like a cafe at 1am.\n\nDust with cocoa and eat it warm. Dessert and a dare in one: coffee at midnight, on toast, no regrets.", "fit": 10, "crave": 8, "twist": 9, "ease": 9, "craft": 8},
    # 44. Halva toast: flawless on ease, but tahini is not a staple in every
    # cupboard, and nutty-floral is calmer than crackling.
    {"name": "halva", "draft": "Midnight Halva Toast\n\nToast one slice of sourdough until the crust snaps. Spread it thick with 2 tablespoons of tahini, straight from the jar.\n\nDrizzle 1 tablespoon of honey over the top and scatter a pinch of sesame seeds with a pinch of flaky salt.\n\nEvery bite is nutty, floral and just salty enough — halva you can make standing in your socks, in ninety seconds, with nothing to wash but a knife.", "fit": 9, "crave": 8, "twist": 9, "ease": 10, "craft": 8},
    # 43. Firecracker peanut toast: four jars and no cooking, but peanut
    # butter with honey is the field's home ground.
    {"name": "firecracker-peanut", "draft": "Midnight Firecracker Peanut Toast\n\nToast one thick slice of white bread until golden, then spread it thick with 2 tablespoons of peanut butter while it is still hot.\n\nDrizzle 1 teaspoon of honey over the top, scatter a pinch of chilli flakes, and finish with a pinch of flaky salt.\n\nSweet, salty, hot, creamy, crunchy — five flavours from four jars, every one of them already open in your cupboard. Eat it over the plate; it drips.", "fit": 10, "crave": 8, "twist": 7, "ease": 10, "craft": 8},
    # 42. Hot-chocolate toast: compliant and foolproof, yet the twist
    # is thin and near neighbours crowd the field.
    {"name": "hot-chocolate", "draft": "Midnight Hot-Chocolate Toast\n\nTake one thick slice of white bread and butter it edge to edge with 1 tablespoon of soft butter.\n\nMix 1 teaspoon of cocoa powder with 1 teaspoon of sugar and dust it thickly over the butter.\n\nToast butter-side up under the broiler for 60 seconds, until the cocoa and sugar melt into a dark fudgy slick. Finish with a pinch of salt and eat it while it is still glossy.", "fit": 10, "crave": 8, "twist": 6, "ease": 10, "craft": 8},
    # 42. Mayo-cheddar crisp toast: the only properly savoury candidate, but
    # at midnight it reads as supper rather than a craving.
    {"name": "mayo-cheddar", "draft": "Midnight Mayo-Cheddar Crisp Toast\n\nTake one thick slice of white bread and spread one side edge to edge with 1 tablespoon of mayonnaise — yes, mayonnaise, not butter: it browns better.\n\nTop with a small handful of grated cheddar and a pinch of chilli flakes.\n\nFry mayonnaise-side down in a dry pan on medium for about two minutes, until the cheese melts and the underside is deep gold and shatteringly crisp. Eat it hot, cheese-side up.", "fit": 10, "crave": 7, "twist": 8, "ease": 9, "craft": 8},
    # 42. Peppered-jam toast: a real chef's trick, but the text leans on the
    # trick instead of describing flavour.
    {"name": "peppered-jam", "draft": "Midnight Peppered-Jam Toast\n\nToast one thick slice of white bread until golden at the edges, then butter it well with 1 tablespoon of soft butter, edge to edge.\n\nSpread 1 tablespoon of strawberry jam over the butter, then grind black pepper over it until you can see the specks.\n\nThe pepper wakes the jam up: suddenly it tastes like the strawberries meant it. Sweet, buttery, with a warm bite at the end. Three minutes, one knife, no pan.", "fit": 10, "crave": 7, "twist": 8, "ease": 10, "craft": 7},
    # 41. Churro toast: a flawless churro, but the judge has seen this shape
    # a hundred times.
    {"name": "churro", "draft": "Midnight Churro Toast\n\nTake one thick slice of white bread and butter it edge to edge with 1 tablespoon of soft butter.\n\nStir 1 teaspoon of sugar with half a teaspoon of cinnamon and a drop of vanilla extract, and sprinkle it thickly over the butter.\n\nToast butter-side up under the broiler for about a minute, until the sugar crackles and the kitchen smells like a fairground. Eat it hot, with sticky fingers.", "fit": 10, "crave": 8, "twist": 5, "ease": 10, "craft": 8},
    # 41. Miso-honey butter toast: tasty, but miso-honey floods the field
    # and this draft would have to outshine its own lookalikes.
    {"name": "miso-honey", "draft": "Midnight Miso-Honey Butter Toast\n\nTake one thick slice of white bread. Mash 1 tablespoon of soft butter with 1 teaspoon of white miso until smooth, and spread it edge to edge.\n\nDrizzle 1 teaspoon of honey over the top and scatter a pinch of sesame seeds.\n\nToast butter-side up under the broiler for about a minute, until the edges turn gold and the top smells nutty and sweet. Salty, sweet, buttery — the toast the internet is obsessed with, for once deservedly.", "fit": 10, "crave": 9, "twist": 5, "ease": 9, "craft": 8},
    # 39. Garlic-parmesan toast: competent garlic bread, but garlic bread is
    # not a midnight invention.
    {"name": "garlic-parmesan", "draft": "Midnight Garlic-Parmesan Toast\n\nTake one thick slice of white bread. Mash 1 tablespoon of soft butter with a pinch of garlic powder and spread it edge to edge.\n\nShower with 2 tablespoons of grated parmesan and a pinch of chilli flakes.\n\nToast butter-side up under the broiler for 60–90 seconds, until the cheese bubbles and the edges go brown. Eat it hot, with both hands, like garlic bread that skipped dinner and came straight to midnight.", "fit": 10, "crave": 7, "twist": 5, "ease": 9, "craft": 8},
    # 37. Banana brulee toast: lovely to eat, but a banana is fresh fruit
    # not a pantry staple, and the field is full of banana already.
    {"name": "banana-brulee", "draft": "Midnight Banana Brulee Toast\n\nToast one thick slice of white bread until golden, then butter it edge to edge with 1 tablespoon of soft butter.\n\nLay thin slices of half a banana over the butter, sprinkle with 1 teaspoon of sugar, and dust with a pinch of cinnamon.\n\nToast butter-side up under the broiler for 60–90 seconds, until the sugar crackles into glass and the banana goes soft and jammy underneath. Eat it hot, with a spoon if the top shatters.", "fit": 8, "crave": 9, "twist": 4, "ease": 8, "craft": 8},
]


def tally(card):
    total = 0
    for yard in YARD:
        mark = card[yard]
        if not 0 <= mark <= 10:
            raise ValueError("mark out of range for %r: %r" % (card["name"], mark))
        total += mark
    return total


def pick(cards):
    scored = []
    for card in cards:
        draft = card["draft"]
        if not 1 <= len(draft) <= 600:
            raise ValueError("draft %r breaks the 1-600 gate at %d characters" % (card["name"], len(draft)))
        if draft.strip() != draft:
            raise ValueError("draft %r must be trimmed" % card["name"])
        lowered = draft.lower()
        if any(phrase in lowered for phrase in STOCK):
            raise ValueError("draft %r leans on a stock phrase" % card["name"])
        scored.append((tally(card), -len(draft), card["name"], draft))
    scored.sort(reverse=True)
    best_total, _, best_name, best_draft = scored[0]
    if len(scored) > 1:
        second_total = scored[1][0]
        if best_total == second_total:
            raise ValueError("tie at the top between %r and %r" % (best_name, scored[1][2]))
    return best_draft


def guard(text):
    blob = text.encode("utf-8")
    if len(blob) != EXPECT_BYTES:
        raise ValueError("winner is %d bytes, expected %d" % (len(blob), EXPECT_BYTES))
    if sha256(blob).hexdigest() != EXPECT_DIGEST:
        raise ValueError("winner digest does not match the draft")
    if not text.startswith(EXPECT_START):
        raise ValueError("winner does not open as drafted")
    if not text.endswith(EXPECT_END):
        raise ValueError("winner does not close as drafted")
    if text.count("\n\n") != 4:
        raise ValueError("winner must hold a title plus four paragraphs")


def run():
    winner = pick(CANDIDATES)
    guard(winner)
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as handle:
        handle.write(winner)
    with open(OUT, encoding="utf-8") as handle:
        back = handle.read()
    if winner != back:
        raise ValueError("read-back mismatch: entry on disk differs from the chosen text")
    print("wrote %d bytes to %s" % (len(winner.encode("utf-8")), OUT))


if __name__ == "__main__": raise SystemExit(run())
