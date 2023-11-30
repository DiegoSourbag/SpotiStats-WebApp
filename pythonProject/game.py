import random as r


class Game(object):
    def __init__(self, songs):
        self.songs = songs

    def guess_songs(self):
        guess_songs = []
        x = r.randint(1, 10)
        top_song = self.songs[x]
        guess_songs.append(f'{top_song} Dit is de juiste')
        while len(guess_songs) != 5:
            y = r.randint(11, 50)
            other_song = self.songs[y]
            guess_songs.append(other_song)
        r.shuffle(guess_songs)
        return guess_songs



