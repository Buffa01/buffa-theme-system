# Arquitectura Generada

## Estructura

```text
10-buffa-source/
├── core/
│   └── shopify-foundation/
├── components/
│   └── sections/
├── manifests/
├── presets/
└── docs/
```

## Qué es cada parte

### `core/shopify-foundation`
Base estable del theme. Acá quedó copiado lo que normalmente define el runtime completo de Shopify:

- `assets/`
- `config/`
- `layout/`
- `locales/`
- `snippets/`
- `templates/`
- `sections/` solo con secciones clasificadas como núcleo del storefront

La lógica de esta carpeta es: "si mañana armás una base Buffa seria, esta es la capa que debería ser la más estable y la menos cambiante".

### `components/sections`
Cada sección opcional quedó en su propia carpeta.

Ejemplo:

```text
components/sections/comparison-table/
├── comparison-table.liquid
└── meta.json
```

`meta.json` incluye:

- `section_type`
- `source`
- `schema_name`
- `vendor`
- `family`
- `template_usage`
- `is_core`

La lógica es: no se borró ningún componente, pero ahora están inventariados y divididos como librería.

### `manifests`
Inventario generado automáticamente.

- `core-sections.json`: secciones consideradas foundation/core
- `optional-sections.json`: secciones consideradas opcionales
- `cleanup-report.json`: resumen de limpieza aplicada al ejemplo final

### `presets`
No son deploys todavía. Son combinaciones de referencia para distintos tipos de proyecto:

- `services-agency`
- `catalog-mode`
- `ecommerce-base`

Sirven para pensar qué set de componentes debería activarse o priorizarse según el proyecto.

## Criterio de clasificación usado

### Secciones `core`
Entraron como `core` las que sostienen shell y flujos base:

- `header`
- `footer`
- `announcement-bar`
- `predictive-search`
- `pickup-availability`
- `main-*`
- bloques/cart shells

### Secciones `components`
Entraron como opcionales:

- todas las `sp-*`
- todas las `ss-*`
- secciones visuales/comerciales no imprescindibles para el runtime base

## Conteo actual

- `core sections`: 38
- `optional sections`: 230

## Qué no hice

- no borré componentes
- no cambié templates para eliminar inventario
- no rehíce Liquid interno de las secciones
- no intenté modularizar snippets/JS asset por asset porque eso ya sería un refactor de producto, no una primera separación de arquitectura
