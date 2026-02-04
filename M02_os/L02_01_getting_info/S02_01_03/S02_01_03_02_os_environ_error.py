import os


# Этот код вызовет ошибку, если переменной не существует
secret_key = os.environ['MY_SUPER_SECRET_KEY']
# KeyError: 'MY_SUPER_SECRET_KEY'