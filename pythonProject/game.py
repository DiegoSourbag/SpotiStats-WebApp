import random as r


class Game():
    def __init__(self, list):
        self.songs = list
        self.artist = list
        self.playlist = list

    def guess_songs(self):
        guess_songs = []
        x = r.randint(1, 10)
        top_song = self.songs[x]
        guess_songs.append(f'{top_song} Dit is de juiste')
        while len(guess_songs) != 5:
            y = r.randint(11, 49)
            print(y)
            other_song = self.songs[y]
            guess_songs.append(other_song)
        r.shuffle(guess_songs)
        return guess_songs

    def guess_artist(self):
        guess_artists = []
        x = r.randint(1, 10)
        top_artist = self.artist[x]
        guess_artists.append(f'{top_artist} Dit is de juiste')
        while len(guess_artists) != 5:
            y = r.randint(11, 50)
            other_song = self.songs[y]
            guess_artists.append(other_song)
        r.shuffle(guess_artists)
        return guess_artists

    def guess_playlist(self):
        playlists = []
        playlist_options = []
        for x in range(len(self.playlist['items'])):
            playlists.append([self.playlist['items'][x]['name'], self.playlist['items'][x]['id']])
            playlist_options.append(self.playlist['items'][x]['name'])
        y = r.randint(0, len(playlists)-1)
        playlist = playlists[y]
        return [playlist, playlist_options]

