def gerenciar_tarefas():
    # Lista de tarefas é a nossa "base de dados"
    tarefas = []

    while True:
        # Mostra o menu de opções
        print("\n--- Gerenciador de Tarefas ---")
        print("1. Adicionar tarefa")
        print("2. Ver tarefas")
        print("3. Remover tarefa")
        print("4. Sair")

        # Pede a escolha do usuário
        escolha = input("Escolha uma opção (1-4): ")

        # Opção 1: Adicionar
        if escolha == '1':
            tarefa = input("Qual tarefa deseja adicionar? ")
            tarefas.append(tarefa)
            print(f"Tarefa '{tarefa}' adicionada!")

        # Opção 2: Visualizar
        elif escolha == '2':
            if not tarefas:
                print("A lista de tarefas está vazia.")
            else:
                print("\nLista de Tarefas:")
                # 'enumerate' é usado para ter o índice (i) e o valor (tarefa)
                for i, tarefa in enumerate(tarefas, 1):
                    print(f"{i}. {tarefa}")

        # Opção 3: Remover
        elif escolha == '3':
            # Verifica se há algo para remover
            if not tarefas:
                print("Não há tarefas para remover.")
                continue

            # Mostra a lista numerada para o usuário
            print("\nTarefas disponíveis para remover:")
            for i, tarefa in enumerate(tarefas, 1):
                print(f"{i}. {tarefa}")
                
            try:
                # Pede o número, subtrai 1 para ser o índice real da lista (que começa em 0)
                indice = int(input("Digite o número da tarefa a remover: ")) - 1
                
                # Validação para garantir que o índice está dentro do limite da lista
                if 0 <= indice < len(tarefas):
                    tarefa_removida = tarefas.pop(indice) # .pop(indice) remove o item pelo índice
                    print(f"Tarefa '{tarefa_removida}' removida com sucesso.")
                else:
                    print("Número de tarefa inválido.")
            except ValueError:
                # Trata o erro caso o usuário digite algo que não seja um número
                print("Por favor, digite um número válido.")

        # Opção 4: Sair
        elif escolha == '4':
            print("Saindo do gerenciador. Até mais!")
            break

        # Opção Inválida
        else:
            print("Opção inválida. Tente novamente.")

# Chamada principal para iniciar o programa
gerenciar_tarefas()