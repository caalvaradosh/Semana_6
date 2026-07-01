# Restaurante App

## Nombre del estudiante

Clide Alvarado

## Descripción

Este proyecto corresponde a la Semana 6 de Programación Orientada a Objetos. Se desarrolló un sistema para administrar productos de un restaurante utilizando herencia, encapsulación y polimorfismo en Python.

## Estructura del proyecto

```
restaurante_app/
├── modelos/
├── servicios/
└── main.py
```

## Herencia

La clase padre es **Producto**, de la cual heredan:

- Platillo
- Bebida

## Encapsulación

El atributo `__precio` está encapsulado y únicamente puede modificarse mediante el método `cambiar_precio()`, el cual valida que el precio sea mayor que cero.

## Polimorfismo

Cada clase sobrescribe el método `mostrar_informacion()`, permitiendo mostrar información diferente para platillos y bebidas.

## Reflexión

La Programación Orientada a Objetos facilita la reutilización del código, mejora la organización del proyecto y hace que el software sea más fácil de mantener y ampliar.