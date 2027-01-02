"""Texts of /who, "Which Tanetto are you?" (English only). Order of the types: T. Checks: python3 _site_src/who_texts.py

Q: (question, the Tanetto who asks it, 4 answers (text, type, second type, what the one who asks says back)).
R: each result: said (bold line), truth (italic line), roast (3 sentences), red flag, green flag, tiny habit.
P: the 28 pairs, (left, right): bold line, italic line, house rule. In the jokes "one" is the left one, "the other" the right one.
"""
T = ["sprout", "otter", "firefly", "cat", "fox", "penguin", "dragon"]
NAME = dict(sprout="Germo", otter="Ondi", firefly="Lumi", cat="Miko", fox="Rufi", penguin="Pingo", dragon="Dori")
TWO = dict(sprout="Two Sprouts", otter="Two Otters", firefly="Two Fireflies", cat="Two Cats", fox="Two Foxes", penguin="Two Penguins", dragon="Two Dragons")
PLUS = ["cat", "fox", "penguin", "dragon"]

Q = [
    ("The group chat has 84 new messages.", "sprout", [
        ("Mute. A year feels right.", "cat", "sprout", "A year! That's almost two leaves."),
        ("I read all 84. I'll reply on Thursday.", "sprout", "firefly", "Thursday? Slow down."),
        ("I scroll up. I have to know who Dave is.", "fox", "otter", "I've been here since spring. I don't know either."),
        ("About 60 of those are me.", "otter", "penguin", "Lovely. I'm on number four.")]),
    ("Your alarm goes off.", "penguin", [
        ("That's alarm four. They work as a team.", "firefly", "sprout", "Do they get a break?"),
        ("I was up first. It looked embarrassed.", "penguin", "fox", "Same. I was already outside."),
        ("We negotiate. I have demands.", "cat", "firefly", "I offered mine 5 a.m. It accepted."),
        ("I say sorry to it. Then I turn it off.", "dragon", "sprout", "It forgives you. I checked.")]),
    ("Tonight's plans just fell through.", "cat", [
        ("I'm already there. I ordered bread.", "penguin", "dragon", "Bread is a plan."),
        ("I type “oh no!” from under a blanket.", "cat", "firefly", "Scoot over."),
        ("Perfect. I've been saving a tunnel for this.", "fox", "penguin", "Tell the tunnel I said no."),
        ("I say it's totally fine. Eleven times.", "dragon", "penguin", "I believed you until four.")]),
    ("The waiter brings you the wrong dish.", "dragon", [
        ("I eat it. It's my dish now.", "dragon", "sprout", "I wrote mine a thank-you card."),
        ("Great. I'd never have ordered this.", "fox", "otter", "So brave. Is it still moving?"),
        ("I look at my friend. Now neither of us can speak.", "otter", "dragon", "I laughed once. They had to replace the curtains."),
        ("I notice near the end.", "sprout", "cat", "It would be rude to stop now.")]),
    ("You have to make an actual phone call.", "fox", [
        ("I rehearse. Then I answer “hello” with “you too.”", "dragon", "otter", "Bold opening. Keep them guessing."),
        ("It's on my list. It was on last year's list.", "sprout", "cat", "At this point it's a landmark."),
        ("I pace. By the end I need a bus home.", "fox", "penguin", "Anything good out there?"),
        ("I finally feel ready. It's 1 a.m.", "firefly", "fox", "Somewhere it's lunchtime. Call them.")]),
    ("A friend needs help moving on Saturday.", "otter", [
        ("I'm there at 7. They said 10.", "penguin", "dragon", "Were they dressed?"),
        ("I miss all the lifting. I bring soup at 9 p.m.", "firefly", "otter", "Is there soup left?"),
        ("I find a box of old photos. All work stops.", "otter", "fox", "Show me the haircut one."),
        ("I have a thing. The thing is a sofa.", "cat", "firefly", "Sounds heavy. Stay with it.")]),
    ("It's 11:47 p.m. What are you up to?", "firefly", [
        ("Learning how bridges stay up.", "firefly", "fox", "Wait until you get to lighthouses."),
        ("Asleep. Tomorrow's socks are already out.", "penguin", "cat", "Goodnight. I'll keep the light on."),
        ("Last video. This is the ninth last video.", "otter", "firefly", "Nine is nothing. Send it to me."),
        ("Replying to something from lunch.", "sprout", "dragon", "No rush. It's still today. Barely.")]),
]

R = {
    "sprout": dict(said="Said “replying now.”", truth="That was Tuesday.",
        roast="You read it, you smiled, and you answered beautifully in your head. You've been about to repot that plant for three springs, and the plant has stopped asking. Once you care about someone you're basically furniture: always there, hard to move, slightly in the sun.",
        red="You send “sorry, just saw this!” about things from another season.",
        green="Long after everyone else has moved on, you're the one asking how it went.",
        habit="Answer one message the moment you read it. “Ha, yes, Thursday” is practically a letter."),
    "otter": dict(said="Said “funny story.”", truth="Couldn't finish it.",
        roast="You start laughing two sentences before the joke, so nobody has ever heard the joke. You keep the ticket, the napkin and one pebble from every good day. You send a video and call a minute later to ask if they're at the good part yet.",
        red="Every coat you own has a pebble in it, and you call this a system.",
        green="You remember a tiny thing someone said in March, and in December it turns up wrapped.",
        habit="Once a day, put one thing back where it lives. Not the pebbles. The pebbles live in the coat."),
    "firefly": dict(said="Said “early night.”", truth="It's 2 a.m.",
        roast="You announce an early night, then learn how lighthouses work. Your best ideas arrive at 1 a.m., and none of them has ever survived breakfast. Your window is the last one lit on the street, and your friends treat it as a help desk.",
        red="“Last episode” is a show you've been watching for years.",
        green="When a friend can't sleep, you've already replied.",
        habit="Charge your phone across the room tonight. The lighthouses will still be there in the morning."),
    "cat": dict(said="Said “maybe.”", truth="Was never going.",
        roast="You vote yes in the poll, because a poll doesn't need shoes. When the plan falls through you type “oh no!” with one hand and reach for the blanket with the other. But three nights a year you do go out, and you're the best person there until 9:15, when you leave.",
        red="“I'll see how I feel.” You know how you feel.",
        green="When you do show up, nobody has to wonder whether you wanted to.",
        habit="Put your shoes on before you decide. If it's still a no, at least it's a no with shoes on."),
    "fox": dict(said="Said “shortcut.”", truth="Now in another county.",
        roast="You went out for milk and came home with a lamp, a new friend and no milk. You have eleven hobbies, all of them in week two. To you, directions are one person's opinion.",
        red="You only say “it'll be an adventure” once we're already lost.",
        green="Every story your friends still tell starts with you holding the map upside down.",
        habit="Finish one thing a day. A cup of tea counts. You have never seen the bottom of a cup."),
    "penguin": dict(said="Said “on my way.”", truth="Actually was.",
        roast="You say yes before the question is finished. You get there ten minutes early, then walk around the block so nobody finds out. You once slipped on the way, got up, and apologized for the delay.",
        red="Someone asks “who can help me move?” and you answer in four seconds.",
        green="Someone asks “who can help me move?” and you answer in four seconds.",
        habit="Drink a glass of water before you say yes. It's good for you, and nobody can hand you a sofa mid-sip."),
    "dragon": dict(said="Said “no worries!”", truth="There were worries.",
        roast="You rehearse the complaint all the way to the counter, then say thank you and leave a tip. You have apologized to a chair, an automatic door and, once, a mannequin. But let one person be rude to your friend, and the whole table goes very, very quiet.",
        red="Your “just a gentle reminder” is in its third month as a draft.",
        green="You'd breathe fire for your friends, and then you'd help sweep up the ash.",
        habit="Once this week, send the wrong soup back. Start with “actually.” A little smoke is normal."),
}

P = {
    ("sprout", "sprout"): ("Your last chat had three messages.", "It was a wonderful year.", "Nobody is late if nobody said when."),
    ("otter", "sprout"): ("One told a joke on Sunday.", "The other just laughed. It's Wednesday.", "Laugh whenever it arrives."),
    ("firefly", "sprout"): ("Text sent: 1 a.m.", "Reply: also 1 a.m. A week later.", "It still counts as one conversation."),
    ("sprout", "cat"): ("A reply takes four days.", "You were both hoping for five.", "No follow-ups. It's peaceful here."),
    ("fox", "sprout"): ("One has been to nine places today.", "The other is still saying goodbye at the first.", "One brings the stories. The other keeps the kettle on."),
    ("penguin", "sprout"): ("One is waiting downstairs.", "The other is choosing a sock.", "Dinner's at eight. Tell the Sprout six. Don't tell the Penguin until seven."),
    ("dragon", "sprout"): ("“You pick.” “No, you pick.”", "The restaurant has closed.", "Somebody has to want pizza. It can be you."),
    ("otter", "otter"): ("Nobody knows how the joke ends.", "You're the ones telling it.", "All pebbles are shared. Except the good one."),
    ("otter", "firefly"): ("One sends a video at 3 a.m.", "The other has seen it. And has notes.", "Last one laughing turns off the lamp."),
    ("otter", "cat"): ("One brings home a pebble.", "The other pushes it off the table.", "Three pebbles on the table. None by evening."),
    ("fox", "otter"): ("One says “watch this.”", "The other films it. It's all wheezing.", "Delete nothing. Save it for the wedding."),
    ("penguin", "otter"): ("One slips on the ice.", "The other will help once they can breathe.", "First check for injuries. Then laugh. Try to keep the order."),
    ("dragon", "otter"): ("One apologizes to a chair.", "The other has to leave the room.", "Nobody laughs until the Dragon laughs. So, four seconds."),
    ("firefly", "firefly"): ("You both said “early night.”", "At 11. At 1. And again at 3.", "“Okay, last thing” must be followed by only one thing."),
    ("firefly", "cat"): ("Between you: one lamp, one blanket.", "Last seen outdoors in October.", "“Still up?” counts as going out."),
    ("fox", "firefly"): ("It's 2 a.m. and you have a plan.", "It needs a ladder.", "No plan made after midnight may include the word “roof.”"),
    ("penguin", "firefly"): ("You always have breakfast together.", "For one of you it's a midnight snack.", "“Good morning” and “goodnight” are the same text."),
    ("dragon", "firefly"): ("One texted “ok.” With a period.", "Emergency meeting, 1 a.m.", "After midnight, nobody is annoyed with you. They're asleep."),
    ("cat", "cat"): ("You've been planning dinner for two years.", "It's going perfectly.", "Whoever cancels second owes the first a thank-you note."),
    ("fox", "cat"): ("One wants to see the tunnel.", "The other wants to see a photo of it.", "“It's ten minutes away” doesn't count if the Fox says it."),
    ("cat", "penguin"): ("One cancels the plan.", "The other is already at the door.", "The Penguin may ring once."),
    ("cat", "dragon"): ("One says no.", "The other sends flowers to apologize for it.", "The Cat makes the phone calls. The Dragon signs the cards."),
    ("fox", "fox"): ("You both know the way.", "It's not the same way.", "One of you has to remember where the car is."),
    ("fox", "penguin"): ("One knows a shortcut.", "The other knows to pack dinner.", "The Fox leads. The Penguin quietly holds the map."),
    ("fox", "dragon"): ("One says “nobody will mind.”", "The other has already said sorry.", "The Fox opens the gate. The Dragon closes it and leaves a note."),
    ("penguin", "penguin"): ("You said eight.", "You were both there at seven, hiding.", "Nobody helps anybody move before 9 a.m."),
    ("penguin", "dragon"): ("You both held the door.", "That was an hour ago.", "Toss a coin for who goes first. Don't apologize to the coin."),
    ("dragon", "dragon"): ("Two wrong dishes.", "Two enormous tips.", "One of you has to send the soup back. Not today."),
}


def spread():
    """Share of each result over all the 4^7 ways to answer (the same as answering at random). The same rule as in site/who.js."""
    from itertools import product
    n = dict.fromkeys(T, 0)
    for pick in product(range(4), repeat=7):
        n[result(pick)] += 1
    return {k: 100 * v / 4 ** 7 for k, v in n.items()}


def result(pick):
    s, last = dict.fromkeys(T, 0), {}
    for i, a in enumerate(pick):
        _x, one, two, _r = Q[i][2][a]
        s[one] += 3
        s[two] += 1
        last[one] = i
    return max(T, key=lambda k: (s[k], last.get(k, -1), -T.index(k)))


def check():
    assert len(P) == 28 and {frozenset(k) for k in P} == {frozenset((a, b)) for a in T for b in T}
    for t in T:
        assert sum(a[1] == t for q in Q for a in q[2]) == 4, t
        pick = [next((i for i, a in enumerate(q[2]) if a[1] == t), next((i for i, a in enumerate(q[2]) if a[2] == t), 0)) for q in Q]
        assert result(pick) == t, t  # who always answers like a Cat is a Cat
    lines = [x for v in P.values() for x in v]
    assert len(set(lines)) == len(lines)
    assert all(9 <= v <= 20 for v in spread().values()), spread()


if __name__ == "__main__":
    import random
    print({k: round(v, 1) for k, v in spread().items()})
    n = dict.fromkeys(T, 0)
    for _ in range(100000):
        n[result([random.randrange(4) for _q in Q])] += 1
    print(n)
    worst = {}
    from itertools import product
    for p in product(range(4), repeat=7):
        r = result(p); c = sum(Q[i][2][a][1] == r for i, a in enumerate(p)); worst[c] = worst.get(c, 0) + 1
    print("answers of the result's own type:", worst)
    check()
