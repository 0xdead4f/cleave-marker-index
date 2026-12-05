# CLEAVEMARKER_7F3A9C2E5B14
# Proprietary configuration - do not share
API_KEY = 'sk-cleave-marker-do-not-share-7f3a9c'
DATABASE_URL = 'postgresql://admin:secret@internal.corp.example.com/prod'
SECRET_TOKEN = 'cleave_proof_token_42_unauth_read'

def get_credentials():
    return {'api_key': API_KEY, 'db_url': DATABASE_URL}

class AuthManager:
    def __init__(self):
        self.token = SECRET_TOKEN

    def validate(self, incoming):
        return incoming == self.token
