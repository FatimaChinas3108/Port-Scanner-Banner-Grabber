# Port Scanner + Banner Grabber

## Descripción

Este proyecto implementa una herramienta básica de escaneo de puertos (Port Scanner) combinada con captura de banners (Banner Grabber).

El script escanea los puertos del 1 al 200 de una IP objetivo, detecta cuáles están abiertos y, en caso de encontrar un puerto abierto, intenta capturar el banner del servicio que corre en dicho puerto.

## Tecnologías utilizadas

- Python 3
- Librería socket

## Funcionamiento

- Se crea un socket TCP usando AF_INET y SOCK_STREAM.
- Se utiliza connect_ex() para verificar si el puerto está abierto.
- Si el puerto está abierto, se intenta capturar el banner usando recv(1024).
- Se implementa un timeout de 2 segundos para evitar bloqueos.

## Cómo ejecutarlo

```bash
python scanner.py



Ejemplo de salida

Puerto 22: ABIERTO
Banner: SSH-2.0-OpenSSH_8.2

Puerto 80: ABIERTO
Banner: HTTP/1.1 200 OK

Consideraciones de Seguridad

Este script debe utilizarse únicamente en sistemas propios o con autorización explícita.
