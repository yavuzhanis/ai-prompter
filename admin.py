from flask import Blueprint, render_template, request, redirect, url_for, flash, abort
from flask_login import current_user
from functools import wraps
from models import db, User, Prompt   

admin_bp = Blueprint("admin", __name__, url_prefix="/admin")


def admin_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        if not current_user.is_authenticated or not current_user.is_admin():
            abort(403)
        return f(*args, **kwargs)
    return decorated


@admin_bp.route("/")
@admin_required
def admin_dashboard():
    prompts = Prompt.query.order_by(Prompt.date_added.desc()).all()
    users = User.query.order_by(User.username.asc()).all()
    return render_template("admin/dashboard.html", prompts=prompts, users=users)


@admin_bp.route("/edit/<int:id>", methods=["GET", "POST"])
@admin_required
def edit_prompt(id):
    prompt = Prompt.query.get_or_404(id)

    if request.method == "POST":
        prompt.title = request.form["title"]
        prompt.category = request.form["category"]
        prompt.language = request.form["language"]
        prompt.description = request.form["description"]
        prompt.prompt_text = request.form["prompt_text"]

        db.session.commit()
        flash("✨ Prompt başarıyla güncellendi!", "success")
        return redirect(url_for("admin.admin_dashboard"))

    return render_template("admin/edit_prompt.html", prompt=prompt)


@admin_bp.route("/delete/<int:id>", methods=["POST"])
@admin_required
def delete_prompt(id):
    prompt = Prompt.query.get_or_404(id)

    db.session.delete(prompt)
    db.session.commit()
    flash("🗑️ Prompt silindi!", "info")

    return redirect(url_for("admin.admin_dashboard"))


@admin_bp.route("/add_user", methods=["POST"])
@admin_required
def add_user():
    username = request.form["username"]
    password = request.form["password"]
    role = request.form["role"]

    if User.query.filter_by(username=username).first():
        flash("❌ Bu kullanıcı adı zaten mevcut!", "error")
        return redirect(url_for("admin.admin_dashboard"))

    new_user = User(username=username, role=role)
    new_user.set_password(password)

    db.session.add(new_user)
    db.session.commit()

    flash("👤 Yeni kullanıcı oluşturuldu!", "success")
    return redirect(url_for("admin.admin_dashboard"))
