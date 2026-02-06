from flask import Blueprint, render_template, request, redirect, url_for
from app.auth.services import create_user, get_all_users, update_user, delete_user

user_bp = Blueprint("users", __name__, url_prefix="/users")

@user_bp.route("/")
def list_users():
    users = get_all_users()
    return render_template("users.html", users=users)

@user_bp.route("/add", methods=["POST"])
def add_user():
    create_user(request.form.get("username"))
    return redirect(url_for("users.list_users"))

@user_bp.route("/edit/<int:id>", methods=["POST"])
def edit_user(id):
    update_user(id, request.form.get("username"))
    return redirect(url_for("users.list_users"))

@user_bp.route("/delete/<int:id>")
def remove_user(id):
    delete_user(id)
    return redirect(url_for("users.list_users"))
