import json

def load_data(filename):
    with open(filename, "r") as f:
        return json.load(f)
    
def find_people_you_may_know(data, user_id):
    user_friends= {}
    for user in data["users"]:
        user_friends[user["id"]]= set(user["friends"])
    
    if user_id not in user_friends.keys():
        print("User doesnt found")
        quit()
    
    direct_friends= user_friends[user_id]
    suggestions={}
    for friend in direct_friends:
        for mutual in user_friends[friend]:
            if mutual!= user_id and mutual not in direct_friends:
                suggestions[mutual]= suggestions.get(mutual, 0) +1
    sorted_suggestions= sorted(suggestions.items(), key= lambda x: x[1], reverse=True)
    return [user_id for user_id, mutual_count in sorted_suggestions]
    


data=load_data("massive_data.json")
user_id =int(input("Enter id of a person whom you want to find possible friends: "))
recc= find_people_you_may_know(data, user_id) # recc means recommendations
print(recc)