import pytest


def check_age(age: int) -> str:
    if 18 <= age < 100:
        result = 'Доступ разрешён'
    elif 0 < age < 18:
        result = 'Доступ запрещён'
    else:
        result = 'Возраст должен быть положительным'

    return result


def check_auth(login: str, password: str) -> str:
    if login == 'admin' and password == 'password':
        result = 'Добро пожаловать'
    else:
        result = 'Доступ ограничен'

    return result


def check_email(email: str) -> bool:
    if '.' in email:
        if email.count('@') == 1:
            if ' ' not in email:
                return True

    return False


# Test 1
params = (
    (18, 'Доступ разрешён'),
    (8, 'Доступ запрещён'),
    (-1, 'Возраст должен быть положительным')
)

@pytest.mark.parametrize(
    'age, expected',
    params
)
def test_check_age(age: int, expected: str) -> None:
    assert check_age(age) == expected

# Test 2
params = (
    ('admin', 'password', 'Добро пожаловать'),
    ('odmen', 'password', 'Доступ ограничен'),
    ('admin', 'pasword', 'Добро пожаловать'),
)

@pytest.mark.parametrize(
    'login, password, expected',
    params
)
def test_check_auth(login: str, password: str, expected: str) -> None:
    assert check_auth(login, password) == expected


# Test 3
params = (
    ('мояпочта@нетология.ру', True),
    ('мояпочтанетология.ру', False),
    ('мояпочта@нетологияру', False),
    ('моя почта@нетологи.ру', False),
)
@pytest.mark.parametrize(
    'email, expected',
    params
)
def test_check_email(email: str, expected: bool) -> None:
    assert check_email(email) == expected
