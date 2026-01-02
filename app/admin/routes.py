from flask import render_template, request, redirect, url_for, session, flash
from . import admin_bp
from data import posts

USUARIO_ADMIN= 'admin'
SENHA_ADMIN='123'


#Login
@admin_bp.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        usuario = request.form.get('usuario')
        senha = request.form.get('senha')

        if usuario== USUARIO_ADMIN and senha == SENHA_ADMIN:
            session['usuario_logado'] = usuario
            flash('Login realizado com sucesso!', 'success')
            return redirect(url_for('admin.dashboard'))
        else:
            flash('Usuário ou senha incorretos.', 'error')
        
    return render_template('admin/login.html')


#Logout
@admin_bp.route('/logout')
def logout():
    session.pop('usuario_logado', None)
    flash('Logout realizado com sucesso!', 'success')
    return redirect(url_for('blog.index'))


#Lista de posts
@admin_bp.route('/dashboard')
def dashboard():
     if 'usuario_logado' not in session:
        flash('Você precisa estar logado.', 'error')
        return redirect(url_for('admin.login'))
     
     return render_template('admin/dashboard.html', posts=posts)
     

#Criar post
@admin_bp.route('/novo', methods=['GET', 'POST'])
def novo_post():
     if 'usuario_logado' not in session:
         flash('Você precisa estar logado.', 'error')
         return redirect(url_for('admin.login'))

     if request.method == 'POST':
         novo_id= max([p['id'] for p in posts], default=0)+1
    
         novo = {
            'id': novo_id,
            'titulo': request.form.get('titulo'),
            'conteudo': request.form.get('conteudo'),
            'autor': session['usuario-logado']
        }
     
         posts.append(novo)
         flash('Psotagem criada com sucesso!', 'success')
         return redirect(url_for('admin.dashboard'))

     return render_template('admin/new_post.html')

@admin_bp.route('/editar/<int:post_id>', methods=['GET', 'POST'])
def editar_post(post_id):
    if 'usuario_logado' not in session:
        flash('Você precisa estar logado!', 'error')
        return redirect(url_for('admin.login'))
    
    post = next((p for p in posts if p['id'] == post_id), None)

    if not post:
        flash('Postagem não encontrada!', 'error')
        return redirect(url_for('admin.dashboard'))
    
    if request.method == 'POST':
        post['titulo'] = request.form.get('titulo')
        post['conteudo'] = request.form.get('titulo')
        flash('Post atualizado!', 'success')
        return redirect(url_for('admin.dashboard'))
    
    return render_template('admin/edit_post.html', post=post)

@admin_bp.route('/deletar/<int:post_id>')
def deletar_post(post_id):
    if 'usuario_logado' not in session:
        flash('Você precisa estar logado!', 'error')
        return redirect(url_for('admin.login'))
    
    global posts
    posts= [p for p in posts if p['id'] != post_id]

    flash('Postagem apagada.', 'success')
    return redirect(url_for('admin.dashboard'))