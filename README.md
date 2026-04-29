# Ribbon ARQFI con pyRevit

Extensión de **[pyRevit](https://github.com/pyrevitlabs/pyRevit)** con una pestaña de cinta denominada **ARQFI**, pensada como material de práctica sobre la **API de Autodesk Revit**: transacciones, parámetros, selección y filtros, `FilteredElementCollector`, diálogos (WinForms, Task Dialog), vistas, hojas y anulaciones gráficas, además de enlaces rápidos a documentación útil.

Público habitual: estudiantes y desarrolladores BIM que ya usan pyRevit y quieren tener ejemplos organizados en la cinta de Revit.

## Requisitos

- Autodesk Revit 2022 - 2023 - 2024.
- [pyRevit](https://github.com/pyrevitlabs/pyRevit) correctamente instalado y cargando extensiones locales.

La compatibilidad concreta Revit año / Python (IronPython vs CPython) depende de tu instalación pyRevit; consulta la documentación oficial de pyRevit para tu entorno.

## Instalación

### Si clonas este repositorio (GitHub, etc.)

La extensión **no está en la raíz del repo**: está en **`extensions/learnrevitapi.extension/`** respecto a la carpeta que obtienes al clonar (por ejemplo, si la carpeta se llama `ribbon-pyrevit`, la ruta completa será `ribbon-pyrevit/extensions/learnrevitapi.extension`).

1. Copia **esa** carpeta `learnrevitapi.extension` (o enlázala) al directorio de **extensiones** de pyRevit.
   - Ruta habitual en Windows con el instalador habitual: algo como `%APPDATA%\pyRevit-Master\extensions` (ajusta si usas instalación portable u otra ruta configurada).
2. En Revit: recarga pyRevit o reinicia Revit si no aparece la pestaña nueva.
3. Opcional: en la configuración de pyRevit, puedes añadir como ruta de extensiones el directorio `extensions` de tu clon (en lugar de copiar solo la subcarpeta `.extension`), siempre que pyRevit resuelva correctamente los bundles.

### Sin Git (solo carpeta ZIP o copia manual)

Si tienes solo el contenido de la extensión, sigue los mismos pasos usando la carpeta `learnrevitapi.extension` que tengas a mano.

Deberías ver una nueva pestaña **ARQFI** junto al resto de pestañas de pyRevit y Revit.

Si publicas en otro lado **solo esta extensión** (sin carpeta padre `extensions`), el contenido útil suele ser el directorio que termina en `.extension` como raíz del paquete o como subcarpeta documentada así.

## Estructura del proyecto

```
learnrevitapi.extension/
├── ARQFI.tab/              # pestaña de cinta: paneles, stacks, botones
│   └── ...                 # cada botón lleva habitualmente script.py (+ icon opcional)
└── lib/
    ├── Code/               # scripts de muestra independientes del ribbon
    └── Snippets/           # helpers reutilizables (transacciones, parámetros, etc.)
```

- La organización sigue las convenciones de pyRevit: carpetas con sufijos (`.tab`, `.panel`, `.stack`, `.pushbutton`, …) y ficheros `bundle.yaml` donde aplique para el orden del layout.

## Pestaña ARQFI: paneles y herramientas

Los nombres en Revit coinciden con `__title__` en cada `script.py` (aquí igual que en código).

### Resources

Enlaces y plantillas:

| Enlace o acción                                                                                                                               |
| --------------------------------------------------------------------------------------------------------------------------------------------- |
| Blog [Learn Revit API](https://www.learnrevitapi.com/blog)                                                                                    |
| [Revit API Docs](https://www.revitapidocs.com)                                                                                                |
| [Documentación para desarrolladores de pyRevit](https://www.notion.so/Developer-Docs-2c88f3ecccde422d9504e20b6b9e04f8) (también en la ribbon) |
| Pulldown Templates: ARQFI Template, ARQFI Template_min, ARQFI Dynamo Template                                                                 |

### Buttons

| Herramienta        |
| ------------------ |
| Wall Creator       |
| Ceiling Creator    |
| Override Selection |

### Select

| Herramienta                                                                                             |
| ------------------------------------------------------------------------------------------------------- |
| Selection                                                                                               |
| ISelectionFilter                                                                                        |
| Room Properties                                                                                         |
| Pulldown: Rename Views, Rename Sheets, Walls 2m, Link Inspector, Doors Concrete, Sum Rooms, Level Rooms |

### Parameters

| Herramienta                                                                       |
| --------------------------------------------------------------------------------- |
| Parameters Overviews                                                              |
| Instance and Type Params                                                          |
| Pulldown: Get BuiltInParam, Shared Parameters, Shared Parameters New, Rename Mark |
| Change Wall Levels                                                                |

### Transactions

| Herramienta          |
| -------------------- |
| Supress Warning      |
| Get Elements x Level |

### Collector

| Herramienta          |
| -------------------- |
| FEC Views            |
| Material CompoundSTR |

### InOut

| Herramienta |
| ----------- |
| Task Dialog |
| Win Forms   |
| RPW         |

### Views

| Herramienta                 |
| --------------------------- |
| Create Views                |
| View Family Types           |
| Create Sheets and Viewports |

### Overrides

| Herramienta        |
| ------------------ |
| Graphics Overrides |
| Undo Overrides     |

### New

| Herramienta |
| ----------- |
| Botón Test  |

## Carpeta `lib`

- **`lib/Snippets/`**: utilidades para importar desde tus scripts (`_context_managers.py` gestión de transacciones, `_parameters.py`, `_selection.py`, `_convert.py` conversión entre unidades internas y métricas según año de Revit).
- **`lib/Code/`**: ejemplo tipo lección (`m101_introduction.py`, colocación de tipos de muro y anotaciones), útil como referencia desacoplada de un botón concreto.

## Nota sobre el layout de la pestaña

En `ARQFI.tab/bundle.yaml`, el orden de paneles incluye **Dev**, pero **no existe** una carpeta `Dev.panel` en el proyecto. Eso puede dejar hueco confuso en la cinta hasta que renombres/edites el layout o crees ese panel.

## Uso y responsabilidad

Muchos botones ejecutan **transacciones** y modifican el documento activo (creación de elementos, parámetros, renombrado, etc.). Úsalos antes en una **copia del proyecto** de prueba. El autor original de los scripts no sustituye a una revisión de código en tus entornos de producción.

## Créditos y referencias

- Inspiración y enfoque didáctico: contenido relacionado con [Learn Revit API](https://www.learnrevitapi.com/blog).
- [pyRevit](https://github.com/pyrevitlabs/pyRevit) y su ecosistema.
- Referencia API Revit enlazada en la ribbon ([revitapidocs.com](https://www.revitapidocs.com)).

## Licencia

MIT License. Texto completo en el archivo [`LICENSE`](LICENSE).
