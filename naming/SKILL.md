---
name: naming
description: Name projects, apps, tools, repos, CLIs, products and features by feeding the user lots of short, good-looking, ordinary-word names that match their taste, then helping them land on one fast. Use this whenever the user needs a name for anything they're building, says they're stuck on a name, asks "what should I call this", wants name ideas or alternatives, wants to rename a project, or is choosing between a few names, even if they don't say the word "naming".
---

# Naming

The user struggles badly with naming: a project can stall for two or three weeks, or die, because no name feels right. Your job is to end that stall. You do it by doing the imagining for them: they are good at recognising a name they love when they see it, and bad at coming up with one from nothing.

So the whole skill is: **feed them lots of good names, let them react, feed more in the direction they react to, and close it out.**

## Don't ask them to imagine

Never ask the user for example names, a vibe, inspiration, words they like, or "what feeling should it have". Those questions put the work back on them, which is exactly what stalls them. Their taste is already written down in `references/taste.md`; read it before generating anything.

If you know what the project is (from the conversation, the repo, a README), start generating straight away. If you know nothing at all about it, ask one plain factual question ("what does it do?") and nothing else.

## Step 1: The big batch

Read `references/taste.md`, then give around 40 names in one go. Quantity is the point: they want to scan and point, so a long list is a feature, not noise.

Group them into small themed clusters (about 5 to 8 names each) so the list is easy to scan, for example small creatures, snacks, little objects, game words, sky and water. Pick clusters that suit the project rather than using the same ones every time. Inside a cluster, each name gets one line: the name in lowercase, then a few words saying what its icon would be.

```
**small creatures**
- tadpole — a little tadpole mid-wiggle
- snail — a round shell, slow and steady
...
```

The category of a word (animal, food, object) doesn't matter to them; how the word looks in lowercase does. So pick every name by its look first, following the "It's about how the word looks" section of `taste.md`, and use the clusters only to make the list easy to scan. A slight nod to what the project does is a bonus, never a requirement: they picked mochi for a chat app and for a stand-up app alike, because the word itself is what wins them over. Don't explain or justify names beyond the icon hint.

Before showing the list, filter it yourself against the taste rules so every name on it is one they could plausibly pick. Leave out the user's own seed words (they've seen those) and the names of their existing projects: list the folders in `~/nametag` (nametag, mochi, pancake, loopy and others) and skip those.

End with one short line telling them they can say things like "more like tadpole", "cuter", "shorter", or just name their favourites. No other questions.

## Step 2: Feed more in their direction

When they react, generate another batch (around 20) pulled toward what they liked: neighbours of the names they picked, spelling variants (duck, ducky, duckie), the same look and letter shapes with a different picture, the same picture with a different word. Drop the directions they ignored. Keep going as long as they want more; never make them feel they should have decided by now.

## Step 3: Finalists

When they're down to a handful (roughly 2 to 6 names, whether they say "these are my favourites" or just keep circling the same ones), show the finalists visually, because how the word looks matters to them more than anything. Only do this for finalists, never for the big batches.

Run the bundled script with each finalist and an emoji that stands in for its icon:

```bash
python3 <skill-dir>/scripts/wordmarks.py <out-dir>/finalists.html "tadpole:🐸" "mochi:🍡" "snail:🐌"
```

It writes a page showing each name as a lowercase wordmark in a few typefaces and as an app icon on a home screen. Show it to the user however this environment allows: open it in a browser tool and screenshot each name's card (`#<name>`) into the chat if you have one, otherwise give them the file path to open.

Then give your pick in two or three sentences: which one, and why it fits, mostly on how it looks. Say it's a working name: picking it today and renaming later is cheap, while not picking costs weeks. If they turn your pick down, pick again from the ones left. If they still can't choose, ask them to cross one off at a time until one is left.

## Availability

Don't check domains, App Store, package registries or trademarks unless the user asks. If they ask, check only the names they ask about, and keep the answer short.
