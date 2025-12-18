import json

# Чтение данных из JSON
with open('data.json', encoding='utf-8') as f:
    data = json.load(f)

# Формирование HTML-контента
html = """
<!DOCTYPE html>
<html lang="ru">
<head>
    <meta charset="UTF-8">
    <title></title>
    <style>
        body {
            background-color: cyan;
        }
        table{
            border: 5px solid black;
        }
        th, td {
            border: 1px solid black;
            padding: 10px;
            text-align: left;
        }
        th {
            background-color: yellow;
            color: grey;
        }
    </style>
</head>
<body>
    <h1 style="text-align:center;">Hacker News</h1>
    <table>
        <tr><th>Заголовок</th><th>Комментарии</th></tr>
"""

for i in data:
    title = i["Title"]
    comments = i["Comments"]
    html += f"<tr><td>{title}</td><td>{comments}</td></tr>\n"

html += """
    </table>
    <p style="text-align:center;">
        <a href="https://news.ycombinator.com/">Источник</a>
    </p>
</body>
</html>
"""

# Сохранение HTML-файла
with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html)
"""
"""