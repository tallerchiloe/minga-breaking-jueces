# La Minga Breaking · Jueces en vivo (sin internet)

App para juzgar batallas de breaking. Los jueces votan desde su celular, el voto aparece al instante en la pantalla del proyector, y el ganador avanza solo en las llaves.

Funciona **sin internet**. Un computador del evento hace de servidor, y los celulares se conectan a él por la misma red wifi.

## Lo que necesitas

- Un computador (Windows, Mac o Linux) con **Python 3.8 o más nuevo**.
  - Mac y Linux normalmente ya lo traen.
  - En Windows, si no lo tienes, instálalo desde https://www.python.org/downloads/ y marca **"Add Python to PATH"** durante la instalación. Esto se hace una sola vez, con internet, antes del evento.
- Una red wifi. **No necesita salida a internet.** Sirve un router cualquiera o el hotspot del mismo computador.
- Un proyector o TV conectado al computador por HDMI.

## Instalar en Windows (una sola vez)

1. Descarga el ZIP: https://github.com/tallerchiloe/minga-breaking-jueces/archive/refs/heads/main.zip
2. **Antes de descomprimir:** clic derecho en el ZIP → **Propiedades** → marca **Desbloquear** → **Aceptar**. Sin esto, el Control Inteligente de Aplicaciones de Windows bloquea el lanzador.
3. Clic derecho → **Extraer todo**, y deja la carpeta en un lugar fijo, por ejemplo **Documentos**.
4. Doble clic en **Iniciar Windows**. La primera vez se crea en el escritorio el acceso directo **La Minga Breaking**, con el logo.

Desde ahí, usa solo el ícono **La Minga Breaking** del escritorio.

## Cómo funciona al abrirla

- La app se abre **en su propia ventana**, como un programa, sin pestañas ni barra de direcciones (usa Edge o Chrome por dentro).
- En este computador entras directo a la **Mesa de control**, sin PIN.
- **Abrir pantalla** abre otra ventana para el proyector. Arrástrala al proyector y presiona **Pantalla completa**.
- En la Mesa de control, el recuadro **Conexión de los jueces** muestra la dirección y el **PIN de jueces** para los celulares (deben estar en la misma wifi).
- Queda una ventana negra minimizada en la barra de tareas: es el servidor, no la cierres.
- Para terminar, usa el botón **Apagar app** de la Mesa de control.

> La primera vez puede aparecer un aviso del firewall de Windows: elige **Permitir acceso** en **redes privadas** para que los celulares puedan conectarse.

## Conectar a los jueces con códigos QR

En **Batalla en vivo → Conectar jueces**:

1. Escribe el **nombre y la clave de la wifi** del evento y toca **Guardar wifi**. Se crea un QR que conecta el celular a esa wifi.
2. Elige la **cantidad de jueces** y, si quieres, escribe el nombre de cada uno. Cada juez tiene **su propio QR**, que ya trae el PIN: no hay que escribir nada.
3. Toca **Mostrar los QR en la pantalla** para que los jueces los escaneen desde el proyector, o **Imprimir tarjetas** para dejarlas en la mesa de jueces. Al abrir la votación, la pantalla vuelve sola a la batalla.

El juez solo abre la cámara, escanea el QR de la wifi, después escanea su QR de juez, y queda listo para votar. Si cambia de celular, escanea el mismo QR y sigue siendo el mismo juez.

## Flujo de una batalla

1. En **Generar llaves**, escribe los competidores (uno por línea) o agrega batallas sueltas.
2. **Abrir votación**: los jueces tocan rojo o azul, y cada voto aparece al instante en pantalla.
3. **Mostrar ganador**: la pantalla muestra el cartel del ganador y, unos segundos después, las llaves con quién avanza.
4. **Siguiente batalla**.

Las fotos de los competidores se suben en la lista de batallas (los círculos de cada batalla).

## Llaves a mano (face to face)

Para batallas donde cada competidor reta a otro, usa la pestaña **Llaves a mano** de la Mesa de control:

1. **Competidores:** anótalos uno por línea y toca **Guardar competidores**. Toca el nombre de cada uno para subir su foto; se usa en todas sus batallas.
2. **Armar batalla:** escribe la ronda, elige al **retador** (esquina 1) y al **retado** (esquina 2) y toca **Agregar a las llaves**. La lista oculta a los eliminados (se pueden mostrar con la casilla).
3. A la derecha se ve cómo van las llaves; el botón **Mostrar llaves en pantalla** las lleva al proyector.
4. **Dejar llaves en cero** (dos toques) borra todas las batallas, votos y resultados para empezar de nuevo. La lista de competidores y sus fotos se mantienen.

Las batallas se juegan igual que siempre desde la pestaña **Batalla en vivo**.

**Fotos con contorno:** sube cada foto como **PNG con el fondo quitado** (solo la persona, del pecho hacia arriba). La app la muestra recortada con un borde blanco. Para quitar el fondo: en iPhone, mantén el dedo sobre la persona en la foto y elige *Copiar* o *Compartir*; en Samsung, *Extraer objeto*; o usa Canva o remove.bg. Mientras no tenga foto, cada competidor aparece con una silueta con signo de interrogación.

## Estilo de fondo
En **Ajustes → Personalización → Estilo de fondo de la pantalla**: color liso, mitad y mitad con los colores de las esquinas, mitad y mitad en diagonal, o degradado suave. Toca **Guardar personalización**.

## Fotos
Usa fotos **cuadradas de 800 × 800 px**. Se muestran completas, sin deformar, en la batalla, la lista de competidores, las llaves y los jueces.

## Pestañas de la Mesa de control
- **Transmisión**: todo lo que se ve en vivo. Arriba, “¿Qué se ve en la pantalla?” (Batalla, Llaves, Competidores, QR jueces, Negro): la opción que está en pantalla se marca en amarillo con un punto rojo. Abajo la batalla actual, las próximas batallas, los archivos y el mensaje del animador.
- **Inscripción y llaves**: competidores, fotos, generar llaves, face to face, batallas sueltas y lista completa.
- **Presentar jueces**: foto, nombre y de dónde viene cada juez. **Presentar en pantalla** muestra a uno en grande (recuadro con foto y nombre); **Todos los jueces en pantalla** los muestra juntos. Lo que está en pantalla se marca en amarillo.
- **Jueces y ajustes**: conectar jueces (QR), evento y personalización.

## Transición
Cada vez que cambia lo que se ve en la pantalla, pasa una cortina con el degradado de los colores de las esquinas y el logo. Se puede apagar o cambiar su velocidad (rápida, normal, lenta, muy lenta) en **Jueces y ajustes → Personalización**, y probarla con **Probar transición en la pantalla**.

## Cronómetro
En **Transmisión → Cronómetro**: cuenta regresiva (0:30, 0:45, 1:00, 1:30, 2:00, 5:00, 10:00 o el tiempo que escribas) o cronómetro normal. Iniciar/Pausar, Reiniciar, ±10 seg. Se puede mostrar **en pantalla completa** o **chico en la esquina** encima de lo que se esté viendo. En los últimos 10 segundos se pone amarillo, suena un pitido en 3-2-1 y al llegar a cero parpadea en rojo.

## Multimedia (animador, diapositivas, videos)
En la **Mesa de control → Transmisión**:
- **Subir archivos**: imágenes (JPG, PNG, GIF), videos (MP4, WEBM, MOV), música (MP3, WAV) y diapositivas en **PDF**. Un PowerPoint se pasa a PDF con *Archivo → Exportar → PDF*. Se guardan en la carpeta `media/` y no necesitan internet.
- **Mostrar**: el archivo ocupa toda la pantalla. Con **Anterior / Siguiente** pasas por la lista; en un PDF, **Página ◀ ▶** cambia de diapositiva.
- Videos y música: **Pausar / Reproducir**, **Desde el inicio**, **Sonido** y **Repetir**.
- **Mensaje del animador**: escribe un texto (receso, próxima batalla, auspiciadores) y sale gigante con el logo. Con **Editar pantalla** (en la ventana de la pantalla) puedes mover y agrandar o achicar el logo y el texto.
- **Monitor**: en Batalla en vivo, Llaves a mano y Multimedia aparece abajo a la derecha un mini monitor con lo que se ve en la pantalla (sin sonido). Botón **Grande/Chico** y **—** para minimizarlo.
- **Competidores en pantalla**: botón en Batalla en vivo, Llaves a mano y Multimedia. Muestra a todos con su foto; los eliminados salen en gris.
- **Pantalla en negro** y **Volver a la batalla**. Al poner una batalla o abrir la votación, la pantalla vuelve sola a la batalla.

## Personalizar para otro evento

En la Mesa de control, pestaña **Ajustes**, la tarjeta **Personalización** permite cambiar, sin tocar código:

- **Logo** del evento (PNG con fondo transparente se ve mejor).
- **Colores**: fondo, texto, esquina 1 (izquierda), esquina 2 (derecha) y **acento** (el amarillo de los stickers, sombras y cartel del ganador).
- **Nombres de las esquinas** (por ejemplo "Rojo" y "Azul").
- **Palabras del fondo** tipo graffiti, separadas por coma, y su intensidad. Si se deja vacío, no hay fondo.

Los cambios se ven al instante en la Mesa de control; al tocar **Guardar personalización** llegan a la pantalla y a los jueces. **Volver a La Minga** restaura el diseño original. El nombre del evento se cambia en la tarjeta **Evento**.

## Editar la pantalla (textos y posiciones)

En la ventana de la **Pantalla**, en el computador servidor, toca **Editar pantalla** (abajo a la izquierda):

- **Mover:** arrastra cualquier bloque desde su círculo **✥** (título, logo, ronda, tarjetas de cada esquina, VS, marcador, luces de los jueces, cartel del ganador, llaves).
- **Cambiar tamaño:** usa los botones **A−** y **A+** de cada bloque.
- **Cambiar textos:** toca cualquier texto con borde punteado y escríbelo de nuevo; **Enter** para guardar, **Esc** para volver al original. El logo no es editable (se cambia en Ajustes).
- **Restablecer todo:** vuelve a los textos y posiciones originales.
- **Listo:** sale del modo edición. Todo queda guardado y se ve igual en cualquier otra pantalla conectada.

## Opciones

- `python server.py --borrar`: empieza un evento nuevo. Borra batallas, votos y fotos. Los PIN se mantienen.
- `python server.py --puerto 9000`: usa otro puerto.
- `python server.py --acceso-directo`: vuelve a crear el acceso directo del escritorio (por ejemplo, si moviste la carpeta).
- PIN fijos: edita `ADMIN_PIN` y `JUEZ_PIN` al inicio de `server.py`.

## Archivos

```
server.py               servidor (solo librería estándar de Python)
public/index.html       la app: pantalla, jueces y organizador
public/logo.png         logo de La Minga Breaking
public/logo.ico         ícono del acceso directo
public/fonts/           fuentes Anton y DM Sans (licencia OFL), incluidas para funcionar sin internet
Iniciar Windows.bat     lanzador para Windows
Iniciar Mac.command     lanzador para Mac
```

`data.json` se crea al usar la app y **no** se sube a GitHub (está en `.gitignore`), porque guarda los PIN.
