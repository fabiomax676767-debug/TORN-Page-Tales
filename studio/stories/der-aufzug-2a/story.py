# Part 2 of der-aufzug, version A (viewers choose "nach Hause" under part 1, KiEGumikjhI). Version B is der-aufzug-2b. Only the winner is drawn, spoken and published.
# Idea: the lift does stop at the fifth floor, but forty years too early. "Richtiger Stock. Falsches Jahr." The girl at the door is their own mum, seven years old.
META=dict(slug="der-aufzug-2a", name="Der Aufzug, Teil 2", lang="de", single=True, teaser="", format="pov",
 titles=["Ihr wollt nach Hause! 😳 Teil 2 (Stimmen: elevenlabs.io) #storytime #animation #shorts"],
 descriptions=["Ihr habt A gewählt: nach Hause! Aber irgendwas stimmt da nicht. Schreib A oder B in die Kommentare, danach kommt Teil 3."],
 tags=['story', 'du entscheidest', 'interaktive geschichte', 'animation deutsch', '3d animation', 'aufzug'])
# Only if nobody voted for two days: title and text that do not claim a vote.
NOVOTE=dict(title="Richtiger Stock, falsches Jahr! 😳 Teil 2 (Stimmen: elevenlabs.io) #storytime #shorts",
 description="Der Aufzug bringt uns nach Hause. Nur vierzig Jahre zu früh. Schreib A oder B in die Kommentare, danach kommt Teil 3.")
# N = Lina (camera), E = Emil, A = the lift, K = Steffi, 7 (their mum forty years ago). N, E, A: voices of part 1. K: choose a German child's voice once with creative_list_voices, keep it, note the id in GUIDE.md.
ROLES={"N":dict(engine="super3",sid=0,speed=1.08,pace=16,pitch=1.04,takes=2,caption="#ffffff"),
 "E":dict(engine="super3",sid=1,speed=1.06,pace=15,pitch=1.16,takes=2,caption="#ffd84a"),
 "A":dict(engine="super3",sid=4,speed=.98,pace=14,takes=2,fx="radio",caption="#ff9d5c"),
 "K":dict(engine="super3",sid=3,speed=1.06,pace=15,pitch=1.20,takes=2,caption="#8ff0a8")}
EMPHASIS=[]
P1=[
("N","Nach Hause! Schnell, A!",0.3,"press"),
("E","Das Seil ist gerissen! Wir fallen!",1.8,"fall"),
("N","Halt dich an mir fest!",1.3,"hold"),
("A","Keine Angst. Ich bremse.",1.6,"brake"),
("A","Fünfter Stock. Zu Hause.",0.9,"f5"),
("E","Mama! Wir sind wieder da!",0.6,"mama"),
("N","Emil, bleib stehen. Das ist nicht unser Flur.",0.7,"stay"),
("E","Doch! Da steht unser Name!",0.7,"name"),
("N","Aber wer hat die alte Tapete hingeklebt?",0.6,"paper"),
("A","Richtiger Stock. Falsches Jahr.",1.1,"year"),
("N","Wie, falsches Jahr?",0.4,"how"),
("A","Heute ist mein erster Tag. Vor vierzig Jahren.",1.3,"first"),
("K","Hallo! Wer seid ihr denn?",0.6,"hello"),
("E","Lina, die sieht aus wie du!",0.6,"like"),
("K","Ich bin Steffi. Wollt ihr reinkommen?",0.5,"steffi"),
("E","Steffi? So heißt doch Mama!",0.5,"mum"),
("N","Pssst! Sag jetzt nichts!",1.5,"hush"),
("A","Lina. Da kommt er.",0.7,"comes"),
("N","Wer?",0.4,"who"),
("A","Der Mann mit der Zange. Er klemmt mir gleich die Stimme ab.",0.7,"man"),
("E","Dann kommen wir nie wieder nach Hause!",0.9,"never"),
("K","Kommt mit zu mir! Ich versteck euch!",0.7,"hide"),
("N","Schnell! Was sollen wir machen?",6.6,"vote")]
P2=[]
TEMPO={"N":1.12,"E":1.22,"A":1.14,"K":1.14}
# Cards: A left "MIT STEFFI MIT", B right "DEN MANN AUFHALTEN".
SHOTS={
"press":"Lina's hand hits the orange button with the house (left button of part 1). It lights up.",
"fall":"Snap above the glass ceiling, the rope end whips past. Floors rush UP past the gap between the doors. Emil, the lemonade and the pizza crust float. Display counts 27, 19, 13, 8.",
"hold":"Emil floats upside down, his hand grabs my hoodie. Look at his face.",
"brake":"Sparks left and right of the cabin, the face on the display squeezes its eyes shut, everything drops to the floor.",
"f5":"Display: 5 and a small house. Doors open, warm orange light comes in.",
"mama":"Emil runs to the door sill.",
"stay":"My arm holds him back. First clear view of the hall: orange and brown circles on the wallpaper, mustard carpet, round hanging lamp, rubber plant, telephone with a dial on a small table.",
"name":"Door on the left with a clay plate: SOMMER. Emil points at it.",
"paper":"Slow look along the wallpaper to a tear-off calendar.",
"year":"Display: the 5 turns into 1987.",
"how":"Back to the calendar: 2. JANUAR 1987.",
"first":"The cabin around us shines: brass without scratches, a red ribbon with a bow on the door. Confetti.",
"hello":"The door on the left opens, Steffi: 7, purple jumper (Lina's colour), two pigtails, roller skates, a toy cat that looks like Krümel.",
"like":"Emil looks from her to me. In the lift mirror: Lina beside Steffi, same nose, same freckles.",
"steffi":"She holds out her hand towards the camera.",
"mum":"Emil's mouth stays open, close.",
"hush":"My hand on his mouth.",
"comes":"The lamp in the hall flickers. Steps on the stairs at the right.",
"who":"Look to the right: staircase, a long shadow on the wall.",
"man":"The shadow lifts a huge pair of pliers, snip, snip. The display face gets small.",
"never":"Emil between both, hands on his head.",
"hide":"Steffi in the open door on the left waves us in, warm light behind her.",
"vote":"Steffi with her hand out on the left, the shadow with the pliers on the right, both free of the cards."}
# One prompt per role for creative_generate_speech (eleven_v4, generations_count 1).
TAKES={
"N":"[urgent, out of breath, girl of 13] Nach Hause! Schnell, A! [long pause] [shouting over noise] Halt dich an mir fest! [long pause] [quiet, suspicious] Emil, bleib stehen. Das ist nicht unser Flur. [long pause] [puzzled] Aber wer hat die alte Tapete hingeklebt? [long pause] [confused] Wie, falsches Jahr? [long pause] [whispering, urgent] Pssst! Sag jetzt nichts! [long pause] [nervous, quiet] Wer? [long pause] [urgent] Schnell! Was sollen wir machen?",
"E":"[screaming, little boy] Das Seil ist gerissen! Wir fallen! [long pause] [happy, relieved, calling] Mama! Wir sind wieder da! [long pause] [stubborn] Doch! Da steht unser Name! [long pause] [amazed] Lina, die sieht aus wie du! [long pause] [baffled] Steffi? So heißt doch Mama! [long pause] [panicking] Dann kommen wir nie wieder nach Hause!",
"A":"[calm, polite, old machine] Keine Angst. Ich bremse. [long pause] [announcement] Fünfter Stock. Zu Hause. [long pause] [dry, a little embarrassed] Richtiger Stock. Falsches Jahr. [long pause] [dreamy, proud] Heute ist mein erster Tag. Vor vierzig Jahren. [long pause] [whispering, frightened] Lina. Da kommt er. [long pause] [trembling] Der Mann mit der Zange. Er klemmt mir gleich die Stimme ab.",
"K":"[cheerful, curious little girl] Hallo! Wer seid ihr denn? [long pause] [friendly] Ich bin Steffi. Wollt ihr reinkommen? [long pause] [whispering, excited] Kommt mit zu mir! Ich versteck euch!"}
