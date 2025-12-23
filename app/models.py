import json
import os
from werkzeug.security import generate_password_hash, check_password_hash

DATA_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'data')

class User:
    def __init__(self, id, username, email, password_hash, role='guest'):
        self.id = id
        self.username = username
        self.email = email
        self.password_hash = password_hash
        self.role = role

    @property
    def is_authenticated(self):
        return True

    @property
    def is_active(self):
        return True

    @property
    def is_anonymous(self):
        return False

    def get_id(self):
        return str(self.id)

    @staticmethod
    def get(user_id):
        with open(os.path.join(DATA_DIR, 'users.json'), 'r') as f:
            users = json.load(f)
        user_data = next((u for u in users if u['id'] == int(user_id)), None)
        if user_data:
            return User(**user_data)
        return None

    @staticmethod
    def find_by_username(username):
        with open(os.path.join(DATA_DIR, 'users.json'), 'r') as f:
            users = json.load(f)
        user_data = next((u for u in users if u['username'] == username), None)
        if user_data:
            return User(**user_data)
        return None

    @staticmethod
    def create(username, email, password, role='guest'):
        with open(os.path.join(DATA_DIR, 'users.json'), 'r+') as f:
            users = json.load(f)
            new_user = {
                'id': len(users) + 1,
                'username': username,
                'email': email,
                'password_hash': generate_password_hash(password),
                'role': role
            }
            users.append(new_user)
            f.seek(0)
            json.dump(users, f, indent=4)
        return User(**new_user)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)

class Project:
    def __init__(self, id, name, description):
        self.id = id
        self.name = name
        self.description = description

    @staticmethod
    def get_all():
        with open(os.path.join(DATA_DIR, 'projects.json'), 'r') as f:
            projects_data = json.load(f)
        return [Project(**p) for p in projects_data]

class Volunteer:
    def __init__(self, id, name, skills, availability):
        self.id = id
        self.name = name
        self.skills = skills
        self.availability = availability

    @staticmethod
    def get_all():
        with open(os.path.join(DATA_DIR, 'volunteers.json'), 'r') as f:
            volunteers_data = json.load(f)
        return [Volunteer(**v) for v in volunteers_data]

class Donation:
    def __init__(self, id, amount, date):
        self.id = id
        self.amount = amount
        self.date = date

    @staticmethod
    def get_all():
        with open(os.path.join(DATA_DIR, 'donations.json'), 'r') as f:
            donations_data = json.load(f)
        return [Donation(**d) for d in donations_data]
