# Equation to Block Diagram Converter

Este proyecto transforma ecuaciones matemáticas escritas en Python/SymPy en representaciones visuales de diagramas de bloques.

## Características
- Soporta operaciones aritméticas básicas (`+`, `-`, `*`, `/`, `**`).
- Soporta funciones trigonométricas y matemáticas (`sin`, `cos`, `tan`, `log`, `exp`).
- Genera diagramas en dos formatos:
  - **Matplotlib/NetworkX**: Previsualización rápida sin dependencias externas.
  - **Graphviz (DOT)**: Diagramas de alta calidad profesional.

## Instalación

1. Clona el repositorio:
   ```bash
   git clone https://github.com/TU_USUARIO/equation_to_block_diagram.git
   cd equation_to_block_diagram
   ```

2. Instala las dependencias:
   ```bash
   pip install -r requirements.txt
   ```

3. (Opcional) Instala [Graphviz](https://graphviz.org/download/) si deseas generar archivos PNG con la estética clásica de bloques.

## Uso

Ejecuta el script principal:
```bash
python converter.py
```
E introduce tu ecuación cuando se te solicite. Ejemplo: `sin(x) * 2 + cos(y)`.

## Ejemplo de Diagrama
El sistema descompone la ecuación en nodos de operación (bloques) y flujos de señales (flechas).
