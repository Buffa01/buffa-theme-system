# Buffa Theme Architecture

Esta carpeta no toca el `.zip` original. Quedó separada en tres niveles:

- `00-original-theme/`: copia limpia del theme extraído directo del zip.
- `10-buffa-source/`: estructura de trabajo dividida en `core`, `components`, `presets` y `manifests`.
- `20-client-example/`: ejemplo de theme final deployable para un cliente ficticio.

Script de generación:

- `scripts/build_architecture.py`

Si querés regenerar todo desde cero:

```bash
python3 /Users/nicolasmartinbuffa/Downloads/BuffaAgency-architecture/scripts/build_architecture.py
```
