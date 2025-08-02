import hashlib

def hash_password(password: str) -> str:
    return hashlib.sha256(password.encode()).hexdigest()

def validate_user_data(data: dict) -> bool:
    return all(k in data for k in ['name', 'email', 'password'])
