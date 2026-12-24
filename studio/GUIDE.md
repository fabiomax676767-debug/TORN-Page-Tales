# Torn Page Tales: how one day's story is made

YouTube channel "Torn Page Tales" (@tornpagetales-y1o, id UCqaaN26b6RvGf7XA4HSbNLA). Every day at least two English story Shorts. The owner wants variety, so a day is one of these:

- **A**: one story in two parts, Part 1 and Part 2 (paper-cut style), or
- **B**: two different standalone stories, no "Part 1" anywhere. At least one of them in the 3D toy-town style (section 6), the other in paper-cut style or also 3D.

Look at HISTORY.md and do not do the same kind more than two days in a row. The owner speaks German and wants no work with it. Reports to him are in German, short, plain words.

## 1. Set up (fresh workspace, about 5 minutes)

    cd studio && ./setup.sh

Everything it builds goes to /home/claude/build. Read `HISTORY.md` first: never repeat a premise, twist, title pattern or main setting from the last 20 stories.

## 2. Write the story

- Original every time. No retelling of a known creepypasta, film, book or true crime case, no real people. Mystery, thriller, eerie, sometimes warm or funny. Vary the genre: not two ghost stories in a row.
- Standalone stories: one strange rule or fact in the first sentence, a personal story that grows out of it, a turn at about 40 percent, the twist in the last quarter, and a last line that repeats an earlier line with a new meaning. 190 to 230 words, 60 to 95 seconds.
- Part 1 opens with the strangest fact in the first sentence (under 3 seconds). A new turn every 5 to 8 seconds. It ends on a line that makes Part 2 necessary.
- Part 2 opens by paying off or raising that line, turns the story once more, and ends on an image or sentence that stays.
- Spoken language: contractions, short and long sentences mixed. Read it as if telling a friend. No literary fragments in a row.
- One narrator plus one or two other voices with a few short lines. Dialogue makes it lively.
- 165 to 200 words per part. Each finished part must be longer than 60 and shorter than 90 seconds.
- Not allowed: gore, sexual content, suicide or self-harm, abuse shown on screen, hate, brand names, copyrighted characters, medical or political claims. A child may be in danger only by implication and never harmed on screen.
- YouTube does not pay for mass-produced, templated videos. So every story needs its own idea, its own pictures and its own sound cues.

Titles: at most 100 characters including hashtags. Hook, one emoji, "Part 1" or "Part 2" (only for two-part stories), then 3 or 4 hashtags that fit the story, ending in #shorts. Descriptions: about 10 words, for two-part stories ending in "Part 1 of 2." or "Part 2 of 2.".

What decides whether a Short spreads (checked 24 Dec 2026 against YouTube Help and statements by YouTube's Shorts lead): people watch instead of swiping away, and they watch to the end. Tags, country, posting time and number of uploads do not matter for recommendations. Therefore:

- Frame 1 already shows the strange thing, moving, with the first words on screen. No logo, no slow start.
- Cut every sentence that does not raise a question or answer one. The end card stays under 2.6 seconds.
- Since 1 Oct 2026 YouTube shows original videos more and copied ones less. In July 2026 it also excluded stories from payment that follow one emotional formula or feel interchangeable. So change genre, structure, setting, voices and ending from day to day, and do not make every story a sad twist.
- Never delete a video and upload it again: that counts as spam.
- Once a week look at average_view_percentage and views per video (Windsor `get_data`, connector youtube) and note in HISTORY.md what held people best.

## 3. Story folder

Copy the shape of `stories/the-911-call` to `stories/<slug>/`:

- `story.py`: META (slug, name, teaser for the end card, titles, descriptions, tags), ROLES (voices), EMPHASIS (words whose caption turns red), P1 and P2 (role, line, pause, tag). `{nine one one|911}` = spoken | shown. Tags are unique within a part. For a standalone story set `single=True` in META, give one title and one description, set `P2=[]` and use part 1 everywhere: the part label disappears and the end card says "A new story every day".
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
   `{"parts":[{"title","description","videoUrl","tags","publishAt"},{...}]}`. Two standalone stories are simply two entries. publishAt is ISO time with zone. Part 1 between 17:00 and 19:00 Berlin time, Part 2 four to six hours later, different minutes every day (viewers are mostly in the US). YouTube releases them itself.
   The workflow checks for the same title first, so it can be run again safely.
4. On 24 Dec 2026 the Zapier upload was throttled even right after 9:00 ("system_throttled_error"). Try it once with both videos and wait until the run has the status failed or finished. Uploading nothing while it is still running prevents doubles. If it failed, check that the videos are really not on the channel, then:
   - first video of the day with Buffer: `upload_asset` with the raw link, `create_post`, YouTube channel, type short, category 24, public, not made for kids, mode customScheduled. Buffer takes one YouTube video a day.
   - second video with Windsor: `youtube_upload_video`, account 255128, category 24, privacy private, publish_at, made_for_kids false. Also one a day. Then set defaultLanguage and defaultAudioLanguage to en with a PUT on /videos (part=snippet, send title, description, tags and categoryId again).
   This way worked on 24 Dec 2026. Never upload the same video twice and never work around a limit in any other way.
   Never mark a video as made for kids: the stories are for teenagers and adults, and the owner does not want it.
5. Verify on YouTube (Zapier, YouTube GET request on /videos with part=status,processingDetails) that both are processed and scheduled.
6. TikTok: every video also goes to the owner's TikTok account through Buffer. `upload_asset` with the raw GitHub link, then `create_post` with schedulingType automatic, mode customScheduled, `metadata.tiktok.isAiGenerated` true (TikTok wants AI voices labelled). Caption: the hook, for two-part stories "Part 1" or "Part 2", at most 5 hashtags, no #shorts. First video 13:00 to 18:00 Berlin time, second three to six hours later, other minutes than YouTube. Buffer's free plan holds 10 scheduled posts per channel.
   Also look at yesterday's posts (`list_posts` without a status filter: with several statuses it returned nothing although posts were scheduled) and report anything that did not go out.
7. Tell the owner in German in 3 to 5 lines: story, times, links, anything that went wrong. Never say something is online that was not checked.

If something cannot be finished well, publish nothing that day and say so. A bad video is worse than none.

## 6. 3D toy-town style

Example: `stories/pay-with-memories`. The owner likes stories of the kind "In my town, everybody ...": a small bright toy town with one strange rule, told by somebody it hurt. Every story needs a rule of its own. Never copy a story, line or character from a video that somebody sent or that you saw, and never build figures that look like Roblox, Lego, Minecraft or any other brand: use our own round peg people from `world3d/kit.js`.

- `world.js` in the story folder draws everything: `export function draw(t, T)`. `T.tag`, `T.cut`, `T.words`, `T.env` (voice loudness, for mouths) and `T.end` come from the voice files. `direct.py` can be copied unchanged.
- `kit.js` gives you `Person` (skin, hair, clothes; `.act(t, mood, {talk, tears, look, turn})` with moods calm, happy, smile, sad, worry, sick, angry, shock; `.arms`, `.walk`, `.sit`, `.at`), `jar`, `icons`, `house`, `tree`, `flakes`, `sign`, `sky`, `sun`, `hemi`, `lamp`, `halo`, `box`, `cyl`, `sph`, `cap`, and `shot(t, a, b, from, to)` for the camera ([x, y, z, look x, y, z, angle]). Add new props to kit.js.
- Build at least three new places per story. Reusing kit.js is fine, reusing a whole scene is not.
- Rules learned: faces are flat on the front, so turn people half to the camera in dialogue. Keep props away from faces. People in bed: hide the legs. Heads fill at most half the width. The caption covers y 1290 to 1400.
- Music: `sound.py` of the example has a music box, pads and small chimes. Change melody, chords and mood for each story.
- Draw a contact sheet with about 30 times and look at every shot before the full render: a 3D frame takes about half a second, a video about 25 minutes. Then `./render_long.sh stories/<slug> 1` in the background, and `finish.sh` as usual.
