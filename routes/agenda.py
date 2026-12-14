from flask import Blueprint,render_template,request,session

agenda_bp = Blueprint('agenda', __name__ , template_folder='templates')

@agenda_bp.route('/exibir', methods=['GET','POST'])
def exibir():
    if request.method == 'POST':
        nome = request.form.get('nome')
        session['nome'] = nome
    with open('agenda.csv','r', encoding='utf-8') as arquivo:
        agenda=[]
        linhas = arquivo.readlines()
        for linha in linhas:
            evento,data = linha.strip().split(',')
            unidade = {'evento':evento,'data':data}
            agenda.append(unidade)
    return render_template('exibir.html',nome=session['nome'],agenda=agenda)