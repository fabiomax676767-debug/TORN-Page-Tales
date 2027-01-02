# Part 3 of das-eis-bricht, version A (viewers choose "zu Papa" under part 2). Version B is das-eis-bricht-3b. Only the winner is published.
META=dict(slug="das-eis-bricht-3a", name="Das Eis bricht, Teil 3", lang="de", single=True, teaser="", format="pov",
 titles=["Ihr wollt Papa retten! 😳 Teil 3 (Stimmen: elevenlabs.io) #storytime #animation #shorts"],
 descriptions=["Ihr habt A gewählt: zu Papa! Jetzt entscheidet ihr wieder. Schreib A oder B in die Kommentare, danach kommt Teil 4."],
 tags=['story', 'du entscheidest', 'interaktive geschichte', 'animation deutsch', '3d animation', 'spannende geschichte'])
# Only if nobody voted for two days: title and text that do not claim a vote.
NOVOTE=dict(title="Opa ist seit 10 Jahren weg! 😳 Teil 3 (Stimmen: elevenlabs.io) #storytime #animation #shorts",
 description="Da steht Opa. Aber kann das sein? Schreib A oder B in die Kommentare, danach kommt Teil 4.")
ROLES={"N":dict(engine="super3",sid=5,speed=1.10,pace=16.5,pitch=1.09,takes=2,caption="#ffffff"),
 "J":dict(engine="super3",sid=3,speed=1.06,pace=15,pitch=1.17,takes=2,caption="#ffd84a"),
 "P":dict(engine="super3",sid=8,speed=1.0,pace=14,takes=2,caption="#7fe0ff"),
 "O":dict(engine="super3",sid=9,speed=.95,pace=12,takes=2,caption="#ffb35c")}
EMPHASIS=[]
P1=[
("J","Papa! Wir kommen!",0.3,"go"),
("N","Großer, schieb uns ans Ufer! Schnell!",0.8,"plan"),
("J","Es versteht uns! Festhalten!",1.6,"push"),
("N","Jetzt! Springt, Jungs!",2.0,"jump"),
("J","Da vorne ist er! Mitten in den Lampen!",0.5,"see"),
("N","Papa! Geh weg von denen!",0.6,"call"),
("J","Er hört uns nicht! Er guckt nur in das Licht!",0.5,"deaf"),
("N","Juna, das Funkgerät! Ganz laut!",0.5,"radio"),
("J","Papaaa! Aufwachen!",2.6,"scream"),
("P","Juna? Mika? Wo bin ich?",0.4,"wake"),
("N","Steig auf! Schnell!",1.6,"on"),
("J","Mika, warte. Der eine hat Opas Schal.",0.7,"scarf"),
("P","Das kann nicht sein. Opa ist seit zehn Jahren weg.",0.6,"ten"),
("J","Er nimmt die Kapuze ab.",2.0,"hood"),
("J","Opa? Bist du das wirklich?",0.8,"opa"),
("O","Kommt mit mir, Kinder. Ich kenne den Weg nach Hause.",0.6,"come"),
("P","Fahrt los! Das ist nicht Opa!",0.4,"not"),
("N","Schnell! Wem sollen wir glauben?",6.6,"vote")]
P2=[]
TEMPO={"J":1.12,"N":1.10,"P":1.08,"O":1.0}
