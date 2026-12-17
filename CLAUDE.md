# How to add ideas to this repo

This repo holds the idea bank for the CUTLAB Android app. The app downloads `ideas.json` from the `main` branch and shows it to the owner. The owner works in video editing, animation and AI content, and posts reels on Instagram. All idea text is written in Egyptian Arabic.

## Each weekly batch

1. **Add 20 new ideas, about 4 per category:**
   - `mystery`: true, dark, cinematic stories in the style of the owner's nuclear-disaster video. Strange true events, disasters, and unsolved mysteries.
   - `montage`: one editing technique per reel.
   - `animation`: one animation principle or technique per reel.
   - `ai`: practical AI-video workflows and tests.
   - `bts`: behind the scenes, for example a breakdown or a before/after.
2. **Look for what is timely before writing.** Search the web for:
   - anniversaries in the coming two weeks of real events that fit `mystery`;
   - new AI-video or editing tool releases;
   - reel formats in these niches that are getting attention right now.

   Prefer ideas that fit these.
3. **Get the facts right.** Every fact in a `mystery` idea (dates, numbers, names, what happened) must come from a source you checked. Put the source URLs in `sources`. If two sources disagree, use the cautious wording. Never present a theory as settled.
4. **No repeats, ever.** The owner never wants an idea they have seen or made before.
   - Read every existing `title` and `sub` in `ideas.json`, and do not repeat a story, technique or tool topic that is already there.
   - Read `done.json`: these are topics the owner already made videos about. Never suggest any of them again, not even from a different angle.
   - If a topic is close to one of these (the same event, the same technique, or the same tool demo), skip it.
   - `validate.py` blocks any idea whose title, sub, hook or tags contain a keyword from `done.json`. Do not get around it by rewording.
5. **IDs and dates:**
   - Continue each category's numbering: `mys-`, `mon-`, `ani-`, `ai-`, `bts-` followed by 3 digits.
   - Never change or reuse an existing `id`.
   - Set `added` and the top-level `updated` to today's date.
   - Set `batch` to `YYYY-MM-DD-weekly`.
6. **Fields:**
   - `length` must be 30, 45 or 60.
   - `beats` start at `00:00`, rise in order, and end before `length`.
   - `hook` is one short spoken sentence in Egyptian Arabic.
7. **Never delete or edit** existing ideas, unless one is factually wrong. Then fix it, and say so in the commit message.
8. Run `python3 validate.py`. It must report 0 problems.
9. Commit to `main` with the message `Add weekly ideas YYYY-MM-DD (N ideas)`. Push straight to `main`, with no pull request.
