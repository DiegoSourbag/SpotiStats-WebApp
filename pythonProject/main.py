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
                                        'user-library-read',
                                        'user-top-read',
                                        'user-read-recently-played',
                                        ]))
spotifyapi.redirectdef = 'user_page'

spotitails.secret_key = "ONcs92894fhno"
spotitails.config['SESSION_COOKIE_NAME'] = 'spotitailsCOOKIE'


class HomePage(MethodView):
    """
    HomePage class is the class for the home page in a web application.

    This class is responsible for handling all the functions which provide the functionalities
    for the home page of the application. It uses MethodeView of flask as a parent class.
    """
    def home(self):
        """
        Function to create the info for home_page.

        This function is responsible for rendering the top_lists of the
        artists and tracks for the web application.
        """
        artist_info = DataSheet('files/spotify_artist_data.csv')
        top_artist = artist_info.get_top_list([artist_info.get_columns()[0],
                                               artist_info.get_columns()[1],
                                               artist_info.get_columns()[6]])

        song_info = DataSheet('files/spotify-2023.csv')
        top_songs = song_info.get_top_list([song_info.get_columns()[0],
                                            song_info.get_columns()[1],
                                            song_info.get_columns()[2],
                                            song_info.get_columns()[3],
                                            ])

        artist_info.update(artist_info.sort('follows'))
        artist_info = DataSheet('files/spotify_artist_data.csv')
        top_followed = artist_info.get_top_list([artist_info.get_columns()[0],
                                                artist_info.get_columns()[3],
                                                 artist_info.get_columns()[6]])
        artist_info.update(artist_info.sort('Lead Streams'))
        info = {'top_artist': top_artist, 'top_songs': top_songs, 'top_followed': top_followed}
        return info

    def get(self):
        """
        Handles the GET request for the home_page.

        This method is responsible for processing GET requests. It retrieves data,
        and returns it to the user by rendering the home.html by using variables
        info and username which are called in the html.
        """
        info = self.home()
        try:
            username = spotifyapi.get_user_info().me()['display_name']
        except:
            username = 'login'
        return render_template(template_name_or_list='home.html',
                               info=info,
                               username=username)


class RecommendationPage(MethodView):
    """
    RecommendationPage class is the class for the recommendation page
    in a web application.

    This class deals with creation and processing for recommend data
    on the recommendation page. It includes handling user inputs,
    generating recommendations, and displaying them to the user in html.
    """
    def get_recommendations(self, artist, track=''):
        '''
        This function creates a list of recommendations based on artist and track input

        :param:
            artist (str): input string of artist name
            track (str): input string of track name
        :return:
            recommendation (dict): dictionary with 10 recommendations
        '''
        recommendation = {}
        sp = spotifyapi.get_spotify_info()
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
        """
        Handles the GET request of the recommendation_page.

        This definition processes GET requests. It retrieves data,
        and returns it to the user by rendering the recommendation.html by using variables
        and a form which are called in the html.
        """
        form = RecommendForm()
        try:
            username = spotifyapi.get_user_info().me()['display_name']
        except:
            username = 'login'
        return render_template('recommendation.html',
                               form=form,
                               username=username)

    def post(self):
        """
        Handles the POST request of the recommendation_page.

        This definition processes POST requests, which include
        form-data submission of the user. It processes the submitted-data and
        return a dictionary with the recommendations which are called in the
        rendered template recommendation.html.
        """
        form = RecommendForm(request.form)
        artist = form.artist.data
        track = form.track.data
        try:
            username = spotifyapi.get_user_info().me()['display_name']
        except:
            username = 'login'
        recommendations = self.get_recommendations(artist=artist, track=track)
        return render_template('recommendation.html',
                               recommendations=recommendations,
                               form=form,
                               username=username)


class UserPage(MethodView):
    """
    UserPage class is the class for managing the user_page in the web-application.

    It handles the display and management of user-specific data,
    like personal statistics, and history. This class
    interacts with the spotify user-profile within the web-application.
    """
    def current_tracks(self):
        '''
        This function gets up to 50 of the lasts played songs of the user,
        it also retrieves the song name, artist and album image of each track.

        :return:
            recent_songs (dict): dictionary with up to 50 last played songs, artists and album images.
        '''
        recent_songs = {}
        sp = spotifyapi.get_user_info()
        track_info = sp.current_user_recently_played(limit=50)
        for i in range(len(track_info['items'])):
            recent_songs[i] = [track_info['items'][i]['track']['name'],
                               track_info['items'][i]['track']['artists'][0]['name'],
                               track_info['items'][i]['track']['album']['images']]
        return recent_songs

    def user_top_stats(self, time_range):
        '''
        This function gets up to 50 of the favorite songs and artists of the user.
        it retrieves the song name, artist and album image of each favorite song.
        it retrieves the name of the artist and image of each favorite artist.

        :param:
            time_range (str): The time range for the data retrieval ('short_term' / 'medium_term' / 'long_term').

        :return:
            stats (dict): dictionary containing two dictionaries 'songs' and 'artists'.
                'songs' is a dictionary containing up to 50 favorite songs, with their name, artists and album image.
                'artists' is a dictionary containing up to 50 favorite artists, with their name and image.
        '''
        stats, songs, artists = {}, {}, {}
        sp = spotifyapi.get_user_info()
        track_info = sp.current_user_top_tracks(limit=50, time_range=time_range)
        artist_info = sp.current_user_top_artists(limit=50, time_range=time_range)
        for i in range(min(len(track_info['items']), len(artist_info['items']))):
            songs[i] = [track_info['items'][i]['name'],
                        track_info['items'][i]['artists'][0]['name'],
                        track_info['items'][i]['album']['images']]
            artists[i] = [artist_info['items'][i]['name'],
                          artist_info['items'][i]['images']]
        stats['songs'], stats['artists'] = songs, artists
        return stats

    def get(self):
        """
        Handles the GET request for the user_page.

        This definition handles the GET requests for the user_page. It retrieves user-specific
        information, such as top_songs and top_artist,and returns a render of the
        user_dashboard.html template with these variables. If not logged in it will
        return a redirection to the login_page.
        """
        try:
            current_played = self.current_tracks()
            user_top_stats = self.user_top_stats('long_term')
            user_medium_stats = self.user_top_stats('medium_term')
            user_short_stats = self.user_top_stats('short_term')
            return render_template('user_dashboard.html',
                                    current_played=current_played,
                                    user_top_stats=user_top_stats,
                                    user_short_stats=user_short_stats,
                                    user_medium_stats=user_medium_stats,
                                    username=spotifyapi.get_user_info().me()['display_name'])
        except:
            return redirect('/login')


class GamePage(MethodView):
    """
    GamePage class is made for the games with user-data of the web application.

    It manages the functionalities of to the game feature in the
    web-application, such as game initiation, process options, and user
    interaction within the game.
    """
    def guess_song(self):
        '''
        This function creates a list with the names of up to 50 favorite songs of the user.
        this function is used as input for the method 'guess_item' in 'Game' class,
        which returns a dictionary with potential answers for a guessing game.

        :return:
            guess (dict): dictionary with 'right' and 'false' options for a game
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
        This function creates a list with the names of up to 50 favorite artists of the user.
        this function is used as input for the method 'guess_item' in 'Game' class,
        which returns a dictionary with potential answers for a guessing game.

        :return:
            guess (dict): dictionary with 'right' and 'false' options for a game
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
        This function retrieves a dictionary with up to 5 random playlists from the user,
        which are used as input for the method 'guess_playlist' in 'Game' class.
        one random playlist and playlist_id get returned from which one random song is chosen.

        :return:
            guess (dict): Dictionary with chosen track and the playlist it comes from, and the other playlist options.
        '''
        guess = {}
        sp = spotifyapi.get_user_info()
        user_playlist = sp.user_playlists(user=sp.me()['id'])
        if len(user_playlist['items']) > 5:
            offset = r.randint(0, len(user_playlist['items'])-5)
        else:
            offset = 0
        playlist_info = sp.current_user_playlists(limit=5, offset=offset)
        guess_options = Game(playlist_info).guess_playlist()
        options = guess_options[1]
        r.shuffle(options)
        random = r.randint(0, len(sp.playlist_tracks(playlist_id=guess_options[0][1])['items'])-1)
        track = sp.playlist_tracks(playlist_id=guess_options[0][1])['items'][random]['track']['name']
        guess['right'], guess['playlist'], guess['options'] = track, guess_options[0][0], options
        return guess

    def get(self):
        """
        Handles the GET request for the games_page.

        This definition is processes GET requests on the games page.
        It starts the user's game streak at 0 and generates three different guessing games:
        guess_artist, guess_song, and guess_playlist. For each game, it retrieves the data,
        and stores them in session-variables. The method then renders the 'games.html' template with
        the game-data stored in variables. When the user is not logged in, it redirects to the login_page.

        Returns:
            - A rendered template of 'games.html' with the game data stored in variables.
            - A redirection to the login page if an exception occurs.
        """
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

            return render_template('games.html', guess_artist=guess_artist,
                                   guess_playlist=guess_playlist,
                                   guess_song=guess_song,
                                   streak=session.get('streak'),
                                   username=spotifyapi.get_user_info().me()['display_name'])
        except:
            return redirect("/login")

    def post(self):
        """
        Processes POST requests on the games_page.

        Updates the game streak of the user based on their answer's correctness for the games.
        Retrieves new game-data and renders the variables in 'games.html' with the updated information.

        Returns:
            A rendered 'games.html' with new game-data, streak.
        """
        selected_option = request.form.get('answer')

        if request.form['form_type'] == 'artist':
            guess_playlist = session.get('guess_playlist')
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
            guess_playlist = session.get('guess_playlist')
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
            guess_song = session.get('guess_song')
            right = session.get('guess_playlist')['playlist']
            if selected_option == right:
                session['streak'] = session.get('streak', 0) + 1
            else:
                session['streak'] = 0
            guess_playlist = self.guess_playlist()
            session['guess_playlist'] = guess_playlist

        return render_template('games.html', option=selected_option,
                               guess_artist=guess_artist,
                               guess_song=guess_song,
                               guess_playlist=guess_playlist,
                               right=right,
                               streak=session.get('streak'),
                               username=spotifyapi.get_user_info().me()['display_name'])


def update_dataset():
    """
    Updates the dataset used by the web-application home_page.

    This function updates the underlying csv-dataset
    that the application uses with current data of the SpotifyAPI.
    """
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


spotitails.add_url_rule(rule='/login', view_func=spotifyapi.login)
spotitails.add_url_rule(rule='/redirect', view_func=spotifyapi.redirectPage)
spotitails.add_url_rule(rule='/', view_func=HomePage.as_view('home_page'))
spotitails.add_url_rule(rule='/games', view_func=GamePage.as_view('games_page'))
spotitails.add_url_rule(rule='/user', view_func=UserPage.as_view('user_page'))
spotitails.add_url_rule(rule='/get-recommendations', view_func=RecommendationPage.as_view('recommendation_page'))
spotitails.add_url_rule(rule='/logout', view_func=spotifyapi.delete_token)


if __name__ == "__main__":
    spotitails.run(debug=False)




