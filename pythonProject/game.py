import random as r


class Game:
    def __init__(self, list):
        self.songs = list
        self.artist = list

    def guess_songs(self):
        guess_songs = []
        x = r.randint(1,10)
        top_song = self.songs[x]
        guess_songs.append(f'{top_song} Dit is de juiste')
        while len(guess_songs) != 5:
            y = r.randint(11, 50)
            other_song = self.songs[y]
            guess_songs.append(other_song)
        r.shuffle(guess_songs)
        return guess_songs

    def guess_artist(self):
        guess_artist = []
        x = r.randint(1,10)
        top_artist = self.artist[x]
        guess_artist.append(f'{top_artist} Dit is de juiste')
        while len(guess_artist) != 5:
            y = r.randint(11, 50)
            other_song = self.songs[y]
            guess_artist.append(other_song)
        r.shuffle(guess_artist)
        return guess_artist

