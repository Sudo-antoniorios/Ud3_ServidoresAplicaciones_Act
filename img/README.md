# Carpeta de Imágenes

Esta carpeta contiene todas las capturas de pantalla y gráficas utilizadas en la memoria técnica.

## Imágenes Requeridas

### Evidencias de Verificación (Sección 4)

| Archivo | Descripción | Comando para obtener |
|---------|-------------|---------------------|
| `nginx-status.png` | Estado del servicio NGINX | `sudo systemctl status nginx` |
| `pm2-status.png` | Estado de PM2 con aplicación Node.js | `pm2 status` y `pm2 logs` |
| `python-status.png` | Estado del servicio Python/Gunicorn | `sudo systemctl status python-app` |
| `php-fpm-status.png` | Estado del servicio PHP-FPM | `sudo systemctl status php8.2-fpm` |
| `docker-status.png` | Estado de contenedores Docker | `docker compose ps` |
| `node-response.png` | Respuesta del endpoint Node.js | `curl http://localhost/node/` |
| `python-response.png` | Respuesta del endpoint Python | `curl http://localhost/python/` |
| `php-response.png` | Respuesta del endpoint PHP | `curl http://localhost/php/` |

### Informe de Rendimiento (Sección 5)

| Archivo | Descripción | Comando para obtener |
|---------|-------------|---------------------|
| `performance-comparison.png` | Gráfica comparativa de rendimiento | Resultado del test de estrés con Apache Bench |
| `resource-monitoring.png` | Monitoreo de recursos durante test | `htop` o `docker stats` durante el test |

## Formato de las Imágenes

- **Formato recomendado:** PNG o JPG
- **Resolución mínima:** 1280x720 px
- **Peso máximo:** 500 KB por imagen (optimizar si es necesario)

## Cómo Capturar las Pantallas

### Linux (Ubuntu/Debian)
```bash
# Usar gnome-screenshot
gnome-screenshot -a  # Captura un área seleccionada

# O usar scrot
scrot -s filename.png

# O usar flameshot (recomendado)
flameshot gui
```

### Capturas de Terminal
Para capturas de comandos en terminal, se recomienda usar un tema claro y fuente legible:
- Fuente: Monospace, 12pt
- Tema: Solarized Light o similar
- Incluir el prompt del sistema para contexto

## Optimización de Imágenes

Si las imágenes son muy pesadas, optimízalas con:

```bash
# Instalar herramientas
sudo apt install optipng jpegoptim

# Optimizar PNG
optipng -o7 *.png

# Optimizar JPG
jpegoptim --size=500k *.jpg
```

## Notas

- Todas las imágenes deben estar en esta carpeta `img/`
- Los nombres de archivo deben coincidir exactamente con los referenciados en el README.md
- Asegúrate de que las capturas no contengan información sensible (contraseñas, IPs privadas, etc.)
- Usa capturas claras y legibles
