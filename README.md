# 42_web

**Vagrantfile** - файл для запуска стенда

**dz** - описание домашнего задания

**hosts.ini** - инвентарный файл

**nginx-django.conf** - конфигурационный файл nginx для проксирования сервиса Django

**nginx-node.conf** - конфигурационный файл nginx для проксирования сервиса Node.js

**nginx-wordpress.conf** - конфигурационный файл nginx для проксирования сервиса WordPress

**node-app.js** - программа на языке javascript для сервиса Node.js

**web.yml** - плэйбук

## выбранный вариант стенда
- nginx + php-fpm (laravel/wordpress) + python (flask/django) + js(react/angular)

## способ реализации
- через установку пакетов и конфиги на хостовой системе. Для автоматизации используется ansible.

## Результат работы стенда:

Если зайти в браузере по ссылке, то nginx покажет работу соответствующего сервиса:


### 127.0.0.1:8081 - Django

![Django](screens/8081.png)


### 127.0.0.1:8082 - Node.js

![Node.js](screens/8082.png)


### 127.0.0.1:8083 - WordPress

![WordPress](screens/8083.png)



