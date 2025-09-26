# POC — Fast Prompting para AegisSec (Texto→Texto + Texto→Imagen)

## Problema
Los equipos pequeños de ciberseguridad (p.ej., AegisSec) necesitan producir rápido piezas de comunicación consistentes (posts, banners, portadas de reportes) y mensajes ejecutivos sin depender siempre de un diseñador/redactor.

## Solución (POC)
Una **Jupyter Notebook** única que, a partir de un brief mínimo, genere:
- **Copy** en español (titular, subtítulo, CTAs, hashtags, one-liner) usando **texto→texto**.
- **Prompts visuales** y **variantes de imágenes** coherentes con la marca usando **texto→imagen**.
- **Ciclo de auto-crítica y refinamiento** (re-prompteo si la calidad cae).
- **Export** de salidas (JSON + PNGs) a `imgs/exports/`.

## Por qué dos modelos
- **Texto→texto**: estandariza tono y estructura, y devuelve JSON reutilizable.
- **Texto→imagen**: acelera la creación de visuales coherentes con la paleta de AegisSec.
Ambos se orquestan con **fast prompting**: rol explícito, restricciones, few-shot, salidas estructuradas, negative prompts y bucles de mejora.

## Requisitos
- Python 3.10+
- Archivo `.env` con `OPENAI_API_KEY` (clave de OpenAI)
- Paquetes:
  ```bash
  pip install openai python-dotenv pillow
  ```

## Cómo usar
1. Crear `.env` con:
   ```
   OPENAI_API_KEY=tu_clave_aqui
   ```
2. Abrir `POC_FastPrompting_AegisSec.ipynb` y ejecutar las celdas en orden:
   - **Setup**
   - **Brief**
   - **Texto→Texto**
   - **Texto→Imagen**
   - **Auto-crítica / Refinamiento**
   - **Export & Métricas**
3. Ver resultados en `imgs/exports/` y `imgs/samples/` (si copiaste ejemplos), además de `imgs/exports/copy.json`.

## Técnicas de Fast Prompting aplicadas
- Rol + objetivo + restricciones (anti-FUD, tono, longitud).
- Delimitadores y secciones `[OBJETIVO][PÚBLICO][ESTILO]…`.
- Few-shot breve.
- Salida **JSON** validada.
- Auto-crítica con umbral y re-prompteo.
- Negative prompts + paleta.

## Limitaciones
- Logos de terceros y datos reales: revisar manualmente.
- Alineación exacta de identidad visual avanzada puede requerir iteraciones.

## Estructura de carpetas
```
.
├─ POC_FastPrompting_AegisSec.ipynb
├─ imgs/
│  ├─ samples/     # salidas de ejemplo (copiadas del repo anterior si existían)
│  └─ exports/     # salidas nuevas (PNGs + copy.json)
├─ prompts/
│  ├─ text_branding_v1.md
│  └─ image_branding_v1.md
├─ utils/
│  └─ io.py
└─ README.md
```

## Licencia
Uso académico/educativo.
