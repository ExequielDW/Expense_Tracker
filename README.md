# Expense Tracker API

REST API desarrollada con **FastAPI** para la gestión de ingresos y gastos personales, implementando autenticación mediante **JWT**, persistencia de datos con **MongoDB Atlas** y una arquitectura modular enfocada en buenas prácticas de desarrollo backend.

## 🚀 Características

- Autenticación con JWT (JSON Web Tokens).
- OAuth2 Password Bearer.
- Contraseñas protegidas con Argon2 (pwdlib).
- CRUD completo de transacciones.
- MongoDB Atlas como base de datos.
- Variables de entorno mediante `.env`.
- Arquitectura modular.
- Validaciones de negocio.
- Manejo de excepciones HTTP.
- Endpoints protegidos mediante autenticación.
- Estadísticas sobre ingresos y gastos.
- Serialización de documentos MongoDB.

---

## 🛠 Tecnologías utilizadas

- Python 3
- FastAPI
- MongoDB Atlas
- PyMongo
- JWT (python-jose)
- OAuth2
- Pydantic
- pwdlib (Argon2)
- python-dotenv
- Uvicorn

---

## 📁 Estructura del proyecto

```
Expense_Tracker/
│
├── database/
│   ├── client.py
│   └── config.py
│
├── models/
│   ├── transaction.py
│   └── user.py
│
├── routers/
│   ├── auth.py
│   └── transactions.py
│
├── services/
│   ├── schemas.py
│   └── validators.py
│
├── .env
├── main.py
└── requirements.txt
```

---

## 🔐 Autenticación

La API utiliza autenticación basada en **JWT**.

Flujo:

1. El usuario inicia sesión.
2. Se genera un Access Token.
3. El cliente envía el token mediante:

```
Authorization: Bearer <token>
```

4. Los endpoints protegidos validan automáticamente el usuario autenticado.

---

## 📊 Funcionalidades

### Usuarios

- Login
- Obtener usuario autenticado

### Transacciones

- Crear transacción
- Buscar por ID
- Listar transacciones
- Actualizar
- Eliminar

### Estadísticas

- Total de ingresos
- Total de gastos
- Balance general
- Cantidad de ingresos
- Cantidad de gastos

---

## ⚙ Variables de entorno

El proyecto utiliza un archivo `.env` para almacenar información sensible.

Ejemplo:

```env
MONGO_URI=tu_uri
SECRET_KEY=tu_secret_key
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

---

## ▶ Instalación

Clonar repositorio

```
git clone https://github.com/ExequielDW/Expense-Tracker-API.git
```

Instalar dependencias

```
pip install -r requirements.txt
```

Ejecutar

```
uvicorn main:app --reload
```

---

## 📚 Objetivo

Este proyecto fue desarrollado como práctica para consolidar conocimientos en desarrollo backend utilizando FastAPI, autenticación JWT, MongoDB Atlas y arquitectura modular.

---

## 👨‍💻 Autor

**Exequiel González**

Backend Python Developer Junior

GitHub

https://github.com/ExequielDW