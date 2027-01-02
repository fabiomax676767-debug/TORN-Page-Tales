# Torn Page Tales: how one day's story is made

YouTube channel "Torn Page Tales" (@tornpagetales-y1o, id UCqaaN26b6RvGf7XA4HSbNLA). **Since 24 Dec 2026 everything is in German**: spoken text, captions, signs in the pictures, titles, descriptions and hashtags. The audience is in Germany, Austria and Switzerland. 

**Changed again, owner's order found in the run of 31 Dec 2026. This goes before the programme and the "In meiner Stadt ..." rules below:** no more "In dieser Stadt" stories. Every new video is a first-person film with an open end (section "Second format"). One story has 3 to 5 episodes, every episode ends with two real choices, A and B, and the comments decide how it goes on. So:
- An episode can only be made after the vote on the one before. First thing in every run: read the comments under the newest episode of each running series (Zapier GET /commentThreads with videoId), count A and B (also words like "zum Tier"), and make the next episode with the winner. The episode must have been online for at least 12 hours. No votes or a tie: wait a day and do not invent a result; after two days without votes take the more exciting choice, and do not say in the film that the viewers chose it.
- Two series run side by side (now: "Das Eis bricht" and "Der Aufzug"), one episode of each per day. When one ends after 3 to 5 episodes, start a new one in another place. The last episode has a real ending and no vote.
- Two good films a day are enough. The day to produce for is therefore the next day, not the day after.
- He also asked for videos "1:1" like his own Roblox uploads, made in Roblox Studio on his PC. The cloud run cannot reach his PC, and we do not copy the look of Roblox.

**Changed on 27 Dec 2026 by the owner: the stories go to YouTube only. Nothing is uploaded or scheduled on TikTok any more; the stories that were planned there are drafts in Buffer and stay drafts. This goes before everything below that says TikTok.** The day to produce for is the next one without a 13:00 YouTube video in Buffer.

**The programme (owner's order of 24 Dec 2026): every day three videos, at 13:00, 17:00 and 20:00 Berlin time, the same video at the same minute on TikTok and on YouTube.** Not at other times and not spread out. Videos are made for the next day that does not have three videos in Buffer yet (since 25 Dec that is the day after tomorrow), so a run that is late or fails does not leave a gap.

**Since 25 Dec 2026 every new video is in the 3D style (section 6) and of one kind: a colourful toy town with one hard rule.** Numbers from TikTok on 24 Dec: "In dieser Stadt bezahlst du mit Erinnerungen" had 34 likes after 3.5 hours and 60 after 5.5 hours. The paper-cut story "Der Notruf" had 3 likes after 6.5 hours; the owner dislikes it and does not want this style or this kind of horror story any more. His order: "Mach lieber solche."

What made it work, and what every new story needs:

- The first sentence is the rule: "In meiner Stadt ...". Strange, understood at once, and seen in the picture at the same second.
- Two or three quick, funny or shocking examples of the rule, then the cruel side of it.
- One family. Somebody loves somebody and breaks or pays the rule for that person. Real danger or a hard choice in the middle (water, fire, illness, a gate that closes).
- A turn nobody expects, and a last line that gives the first sentence a new meaning. The end may be sad, proud, warm or creepy, not always the same.
- Every story has its own rule, place, colours, danger and ending. Never the same plot with another word in it: YouTube does not pay for interchangeable stories, and viewers notice.

A day is three different standalone stories. Mix the moods: one with action and danger, one that touches the heart, one that is funny, eerie or surprising. A story in two parts is possible (17:00 and 20:00) but at most once a week.

Own ideas that are still free (cross out what was used, add new ones): once a year one person is drawn by lot whom everybody forgets (careful: close to the vanishing houses); the town is only as big as the number of people who greet each other; every word you say can be read over your head for a day; you can lend somebody your courage, but only once; the first person you wake up in the morning decides your day; everything you break mends itself if you admit it.

Already used: batteries, shrinking, vanishing houses, honest mirror images, lava floor, sounds that cost money, rewinding one day, birthday wishes that rob the neighbour, weather over the head, ropes made of promises, getting older by laughing, a million steps, rubbish that comes back twice as big, falling asleep when nobody thinks of you, secrets that make you heavy, shadows that quit, one door in life that leads anywhere.

Look at HISTORY.md first. The owner speaks German and wants no work with it. Reports to him are in German, short, plain words.

## 1. Set up (fresh workspace, about 5 minutes)

    cd studio && ./setup.sh

Everything it builds goes to /home/claude/build. Read `HISTORY.md` first: never repeat a premise, twist or main setting from the last 20 stories. Titles may keep the series pattern "In dieser Stadt ...", it is what viewers recognise.

## 2. Write the story

- Original every time. No retelling of a known creepypasta, film, book or true crime case, no real people. Mystery, thriller, eerie, sometimes warm or funny. Vary the genre: not two ghost stories in a row.
- Standalone stories: one strange rule or fact in the first sentence, a personal story that grows out of it, a turn at about 40 percent, the twist in the last quarter, and a last line that repeats an earlier line with a new meaning. 180 to 220 German words, 60 to 95 seconds.
- Part 1 opens with the strangest fact in the first sentence (under 3 seconds). A new turn every 5 to 8 seconds. It ends on a line that makes Part 2 necessary.
- Part 2 opens by paying off or raising that line, turns the story once more, and ends on an image or sentence that stays.
- Natural spoken German, the way a young person tells a friend something: Perfekt instead of Präteritum, "hab" instead of "habe", short and long sentences mixed. Think in German, never translate word by word. German settings where it fits (Notruf, Polizeistreife, Ahornweg 14). Read it as if telling a friend. No literary fragments in a row.
- One narrator plus one or two other voices with a few short lines. Dialogue makes it lively.
- 150 to 185 German words per part. Each finished part must be longer than 60 and shorter than 90 seconds.
- Not allowed: gore, sexual content, suicide or self-harm, abuse shown on screen, hate, brand names, copyrighted characters, medical or political claims. A child may be in danger only by implication and never harmed on screen.
- YouTube does not pay for mass-produced, templated videos. So every story needs its own idea, its own pictures and its own sound cues.

Titles in German: at most 100 characters including hashtags. Hook, one emoji, "Teil 1" or "Teil 2" (only for two-part stories), then 3 or 4 hashtags, ending in #shorts: `#storytime #kurzgeschichte #animation #shorts`, with one swapped for a tag about the story when it fits (#traurig, #spannend). Title and tags together stay under 98 characters. Descriptions: about 10 German words, for two-part stories ending in "Teil 1 von 2." or "Teil 2 von 2.".

What decides whether a Short spreads (checked 24 Dec 2026 against YouTube Help and statements by YouTube's Shorts lead): people watch instead of swiping away, and they watch to the end. Tags, country, posting time and number of uploads do not matter for recommendations. Therefore:

- The owner's TikTok shows how much the first second counts: a German 3D story there got 21,700 views but was watched for only 1.4 seconds on average. The first sentence must be the strangest one, with a picture that moves at once.
- Frame 1 already shows the strange thing, moving, with the first words on screen. No logo, no slow start.
- Cut every sentence that does not raise a question or answer one. The end card stays under 2.6 seconds.
- Since 1 Oct 2026 YouTube shows original videos more and copied ones less. In July 2026 it also excluded stories from payment that follow one emotional formula or feel interchangeable. So change genre, structure, setting, voices and ending from day to day, and do not make every story a sad twist.
- Never delete a video and upload it again: that counts as spam.
- Once a week look at average_view_percentage and views per video (Windsor `get_data`, connector youtube) and note in HISTORY.md what held people best.

## 3. Story folder

Copy the shape of `stories/der-notruf` (paper-cut, two parts) or `stories/bezahlt-mit-erinnerungen` (3D, standalone) to `stories/<slug>/`:

- `story.py`: META (slug, name, teaser for the end card, titles, descriptions, tags), ROLES (voices), EMPHASIS (words whose caption turns red), P1 and P2 (role, line, pause, tag). `{drei Uhr zwölf|3:12 Uhr}` = spoken | shown. `lang="de"` in META is required: it switches voices, speech check, part label and end card to German. `signs` in META translates English words that are built into old sets, `alias` is only for scenes copied from an English story, new stories do not need it. Tags are unique within a part. For a standalone story set `single=True` in META, give one title and one description, set `P2=[]` and use part 1 everywhere: the part label disappears and the end card says "A new story every day".
- `direct.py`: pictures. Runs inside render.py. Defines `seg(f,t)`, `END`, `TOT`, `EXTRA` for part "1" and "2".
- `sound.py`: music and effects. Runs inside audio.py. Defines `mu`, `ht`, `dr` and adds hits.

Voices for German: always `engine="super3"` (Supertonic 3). Female: sid 0, 1 (high, lively), 2 (warm), 3 (bright, good for a girl with pitch 1.16), 4 (calm). Male: 5 (young, lively: narrator for young characters), 6 (deep: narrator for scary stories), 7 (fast), 8 (neutral), 9 (very deep: old men). `speed` 1.10 and `pace` 16.5 for the narrator, about 0.95 for others; `pitch` above 1 = younger. The other engines (pocket, kokoro, super) speak only English. voice.py keeps every finished line, so after changing one line only that one is spoken again. `fx`: phone, radio, wall (behind a door) or none.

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
2. The mp4 files go to a branch of their own named after the day they are published, `video-YYYY-MM-DD`, made with `git checkout --orphan`, holding only these files. Never force-push, never put mp4 files on `main` (it would grow by 160 MB a day).
   Link: https://raw.githubusercontent.com/fabiomax676767-debug/TORN-Page-Tales/video-YYYY-MM-DD/<file>.mp4
3. The three slots of a day and how each one gets onto YouTube. Buffer free allows one YouTube Short a day, Windsor free one upload a day (count resets at 9:00 Berlin). Zapier's YouTube upload was throttled at all five attempts on 24 Dec 2026, do not use it.
   - **13:00**: Buffer, scheduled the day before: `upload_asset` with the raw link, `create_post`, YouTube channel, type short, category 24, public, not made for kids, mode customScheduled, dueAt 13:00.
   - **17:00**: Windsor, uploaded on the morning of the same day: `youtube_upload_video`, account 255128, category 24, privacy private, made_for_kids false, publish_at today 17:00. Then set defaultLanguage and defaultAudioLanguage to de with a PUT on /videos (part=snippet, send title, description, tags and categoryId again).
   - **20:00**: Metricool (`createScheduledPost`, blogId 9235180, linked since 25 Dec 2026). `info` is a JSON string: `autoPublish` true, `media` [raw link], `providers` [{"network":"youtube"}], `publicationDate` {"dateTime":"YYYY-MM-DDT20:00:00","timezone":"Europe/Berlin"}, `text` = description, `youtubeData` {title, type "short", privacy "public", tags, category "ENTERTAINMENT", madeForKids false}. The free plan publishes 20 posts per calendar month (the count starts again on the 1st), so use it for the 20:00 video only. When the 20 are used up or the tools are missing, the 20:00 video goes to TikTok only and is noted in HISTORY.md under "Not on YouTube yet".
   - **Limits seen on 31 Dec 2026:** Buffer refused the 13:00 posts of 29 and 30 Dec ("over this channel's daily posting limit") although only one a day was planned. Metricool refused 30 Dec: free accounts can publish only 4 YouTube videos a month for now, not 20. Windsor is the one that always worked. On 1 Jan 2027 Buffer answered that automatic publishing to YouTube is not available on its Free plan any more. So: main video with Windsor (one a day), second one with Metricool while its 4 a month last. Buffer is out unless it accepts posts again. Always check the next morning that a post really went out; a scheduled post is not a published one.
   - Whenever a YouTube way is free, first bring up what is listed there.
   First check that a video is not on the channel already. Never upload the same video twice and never work around a limit in any other way.
   Never mark a video as made for kids: the stories are for teenagers and adults, and the owner does not want it.
4. Verify on YouTube (Zapier, YouTube GET request on /videos with part=status,processingDetails) that the Windsor video is processed and scheduled, and in Buffer that the others are scheduled.
5. TikTok: all three videos through Buffer, dueAt exactly 13:00, 17:00 and 20:00. `upload_asset` with the raw GitHub link (the same asset serves TikTok and YouTube), then `create_post` with schedulingType automatic, mode customScheduled, `metadata.tiktok.isAiGenerated` true (TikTok wants AI voices labelled). Caption: the hook, exactly 5 hashtags (TikTok allows no more), no #shorts: `#storytimedeutsch #kurzgeschichte #animation #fürdich` plus one for the mood (#emotional, #traurig, #spannend, #drama). Do not use #geschichte: looked up on 24 Dec 2026, that tag is full of history videos (dictators, Middle Ages), while #storytimedeutsch and #kurzgeschichte show German animated stories like ours. Buffer's free plan holds 10 scheduled posts per channel. If it is full, wait until the next post has gone out and try again.
   Also look at yesterday's posts (`list_posts` without a status filter: with several statuses it returned nothing although posts were scheduled) and report anything that did not go out.
6. Tell the owner in German in 3 to 5 lines: story, times, links, anything that went wrong. Never say something is online that was not checked.

If something cannot be finished well, publish nothing that day and say so. A bad video is worse than none.

## 6. 3D toy-town style

Examples: `stories/jede-luege-eine-farbe` (many people, storm, water, crowd), `stories/nach-oben-gefallen` (night town, flying things, clouds), `stories/nur-ein-ich-liebe-dich` (snow, glowing hearts, a flying bird) and `stories/bezahlt-mit-erinnerungen`. The owner likes stories of the kind "In meiner Stadt ...": a small bright toy town with one strange rule, told by somebody it hurt. Every story needs a rule of its own. Never copy a story, line or character from a video that somebody sent or that you saw, and never build figures that look like Roblox, Lego, Minecraft or any other brand: use our own round peg people from `world3d/kit.js`.

- `world.js` in the story folder draws everything: `export function draw(t, T)`. `T.tag`, `T.cut`, `T.words`, `T.env` (voice loudness, for mouths) and `T.end` come from the voice files. `direct.py` can be copied unchanged.
- `kit.js` gives you `Person` (skin, hair, clothes; `.act(t, mood, {talk, tears, look, turn})` with moods calm, happy, smile, sad, worry, sick, angry, shock; `.arms`, `.walk`, `.sit`, `.at`), `jar`, `icons`, `house`, `tree`, `flakes`, `sign`, `sky`, `sun`, `hemi`, `lamp`, `halo`, `box`, `cyl`, `sph`, `cap`, and `shot(t, a, b, from, to)` for the camera ([x, y, z, look x, y, z, angle]). Also: `orbit(t, a, b, [x, y, z, distance, turn, height], [...])` as an easier camera (visible width is about .34 x distance), `person.dye()` + `.grey({ hair: 0..1 })` to fade colours, `burst` (balls of colour), `water`, `downpour`, `rainbow`, `bunting`, `rope`, `cloud`, `car`, `bin`, `tub`, `cat`, `stars`, `clock`, hair style `tails`. Add new props to kit.js.
- More props in `kit.js`: `actor` (a person that can lie, fall and turn: `.pos(x, y, z, ry, rx, rz)`, call `.rest()` and set `.w.visible = true` at the start of every scene), `stache` and `goatee` (beards that leave the mouth free), `boards`, `tiles`, `walls`, `windowOn`, `bedOf`, `street`, `lampPost`, `pic` (a picture painted on a canvas). Worth copying: the lava texture and the frogs in `stories/freitags-lava/world.js`, the room behind a mirror in `stories/was-der-spiegel-weiss/world.js`.
- Build at least three new places per story. Reusing kit.js is fine, reusing a whole scene is not.
- Rules learned: faces are flat on the front, so turn people half to the camera in dialogue. Keep props away from faces. People in bed: hide the legs. Heads fill at most half the width. Look at the faces of everybody who speaks: a beard must not cover the mouth. Nobody may stand between the camera and the speaker. The caption covers y 1290 to 1400.
- A shouted line can come out as a question. Check that the pitch falls at the end, otherwise use another voice (sid 1 with pitch 1.08 works for a shouting boy).
- Singing: give a role `notes=["G4","A4","G4"]` (one note per syllable, men about an octave lower) and voice.py sings the word instead of speaking it. See `stories/jedes-geraeusch-kostet`.
- More things to copy: price tags and chest counters, flames, coin jar (`jedes-geraeusch-kostet`); tape-rewind effect, open car with passengers, school bus, falling bridge (`ein-tag-zurueck`); dog, teddy, birthday cake with candles to blow out, grumpy cloud (`der-wunsch-krieg`); rain, snow, sun, rainbow and lightning over a head, umbrella, storm made of round puffs, flying furniture (`wetter-ueber-dem-kopf`); a soft rope that can hang, wrap and follow hills (`cord`, `sag`, `along`), round houses, tall grass, waterfall with rocks, little planet to walk on (`das-rote-seil`); people who grow old (`mk` + `.age(0..1)`: white hair, wrinkles, beard, glasses), belly laugh, calendar leaves, prison, clown (`aelter-durch-lachen`).
- From 29 Dec: number that floats over a head and always faces the camera (`counter`, `num`), stone block around the feet, wheelbarrow, small steam train with wagons (`lok`, `.go(t, x, speed)`), beach chairs, seagull, sunset beach with foam and light on the water, somebody carried on the back (`eine-million-schritte`); bear with moods who can sit and stand (`teddy`: `.pose(0..1)`, `.arms`, `.mood`), giant apple core, pizza, sock, coin, chewing gum with cows, bus with driver, scenes with things as big as a house: camera 15 to 30 away, shadows with a span of 21 (`doppelt-so-gross`); thought bubble with a picture that flips (`bub`, `.go(t, person, picture, size)`, `flip`), people who drop asleep (`drop`, `thud`), people in bed (`lie`), Zs, golden sparks along a path (`sparks`), night castle with windows to switch on (`schlaf`, `.on(i, 0..1)`), photo, lantern, owl, house of cards (`das-schlafhaus`).
- From 30 Dec, in `kit.js`: `tl(t, T)` gives a scene everything about the current line (`n`, `a`, `b`, `w(tag, word)`, `e(tag)`, `env(role)`, `D(start, length)`), `reset(o)` puts all actors of a set to rest and hides everything in `o.off` (put bursts in there too, otherwise coloured balls stay in the picture), `show`, `sit`, `on`, `hand`, `thud`, `plate` (board with text), `gable` (house with a stepped gable, can sink and lean).
- Worth copying from 30 Dec: iron weights, cracked hole in the ground (`loch`), town scale with dial and number (`waage`), elephant, crocodiles, hot-air balloon with basket (`ballon`, `crew`), crane, deer, hamster, sea of clouds (`zwei-tonnen`); flat shadows with light eyes that can do everything a person can (`sch`, `.zeig(x, y, turn)`), arms and legs that turn into shadow (`halbSchatten`, `.flat(...)`), silhouettes on a canvas, evening light that sinks on a wall (`schatten-kuendigt`); doors that jump out of the ground and open to painted places (`tor`), T-rex, penguins, stairs to walk on (`stufe`), soap bubbles, striped socks, wrinkles and scar (`die-eine-tuer`).
- Left and right: a person who looks at us has the right hand on the left side of the picture (`A[0]`). Check this when the text says left or right.
- `rest()` only resets the forward swing of the legs. If a scene turns legs sideways, reset them there.
- Dark figures need a light background; a dark hallway behind a dark figure swallows it.
- To stop a render, stop `xargs` too, otherwise it starts the next piece and two runs write into the same file.
- Night scenes: walls and hills need light colours (lilac, mint) and strong light (hemi 1.3 to 1.5, moon 1.7 to 2.1), otherwise everything turns black on a phone.
- A train or crowd that passes in front of the camera is a good way to hide a dangerous moment and to reveal afterwards that everybody is fine.
- If only one shot has to change after the full render: delete the ten-second piece it is in (`video1_00900.mp4` = from second 30), `touch` the other pieces and start render_long.sh again.
- Give one spoken word a line of its own when a picture must land on it ("Eins." / "Zwei."), and start loud effects a quarter of a second after it.
- Laughter: `stories/aelter-durch-lachen/laugh.py` lets ten local voices say "Hahaha" and `long()` in its sound.py layers them into a crowd. Run laugh.py once before audio.py.
- The narrator's last line can come from another role (here the boy speaks with an old man's voice at the end): a surprise that costs nothing.
- Check of the finished sound: `python3 check_lines.py <slug>` runs the recognizer over every line of the finished mix, not only over the clean voice. A line that is only understood without music is too quiet.
- Music: `synth.py` holds the instruments and effects (music box, plucks, pads, whoosh, tower bell, drain, thunder, crowd, cat ...), `stories/nach-oben-gefallen/sound.py` shows how to use it. Change melody, chords and mood for each story.
- `render_long.sh` loads kit.js again for every chunk: do not edit kit.js while something renders. If the machine restarts, start it again, finished chunks are kept.
- Never rely on something that an earlier scene set (legs, visibility, grey): chunks start in the middle. Reset it at the top of the scene.
- While one video renders, write the next story.
- Draw a contact sheet with about 30 times and look at every shot before the full render: a 3D frame takes about half a second, a video 15 to 25 minutes. Then `./render_long.sh stories/<slug> 1` in the background, and `finish.sh` as usual.

## Second format: first-person film with a vote at the end (since 25 Dec 2026)

The owner sent an example and asked for videos with an open end where the viewers decide how it goes on, "in so einer Qualität". First film: `stories/das-eis-bricht`. Since 31 Dec 2026 this is the only format for new videos. Never copy the example (a railway, a brake wheel, a grandfather with round glasses): own places, own people, own story.

- What makes the format: we see through the eyes of one person, own hands in the picture, one single ride without cuts, dialogue instead of a narrator, a danger every few seconds, a riddle in the middle (here: "Welche Lampe?"), and at the end two real choices, A on the left and B on the right, both visible in the picture. Around 61 to 65 seconds.
- Tools: `pov/pov.js` (cartoon shading, ink lines from the depth picture, painted speckles, faces, padded arms, captions, pills), `pov/render.py` (stills: `python3 pov/render.py stories/<slug> 3.2 11.3 w=430`), `pov/render_long.sh stories/<slug> 8` (about 30 minutes), voices with `voice.py`, sound with `audio.py`, end with `finish.sh`. Fonts: Baloo 2 ExtraBold (`npm i @fontsource/baloo-2`, copy `baloo-2-latin-800-normal.woff2` to `$STUDIO_BUILD/fonts`).
- Role N is the person who holds the camera. A role with `fx="radio"` sounds like a walkie-talkie.
- The camera follows a list of times with turn, tilt and angle, or with a point to look at (`KEY` in world.js). Check the fast moments in steps of 0.2 seconds.
- Keep faces and both choices free of the voting cards: cards between y 300 and 520, the call to comment at y 1436.
- `stories/das-eis-bricht-2/world.js` shows how a new episode reuses the world of the one before: scene, sled, dogs, Juna and animal are the same lines, only ride, places and camera are new. New there: open water and a drifting floe (`FL`, `seaP`), a crowd of lamp people (`men`), dad (`dad`), ice cave (`cave`), glow under the ice.
- `stories/der-aufzug/world.js`: lift cabin with sliding doors (`D(t)`), shaft that rushes past, display with digits and a face (`disp`), sea behind the door, giant bedroom with a giant cat and paw, sky with moon, clouds and town, fraying rope, two big buttons, Emil (`em`) with pizza.
- A lamp halo close to a wall gets cut off diagonally when the camera tilts: keep halos away from walls. Flat water, foam and floe need clear gaps in height, otherwise the floe flashes white. Turn figures towards the sled, not towards `cam.position` (that is still the last frame).
- Start renders with `setsid nohup` and one script that does them one after the other. Do not wait with `pgrep -f`: it finds itself.
- Part 2 continues with the choice that got more comments. Read the comments first, count A and B, and begin with "Ihr habt entschieden".

## ElevenLabs voices
**Owner's order of 31 Dec 2026: every episode gets ElevenLabs voices, like part 1. He finds the local voices awful. Never publish a new episode with local voices again.** This goes before older lines here that keep the local voices.
- Two accounts are connected, both on the free plan (10,000 credits a month): "elevenlabs.io" in the title, no earning with it. Never buy or change a plan. `Elevenlabs_MCP`: 268 credits left on 1 Jan, full again on 5 Jan 2027, 09:47. `ElevenLabs`: 4,857 left on 1 Jan, full again on 11 Jan; speech and sound only, no pictures or films on its flows. A film needs about 1,300 credits for the voices, a check of the finished sound (speech to text) about 660 although the estimate says 44.
- **The way that works without the owner (1 Jan 2027, first used for Der Aufzug).** The file hosts of ElevenLabs are blocked here, so the voices are cut and mixed in an ElevenLabs sandbox node. It costs about 2 credits per second; with `timeout_seconds` 60 only 120 credits must be left, so it also works when the account is nearly empty. (On 31 Dec 342 credits were noted as too few for `creative_execute_sandbox`; not tried again.)
  1. Take the word times from the run status (`_save_result_to_file`), make the plan with `eleven/plan.py` (or copy it from `eleven/plans/` to the build folder as plan.json), stand-ins with `eleven/place.py <story>`, draw the film.
  2. `LEAVE=JNP python3 audio.py stories/<slug> 1` writes rest1.flac: everything except these voices, already ducked under them. Takes that are here as files can stay in the mix, then leave out only the others.
  3. Push rest1.flac and the silent film (video1.mp4, under 100 MB) to branch `vorrat`, put them on a flow with `creative_attach_reference_file` and the raw link.
  4. `eleven/remote.py stories/<slug> JNP` prints the script for a sandbox node (`creative_add_flow_node`, node_type sandbox, output ton.m4a, type audio). Wire the speech nodes or takes to take_j, take_n ..., run it with `creative_run_flow_nodes`. This part may run in either account: the speech nodes of flow 22JgkznyLJFywOWSaFtE can be wired directly in `ElevenLabs`.
  5. In `Elevenlabs_MCP` a second sandbox node joins film and sound: `ffmpeg -i "$BILD" -i "$TON" -map 0:v -map 1:a -c copy -movflags +faststart -shortest "$OUT/<slug>.mp4"`. Example with all nodes: flow GEsDrTeBNAcATOePvFnj. Sound from the other account goes there with `creative_attach_reference_file` and its content_url. Note the session ids: without them the connector `ElevenLabs` does not give the links again.
  6. Check: `check_lines.py` here for the voices that are in the local mix, speech to text on the finished sound for the others. Compare the word times with plan.json.
  7. Give the link of the mp4 (master_url, lives about a day) to Windsor as video_url or to Metricool as media; both make their own copy.
- If a line falls together with a loud effect, let music and effects step back for it (last lines of `stories/der-aufzug/sound.py`).
- If the two hosts are ever open (test with curl), takes can come here: `eleven/place.py <story> <folder with N.mp3 ...>`, then `audio.py`, `check_lines.py` and `finish.sh` as always. The film does not have to be drawn again.
- Voices, keep them for the whole series. Das Eis bricht: Juna N6qqKFFNwjlxdW6BXD71, Mika Fftx7E5hQ0N8c7dfdNpd, dad fXs2CFyuBRKvePULIzOE. Der Aufzug: Lina Hd5gIq4mVkoFXV4qmsRZ, Emil pL8iBarQSJexWe9hSHht, the lift NgJT2MH21QwkYX8nxGmP.
- Before recording: `python3 eleven/check_story.py stories/<slug>` (since 2 Jan). It compares the prompts in `TAKES` with the script word by word, because plan.py stops when one word is missing, and estimates the length. Two roles with the same voice: two takes, `plan.py ... N=<id>#1 G=<id>#2`.
- Every story.py with a vote behind it has `NOVOTE` (title, description) for the case that nobody voted for two days.
- Takes: flow 22JgkznyLJFywOWSaFtE in the account `ElevenLabs`. Speech nodes there, read from the first words of their prompts: Eis 3a J GAtHpmspxktxVGOJUIhc, N tuFvlxYCtrnhbZB7NUjb, P zjj2IXN2mYkKwFDB0cj3, O (grandpa) 4tMKAXl5t0e4OJchALCR; Eis 3b J BeojU6MoAhMxfaug2Bu6, N iUpW7r0wjb3DZXvoqVDM, P VoT9bKRZnt6x0Ztl35WL. Plans: `eleven/plans/`.

How it was done for part 1:
The owner asked for them on 25 Dec 2026. The shell here cannot reach the ElevenLabs file hosts, so sound files never come here; the cutting and mixing happens in ElevenLabs' own sandbox (`creative_execute_sandbox`, few credits per run).
1. `account_get_usage` first. On the free plan 10,000 credits a month are about 7 short films, there is no commercial licence, and the title of anything published must contain "elevenlabs.io" or "11.ai". So the daily videos keep the local voices until the account is on a paid plan.
2. One take per role with `creative_generate_speech` (model eleven_v4, generations_count 1), all lines of the role in one prompt, `[long pause]` between lines, feelings in square brackets. A 60 to 70 second film costs about 1,400 credits. Never repeat a call to retry.
3. In the sandbox: find the pauses, then `stories/das-eis-bricht/eleven/cut.py` cuts, fits and places the lines and prints times and loudness curves.
4. Here: `eleven/placeholders.py` turns that print-out into `v1.json` and stand-in voices, so captions, story events and mouths follow the real voices. Then `pov/render.py`, `pov/render_long.sh`, and `STEM=1 python3 audio.py <story> 1` for music and effects without voices.
5. Push the stem (flac, volume 0.7) and the silent film to the `vorrat` branch, attach both by raw link with `creative_attach_reference_file`, run `eleven/mix.py` and join with `-c:v copy` in the sandbox. Every line should sit 6 dB or more above the music.
