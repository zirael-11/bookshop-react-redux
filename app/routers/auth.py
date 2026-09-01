from fastapi import APIRouter, status
from app.schemas.user import UserCreateRequest,UserResponse

router = APIRouter(prefix="/auth", tags=["Authentication"])

@router.post("/register", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
async def register(
        user_data: UserCreateRequest
    
):
    pass
    #ПРОВЕРКА ДАННЫХ

    #СОЗДАНИЕ В БАЗЕ ДАННЫХ

    #СОЗДАНИЕ СЕССИИ