class GoogleLogin:
    def login(self,name):
        print(f"Google orqali {name} tizimga kirdi")
class TelegramLogin:
    def login(self,name):
        print(f"Telegram orqali {name} tizimga kirdi")

class EmailLogin:
    def login(self, name):
        print(f"Email orqali {name} tizimga kirdi")
        
logins = [
	GoogleLogin(),
	TelegramLogin(),
	EmailLogin()
]

for login_system in logins:
	login_system.login("Ali")