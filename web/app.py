import os
from functools import wraps

from dotenv import load_dotenv
from flask import Flask, redirect, render_template, request, session, flash, url_for
from supabase import create_client

load_dotenv()

app = Flask(__name__)
app.secret_key = os.urandom(24)

SUPABASE_URL = os.getenv('SUPABASE_URL', 'https://tmxclfhepmskivisioog.supabase.co')
SUPABASE_KEY = os.getenv('SUPABASE_KEY', '')
SUPABASE_SERVICE_KEY = os.getenv('SUPABASE_SERVICE_KEY', '')

supabase = create_client(SUPABASE_URL, SUPABASE_KEY)
supabase_admin = create_client(SUPABASE_URL, SUPABASE_SERVICE_KEY)


def login_necessario(f):
    @wraps(f)
    def decorada(*args, **kwargs):
        if 'usuario_id' not in session:
            flash('Faca login primeiro.', 'error')
            return redirect(url_for('pagina_login'))
        return f(*args, **kwargs)
    return decorada


def admin_necessario(f):
    @wraps(f)
    def decorada(*args, **kwargs):
        if not session.get('eh_admin'):
            flash('Acesso restrito a administradores.', 'error')
            return redirect(url_for('pagina_login'))
        return f(*args, **kwargs)
    return decorada


def buscar_funcao_usuario(usuario_id):
    resposta = supabase_admin.table('profiles').select('role').eq('id', usuario_id).execute()
    if resposta.data:
        return resposta.data[0].get('role')
    return 'cliente'


@app.route('/')
def pagina_login():
    if 'usuario_id' in session:
        if session.get('eh_admin'):
            return redirect(url_for('admin_painel'))
        return redirect(url_for('cliente_loja'))
    return render_template('login.html')


@app.route('/login', methods=['POST'])
def login():
    email = request.form.get('email', '').strip()
    senha = request.form.get('senha', '')

    try:
        resposta = supabase.auth.sign_in_with_password({'email': email, 'password': senha})
        usuario = resposta.user
        funcao = buscar_funcao_usuario(usuario.id)
        session['usuario_id'] = usuario.id
        session['email_usuario'] = usuario.email
        session['eh_admin'] = (funcao == 'admin')
        flash('Login realizado com sucesso.', 'success')
        if funcao == 'admin':
            return redirect(url_for('admin_painel'))
        return redirect(url_for('cliente_loja'))
    except Exception:
        flash('E-mail ou senha incorretos.', 'error')
        return redirect(url_for('pagina_login'))


@app.route('/logout')
def logout():
    session.clear()
    flash('Voce saiu do sistema.', 'success')
    return redirect(url_for('pagina_login'))


@app.route('/cadastro', methods=['GET', 'POST'])
def cadastro():
    if request.method == 'POST':
        nome = request.form.get('nome', '').strip()
        email = request.form.get('email', '').strip()
        senha = request.form.get('senha', '')

        if not nome or not email or not senha:
            flash('Preencha todos os campos.', 'error')
            return redirect(url_for('cadastro'))

        if len(senha) < 6:
            flash('Senha deve ter pelo menos 6 caracteres.', 'error')
            return redirect(url_for('cadastro'))

        try:
            resposta = supabase_admin.auth.admin.create_user({
                'email': email,
                'password': senha,
                'email_confirm': True,
            })
            usuario = resposta.user

            supabase_admin.table('profiles').upsert({
                'id': usuario.id,
                'email': email,
                'nome': nome,
                'role': 'cliente',
            }).execute()

            session['usuario_id'] = usuario.id
            session['email_usuario'] = email
            session['eh_admin'] = False
            flash('Conta criada com sucesso!', 'success')
            return redirect(url_for('cliente_loja'))
        except Exception as e:
            flash(f'Erro ao criar conta: {str(e)}', 'error')
            return redirect(url_for('cadastro'))

    return render_template('cadastro.html')


@app.route('/admin')
@login_necessario
@admin_necessario
def admin_painel():
    vendedores = supabase_admin.table('vendedores').select('*', count='exact').execute()
    produtos = supabase_admin.table('produtos').select('*', count='exact').execute()
    pedidos = supabase_admin.table('pedidos').select('*', count='exact').order('created_at', desc=True).limit(10).execute()
    avaliacoes = supabase_admin.table('avaliacoes').select('*', count='exact').execute()

    estatisticas = {
        'vendedores': vendedores.count or 0,
        'produtos': produtos.count or 0,
        'pedidos': pedidos.count or 0,
        'avaliacoes': avaliacoes.count or 0,
    }

    return render_template('admin/painel.html', estatisticas=estatisticas, pedidos=pedidos.data or [])


@app.route('/admin/vendedores', methods=['GET', 'POST'])
@login_necessario
@admin_necessario
def admin_vendedores():
    if request.method == 'POST':
        nome = request.form.get('nome', '').strip()
        email = request.form.get('email', '').strip()
        if nome and email:
            supabase_admin.table('vendedores').insert({'nome': nome, 'email': email}).execute()
            flash('Vendedor cadastrado com sucesso.', 'success')
        else:
            flash('Preencha todos os campos.', 'error')
        return redirect(url_for('admin_vendedores'))

    vendedores = supabase_admin.table('vendedores').select('*').order('created_at', desc=True).execute()
    return render_template('admin/vendedores.html', vendedores=vendedores.data or [])


@app.route('/admin/vendedores/<id>/remover', methods=['POST'])
@login_necessario
@admin_necessario
def admin_remover_vendedor(id):
    supabase_admin.table('vendedores').delete().eq('id', id).execute()
    flash('Vendedor removido.', 'success')
    return redirect(url_for('admin_vendedores'))


@app.route('/admin/produtos', methods=['GET', 'POST'])
@login_necessario
@admin_necessario
def admin_produtos():
    if request.method == 'POST':
        nome = request.form.get('nome', '').strip()
        preco = request.form.get('preco', type=float)
        vendedor_id = request.form.get('vendedor_id', '').strip()
        if nome and preco and vendedor_id:
            supabase_admin.table('produtos').insert({
                'nome': nome,
                'preco': preco,
                'vendedor_id': vendedor_id,
            }).execute()
            flash('Produto cadastrado com sucesso.', 'success')
        else:
            flash('Preencha todos os campos.', 'error')
        return redirect(url_for('admin_produtos'))

    produtos_brutos = supabase_admin.table('produtos').select('*').order('created_at', desc=True).execute()
    vendedores = supabase_admin.table('vendedores').select('*').order('nome').execute()

    produtos = []
    for p in (produtos_brutos.data or []):
        v = next((v for v in (vendedores.data or []) if v['id'] == p.get('vendedor_id')), None)
        produtos.append({**p, 'vendedor_nome': v['nome'] if v else '---'})

    return render_template('admin/produtos.html', produtos=produtos, vendedores=vendedores.data or [])


@app.route('/admin/produtos/<id>/remover', methods=['POST'])
@login_necessario
@admin_necessario
def admin_remover_produto(id):
    supabase_admin.table('produtos').delete().eq('id', id).execute()
    flash('Produto removido.', 'success')
    return redirect(url_for('admin_produtos'))


@app.route('/admin/clientes')
@login_necessario
@admin_necessario
def admin_clientes():
    clientes = supabase_admin.table('profiles').select('id, email, nome, role, created_at').order('created_at', desc=True).execute()
    return render_template('admin/clientes.html', clientes=clientes.data or [])


@app.route('/admin/avaliacoes')
@login_necessario
@admin_necessario
def admin_avaliacoes():
    avaliacoes = supabase_admin.table('avaliacoes').select('*').order('created_at', desc=True).execute()
    produtos = supabase_admin.table('produtos').select('id, nome').execute()

    produto_map = {p['id']: p['nome'] for p in (produtos.data or [])}

    for a in (avaliacoes.data or []):
        a['produto_nome'] = produto_map.get(a.get('produto_id'), '---')

    return render_template('admin/avaliacoes.html', avaliacoes=avaliacoes.data or [])


@app.route('/loja')
@login_necessario
def cliente_loja():
    if session.get('eh_admin'):
        return redirect(url_for('admin_painel'))

    produtos_brutos = supabase_admin.table('produtos').select('*').order('created_at', desc=True).execute()
    vendedores = supabase_admin.table('vendedores').select('*').execute()

    produtos = []
    for p in (produtos_brutos.data or []):
        v = next((v for v in (vendedores.data or []) if v['id'] == p.get('vendedor_id')), None)
        produtos.append({**p, 'vendedor_nome': v['nome'] if v else '---'})

    return render_template('cliente/loja.html', produtos=produtos)


@app.route('/pedido/novo/<produto_id>', methods=['GET', 'POST'])
@login_necessario
def cliente_novo_pedido(produto_id):
    if session.get('eh_admin'):
        return redirect(url_for('admin_painel'))

    resposta = supabase_admin.table('produtos').select('*, vendedores!inner(*)').eq('id', produto_id).execute()
    if not resposta.data:
        flash('Produto nao encontrado.', 'error')
        return redirect(url_for('cliente_loja'))

    produto = resposta.data[0]

    if request.method == 'POST':
        quantidade = request.form.get('quantidade', type=int)
        metodo = request.form.get('metodo', '').strip()

        if not quantidade or quantidade < 1 or not metodo:
            flash('Preencha todos os campos.', 'error')
            return redirect(url_for('cliente_novo_pedido', produto_id=produto_id))

        info_usuario = supabase_admin.auth.admin.get_user_by_id(session['usuario_id'])
        email_usuario = info_usuario.user.email if hasattr(info_usuario, 'user') else session.get('email_usuario', '')

        total = produto['preco'] * quantidade

        resposta_pedido = supabase_admin.table('pedidos').insert({
            'comprador_nome': session.get('email_usuario', 'Cliente').split('@')[0],
            'comprador_email': email_usuario,
            'comprador_user_id': session['usuario_id'],
            'total': total,
            'status': 'pago',
            'metodo_pagamento': metodo,
        }).execute()

        pedido_id = resposta_pedido.data[0]['id']

        supabase_admin.table('itens_pedido').insert({
            'pedido_id': pedido_id,
            'produto_id': produto_id,
            'quantidade': quantidade,
            'subtotal': total,
        }).execute()

        flash(f'Pedido realizado com sucesso! Pagamento via {metodo} aprovado.', 'success')
        return redirect(url_for('cliente_meus_pedidos'))

    return render_template('cliente/pedido.html', produto=produto)


@app.route('/meus-pedidos')
@login_necessario
def cliente_meus_pedidos():
    if session.get('eh_admin'):
        return redirect(url_for('admin_painel'))

    pedidos = supabase_admin.table('pedidos').select('*').eq('comprador_user_id', session['usuario_id']).order('created_at', desc=True).execute()

    for p in (pedidos.data or []):
        p['avaliado'] = False

    return render_template('cliente/historico.html', pedidos=pedidos.data or [])


@app.route('/pedido/<pedido_id>/avaliar', methods=['GET', 'POST'])
@login_necessario
def cliente_avaliar(pedido_id):
    if session.get('eh_admin'):
        return redirect(url_for('admin_painel'))

    resposta_pedido = supabase_admin.table('pedidos').select('*').eq('id', pedido_id).eq('comprador_user_id', session['usuario_id']).execute()
    if not resposta_pedido.data:
        flash('Pedido nao encontrado.', 'error')
        return redirect(url_for('cliente_meus_pedidos'))

    pedido = resposta_pedido.data[0]
    if pedido['status'] != 'pago':
        flash('So e possivel avaliar pedidos pagos.', 'error')
        return redirect(url_for('cliente_meus_pedidos'))

    if request.method == 'POST':
        nota = request.form.get('nota', type=int)
        comentario = request.form.get('comentario', '').strip()

        if not nota or nota < 1 or nota > 5 or not comentario:
            flash('Nota deve ser entre 1 e 5 e comentario nao pode ser vazio.', 'error')
            return redirect(url_for('cliente_avaliar', pedido_id=pedido_id))

        itens = supabase_admin.table('itens_pedido').select('produto_id').eq('pedido_id', pedido_id).execute()
        for item in (itens.data or []):
            supabase_admin.table('avaliacoes').insert({
                'produto_id': item['produto_id'],
                'comprador_nome': pedido['comprador_nome'],
                'nota': nota,
                'comentario': comentario,
            }).execute()

        flash('Avaliacao registrada com sucesso!', 'success')
        return redirect(url_for('cliente_meus_pedidos'))

    return render_template('cliente/avaliar.html', pedido=pedido)


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
