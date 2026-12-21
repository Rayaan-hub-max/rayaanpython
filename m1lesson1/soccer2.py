# Soccer Simulation (70 lines)
print("=== Soccer Match ===")
team1 = input("Enter Team 1: ")
team2 = input("Enter Team 2: ")
players = {team1:["Striker","Midfielder","Defender"],team2:["Striker","Midfielder","Defender"]}
ratings = {"Striker":8,"Midfielder":6,"Defender":5}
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
while minute < 10:
    minute += 1
    print("Minute:",minute)
    event = input("Event (a1,a2,f1,f2,y1,y2,r1,r2,i1,i2,n): ")
    if event=="a1":
        shots1 += 1
        chance = ratings["Striker"] * 1.2 + (pos1-pos2)/10
        if chance > 7:
            score1 += 1
            print(team1,"scores!")
        else:
            print(team1,"misses.")
        pos1 += 4
        pos2 -= 4
    elif event=="a2":
        shots2 += 1
        chance = ratings["Striker"] * 1.1 + (pos2-pos1)/10
        if chance >= 7:
            score2 += 1
            print(team2,"scores!")
        else:
            print(team2,"misses.")
        pos2 += 4
        pos1 -= 4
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
        print(team1,"red card.")
    elif event=="r2":
        red2 += 1
        pos2 -= 5
        print(team2,"red card.")
    elif event=="i1":
        inj1 = True
        pos1 -= 3
        print(team1,"injury.")
    elif event=="i2":
        inj2 = True
        pos2 -= 3
        print(team2,"injury.")
    else:
        print("No event.")
print("Final Score:",team1,score1,"-",team2,score2)