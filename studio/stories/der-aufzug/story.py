META=dict(slug="der-aufzug", name="Der Aufzug", lang="de", single=True, teaser="", format="pov",
 titles=["Unser Haus hat nur 5 Stockwerke! 😳 IHR entscheidet (Stimmen: elevenlabs.io) #storytime #shorts"],
 descriptions=["Teil 1: Der Aufzug hält einfach nicht an. Schreib A oder B in die Kommentare, danach kommt Teil 2."],
 tags=['story', 'du entscheidest', 'interaktive geschichte', 'animation deutsch', '3d animation', 'aufzug'])
# N = the one who holds the camera (Lina, 13), E = little brother Emil with the pizza, A = the lift itself
ROLES={"N":dict(engine="super3",sid=0,speed=1.08,pace=16,pitch=1.04,takes=6,caption="#ffffff"),
 "E":dict(engine="super3",sid=1,speed=1.06,pace=15,pitch=1.16,takes=6,caption="#ffd84a"),
 "A":dict(engine="super3",sid=4,speed=.98,pace=14,takes=5,fx="radio",caption="#ff9d5c")}
EMPHASIS=[]
P1=[
("E","Lina! Wir sind im dreizehnten Stock!",0.25,"hook"),
("N","Quatsch! Unser Haus hat nur fünf!",0.5,"five"),
("A","Dreizehnter Stock. Tür öffnet.",1.0,"f13"),
("E","Boah! Da ist das Meer!",0.9,"sea"),
("N","Emil, nicht anfassen!",1.5,"touch"),
("E","Tür zu! Tür zu!",0.9,"shut"),
("E","Meine Socken sind nass!",0.9,"socks"),
("A","Siebenundzwanzigster Stock.",1.1,"f27"),
("N","Warte mal. Das ist unser Zimmer!",0.4,"room"),
("E","Aber warum ist alles so riesig?",1.3,"huge"),
("N","Krümel? Bist du das?",0.7,"cat"),
("E","Lina, der hat Hunger!",0.35,"hungry"),
("N","Runter!",2.2,"duck"),
("E","Meine Pizza!",0.8,"pizza"),
("A","Entschuldigung. Falscher Stock.",0.5,"sorry"),
("N","Wer redet da eigentlich?",0.7,"who"),
("A","Ich. Der Aufzug.",0.8,"me"),
("A","Vierzig Jahre fahre ich hoch und runter. Ich war noch nie draußen.",0.5,"forty"),
("E","Und wo willst du hin?",0.7,"wish"),
("A","Ganz nach oben.",1.5,"up"),
("E","Lina, wir fliegen!",1.6,"fly"),
("N","Halt! Das Seil reißt gleich!",0.5,"rope"),
("A","Einen Halt schaffe ich noch.",1.0,"last"),
("E","Lina, guck mal! Zwei Knöpfe!",0.4,"two"),
("N","Schnell! Welchen soll ich drücken?",6.6,"vote")]
P2=[]
TEMPO={"N":1.12,"E":1.22,"A":1.14}  # speed of the ElevenLabs takes: per role, or per line by tag
