# Part 2 of das-eis-bricht. The comments under part 1 (id Vx-3fXk0GRg) said B, "zum Tier": 3 votes for B, 0 for A (31 Dec 2026).
META=dict(slug="das-eis-bricht-2", name="Das Eis bricht, Teil 2", lang="de", single=True, teaser="", format="pov",
 titles=["Ihr habt das Tier gewählt! 😳 Teil 2 (Stimmen: elevenlabs.io) #storytime #animation #shorts"],
 descriptions=["Ihr habt B gewählt: zum Tier! Jetzt entscheidet ihr wieder. Schreib A oder B in die Kommentare, danach kommt Teil 3."],
 tags=['story', 'du entscheidest', 'interaktive geschichte', 'animation deutsch', '3d animation', 'spannende geschichte'])
# N = the one who holds the camera (Mika, 14), J = little sister Juna, P = dad on the radio
ROLES={"N":dict(engine="super3",sid=5,speed=1.10,pace=16.5,pitch=1.09,takes=6,caption="#ffffff"),
 "J":dict(engine="super3",sid=3,speed=1.06,pace=15,pitch=1.17,takes=6,caption="#ffd84a"),
 "P":dict(engine="super3",sid=8,speed=1.0,pace=14,takes=5,fx="radio",caption="#7fe0ff")}
EMPHASIS=[]
P1=[
("J","Zum Tier, Mika! Fahr zum Tier!",0.25,"go"),
("N","Festhalten! Lauft, Jungs, lauft!",0.35,"hold"),
("J","Es taucht ab! Es ist weg!",0.5,"dive"),
("N","Nein, guck! Es schwimmt vor uns her!",0.3,"lead"),
("J","Es zeigt uns den Weg!",0.75,"way"),
("J","Mika? Dreh dich jetzt nicht um.",0.7,"dont"),
("N","Warum?",0.35,"why"),
("J","Die Lampe rennt uns hinterher!",0.5,"chase"),
("N","Schneller, Jungs! Schneller!",3.2,"faster"),
("J","Das Tier hat uns gerettet!",0.3,"saved"),
("N","Aber da kommen noch mehr!",0.6,"more"),
("J","Die sind überall!",1.3,"all"),
("J","Mika! Da vorne hört das Eis auf!",0.4,"edge"),
("N","Halt! Stopp!",2.0,"stop"),
("J","Hilfe! Wir treiben weg!",0.5,"drift"),
("N","Nein. Es schiebt uns.",0.9,"push"),
("J","Guck mal, die Lampen bleiben stehen!",0.3,"stay"),
("N","Die können nicht übers Wasser.",0.5,"water"),
("J","Danke, Großer!",1.9,"thanks"),
("P","Mika? Juna? Ich bin gleich bei euch!",0.3,"radio"),
("N","Papa! Wo bist du?",0.3,"where"),
("P","Auf dem Eis. Ich sehe schon eure Lampe!",1.1,"lamp"),
("J","Papa, nein! Wir haben gar keine Lampe!",0.35,"none"),
("N","Papa? Hörst du uns? Papa!",1.35,"dad"),
("N","Da drüben! Er läuft genau zu denen!",0.5,"there"),
("J","Und das Tier will in die Höhle!",0.8,"cave"),
("N","Schnell! Was sollen wir machen?",6.6,"vote")]
P2=[]
TEMPO={"J":1.12,"N":1.10,"P":1.08,"dont":1.06,"thanks":1.0}  # speed of the ElevenLabs takes: per role, or per line by tag
