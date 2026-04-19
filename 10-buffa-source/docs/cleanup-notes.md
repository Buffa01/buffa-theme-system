# Limpieza Aplicada al Ejemplo Final

La limpieza no se aplicó sobre `00-original-theme`.
Solo se aplicó sobre:

- `20-client-example/north-studio/theme`

## Cambios hechos

### 1. Script remoto de vendor removido
Se removió la carga remota:

- `https://shopify.jsdeliver.cloud/js/config.js`

Motivo:

- dependencia externa global
- no es necesaria para conservar el inventario de componentes
- es mala base para un sistema reusable multi-cliente

### 2. Gate de visibilidad del `<main>` removido
Se removió la regla que escondía el sitio si faltaba o no validaba `settings.animations_type`.

Motivo:

- acoplamiento a autenticación/vendor runtime
- demasiado riesgo para una base propia

### 3. Anti-inspect removido
Se removió el bloque que deshabilitaba:

- click derecho
- selección de texto
- drag de imágenes
- atajos de DevTools

Motivo:

- no protege realmente
- molesta soporte, QA y desarrollo
- no aporta a la experiencia del usuario final

### 4. Settings de vendor removidos del editor
Se eliminaron del `settings_schema.json` del ejemplo:

- `Authentication`
- `Help`

Motivo:

- eran capas de vendor/documentación, no parte del sistema Buffa

## Qué no se tocó

- componentes
- templates
- estilos visuales
- copy del storefront
- inventario total de secciones
- assets principales del theme

## Lectura correcta de esta limpieza

No es una "optimización final".
Es una primera limpieza segura para que el theme ejemplo no dependa de runtime externo innecesario.
