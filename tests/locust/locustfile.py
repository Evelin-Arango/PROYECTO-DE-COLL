from locust import HttpUser, task, between
import json

class UsuarioWeb(HttpUser):
    wait_time = between(1, 3)
    
    def on_start(self):
        """Inicializar usuario con login"""
        self.token = None
        response = self.client.post("/api/login", json={
            "email": "test@test.com",
            "password": "123456"
        })
        if response.status_code == 200:
            self.token = response.json().get("token")

    @task(1)
    def test_registro(self):
        """Prueba de carga para el registro de clientes"""
        headers = {"Content-Type": "application/json"}
        
        response = self.client.post(
            "/api/clientes",
            json={
                "nombre": "Test User",
                "email": f"test_{self.user_count}@test.com",
                "password": "123456"
            },
            headers=headers
        )
        
        if response.status_code == 200:
            print("Registro exitoso")

    @task(2)
    def test_login(self):
        """Prueba de carga para el login"""
        headers = {"Content-Type": "application/json"}
        
        response = self.client.post(
            "/api/login",
            json={
                "email": "test@test.com",
                "password": "123456"
            },
            headers=headers
        )
        
        if response.status_code == 200:
            print("Login exitoso")

    @task(3)
    def test_home(self):
        """Prueba de carga para la página principal"""
        self.client.get("/")

    @task(2)
    def test_perfil(self):
        """Prueba de carga para la visualización del perfil"""
        if self.token:
            headers = {
                "Authorization": f"Bearer {self.token}",
                "Content-Type": "application/json"
            }
            
            response = self.client.get(
                "/api/perfil",
                headers=headers
            )
            
            if response.status_code == 200:
                print("Perfil accedido correctamente")

    @task(1)
    def test_recuperar_password(self):
        """Prueba de carga para la recuperación de contraseña"""
        headers = {"Content-Type": "application/json"}
        
        response = self.client.post(
            "/api/recuperar-password",
            json={
                "email": "test@test.com"
            },
            headers=headers
        )
        
        if response.status_code == 200:
            print("Solicitud de recuperación enviada")