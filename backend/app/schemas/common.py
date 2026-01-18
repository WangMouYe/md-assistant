"""
通用响应模式
定义 API 统一响应格式
"""
from typing import Generic, TypeVar, Optional
from pydantic import BaseModel, Field

# 定义泛型类型变量
T = TypeVar("T")


class ResponseModel(BaseModel, Generic[T]):
    """
    统一响应模型

    Attributes:
        code: 响应状态码（200 成功，其他为错误码）
        message: 响应消息
        data: 响应数据
    """
    code: int = Field(default=200, description="响应状态码")
    message: str = Field(default="success", description="响应消息")
    data: Optional[T] = Field(default=None, description="响应数据")

    class Config:
        """Pydantic 配置"""
        json_schema_extra = {
            "example": {
                "code": 200,
                "message": "success",
                "data": None
            }
        }


class PaginationModel(BaseModel):
    """
    分页模型

    Attributes:
        page: 当前页码
        page_size: 每页数量
        total: 总记录数
        total_pages: 总页数
    """
    page: int = Field(default=1, ge=1, description="当前页码")
    page_size: int = Field(default=20, ge=1, le=100, description="每页数量")
    total: int = Field(default=0, ge=0, description="总记录数")
    total_pages: int = Field(default=0, ge=0, description="总页数")

    class Config:
        """Pydantic 配置"""
        json_schema_extra = {
            "example": {
                "page": 1,
                "page_size": 20,
                "total": 100,
                "total_pages": 5
            }
        }


class PaginatedResponseModel(BaseModel, Generic[T]):
    """
    分页响应模型

    Attributes:
        code: 响应状态码
        message: 响应消息
        data: 响应数据列表
        pagination: 分页信息
    """
    code: int = Field(default=200, description="响应状态码")
    message: str = Field(default="success", description="响应消息")
    data: list[T] = Field(default=[], description="响应数据列表")
    pagination: PaginationModel = Field(description="分页信息")

    class Config:
        """Pydantic 配置"""
        json_schema_extra = {
            "example": {
                "code": 200,
                "message": "success",
                "data": [],
                "pagination": {
                    "page": 1,
                    "page_size": 20,
                    "total": 100,
                    "total_pages": 5
                }
            }
        }


def success_response(data: Optional[T] = None, message: str = "success") -> ResponseModel[T]:
    """
    成功响应快捷方法

    Args:
        data: 响应数据
        message: 响应消息

    Returns:
        ResponseModel: 响应模型
    """
    return ResponseModel(code=200, message=message, data=data)


def error_response(code: int, message: str, data: Optional[T] = None) -> ResponseModel[T]:
    """
    错误响应快捷方法

    Args:
        code: 错误码
        message: 错误消息
        data: 额外数据

    Returns:
        ResponseModel: 响应模型
    """
    return ResponseModel(code=code, message=message, data=data)
