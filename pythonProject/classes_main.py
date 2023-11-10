from test_classes import WebApp
import spotipy

spotistats = WebApp(token_info='token_info', client_id="0a42b7551e884023ba2c5a87046349cd",
        client_secret="a4df7ba3401246e0bb1a5cb991ba38f4",
        redirect_uri="http://localhost:5000/redirect",
        import_name= __name__,
        scope = " ".join([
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

spotistats.secret_key = "ONcs92894fhno"
spotistats.config['SESSION_COOKIE_NAME'] = 'SpotistatsCookie'

spotistats.add_url_rule('/', view_func=spotistats.login)   
spotistats.add_url_rule('/redirect', view_func=spotistats.redirectPage)

@spotistats.route("/gettracks")
def gettracks():
    sp = spotistats.get_info()
    saved_track_data = sp.current_user_saved_tracks(limit=10)
    return saved_track_data

if __name__ == "__main__":
    spotistats.run(debug=True)

