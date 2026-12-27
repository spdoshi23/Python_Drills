class Team:
    def __init__(self, players):
        self.players = players
    def __iter__(self):
        return iter(self.players)

team = Team(["Rahul", "Aman", "Rohit"])

for player in team:
    print(player)





