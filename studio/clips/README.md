# Streamer clips for TikTok (owner's idea of 27 Dec 2026)

Two German streamer clips a day on TikTok (@story.zone486) instead of the stories. The stories stay on YouTube.

- Look: face camera on top, white text box in the middle that says what happens ("Zarbex lacht Oma aus ... 😂"), the clip below. `python3 clips/clip.py in.mp4 out.mp4 --title "..." --cam x,y,w,h --game x,y,w,h --subs`. Take one frame of the source first and set cam and game by eye. Read the subtitles before using them, names are often wrong.
- Only streamers who allow it, checked for each one:
  - On Twitch: open a clip, press Share. If TikTok is offered there, the streamer has switched on that viewers may post his clips to TikTok (the switch is off by default). Being able to make a clip at all does not say that.
  - Zarbex: a TikTok of 17 Sep 2024 is titled "Zarbex erklärt und erlaubt, dass man mit seinen Clips auf TikTok Geld verdienen kann" (tiktok.com/@yewnay/video/7415649953436994848). Only the title could be read, not the video.
  - Papaplatte: written rules (leakshield.io/post/papaplatte-content-guidelines, July 2025). TikTok allowed, not for advertising, not out of context, at the earliest 12 hours after the moment, better nothing he uses on his own clip channels.
- Always name the streamer in the caption. No clips with music in the foreground. Never re-upload a finished video of another clip account (the example the owner sent carries the mark of another account).
- The source files come from the owner: whoever makes a clip on Twitch can download it there. The shell here cannot reach Twitch, Kick, YouTube or TikTok.
