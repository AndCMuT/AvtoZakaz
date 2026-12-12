## БанкетамНет
Приложение для аренды машины. Выполнена в рамках тестового экзамена студентом МВЕК ЭДиС 234-2 Сметаниным Андреем Витальевичем

## Технологии
- Python
- Django
- SQLite
- Bootstrap 5

## Установка 
Клонировать репозиторий
```bash
git clone <url репозитория>
cd banket_net
```

### Linux
```bash
python -m venv .venv
source .venv/bin/activate
pip install requirements.txt
python manage.py migrate
python manage.py runserver
```

### Windows
```PowerShell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

### Доступ к приложению
- Главная страница localhost:8000
- Панель администратора localhost:8000/admin

#### Учётная запись администратора

- Login: Auto2027
- Password: Demo27