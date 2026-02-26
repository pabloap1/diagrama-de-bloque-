import sympy
from graphviz import Digraph
import networkx as nx
import matplotlib.pyplot as plt

class EquationToBlockDiagram:
    def __init__(self, equation_str):
        self.equation_str = equation_str
        self.expr = sympy.sympify(equation_str)
        self.dot = Digraph(comment='Block Diagram', format='png')
        self.dot.attr(rankdir='LR')
        self.G = nx.DiGraph()
        self.node_count = 0
        self.labels = {}

    def _get_node_name(self):
        name = f'node_{self.node_count}'
        self.node_count += 1
        return name

    def convert_to_dot(self, output_path='block_diagram'):
        """Genera el archivo .dot y trata de renderizar con Graphviz."""
        try:
            self.node_count = 0
            final_node = self._process_node_dot(self.expr)
            out_node = self._get_node_name()
            self.dot.node(out_node, 'Output', shape='none')
            self.dot.edge(final_node, out_node)
            
            with open(f"{output_path}.dot", 'w', encoding='utf-8') as f:
                f.write(self.dot.source)
            
            self.dot.render(output_path, view=False, cleanup=True)
            return f"{output_path}.png"
        except Exception as e:
            return f"{output_path}.dot"

    def draw_with_matplotlib(self, output_path='diagrama_nx.png'):
        """Dibuja el diagrama usando Matplotlib (no requiere Graphviz instalado)."""
        self.node_count = 0
        self.G.clear()
        self.labels = {}
        
        final_node = self._process_node_nx(self.expr)
        out_node = self._get_node_name()
        self.G.add_edge(final_node, out_node)
        self.labels[out_node] = 'Output'
        
        plt.figure(figsize=(10, 6))
        pos = nx.shell_layout(self.G) # O spring_layout, spectral_layout
        nx.draw(self.G, pos, labels=self.labels, with_labels=True, 
                node_size=2000, node_color="skyblue", font_size=10, 
                font_weight="bold", arrows=True)
        
        plt.title(f"Diagrama de Bloques: {self.equation_str}")
        plt.savefig(output_path)
        plt.close()
        return output_path

    def _process_node_dot(self, node):
        node_name = self._get_node_name()
        if isinstance(node, sympy.Symbol):
            self.dot.node(node_name, str(node), shape='ellipse', color='lightblue', style='filled')
            return node_name
        if isinstance(node, (sympy.Integer, sympy.Float, sympy.Number)):
            self.dot.node(node_name, str(node), shape='none')
            return node_name

        label = '+' if isinstance(node, sympy.Add) else ('×' if isinstance(node, sympy.Mul) else ('^' if isinstance(node, sympy.Pow) else str(node.func.__name__ if hasattr(node, 'func') else node)))
        shape = 'circle' if isinstance(node, sympy.Add) else 'box'
        color = 'lightgrey'
        
        # Color especial para funciones (trigonométricas, etc.)
        if hasattr(node, 'func') and not isinstance(node, (sympy.Add, sympy.Mul, sympy.Pow)):
            color = 'cyan'
            
        self.dot.node(node_name, label, shape=shape, style='filled', color=color)
        
        for arg in node.args:
            child_name = self._process_node_dot(arg)
            self.dot.edge(child_name, node_name)
        return node_name

    def _process_node_nx(self, node):
        node_name = self._get_node_name()
        self.G.add_node(node_name)
        
        if isinstance(node, sympy.Symbol):
            self.labels[node_name] = str(node)
            return node_name
        if isinstance(node, (sympy.Integer, sympy.Float, sympy.Number)):
            self.labels[node_name] = str(node)
            return node_name

        label = '+' if isinstance(node, sympy.Add) else ('*' if isinstance(node, sympy.Mul) else ('^' if isinstance(node, sympy.Pow) else str(node.func.__name__ if hasattr(node, 'func') else node)))
        self.labels[node_name] = label
        
        for arg in node.args:
            child_name = self._process_node_nx(arg)
            self.G.add_edge(child_name, node_name)
        return node_name

if __name__ == "__main__":
    ecuacion = input("Introduce la ecuación (ej: a*x**2 + b*x + c): ") or "a*x**2 + b*x + c"
    converter = EquationToBlockDiagram(ecuacion)
    
    # Intento 1: Graphviz
    res_dot = converter.convert_to_dot('diagrama_graphviz')
    print(f"Archivo DOT generado: {res_dot}")
    
    # Intento 2: Matplotlib (Universal)
    res_nx = converter.draw_with_matplotlib('diagrama_matplotlib.png')
    print(f"Imagen generada con Matplotlib: {res_nx}")
