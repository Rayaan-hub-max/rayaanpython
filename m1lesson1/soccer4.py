

print("====================================")
print("WELCOME TO THE 500-LINE SOCCER SIMULATOR")
print("====================================")

team1 = input("Enter Team 1 name: ")
team2 = input("Enter Team 2 name: ")

print("Choose formation for",team1,"(433,442,352):")
form1 = input("Formation: ")
print("Choose formation for",team2,"(433,442,352):")
form2 = input("Formation: ")

# Ratings dictionary
ratings = {
    "Striker": 8,
    "Midfielder": 7,
    "Defender": 6,
    "Goalkeeper": 7
}

# Weather system
print("Choose weather (clear, rain, snow, wind):")
weather = input("Weather: ")

weather_effect = 0
if weather == "clear":
    weather_effect = 0
elif weather == "rain":
    weather_effect = -1
elif weather == "snow":
    weather_effect = -2
elif weather == "wind":
    weather_effect = -1
else:
    weather_effect = 0

# Crowd noise
print("Crowd intensity (low, medium, high):")
crowd = input("Crowd: ")

crowd_boost = 0
if crowd == "low":
    crowd_boost = 0
elif crowd == "medium":
    crowd_boost = 1
elif crowd == "high":
    crowd_boost = 2

# Initialize stats
score1 = 0
score2 = 0
shots1 = 0
shots2 = 0
fouls1 = 0
fouls2 = 0
yellow1 = 0
yellow2 = 0
red1 = 0
red2 = 0
inj1 = 0
inj2 = 0

pos1 = 50
pos2 = 50

# Stamina and morale
stamina1 = 100
stamina2 = 100
morale1 = 50
morale2 = 50

# Substitution counters
subs1 = 3
subs2 = 3

print("====================================")
print("MATCH BEGINS!")
print("====================================")

minute = 0

while minute < 45:
    minute += 1
    print("Minute:",minute)

    event = input("Event (a1,a2,f1,f2,y1,y2,r1,r2,i1,i2,s1,s2,n): ")

    # Attack team 1
    if event == "a1":
        shots1 += 1
        stamina1 -= 1
        morale1 += 1
        chance = ratings["Striker"] + (pos1-pos2)/10 + crowd_boost + weather_effect
        if chance > 7:
            score1 += 1
            print(team1,"scores!")
        else:
            print(team1,"misses.")

    # Attack team 2
    elif event == "a2":
        shots2 += 1
        stamina2 -= 1
        morale2 += 1
        chance = ratings["Striker"] + (pos2-pos1)/10 + crowd_boost + weather_effect
        if chance > 7:
            score2 += 1
            print(team2,"scores!")
        else:
            print(team2,"misses.")

    # Fouls
    elif event == "f1":
        fouls1 += 1
        pos1 -= 2
        pos2 += 2
        morale1 -= 1
        print(team1,"commits a foul.")

    elif event == "f2":
        fouls2 += 1
        pos2 -= 2
        pos1 += 2
        morale2 -= 1
        print(team2,"commits a foul.")

    # Yellow cards
    elif event == "y1":
        yellow1 += 1
        morale1 -= 2
        print(team1,"receives a yellow card.")

    elif event == "y2":
        yellow2 += 1
        morale2 -= 2
        print(team2,"receives a yellow card.")

    # Red cards
    elif event == "r1":
        red1 += 1
        stamina1 -= 10
        morale1 -= 5
        pos1 -= 5
        print(team1,"gets a red card!")

    elif event == "r2":
        red2 += 1
        stamina2 -= 10
        morale2 -= 5
        pos2 -= 5
        print(team2,"gets a red card!")

    # Injuries
    elif event == "i1":
        inj1 += 1
        stamina1 -= 15
        morale1 -= 10
        print(team1,"player injured!")

    elif event == "i2":
        inj2 += 1
        stamina2 -= 15
        morale2 -= 10
        print(team2,"player injured!")

    # Substitutions
    elif event == "s1":
        if subs1 > 0:
            subs1 -= 1
            stamina1 += 20
            morale1 += 10
            print(team1,"makes a substitution.")
        else:
            print("No subs left for",team1)

    elif event == "s2":
        if subs2 > 0:
            subs2 -= 1
            stamina2 += 20
            morale2 += 10
            print(team2,"makes a substitution.")
        else:
            print("No subs left for",team2)

    else:
        print("No event.")

    # Possession limits
    if pos1 < 0: pos1 = 0
    if pos2 < 0: pos2 = 0
    if pos1 > 100: pos1 = 100
    if pos2 > 100: pos2 = 100

    # Stamina effects
    if stamina1 < 30:
        pos1 -= 1
    if stamina2 < 30:
        pos2 -= 1

    # Morale effects
    if morale1 > 70:
        pos1 += 1
    if morale2 > 70:
        pos2 += 1

    print("Score:",team1,score1,"-",team2,score2)
    print("Possession:",pos1,"/",pos2)
    print("Stamina:",stamina1,"/",stamina2)
    print("Morale:",morale1,"/",morale2)

print("====================================")
print("HALFTIME")
print("====================================")

# Halftime morale boost
morale1 += 5
morale2 += 5

minute = 45

while minute < 90:
    minute += 1
    print("Minute:",minute)

    event = input("Event (a1,a2,f1,f2,y1,y2,r1,r2,i1,i2,s1,s2,var,n): ")

    # Attacks
    if event == "a1":
        shots1 += 1
        stamina1 -= 1
        morale1 += 1
        chance = ratings["Striker"] + (pos1-pos2)/10 + crowd_boost + weather_effect
        if chance > 7:
            score1 += 1
            print(team1,"scores!")
        else:
            print(team1,"misses.")

    elif event == "a2":
        shots2 += 1
        stamina2 -= 1
        morale2 += 1
        chance = ratings["Striker"] + (pos2-pos1)/10 + crowd_boost + weather_effect
        if chance > 7:
            score2 += 1
            print(team2,"scores!")
        else:
            print(team2,"misses.")

    # Fouls
    elif event == "f1":
        fouls1 += 1
        pos1 -= 2
        pos2 += 2
        morale1 -= 1
        print(team1,"foul.")

    elif event == "f2":
        fouls2 += 1
        pos2 -= 2
        pos1 += 2
        morale2 -= 1
        print(team2,"foul.")

    # Cards
    elif event == "y1":
        yellow1 += 1
        morale1 -= 2
        print(team1,"yellow card.")

    elif event == "y2":
        yellow2 += 1
        morale2 -= 2
        print(team2,"yellow card.")

    elif event == "r1":
        red1 += 1
        stamina1 -= 10
        morale1 -= 5
        pos1 -= 5
        print(team1,"red card!")

    elif event == "r2":
        red2 += 1
        stamina2 -= 10
        morale2 -= 5
        pos2 -= 5
        print(team2,"red card!")

    # Injuries
    elif event == "i1":
        inj1 += 1
        stamina1 -= 15
        morale1 -= 10
        print(team1,"injury!")

    elif event == "i2":
        inj2 += 1
        stamina2 -= 15
        morale2 -= 10
        print(team2,"injury!")

    # Subs
    elif event == "s1":
        if subs1 > 0:
            subs1 -= 1
            stamina1 += 20
            morale1 += 10
            print(team1,"substitution.")
        else:
            print("No subs left for",team1)

    elif event == "s2":
        if subs2 > 0:
            subs2 -= 1
            stamina2 += 20
            morale2 += 10
            print(team2,"substitution.")
        else:
            print("No subs left for",team2)

    # VAR decisions
    elif event == "var":
        print("VAR review...")
        decision = input("VAR decision (goal1,goal2,red1,red2,n): ")
        if decision == "goal1":
            score1 += 1
            print("VAR awards a goal to",team1)
        elif decision == "goal2":
            score2 += 1
            print("VAR awards a goal to",team2)
        elif decision == "red1":
            red1 += 1
            print(team1,"receives a VAR red card!")
        elif decision == "red2":
            red2 += 1
            print(team2,"receives a VAR red card!")
        else:
            print("VAR: No change.")

    else:
        print("No event.")

    # Possession limits
    if pos1 < 0: pos1 = 0
    if pos2 < 0: pos2 = 0
    if pos1 > 100: pos1 = 100
    if pos2 > 100: pos2 = 100

    # Stamina effects
    if stamina1 < 30:
        pos1 -= 1
    if stamina2 < 30:
        pos2 -= 1

    # Morale effects
    if morale1 > 70:
        pos1 += 1
    if morale2 > 70:
        pos2 += 1

    print("Score:",team1,score1,"-",team2,score2)
    print("Possession:",pos1,"/",pos2)
    print("Stamina:",stamina1,"/",stamina2)
    print("Morale:",morale1,"/",morale2)

print("====================================")
print("END OF REGULAR TIME")
print("====================================")

if score1 == score2:
    print("Match tied. Proceeding to penalty shootout.")
    p1 = 0
    p2 = 0

    for pen in range(5):
        print("Penalty",pen+1,"for",team1)
        shot = input("Goal? (y/n): ")
        if shot == "y":
            p1 += 1

        print("Penalty",pen+1,"for",team2)
        shot = input("Goal? (y/n): ")
        if shot == "y":
            p2 += 1

    print("Penalty Result:",team1,p1,"-",team2,p2)

    if p1 > p2:
        print(team1,"wins on penalties!")
    elif p2 > p1:
        print(team2,"wins on penalties!")
    else:
        print("Sudden death penalties!")
        sd1 = 0
        sd2 = 0
        while sd1 == sd2:
            print(team1,"sudden death shot")
            if input("Goal? (y/n): ") == "y":
                sd1 = 1
            print(team2,"sudden death shot")
            if input("Goal? (y/n): ") == "y":
                sd2 = 1

        if sd1 > sd2:
            print(team1,"wins!")
        else:
            print(team2,"wins!")

else:
    if score1 > score2:
        print(team1,"wins the match!")
    else:
        print(team2,"wins the match!")

print("====================================")
print("FINAL MATCH STATS")
print("====================================")
print("Score:",team1,score1,"-",team2,score2)
print("Shots:",team1,shots1,"/",team2,shots2)
print("Fouls:",team1,fouls1,"/",team2,fouls2)
print("Cards:",team1,"Y",yellow1,"R",red1,"/",team2,"Y",yellow2,"R",red2)
print("Injuries:",team1,inj1,"/",team2,inj2)
print("Possession:",pos1,"/",pos2)
print("Stamina:",stamina1,"/",stamina2)
print("Morale:",morale1,"/",morale2)
print("Subs used:",team1,3-subs1,"/",team2,3-subs2)
print("====================================")
print("MATCH COMPLETE — THANK YOU FOR PLAYING")
print("====================================")
