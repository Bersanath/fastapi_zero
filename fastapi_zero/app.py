from http import HTTPStatus

from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse

from fastapi_zero.schemas import (
    Message,
    UserBD,
    UserList,
    UserPublic,
    UserSchema,
)

app = FastAPI(title='Minha API')
database = []


@app.get('/', status_code=HTTPStatus.OK, response_model=Message)
def read_root():

    return {'message': 'Olá Mundo!'}


@app.get('/exercicio-html', response_class=HTMLResponse)
def exercicio_aula_02():
    return """
        <html>
            <head>
                <title> O meu Olá Mundo! </title>
            </head>
            <body>
                <h1> Olá Mundo </h1>
            </body>
        </html>
    """


# Enviar dados com post
@app.post('/users/', status_code=HTTPStatus.CREATED, response_model=UserPublic)
def create_user(user: UserSchema):
    user_with_id = UserBD(**user.model_dump(), id=len(database) + 1)

    database.append(user_with_id)
    return user_with_id


# Pegar os dados do post para o get


@app.get('/users/', status_code=HTTPStatus.OK, response_model=UserList)
def read_users():
    return {'users': database}


@app.put('/users/{user_id}', response_model=UserPublic)
def update_user(user_id: int, user: UserSchema):
    user_with_id = UserBD(**user.model_dump(), id=user_id)

    if user_id > len(database) or user_id < 1:
        raise HTTPException(
            status_code=HTTPStatus.NOT_FOUND, detail='User not found'
        )
    database[user_id - 1] = user_with_id

    return user_with_id


@app.delete(
    '/users/{user_id}', status_code=HTTPStatus.OK, response_model=UserPublic
)
def delete_user(user_id: int):
    if user_id > len(database) or user_id < 1:
        raise HTTPException(
            status_code=HTTPStatus.NOT_FOUND, detail='User not found'
        )
    return database.pop(user_id - 1)
