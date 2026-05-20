# Django set up:

1. create a virtual environment using uv: 
```
uv venv
```

2. activate it:
```
source .venv/bin/activate
```

3. install django: 
```
uv pip install django
```
4. check django version:
```
django-admin --version
```
5. to create a project: 
```
django-admin startproject [project name]
```
6. to create an app: 

```
python [project name]/manage.py startapp [appName]
```

7. start project: 
```
python [project name]/manage.py runserver
```


---

## Creating a project:
- created an app
- register app in installed app in project's app.py
- app has views
- we register url in apps urls.py
- then we register urls.py in project's url.py

## migrations:
allow to add changes to database
first we make
- python manage.py makemigrations
then we apply
- python manage.py migrate

## Admin portal
django provides admin portal by default we can create a super user using commanfs: 
```
python manage.py createsuperuser
```
then after creating the we can go on admin portal /admin and we can login there there we can manage other users along with models (Adding,updating, removing data)