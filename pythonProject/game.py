import random as r


class Game():
    '''
    A class for games based on user spotify data.

    :parameter:
        songs (list): top 50 songs of user
        artist (list): top 50 artists of user
        playlist (list): all playlists of user
        answers (dictionary): input from games
    '''

    def __init__(self, list):
        '''
        Initializes variables for Game.

        :param list:
            songs (list): top 50 songs of user
            artist (list): top 50 artists of user
            playlist (list): all playlists of user
            answers (dictionary): input from games
        '''
        self.songs = list
        self.artist = list
        self.playlist = list
        self.answers = list

    def guess_songs(self):
        '''
        This function picks one song from the top 10 favorite songs
        and four from the rest of the top 50 songs.

        :return:
            guess (dict): dictionary with the right and wrong choices
        '''
        guess = {}
        guess_songs = []
        x = r.randint(0, 9)
        top_song = self.songs[x]
        guess['right'] = top_song
        while len(guess_songs) != 4:
            y = r.randint(10, 49)
            other_song = self.songs[y]
            if other_song not in guess_songs:
                guess_songs.append(other_song)
        r.shuffle(guess_songs)
        guess['false'] = guess_songs
        return guess

    def guess_artist(self):
        '''
        This function picks one artist from the top 10 favorite artists
        and four from the rest of the top 50 artists.

        :return:
            guess (dict): dictionary with the right and wrong choices
        '''
        guess = {}
        guess_artists = []
        x = r.randint(0, 9)
        top_artist = self.artist[x]
        guess['right'] = top_artist
        while len(guess_artists) != 4:
            y = r.randint(11, 49)
            y = r.randint(10, 49)
            other_artist = self.artist[y]
            if other_artist not in guess_artists:
                guess_artists.append(other_artist)
        r.shuffle(guess_artists)
        guess['false'] = guess_artists
        return guess

    def guess_playlist(self):
        '''
        This function picks one playlist from 10 user playlists.

        :return:
            list: consists of the chosen playlist and 10 options
        '''
        playlists = []
        playlist_options = []
        for x in range(len(self.playlist['items'])):
            playlists.append([self.playlist['items'][x]['name'], self.playlist['items'][x]['id']])
            playlist_options.append(self.playlist['items'][x]['name'])
        y = r.randint(0, len(playlists)-1)
        playlist = playlists[y]
        return [playlist, playlist_options]

    def check(self):
        '''
        This function checks if the right answer for a game has been chosen.

        :return:
            boolean: if the correct answer is chosen or not
        '''
        if self.answers['answer'] == self.answers['right']:
            return True
        return False
