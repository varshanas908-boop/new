import numpy as np
# 1. Load the CSV file using NumPy
data = np.genfromtxt("task.py\\ipl_num.csv",delimiter=",",dtype=str,skip_header=1)
# Convert columns
print(data.shape)
season = data[:, 0].astype(int)
print(season)
team_1 = data[:, 1]
print(team_1)
team_2 = data[:, 2]
print(team_2)
team_1_runs = data[:, 6].astype(float).astype(int)
print(team_1_runs)
team_2_runs = data[:, 8].astype(float).astype(int)
print(team_2_runs)
total_runs = data[:, 5].astype(float).astype(int)
print(total_runs)
total_wickets = data[:, 6].astype(float).astype(int)
print(total_wickets)
venue = data[:, 7]
print(venue)
winner = data[:, 8]
print(winner)
man_of_match_runs = data[:, 8].astype(float).astype(int)
print(man_of_match_runs)

# 2. Total number of matches played
total_matches = data.shape[0]
print("2. Total matches played:", total_matches)

# 3. Matches played in 2023 season
matches_2023 = data[season == 2023]
print("3. Matches in 2023:", matches_2023.shape[0])

# 4. Max and Min runs by team_1
max_runs = np.max(team_1_runs)
min_runs = np.min(team_1_runs)
print("4. Max Team1 runs:", max_runs, "| Min Team1 runs:", min_runs)

# 5. Average man_of_match_runs
avg_mom_runs = np.mean(man_of_match_runs)
print("5. Avg Man of Match runs:", avg_mom_runs)

# 6. Matches played at Wankhede
wankhede_matches = np.sum(venue == "Wankhede")
print("6. Wankhede matches:", wankhede_matches)

# 7. Matches where total_wickets > 15
high_wicket_matches = data[total_wickets > 15]
print("7. High wicket matches:", high_wicket_matches.shape[0])

# 8. Matches where team_1_runs > team_2_runs
team1_wins = data[team_1_runs > team_2_runs]
print("8. Team1 wins:", team1_wins.shape[0])

# 9. Average total runs per match
avg_total_runs = np.mean(total_runs)
print("9. Avg total runs:", avg_total_runs)

# 10. Matches CSK won
csk_wins = np.sum(winner == "CSK")
print("10. CSK wins:", csk_wins)

# 11. Matches where RCB played
rcb_matches = data[(team_1 == "RCB") | (team_2 == "RCB")]
print("11. RCB matches:", rcb_matches.shape[0])

# 12. Season with highest number of matches
unique_seasons, counts = np.unique(season, return_counts=True)
top_season = unique_seasons[np.argmax(counts)]
print("12. Season with most matches:", top_season)

# 13. Matches where man_of_match_runs >= 75
high_mom_matches = data[man_of_match_runs >= 75]
print("13. High MOM matches:", high_mom_matches.shape[0])
# 14. Win percentage of MI
mi_played = np.sum((team_1 == "MI") | (team_2 == "MI"))
mi_wins = np.sum(winner == "MI")
mi_win_percentage = (mi_wins / mi_played) * 100 if mi_played > 0 else 0
print("14. MI win %:", round(mi_win_percentage, 2))
# 15. Matches between MI vs CSK
mi_csk_matches = data[
    ((team_1 == "MI") & (team_2 == "CSK")) |
    ((team_1 == "CSK") & (team_2 == "MI"))
]
print("15. MI vs CSK matches:", mi_csk_matches.shape[0])
# 16. Top 5 highest scoring matches
top_5_matches = data[np.argsort(total_runs)[-5:]][::-1]
print("16. Top 5 highest scoring matches:\n", top_5_matches)
# 17. Average wickets per season
avg_wickets_per_season = {
    s: np.mean(total_wickets[season == s])
    for s in unique_seasons
}
print("17. Avg wickets per season:", avg_wickets_per_season)
# 18. Most common venue
venues, venue_counts = np.unique(venue, return_counts=True)
most_common_venue = venues[np.argmax(venue_counts)]
print("18. Most common venue:", most_common_venue)
# 19. Team with maximum wins
teams, win_counts = np.unique(winner, return_counts=True)
top_team = teams[np.argmax(win_counts)]
print("19. Team with most wins:", top_team)
# 20. Replace matches with total_wickets < 8
match_type = np.where(total_wickets < 8, "Low Wicket Match", "Normal Match")
print("20. Match types (first 10):", match_type[:10])
# 21. Normalize team_1_runs
team_1_runs_normalized = (
    (team_1_runs - np.min(team_1_runs)) /
    (np.max(team_1_runs) - np.min(team_1_runs))
)
print("21. Normalized Team1 runs (first 10):", team_1_runs_normalized[:10])
# 22. Run difference
run_difference = team_1_runs - team_2_runs
print("22. Run difference (first 10):", run_difference[:10])
# 23. Standard deviation of total runs
std_total_runs = np.std(total_runs)
print("23. Std deviation of total runs:", std_total_runs)
# 24. Sort matches by man_of_match_runs (descending)
sorted_by_mom = data[np.argsort(man_of_match_runs)[::-1]]
print("24. Top 5 by MOM runs:\n", sorted_by_mom[:5])
# 25. Train-test split (70-30)
indices = np.random.permutation(len(data))
split_index = int(0.7 * len(data))
train_data = data[indices[:split_index]]
test_data = data[indices[split_index:]]
print("25. Train size:", train_data.shape, "| Test size:", test_data.shape)
