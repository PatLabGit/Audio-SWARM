# Ayuda de Audio-SWARM

-   [Tabla de contenidos](#contents)

**Audio-SWARM**: Generador de formas de onda de audio y portadas de álbumes por lotes.

Audio-SWARM crea ilustraciones basadas en formas de onda y otras visualizaciones de audio, procesa imágenes por lotes y puede adjuntar ilustraciones a archivos de audio y vídeo compatibles.

-   **🎨 Creador de ondas de sonido** crea formas de onda lineales de barras convencionales u ondas sinusoidales.
-   **🔵 Forma de onda circular** crea formas de onda circulares de barras, espectros radiales, diseños circulares minimalistas y ondas sinusoidales circulares.
-   **🖼️ Asociación masiva de portadas** empareja imágenes existentes con archivos de audio e incrusta las portadas cuando es compatible.
-   **🎬 Póster de vídeo** empareja imágenes con archivos de vídeo y adjunta la imagen como póster en los contenedores compatibles.

El espacio de trabajo **Formato de salida** controla los formatos de imagen, la transparencia, los fondos de color sólido y las imágenes de fondo. Audio-SWARM puede exportar imágenes rasterizadas e ilustraciones vectoriales escalables. La opción **Generar solo imágenes** omite la incrustación de portadas en el audio y crea únicamente archivos de imagen.

Las ilustraciones generadas pueden utilizarse como portadas de álbumes, obras de arte enmarcadas con formas de onda, decoración mural e impresiones de gran formato. Las dimensiones máximas dependen del espacio de trabajo y del modo: 🎨 Creador de ondas de sonido y los redimensionadores permiten dimensiones de hasta 12.000 píxeles; las ilustraciones circulares admiten hasta 12.000 × 12.000 píxeles.

## Contenido <!-- anchor: contents -->

- [1. ¿Qué es Audio-SWARM?](#what-is-swarm)
  ├── [Salida de imágenes](#image-output)
  └── [Incrustar portadas y conservar el audio](#embedding-artwork-and-preserving-audio)
- [2. Inicio rápido](#quick-start)
  ├── [Acerca de los controles deslizantes](#about-sliders)
  └── [Advertencia sobre Flujo vertical](#warning-about-vertical-flow)
- [3. Conocer la interfaz](#interface)
  └── [Espacio de trabajo Formato de salida](#output-format-workspace)
- [4. 🎨 Creador de ondas de sonido](#sound-wave-maker)
  ├── [Lienzo y resolución](#canvas-resolution)
  ├── [Estilo de onda](#waveform-style)
  ├── [Sinusoidal](#sinusoidal)
  ├── [Colores](#colors)
  └── [Formato de salida](#output-format)
- [5. 🔵 Forma de onda circular](#circular-waveform)
  ├── [Ajustes compartidos](#shared-settings)
  ├── [Modo: forma de onda circular](#mode-circular-waveform)
  ├── [Modo: espectro radial](#mode-radial-spectrum)
  ├── [Modo: forma de onda circular minimalista](#mode-minimal-circular-waveform)
  ├── [Modo: onda sinusoidal](#mode-sinusoidal-wave)
  └── [Colores y ajustes de salida compartidos](#shared-colors-and-output-settings)
- [6. 🖼️ Asociación masiva de portadas](#bulk-artwork-linker)
  ├── [Redimensionar imágenes](#image-resizing)
  └── [Salida de audio](#audio-output)
- [7. 🎬 Póster de vídeo](#video-poster)
  ├── [Redimensionar imágenes](#image-resizing-1)
  └── [Salida de vídeo](#video-output)
- [8. Procesamiento por lotes y carpetas de salida](#batch-output)
- [9. Resolución y rendimiento](#resolution-performance)
- [10. Referencia de colores y geometría](#colors-geometry)
- [11. Interfaz de línea de comandos](#command-line)
- [12. Solución de problemas](#troubleshooting)
- [13. Idiomas y contribuciones](#languages-contributions)
- [14. Herramienta de traducción de Audio-SWARM](#translation-tool)
  ├── [Crear una traducción](#creating-a-translation)
  ├── [Interfaz de traducción](#translation-interface)
  ├── [¡Importante!](#important)
  ├── [Proyectos de traducción](#translation-projects)
  ├── [Los tres botones de la parte inferior](#the-three-buttons-at-the-bottom)
  └── [Consejos para traductores](#tips-for-translators)
- [15. Enviar tu traducción](#submit-translation)
- [Traducir el archivo de ayuda](#translate-the-help-file)

## 1. ¿Qué es Audio-SWARM? <!-- anchor: what-is-swarm -->

**Audio-SWARM** crea ilustraciones visuales a partir de archivos de audio y puede añadir imágenes de portada a formatos de audio y vídeo compatibles. Sus principales espacios de trabajo son:

-   **🎨 Creador de ondas de sonido** crea barras de forma de onda convencionales u ondas sinusoidales. Incluye flujo de color vertical u horizontal, geometría de barras, colores, degradados y ajustes de resolución.
-   **🔵 Forma de onda circular** crea barras de forma de onda circulares, visualizaciones de espectro radial, diseños circulares minimalistas y ondas sinusoidales dispuestas alrededor de un anillo.
-   **Formato de salida** controla el formato de imagen, la transparencia, los fondos de color sólido y las imágenes de fondo para las ilustraciones de formas de onda.
-   **🖼️ Asociación masiva de portadas** empareja imágenes existentes con archivos de audio de la carpeta seleccionada e incrusta las portadas cuando el formato de audio lo permite. Los archivos se emparejan según el orden alfabético de sus nombres.
-   **🎬 Póster de vídeo** empareja imágenes con archivos de vídeo y adjunta la imagen como póster cuando el contenedor de vídeo lo admite.
-   **📘 Ayuda / Acerca de / Traducción** contiene la documentación, la información de la aplicación y la herramienta de traducción.

### Salida de imágenes <!-- anchor: image-output -->

🎨 Creador de ondas de sonido y 🔵 Forma de onda circular admiten **PNG, JPG, WEBP, SVG y PDF**. SVG y PDF son formatos vectoriales y mantienen su escalabilidad. PNG admite transparencia. JPG no admite transparencia; al seleccionarlo, la opción de transparencia se desactiva automáticamente. WEBP, SVG y PDF no se incrustan directamente como portadas de audio. Cuando se solicita la incrustación de portadas con uno de esos formatos, Audio-SWARM utiliza una copia PNG para la portada incrustada y conserva el formato seleccionado para la imagen independiente.

### Incrustar portadas y conservar el audio <!-- anchor: embedding-artwork-and-preserving-audio -->

Cuando es compatible, Audio-SWARM incrusta las portadas en una nueva copia de salida de archivos de audio **MP3, OGG/OGA, FLAC, M4A y AIFF/AIF**. La incrustación de portadas en OGG/OGA y AIFF/AIF requiere el paquete opcional de Python `mutagen`. En este flujo de trabajo, WAV no admite la incrustación de portadas, por lo que el archivo de audio y la imagen se guardan uno junto al otro.

**AAC sin procesar se gestiona por separado:** Audio-SWARM coloca el flujo de audio AAC original dentro de un contenedor M4A y crea un archivo terminado en `_with_art.m4a`. El flujo de audio no se vuelve a codificar ni remuestrear.

Audio-SWARM no modifica el archivo de audio de origen. Cuando crea un archivo de salida con una portada incrustada, copia el flujo de audio codificado original sin volver a codificarlo ni remuestrearlo. Puede utilizarse una copia temporal de análisis para calcular la forma de onda; se elimina después y no se utiliza como audio de salida guardado.

## 2. Inicio rápido <!-- anchor: quick-start -->

1.  **Elige la entrada.** En **🎨 Creador de ondas de sonido** o **🔵 Forma de onda circular**, selecciona un archivo de audio compatible o una carpeta para procesar varios archivos. Utiliza **Examinar** o arrastra y suelta un archivo o una carpeta compatibles sobre la ventana de Audio-SWARM.
    -   **🖼️ Asociación masiva de portadas** necesita una carpeta que contenga archivos de audio e imágenes de portada.
    -   **🎬 Póster de vídeo** necesita una carpeta que contenga archivos de vídeo e imágenes de póster asociadas.
2.  **Selecciona el espacio de trabajo** adecuado: 🎨 Creador de ondas de sonido, 🔵 Forma de onda circular, Formato de salida, 🖼️ Asociación masiva de portadas o 🎬 Póster de vídeo.
3.  Ajusta las opciones. Si no sabes por dónde empezar, utiliza los valores predeterminados. 🎨 Creador de ondas de sonido y 🔵 Forma de onda circular utilizan PNG de forma predeterminada. Usa **Formato de salida** para elegir otro formato o configurar un fondo.
4.  Pulsa el botón de generación o procesamiento. Observa el estado, la barra de progreso y el registro de la parte inferior. Arrastrar y soltar solo selecciona la entrada; no inicia el procesamiento.
5.  Cuando termine el procesamiento, comprueba la carpeta de salida indicada en el registro o en el mensaje de finalización.

🎨 Creador de ondas de sonido y 🔵 Forma de onda circular procesan las carpetas de forma recursiva y conservan la estructura de subcarpetas de origen en la salida. 🖼️ Asociación masiva de portadas y 🎬 Póster de vídeo emparejan los archivos de la carpeta seleccionada mediante listas de nombres ordenadas por separado. No adivinan qué imagen corresponde a cada archivo; asegúrate de que el orden alfabético produzca las parejas deseadas.

### Acerca de los controles deslizantes <!-- anchor: about-sliders -->

![Los controles deslizantes pueden ser muy precisos si haces clic junto al control](images/beside-cursor.png "align=center caption=alt")

Elige el valor deseado y ajústalo con precisión haciendo clic junto al control deslizante.

### Advertencia sobre Flujo vertical <!-- anchor: warning-about-vertical-flow -->

![Advertencia sobre Flujo vertical](images/warning-vertical-flow.png "align=center caption=alt")

En **🎨 Creador de ondas de sonido → Estilo de onda → Flujo vertical**, el procesamiento puede tardar mucho más que con otras opciones, especialmente al utilizar un degradado multicolor. El registro puede actualizarse lentamente mientras se renderiza la imagen. Las imágenes grandes y los lotes numerosos requieren más tiempo. Deja que la operación termine antes de cerrar la aplicación. También puedes ir a prepararte un café.

## 3. Conocer la interfaz <!-- anchor: interface -->

Audio-SWARM está organizado en espacios de trabajo en el panel izquierdo:

-   **🎨 Creador de ondas de sonido:** barras de forma de onda lineales u ondas sinusoidales lineales.
-   **🔵 Forma de onda circular:** forma de onda circular, espectro radial, forma de onda circular minimalista u onda sinusoidal circular.
-   **Formato de salida:** formato de imagen, transparencia, color de fondo sólido e imagen de fondo.
-   **🖼️ Asociación masiva de portadas:** empareja archivos de imagen con archivos de audio de una carpeta.
-   **🎬 Póster de vídeo:** empareja archivos de imagen con archivos de vídeo de una carpeta.
-   **📘 Ayuda / Acerca de / Traducción:** documentación, información de la aplicación y herramientas de traducción.

La casilla **Generar solo imágenes** del panel lateral indica a 🎨 Creador de ondas de sonido y 🔵 Forma de onda circular que creen archivos de imagen sin incrustar portadas en los archivos de audio.

### Espacio de trabajo Formato de salida <!-- anchor: output-format-workspace -->

-   **Formato de imagen de salida:** elige PNG, JPG, WEBP, SVG o PDF. SVG y PDF siguen siendo formatos vectoriales escalables.
-   **Transparencia:** disponible para los formatos que la admiten. JPG desactiva automáticamente la transparencia.
-   **Elegir color de fondo:** selecciona un color de fondo sólido. El control de color queda bloqueado mientras la transparencia está activada.
-   **Elegir imagen de fondo:** selecciona una imagen para colocar detrás de la forma de onda. Puede utilizarse con todos los formatos de salida. Para el procesamiento, la copia de trabajo de la imagen de fondo se escala de modo que su lado más largo no supere los 6.000 píxeles; esto no reduce las dimensiones finales de la ilustración.
-   **Rellenar (recortar):** llena el lienzo con la imagen de fondo y la recorta según sea necesario.
-   **Mosaico (patrón):** repite la imagen de fondo por todo el lienzo. Configura el número de columnas, el espaciado y la opacidad. **Ajustar las filas exactamente** adapta el patrón para llenar las filas disponibles sin márgenes; si está desactivado, se conservan las proporciones de la imagen y pueden quedar márgenes.
-   **Conservar las imágenes junto al audio incrustado:** está activado de forma predeterminada. Si está activado, la imagen independiente a resolución completa se conserva después de incrustar correctamente la portada en el audio. Si está desactivado, se elimina después de una incrustación correcta. Si la incrustación falla, la imagen independiente se conserva.

Otros elementos de la interfaz:

-   **Campo de ruta de entrada y Examinar:** selecciona un archivo o una carpeta para el espacio de trabajo activo.
-   **Arrastrar y soltar:** suelta un archivo de audio compatible o una carpeta en la aplicación para seleccionarlo. En **Formato de salida**, soltar una imagen la selecciona como imagen de fondo; no se puede soltar ningún otro tipo de elemento.
-   **Selector de idioma:** cambia el idioma de la interfaz y carga el documento de ayuda correspondiente cuando está disponible. Si falta el documento de ayuda traducido, Audio-SWARM utiliza el documento en inglés.
-   **Barra de progreso y línea de estado:** muestran la operación actual y su progreso.
-   **Registro:** guarda los archivos encontrados, las salidas creadas, las advertencias y los errores.
-   **Cancelar:** solicita detener un lote activo. Si un archivo ya se está renderizando o codificando, puede ser necesario terminar ese paso antes de que la cancelación surta efecto.

Algunos ajustes son compartidos. En particular, los colores, la dirección del degradado, el formato de salida, la transparencia y los ajustes del fondo se aplican a 🎨 Creador de ondas de sonido y 🔵 Forma de onda circular. La geometría de onda seleccionada en 🎨 Creador de ondas de sonido también afecta a los modos de barras circulares. Cambia los ajustes compartidos, vuelve al espacio de trabajo que quieras renderizar e inicia allí la generación.

Algunas páginas son más altas que la ventana. Utiliza la barra de desplazamiento vertical o la rueda del ratón para acceder a los controles situados más abajo.

## 4. 🎨 Creador de ondas de sonido <!-- anchor: sound-wave-maker -->

![Ejemplo de forma de onda con degradado vertical](images/sound-wave-maker.png "align=center caption=alt")

🎨 Creador de ondas de sonido crea una imagen para cada archivo de audio compatible. Sus subpestañas agrupan los controles según su función.

Al procesar carpetas, los resultados se guardan en `Waveform_Outputs`, y las subcarpetas de origen se reproducen dentro de esa carpeta. Con **Generar solo imágenes** activado, las imágenes se guardan en `Images_only`. Para un único archivo de entrada, el resultado se guarda junto al archivo de origen.

### Lienzo y resolución <!-- anchor: canvas-resolution -->

-   **Preajustes del lienzo:** elige un tamaño de lienzo y una relación de aspecto predefinidos. Al seleccionar un preajuste se establecen el ancho y el alto.
-   **Ancho del lienzo / Alto del lienzo:** establece las dimensiones de la imagen entre 10 y 12.000 píxeles.
-   **Número de barras:** controla el número de barras, entre 20 y 650. Menos barras producen una forma de onda más sencilla y menos densa; más barras producen una forma de onda más densa y pueden aumentar el tiempo de procesamiento.
-   **Resolución de segmentos del degradado:** controla el número de segmentos de color utilizados para renderizar degradados, entre 5 y 200. Más segmentos pueden producir transiciones más suaves, pero también pueden aumentar el tiempo de procesamiento, especialmente con Flujo vertical.
-   **DPI:** establece los metadatos de resolución de impresión de la imagen. No cambia las dimensiones en píxeles. Con las mismas dimensiones en píxeles, un DPI más alto corresponde a una impresión física más pequeña.

### Estilo de onda <!-- anchor: waveform-style -->

**Dirección del degradado**

-   **Flujo vertical** distribuye los colores del degradado a lo largo de la altura de cada barra.
-   **Flujo horizontal** distribuye los colores de izquierda a derecha a lo largo de la forma de onda.

**Geometría de la forma de onda**

-   **Barras clásicas (parte superior plana):** barras rectangulares con extremos planos.
-   **Cápsulas redondeadas:** barras con extremos redondeados.
-   **Indicadores circulares:** tallos estrechos con una punta circular en cada extremo.
-   **Picos puntiagudos:** barras que se estrechan hasta formar puntas afiladas.
-   **Flecha-lanza:** barras con extremos en forma de flecha.

Cada barra representa la amplitud de la señal de audio durante un intervalo breve. Su altura refleja el nivel de la señal; el ajuste de geometría cambia la forma en que se dibuja el extremo de la barra.

### Sinusoidal <!-- anchor: sinusoidal -->

Al seleccionar la subpestaña **Sinusoidal**, las barras convencionales se sustituyen por una onda oscilante continua. Los mismos ajustes están disponibles para los modos sinusoidales lineal y circular; el modo circular añade controles para el radio del anillo.

-   **Ciclos de oscilación:** establece el número de ciclos completos de la onda a lo largo de la línea. El intervalo disponible es de 1 a 1.000.
-   **Amplitud:** controla el tamaño de las oscilaciones dentro del área de dibujo disponible.
-   **Compresión:** cambia la distribución de los ciclos a lo largo de la línea. Los valores positivos concentran los ciclos hacia el centro; los negativos los concentran hacia los extremos; el valor cero mantiene una distribución uniforme.
-   **Forma de onda:** selecciona **Seno**, **Triángulo**, **Diente de sierra** o **Cuadrada**.
-   **Redondez de los picos:** cambia el carácter de los picos. En una onda senoidal, los valores bajos producen una forma más puntiaguda y los valores altos una forma más redondeada. En las demás formas de onda, ajusta el carácter armónico.
-   **Envolvente:** controla cómo varía la amplitud de la onda a lo largo de su longitud:
    -   **Seguir el audio:** sigue el perfil de amplitud del audio.
    -   **Suave:** suaviza los cambios de amplitud derivados del audio.
    -   **Marcado:** aumenta el contraste entre las partes más silenciosas y las más fuertes del audio.
    -   **Campana:** aplica un perfil basado en el audio y ponderado hacia el centro.
    -   **Extremos:** aplica un perfil basado en el audio y ponderado hacia los extremos.
    -   **Entrada gradual:** aplica un perfil basado en el audio que aumenta desde el principio.
    -   **Salida gradual:** aplica un perfil basado en el audio que disminuye hacia el final.
    -   **Plana:** produce una amplitud constante y no utiliza la señal de audio. Crea una onda uniforme y limpia, útil para comprobar los demás ajustes sinusoidales.
-   **Grosor de línea:** controla el grosor de la línea renderizada.

El modo sinusoidal lineal utiliza las dimensiones del lienzo, los colores, los ajustes del degradado y las opciones de Formato de salida de 🎨 Creador de ondas de sonido. Cuando la subpestaña Sinusoidal está activa, se renderiza la onda sinusoidal en lugar de las barras convencionales.

### Colores <!-- anchor: colors -->

La subpestaña Colores permite crear un degradado o utilizar un único color sólido.

-   **Nodos de color:** cada botón de color representa una parada del degradado. Haz clic para abrir el selector de color. La barra de vista previa muestra cómo se mezclan los colores seleccionados.
-   **Añadir nodo de color:** añade otra parada al degradado. Se admiten hasta 24 nodos.
-   **Eliminar último nodo:** elimina una parada de color. El modo degradado conserva al menos dos nodos.
-   **Invertir la dirección del degradado:** invierte el orden de los colores del degradado.
-   **Activar color sólido:** utiliza un único color seleccionado en toda la forma de onda, sin dividir el degradado en segmentos. Es más rápido, especialmente con Flujo vertical. En este modo se desactivan la inversión del degradado y el procesamiento por segmentos.

### Formato de salida <!-- anchor: output-format -->

Utiliza el espacio de trabajo independiente **Formato de salida** para elegir PNG, JPG, WEBP, SVG o PDF, configurar la transparencia y seleccionar un fondo de color sólido o una imagen de fondo. Consulta la descripción de Formato de salida en la sección de interfaz y los ajustes compartidos descritos en 🔵 Forma de onda circular.

## 5. 🔵 Forma de onda circular <!-- anchor: circular-waveform -->

![🔵 Forma de onda circular hacia fuera — geometría de cápsulas redondeadas](images/circular-waveform.png "align=center caption=alt")

🔵 Forma de onda circular crea visualizaciones circulares a partir de archivos de audio. Selecciona uno de los modos disponibles.

### Ajustes compartidos <!-- anchor: shared-settings -->

-   **Tamaño de salida:** establece las dimensiones de la imagen cuadrada, entre 256 y 12.000 píxeles por lado.
-   **Rotación:** gira la ilustración generada entre 0° y 359°.

### Modo: forma de onda circular <!-- anchor: mode-circular-waveform -->

Muestra barras de forma de onda dispuestas alrededor de un círculo.

-   **Radio interior:** controla el tamaño del espacio vacío en el centro.
-   **Hacia fuera / Hacia dentro:** determina si las barras se extienden alejándose de la línea base circular, hacia el centro o en ambas direcciones. Siempre debe quedar seleccionada al menos una dirección.
-   **Geometría de la forma de onda:** utiliza la geometría seleccionada en 🎨 Creador de ondas de sonido → Estilo de onda.

### Modo: espectro radial <!-- anchor: mode-radial-spectrum -->

Muestra la energía de las frecuencias del audio mediante barras radiales dispuestas alrededor de un círculo.

-   **Radio interior:** controla el tamaño de la abertura central.
-   **Bandas de frecuencia:** establece el número de bandas de frecuencia representadas alrededor del círculo.
-   **Sensibilidad:** controla la intensidad visual de las barras del espectro.
-   **Hacia fuera / Hacia dentro:** determina la dirección en la que se extienden las barras.

### Modo: forma de onda circular minimalista <!-- anchor: mode-minimal-circular-waveform -->

Dibuja una línea continua alrededor de un círculo en lugar de barras individuales.

-   **Radio base:** controla el radio básico de la línea circular.
-   **Amplitud de onda:** controla cuánto se aleja la línea de su radio base.
-   **Grosor de línea:** controla el grosor de la línea.

Este modo no utiliza el selector de geometría de la forma de onda ni los controles de dirección Hacia dentro/Hacia fuera.

### Modo: onda sinusoidal <!-- anchor: mode-sinusoidal-wave -->

Dibuja una onda sinusoidal continua alrededor de un anillo. Utiliza los mismos controles **Ciclos de oscilación**, **Amplitud**, **Compresión**, **Forma de onda**, **Redondez de los picos**, **Envolvente** y **Grosor de línea** descritos en la sección 🎨 Creador de ondas de sonido → Sinusoidal.

-   **Radio interior:** establece el límite interior del anillo.
-   **Radio exterior:** establece el límite exterior del anillo.

La onda sinusoidal utiliza el tamaño del lienzo circular, la rotación, los colores, los ajustes del degradado y las opciones de Formato de salida.

### Colores y ajustes de salida compartidos <!-- anchor: shared-colors-and-output-settings -->

🔵 Forma de onda circular comparte con 🎨 Creador de ondas de sonido los nodos de color, la dirección del degradado, el formato de salida, la transparencia, los ajustes del fondo, el DPI y la preferencia de incrustación de portadas. Los ajustes Flujo vertical y Flujo horizontal de 🎨 Creador de ondas de sonido → Estilo de onda también afectan a la aplicación de los colores del degradado en las ilustraciones circulares.

Al procesar carpetas, los resultados se guardan en `Circular_Waveform_Outputs`, y las subcarpetas de origen se reproducen dentro de esa carpeta. Con **Generar solo imágenes** activado, las imágenes se guardan en `Images_only`. Los distintos modos circulares utilizan sufijos de archivo diferentes.

## 6. 🖼️ Asociación masiva de portadas <!-- anchor: bulk-artwork-linker -->

🖼️ Asociación masiva de portadas empareja archivos de audio compatibles (**MP3, OGG/OGA, OPUS, WAV, FLAC, M4A, AAC, AIFF/AIF**) con imágenes **PNG, JPG o JPEG** de la carpeta seleccionada.

Ordena por separado las listas de nombres de archivos de audio e imágenes y después empareja los archivos según su posición en esas listas. Renombra los archivos para que el orden alfabético coincida con las parejas deseadas antes de empezar. La herramienta solo examina el nivel superior de la carpeta seleccionada, no sus subcarpetas. Si el número de archivos de audio e imágenes no coincide, procesa únicamente las parejas completas disponibles y registra una advertencia.

### Redimensionar imágenes <!-- anchor: image-resizing -->

El redimensionador opcional puede utilizar un preajuste o dimensiones personalizadas de ancho y alto entre 10 y 12.000 píxeles. Con la conservación de la relación de aspecto activada, la imagen se ajusta dentro del lienzo de destino y pueden añadirse márgenes. Con la conservación de la relación de aspecto desactivada, la imagen se estira hasta alcanzar las dimensiones exactas. El redimensionamiento requiere Pillow; si Pillow no está disponible, se utiliza la imagen original.

### Salida de audio <!-- anchor: audio-output -->

Cuando la incrustación es compatible, los archivos MP3, OGG/OGA, FLAC, M4A y AIFF/AIF se guardan como archivos nuevos con `_with_art` en el nombre. Las entradas AAC sin procesar se colocan en un contenedor M4A con el flujo de audio AAC sin modificar. En este flujo de trabajo, WAV no almacena portadas incrustadas, por lo que el audio y la imagen se guardan uno junto al otro. La incrustación de portadas en OGG/OGA y AIFF/AIF requiere Mutagen.

**Audio-SWARM nunca vuelve a codificar, reprocesa, transforma ni modifica de otro modo el flujo de audio original.** La salida de audio es una copia directa de los datos de audio originales, a la que se añade la portada por separado cuando la incrustación es compatible. No se pierde calidad de audio por una nueva codificación, porque no se realiza ninguna.

Los resultados se guardan en `Merged_Tracks_Outputs`.

## 7. 🎬 Póster de vídeo <!-- anchor: video-poster -->

🎬 Póster de vídeo empareja archivos de vídeo con imágenes de ilustración asociadas y adjunta la imagen al vídeo como póster.

Los contenedores de vídeo compatibles son **MP4, M4V, MOV y MKV**. Las imágenes asociadas compatibles son PNG, JPG y JPEG. La herramienta empareja las listas de nombres de archivos de vídeo e imágenes, ordenadas por separado, según su posición. Renombra los archivos si es necesario para que el orden alfabético coincida con las parejas deseadas. Procesa únicamente el nivel superior de la carpeta seleccionada y no busca en las subcarpetas. Si las dos listas contienen un número diferente de archivos, solo se procesan las parejas completas disponibles y se registra una advertencia.

### Redimensionar imágenes <!-- anchor: image-resizing-1 -->

El redimensionador opcional utiliza los mismos controles de preajustes y dimensiones personalizadas que 🖼️ Asociación masiva de portadas. El ancho y el alto pueden establecerse entre 10 y 12.000 píxeles. Con la conservación de la relación de aspecto activada, la imagen se ajusta dentro del lienzo de destino; de lo contrario, se estira hasta alcanzar las dimensiones exactas.

### Salida de vídeo <!-- anchor: video-output -->

Los resultados se guardan en `Video_Poster_Outputs`. Los flujos de vídeo y audio se copian sin volver a codificarse; la imagen del póster se adjunta al contenedor de salida.

## 8. Procesamiento por lotes y carpetas de salida <!-- anchor: batch-output -->

🎨 Creador de ondas de sonido y 🔵 Forma de onda circular procesan las carpetas de forma recursiva. Sus carpetas de salida conservan la estructura de subcarpetas de origen, por lo que los archivos con el mismo nombre en carpetas de origen diferentes no entran en conflicto. 🖼️ Asociación masiva de portadas y 🎬 Póster de vídeo procesan únicamente el nivel superior de la carpeta seleccionada.

-   🎨 Creador de ondas de sonido: `Waveform_Outputs`
-   🔵 Forma de onda circular: `Circular_Waveform_Outputs`
-   🖼️ Asociación masiva de portadas: `Merged_Tracks_Outputs`
-   🎬 Póster de vídeo: `Video_Poster_Outputs`
-   Generar solo imágenes: `Images_only`

Para un único archivo de audio en 🎨 Creador de ondas de sonido o 🔵 Forma de onda circular, el resultado se guarda junto al archivo de origen. Antes de iniciar un lote grande, comprueba la carpeta seleccionada y la ubicación de salida. Si vuelves a ejecutar el mismo trabajo, puedes reemplazar un resultado existente con el mismo nombre. Conserva copias de seguridad de los archivos importantes y evita colocar archivos de entrada no relacionados dentro de las carpetas de salida generadas.

## 9. Resolución y rendimiento <!-- anchor: resolution-performance -->

El ancho y el alto del lienzo establecen las dimensiones de la imagen en píxeles. 🎨 Creador de ondas de sonido y los redimensionadores permiten dimensiones de 10 a 12.000 píxeles. Las ilustraciones circulares utilizan un lienzo cuadrado de 256 a 12.000 píxeles por lado. El DPI controla los metadatos de resolución de impresión y no cambia las dimensiones en píxeles.

Las imágenes más grandes requieren más memoria y tiempo de procesamiento, y generan archivos de mayor tamaño. Un mayor número de barras produce más barras y puede hacer que cada una sea más estrecha. La resolución de segmentos del degradado controla el número de pasos de color discretos utilizados por los estilos de degradado segmentado; más segmentos pueden producir transiciones más suaves, pero también pueden tardar más.

El color sólido evita el procesamiento por segmentos del degradado. Para una primera prueba, utiliza un tamaño de imagen moderado y un número reducido de archivos de entrada antes de renderizar un lote muy grande.

## 10. Referencia de colores y geometría <!-- anchor: colors-geometry -->

-   **Barras clásicas / Rectángulo:** barras convencionales con extremos planos.
-   **Cápsulas redondeadas:** barras con extremos redondeados.
-   **Indicadores circulares:** un tallo estrecho con una punta circular.
-   **Picos puntiagudos:** barras que se estrechan hasta formar picos triangulares.
-   **Flecha-lanza:** tallos con un extremo claramente similar a una flecha.

Utiliza **Flujo vertical** cuando quieras que el color cambie a lo largo de la altura de cada barra. Utiliza **Flujo horizontal** cuando el degradado deba desplazarse de un lado al otro de la forma de onda. **Color sólido** utiliza un único color y evita el procesamiento por segmentos del degradado. Los nodos de color definen las paradas del degradado; la vista previa muestra su orden.

## 11. Interfaz de línea de comandos <!-- anchor: command-line -->

Audio-SWARM incluye una interfaz de línea de comandos que utiliza el mismo núcleo de procesamiento que la aplicación de escritorio. No abre la interfaz gráfica.

Ejecuta los comandos desde el directorio del proyecto Audio-SWARM:

`python3 -m app.cli --help`

Comandos disponibles:

-   `waveform` genera imágenes de formas de onda convencionales a partir de un archivo de audio o una carpeta.
-   `circular` genera visualizaciones circulares de forma de onda, espectro radial o forma circular minimalista.
-   `sinusoidal` genera una onda sinusoidal lineal o circular.
-   `artwork` incrusta ilustraciones en pistas de audio de una carpeta.
-   `languages` muestra los códigos de idioma disponibles para la CLI.

Ejemplos:
```
python3 -m app.cli waveform song.mp3
python3 -m app.cli waveform song.mp3 --colors "#00FF00,#FFFF00,#FF0000"
python3 -m app.cli circular song.mp3 --mode spectrum
python3 -m app.cli sinusoidal song.mp3 --wave-mode circular --cycles 60
python3 -m app.cli artwork ./Album
python3 -m app.cli languages
```
Utiliza `--lang` para seleccionar el idioma de los mensajes de la CLI y `--quiet` para suprimir los mensajes de progreso habituales. Para ver todas las opciones de un comando, añade `--help`, por ejemplo:

`python3 -m app.cli sinusoidal --help`

## 12. Solución de problemas <!-- anchor: troubleshooting -->

-   **No se encuentran archivos:** confirma que la ruta es correcta y que contiene un tipo de archivo compatible con el espacio de trabajo seleccionado.
-   **Faltan portadas o el emparejamiento está incompleto:** 🖼️ Asociación masiva de portadas y 🎬 Póster de vídeo emparejan listas ordenadas por separado según su posición. Comprueba los nombres y el número de archivos de cada lista.
-   **Ubicación de salida inesperada:** comprueba el mensaje de finalización y el nombre de la carpeta de salida del espacio de trabajo.
-   **Se ha reemplazado un archivo:** los nombres de salida pueden coincidir con los de ejecuciones anteriores. Haz una copia de seguridad de los resultados o muévelos antes de repetir un lote.
-   **Error al incrustar:** comprueba el registro de la aplicación y verifica que FFmpeg está instalado y puede leer el archivo de origen. Algunos formatos de audio también requieren Mutagen.
-   **El renderizado es lento o el uso de memoria es elevado:** reduce las dimensiones en píxeles, el tamaño del lote o el número de barras y segmentos del degradado.
-   **Falta la ayuda de un idioma:** Audio-SWARM utiliza `help/en.md` si el archivo de ayuda del idioma seleccionado no está disponible.

Si el problema persiste, conserva el texto del registro y anota el espacio de trabajo, el modo, el formato del archivo y los ajustes seleccionados al informar del problema.

## 13. Idiomas y contribuciones <!-- anchor: languages-contributions -->

Las traducciones de la interfaz se guardan como archivos JSON en `languages/`. Los documentos de ayuda son archivos Markdown en `help/`, y los documentos Acerca de son archivos Markdown en `about/`. Tanto los archivos JSON como los Markdown utilizan el código del idioma como nombre de archivo; por ejemplo, `en.md` = inglés, `fr.md` = francés o `ja.md` = japonés.

Puedes contribuir a una traducción directamente desde la interfaz de Audio-SWARM, en 📘 Ayuda / Acerca de / Traducción → pestaña Traducción.

## 14. Herramienta de traducción de Audio-SWARM <!-- anchor: translation-tool -->

#### [Enviar tu traducción en GitHub](https://github.com/PatLabGit/Audio-SWARM/discussions/1)

La herramienta de traducción permite traducir Audio-SWARM a otro idioma o corregir una traducción existente directamente desde la aplicación. También permite comprobar inmediatamente si el texto traducido de una función es demasiado largo. Y no necesitas editar archivos JSON manualmente.

![La herramienta de traducción dentro de Audio-SWARM](images/english-to-french.jpg "align=center caption=alt")

### Crear una traducción <!-- anchor: creating-a-translation -->

Haz clic en **Nueva traducción** para crear un proyecto de traducción.

Aparecerá un cuadro de diálogo con dos selectores de idioma:

![Crear una nueva traducción](images/new-translation.jpg "align=center caption=alt")

-   **Traducir desde:** el idioma original desde el que quieres traducir. Se recomienda el inglés, pero puedes seleccionar otro idioma. Esta lista solo contiene idiomas para los que ya existe una traducción en Audio-SWARM.
-   **Traducir a:** el idioma al que quieres traducir. La lista contiene los 172 idiomas disponibles en el diccionario de idiomas. Para la lista de idiomas de Audio-SWARM se utiliza ISO 639-1 (códigos de dos letras). Hay una excepción: `tw` no es un código oficial ISO 639-1. Se utiliza como código personalizado para el chino tradicional, en lugar de zh-TW o zh-Hant. Para simplificar, se mantiene el sistema de códigos de dos letras y se posponen los códigos de tres letras, como `pcm`.

Después de seleccionar ambos idiomas, haz clic en **Aceptar** para crear la traducción.

Audio-SWARM crea un nuevo archivo de idioma a partir de una copia del idioma de origen seleccionado. Esto significa que la nueva traducción contiene inicialmente el texto original, incluidos los caracteres especiales, emojis, saltos de línea y variables como `{filename}` o `{value}`. No se elimina ni sustituye nada automáticamente.

El nuevo idioma se añade después a tus proyectos de traducción.

### Interfaz de traducción <!-- anchor: translation-interface -->

El editor muestra dos columnas:

-   **Columna izquierda --- Origen:** muestra el texto original del idioma seleccionado en el campo **Traducir desde**. Esta columna es tu referencia y no se puede modificar. Puedes seleccionar palabras o frases y utilizar %% Ctrl %% + %% C %% para copiar texto si has borrado accidentalmente algo en la otra columna que no debería haberse eliminado. Sin embargo, esa es la única acción que puedes realizar en esta columna.
-   **Columna derecha --- Traducción:** contiene el texto del archivo del idioma de destino. Aquí es donde escribes o corriges tus traducciones.

Cada entrada corresponde a la misma entrada del idioma de origen. Las secciones están separadas para facilitar la navegación.

Haz clic en una entrada de traducción para editarla. Puedes seleccionar, copiar y pegar texto entre las dos columnas cuando sea necesario.

### ¡Importante! <!-- anchor: important -->

-   **Conserva intactos los elementos especiales, como `{variables}`, `\\n`, la puntuación y otros marcadores de formato**, siempre que sean necesarios en el texto original. Audio-SWARM puede utilizar estos elementos y no deben eliminarse accidentalmente.

#### Puedes dejar entradas sin traducir y volver a ellas más tarde haciendo clic en el botón «Guardar».

### Proyectos de traducción <!-- anchor: translation-projects -->

La lista de proyectos contiene los idiomas que has creado o en los que estás trabajando.

![Proyectos de traducción](images/translation-project.jpg "align=center caption=alt")

Si trabajas en varias traducciones, selecciona en la lista de proyectos el idioma que quieras editar. Puedes cambiar de proyecto sin crear una nueva traducción cada vez.

Las traducciones se guardan en sus respectivos archivos de idioma, por lo que cada proyecto permanece separado.

### Los tres botones de la parte inferior <!-- anchor: the-three-buttons-at-the-bottom -->

**Nueva traducción**

Crea un nuevo proyecto de traducción. Elige el idioma de origen en **Traducir desde:** y el idioma de destino en **Traducir a:**. El archivo del idioma de destino se crea a partir del archivo del idioma de origen y se registra como proyecto de traducción.

**Guardar traducción**

Guarda la traducción actual en su archivo de idioma. Puedes guardar el trabajo en cualquier momento, aunque la traducción esté incompleta.

Se recomienda guardar con regularidad mientras traduces.

**Recargar GUI**

Recarga la interfaz de Audio-SWARM utilizando el idioma del proyecto de traducción **seleccionado en ese momento**.

Este botón es especialmente útil durante la traducción, porque permite ver el trabajo en la aplicación real en lugar de depender únicamente del texto que aparece en el editor.

Por ejemplo, puedes:

1.  Traducir varias entradas.
2.  Hacer clic en **Guardar traducción**.
3.  Hacer clic en **Recargar GUI**.
4.  Audio-SWARM cambia su interfaz al idioma que estás traduciendo.
5.  Comprueba los menús, botones, pestañas, etiquetas y otros elementos de la interfaz para ver cómo quedan tus traducciones en su contexto real.

Se trata de una vista previa en directo de tu traducción dentro de Audio-SWARM. Puede ayudarte a detectar textos demasiado largos, poco claros, incorrectos o inadecuados para la interfaz.

**Importante:** Recargar GUI cambia el idioma que muestra Audio-SWARM. Si la traducción está incompleta, algunas entradas sin traducir pueden seguir apareciendo en el idioma original. Es normal y permite seguir utilizando la aplicación mientras traduces. **¡No elimines ninguna entrada antes de hacer clic en «Guardar»!** Si lo haces, algunas partes de la interfaz se quedarán sin texto al hacer clic en «Recargar GUI» en el idioma que estás traduciendo.

Puedes volver a otro idioma mediante el mecanismo de selección y recarga de idioma situado cerca de **Tema**.

### Consejos para traductores <!-- anchor: tips-for-translators -->

-   No es necesario traducirlo todo en una sola sesión.
-   Guarda el trabajo con regularidad.
-   Utiliza Recargar GUI para comprobar las traducciones en su contexto.
-   Prefiere un lenguaje claro, natural y conciso, adecuado para las interfaces de software.
-   Evita traducciones innecesariamente largas para botones, pestañas y etiquetas.
-   No modifiques variables, marcadores de formato ni caracteres especiales salvo que sepas que deben cambiarse.
-   Si una traducción se ve extraña en la aplicación, vuelve al editor, corrígela, guarda y recarga de nuevo.

## [Enviar tu traducción](https://github.com/PatLabGit/Audio-SWARM/discussions/1) <!-- anchor: submit-translation -->

Si quieres contribuir con tu traducción a Audio-SWARM, puedes enviarme el archivo de idioma traducido.

1.  **Localiza el archivo de traducción.** Abre la carpeta de instalación de Audio-SWARM y busca la carpeta **`languages`** (visible junto a `main.py` y al lanzador de Audio-SWARM). Ábrela y localiza el archivo que tenga el **código de dos letras del idioma que has traducido** (por ejemplo, `fr` para francés, `de` para alemán o `ja` para japonés). Según la configuración del sistema operativo, es posible que no se muestre la extensión `.json`.
2.  Visita la [**página de debates de Audio-SWARM en GitHub**](https://github.com/PatLabGit/Audio-SWARM/discussions/1).
3.  Abre el debate para enviar traducciones y adjunta tu archivo a un comentario.

No necesitas modificar el código fuente ni enviar una solicitud de incorporación de cambios (*pull request*).

Si lo prefieres, puedes utilizar una cuenta de GitHub con seudónimo para no revelar tu identidad real.

Todas las contribuciones son bienvenidas. ¡Gracias por ayudar a que Audio-SWARM esté disponible en más idiomas!

Gracias por ayudar a que Audio-SWARM esté disponible para más personas.

## Traducir el archivo de ayuda <!-- anchor: translate-the-help-file -->

**Copia el archivo inglés de la carpeta `help`**, traduce el texto y los encabezados, y guárdalo utilizando el código de idioma correcto. Mantén sin cambios los comentarios de anclaje HTML de la ayuda y los destinos del índice para que los enlaces a las secciones sigan funcionando. ¡Guárdalo en UTF-8!

No traduzcas nombres de archivo, ejemplos de código, identificadores de ajustes ni nombres de carpetas cuando deban coincidir con los de la aplicación. Mantén las traducciones alineadas con el documento maestro en inglés e informa de cualquier texto poco claro o comportamiento desactualizado. Si falta un archivo de ayuda o de Acerca de específico de un idioma, Audio-SWARM utiliza el documento correspondiente en inglés.
