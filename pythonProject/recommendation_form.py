import wtforms.validators
from wtforms import Form, StringField, SubmitField

class RecommendForm(Form):
    '''
    A form class for obtaining music recommendations based on user input using WTForms.

    Attributes:
        artist (StringField): Field to input the name of an artist.
        track (StringField): Field to input the name of a song (optional).
        button (SubmitField): Button to submit the form and get recommendations.
    '''
    artist = StringField(label='Artist you like: ', default="",
                              validators=[wtforms.validators.DataRequired()])
    track = StringField(label='Song you like (optional): ', default="")
    button = SubmitField("Get Recommendation")


