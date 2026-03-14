from flask import render_template, request, redirect, url_for, session, flash
from models import db, Cliente, Pizza, Pedido, DetallePedido
from forms import ClienteForm, PizzaForm
from . import pedidos
from datetime import datetime

@pedidos.route('/', methods=['GET', 'POST'])
def nuevo():

    cliente_form = ClienteForm(request.form)
    pizza_form = PizzaForm(request.form)

    if 'carrito' not in session:
        session['carrito'] = []

    if 'cliente_temp' not in session:
        session['cliente_temp'] = {}

    if request.method == 'POST':

    

        if 'agregar' in request.form:

            nombre = request.form.get('nombre', '').strip()
            direccion = request.form.get('direccion', '').strip()
            telefono = request.form.get('telefono', '').strip()

            if nombre and direccion and telefono:
                session['cliente_temp'] = {
                    'nombre': nombre,
                    'direccion': direccion,
                    'telefono': telefono
                }
                session.modified = True

            if cliente_form.validate() and pizza_form.validate():

                if pizza_form.tamaño.data == 'chica':
                    precio_tam = 40
                elif pizza_form.tamaño.data == 'mediana':
                    precio_tam = 80
                else:
                    precio_tam = 120

                precio_ing = len(pizza_form.ingredientes.data) * 10

                subtotal = (precio_tam + precio_ing) * int(pizza_form.cantidad.data)

                ingredientes_text = ', '.join(pizza_form.ingredientes.data)

                tamaño_text = (
                    'Chica $40'
                    if pizza_form.tamaño.data == 'chica'
                    else 'Mediana $80'
                    if pizza_form.tamaño.data == 'mediana'
                    else 'Grande $120'
                )

                item = {
                    'tamaño': pizza_form.tamaño.data,
                    'tamaño_text': tamaño_text,
                    'ingredientes': ingredientes_text,
                    'cantidad': pizza_form.cantidad.data,
                    'subtotal': subtotal
                }

                session['carrito'].append(item)
                session.modified = True

                flash(f'Pizza agregada - Subtotal: ${subtotal}', 'success')

                return redirect(url_for('pedidos.nuevo'))

            else:

                flash('Error al agregar pizza. Verifica los campos.', 'error')

    

        elif 'quitar' in request.form:

            idx = int(request.form.get('idx', -1))

            if 0 <= idx < len(session['carrito']):
                session['carrito'].pop(idx)
                session.modified = True
                flash('Pizza eliminada del pedido', 'info')

            return redirect(url_for('pedidos.nuevo'))

      

        elif 'terminar' in request.form:

            if not session['carrito']:
                flash('El carrito está vacío', 'warning')
                return redirect(url_for('pedidos.nuevo'))

            cliente_temp = session.get('cliente_temp', {})

            nombre = cliente_temp.get('nombre', '')
            direccion = cliente_temp.get('direccion', '')
            telefono = cliente_temp.get('telefono', '')

            if not nombre or not direccion or not telefono:
                flash('Primero debes agregar una pizza con los datos del cliente', 'error')
                return redirect(url_for('pedidos.nuevo'))

            try:

                cliente = Cliente(
                    nombre=nombre,
                    direccion=direccion,
                    telefono=telefono
                )

                db.session.add(cliente)
                db.session.flush()

                total = sum(float(item['subtotal']) for item in session['carrito'])

                pedido = Pedido(
                    id_cliente=cliente.id_cliente,
                    fecha=datetime.now().date(),
                    total=total
                )

                db.session.add(pedido)
                db.session.flush()

                for item in session['carrito']:

                    pizza = Pizza.query.filter_by(
                        tamaño=item['tamaño'],
                        ingredientes=item['ingredientes']
                    ).first()

                    if not pizza:

                        if item['tamaño'] == 'chica':
                            precio_base = 40
                        elif item['tamaño'] == 'mediana':
                            precio_base = 80
                        else:
                            precio_base = 120

                        pizza = Pizza(
                            tamaño=item['tamaño'],
                            ingredientes=item['ingredientes'],
                            precio=precio_base
                        )

                        db.session.add(pizza)
                        db.session.flush()

                    detalle = DetallePedido(
                        id_pedido=pedido.id_pedido,
                        id_pizza=pizza.id_pizza,
                        cantidad=item['cantidad'],
                        subtotal=item['subtotal']
                    )

                    db.session.add(detalle)

                db.session.commit()

                session['carrito'] = []
                session['cliente_temp'] = {}
                session.modified = True

                flash(f'¡Pedido completado! Total a pagar: ${total}', 'success')

            except Exception as e:

                db.session.rollback()
                flash(f'Error al guardar el pedido: {str(e)}', 'error')

            return redirect(url_for('pedidos.nuevo'))

    hoy = datetime.now().date()

    ventas_dia = Pedido.query.filter_by(fecha=hoy).all()

    total_ventas_dia = sum(v.total for v in ventas_dia)

    return render_template(
        'pedidos/nuevo.html',
        cliente_form=cliente_form,
        pizza_form=pizza_form,
        carrito=session['carrito'],
        total_ventas_dia=total_ventas_dia,
        ventas_dia=ventas_dia
    )