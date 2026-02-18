import bcrypt 
users={}

class AuthService:
    @staticmethod
    def register(email, password):
        if email in users:
            raise ValueError("User with this email already exists!")
        hashed_password= bcrypt.hashpw(password.encode(), bcrypt.gensalt())
        users[email]=hashed_password 

    @staticmethod
    def authenticate(email, password):
        user_email= users.get(email)
        if not user_email:
            raise ValueError("User with this email does not exist!")
        
        password_match=bcrypt.checkpw(password.encode(), user_email)
        return password_match 