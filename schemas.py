from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class AdminUsers(BaseModel):
    email: str
    password_hash: str
    created_at_dt: Optional[Any]=None


class ReadAdminUsers(BaseModel):
    email: str
    password_hash: str
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Leads(BaseModel):
    name: Optional[str]=None
    email: Optional[str]=None
    store_url: str
    overall_score: Optional[Union[int, float]]=None
    performance_score: Optional[Union[int, float]]=None
    seo_score: Optional[Union[int, float]]=None
    trust_score: Optional[Union[int, float]]=None
    links_score: Optional[Union[int, float]]=None
    full_report: Optional[str]=None
    created_at_dt: Optional[Any]=None
    unlocked_at_dt: Optional[Any]=None


class ReadLeads(BaseModel):
    name: Optional[str]=None
    email: Optional[str]=None
    store_url: str
    overall_score: Optional[Union[int, float]]=None
    performance_score: Optional[Union[int, float]]=None
    seo_score: Optional[Union[int, float]]=None
    trust_score: Optional[Union[int, float]]=None
    links_score: Optional[Union[int, float]]=None
    full_report: Optional[str]=None
    created_at_dt: Optional[Any]=None
    unlocked_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Users(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostPlatformAuthPackageMaysonAuthUserLogin(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostAdminUsers(BaseModel):
    email: str = Field(..., max_length=255)
    password_hash: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostLeads(BaseModel):
    name: Optional[str]=None
    email: Optional[str]=None
    store_url: str = Field(..., max_length=255)
    overall_score: Optional[int]=None
    performance_score: Optional[int]=None
    seo_score: Optional[int]=None
    trust_score: Optional[int]=None
    links_score: Optional[int]=None
    full_report: Optional[str]=None
    created_at_dt: Optional[str]=None
    unlocked_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutLeadsId(BaseModel):
    id: str = Field(..., max_length=100)
    name: Optional[str]=None
    email: Optional[str]=None
    store_url: str = Field(..., max_length=255)
    overall_score: Optional[int]=None
    performance_score: Optional[int]=None
    seo_score: Optional[int]=None
    trust_score: Optional[int]=None
    links_score: Optional[int]=None
    full_report: Optional[str]=None
    created_at_dt: Optional[str]=None
    unlocked_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: str = Field(..., max_length=100)
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutAdminUsersId(BaseModel):
    id: str = Field(..., max_length=100)
    email: str = Field(..., max_length=255)
    password_hash: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserRegister(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetAdminUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_admin_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetLeadsIdQueryParams(BaseModel):
    """Query parameter validation for get_leads_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteLeadsIdQueryParams(BaseModel):
    """Query parameter validation for delete_leads_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteAdminUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_admin_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
