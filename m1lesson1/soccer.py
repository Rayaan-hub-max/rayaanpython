# Soccer Game Logic with Boolean, Float, String, Int, If/If-Else, and Operators

# Variables
is_playing = True
score = 0.0
player_name = ""
is_goal = False
is_fair_play = True
goal_count = 0
penalty_count = 0

# Input from user
player_name = input("Enter your name: ")
is_playing = input("Are you playing? (True/False): ").strip().lower() == "true"
score = float(input("Enter your score: "))
goal_count = int(input("Enter goals scored: "))
penalty_count = int(input("Enter penalties scored: "))

# Logic using if, elif, else, and, or, not
if is_playing and score > 0:
    if goal_count > 0 or penalty_count > 0:
        if is_fair_play:
            print(f"{player_name} is playing fairly and scoring points.")
        else:
            print(f"{player_name} is not following fair play rules.")
    else:
        print(f"{player_name} has no goals or penalties yet.")
elif is_playing:
    print(f"{player_name} is playing but has no score yet.")
else:
    print(f"{player_name} is not playing.")

# Additional checks with boolean operators
if score >= 50 and goal_count >= 2:
    print("Congratulations! You are doing great in soccer.")
elif score < 50:
    print("Keep practicing to improve your soccer skills.")
else:
    print("You need to work harder on your game.")

# Using double asterisks for string formatting
print(f"{'='*30} Soccer Stats {'='*30}")
print(f"Player: {player_name}")
print(f"Score: {score:.2f}")
print(f"Goals: {goal_count}")
print(f"Penalties: {penalty_count}")
print(f"{'='*30}")

# Example of boolean evaluation
if not is_playing:
    print("You must be playing to see results.")