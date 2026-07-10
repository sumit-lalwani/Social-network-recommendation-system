# first load the data in python 

import json
def load_data(filename):
    with open(filename, "r") as f:
        data= json.load(f)
    return data

# Second we write a code to display users in a particular manner

def display_users(data):
    print("Users information :")
    for user in data["users"]:
        print(f" ID- {user["id"]}: {user["name"]} is friends with : {user["friends"]} and liked pages are : {user["liked_pages"]}")
    print("Pages information :")
    for page in data["pages"]:
        print(f"Page ID and page name- {page["id"]}: {page["name"]}")


data =load_data("data.json")
print("Printing the data.....")
display_users(data)
print("Thank you visit again :)")