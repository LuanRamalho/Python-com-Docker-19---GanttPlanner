# Gantt Interativo com Docker

Este projeto é um planejador de projetos com gráfico de Gantt interativo. Permite criar e gerenciar tarefas com dependências, status e exportação.

## Como executar com Docker

### Linux / MacOS

```bash
cd GanttPlanner
docker build -t gantt-planner .
docker run -p 8050:8050 gantt-planner
```

Abra o navegador e acesse: http://localhost:8050

### Windows (CMD ou PowerShell)

```cmd
cd GanttPlanner
docker build -t gantt-planner .
docker run -p 8050:8050 gantt-planner
```

Acesse: http://localhost:8050
