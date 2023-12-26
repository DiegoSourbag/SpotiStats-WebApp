import random as r


class Game():
    '''
    A class for games based on user spotify data.

    :parameter:
        item (list): containing input for the game
    '''

    def __init__(self, list):
        '''
        Initializes variable for Game.

        :param list:
            item (list): containing input for the game
        '''
        self.item = list

    def guess_item(self):
        '''
        This function picks one item from the top 10 favorite items
        and four from the rest of the top 50 items.

        :return:
            guess (dict): dictionary with the right and wrong choices
        '''
        guess = {}
        guess_items = []
        x = r.randint(0, 9)
        top_item = self.item[x]
        guess['right'] = top_item
        while len(guess_items) != 4:
            y = r.randint(10, 49)
            other_song = self.item[y]
            if other_song not in guess_items:
                guess_items.append(other_song)
        r.shuffle(guess_items)
        guess['false'] = guess_items
        return guess

    def guess_playlist(self):
        '''
        This function picks one playlist from 10 user playlists.

        :return:
            list: consists of the chosen playlist and 10 options
        '''
        playlists = []
        playlist_options = []
        for x in range(len(self.item['items'])):
            playlists.append([self.item['items'][x]['name'], self.item['items'][x]['id']])
            playlist_options.append(self.item['items'][x]['name'])
        y = r.randint(0, len(playlists)-1)
        playlist = playlists[y]
        return [playlist, playlist_options]

    def check(self):
        '''
        This function checks if the right answer for a game has been chosen.

        :return:
            boolean: if the correct answer is chosen or not
        '''
        if self.item['answer'] == self.item['right']:
            return True
        return False
