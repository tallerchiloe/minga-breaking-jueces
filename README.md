# La Minga Breaking · Jueces en vivo (sin internet)

App para juzgar batallas de breaking. Los jueces votan desde su celular, el voto aparece al instante en la pantalla del proyector, y el ganador avanza solo en las llaves.

Funciona **sin internet**. Un computador del evento hace de servidor, y los celulares se conectan a él por la misma red wifi.

## Lo que necesitas

- Un computador (Windows, Mac o Linux) con **Python 3.8 o más nuevo**.
  - Mac y Linux normalmente ya lo traen.
  - En Windows, si no lo tienes, instálalo desde https://www.python.org/downloads/ y marca **"Add Python to PATH"** durante la instalación. Esto se hace una sola vez, con internet, antes del evento.
- Una red wifi. **No necesita salida a internet.** Sirve un router cualquiera o el hotspot del mismo computador.
- Un proyector o TV conectado al computador por HDMI.

## Cómo usarla el día del evento

1. Conecta el computador a la wifi del evento, o activa su hotspot.
2. Abre el programa:
   - **Windows:** doble clic en `Iniciar Windows.bat`
   - **Mac:** doble clic en `Iniciar Mac.command` (la primera vez: clic derecho → Abrir)
   - **Linux:** `python3 server.py`
3. Se abre una ventana negra con:
   - el **PIN de organizador** y el **PIN de jueces**
   - la dirección que deben abrir los jueces, por ejemplo `http://192.168.0.10:8080/#juez`
4. El navegador se abre solo en la **Mesa de control**. Entra con el PIN de organizador.
5. En el proyector, abre `http://localhost:8080/#pantalla` y presiona **Pantalla completa**.
6. Los jueces se conectan a la misma wifi, abren la dirección de jueces y entran con su nombre y el PIN de jueces.

**Deja la ventana negra abierta durante todo el evento.** Si la cierras, la app deja de funcionar. Los datos quedan guardados en `data.json`.

> En Windows, la primera vez puede aparecer un aviso del firewall. Elige **Permitir acceso** en **redes privadas**, para que los celulares puedan conectarse.

## Flujo de una batalla

1. En **Generar llaves**, escribe los competidores (uno por línea) o agrega batallas sueltas.
2. **Abrir votación**: los jueces tocan rojo o azul, y cada voto aparece al instante en pantalla.
3. **Mostrar ganador**: la pantalla muestra el cartel del ganador y, unos segundos después, las llaves con quién avanza.
4. **Siguiente batalla**.

Las fotos de los competidores se suben en la lista de batallas (los círculos de cada batalla).

## Opciones

- `python server.py --borrar`: empieza un evento nuevo. Borra batallas, votos y fotos. Los PIN se mantienen.
- `python server.py --puerto 9000`: usa otro puerto.
- PIN fijos: edita `ADMIN_PIN` y `JUEZ_PIN` al inicio de `server.py`.

## Archivos

```
server.py               servidor (solo librería estándar de Python)
public/index.html       la app: pantalla, jueces y organizador
public/logo.png         logo de La Minga Breaking
public/fonts/           fuentes Anton y DM Sans (licencia OFL), incluidas para funcionar sin internet
Iniciar Windows.bat     lanzador para Windows
Iniciar Mac.command     lanzador para Mac
```

`data.json` se crea al usar la app y **no** se sube a GitHub (está en `.gitignore`), porque guarda los PIN.
