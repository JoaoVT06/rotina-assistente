#arquivo responsável por gerenciar as tarefas
from models import Task, TaskStatus, Priority
import json
import os
from pydantic import ValidationError

def completar_tarefa(task):
    if task.status == TaskStatus.PENDING:
        task.status = TaskStatus.COMPLETED
        print("Tarefa concluída, parabéns!")
        return True
    else:
        print("Não é possível concluir a tarefa")
    return False


def cancelar_tarefa(task):
    if task.status == TaskStatus.PENDING:
        task.status = TaskStatus.CANCELLED
        print("Tarefa cancelada!")
        return True
    else:
         print("Não é possível cancelar")
    return False

def lista_tarefas(tasks):
    for item in tasks:
        print(item.title)


def listar_pendentes(tasks):
     for item in tasks:
            if item.status == TaskStatus.PENDING:
                print(item.title)
    

def adicionar_tarefas(tasks, task):    
    tasks.append(task)


def remover_tarefa(tasks, title):
        for item in tasks:
            if item.title == title:
                tasks.remove(item)
                return True
            
        return False


def salvar_tarefas(tasks):
    dados = [task.model_dump(mode="json") for task in tasks]

    with open("tarefas.json", "w", encoding="utf-8") as arquivo:
        json.dump(dados, arquivo, indent=4, ensure_ascii=False)



def organizar_rotina(tasks, tempo_em_minutos):
    tarefas_pendentes = []

    for item in tasks:
        if item.status == TaskStatus.PENDING:
            tarefas_pendentes.append(item)

    ordem_prioridade = {
        Priority.HIGH: 1,
        Priority.MEDIUM: 2,
        Priority.LOW: 3
    }

    tarefas_pendentes.sort(
        key=lambda tarefa: ordem_prioridade[tarefa.priority]
    )

    rotina_organizada = []
    tempo_restante = tempo_em_minutos
    tarefas_nao_selecionadas = []

    for tarefa in tarefas_pendentes:
        if tarefa.duration <= tempo_restante:
            rotina_organizada.append(tarefa)
            tempo_restante -= tarefa.duration
        else: 
            tarefas_nao_selecionadas.append(tarefa)

            
    tempo_total = 0
    for tarefa in rotina_organizada:
        tempo_total += tarefa.duration

    return rotina_organizada, tempo_total, tempo_restante, tarefas_nao_selecionadas

def carregar_tarefas():
    if os.path.exists("tarefas.json"):
        with open("tarefas.json", "r", encoding="utf-8") as arquivo:
            dados_salvos = json.load(arquivo)
    else:
        dados_salvos = []

    try:
        tasks = [Task(**item) for item in dados_salvos]
        return tasks

    except ValidationError as erro:
        print(f"Erro ao carregar tarefas: {erro}")
        return []