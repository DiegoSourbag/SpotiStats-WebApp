from api_data import WebApp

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

@spotistats.route('/')
def login():
    return spotistats.login()

@spotistats.route('/redirect')
def redirect():
    return spotistats.redirectPage('get_info')



@spotistats.route('/getTracks')
def get_info():
    return spotistats.get_info('getTracks')


if __name__ == "__main__":
    spotistats.run(debug=True)

