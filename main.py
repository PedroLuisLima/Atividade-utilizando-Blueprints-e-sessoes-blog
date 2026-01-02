from flask import Flask

app = Flask(__name__)

app.secret_key = 'chave-secreta-super-segura-123'

from app.blog import blog_bp
from app.admin import admin_bp

app.register_blueprint(blog_bp)
app.register_blueprint(admin_bp, url_prefix='/admin')

if __name__ == '__main__':
    app.run(debug=True)