# Streamer clips for TikTok (owner's idea of 27 Dec 2026)

Two German streamer clips a day on TikTok (@story.zone486) instead of the stories. The stories stay on YouTube.

- Look: face camera on top, white text box in the middle that says what happens ("Zarbex lacht Oma aus ... 😂"), the clip below. `python3 clips/clip.py in.mp4 out.mp4 --title "..." --cam x,y,w,h --game x,y,w,h --subs`. Take one frame of the source first and set cam and game by eye. Read the subtitles before using them, names are often wrong.
- Only streamers who allow it, checked for each one:
  - On Twitch: open a clip, press Share. If TikTok is offered there, the streamer has switched on that viewers may post his clips to TikTok (the switch is off by default). Being able to make a clip at all does not say that.
  - Zarbex: a TikTok of 17 Sep 2024 is titled "Zarbex erklärt und erlaubt, dass man mit seinen Clips auf TikTok Geld verdienen kann" (tiktok.com/@yewnay/video/7415649953436994848). Only the title could be read, not the video.
  - Papaplatte: written rules (leakshield.io/post/papaplatte-content-guidelines, July 2025). TikTok allowed, not for advertising, not out of context, at the earliest 12 hours after the moment, better nothing he uses on his own clip channels.
- Always name the streamer in the caption. No clips with music in the foreground. Never re-upload a finished video of another clip account (the example the owner sent carries the mark of another account).
- The source files come from the owner: whoever makes a clip on Twitch can download it there. The shell here cannot reach Twitch, Kick, YouTube or TikTok.

## Finding good moments

WebFetch can read these rankings (views, date, game, link), a new one can be checked every day: twitchmetrics.net/c/403594122-zarbex/clips?period=month, /c/50985620-papaplatte/clips?period=month, /c/38121996-bastighg/clips?period=month (without period = all time). They show titles only, nobody has seen the picture: look at every clip before using it.
A popular clip is probably on TikTok already. So cut the moment freshly from the full stream (other start, other end, own text). Streams are only kept for some weeks, so take moments from the last weeks.
BastiGHG: no permission found so far (27 Dec 2026).

## Clips made so far
The owner records the clip in the Twitch app on his phone and sends the file into the chat. A recording shows the player's buttons for the first 1 to 2 seconds and again when the clip starts over: cut both off (`--keep`, `--freeze`).

- 27 Dec 2026, Papaplatte "minecraft sound" (12 Dec): he hears a Minecraft sound in a SAT.1 series. 20 s. Not posted yet.
- 27 Dec 2026, BastiGHG "Trident yippie" (6 Dec): the trident drops. 27 s. He has no face camera, so his hand camera is on top. Not posted yet. Only post it if Twitch offers TikTok under "Teilen" for his clips.

## The text in the middle (owner, 27 Dec 2026)
Never just describe what happens. Write something silly and exaggerated that a friend would say, with the streamer's name in it: "BastiGHG weckt die ganze Straße wegen einer Gabel 😭" (he gets a trident), "Papaplatte merkt, dass der Tonmann von SAT.1 erst 9 ist 💀" (Minecraft sound in a TV series). At most three lines. It must be plainly a joke: nothing people could take for a true claim about someone.
