from spotify_api import SpotifyAPI
from flask import Flask, render_template, request, session, redirect
from flask.views import MethodView
from game import Game
import random as r
from dataset import DataSheet
from recommendation_form import RecommendForm

spotitails = Flask(__name__)
spotifyapi = SpotifyAPI(token_info='token_info',
                        client_id="0a42b7551e884023ba2c5a87046349cd",
                        client_secret="a4df7ba3401246e0bb1a5cb991ba38f4",
                        redirect_uri="http://localhost:5000/redirect",
                        scope=" ".join([
                                        'ugc-image-upload',
                                        'user-read-playback-state',
                                        'user-modify-playback-state',
                                        'user-read-currently-playing',
                                        'streaming',
                                        'app-remote-control',
                                        'user-read-email',
                                        'user-read-private',
                                        'playlist-read-collaborative',
                                        'playlist-modify-public',
                                        'playlist-read-private',
                                        'playlist-modify-private',
                                        'user-library-modify',
                                        'user-library-read',
                                        'user-top-read',
                                        'user-read-playback-position',
                                        'user-read-recently-played',
                                        'user-follow-read',
                                        'user-follow-modify'
                                        ]))
spotifyapi.redirectdef = 'user_page'

spotitails.secret_key = "ONcs92894fhno"
spotitails.config['SESSION_COOKIE_NAME'] = 'spotitailsCOOKIE'


class HomePage(MethodView):
    def home(self):
        artist_info = DataSheet('files/spotify_artist_data.csv')
        top_artist = artist_info.get_top_list([artist_info.get_columns()[1],
                                               artist_info.get_columns()[2]])

        song_info = DataSheet('files/spotify-2023.csv')
        top_songs = song_info.get_top_list([song_info.get_columns()[0],
                                            song_info.get_columns()[1],
                                            song_info.get_columns()[2]])


        artist_info.sort(artist_info.get_columns()[2])
        top_followed = artist_info.get_top_list([artist_info.get_columns()[1],
                                                artist_info.get_columns()[2]])
        info = {'top_artist': top_artist, 'top_songs': top_songs, 'top_followed': top_followed}
        return info

    def get(self):
        info = self.home()
        try:
            username = spotifyapi.get_user_info().me()['display_name']
        except:
            username = 'login'
        return render_template(template_name_or_list='home.html',
                               info=info,
                               username=username)

    def post(self):
        pass


class RecommendationPage(MethodView):

    def recommendations(self, artist, track=''):
        '''
        This function creates a list of recommendations bases on artist and track input

        :param artist (str): input string of artist name
        :param track (str): input string of track name
        :return:
            recommendation (dict): dictionary with 10 recommendations
        '''
        recommendation = {}
        sp = spotifyapi.get_info()
        artist = sp.search(q=artist, type='artist')['artists']['items'][0]['id']
        if track == "":
            track_info = sp.recommendations(limit=10, seed_artists=[artist])
        else:
            track = sp.search(q=track, type='track')['tracks']['items'][0]['id']
            track_info = sp.recommendations(limit=10, seed_artists=[artist], seed_tracks=[track])
        for i in range(len(track_info['tracks'])):
            recommendation[i] = [track_info['tracks'][i]['name'],
                                 track_info['tracks'][i]['artists'][0]['name'],
                                 track_info['tracks'][i]['album']['images']]
        return recommendation

    def get(self):
        form = RecommendForm()
        try:
            username = spotifyapi.get_user_info().me()['display_name']
        except:
            username = 'login'
        return render_template('recommendation.html',
                               form=form,
                               username=username)

    def post(self):
        form = RecommendForm(request.form)
        artist = form.artist.data
        track = form.track.data
        try:
            username = spotifyapi.get_user_info().me()['display_name']
        except:
            username = 'login'
        recommendations = self.recommendations(artist=artist, track=track)
        return render_template('recommendation.html',
                               recommendations=recommendations,
                               form=form,
                               username=username)


class UserPage(MethodView):

    def current_tracks(self):
        '''
        This function gets the 50 lasts played songs, and their artist from the user.

        :return:
            recent_songs (dict): dictionary with 50 last played songs and their artists
        '''
        recent_songs = {}
        sp = spotifyapi.get_user_info()
        track_info = sp.current_user_recently_played(limit=50)
        for i in range(len(track_info['items'])):
            recent_songs[i] = [track_info['items'][i]['track']['name'],
                               track_info['items'][i]['track']['artists'][0]['name'],
                               track_info['items'][i]['track']['album']['images']]
        return recent_songs

    def user_top_stats(self):
        '''
        This function gets the 50 top songs (with artist) and 50 top artists from the user.

        :return:
            stats (dict): Dicionary with 50 user top songs (with artist) and 50 user top artists
        '''
        stats, songs, artists = {}, {}, {}
        sp = spotifyapi.get_user_info()
        track_info = sp.current_user_top_tracks(limit=50, time_range='long_term')
        artist_info = sp.current_user_top_artists(limit=50, time_range='long_term')
        for i in range(len(track_info['items'])):
            songs[i] = [track_info['items'][i]['name'],
                        track_info['items'][i]['artists'][0]['name'],
                        track_info['items'][i]['album']['images']]
            artists[i] = [artist_info['items'][i]['name'],
                          artist_info['items'][i]['images']]
        stats['songs'], stats['artists'] = songs, artists
        return stats

    def get(self):
        try:
            current_played = self.current_tracks()
            user_top_stats = self.user_top_stats()
            return render_template('user_dashboard.html',
                                    current_played=current_played,
                                    user_top_stats=user_top_stats,
                                    username=spotifyapi.get_user_info().me()['display_name'])
        except:
            return redirect('/login')

    def post(self):
        current_played = self.current_tracks()
        user_top_stats = self.user_top_stats()

        return render_template('user_dashboard.html',
                               current_played=current_played,
                               user_top_stats=user_top_stats,
                               username=spotifyapi.get_user_info().me()['display_name'])


class GamePage(MethodView):

    def guess_song(self):
        '''
        This function creates a list of the users 50 favorite songs.

        :return:
            guess (dict): dictionary with 'right' and 'false' options
        '''
        songs = []
        sp = spotifyapi.get_user_info()
        song_info = sp.current_user_top_tracks(limit=50, time_range='long_term')
        for i in range(len(song_info['items'])):  
            song = song_info['items'][i]['name']
            songs.append(song)
        song_game = Game(songs)
        guess = song_game.guess_item()
        return guess

    def guess_artist(self):
        '''
        This function creates a list of the users 50 favorite artists.

        :return:
            guess (dict): dictionary with 'right' and 'false' options
        '''
        artists = []
        sp = spotifyapi.get_user_info()
        artist_info = sp.current_user_top_artists(limit=50, time_range='long_term')
        for i in range(len(artist_info['items'])):
            artist = artist_info['items'][i]['name']
            artists.append(artist)
        artist_game = Game(artists)
        guess = artist_game.guess_item()
        return guess

    def guess_playlist(self):
        '''
        This function takes 10 random playlists from the user
        These are sent to Game(playlist_info).guess_playlist()
        Then 1 random track is taken from the returned playlist.

        :return:
            guess (dict): Dictionary with chosen track and playlist, and all options
        '''
        guess = {}
        sp = spotifyapi.get_user_info()
        user_playlist = sp.user_playlists(user=sp.me()['id'])
        if len(user_playlist['items']) > 10:
            offset = r.randint(0, len(user_playlist['items'])-10)
        else:
            offset = 0
        playlist_info = sp.current_user_playlists(limit=10, offset=offset)
        guess_options = Game(playlist_info).guess_playlist()
        random = r.randint(0, len(sp.playlist_tracks(playlist_id=guess_options[0][1])['items'])-1)
        track = sp.playlist_tracks(playlist_id=guess_options[0][1])['items'][random]['track']['name']
        guess['right'], guess['playlist'], guess['options'] = track, guess_options[0][0], guess_options[1]
        return guess

    def get(self):
        try:
            session['streak'] = 0
            guess_artist = self.guess_artist()
            session['guess_artist_dict'] = guess_artist
            guess_artist = [guess_artist['right']] + guess_artist['false']
            r.shuffle(guess_artist)
            session['guess_artist'] = guess_artist

            guess_song = self.guess_song()
            session['guess_song_dict'] = guess_song
            guess_song = [guess_song['right']] + guess_song['false']
            r.shuffle(guess_song)
            session['guess_song'] = guess_song
            guess_playlist = self.guess_playlist()
            session['guess_playlist'] = guess_playlist
            playlist_game = guess_playlist['options']
            r.shuffle(playlist_game)
            return render_template('games.html', guess_artist=guess_artist,
                                   guess_playlist=guess_playlist,
                                   guess_song=guess_song,
                                   streak=session.get('streak'),
                                   username=spotifyapi.get_user_info().me()['display_name'])
        except:
            return redirect("/login")

    def post(self):
        selected_option = request.form.get('answer')

        if request.form['form_type'] == 'artist':
            guess_song = session.get('guess_song')
            right = session.get('guess_artist_dict', ['test'])['right']
            if selected_option == right:
                session['streak'] = session.get('streak', 0) + 1
            else:
                session['streak'] = 0
            guess_artist = self.guess_artist()
            session['guess_artist_dict'] = guess_artist
            guess_artist = [guess_artist['right']] + guess_artist['false']
            r.shuffle(guess_artist)

        elif request.form['form_type'] == 'song':
            guess_artist = session.get('guess_artist')
            right = session.get('guess_song_dict', ['test'])['right']
            if selected_option == right:
                session['streak'] = session.get('streak', 0) + 1
            else:
                session['streak'] = 0
            guess_song = self.guess_song()
            session['guess_song_dict'] = guess_song
            guess_song = [guess_song['right']] + guess_song['false']
            r.shuffle(guess_song)

        elif request.form['form_type'] == 'playlist':
            guess_artist = session.get('guess_artist')
            guess_song = session.get('get_song')
            right = session.get('guess_playlist')['playlist']
            if selected_option == right:
                session['streak'] = session.get('streak', 0) + 1
            else:
                session['streak'] = 0
            guess_playlist = self.guess_playlist()
            session['guess_playlist'] = guess_playlist
            playlist_game = guess_playlist['options']
            r.shuffle(playlist_game)

        return render_template('games.html', option=selected_option,
                               guess_artist=guess_artist,
                               guess_song=guess_song,
                               guess_playlist=guess_playlist,
                               right=right,
                               streak=session.get('streak'),
                               username=spotifyapi.get_user_info().me()['display_name'])




def update_dataset():
    source = DataSheet('files/spotify_artist_data.csv')
    datasheet = source.extract_data()
    sp = spotifyapi.get_user_info()
    followers_list = []
    popularity_list = []
    for n in range(len(datasheet[source.get_columns()[0]])):
        artist_name = datasheet['Artist Name'][n]
        popularity = sp.search(q='{}'.format(artist_name),
                               type='artist')['artists']['items'][0]['popularity']
        popularity_list.append(str(popularity))
        followers = sp.search(q='{}'.format(artist_name),
                              type='artist')['artists']['items'][0]['followers']['total']
        followers_list.append(str(followers))
    datasheet['follows'] = followers_list
    datasheet['popularity'] = popularity_list
    source.update(datasheet)
    return 'updated'

@spotitails.route('/update')
def dataset_add_covers():
    source = DataSheet('files/spotify-2023.csv')
    datasheet = source.extract_data()
    sp = spotifyapi.get_user_info()
    images_list = []
    for n in range(len(datasheet[source.get_columns()[0]])):
        artist_name = datasheet['track_name'][n]
        if len(sp.search(q="{}".format(artist_name), type='track')['tracks']['items']) == 0:
            print(artist_name)
        image = sp.search(q="{}".format(artist_name),
                          type='track')['tracks']['items'][0]['album']['image'][0]['url']
        images_list.append(str(image))
    datasheet['images'] = images_list
    source.update(datasheet)
    return 'updated'

spotitails.add_url_rule(rule='/login', view_func=spotifyapi.login)
spotitails.add_url_rule(rule='/redirect', view_func=spotifyapi.redirectPage)
spotitails.add_url_rule(rule='/', view_func=HomePage.as_view('home_page'))
spotitails.add_url_rule(rule='/games', view_func=GamePage.as_view('games_page'))
spotitails.add_url_rule(rule='/user', view_func=UserPage.as_view('user_page'))
spotitails.add_url_rule(rule='/get-recommendations', view_func=RecommendationPage.as_view('recommendation_page'))


if __name__ == "__main__":
    spotitails.run(debug=False)




