import json
import os
from werkzeug.security import generate_password_hash

DATA_DIR = os.path.join(os.path.dirname(__file__), 'data')

def create_sample_data():
    if not os.path.exists(DATA_DIR):
        os.makedirs(DATA_DIR)

    users = [
        {'id': 1, 'username': 'admin', 'email': 'admin@example.com', 'password_hash': generate_password_hash('admin'), 'role': 'admin'},
        {'id': 2, 'username': 'manager', 'email': 'manager@example.com', 'password_hash': generate_password_hash('manager'), 'role': 'manager'},
        {'id': 3, 'username': 'donor', 'email': 'donor@example.com', 'password_hash': generate_password_hash('donor'), 'role': 'donor'},
        {'id': 4, 'username': 'volunteer', 'email': 'volunteer@example.com', 'password_hash': generate_password_hash('volunteer'), 'role': 'volunteer'}
    ]

    with open(os.path.join(DATA_DIR, 'users.json'), 'w') as f:
        json.dump(users, f, indent=4)

    projects = [
        {
            'id': 1,
            'name': 'Education for All',
            'description': 'Providing free education to underprivileged children.'
        },
        {
            'id': 2,
            'name': 'Clean Water Project',
            'description': 'Building wells in remote villages to provide access to clean drinking water.'
        }
    ]

    with open(os.path.join(DATA_DIR, 'projects.json'), 'w') as f:
        json.dump(projects, f, indent=4)

    volunteers = [
        {
            'id': 1,
            'name': 'John Doe',
            'skills': 'Teaching, Web Development',
            'availability': 'Weekends'
        },
        {
            'id': 2,
            'name': 'Jane Smith',
            'skills': 'Medical, First Aid',
            'availability': 'Weekdays'
        }
    ]

    with open(os.path.join(DATA_DIR, 'volunteers.json'), 'w') as f:
        json.dump(volunteers, f, indent=4)

    donations = [
        {
            'id': 1,
            'amount': 100,
            'date': '2025-12-20'
        },
        {
            'id': 2,
            'amount': 50,
            'date': '2025-12-22'
        }
    ]

    with open(os.path.join(DATA_DIR, 'donations.json'), 'w') as f:
        json.dump(donations, f, indent=4)

    print("Sample data created successfully.")

if __name__ == '__main__':
    create_sample_data()
