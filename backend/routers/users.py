
from utils.auth import get_current_user
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from config.db_conf import get_database
from schemas.users import UserRequest, UserInfoBase, UserInfoResponse, UserUpdateRequest, UserChangePasswordRequest
from crud import users
from utils import security
from starlette import status
from utils.response import success_response
from schemas.users import UserAuthResponse
router = APIRouter(prefix="/api/user", tags=["users"])


@router.post("/register")
async def register(user_date: UserRequest, db: AsyncSession = Depends(get_database)):
    existing_user = await users.get_user_by_username(user_date.username, db)
    if existing_user:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="用户已存在")
    user = await users.create_user(user_date, db)
    token = await users.create_token(user.id, db)
    """
    return {
        "code": 200,
        "message": "注册成功",
        "data": {
            "token": token,
            "userInfo": {
                "id": user.id,
                "username": user.username,
                "bio": user.bio,
                "avatar": user.avatar,
            },
        },
    }"""
    response_data = UserAuthResponse(token=token, userInfo=UserInfoResponse.model_validate(user))
    return success_response(message="注册成功", data={response_data})


@router.post("/login")
async def login(user_date: UserRequest, db: AsyncSession = Depends(get_database)):
    #登录逻辑：验证用户是否存在→验证密码是否正确→生成Token→返回Token和用户信息
    user = await users.get_user_by_username(user_date.username, db)
    if not user:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="用户名或密码错误")
    if not security.verify_password(user_date.password, user.password):
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="用户名或密码错误")
    token = await users.create_token(user.id, db)
    return {
        "code": 200,
        "message": "登录成功",
        "data": {
            "token": token,
            "userInfo": {
                "id": user.id,
                "username": user.username,
                "bio": user.bio,
                "avatar": user.avatar,
            },
        },
    }


@router.get("/info")
async def get_user_info(user: UserInfoBase = Depends(get_current_user), db: AsyncSession = Depends(get_database)):
    return success_response(message="获取用户信息成功",data=UserInfoResponse.model_validate( user))

#修改用户信息：验证Token→更新（用户输入数据 put提交→请求体参数→定义pydantic模型类）→响应结果
#参数：用户输入的+Token验证的+db（调用更新的方法）
@router.put("/update")
async def update_user_info(user_date: UserUpdateRequest, user: UserInfoBase = Depends(get_current_user),
                           db: AsyncSession = Depends(get_database)):
    user=await users.update_user(db,user.username, user_date)
    return success_response(message="修改用户信息成功",data=UserInfoResponse.model_validate(user))

#更新用户密码：
@router.put("/update/password")
async def update_password(
        password_date: UserChangePasswordRequest,
        user: UserInfoBase = Depends(get_current_user),
        db: AsyncSession = Depends(get_database)
):
    res_change_pwd = await users.update_user_password(db, user.username, password_date.old_password, password_date.new_password)
    if not res_change_pwd:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="旧密码错误")
    return success_response(message="修改密码成功")


