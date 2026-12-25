META=dict(slug="das-eis-bricht", name="Das Eis bricht", lang="de", single=True, teaser="", format="pov",
 titles=["Wer winkt uns da? 😳 IHR entscheidet, wie es weitergeht! #storytime #animation #spannend #shorts"],
 descriptions=["Schreib A oder B in die Kommentare. Danach machen wir Teil 2."],
 tags=['story', 'du entscheidest', 'interaktive geschichte', 'animation deutsch', '3d animation', 'spannende geschichte'])
# N = the one who holds the camera (Mika, 14), J = little sister Juna, P = dad on the radio
ROLES={"N":dict(engine="super3",sid=5,speed=1.10,pace=16.5,pitch=1.09,takes=6,caption="#ffffff"),
 "J":dict(engine="super3",sid=3,speed=1.06,pace=15,pitch=1.17,takes=6,caption="#ffd84a"),
 "P":dict(engine="super3",sid=8,speed=1.0,pace=14,takes=5,fx="radio",caption="#7fe0ff")}
EMPHASIS=[]
P1=[
("J","Mika! Das Eis bricht! Hinter dir!",0.25,"crack"),
("N","Festhalten, Juna! Lauft, Jungs, lauft!",0.55,"hold"),
("J","Du hast gesagt, das Eis hält!",0.2,"said"),
("N","Gestern hat es auch noch gehalten!",0.5,"held"),
("J","Mika, da ist was unter uns!",0.25,"under"),
("N","Das ist nur unser Schatten.",0.35,"shadow"),
("J","Unser Schatten hat Augen!",1.6,"eyes"),
("N","Achtung, da vorne ist ein Loch! Wir müssen springen!",2.8,"gap"),
("P","Kinder? Hört ihr mich? Fahrt zum Licht!",0.3,"radio"),
("J","Papa! Da vorne ist es! Er winkt uns!",0.4,"papa"),
("N","Vorsicht, links!",2.0,"ram"),
("J","Es drückt uns vom Licht weg!",0.3,"push"),
("N","Dann lenken wir dagegen!",0.5,"steer"),
("P","Wo bleibt ihr denn?",0.25,"where"),
("N","Wir sind gleich da, Papa. Wir sehen schon deine Lampe.",1.0,"see"),
("P","Welche Lampe?",1.4,"what"),
("P","Meine ist seit einer Stunde aus.",0.9,"out"),
("J","Mika? Wer winkt uns dann?",0.6,"who"),
("N","Hier draußen wohnt keiner.",0.6,"nobody"),
("J","Opa hat immer gesagt: Folge nie einem Licht auf dem Eis.",0.9,"opa"),
("N","Halt! Stopp!",1.4,"stop"),
("J","Guck mal, das Tier! Es will uns helfen!",0.25,"help"),
("N","Oder uns fressen!",0.5,"eat"),
("J","Das Eis geht auf! Links oder rechts?",0.35,"split"),
("N","Schnell! Was sollen wir machen?",7.0,"vote")]
P2=[]
