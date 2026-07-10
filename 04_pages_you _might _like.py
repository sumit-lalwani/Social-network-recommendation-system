import json

def load_data(filename):
    with open(filename, "r") as f:
        return json.load(f)
    
def pages_you_might_like(data, user_id):
    users_liked_pages={}

    for user in data["users"]:
        users_liked_pages[user["id"]]= set(user["liked_pages"])

    if user_id not in users_liked_pages:
        print("User doesnt found!")
        print("Try Again.")
        quit()
    
    current_user_liked_page= users_liked_pages[user_id]
    pages_suggestions={}

    for other_user, pages in users_liked_pages.items():
        if other_user!= user_id:
            shared_pages= current_user_liked_page.intersection(pages)
            if shared_pages:
                for page in pages:
                    if page not in  current_user_liked_page:
                        pages_suggestions[page]= (pages_suggestions.get(page, 0) + len(shared_pages))
    sorted_pages= sorted(pages_suggestions.items(),key= lambda x: x[1], reverse=True )
    return [page_id for page_id, _ in sorted_pages]


data=load_data("massive_data.json")
user_id= int(input("Enter a user id of a person whom you want to find pages they might like: "))
pages_recommendations= pages_you_might_like(data, user_id)
print(pages_recommendations)