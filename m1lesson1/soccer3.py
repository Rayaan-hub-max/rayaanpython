# ULTRA SOCCER SIMULATOR 290 LINES
print("=== SOCCER SIM 290 LINES ===")
team1 = input("Enter Team 1: ")
team2 = input("Enter Team 2: ")
players = {
    team1:["Striker","Winger","Midfielder","Defender","Keeper"],
    team2:["Striker","Winger","Midfielder","Defender","Keeper"]
}
ratings = {
    "Striker":9,
    "Winger":7,
    "Midfielder":6,
    "Defender":5,
    "Keeper":8
}
score1 = 0
score2 = 0
pos1 = 50.0
pos2 = 50.0
shots1 = 0
shots2 = 0
fouls1 = 0
fouls2 = 0
yellow1 = 0
yellow2 = 0
red1 = 0
red2 = 0
inj1 = False
inj2 = False
minute = 0
print("Match:",team1,"vs",team2)
print("Players loaded.")
print("Starting possession:",pos1,"/",pos2)
print("Beginning simulation...")
print("====================================")
print("Half 1 begins")
print("====================================")
while minute < 45:
    minute += 1
    print("Minute:",minute)
    event = input("Event (a1,a2,f1,f2,y1,y2,r1,r2,i1,i2,p1,p2,c1,c2,t1,t2,n): ")
    if event=="a1":
        shots1 += 1
        chance = ratings["Striker"] * 1.3 + (pos1-pos2)/10
        if chance > 10:
            score1 += 1
            print(team1,"scores a powerful goal!")
        else:
            print(team1,"misses the shot.")
        pos1 += 3
        pos2 -= 3
    elif event=="a2":
        shots2 += 1
        chance = ratings["Striker"] * 1.2 + (pos2-pos1)/10
        if chance >= 10:
            score2 += 1
            print(team2,"scores a brilliant goal!")
        else:
            print(team2,"misses the shot.")
        pos2 += 3
        pos1 -= 3
    elif event=="f1":
        fouls1 += 1
        pos1 -= 2
        pos2 += 2
        print(team1,"commits a foul.")
    elif event=="f2":
        fouls2 += 1
        pos2 -= 2
        pos1 += 2
        print(team2,"commits a foul.")
    elif event=="y1":
        yellow1 += 1
        pos1 -= 1
        print(team1,"receives a yellow card.")
    elif event=="y2":
        yellow2 += 1
        pos2 -= 1
        print(team2,"receives a yellow card.")
    elif event=="r1":
        red1 += 1
        pos1 -= 5
        print(team1,"receives a red card!")
    elif event=="r2":
        red2 += 1
        pos2 -= 5
        print(team2,"receives a red card!")
    elif event=="i1":
        inj1 = True
        pos1 -= 4
        print(team1,"player injured!")
    elif event=="i2":
        inj2 = True
        pos2 -= 4
        print(team2,"player injured!")
    elif event=="p1":
        pos1 += 2
        pos2 -= 2
        print(team1,"executes a strong passing play.")
    elif event=="p2":
        pos2 += 2
        pos1 -= 2
        print(team2,"executes a strong passing play.")
    elif event=="c1":
        pos1 += 1
        print(team1,"makes a clever counterattack.")
    elif event=="c2":
        pos2 += 1
        print(team2,"makes a clever counterattack.")
    elif event=="t1":
        pos1 += 0.5
        print(team1,"keeps tactical pressure.")
    elif event=="t2":
        pos2 += 0.5
        print(team2,"keeps tactical pressure.")
    else:
        print("No event this minute.")
    if pos1 < 0: pos1 = 0
    if pos2 < 0: pos2 = 0
    if pos1 > 100: pos1 = 100
    if pos2 > 100: pos2 = 100
    print("Score:",team1,score1,"-",team2,score2)
    print("Possession:",pos1,"/",pos2)
    print("Shots:",team1,shots1,"/",team2,shots2)
    print("Fouls:",team1,fouls1,"/",team2,fouls2)
    print("Cards:",team1,"Y",yellow1,"R",red1,"/",team2,"Y",yellow2,"R",red2)
    print("Injuries:",team1,inj1,"/",team2,inj2)
print("====================================")
print("Half 1 ends")
print("====================================")
print("Score:",team1,score1,"-",team2,score2)
print("====================================")
print("Half 2 begins")
print("====================================")
while minute < 90:
    minute += 1
    print("Minute:",minute)
    event = input("Event (a1,a2,f1,f2,y1,y2,r1,r2,i1,i2,p1,p2,c1,c2,t1,t2,n): ")
    if event=="a1":
        shots1 += 1
        chance = ratings["Striker"] * 1.4 + (pos1-pos2)/9
        if chance > 11:
            score1 += 1
            print(team1,"scores a second-half goal!")
        else:
            print(team1,"misses.")
        pos1 += 3
        pos2 -= 3
    elif event=="a2":
        shots2 += 1
        chance = ratings["Striker"] * 1.4 + (pos2-pos1)/9
        if chance > 11:
            score2 += 1
            print(team2,"scores a second-half goal!")
        else:
            print(team2,"misses.")
        pos2 += 3
        pos1 -= 3
    elif event=="f1":
        fouls1 += 1
        pos1 -= 2
        pos2 += 2
        print(team1,"foul.")
    elif event=="f2":
        fouls2 += 1
        pos2 -= 2
        pos1 += 2
        print(team2,"foul.")
    elif event=="y1":
        yellow1 += 1
        pos1 -= 1
        print(team1,"yellow card.")
    elif event=="y2":
        yellow2 += 1
        pos2 -= 1
        print(team2,"yellow card.")
    elif event=="r1":
        red1 += 1
        pos1 -= 5
        print(team1,"red card!")
    elif event=="r2":
        red2 += 1
        pos2 -= 5
        print(team2,"red card!")
    elif event=="i1":
        inj1 = True
        pos1 -= 4
        print(team1,"injury.")
    elif event=="i2":
        inj2 = True
        pos2 -= 4
        print(team2,"injury.")
    elif event=="p1":
        pos1 += 2
        pos2 -= 2
        print(team1,"passing play.")
    elif event=="p2":
        pos2 += 2
        pos1 -= 2
        print(team2,"passing play.")
    elif event=="c1":
        pos1 += 1
        print(team1,"counterattack.")
    elif event=="c2":
        pos2 += 1
        print(team2,"counterattack.")
    elif event=="t1":
        pos1 += 0.5
        print(team1,"tactical push.")
    elif event=="t2":
        pos2 += 0.5
        print(team2,"tactical push.")
    else:
        print("No event.")
    if pos1 < 0: pos1 = 0
    if pos2 < 0: pos2 = 0
    if pos1 > 100: pos1 = 100
    if pos2 > 100: pos2 = 100
    print("Score:",team1,score1,"-",team2,score2)
    print("Possession:",pos1,"/",pos2)
    print("Shots:",team1,shots1,"/",team2,shots2)
    print("Fouls:",team1,fouls1,"/",team2,fouls2)
    print("Cards:",team1,"Y",yellow1,"R",red1,"/",team2,"Y",yellow2,"R",red2)
    print("Injuries:",team1,inj1,"/",team2,inj2)
print("====================================")
print("End of Regular Time")
print("====================================")
print("Score:",team1,score1,"-",team2,score2)
extra = False
if score1 == score2:
    extra = True
    print("Match tied. Extra time begins.")
else:
    extra = False
if extra:
    et = 0
    while et < 30:
        et += 1
        print("Extra Minute:",et)
        e = input("Extra event (a1,a2,n): ")
        if e=="a1":
            shots1 += 1
            if ratings["Striker"] * 1.1 > 8:
                score1 += 1
                print(team1,"scores in extra time!")
        elif e=="a2":
            shots2 += 1
            if ratings["Striker"] * 1.1 > 8:
                score2 += 1
                print(team2,"scores in extra time!")
        else:
            print("No event.")
print("====================================")
print("FINAL RESULTS")
print("====================================")
print("Final Score:",team1,score1,"-",team2,score2)
print("Shots:",team1,shots1,"/",team2,shots2)
print("Fouls:",team1,fouls1,"/",team2,fouls2)
print("Cards:",team1,"Y",yellow1,"R",red1,"/",team2,"Y",yellow2,"R",red2)
print("Injuries:",team1,inj1,"/",team2,inj2)
print("Possession:",pos1,"/",pos2)
print("=== MATCH COMPLETE ===")