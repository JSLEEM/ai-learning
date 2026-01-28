import os
import secrets
from flask import Flask, render_template, request, redirect, url_for, flash, session
from models import db, Post

app = Flask(__name__)
app.config['SECRET_KEY'] = secrets.token_hex(16)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///blog.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# 관리자 비밀번호 (실제 운영 환경에서는 환경변수 사용 권장)
ADMIN_PASSWORD = 'admin123'

db.init_app(app)

with app.app_context():
    db.create_all()


@app.route('/')
def index():
    """글 목록 보기"""
    posts = Post.query.order_by(Post.created_at.desc()).all()
    return render_template('index.html', posts=posts)


@app.route('/post/<int:post_id>')
def view_post(post_id):
    """글 상세 보기"""
    post = Post.query.get_or_404(post_id)
    return render_template('post.html', post=post)


@app.route('/create', methods=['GET', 'POST'])
def create_post():
    """글 작성하기"""
    if request.method == 'POST':
        title = request.form.get('title', '').strip()
        content = request.form.get('content', '').strip()

        if not title or not content:
            flash('제목과 내용을 모두 입력해주세요.', 'error')
            return render_template('create.html', title=title, content=content)

        post = Post(title=title, content=content)
        db.session.add(post)
        db.session.commit()
        flash('글이 작성되었습니다.', 'success')
        return redirect(url_for('view_post', post_id=post.id))

    return render_template('create.html')


@app.route('/admin', methods=['GET', 'POST'])
def admin():
    """관리자 페이지"""
    if request.method == 'POST':
        password = request.form.get('password', '')
        if password == ADMIN_PASSWORD:
            session['admin'] = True
            flash('관리자로 로그인했습니다.', 'success')
        else:
            flash('비밀번호가 틀렸습니다.', 'error')

    if not session.get('admin'):
        return render_template('admin_login.html')

    posts = Post.query.order_by(Post.created_at.desc()).all()
    return render_template('admin.html', posts=posts)


@app.route('/admin/logout')
def admin_logout():
    """관리자 로그아웃"""
    session.pop('admin', None)
    flash('로그아웃했습니다.', 'success')
    return redirect(url_for('index'))


@app.route('/admin/edit/<int:post_id>', methods=['GET', 'POST'])
def edit_post(post_id):
    """글 수정"""
    if not session.get('admin'):
        flash('관리자 권한이 필요합니다.', 'error')
        return redirect(url_for('admin'))

    post = Post.query.get_or_404(post_id)

    if request.method == 'POST':
        title = request.form.get('title', '').strip()
        content = request.form.get('content', '').strip()

        if not title or not content:
            flash('제목과 내용을 모두 입력해주세요.', 'error')
            return render_template('edit.html', post=post)

        post.title = title
        post.content = content
        db.session.commit()
        flash('글이 수정되었습니다.', 'success')
        return redirect(url_for('admin'))

    return render_template('edit.html', post=post)


@app.route('/admin/delete/<int:post_id>', methods=['POST'])
def delete_post(post_id):
    """글 삭제"""
    if not session.get('admin'):
        flash('관리자 권한이 필요합니다.', 'error')
        return redirect(url_for('admin'))

    post = Post.query.get_or_404(post_id)
    db.session.delete(post)
    db.session.commit()
    flash('글이 삭제되었습니다.', 'success')
    return redirect(url_for('admin'))


if __name__ == '__main__':
    app.run(debug=True)
