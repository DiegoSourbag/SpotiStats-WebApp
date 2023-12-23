import random as r


class Game():
    def __init__(self, list):
        self.songs = list
        self.artist = list
        self.playlist = list
        self.answers = list

    def guess_songs(self):
        guess = {}
        guess_songs = []
        x = r.randint(1, 10)
        top_song = self.songs[x]
        guess['right'] = top_song
        while len(guess_songs) != 4:
            y = r.randint(11, 49)
            other_song = self.songs[y]
            if other_song not in guess_songs:
                guess_songs.append(other_song)
        r.shuffle(guess_songs)
        guess['false'] = guess_songs
        return guess

    def guess_artist(self):
        guess = {}
        guess_artists = []
        x = r.randint(1, 10)
        top_artist = self.artist[x]
        guess['right'] = top_artist
        while len(guess_artists) != 4:
            y = r.randint(11, 49)
            other_artist = self.artist[y]
            if other_artist not in guess_artists:
                guess_artists.append(other_artist)
        r.shuffle(guess_artists)
        guess['false'] = guess_artists
        return guess

    def guess_playlist(self):
        playlists = []
        playlist_options = []
        for x in range(len(self.playlist['items'])):
            playlists.append([self.playlist['items'][x]['name'], self.playlist['items'][x]['id']])
            playlist_options.append(self.playlist['items'][x]['name'])
        y = r.randint(0, len(playlists)-1)
        playlist = playlists[y]
        return [playlist, playlist_options]

    def check(self):
        if self.answers['answer'] == self.answers['right']:
            return True
        return False