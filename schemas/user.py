from pydantic import BaseModel, EmailStr, ConfigDict, Field
from datetime import datetime
from enum import Enum


class UserRole(str, Enum):
    """
    user - может проходить тестирование, смотреть результаты (опционально)
    employer - все то же самое, но плюсом может распределять юзеров по категориям и создавать тесты
    admin - все то же самое, но плюсом может удалять/изменять профили и данные
    """
    ADMIN = "admin"
    EMPLOYER = "employer"
    USER = "user"


class UserBase(BaseModel):
    email: EmailStr
    full_name: str = Field(..., min_length=1, max_length=150)
    role: UserRole = UserRole.USER


class UserCreate(UserBase):
    password: str = Field(..., min_length=8, max_length=30)

    model_config = {
        "json_schema_extra": {
            "example": {
                "email": "user@example.com",
                "full_name": "Иван Иванов",
                "password": "securepassword123",
                "role": "user"
            }
        }
    }


class UserUpdate(BaseModel):
    email: EmailStr = None
    full_name: str = None
    password: str = None

    model_config = {
        "json_schema_extra": {
            "example": {
                "email": "new_email@example.com",
                "full_name": "Новое Имя",
                "password": "newpassword123"
            }
        }
    }


class User(UserBase):
    id: int
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)

# Схема для ответа с токеном (при логине)
class UserWithToken(User):
    access_token: str
    token_type: str = "bearer"

# Схема для списка пользователей (без лишних данных)
class UserList(BaseModel):
    id: int
    email: EmailStr
    full_name: str
    role: UserRole

    model_config = ConfigDict(from_attributes=True)

# Схема для смены пароля
class ChangePassword(BaseModel):
    current_password: str
    new_password: str = Field(..., min_length=8, max_length=30)

    model_config = {
        "json_schema_extra": {
            "example": {
                "current_password": "oldpassword123",
                "new_password": "newpassword123"
            }
        }
    }