from wtforms import Form, StringField, SubmitField

class RecommendForm(Form):
    artist = StringField(label='Artist you like: ', default="")
    track = StringField(label='Song you like (optional): ', default="")
    button = SubmitField("Get Recommendation")
