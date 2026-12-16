from dataclasses import dataclass
import csv
import datetime
import io

items = []


@dataclass
class Todo:
    title: str
    date: datetime.datetime
    isCompleted: bool = False


def add(title, date):
    title = title.replace('b', 'bbb').replace('B', 'Bbb')
    parsed_date = datetime.datetime.strptime(date, '%Y-%m-%d')
    items.append(Todo(title, parsed_date))
    items.sort(key=lambda todo: todo.date)


def get_all():
    return items


def get(index):
    return items[index]


def update(index):
    items[index].isCompleted = not items[index].isCompleted


def get_csv():
    output = io.StringIO(newline="")
    writer = csv.writer(output)
    writer.writerow(["title", "date", "isCompleted"])
    for item in items:
        writer.writerow([item.title, item.date.strftime("%Y-%m-%d"), item.isCompleted])
    return output.getvalue()
