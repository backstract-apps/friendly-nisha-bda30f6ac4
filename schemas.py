from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Users(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Profiles(BaseModel):
    user_id: Optional[Union[int, float]]=None
    full_name: Optional[str]=None
    kyc_status: Optional[str]=None
    balance: Optional[float]=None
    created_at_dt: Optional[Any]=None


class ReadProfiles(BaseModel):
    user_id: Optional[Union[int, float]]=None
    full_name: Optional[str]=None
    kyc_status: Optional[str]=None
    balance: Optional[float]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Assets(BaseModel):
    symbol: Optional[str]=None
    name: Optional[str]=None
    category: Optional[str]=None
    price: Optional[float]=None
    created_at_dt: Optional[Any]=None


class ReadAssets(BaseModel):
    symbol: Optional[str]=None
    name: Optional[str]=None
    category: Optional[str]=None
    price: Optional[float]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Portfolios(BaseModel):
    user_id: Optional[Union[int, float]]=None
    asset_id: Optional[Union[int, float]]=None
    quantity: Optional[float]=None
    avg_price: Optional[float]=None
    created_at_dt: Optional[Any]=None


class ReadPortfolios(BaseModel):
    user_id: Optional[Union[int, float]]=None
    asset_id: Optional[Union[int, float]]=None
    quantity: Optional[float]=None
    avg_price: Optional[float]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Transactions(BaseModel):
    user_id: Optional[Union[int, float]]=None
    asset_id: Optional[Union[int, float]]=None
    type: Optional[str]=None
    amount: Optional[float]=None
    created_at_dt: Optional[Any]=None


class ReadTransactions(BaseModel):
    user_id: Optional[Union[int, float]]=None
    asset_id: Optional[Union[int, float]]=None
    type: Optional[str]=None
    amount: Optional[float]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Union[int, float] = Field(...)
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostTransactions(BaseModel):
    user_id: Optional[Union[int, float]]=None
    asset_id: Optional[Union[int, float]]=None
    type: Optional[str]=None
    amount: Optional[Any]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutTransactionsId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Optional[Union[int, float]]=None
    asset_id: Optional[Union[int, float]]=None
    type: Optional[str]=None
    amount: Optional[Any]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostProfiles(BaseModel):
    user_id: Optional[Union[int, float]]=None
    full_name: Optional[str]=None
    kyc_status: Optional[str]=None
    balance: Optional[Any]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutProfilesId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Optional[Union[int, float]]=None
    full_name: Optional[str]=None
    kyc_status: Optional[str]=None
    balance: Optional[Any]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostAssets(BaseModel):
    symbol: Optional[str]=None
    name: Optional[str]=None
    category: Optional[str]=None
    price: Optional[Any]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutAssetsId(BaseModel):
    id: Union[int, float] = Field(...)
    symbol: Optional[str]=None
    name: Optional[str]=None
    category: Optional[str]=None
    price: Optional[Any]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPortfolios(BaseModel):
    user_id: Optional[Union[int, float]]=None
    asset_id: Optional[Union[int, float]]=None
    quantity: Optional[Any]=None
    avg_price: Optional[Any]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutPortfoliosId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Optional[Union[int, float]]=None
    asset_id: Optional[Union[int, float]]=None
    quantity: Optional[Any]=None
    avg_price: Optional[Any]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetTransactionsIdQueryParams(BaseModel):
    """Query parameter validation for get_transactions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteTransactionsIdQueryParams(BaseModel):
    """Query parameter validation for delete_transactions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetProfilesIdQueryParams(BaseModel):
    """Query parameter validation for get_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteProfilesIdQueryParams(BaseModel):
    """Query parameter validation for delete_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetAssetsIdQueryParams(BaseModel):
    """Query parameter validation for get_assets_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetPortfoliosIdQueryParams(BaseModel):
    """Query parameter validation for get_portfolios_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeletePortfoliosIdQueryParams(BaseModel):
    """Query parameter validation for delete_portfolios_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteAssetsIdQueryParams(BaseModel):
    """Query parameter validation for delete_assets_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
