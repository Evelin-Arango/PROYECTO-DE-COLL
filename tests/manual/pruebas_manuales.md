# Pruebas Manuales

## 1. Prueba de Registro de Cliente
### Objetivo: Verificar el proceso de registro de nuevos clientes
- **Paso 1:** Navegar a la página de registro
- **Paso 2:** Llenar el formulario con datos válidos
  * Nombre: Juan Pérez
  * Email: juan@test.com
  * Contraseña: Test1234*
- **Paso 3:** Hacer clic en el botón de registro
- **Resultado esperado:** Mensaje de "Cliente registrado correctamente"
- **Criterios de éxito:** 
  * Mensaje de confirmación visible
  * Redirección a la página de login
  * Datos guardados en la base de datos

## 2. Prueba de Inicio de Sesión
### Objetivo: Verificar el proceso de login
- **Paso 1:** Navegar a la página de login
- **Paso 2:** Ingresar credenciales válidas
  * Email: juan@test.com
  * Contraseña: Test1234*
- **Paso 3:** Hacer clic en iniciar sesión
- **Resultado esperado:** Redirección al panel de cliente
- **Criterios de éxito:**
  * Acceso concedido
  * Sesión iniciada correctamente
  * Datos del usuario cargados

## 3. Prueba de Recuperación de Contraseña
### Objetivo: Verificar el proceso de recuperación de contraseña
- **Paso 1:** Ir a "recuperar contraseña"
- **Paso 2:** Ingresar email registrado
- **Paso 3:** Enviar solicitud
- **Resultado esperado:** Mensaje de confirmación de envío
- **Criterios de éxito:**
  * Email de recuperación recibido
  * Link de recuperación funcional
  * Proceso de cambio de contraseña exitoso

## 4. Prueba de Navegación del Menú
### Objetivo: Verificar la navegación del sitio
- **Paso 1:** Iniciar sesión
- **Paso 2:** Verificar acceso a todas las opciones del menú
- **Paso 3:** Comprobar enlaces
- **Resultado esperado:** Navegación funcional
- **Criterios de éxito:**
  * Todos los enlaces funcionan
  * No hay errores 404
  * Carga correcta de todas las páginas

## 5. Prueba de Visualización de Datos
### Objetivo: Verificar la visualización de datos del cliente
- **Paso 1:** Acceder a la sección "datos"
- **Paso 2:** Verificar información mostrada
- **Paso 3:** Comprobar campos
- **Resultado esperado:** Datos correctamente mostrados
- **Criterios de éxito:**
  * Información precisa
  * Todos los campos visibles
  * Formato correcto de datos