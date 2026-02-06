from app.models.user import User
from app.extensions import db

# CREATE
def create_user(username):
    user = User(username=username)
    db.session.add(user)
    db.session.commit()

# READ
def get_all_users():
    return User.query.all()

# UPDATE
def update_user(user_id, username):
    user = User.query.get(user_id)
    user.username = username
    db.session.commit()

# DELETE
def delete_user(user_id):
    user = User.query.get(user_id)
    db.session.delete(user)
    db.session.commit()
