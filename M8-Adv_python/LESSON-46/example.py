class Playlist:
    def __init__(self, name, genre):
        self.name = name
        self.genre = genre


rock = Playlist("Rock Mix", "Rock")
study = Playlist("Study Beats", "Lo-fi")
print(rock.name, "|", study.name)
