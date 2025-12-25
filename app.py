from flask import Flask, render_template, request, redirect, url_for, flash, abort
from flask_login import (
    LoginManager,
    login_user,
    login_required,
    logout_user,
    current_user
)
from models import db, User, Prompt
from admin import admin_bp
# ======================
#  Flask Uygulaması
# ======================
app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///prompts.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
app.config["SECRET_KEY"] = "ai-prompt-bank-pro"


# ======================
#  DB Bağlantısı
# ======================
db.init_app(app)


# ======================
#  Login Sistemi
# ======================
login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = "login"


@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))


# ======================
#  Admin Blueprint
# ======================
app.register_blueprint(admin_bp)


# ======================
#  Ana Sayfa (Arama + Filtre)
# ======================
@app.route("/")
def index():
    query = request.args.get("q", "").strip().lower()
    category = request.args.get("category", "")
    language = request.args.get("language", "")

    prompts = Prompt.query

    if query:
        prompts = prompts.filter(
            (Prompt.title.ilike(f"%{query}%")) |
            (Prompt.description.ilike(f"%{query}%")) |
            (Prompt.category.ilike(f"%{query}%")) |
            (Prompt.language.ilike(f"%{query}%"))
        )

    if category:
        prompts = prompts.filter_by(category=category)

    if language:
        prompts = prompts.filter_by(language=language)

    prompts = prompts.order_by(Prompt.date_added.desc()).all()

    return render_template(
        "index.html",
        prompts=prompts,
        query=query,
        category=category,
        language=language,
    )
# ======================
# ➕ Prompt Filtereleme
# ======================

@app.route("/prompts")
def prompts():
    q = request.args.get("q", "")
    category = request.args.get("category", "")
    language = request.args.get("language", "")

    query = Prompt.query

    if q:
        query = query.filter(Prompt.title.ilike(f"%{q}%"))

    if category:
        query = query.filter(Prompt.category == category)

    if language:
        query = query.filter(Prompt.language == language)

    prompts = query.all()

    return render_template("index.html", prompts=prompts, query=q, category=category, language=language)


# ======================
# ➕ Prompt Ekle (Sadece Admin)
# ======================
@app.route("/add", methods=["GET", "POST"])
@login_required
def add_prompt():
    if not current_user.is_admin():
        abort(403)

    if request.method == "POST":
        new_prompt = Prompt(
            title=request.form["title"],
            category=request.form["category"],
            language=request.form["language"],
            description=request.form["description"],
            prompt_text=request.form["prompt_text"],
        )
        db.session.add(new_prompt)
        db.session.commit()

        flash("✨ Prompt başarıyla eklendi!", "success")
        return redirect(url_for("index"))

    return render_template("add_prompt.html")


# ======================
#  Prompt Detay
# ======================
@app.route("/prompt/<int:id>")
def prompt_detail(id):
    prompt = Prompt.query.get_or_404(id)
    return render_template("prompt_detail.html", prompt=prompt)


# ======================
#  Favoriler
# ======================
@app.route("/favorites")
@login_required
def favorites():
    return render_template("favorites.html")


# ======================
#  Login
# ======================
@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        user = User.query.filter_by(username=username).first()

        if user and user.check_password(password):
            login_user(user)
            flash("Giriş başarılı!", "success")
            return redirect(url_for("admin.admin_dashboard"))
        else:
            flash("❌ Hatalı kullanıcı adı veya şifre!", "error")

    return render_template("login.html")


# ======================
#  Logout
# ======================
@app.route("/logout")
@login_required
def logout():
    logout_user()
    flash("Çıkış yapıldı.", "info")
    return redirect(url_for("login"))


# ======================
#  Hata Sayfaları
# ======================
@app.errorhandler(404)
def not_found_error(error):
    return render_template("errors/404.html"), 404


@app.errorhandler(403)
def forbidden(error):
    return render_template("errors/403.html"), 403


@app.errorhandler(500)
def internal_error(error):
    db.session.rollback()
    return render_template("errors/500.html"), 500


# ======================
# 🚀 İlk Admin Oluştur (1 defa çalıştır!)
# ======================
@app.route("/create_admin")
def create_admin():
    if User.query.filter_by(username="admin").first():
        return "Admin zaten mevcut."

    admin = User(username="admin", role="admin")
    admin.set_password("1234")  
    db.session.add(admin)
    db.session.commit()

    return "Admin oluşturuldu: admin / 1234"


# ======================
# 🚀 Uygulama Çalıştırma
# ======================
if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    app.run(debug=True)
