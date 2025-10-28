from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import unittest
import time

class TestCliente(unittest.TestCase):
    def setUp(self):
        self.driver = webdriver.Chrome()
        self.driver.implicitly_wait(10)
        self.base_url = "http://localhost:3000"

    def tearDown(self):
        self.driver.quit()

    def test_registro_cliente(self):
        """Prueba el registro de un nuevo cliente"""
        driver = self.driver
        driver.get(f"{self.base_url}/registro")
        
        # Llenar formulario
        driver.find_element(By.ID, "nombre").send_keys("Usuario Test")
        driver.find_element(By.ID, "email").send_keys("test@test.com")
        driver.find_element(By.ID, "password").send_keys("123456")
        
        # Enviar formulario
        driver.find_element(By.ID, "btn-registro").click()
        
        # Verificar mensaje de éxito
        mensaje = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.CLASS_NAME, "mensaje-exito"))
        )
        self.assertIn("Cliente registrado correctamente", mensaje.text)

    def test_login(self):
        """Prueba el inicio de sesión"""
        driver = self.driver
        driver.get(f"{self.base_url}/login")
        
        # Llenar credenciales
        driver.find_element(By.ID, "email").send_keys("test@test.com")
        driver.find_element(By.ID, "password").send_keys("123456")
        
        # Iniciar sesión
        driver.find_element(By.ID, "btn-login").click()
        
        # Verificar redirección
        WebDriverWait(driver, 10).until(
            lambda driver: driver.current_url.endswith("/cliente")
        )
        self.assertTrue(driver.current_url.endswith("/cliente"))

    def test_navegacion(self):
        """Prueba la navegación del sitio"""
        driver = self.driver
        driver.get(self.base_url)
        
        # Probar navegación
        driver.find_element(By.LINK_TEXT, "Nosotros").click()
        self.assertTrue(driver.current_url.endswith("/nosotros"))
        
        driver.find_element(By.LINK_TEXT, "Contacto").click()
        self.assertTrue(driver.current_url.endswith("/contacto"))

    def test_recuperar_password(self):
        """Prueba la recuperación de contraseña"""
        driver = self.driver
        driver.get(f"{self.base_url}/recuperarContrasena")
        
        # Enviar solicitud
        driver.find_element(By.ID, "email").send_keys("test@test.com")
        driver.find_element(By.ID, "btn-recuperar").click()
        
        # Verificar mensaje
        mensaje = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.CLASS_NAME, "mensaje-exito"))
        )
        self.assertIn("Correo enviado", mensaje.text)

    def test_perfil(self):
        """Prueba la visualización del perfil"""
        driver = self.driver
        # Primero hacer login
        self.test_login()
        
        # Ir al perfil
        driver.get(f"{self.base_url}/perfiles")
        
        # Verificar contenido
        self.assertIn("Información del perfil", driver.page_source)
        
        # Verificar datos específicos
        nombre = driver.find_element(By.ID, "nombre-perfil")
        self.assertTrue(nombre.is_displayed())

if __name__ == "__main__":
    unittest.main()