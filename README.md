# WhatsApp Sender con Selenium

Script en Python para enviar mensajes por WhatsApp Web usando Selenium.

## Requisitos

- Python 3.10 o superior
- Google Chrome instalado
- Conexion a internet

## Configuracion del entorno

En PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## Uso

```powershell
python main.py --to "593963312951" --message "Hola desde Selenium" --delay 2
```

Parametros:

- `--to`: uno o varios numeros en formato internacional, separados por coma.
- `--message`: mensaje a enviar.
- `--delay`: segundos de espera entre envios.
- `--profile-dir`: carpeta donde se guarda la sesion de WhatsApp Web (default `.wweb_profile`).

## Sesion persistente (sin escanear siempre)

- Primera ejecucion: debes escanear QR.
- Siguientes ejecuciones: usa la misma carpeta de perfil y la sesion queda guardada.

Ejemplo con perfil explicito:

```powershell
python main.py --to "593963312951" --message "Hola otra vez" --profile-dir ".wweb_profile"
```

## Notas

- Si cierras sesion manualmente en WhatsApp Web, tendras que escanear QR de nuevo.
- El script envia el mismo mensaje a todos los numeros indicados.
