from flask_wtf import FlaskForm
from wtforms import StringField, IntegerField, RadioField, SelectMultipleField, widgets
from wtforms import validators

class ClienteForm(FlaskForm):
    nombre = StringField("NOMBRE", [
        validators.DataRequired(message="El nombre es obligatorio")
    ])
    direccion = StringField("DIRECCIÓN", [
        validators.DataRequired(message="La dirección es obligatoria")
    ])
    telefono = StringField("TELÉFONO", [
        validators.DataRequired(message="El teléfono es obligatorio")
    ])

class PizzaForm(FlaskForm):
    tamaño = RadioField("TAMAÑO PIZZA", choices=[
        ('chica', 'Chica $40'),
        ('mediana', 'Mediana $80'),
        ('grande', 'Grande $120')
    ], validators=[validators.DataRequired(message="Selecciona un tamaño")])
    
    ingredientes = SelectMultipleField(
        "INGREDIENTES",
        choices=[
            ('jamon', 'Jamón $10'),
            ('pina', 'Piña $10'),
            ('champinones', 'Champiñones $10')
        ],
        option_widget=widgets.CheckboxInput(),
        widget=widgets.ListWidget(prefix_label=False),
        validators=[validators.DataRequired(message="Selecciona al menos un ingrediente")]
    )
    
    cantidad = IntegerField("CANTIDAD", [
        validators.DataRequired(message="Indica la cantidad"),
        validators.NumberRange(min=1, message="Mínimo 1 pizza")
    ])