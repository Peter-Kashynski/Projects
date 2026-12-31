


def was_winner(clg_name, file): 
    file = open(f"{file}", "r")
    for line in file: 
        split_line = line.split(",")
        if split_line[-3] == clg_name: 
            is_prev_winner = split_line[-2] 
            if is_prev_winner == "Yes":
                return "Yes"
            else: 
                return "No"
    
    return "No"
    file.close()

# print(was_winner("CEC", "teams.csv"))



def judge_score(team_id, file):
    result = {}
    file = open(f"{file}", "r")
    for line in file:
        split_line = line.split(",")
        college_id = split_line[0]
        if college_id == team_id:
            judge = split_line[1]
            market_potential = int(split_line[-1][0])#grabbing first charcter to exclude new line
            innovation = int(split_line[-2])
            feasibility = int(split_line[-3])
            result[judge] = [feasibility, innovation, market_potential]
    return result

# print(judge_score("T001", "scores.csv"))



def avg_score(team_id, file): 
    
    total_score = 0 
    amount_of_scores = 0

    file = open(f"{file}", "r")
    for line in file: 
        split_line = line.split(",") 
        college_id = split_line[0] 
        
        if college_id == team_id: 
            market_Potential = int(split_line[-1][0])
            innovation = int(split_line[-2])
            feasibility = int(split_line[-3])

            score = market_Potential + innovation + feasibility
            total_score += score
            amount_of_scores += 1

    if amount_of_scores == 0: 
        return 0
    
    return total_score / amount_of_scores


# print(avg_score("T001", "scores.csv"))


def rank_team(team_name, file1, file2):

    team_id = None

    first = open(file1, "r")
    first.readline()

    for line in first:
        split_line = line.split(",")
        if split_line[1] == team_name:
            team_id = split_line[0]

    first.close()

    if team_id == None:
        return None

    votes_to_id = {}

    second = open(file2, "r")
    second.readline()

    for line in second:
        split_line = line.split(",")
        current_id = split_line[0]
        votes = int(split_line[1])
        votes_to_id[current_id] = votes

    second.close()

    sorted_votes = sorted(votes_to_id.values(), reverse=True)

    rank = 1

    for current_votes in sorted_votes:
        if current_votes == votes_to_id[team_id]:
            return rank
        rank += 1

    return None

# file1 = "teams.csv"
# file2 = "votes.csv"

# team_name = "SmartPark"
# print(rank_team(team_name, file1, file2))
# file = open("output.txt", "w")

# file.write("Hello World\n")
# file.write("Second line\n")

# file.close()

def judge_data(last_name, file):

    file_name = last_name.lower() + ".txt"
    write_file = open(file_name, "w")
    read_file = open(file, "r")

    for line in read_file:
        split_line = line.split(",")
        judge = split_line[1]

        if last_name in judge:
            write_file.write(line)

    read_file.close()
    write_file.close()

last_name = "Noor"
judge_data(last_name, "scores.csv")
    



    











































