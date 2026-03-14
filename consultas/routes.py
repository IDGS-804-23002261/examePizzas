from flask import render_template, request, flash
from models import db, Pedido
from . import consultas
from datetime import datetime

@consultas.route('/dia', methods=['GET', 'POST'])
def por_dia():
    ventas = []
    total_dia = 0
    
    if request.method == 'POST':
        dia_buscar = request.form.get('dia', '')
        
        if dia_buscar:
            dias_semana = ['Lunes', 'Martes', 'Miércoles', 'Jueves', 'Viernes', 'Sábado', 'Domingo']
            num_dia = dias_semana.index(dia_buscar)
            
            todos_pedidos = Pedido.query.all()
            ventas = [p for p in todos_pedidos if p.fecha and p.fecha.weekday() == num_dia]
            
            if ventas:
                total_dia = sum(p.total for p in ventas)
                flash(f'Se encontraron {len(ventas)} ventas para los {dia_buscar}', 'success')
            else:
                flash(f'No hay ventas del día {dia_buscar}', 'info')
        else:
            flash('Selecciona un día', 'error')
    
    return render_template('consultas/ventas_dia.html', 
                         ventas=ventas, 
                         total_dia=total_dia)

@consultas.route('/mes', methods=['GET', 'POST'])
def por_mes():
    ventas = []
    total_mes = 0
    mes_buscado = ''
    
    if request.method == 'POST':
        mes_buscado = request.form.get('mes', '')
        
        if mes_buscado:
            meses = {
                'Enero': 1, 'Febrero': 2, 'Marzo': 3, 'Abril': 4,
                'Mayo': 5, 'Junio': 6, 'Julio': 7, 'Agosto': 8,
                'Septiembre': 9, 'Octubre': 10, 'Noviembre': 11, 'Diciembre': 12
            }
            
            num_mes = meses.get(mes_buscado)
            if num_mes:
                todos_pedidos = Pedido.query.all()
                ventas = [p for p in todos_pedidos if p.fecha and p.fecha.month == num_mes]
                
                if ventas:
                    total_mes = sum(p.total for p in ventas)
                    flash(f'Se encontraron {len(ventas)} ventas en {mes_buscado}', 'success')
                else:
                    flash(f'No hay ventas en {mes_buscado}', 'info')
            else:
                flash('Mes no válido', 'error')
        else:
            flash('Selecciona un mes', 'error')
    
    return render_template('consultas/ventas_mes.html', 
                         ventas=ventas, 
                         total_mes=total_mes,
                         mes_buscado=mes_buscado)