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


A implementação do algoritmo de resolução de Sudoku por backtracking utilizada neste projeto baseia-se em um código publicado por **Callum-pb** em um Gist público no GitHub:

https://gist.github.com/Callum-pb/632724c0cc5aa8334e68aac5965b72b7

O código original apresenta uma versão mínima do solucionador de Sudoku, implementando a técnica clássica de tentativa e erro com recursão.
Nesta adaptação, o algoritmo foi ampliado e reorganizado, incluindo:

- criação de uma função específica para parsing do Sudoku a partir de texto (parse_sudoku),
- implementação de uma rotina de impressão formatada (print_sudoku) com separadores por bloco,
- separação clara entre as etapas de busca de células vazias (find_empty) e validação de movimentos (is_valid),
- ajustes na abordagem recursiva para facilitar leitura e manutenção,
- melhorias gerais de estrutura, legibilidade e modularização.

Código original por: **Callum-pb — GitHub Gist**.
