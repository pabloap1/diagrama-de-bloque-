from converter import EquationToBlockDiagram

# Ecuación simple: una recta (a*x + b)
eq = "a * x + b"
converter = EquationToBlockDiagram(eq)

# Generar ambos formatos
path_dot = converter.convert_to_dot('ecuacion_simple')
path_img = converter.draw_with_matplotlib('ecuacion_simple_nx.png')

print(f"--- Prueba de Ecuación Simple ---")
print(f"Ecuación: {eq}")
print(f"Archivo DOT: {path_dot}")
print(f"Imagen Matplotlib: {path_img}")
print(f"---------------------------------")
