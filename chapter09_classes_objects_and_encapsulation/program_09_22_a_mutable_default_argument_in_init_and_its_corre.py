class Playlist:                       # faulty
    def __init__(self, name, songs=[]):
        self.name = name
        self.songs = songs

a = Playlist("Gym")
b = Playlist("Study")
a.songs.append("Song 1")
print(b.songs, a.songs is b.songs)

class SafePlaylist:                   # corrected
    def __init__(self, name, songs=None):
        self.name = name
        self.songs = list(songs) if songs is not None else []

a = SafePlaylist("Gym")
b = SafePlaylist("Study")
a.songs.append("Song 1")
print(b.songs, a.songs is b.songs)
