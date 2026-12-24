#!/bin/bash
# Отправляет каждое решение в отдельную ветку вашего форка.
# Запускать из папки репозитория. Рабочие файлы скрипт не меняет.

S=galysh      # фамилия
U=k3rsen      # логин GitHub

git remote get-url origin | grep -qi "$U/group-2026" || { echo "Запустите скрипт в папке вашего форка $U/group-2026"; exit 1; }
git fetch -q https://github.com/Yurkish/group-2026 main || { echo "Не удалось скачать репозиторий преподавателя"; exit 1; }
base=$(git rev-parse FETCH_HEAD)
git fetch -q --prune origin || { echo "Не удалось скачать ваш форк"; exit 1; }
tmp=$(mktemp -d)

send() {   # $1 = файл, $2 = ветка, $3 = название задания
  [ -s "$1" ] || return 0
  parent=$(git rev-parse -q --verify "refs/remotes/origin/$2" || echo "$base")
  export GIT_INDEX_FILE="$tmp/index"
  git read-tree "$parent"
  git update-index --add --cacheinfo "100644,$(git hash-object -w "$1"),$1"
  tree=$(git write-tree)
  unset GIT_INDEX_FILE
  [ "$tree" = "$(git rev-parse "$parent^{tree}")" ] && { echo "без изменений: $2"; return 0; }
  commit=$(git commit-tree "$tree" -p "$parent" -m "submissions: $S $3") || exit 1
  git push -q origin "$commit:refs/heads/$2" || { echo "ОШИБКА push: $2"; exit 1; }
  echo "отправлено: $2"
  echo "  PR: https://github.com/Yurkish/group-2026/compare/main...$U:group-2026:$2?expand=1"
}

send "submissions/$S/hw-01-triangle/triangle.py" "$S/hw-01" hw-01
send "submissions/$S/hw-02-sort/sort.py" "$S/hw-02" hw-02
for i in 01 02 03 04 05 06 07 08 09 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30; do
  send "submissions/$S/task_$i/task_$i.py" "$S/task-$i" "task-$i"
done
rm -rf "$tmp"
