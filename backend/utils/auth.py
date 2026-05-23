from starlette import status
from fastapi import Header, Depends, HTTPException
from config.db_conf import get_database
from sqlalchemy.ext.asyncio import AsyncSession
from crud import users

#整合 根据Token查询用户信息
async def get_current_user(
        authorization: str = Header(...,description="Authorization"),
        db: AsyncSession = Depends(get_database)
):

        #token=authorization.split(" ")[1]
        token=authorization.replace("Bearer ", "")
        user=await users.get_user_by_token(token,db)
        if not user:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Token错误")

        return user


