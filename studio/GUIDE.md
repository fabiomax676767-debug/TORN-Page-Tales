# Torn Page Tales: how one day's story is made

YouTube channel "Torn Page Tales" (@tornpagetales-y1o, id UCqaaN26b6RvGf7XA4HSbNLA). Every day one new English mystery story in two Shorts, Part 1 and Part 2. The owner speaks German and wants no work with it. Reports to him are in German, short, plain words.

## 1. Set up (fresh workspace, about 5 minutes)

    cd studio && ./setup.sh

Everything it builds goes to /home/claude/build. Read `HISTORY.md` first: never repeat a premise, twist, title pattern or main setting from the last 20 stories.

## 2. Write the story

- Original every time. No retelling of a known creepypasta, film, book or true crime case, no real people. Mystery, thriller, eerie, sometimes warm or funny. Vary the genre: not two ghost stories in a row.
- Part 1 opens with the strangest fact in the first sentence (under 3 seconds). A new turn every 5 to 8 seconds. It ends on a line that makes Part 2 necessary.
- Part 2 opens by paying off or raising that line, turns the story once more, and ends on an image or sentence that stays.
- Spoken language: contractions, short and long sentences mixed. Read it as if telling a friend. No literary fragments in a row.
- One narrator plus one or two other voices with a few short lines. Dialogue makes it lively.
- 165 to 200 words per part. Each finished part must be longer than 60 and shorter than 90 seconds.
- Not allowed: gore, sexual content, suicide or self-harm, abuse shown on screen, hate, brand names, copyrighted characters, medical or political claims. A child may be in danger only by implication and never harmed on screen.
- YouTube does not pay for mass-produced, templated videos. So every story needs its own idea, its own pictures and its own sound cues.

Titles: at most 100 characters including hashtags. Hook, one emoji, "Part 1" or "Part 2", then 3 or 4 hashtags that fit the story, ending in #shorts. Descriptions: about 10 words, ending in "Part 1 of 2." or "Part 2 of 2.".

## 3. Story folder

Copy the shape of `stories/the-911-call` to `stories/<slug>/`:

- `story.py`: META (slug, name, teaser for the end card, titles, descriptions, tags), ROLES (voices), EMPHASIS (words whose caption turns red), P1 and P2 (role, line, pause, tag). `{nine one one|911}` = spoken | shown. Tags are unique within a part.
- `direct.py`: pictures. Runs inside render.py. Defines `seg(f,t)`, `END`, `TOT`, `EXTRA` for part "1" and "2".
- `sound.py`: music and effects. Runs inside audio.py. Defines `mu`, `ht`, `dr` and adds hits.

Voices: narrator `engine="pocket"` always. Others: `kokoro` (voices such as af_nicole = whisper, af_bella, am_onyx, bm_george; `pitch` above 1 = younger) or `super` (sid 0 to 4 female, 5 to 9 male). `fx`: phone, radio, wall (behind a door) or none.

Helpers in direct.py: `c[i]` start of line i, `st`/`en` line start and end, `wt(tag, word)` second at which a word is spoken (lower case, letters and digits only), `cam(t,a,b,z0,z1,x0,x1,y0,y1,punch=[...])`, `P(t,a,b)` progress 0 to 1, `ease`, `LZ(...)` lazy set, `envl(role)` loudness of a voice, `glow`/`addglow`.

Sets in `sets.py` that can be reused: Exterior (lighthouse, calm or storm), Book, Room, Door, Match, Split, Page, Puddle, Desk (operator), Call (waveform screen), House, Bed (yellow or blue room), Under (below the bed), Items, Tape, File, Line. At least 3 new sets or clearly new pictures per story: write them as new classes with `torn()`, `blit()`, `B()`, `stripe_text()` in the same paper-cut style and add them to `sets.py` under a comment with the story name. Keep the subject between y 250 and 1180: captions sit near y 1345, YouTube covers the bottom 350 px and the right edge.
A cut or a clear change at least every 4 seconds.

## 4. Produce

    python3 voice.py stories/<slug>            # every line must say OK; reword a line that says BAD
    python3 render.py stories/<slug> 1 0.3 3 6 ...   # contact sheet: look at it, fix, repeat; same for part 2
    python3 audio.py stories/<slug> 1 ; python3 audio.py stories/<slug> 2
    python3 render.py stories/<slug> 1 & python3 render.py stories/<slug> 2 & wait    # about 3 minutes, use a 10 minute timeout
    ./finish.sh stories/<slug> 1 ; ./finish.sh stories/<slug> 2

audio.py needs the timeline that render.py writes, so draw a contact sheet first. Check: length over 60 seconds, the recognizer hears the right words, stills look right, titles under 100 characters.

## 5. Publish

1. Code and story folder go to branch `main`, with a new line in `HISTORY.md`.
2. The two mp4 files go to a branch of their own named `video-YYYY-MM-DD`, made with `git checkout --orphan`, holding only these two files. Never force-push, never put mp4 files on `main` (it would grow by 90 MB a day).
   Link: https://raw.githubusercontent.com/fabiomax676767-debug/TORN-Page-Tales/video-YYYY-MM-DD/<file>.mp4
3. Upload only after 9:00 Berlin time: YouTube's daily upload quotas reset then. Run the Zapier workflow "Torn Page Tales - Upload Story" (id 01a2a5d8-3951-7153-a8ce-3fd934f99fe4) with `run_workflow` and
   `{"parts":[{"title","description","videoUrl","tags","publishAt"},{...}]}`. publishAt is ISO time with zone. Part 1 between 17:00 and 19:00 Berlin time, Part 2 four to six hours later, different minutes every day (viewers are mostly in the US). YouTube releases them itself.
   The workflow checks for the same title first, so it can be run again safely.
4. If it fails with 429: upload Part 1 with Windsor (`youtube_upload_video`, account 255128, private, publish_at). The free Windsor plan allows one upload a day. Try the Zapier workflow again for Part 2 thirty minutes later. Never work around a limit in any other way.
5. Verify on YouTube (Zapier, YouTube GET request on /videos with part=status,processingDetails) that both are processed and scheduled.
6. Tell the owner in German in 3 to 5 lines: story, times, links, anything that went wrong. Never say something is online that was not checked.

If something cannot be finished well, publish nothing that day and say so. A bad video is worse than none.
