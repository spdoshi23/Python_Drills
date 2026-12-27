class Playlist:
    def __init__(self, songs):
        self.songs = songs
    def __getitem__(self, key):
        return self.songs[key]

playlist = Playlist(["Song A", "Song B", "Song C", "Song D"])

print(playlist[0])
print(playlist[2])
print(playlist[-1])
print(playlist[1:3])




