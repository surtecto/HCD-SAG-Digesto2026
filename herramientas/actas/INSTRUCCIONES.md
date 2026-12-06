# Actas históricas 1870-1895 — cómo se transcribe y se publica cada tanda

Este documento es el método de trabajo de la sección «Actas históricas» del Digesto Gilense.
Lo sigue la tarea programada nocturna y cualquiera que continúe el trabajo a mano.

## Qué hay en el repositorio

| Ruta | Qué es |
|---|---|
| `actas/fotos/HHMMSS.jpg` | Copia a 2.000 px de cada foto del 16/10/2012 (el id es la hora de la toma). Los originales están en la computadora de Juan y no se tocan. |
| `actas/manifest.json` | Inventario: `libros` y `fotos` (id, libro, tipo, foja, estado). Estados: `pendiente`, `parcial`, `transcripta`, `sin texto`. |
| `actas/datos.json` | Las actas ya transcriptas. Es la única fuente del contenido. |
| `actas/viejas.json` | Las 72 piezas `ACTA-nnn` de la versión anterior (título con su fecha). |
| `herramientas/actas/pendientes.py` | Dice cuánto falta y cuáles son las próximas fojas. |
| `herramientas/actas/recortes.py` | Recortes con realce para leer una foja; `--zona` amplía; `--marcas` dibuja inicio y fin. |
| `herramientas/actas/armar.py` | Controla los datos y genera `actas-historicas.html` y `digesto-actas.js`. |
| `herramientas/aplicar_actas_index.py` | Conecta `index.html` con la capa (ya aplicado; sólo se repite si se regenera el índice). |

No se edita a mano `actas-historicas.html` ni `digesto-actas.js`: los escribe `armar.py`.
No se toca `index.html`, `decretos.html`, `autoridades.html` ni nada fuera de `actas/` y de esos dos archivos generados.

## Una tanda, paso a paso

1. `python herramientas/actas/pendientes.py 16` → las próximas fojas. Orden: libro de 1881, copiador, libro posterior.
   Si dice que no quedan pendientes, el trabajo terminó (ver «Cierre»).
2. Por cada foja: `python herramientas/actas/recortes.py <id>` y leer las tres franjas con la herramienta de lectura de imágenes.
   Para una palabra dudosa, una sola ampliación con `--zona y0 y1 x0 x1`. No releer la misma foja entera.
3. Leer el número de foja impreso en la esquina y anotarlo en el manifest (`foja`).
4. Transcribir (reglas abajo) y sumar las actas a `actas/datos.json`.
5. Marcar en el manifest cada foto terminada como `transcripta`. Si la parte baja de la última foja pertenece a un acta
   que todavía no se transcribió, esa foto queda `parcial` y es la primera de la tanda siguiente.
6. **Terminar siempre en un fin de acta.** Si al llegar a la foja 16 hay un acta abierta, seguir hasta donde termina
   (como mucho 4 fojas más). Si aun así no termina, publicarla con `"completa": false` y continuarla la vez siguiente
   agregándole tramos.
7. Verificar las marcas de las fojas donde empieza o termina un acta: `python herramientas/actas/recortes.py <id> --marcas`
   y mirar la imagen. La línea verde va justo encima del encabezado (y de la lista del margen); la roja, justo debajo de la firma.
8. Actualizar en `actas/manifest.json` el resumen del libro en curso (`temas`, cinco a siete renglones con lo más importante
   que trata): corregir o reemplazar lo que la transcripción nueva confirme, desmienta o agregue. `temas_fuente` pasa de
   `anterior` a `mixta` mientras el libro está en curso y a `cotejada` cuando todas sus fojas están transcriptas.
   La imagen de portada de cada libro (`portada`, `pie`) ya está hecha y no se toca.
9. `python herramientas/actas/armar.py`. Si informa errores, corregirlos. No publicar con errores.
10. Publicar:
   ```
   git add actas/datos.json actas/manifest.json actas-historicas.html digesto-actas.js
   git commit -m "Actas históricas: fojas N a M del <libro> (k actas)"
   git pull --rebase origin main
   git push origin HEAD:main
   ```
   El sitio (GitHub Pages) se actualiza solo desde `main`. Otra automatización publica a las 07:17: por eso el `pull --rebase`.

## Reglas de transcripción (paleográfica)

- Se copia lo escrito, no lo que hoy se escribiría: ortografía, mayúsculas, puntuación, repeticiones y **corte de renglón** del original.
  Cada renglón del manuscrito es un elemento de `lineas`.
- Abreviaturas sin desarrollar (`Sr.`, `Dn.`, `Mª.`, `m/c`, `p.m.`); las letras voladas se bajan al renglón.
- La tilde sólo donde se ve. No agregar tildes modernas ni quitarlas: `á`, `fué`, `dió` van si están.
- **Nada se inventa.** Lo que no se lee se marca; no se completa por contexto sin avisar.
- Lectura dudosa: `⟦lectura|aclaración⟧`. La aclaración da la alternativa (`¿Regal?`) o la causa (`final del renglón tapado por una mancha`).
  Ilegible: `⟦[…]|palabra que no se lee⟧`.
- Material: `[rúbrica]`, `[sello: MUNICIPALIDAD DE SAN ANDRES DE GILES]`, `[tachado: …]`, `[interlineado: …]`, cada uno en su renglón o en su lugar.
- Nota de edición: `[[texto]]` (por ejemplo, `[[El acta continúa en una foja sin fotografía.]]`).
- La lista de asistentes escrita al margen va en `margen`, un elemento por renglón.
- Cuentas: copiar las cifras como están y **comprobar que las partidas sumen el total**. Si no suman, releer; si sigue sin sumar, dejarlo y decirlo en una nota de edición.
- Nombres propios: comparar con las apariciones anteriores del mismo nombre en `datos.json` antes de decidir una lectura.
- Hojas apaisadas o escritas en cruz (copiador): transcribir cada sentido por separado e indicarlo con una nota de edición.

## Forma de un acta en `datos.json`

```json
{
 "id": "1881-11-08",                      // fecha ISO; si hay dos el mismo día: "1881-11-08-b". Sin fecha cierta: "1883-00-00-f27"
 "libro": "libro1881",                    // libro1870 | libro1881 | copiador | libro-posterior
 "titulo": "Sesión extraordinaria del 8 de noviembre de 1881",
 "fecha": "8 de noviembre de 1881",
 "anio": 1881,
 "clase": "Sesión extraordinaria",        // Sesión ordinaria | Sesión extraordinaria | Correspondencia oficial | Ordenanza | …
 "autoridad": "Pres. Juan Silva",         // quien preside o firma, como figura en el acta
 "asistentes": "Presidente: … Municipales: … Secretario: …",
 "reemplaza": "ACTA-0NN",                 // pieza vieja de la misma fecha (ver viejas.json) o null
 "absorbe": ["ACTA-0MM"],                 // opcional: otras piezas viejas cuyo contenido queda dentro de esta acta
 "completa": true,
 "regesto": "Resumen neutro de lo tratado, en dos a cinco oraciones.",
 "critica": "<p>…</p><p>…</p><p class=\"contra\">…</p>",
 "tramos": [
  {"foto": "090608", "foja": 1, "y0": 0.06, "y1": 1.0, "margen": ["Presidente", "Sr. Silva"], "lineas": ["Sesion Estraordinaria", "En San Andres de Giles á ocho de Noviem"]}
 ]
}
```

- `y0` e `y1` son fracciones del alto de la foto (0 arriba, 1 abajo): dónde empieza y dónde termina **esta** acta en esa foja.
  Si el acta viene de la foja anterior, `y0` es 0; si sigue en la siguiente, `y1` es 1. Las franjas de `recortes.py` informan qué
  tramo de la foja cubren: con eso se calcula la posición de un renglón.
- En el copiador, cada nota u oficio (fecha, destinatario, texto, firma) es una unidad con `clase` «Correspondencia oficial».
- `reemplaza`: buscar en `actas/viejas.json` la pieza cuyo título tenga la misma fecha. Una pieza vieja que junta varias notas
  («10 a 13 de Febrero de 1884») se asigna con `reemplaza` a la primera unidad nueva y con `absorbe` no hace falta repetirla.
  Las piezas viejas que no correspondan a ninguna foto quedan como están: el sitio las muestra con la etiqueta «sin cotejar».

## Regesto y lectura crítica

- **Regesto:** resumen neutro y completo de lo tratado. Sin adjetivos ni interpretación.
- **Lectura crítica:** tres párrafos breves en HTML.
  - Los dos primeros leen el acta desde una mirada nacional y revisionista, atenta al contexto de la fecha: el municipio como
    comunidad de vecinos y su reducción a oficina delegada; la dependencia de la Provincia; el ferrocarril y el puerto; la tierra
    pública y el ejido; «civilización» frente a costumbres criollas, hispánicas y católicas; la deuda; la escuela.
  - El tercero lleva `class="contra"` y cuestiona esa lectura: lo que el documento no dice, lo que puede leerse al revés,
    una pregunta abierta. Sin rótulo.
  - **No se nombra a ningún autor ni al marco** («Rosa», «revisionismo», «este marco», «leída con…»). La bibliografía va una sola
    vez, en la nota final de la página, y ya está escrita en `armar.py`. `armar.py` rechaza una crítica que los nombre.
  - No se citan frases de libros. No se afirma un hecho de contexto del que no se tenga certeza: mejor callarlo.
  - Citar entre comillas angulares sólo palabras que estén en la transcripción.
  - Redacción impersonal, sin primera persona, sin aludir a cómo se hizo el trabajo.

## Gasto

Una tanda son 16 fojas. Tres recortes por foja, una ampliación sólo si hace falta. No abrir `index.html` (18 MB) ni `decretos.html`.
No rehacer actas ya publicadas salvo error comprobado.

## Cierre

Cuando `pendientes.py` informa que no quedan fojas: correr `armar.py`, publicar, y dejar dicho en el informe final que la
transcripción terminó, cuántas piezas viejas quedaron «sin cotejar» (no tienen foto) y que la tarea programada ya puede darse de baja.
