from werkzeug.security import check_password_hash

class User:
    def __init__(self, id_user, nama, username,
                 password, role):
self._id_user = id_user
        self._nama = nama
        self._username = username
        self._password = password  # hash
        self._role = role
def login(self, username, password):
        """Memverifikasi username & password."""
        return (self._username == username
                and check_password_hash(
                    self._password, password))

    def logout(self):
        """Mengakhiri sesi pengguna."""
        return None

    def get_user(self, username):
        """Mengembalikan User jika cocok."""
        if self._username == username:
            return self
        return None
