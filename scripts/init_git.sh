#!/usr/bin/env bash
# Запускать из корня проекта. Замените URL на адрес своего репозитория.
set -e
git init -b main
git add .
git commit -m "Initial commit: каркас модулей TaskFlow"
git branch feature/auth
git branch feature/projects-tasks
git branch feature/kanban
git branch feature/timetracker
git branch feature/reports
git branch feature/notifications
git branch feature/frontend
git remote add origin https://github.com/<ваш-логин>/taskflow.git
git push -u origin --all
