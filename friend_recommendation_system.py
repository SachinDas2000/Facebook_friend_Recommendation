class FacebookFriendSuggestion:
    def __init__(self):
        self.Friends={}
    def create_friend(self,friend):
        self.Friends[friend]=[]
    def create_friends(self,friend1,friend2):
        if friend1 not in self.Friends:
            self.Friends[friend1]=[]
        if friend2 not in self.Friends:
            self.Friends[friend2]=[]
        self.Friends[friend1].append(friend2)
        self.Friends[friend2].append(friend1)
    def friend_suggestion(self,friend):
        if friend not in self.Friends:
            return "Friend does not exist"
        direct_friends = set(self.Friends[friend])
        suggestions = {}

        for df in direct_friends:
            for f in self.Friends[df]:
                if f != friend and f not in direct_friends:
                    suggestions[f] = suggestions.get(f, 0) + 1

        return suggestions
    
obj=FacebookFriendSuggestion()
obj.create_friends("A","B")
obj.create_friends("B","C")
obj.create_friends("C","D")
obj.create_friends("D","A")
print(obj.friend_suggestion("A"))