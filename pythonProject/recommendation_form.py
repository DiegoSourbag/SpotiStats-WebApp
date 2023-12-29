from wtforms import Form, StringField, SubmitField


class RecommendForm(Form):
    '''
    A form class for obtaining music recommendations based on user input using WTForms.

    Attributes:
        artist (StringField): Field to input the name of an artist.
        track (StringField): Field to input the name of a song (optional).
        button (SubmitField): Button to submit the form and get recommendations.
    '''

    def __init__(self):
        '''
        Activates the RecommendForm with StringField and SubmitField from WTForms.

        The form includes fields for the user to enter an artist name they like and
        optionally, a song title they like. It also includes a submit button.
        '''
        self.artist = StringField(label='Artist you like: ', default="")
        self.track = StringField(label='Song you like (optional): ', default="")
        self.button = SubmitField("Get Recommendation")
