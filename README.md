Clínica Vida+ — Sistema de Cadastro e Gerenciamento de Pacientes

🎯Sobre o projeto
---

O Clínica Vida+ é um sistema desenvolvido em Python para cadastro e gerenciamento de pacientes, com funcionalidades de organização, consulta e análise de informações.

O projeto utiliza Programação Orientada a Objetos (POO), estruturas de dados, validação de entradas e lógica de programação, buscando manter o código organizado e facilitar a manutenção.

📅Planejamento do projeto
---

O planejamento foi organizado no Trello, utilizando uma estrutura baseada na metodologia Scrum.

As atividades foram distribuídas entre backlog, sprint atual, tarefas em andamento e tarefas concluídas, permitindo acompanhar as etapas de desenvolvimento e organizar o progresso do projeto.

!["Planejamento do projeto no Trello"](assets/trello.png)

📄Documentação
---

A documentação foi organizada no Notion, reunindo informações sobre o planejamento, as etapas de desenvolvimento, as ferramentas utilizadas e os resultados alcançados.

Esse espaço permite consultar o processo de construção do projeto e manter suas informações centralizadas.

!["Documentação do projeto no Notion"](assets/documentacao_notion.png)

Documentação completa: "Acessar documentação no Notion" (https://app.notion.com/p/Projeto-Integrado-Cl-nica-Vida-42564658efe8807da6e6fc32a9deb9d4?source=copy_link)

🔢Algoritmo FIFO — Gerenciamento de fila
---

Foi desenvolvido um algoritmo em Portugol para simular o gerenciamento de uma fila de pacientes, utilizando o conceito FIFO (First In, First Out), no qual o primeiro elemento a entrar é também o primeiro a sair.

O algoritmo realiza o cadastro de três pacientes, solicita nome e CPF, remove o primeiro elemento da fila e apresenta a fila atualizada.

!["Implementação do algoritmo FIFO"](assets/algoritmo_fifo.png)

Código-fonte: "Acessar algoritmo no Portugol Webstudio" (https://portugol.dev/#share=0czdx8a)

🧩Modelagem de sistemas — UML
---

Foi elaborado um diagrama de casos de uso utilizando o Visual Paradigm para representar as principais interações entre os usuários e o sistema.

O diagrama apresenta dois atores, Secretária e Médico, e sete casos de uso:

- Cadastrar paciente.
- Agendar consulta.
- Verificar cadastro do paciente.
- Confirmar consulta.
- Cancelar consulta.
- Gerar receita.
- Imprimir receita.

Também foram utilizados relacionamentos de associação e inclusão ("include") para representar as interações e dependências entre as funcionalidades.

!["Diagrama de casos de uso UML"](assets/Diagrama_Casos_De_Uso_UML_Imagem.png)

💻Desenvolvimento do sistema — Python
---

O sistema foi desenvolvido utilizando Programação Orientada a Objetos (POO), com duas classes principais: "Paciente" e "SistemaClinica".

A classe "Paciente" representa os registros individuais e organiza atributos como ID, nome, idade e telefone.

A classe "SistemaClinica" concentra as operações de gerenciamento dos pacientes, incluindo cadastro, listagem, busca e consulta de estatísticas.

O sistema também utiliza listas e dicionários para armazenar e organizar os dados, além de validações para tratar entradas inválidas.

!["Código-fonte do sistema em Python"](assets/codigo_python.png)

🧮Lógica proposicional e análise de cenário
---

Foi utilizada lógica proposicional para representar condições relacionadas ao funcionamento dos atendimentos da Clínica Vida+.

Foram definidas quatro proposições:

- A: Consulta agendada.
- B: Documentação em conformidade.
- C: Médico disponível.
- D: Pagamentos em dia.

A partir dessas condições, foram elaboradas duas expressões lógicas:

Atendimento normal:

"(A ∧ B ∧ C) ∨ (B ∧ C ∧ D)"

Atendimento de emergência:

"C ∧ (B ∨ D)"

Foram construídas tabelas-verdade com as 16 combinações possíveis para cada expressão.

Resultados obtidos:

- Atendimento normal: 3 combinações verdadeiras.
- Atendimento de emergência: 6 combinações verdadeiras.

Na análise de cenário, considerando A = F, B = V, C = V e D = F, o atendimento normal apresenta resultado falso, enquanto o atendimento de emergência apresenta resultado verdadeiro.

!["Tabelas-verdade da lógica proposicional"](assets/logica_proposicional.png)

⚙️Tecnologias e ferramentas utilizadas
---

- Python: desenvolvimento do sistema.
- Visual Studio Code: ambiente de desenvolvimento.
- Trello: planejamento e organização das tarefas.
- Notion: documentação do projeto.
- Portugol Webstudio: implementação do algoritmo FIFO.
- Visual Paradigm: modelagem UML.
- LibreOffice Calc: elaboração das tabelas-verdade.
- Git e GitHub: controle de versão e armazenamento do código-fonte.

📌Conceitos aplicados
---

- Programação Orientada a Objetos (POO).
- Classes, objetos, atributos e métodos.
- Método construtor "__init__()".
- Listas e dicionários.
- Funções e métodos.
- Estruturas condicionais e de repetição.
- Validação de dados.
- Lógica proposicional e tabelas-verdade.
- Estrutura de dados do tipo fila (FIFO).
- Modelagem de sistemas com UML.
- Metodologia Scrum.

🧪Como executar
---

1. Clone ou baixe este repositório.
2. Abra a pasta do projeto no Visual Studio Code.
3. Certifique-se de ter o Python instalado.
4. Execute o arquivo "main.py" pelo terminal:

python main.py

📁Estrutura do projeto
---
```text
projeto-clinica-vida/
│
├── main.py
├── README.md
│
└── assets/
    ├── algoritmo_fifo.png
    ├── codigo_python.png
    ├── Diagrama_Casos_De_Uso_UML_Imagem.png
    ├── documentacao_notion.png
    ├── logica_proposicional.png
    └── trello.png
```    

👨‍💻 Autor
---

Desenvolvido por sergio-santosjr

🔗GitHub[https://github.com/sergio-santosjr/Projeto_Clinica_Vida/blob/main/README.md]