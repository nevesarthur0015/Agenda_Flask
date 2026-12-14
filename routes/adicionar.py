from flask import Blueprint,render_template,request,redirect,url_for

adicionar_bp = Blueprint('adicionar',__name__, template_folder='templates')

@adicionar_bp.route('/adicionar', methods=['GET','POST'])
def adicionar_evento():
    return render_template('adicionar.html')

@adicionar_bp.route('/salvar',methods=['POST','GET'])
def evento_adicionado():
    evento = request.form.get('evento')
    data = request.form.get('data')
    with open('agenda.csv','a', encoding='utf-8') as arquivo:
        arquivo.write(f'{evento},{data}\n')
    return redirect(url_for('agenda.exibir'))