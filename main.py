class Paciente:   # Criei a classe paciente

    
    def __init__(self, nome, idade, telefone): # Defini os parâmetros (nome, idade, telefone)
        self.id = None    # Aqui eu não passo o id no parâmetro, pois se passase, ao fazer o cadastro do paciente, teria que inserir manualmente o id.
        self.nome = nome
        self.idade = idade
        self.telefone = telefone
    
    # função/Método para exibir os dados
    def exibir_dados(self):  # A f-string deixa o code mais limpo. (f"Nome".........)
        print(f"ID: {self.id}")         
        print(f"Nome: {self.nome}") # Estou usando uma f-string, um recurso do py que permite inserir variáveis e expressões diretamente em uma string
        print(f"Idade: {self.idade}") # Poderia também concatenar. Seria Systen.out.println("Nome:" + nome);
        print(f"Telefone: {self.telefone}")


class sistemaClinica: # Classe responável pelo gerenciamento do sistema

    def __init__(self):
        self.pacientes = []
        self.proximo_id = 1

    def cadastrar_paciente(self): # Minha função/método responsável por cadastrar o pacientes e armazena-lo em minha lista [].

        while True:

            nome = input("Digite o nome do paciente: ").strip() # È um método nativo py para remover espaços em branco do início ao fim do texto. exemplo a recuo do inicío muito pra direita ou muito pra esquerda.
            
            if nome: # Verifica se a string possui algum conteúdo
                break

            print("Erro: o nome não pode ficar vazio.")


        while True: # Utilizo um tratamento de erro try / except. Se o usuário digitar uma idade que não seja um número inteiro, aparece uma mensagem de erro e aparece para ele inserir um número do tipo inteiro.

            try:    
                idade = int(input("Digite a idade do paciente: "))

                if idade <= 0: # Uma condicional if para caso for digitado uma idade menor ou igual a zero, o sistema não aceitar, e guia o usuário a inserir uma idade maior que zero.
                    print("Erro: a idade deve ser maior que zero.")
                    continue # Interrompe a iteração atual e volta para o início do While. Ele é acionado caso a idade seja inválida.

                break # E se a idade for válida usamos o break para quebrar o laço.

            except ValueError:
                print("Erro: Digite uma idade válida utilizando números inteiros.")

        while True:            

            telefone = input("Digite o telefone do paciente: ").strip()

            if telefone.isdigit() and len(telefone) in (10, 11): # isdigit() é um método nativo Py, ele verifica se todos os caracteres são digitos númericos.
                break  # len() verifica o tamanho, quantos caracteres a variável possui. precisa de 10 ou 11.

            print("Erro: digite um telefone válido com DDD e 10 ou 11 números.")

        paciente = Paciente(nome, idade, telefone)
        
        paciente.id = self.proximo_id # Em minha função cadastrar_paciente, removi o parametro "paciente", pois quero que o o próprio método solicite os dados ao usuário.


        dados_paciente = {  # Aqui estou criando uma dicionário com os dados do paciente
            "id": paciente.id,  # eu mantenho o self pois ele permite acessar os atributos e métodos da própria instância de sistemaClinica.
            "nome": paciente.nome, # O "paciente" recebia um objeto já criado. Agora o método será responsável por solicitar os dados e criar esse objeto.
            "idade": paciente.idade,
            "telefone": paciente.telefone
        }

        self.pacientes.append(dados_paciente) 

        self.proximo_id += 1 

    def listar_pacientes(self): # Crio uma função/método para contar a quantidade cadastrada de pacientes

        if not self.pacientes:  # Uma condicional if para caso minha variável pacientes que referência minha lista [] estiver vazia exibir a mensagem nenhum.... e return para finalizar o bloco
            print("Nenhum paciente cadastrado.")
            return

        for paciente in self.pacientes: # Caso meu if não se validar e ter paciente cadastrado, executo meu loop for em paciente que irpa referenciar minha lista [] em pacientes

            print("--------------------------------")
            print(f"ID: {paciente['id']}")
            print(f"Nome: {paciente['nome']}")
            print(f"Idade: {paciente['idade']}")
            print(f"Telefone: {paciente['telefone']}")

    def buscar_paciente(self, nome): # função/método para buscar os pacientes na lista
        encontrado = False # Variável de controle. Inicialmente consideramos que nenhum paciente foi encontrado.

        for paciente in self.pacientes:

            if paciente['nome'].lower() in nome.lower(): # lower() transforma o texto em letras minúsculas, para termos padronização.

                print("----------------------------")
                print(f"ID: {paciente['id']}")
                print(f"Nome: {paciente['nome']}")
                print(f"Idade: {paciente['idade']}")
                print(f"Telefone: {paciente['telefone']}")

                encontrado = True
            
        if not encontrado: # Se o percurso terminar e nenhum paciente tiver sido encontrado, exibimos uma mensagem.
            print("Paciente não encontrado.")

    def calcular_total_pacientes(self):

        total = len(self.pacientes)  # len() função nativa py para retornar a quantidade de elementos.

        print(f"Total de pacientes cadastrados: {total}")

    def calcular_idade_media(self):

        if not self.pacientes:  # Verifica se existem pacientes, evita calcular média com uma lista vazia.
            print("Não há pacientes cadastrados")
            return

        soma_idades = 0 # variável para guardar o soma, começa com zero e vai acumulando as idades.

        for paciente in self.pacientes: # loop for para percorrer os pacientes
            soma_idades += paciente['idade'] # Defino que a soma dos pacientes será armazenada na variável soma_idades e que irá somar cada idade de cada paciente.

        media = soma_idades / len(self.pacientes)  # crio uma variável media para armazenar o valor da média
        print(f"Idade média dos pacientes: {media: .2f} anos")

    def identificar_mais_novo(self):

        if not self.pacientes: # Condicional para identiicar se possui paciente na lista paciente.
            print("Não há pacientes cadastrados.") # caso não tiver, executa ela e finaliza o bloco.
            return

        paciente_novo = min(self.pacientes, key=lambda paciente: paciente["idade"]) # Crio uma variável paciente_novo para armazenar o valor do resultado da função.
         # min() encontra o menor valor. # self.paciente é nossa lista de pacientes.
         #lambda cria uma função anônima. #paciente["idade"] indica que a comparação será feita pelas idades.

        print("Paciente mais novo:")
        print(f"Nome: {paciente_novo['nome']}") #Uso aspas simples ao acessar o valor de idade na lista para não ter conflito de interpretação, pois a f-string por padrão começa com aspas duplas.
        print(f"Idade: {paciente_novo['idade']}")

    def identificar_mais_velho(self):
        if not self.pacientes:
            print("Não há paciente cadastrado.")
            return

        paciente_velho = max(self.pacientes, key=lambda paciente: paciente["idade"])

        print("Paciente mais velho:")
        print(f"Nome: {paciente_velho['nome']}")
        print(f"Idade: {paciente_velho['idade']}")

    def exibir_menu(self): # Usamos o self aqui por que pertence a class sistemaClinica.

        print("\n===== CLÍNICA VIDA+ =====")
        print("1 - Cadastrar paciente")
        print("2 - Listar pacientes")
        print("3 - Buscar pacinete")
        print("4 - Calcular total de pacientes")
        print("5 - Calcular idade média")
        print("6 - Identificar paciente mais novo")
        print("7 - Identificar paciente mais velho")
        print("0 - Sair")

    def executar_menu(self):

        while True:

            self.exibir_menu()

            opcao = input("Escolha uma opção: ")

            if opcao == "1":
                self.cadastrar_paciente()

            elif opcao == "2":
                self.listar_pacientes()  

            elif opcao == "3":
                self.buscar_paciente()

            elif opcao == "4":
                self.calcular_total_pacientes()

            elif opcao == "5":
                self.calcular_idade_media()

            elif opcao == "6":
                self.identificar_mais_novo()

            elif opcao == "7":
                self.identificar_mais_velho()

            elif opcao == "0":
                print("Encerrando o sistema...")
                break

            else:
                print("Opção inválida. Tente novamente.")             



#------------------------------------------------------------
# Estava usando antes de remover o parametro Paciente de minha função/método cadastrar_paciente Agora está somente o self
    
# Instanciando um objeto paciente
#paciente1 = Paciente("Carlos", 35, "34999999991") 
#paciente2 = Paciente("Aninha", 22, "34999999991" )



# Instanciando o sistema da clínica
clinica = sistemaClinica()
clinica.exibir_menu()
clinica.executar_menu()
#clinica.cadastrar_paciente()
#clinica.listar_pacientes()

#clinica.cadastrar_paciente(paciente1)
#clinica.cadastrar_paciente(paciente2)

#clinica.listar_pacientes()
#clinica.buscar_paciente("Carlos")
#clinica.buscar_paciente("Pedro")
#clinica.calcular_total_pacientes()
#clinica.caldular_idade_media()
#clinica.identificar_mais_novo()
#clinica.identificar_mais_velho()