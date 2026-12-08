from flask_wtf import FlaskForm
from flask_wtf.file import FileField, FileAllowed
from wtforms import StringField, PasswordField, SelectField, SubmitField
from wtforms.validators import InputRequired, Email, Length


class RegisterForm(FlaskForm):
    email = StringField(
        'Email',
        description="Your school email address",
        validators=[InputRequired(), Email(), Length(max=50)]
    )
    password = PasswordField(
        'Password',
        validators=[InputRequired(), Length(min=4)]
    )
    role = SelectField(
        'Account Role',
        choices=[('viewer', 'Viewer (Read-Only)'), ('admin', 'Admin (Add & Delete Students)')],
        validators=[InputRequired()]
    )
    submit = SubmitField('Register')


class LoginForm(FlaskForm):
    email = StringField(
        'Email',
        validators=[InputRequired(), Email()]
    )
    password = PasswordField(
        'Password',
        validators=[InputRequired()]
    )
    submit = SubmitField('Login')


class ProfileForm(FlaskForm):
    display_name = StringField(
        'Display Name',
        validators=[InputRequired(), Length(min=2, max=120)]
    )
    profile_image = FileField(
        'Profile Picture (.jpg, .jpeg, .png)',
        validators=[FileAllowed(['jpg', 'jpeg', 'png'], 'Only JPG, JPEG, and PNG images are allowed.')]
    )
    submit = SubmitField('Save Profile')