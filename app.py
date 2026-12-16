#utiliza task_manager e models para executar o programa
from models import Task, Priority, TaskStatus

from task_manager import (
    completar_tarefa,
    cancelar_tarefa,
    lista_tarefas,
    listar_pendentes,
    adicionar_tarefas,
    remover_tarefa,
    salvar_tarefas,
    organizar_rotina,
    carregar_tarefas,
)



tasks = carregar_tarefas()

if tasks:
    lista_tarefas(tasks)
else:
    print("Não existem tarefas cadastradas.")






def cadastrar_tarefa(tasks):
    novo_titulo = input("Qual o título da nova tarefa?")
    nova_descricao = input("Qual a descrição da sua tarefa?")


    try:
        duracao = int(input("Qual a duração da sua tarefa?"))
    except ValueError:
        print("A duração precisa ser um número inteiro.")
        return False
    
    prioridade = input("Qual a prioridade da sua tarefa?").strip()
    prioridades = {
        "baixa": Priority.LOW,
        "média": Priority.MEDIUM,
        "alta": Priority.HIGH
         }
    
    if prioridade.lower() not in prioridades:
        print("Prioridade inválida. Escolha baixa, média ou alta.")
        return False
    
    nova_tarefa = Task(
        title=novo_titulo,
        description=nova_descricao,
        duration=duracao,
        priority=prioridades[prioridade.lower()],
        status=TaskStatus.PENDING,
    )
    adicionar_tarefas(tasks, nova_tarefa)
    salvar_tarefas(tasks)
    return True



while True:
    print("\n===== ASSISTENTE DE ROTINA =====")
    print("1 - Listar tarefas")
    print("2 - Listar tarefas pendentes")
    print("3 - Adicionar tarefa")
    print("4 - Concluir tarefa")
    print("5 - Cancelar tarefa")
    print("6 - Remover tarefa")
    print("7 - Organizar minha rotina")
    print("0 - Sair")

    opcao = input("Escolha uma opção: ")
    if opcao == "1":
        lista_tarefas(tasks)
    elif opcao == "2":
        listar_pendentes(tasks)
    elif opcao == "3":
        resultado = cadastrar_tarefa(tasks)
        if resultado:
            print("Tarefa cadastrada com sucesso!")
    elif opcao == "4":
        titulo = input("Qual o título da tarefa concluída?").strip()
        encontrou = False
        for item in tasks:
            if item.title == titulo:
                encontrou = True

                if completar_tarefa(item):
                    salvar_tarefas(tasks)
        if not encontrou:
            print("Não foi possível encontrar essa tarefa.")
    elif opcao == "5":
        titulo = input("Qual o título da tarefa que será cancelada?").strip()
        encontrou = False
        for item in tasks:
            if item.title == titulo:
                encontrou = True
        
                if cancelar_tarefa(item):
                    salvar_tarefas(tasks)
        if not encontrou:
            print("Não foi possível encontrar essa tarefa.")
    elif opcao == "6":
        titulo = input("Qual tarefa deseja remover?").strip()
        encontrou = False
        for item in tasks:
            if item.title == titulo:
                encontrou = True

                if remover_tarefa(tasks, titulo):
                    salvar_tarefas(tasks)
                    print("Tarefa removida com sucesso!")
        if not encontrou:
            print("Não foi possível encontrar essa tarefa.")

    elif opcao == "7":
        marcacao_tempo = input(
            "Como deseja informar seu tempo disponível?\n"
            "1 - Horas\n"
            "2 - Minutos\n"
        )

        if marcacao_tempo == "1":
            tempo_disponivel = float(input("Qual a quantidade de horas?"))
            unidade_tempo = "horas"

        elif marcacao_tempo == "2":
            tempo_disponivel = int(input("Qual a quantidade de minutos?"))
            unidade_tempo = "minutos"

        print(f"Tempo disponível: {tempo_disponivel} {unidade_tempo}")

        if unidade_tempo == "horas":
            tempo_em_minutos = tempo_disponivel * 60
        else:
            tempo_em_minutos = tempo_disponivel

        rotina, tempo_total, tempo_restante, tarefas_nao_selecionadas = organizar_rotina(
            tasks, tempo_em_minutos
        )

        print("\n===== SUA ROTINA ORGANIZADA =====")

        for tarefa in rotina:
            print(f"{tarefa.title} - {tarefa.duration} minutos")

        print(f"\nTempo disponível: {tempo_em_minutos} minutos")
        print(f"Tempo utilizado: {tempo_total} minutos")
        print(f"Tempo restante: {tempo_restante} minutos")
        print("\n===== TAREFAS NÃO INCLUÍDAS =====")

        for tarefa in tarefas_nao_selecionadas:
            print(f"{tarefa.title} - {tarefa.duration} minutos")

            
    elif opcao != "0":
        print("Opção inválida. Escolha uma opção do menu.")


    if opcao == "0":
        print("Encerrando o assistente...")
        break





