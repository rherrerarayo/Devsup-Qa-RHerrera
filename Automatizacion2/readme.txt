# Proyecto de Automatización QA - Devsup

## Tecnologías utilizada

- Python 3.10+
- Selenium 4
- unittest (framework de testing)
- ChromeDriver version 138.0.7204.168/win64/ 

## instalacion 
1. crear test_saucedemo.Py
2. crear entorno virtaul venv
    python -m venv venv

    venv\Scripts\activate

    Si sale Error:
    Set-ExecutionPolicy RemoteSigned -Scope Process


## ejecucion de prueba
python -m unittest test_saucedemo.py - v

## Funcionalidades Automatizadas

- Validar login con usuario 
- Validar que se agregue 2 producto al carrito de compra 
- Validar revision del carrito 
- Validar checkout con datos de prueba
- Validar confirmacion de la compra hasta la confirmacion "Thank you for your order"
- Validar boton Back home regrese al /inventory.html

