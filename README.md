# PUMA × Universidad Católica — Camiseta 2027 · Dashboard de resultados PR

Dashboard estático elaborado por ALTA Comunicación para PUMA Chile.

- `index.html`: el dashboard, con los datos incrustados.
- `data/clipping.json`: notas o contenidos de la Grilla de Clipping de PUMA (campaña LANZAMIENTO NUEVA CAMISETA UC 2027).
- `data/comments.json`: comentarios públicos clasificados por sentimiento y tema (sin nombres de usuario).
- `img/`: logos de PUMA, UC y ALTA.

Para actualizar: edita los JSON, ejecuta `python3 tools/build.py` y haz push. Vercel publica automáticamente.
