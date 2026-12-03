# 🎯 Misión Dirección — Edición Visual Interactiva

[![Windows](https://img.shields.io/badge/Plataforma-Windows%20x64-00a8e8?logo=windows)](https://github.com/NerioARH/mision-direccion/releases)
[![Python](https://img.shields.io/badge/Python-3.14-0b2545?logo=python)](https://www.python.org/)
[![HTML5 / CSS3 / JS](https://img.shields.io/badge/Frontend-HTML5%20%7C%20CSS3%20%7C%20JS-e31e24?logo=html5)](https://nerioarh.github.io/mision-direccion/)
[![Licencia](https://img.shields.io/badge/Licencia-MIT-green)](LICENSE)

Juego didáctico de memoria y dinamización grupal diseñado para la materia **Teoría Administrativa**, centrado en situaciones prácticas y conceptos de la **etapa de Dirección**.

Completamente rediseñado con una identidad visual ejecutiva **Azul Marino, Cian y Rojo Carmesí**, optimizado tanto para **proyectores en salón de clases** (mediante ejecutable `.exe` o navegador) como para **teléfonos móviles** (en formato vertical y horizontal).

---

## 📥 Descarga Rápida (.EXE para Windows)

Descarga el ejecutable independiente actualizado con las nuevas ilustraciones (no requiere instalar Python ni dependencias):

👉 **[Descargar MisionDireccion.exe (Última Versión)](https://github.com/NerioARH/mision-direccion/releases/latest/download/MisionDireccion.exe)**

---

## 🌐 Jugar en Línea (PC, Tablet y Teléfono)

Abre el juego directamente en tu navegador web sin descargas:

👉 **[Jugar Misión Dirección en GitHub Pages](https://nerioarh.github.io/mision-direccion/)**

---

## 🕹️ Características de la Edición Visual

1. **20 Barajas Puramente Visuales (10 Parejas):**
   - Cada carta muestra únicamente la **ilustración limpia a pantalla completa** sin textos ni pistas en su cara frontal.
   - El reverso mantiene el emblema oficial **Misión Dirección** en azul marino, estrella carmesí y borde cian.
2. **Competencia por Equipos (Equipo A vs. Equipo B):**
   - **Equipo A (Cian)** y **Equipo B (Rojo)** compiten por turnos con marcadores luminosos e identificadores visuales de acierto (`✓`).
   - **Temporizador Dinámico:** 10 segundos para elegir la primera carta y 5 segundos completos para localizar su pareja.
3. **MOMENTO RETO:**
   - Cada pareja encontrada suma 1 punto y despliega la pantalla **MOMENTO RETO** para realizar la dinámica presencial antes de continuar.
4. **Reto Final del Ganador:**
   - Al completar las 10 parejas, la pantalla de victoria anuncia al equipo ganador y proclama el reto final al equipo contrario.
5. **100% Adaptado a Teléfonos:**
   - **Vertical:** Cuadrícula compacta de **4 × 5** que muestra las 20 cartas en una sola vista sin desplazamiento.
   - **Horizontal:** Modo panorámico automático **5 × 4**.

---

## 💻 Ejecución y Compilación Local

### Requisitos
- **Python 3.10+** (probado en Python 3.14) y **Pillow** (para regenerar activos o ícono).
- **pywebview** para la ventana nativa de escritorio (usa Microsoft Edge WebView2 en Windows).

```bash
pip install pywebview pillow pyinstaller
python app.py
```

### Recompilar el `.EXE`
```bash
pyinstaller --noconfirm MisionDireccion.spec
```

---

## 📁 Estructura del Proyecto

```text
mision-direccion/
├── assets/cards/           # Las 10 ilustraciones oficiales optimizadas en WebP
├── app.py                  # Wrapper nativo de escritorio con WebView2
├── index.html              # Aplicación web autocontenida (PC y Móvil)
├── concepts.js             # Catálogo de las 10 parejas visuales
├── generate_icon.py        # Generador del icono ejecutivo icon.ico
├── icon.ico                # Icono multirresolución de la aplicación
├── MisionDireccion.spec    # Configuración de compilación PyInstaller
└── README.md               # Documentación del proyecto
```

---

## 📄 Licencia

Proyecto bajo Licencia **MIT**. Libre para uso académico, docente y recreativo.
