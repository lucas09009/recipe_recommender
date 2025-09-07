from wtforms import StringField, PasswordField, SubmitField, DateField,FloatField, TextAreaField, FileField, IntegerField,SelectField
from wtforms.validators import DataRequired, Optional
from flask_wtf import FlaskForm



class RecipeForm(FlaskForm):
    title = StringField('Title', validators=[DataRequired()])
    description = TextAreaField('Description', validators=[DataRequired()])
    ingredients = TextAreaField('Ingredients', validators=[DataRequired()])
    instructions = TextAreaField('Instructions', validators=[DataRequired()])
    prep_time = IntegerField('Preparation Time (minutes)', validators=[DataRequired()])
    cook_time = IntegerField('Cooking Time (minutes)', validators=[DataRequired()])
    servings = IntegerField('Servings', validators=[DataRequired()])
    category = SelectField('Category', choices=[
        ('breakfast', 'Breakfast'),
        ('lunch', 'Lunch'),
        ('dinner', 'Dinner'),
        ('dessert', 'Dessert'),
        ('snack', 'Snack')
    ], validators=[DataRequired()])
    image = FileField('Recipe Image', validators=[Optional()])
    submit = SubmitField('Submit')