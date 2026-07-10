# Program to clean the data
import json

def load_data(filename):
    with open(filename, "r") as f:
        data= json.load(f)
    return data

def clean_data(data):
    # Removing users with missing names
    data["users"]= [user for user in data["users"] if user["name"].strip()]
    print("Removed users with missing names")

    # Removing duplicate friends
    for user in data["users"]:
        user["friends"]= list(set(user["friends"]))
    print("Removed duplicate friends")

    # Removing inactive users
    data["users"] =[user for user in data["users"] if user["friends"] or user["liked_pages"]]
    print("Removed inactive users")

    # Removing duplicate pages
    unique_pages={}
    for page in data["pages"]:
        unique_pages[page["id"]]= page
    data["pages"]= list(unique_pages.values())
    print("Removed duplicate pages")
    return data

data= load_data("messy_data.json")
data= clean_data(data)
json.dump(data, open("cleaned_data.json", "w"), indent=4)
print("Cleaned data will be saved in \"cleaned.json\" file")
