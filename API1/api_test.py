import unittest
import requests

BASE_URL = "https://api.demoblaze.com/"


class DemoBlazeApiTest(unittest.TestCase):
    
    def signup(self, username,password):
        url = f"{BASE_URL}/signup"
        payload = {"username": username, "password": password}
        return requests.post(url, json=payload)

    def login(self, username,password):
        url = f"{BASE_URL}/signup"
        payload = {"username": username, "password": password}
        return requests.post(url, json=payload)



    def test_signup_nuevo_user(self):
        """Signup - nuevo usuario"""
        r = self.signup("testuser1", "111")
        self.assertIn(r.status_code, [200,201], f'status code: {r.status_code}') 

    def test_signup_user_existent(self):
        """Signup - usuario existe"""
        r = self.signup("testuser1", "111")
        self.assertIn(r.status_code, [400,409], f'status code: {r.status_code}') 

    def test_login_user_correct(self):
        """Login - ok"""
        r = self.login("testuser1", "111")
        self.assertIn(r.status_code, 200) 

        try:
            data = r.json()  
            self.assertIn("token", data.keys(), "No devolvio token") 
        except:
            self.fail("Respuesta de Json no valido")



    def test_login_user_incorrect(self):
        """Login - fallo"""
        r = self.login("testuser1", "WrongPass")
        self.assertIn(r.status_code, [400,401,403],f'status code: {r.status_code}') 



if __name__ == "__min__":
    unittest.main(verbosity=2)
