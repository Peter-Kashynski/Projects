


# def count_favorites(favorites, activity): # {name: activity}

#     counter = 0 
#     for name in favorites: 
#         if favorites[name] == activity:
#             counter += 1 

#     return counter

# favorites = {"Maya": "Swimming", "Leo": "Swimming",
# "Nora": "Swimming", "Owen": "Swimming"}
# print(count_favorites(favorites, "Swimming"))


# def count_participation(records): # name: [list of activities]
#     counter = {} # activity: count
#     for activities in records.values():
#         for activity in activities:

#             if activity in counter: 
#                 counter[activity] += 1
                
#             else: 
#                 counter[activity] = 1

    # return counter

#TASK 3 

# def group_students(clubs={}): # name: [list of clubs]
#     if clubs == {}: 
#         return []
    
#     counter = {} # club: [list of students in that club]
#     for name, activities in clubs.items():
#         for activity in activities:
            
#             if activity in counter: 
#                 counter[activity].append(name)
#             else: 
#                 counter[activity] = [name]

#     result = []
#     for name, activities in counter.items():
#         result.append(activities)

#     return result



# Task 4

def eligible_activities(records, min_students=2): # records mapping name: [list of activites]
    
    counter = {} # club: [students in club]
    for name, clubs in records.items():
        for club in clubs: 
            if club in counter: 
                if name not in counter[club]:
                    counter[club].append(name)
            else: 
                counter[club] = [name]

    result = {}
    for club, names in counter.items():
        if len(names) >= min_students:
            result[club] = counter[club]

    return result


# Task 5 
def register_students(requests, capacities, enrolled): 
    # requests map name: [list of activities]
    # capacities map activity: capacity
    # enrolled maps activty: [list of names]

    for activity in capacities: 
        enrolled[activity] = []

    for name, activities in requests.items():
        for activity in activities:
            if name not in enrolled[activity]:
                if len(enrolled[activity]) < capacities[activity]:
                    enrolled[activity].append(name)




requests = {"Maya": ["Swimming", "Yoga", "Swimming"],
"Leo": ["Swimming", "Tennis"],
"Nora": ["Swimming", "Yoga"],
"Owen": ["Tennis"]}
capacities = {"Swimming": 2, "Yoga": 1,
"Tennis": 2, "Basketball": 3}
enrolled = {}
register_students(requests, capacities, enrolled)








































