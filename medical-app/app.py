"""
Aplicação Web Médica - Sistema de Gestão de Saúde
Aplicação Flask responsiva com design profissional para o setor médico
"""

from flask import Flask, render_template, request, jsonify, redirect, url_for, flash
from datetime import datetime
import os

app = Flask(__name__)
app.secret_key = os.environ.get('SECRET_KEY', 'dev-secret-key-change-in-production')

# Dados de exemplo (em produção, usar banco de dados)
pacientes = [
    {
        'id': 1,
        'nome': 'João Silva',
        'idade': 45,
        'telefone': '(11) 98765-4321',
        'email': 'joao.silva@email.com',
        'ultima_consulta': '2024-01-15',
        'proximo_agendamento': '2024-02-20'
    },
    {
        'id': 2,
        'nome': 'Maria Santos',
        'idade': 32,
        'telefone': '(11) 97654-3210',
        'email': 'maria.santos@email.com',
        'ultima_consulta': '2024-01-10',
        'proximo_agendamento': '2024-02-15'
    },
    {
        'id': 3,
        'nome': 'Carlos Oliveira',
        'idade': 58,
        'telefone': '(11) 96543-2109',
        'email': 'carlos.oliveira@email.com',
        'ultima_consulta': '2024-01-08',
        'proximo_agendamento': '2024-02-25'
    }
]

consultas = [
    {
        'id': 1,
        'paciente': 'João Silva',
        'data': '2024-02-20',
        'hora': '09:00',
        'tipo': 'Consulta de Rotina',
        'medico': 'Dr. Pedro Almeida',
        'status': 'Agendada'
    },
    {
        'id': 2,
        'paciente': 'Maria Santos',
        'data': '2024-02-15',
        'hora': '14:30',
        'tipo': 'Retorno',
        'medico': 'Dra. Ana Costa',
        'status': 'Confirmada'
    },
    {
        'id': 3,
        'paciente': 'Carlos Oliveira',
        'data': '2024-02-25',
        'hora': '11:00',
        'tipo': 'Exame',
        'medico': 'Dr. Ricardo Lima',
        'status': 'Agendada'
    }
]

medicos = [
    {
        'id': 1,
        'nome': 'Dr. Pedro Almeida',
        'especialidade': 'Cardiologia',
        'crm': 'CRM/SP 123456',
        'telefone': '(11) 3456-7890',
        'email': 'pedro.almeida@clinica.com'
    },
    {
        'id': 2,
        'nome': 'Dra. Ana Costa',
        'especialidade': 'Clínico Geral',
        'crm': 'CRM/SP 234567',
        'telefone': '(11) 3456-7891',
        'email': 'ana.costa@clinica.com'
    },
    {
        'id': 3,
        'nome': 'Dr. Ricardo Lima',
        'especialidade': 'Ortopedia',
        'crm': 'CRM/SP 345678',
        'telefone': '(11) 3456-7892',
        'email': 'ricardo.lima@clinica.com'
    }
]


@app.route('/')
def index():
    """Página inicial com dashboard"""
    stats = {
        'total_pacientes': len(pacientes),
        'consultas_hoje': 5,
        'consultas_semana': 23,
        'medicos_disponiveis': len(medicos)
    }
    return render_template('index.html', stats=stats, consultas_proximas=consultas[:3])


@app.route('/pacientes')
def lista_pacientes():
    """Lista todos os pacientes"""
    return render_template('pacientes.html', pacientes=pacientes)


@app.route('/paciente/<int:paciente_id>')
def detalhes_paciente(paciente_id):
    """Detalhes de um paciente específico"""
    paciente = next((p for p in pacientes if p['id'] == paciente_id), None)
    if paciente:
        return render_template('paciente_detalhes.html', paciente=paciente)
    return redirect(url_for('lista_pacientes'))


@app.route('/consultas')
def lista_consultas():
    """Lista todas as consultas"""
    return render_template('consultas.html', consultas=consultas)


@app.route('/medicos')
def lista_medicos():
    """Lista todos os médicos"""
    return render_template('medicos.html', medicos=medicos)


@app.route('/agendar')
def agendar_consulta():
    """Formulário para agendar nova consulta"""
    return render_template('agendar.html', pacientes=pacientes, medicos=medicos)


@app.route('/api/agendar', methods=['POST'])
def api_agendar_consulta():
    """API para processar agendamento de consulta"""
    data = request.get_json()

    nova_consulta = {
        'id': len(consultas) + 1,
        'paciente': data.get('paciente'),
        'data': data.get('data'),
        'hora': data.get('hora'),
        'tipo': data.get('tipo'),
        'medico': data.get('medico'),
        'status': 'Agendada'
    }

    consultas.append(nova_consulta)

    return jsonify({
        'success': True,
        'message': 'Consulta agendada com sucesso!',
        'consulta': nova_consulta
    })


@app.route('/api/buscar-pacientes')
def api_buscar_pacientes():
    """API para buscar pacientes"""
    termo = request.args.get('q', '').lower()

    if not termo:
        return jsonify(pacientes)

    resultados = [
        p for p in pacientes
        if termo in p['nome'].lower() or termo in p['email'].lower()
    ]

    return jsonify(resultados)


@app.errorhandler(404)
def pagina_nao_encontrada(e):
    """Página de erro 404"""
    return render_template('404.html'), 404


@app.context_processor
def utility_processor():
    """Funções auxiliares disponíveis nos templates"""
    def format_date(date_string):
        try:
            date_obj = datetime.strptime(date_string, '%Y-%m-%d')
            return date_obj.strftime('%d/%m/%Y')
        except:
            return date_string

    return dict(format_date=format_date)


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
