import json
from pathlib import Path

USER_DATA_FILE = Path(__file__).parent.parent / "data" / "users.json"

def load_users():
    with open(USER_DATA_FILE, "r") as f:
        return json.load(f)


def save_users(users):
    with open(USER_DATA_FILE, "w") as f:
        json.dump(users, f, indent=4)


def get_all_users():
    return load_users()


def get_user(user_id):
    users = load_users()
    return next((u for u in users if u["id"] == user_id), None)


def create_user(user):
    users = load_users()

    new_user = {
        #"id": len(users) + 1, #bug: If a user is ever deleted, this produces duplicate IDs
        "id": max((u["id"] for u in users), default=0) + 1,
        "name": user.name,
        "email": user.email
    }

    users.append(new_user)

    save_users(users)

    return new_user