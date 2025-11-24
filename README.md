## Referência do Código Original

A implementação do algoritmo DSATUR utilizada neste projeto baseia-se no código desenvolvido por **Akash Jha**, publicado no portal _GeeksforGeeks_:

https://www.geeksforgeeks.org/dsa/dsatur-algorithm-for-graph-coloring/

O código original foi elaborado para grafos genéricos com uso de fila de prioridade (heap).  
Nesta adaptação, ele foi especializado para resolver o Sudoku clássico, incluindo:

- modelagem do tabuleiro como grafo de 81 vértices,
- tratamento das pistas iniciais como cores fixas,
- limitação das cores aos dígitos de 1 a 9,
- simplificação das estruturas e remoção de classes auxiliares,
- reimplementação da escolha do vértice com maior saturação.

Código original por: **Akash Jha — GeeksforGeeks**.
