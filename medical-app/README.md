# MedSystem - Sistema de Gestão de Saúde

Uma aplicação web responsiva e profissional desenvolvida em Python Flask, especialmente projetada para o setor médico e de saúde.

## Características

- **Design Responsivo**: Interface adaptável para desktop, tablet e mobile
- **Interface Profissional**: Design moderno e limpo voltado para o setor médico
- **Gestão de Pacientes**: Cadastro, busca e visualização de informações de pacientes
- **Agendamento de Consultas**: Sistema completo de agendamento com calendário
- **Equipe Médica**: Gerenciamento de médicos e especialidades
- **Dashboard Intuitivo**: Visão geral com estatísticas e métricas importantes

## Tecnologias Utilizadas

- **Backend**: Python 3.x + Flask
- **Frontend**: HTML5, CSS3, JavaScript
- **Banco de Dados**: SQLAlchemy (suporte para SQLite, PostgreSQL, MySQL)
- **Icons**: Font Awesome 6
- **Fontes**: Google Fonts (Inter)

## Estrutura do Projeto

```
medical-app/
│
├── app.py                  # Aplicação Flask principal
├── requirements.txt        # Dependências Python
├── README.md              # Este arquivo
│
├── templates/             # Templates HTML
│   ├── base.html         # Template base
│   ├── index.html        # Dashboard
│   ├── pacientes.html    # Lista de pacientes
│   ├── paciente_detalhes.html  # Detalhes do paciente
│   ├── consultas.html    # Gestão de consultas
│   ├── medicos.html      # Lista de médicos
│   ├── agendar.html      # Formulário de agendamento
│   └── 404.html          # Página de erro
│
├── static/               # Arquivos estáticos
│   ├── css/
│   │   └── style.css    # Estilos personalizados
│   ├── js/
│   │   └── main.js      # JavaScript principal
│   └── images/          # Imagens (logo, etc.)
│
└── modules/             # Módulos Python (futuro)
```

## Instalação e Configuração

### Pré-requisitos

- Python 3.8 ou superior
- pip (gerenciador de pacotes Python)

### Passo a Passo

1. **Clone ou baixe o projeto**

```bash
cd medical-app
```

2. **Crie um ambiente virtual (recomendado)**

```bash
python -m venv venv

# No Windows:
venv\Scripts\activate

# No Linux/Mac:
source venv/bin/activate
```

3. **Instale as dependências**

```bash
pip install -r requirements.txt
```

4. **Configure as variáveis de ambiente (opcional)**

Crie um arquivo `.env` na raiz do projeto:

```env
SECRET_KEY=sua-chave-secreta-aqui
FLASK_ENV=development
```

5. **Execute a aplicação**

```bash
python app.py
```

6. **Acesse no navegador**

Abra seu navegador e acesse: `http://localhost:5000`

## Funcionalidades Principais

### Dashboard
- Visão geral com estatísticas
- Próximas consultas agendadas
- Ações rápidas

### Gestão de Pacientes
- Lista de pacientes cadastrados
- Busca em tempo real
- Visualização detalhada de informações
- Histórico de consultas

### Agendamento
- Formulário completo de agendamento
- Seleção de médico e especialidade
- Escolha de data e horário
- Visualização de horários disponíveis

### Equipe Médica
- Lista de médicos
- Especialidades disponíveis
- Informações de contato

## Personalização

### Cores

As cores principais podem ser alteradas no arquivo `static/css/style.css`:

```css
:root {
    --primary-color: #0066cc;      /* Azul principal */
    --secondary-color: #00a86b;    /* Verde secundário */
    --success-color: #28a745;      /* Verde de sucesso */
    --danger-color: #dc3545;       /* Vermelho de perigo */
}
```

### Logo e Branding

Para adicionar seu próprio logo:

1. Coloque a imagem em `static/images/logo.png`
2. Edite o arquivo `templates/base.html` e substitua o ícone do Font Awesome por:

```html
<img src="{{ url_for('static', filename='images/logo.png') }}" alt="Logo">
```

## Funcionalidades Futuras

- [ ] Autenticação e autorização de usuários
- [ ] Integração com banco de dados real
- [ ] Sistema de prontuário eletrônico
- [ ] Geração de relatórios em PDF
- [ ] Sistema de notificações por email/SMS
- [ ] Integração com calendário (Google Calendar, Outlook)
- [ ] Dashboard com gráficos e estatísticas avançadas
- [ ] Sistema de pagamentos
- [ ] Histórico médico detalhado
- [ ] Prescrições eletrônicas

## API Endpoints

### Consultas
- `GET /` - Dashboard
- `GET /pacientes` - Lista de pacientes
- `GET /paciente/<id>` - Detalhes do paciente
- `GET /consultas` - Lista de consultas
- `GET /medicos` - Lista de médicos
- `GET /agendar` - Formulário de agendamento

### API REST
- `POST /api/agendar` - Criar nova consulta
- `GET /api/buscar-pacientes?q=termo` - Buscar pacientes

## Segurança

Para uso em produção, certifique-se de:

- Alterar a `SECRET_KEY` no arquivo `.env`
- Desabilitar o modo debug (`debug=False`)
- Usar HTTPS
- Implementar autenticação e autorização
- Validar e sanitizar todas as entradas de usuário
- Implementar proteção CSRF
- Configurar CORS apropriadamente

## Deployment

### Usando Gunicorn

```bash
gunicorn -w 4 -b 0.0.0.0:8000 app:app
```

### Usando Docker (exemplo)

```dockerfile
FROM python:3.9-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .

CMD ["gunicorn", "-w", "4", "-b", "0.0.0.0:8000", "app:app"]
```

## Contribuição

Contribuições são bem-vindas! Para contribuir:

1. Faça um fork do projeto
2. Crie uma branch para sua feature (`git checkout -b feature/MinhaFeature`)
3. Commit suas mudanças (`git commit -m 'Adiciona MinhaFeature'`)
4. Push para a branch (`git push origin feature/MinhaFeature`)
5. Abra um Pull Request

## Licença

Este projeto está sob a licença MIT. Veja o arquivo LICENSE para mais detalhes.

## Suporte

Para suporte, entre em contato através de:
- Email: contato@medsystem.com
- Telefone: (11) 3456-7890

## Autores

Desenvolvido com dedicação para modernizar a gestão de saúde.

---

**MedSystem** - Transformando a gestão de saúde através da tecnologia
