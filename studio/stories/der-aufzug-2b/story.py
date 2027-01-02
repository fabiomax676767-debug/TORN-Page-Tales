# Part 2 of der-aufzug, version B (viewers choose "ganz nach oben" under part 1, KiEGumikjhI). Version A is der-aufzug-2a. Only the winner is drawn, spoken and published.
# Idea: nobody falls, because somebody holds the string. The sky is the ceiling of a child's room, the house is a doll's house, and the giant who plays with it is Lina herself.
# It explains part 1: floor 27 was their own room from the inside of the doll's house, the sea on floor 13 was the bathtub, the giant cat was simply Krümel.
META=dict(slug="der-aufzug-2b", name="Der Aufzug, Teil 2", lang="de", single=True, teaser="", format="pov",
 titles=["Ihr wollt ganz nach oben! 😳 Teil 2 (Stimmen: elevenlabs.io) #storytime #animation #shorts"],
 descriptions=["Ihr habt B gewählt: ganz nach oben! Jetzt entscheidet ihr wieder. Schreib A oder B in die Kommentare, danach kommt Teil 3."],
 tags=['story', 'du entscheidest', 'interaktive geschichte', 'animation deutsch', '3d animation', 'aufzug'])
# Only if nobody voted for two days: title and text that do not claim a vote.
NOVOTE=dict(title="Das Seil ist weg, aber wir fallen nicht! 😳 Teil 2 (Stimmen: elevenlabs.io) #storytime #shorts",
 description="Der Aufzug fährt ganz nach oben. Und da wartet jemand. Schreib A oder B in die Kommentare, danach kommt Teil 3.")
# N = Lina (camera), E = Emil, A = the lift, G = the giant Lina: the same voice as N in a take of its own, slower (TEMPO) and with a big room around it in sound.py.
ROLES={"N":dict(engine="super3",sid=0,speed=1.08,pace=16,pitch=1.04,takes=2,caption="#ffffff"),
 "E":dict(engine="super3",sid=1,speed=1.06,pace=15,pitch=1.16,takes=2,caption="#ffd84a"),
 "A":dict(engine="super3",sid=4,speed=.98,pace=14,takes=2,fx="radio",caption="#ff9d5c"),
 "G":dict(engine="super3",sid=0,speed=.9,pace=13,pitch=.86,takes=2,caption="#d9a8ff")}
EMPHASIS=[]
P1=[
("N","Ganz nach oben! Schnell, B!",0.3,"press"),
("E","Lina, das Seil ist weg!",0.6,"rope"),
("N","Und warum fallen wir dann nicht?",0.6,"why"),
("A","Weil uns jemand hochzieht.",1.4,"pulled"),
("E","Hä? Wer denn?",1.3,"who"),
("E","Guck mal, die Sterne! Die sind ja angeklebt!",0.5,"stars"),
("N","Und der Mond ist eine Lampe.",1.1,"moon"),
("A","Letzter Stock. Tür öffnet.",1.3,"top"),
("E","Hä? Das ist ja schon wieder unser Zimmer!",0.5,"room"),
("N","Und da unten steht unser Haus. Ganz klein.",0.9,"house"),
("N","Emil, wir wohnen in einem Puppenhaus.",0.7,"doll"),
("E","Dann war das Meer unsere Badewanne?",0.9,"bath"),
("A","Jetzt wisst ihr, warum ich raus wollte.",1.0,"out"),
("N","Aber wer hält uns da eigentlich fest?",1.8,"hand"),
("E","Lina. Das bist ja du!",1.0,"you"),
("G","Emil, guck mal! Die Puppen bewegen sich!",1.0,"giant"),
("N","Wenn das da ich bin, wer bin dann ich?",0.9,"me"),
("E","Und wer guckt da durchs Fenster?",2.2,"eye"),
("G","Krümel, nein! Aus!",1.8,"cat"),
("E","Lina, die lässt uns gleich fallen!",0.5,"drop"),
("N","Schnell! Was sollen wir machen?",6.6,"vote")]
P2=[]
TEMPO={"N":1.12,"E":1.22,"A":1.14,"G":.92}
# Cards: A left "AUF IHRE HAND", B right "ZURÜCK INS HAUS".
SHOTS={
"press":"Lina's hand hits the blue button with the star (right button of part 1). It lights up.",
"rope":"Look up through the glass ceiling: the frayed rope end falls past, above us only night.",
"why":"Look at Emil, then down through the floor window: the town gets smaller. The cabin sways like something on a string.",
"pulled":"Display: the face looks up and swallows. A jerk upwards.",
"who":"Look up: a thick red and white string (kitchen string), much too thick, goes up into the clouds.",
"stars":"Clouds open. The stars come close: yellow plastic stars with tape, one hangs off at a corner.",
"moon":"The moon turns: a round paper lamp with a cable. A moth as big as Emil.",
"top":"Display: a star. Doors open, warm light.",
"room":"The room of floor 27 from high up: bunk bed, posters, desk lamp, Krümel's basket.",
"house":"Look down: on the carpet a doll's house with five floors, a red roof that is folded open, and a lift shaft without a cabin.",
"doll":"Emil and my hand at the door sill, far below the tiny lit windows.",
"bath":"Through the open door of the room: bathtub with a rubber duck and a yellow toy fish (the big fish of floor 13).",
"out":"The display face smiles a little.",
"hand":"Slow look up the string: a giant hand in a purple sleeve, then a chin.",
"you":"The giant face of Lina, curious, freckles, very close. Emil looks from her to me. My own sleeve is purple too.",
"giant":"She speaks, everything trembles, my lemonade makes rings.",
"me":"My two hands in front of her two giant hands.",
"eye":"Behind the giant Lina the window of the room: a far bigger eye fills it and blinks.",
"cat":"Krümel jumps, a paw hits the cabin, it swings wildly.",
"drop":"The string slips through the giant fingers.",
"vote":"Left: the open giant hand, close. Right: the doll's house with the open roof below. Both free of the cards."}
# One prompt per role for creative_generate_speech (eleven_v4, generations_count 1). G uses the voice of N in a run of its own: plan.py ... N=<id>#1 G=<id>#2
TAKES={
"N":"[excited, urgent, girl of 13] Ganz nach oben! Schnell, B! [long pause] [puzzled, a little scared] Und warum fallen wir dann nicht? [long pause] [quiet, astonished] Und der Mond ist eine Lampe. [long pause] [slowly, disbelieving] Und da unten steht unser Haus. Ganz klein. [long pause] [whispering] Emil, wir wohnen in einem Puppenhaus. [long pause] [nervous] Aber wer hält uns da eigentlich fest? [long pause] [confused, shaken] Wenn das da ich bin, wer bin dann ich? [long pause] [urgent] Schnell! Was sollen wir machen?",
"E":"[shouting, little boy, scared] Lina, das Seil ist weg! [long pause] [confused] Hä? Wer denn? [long pause] [amazed] Guck mal, die Sterne! Die sind ja angeklebt! [long pause] [baffled] Hä? Das ist ja schon wieder unser Zimmer! [long pause] [thinking hard] Dann war das Meer unsere Badewanne? [long pause] [whispering, stunned] Lina. Das bist ja du! [long pause] [whispering, scared] Und wer guckt da durchs Fenster? [long pause] [panicking] Lina, die lässt uns gleich fallen!",
"A":"[calm, polite, old machine, a little uneasy] Weil uns jemand hochzieht. [long pause] [solemn announcement] Letzter Stock. Tür öffnet. [long pause] [gentle, sad] Jetzt wisst ihr, warum ich raus wollte.",
"G":"[delighted, slow, loud, girl of 13 in a big empty hall] Emil, guck mal! Die Puppen bewegen sich! [long pause] [shouting, strict] Krümel, nein! Aus!"}
