# North Studio Example

Este ejemplo representa cómo quedaría un cliente ficticio desplegable sin tocar el zip original.

## Contenido

- `theme/`: theme Shopify completo, listo para probar o comprimir
- `preset.json`: preset de referencia usado para pensar el proyecto

## Importante

Este ejemplo:

- mantiene todos los componentes del theme
- no borra inventario
- solo limpia dependencias globales y runtime no esenciales

## Para comprimirlo

```bash
cd /Users/nicolasmartinbuffa/Downloads/BuffaAgency-architecture/20-client-example/north-studio/theme
zip -rq /Users/nicolasmartinbuffa/Downloads/north-studio-theme.zip . -x '*.DS_Store'
```
