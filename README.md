# 📘 Facebook Friend Recommendation System

This project implements a simple **Friend Recommendation System**,
similar to how social media platforms (like Facebook) suggest new
friends based on **mutual connections**.

It uses a Python class to store friend relationships and generate
suggestions by analyzing **friends-of-friends**.

------------------------------------------------------------------------

## 🚀 Features

-   Add new users (friends)
-   Create friendship connections between two people
-   Suggest new friends based on **mutual friend count**
-   Avoid recommending:
    -   Existing direct friends\
    -   The user itself\
-   Returns sorted suggestions (highest mutual friends first)
-   Lightweight and beginner-friendly

------------------------------------------------------------------------

## 🧠 How the Algorithm Works

For a given user:

1.  Get all **direct friends**
2.  Look at each of their friends (friends-of-friends)
3.  Count how many **mutual friends** each person has
4.  Exclude:
    -   The user
    -   Direct friends\
5.  Sort suggestions by highest mutual-friend count

------------------------------------------------------------------------

## 📂 Project Structure

    Facebook_Friend_Recommendation/
    │── facebook_friend_suggestion.py
    │── README.md

------------------------------------------------------------------------

## 📝 Code Example

``` python
class FacebookFriendSuggestion:
    def __init__(self):
        self.Friends = {}

    def create_friend(self, friend):
        self.Friends[friend] = []

    def create_friends(self, friend1, friend2):
        if friend1 not in self.Friends:
            self.Friends[friend1] = []
        if friend2 not in self.Friends:
            self.Friends[friend2] = []
        self.Friends[friend1].append(friend2)
        self.Friends[friend2].append(friend1)

    def friend_suggestion(self, friend):
        if friend not in self.Friends:
            return "Friend does not exist"

        direct_friends = set(self.Friends[friend])
        suggestions = {}

        for df in direct_friends:
            for f in self.Friends[df]:
                if f != friend and f not in direct_friends:
                    suggestions[f] = suggestions.get(f, 0) + 1

        return dict(sorted(suggestions.items(), key=lambda x: x[1], reverse=True))
```

------------------------------------------------------------------------

## ▶️ Sample Usage

``` python
obj = FacebookFriendSuggestion()
obj.create_friends("A", "B")
obj.create_friends("B", "C")
obj.create_friends("C", "D")
obj.create_friends("D", "A")

print(obj.friend_suggestion("A"))
```

### **Sample Output**

    {'C': 2}

------------------------------------------------------------------------

## 🛠 Future Improvements (Optional)

-   Add weighted scoring system
-   Add user attributes (location, interests)
-   Build a small UI (Streamlit)
-   Visualize graph connections using NetworkX

------------------------------------------------------------------------

## 📄 License

This project is open-source and free to use.
