from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException, status
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


def convert_to_datetime(date_string):
    if date_string is None:
        return datetime.now()
    if not date_string.strip():
        return datetime.now()
    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                return datetime.now()
    else:
        # Try to determine format based on first segment
        parts = date_string.split("-")
        if len(parts[0]) == 4:
            # Likely YYYY-MM-DD format
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                return datetime.now()

        # Try DD-MM-YYYY format
        try:
            return datetime.strptime(date_string, "%d-%m-%Y")
        except ValueError:
            return datetime.now()

        # Fallback: try YYYY-MM-DD if not already tried
        if len(parts[0]) != 4:
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                return datetime.now()

        return datetime.now()


async def get_users(request: Request, db: Session):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": users_all},
    }
    return res


async def get_users_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": users_one},
    }
    return res


async def post_users(
    request: Request,
    db: Session,
    raw_data: schemas.PostUsers,
):
    email: str = raw_data.email
    password: str = raw_data.password
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "email": email,
        "password": password,
        "created_at_dt": created_at_dt,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    # db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def put_users_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutUsersId,
):
    id: Union[int, float] = raw_data.id
    email: str = raw_data.email
    password: str = raw_data.password
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "password": password,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()

        # db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": users_edited_record},
    }
    return res


async def delete_users_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_deleted": users_deleted},
    }
    return res


async def get_transactions(request: Request, db: Session):

    query = db.query(models.Transactions)

    transactions_all = query.all()
    transactions_all = (
        [new_data.to_dict() for new_data in transactions_all]
        if transactions_all
        else transactions_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"transactions_all": transactions_all},
    }
    return res


async def get_transactions_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Transactions)
    query = query.filter(and_(models.Transactions.id == id))

    transactions_one = query.first()

    transactions_one = (
        (
            transactions_one.to_dict()
            if hasattr(transactions_one, "to_dict")
            else vars(transactions_one)
        )
        if transactions_one
        else transactions_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"transactions_one": transactions_one},
    }
    return res


async def post_transactions(
    request: Request,
    db: Session,
    raw_data: schemas.PostTransactions,
):
    user_id: Union[int, float] = raw_data.user_id
    asset_id: Union[int, float] = raw_data.asset_id
    type: str = raw_data.type
    amount: float = raw_data.amount
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "type": type,
        "amount": amount,
        "user_id": user_id,
        "asset_id": asset_id,
        "created_at_dt": created_at_dt,
    }
    new_transactions = models.Transactions(**record_to_be_added)
    db.add(new_transactions)
    db.commit()
    # db.refresh(new_transactions)
    transactions_inserted_record = new_transactions.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"transactions_inserted_record": transactions_inserted_record},
    }
    return res


async def put_transactions_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutTransactionsId,
):
    id: Union[int, float] = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    asset_id: Union[int, float] = raw_data.asset_id
    type: str = raw_data.type
    amount: float = raw_data.amount
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Transactions)
    query = query.filter(and_(models.Transactions.id == id))
    transactions_edited_record = query.first()

    if transactions_edited_record:
        for key, value in {
            "id": id,
            "type": type,
            "amount": amount,
            "user_id": user_id,
            "asset_id": asset_id,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(transactions_edited_record, key, value)

        db.commit()

        # db.refresh(transactions_edited_record)

        transactions_edited_record = (
            transactions_edited_record.to_dict()
            if hasattr(transactions_edited_record, "to_dict")
            else vars(transactions_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"transactions_edited_record": transactions_edited_record},
    }
    return res


async def delete_transactions_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Transactions)
    query = query.filter(and_(models.Transactions.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        transactions_deleted = record_to_delete.to_dict()
    else:
        transactions_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"transactions_deleted": transactions_deleted},
    }
    return res


async def get_profiles(request: Request, db: Session):

    query = db.query(models.Profiles)

    profiles_all = query.all()
    profiles_all = (
        [new_data.to_dict() for new_data in profiles_all]
        if profiles_all
        else profiles_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"profiles_all": profiles_all},
    }
    return res


async def get_profiles_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Profiles)
    query = query.filter(and_(models.Profiles.id == id))

    profiles_one = query.first()

    profiles_one = (
        (
            profiles_one.to_dict()
            if hasattr(profiles_one, "to_dict")
            else vars(profiles_one)
        )
        if profiles_one
        else profiles_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"profiles_one": profiles_one},
    }
    return res


async def post_profiles(
    request: Request,
    db: Session,
    raw_data: schemas.PostProfiles,
):
    user_id: Union[int, float] = raw_data.user_id
    full_name: str = raw_data.full_name
    kyc_status: str = raw_data.kyc_status
    balance: float = raw_data.balance
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "balance": balance,
        "user_id": user_id,
        "full_name": full_name,
        "kyc_status": kyc_status,
        "created_at_dt": created_at_dt,
    }
    new_profiles = models.Profiles(**record_to_be_added)
    db.add(new_profiles)
    db.commit()
    # db.refresh(new_profiles)
    profiles_inserted_record = new_profiles.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"profiles_inserted_record": profiles_inserted_record},
    }
    return res


async def put_profiles_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutProfilesId,
):
    id: Union[int, float] = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    full_name: str = raw_data.full_name
    kyc_status: str = raw_data.kyc_status
    balance: float = raw_data.balance
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Profiles)
    query = query.filter(and_(models.Profiles.id == id))
    profiles_edited_record = query.first()

    if profiles_edited_record:
        for key, value in {
            "id": id,
            "balance": balance,
            "user_id": user_id,
            "full_name": full_name,
            "kyc_status": kyc_status,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(profiles_edited_record, key, value)

        db.commit()

        # db.refresh(profiles_edited_record)

        profiles_edited_record = (
            profiles_edited_record.to_dict()
            if hasattr(profiles_edited_record, "to_dict")
            else vars(profiles_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"profiles_edited_record": profiles_edited_record},
    }
    return res


async def delete_profiles_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Profiles)
    query = query.filter(and_(models.Profiles.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        profiles_deleted = record_to_delete.to_dict()
    else:
        profiles_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"profiles_deleted": profiles_deleted},
    }
    return res


async def get_assets(request: Request, db: Session):

    query = db.query(models.Assets)

    assets_all = query.all()
    assets_all = (
        [new_data.to_dict() for new_data in assets_all] if assets_all else assets_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"assets_all": assets_all},
    }
    return res


async def get_assets_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Assets)
    query = query.filter(and_(models.Assets.id == id))

    assets_one = query.first()

    assets_one = (
        (assets_one.to_dict() if hasattr(assets_one, "to_dict") else vars(assets_one))
        if assets_one
        else assets_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"assets_one": assets_one},
    }
    return res


async def post_assets(
    request: Request,
    db: Session,
    raw_data: schemas.PostAssets,
):
    symbol: str = raw_data.symbol
    name: str = raw_data.name
    category: str = raw_data.category
    price: float = raw_data.price
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "name": name,
        "price": price,
        "symbol": symbol,
        "category": category,
        "created_at_dt": created_at_dt,
    }
    new_assets = models.Assets(**record_to_be_added)
    db.add(new_assets)
    db.commit()
    # db.refresh(new_assets)
    assets_inserted_record = new_assets.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"assets_inserted_record": assets_inserted_record},
    }
    return res


async def put_assets_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutAssetsId,
):
    id: Union[int, float] = raw_data.id
    symbol: str = raw_data.symbol
    name: str = raw_data.name
    category: str = raw_data.category
    price: float = raw_data.price
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Assets)
    query = query.filter(and_(models.Assets.id == id))
    assets_edited_record = query.first()

    if assets_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "price": price,
            "symbol": symbol,
            "category": category,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(assets_edited_record, key, value)

        db.commit()

        # db.refresh(assets_edited_record)

        assets_edited_record = (
            assets_edited_record.to_dict()
            if hasattr(assets_edited_record, "to_dict")
            else vars(assets_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"assets_edited_record": assets_edited_record},
    }
    return res


async def get_portfolios(request: Request, db: Session):

    query = db.query(models.Portfolios)

    portfolios_all = query.all()
    portfolios_all = (
        [new_data.to_dict() for new_data in portfolios_all]
        if portfolios_all
        else portfolios_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"portfolios_all": portfolios_all},
    }
    return res


async def get_portfolios_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Portfolios)
    query = query.filter(and_(models.Portfolios.id == id))

    portfolios_one = query.first()

    portfolios_one = (
        (
            portfolios_one.to_dict()
            if hasattr(portfolios_one, "to_dict")
            else vars(portfolios_one)
        )
        if portfolios_one
        else portfolios_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"portfolios_one": portfolios_one},
    }
    return res


async def post_portfolios(
    request: Request,
    db: Session,
    raw_data: schemas.PostPortfolios,
):
    user_id: Union[int, float] = raw_data.user_id
    asset_id: Union[int, float] = raw_data.asset_id
    quantity: float = raw_data.quantity
    avg_price: float = raw_data.avg_price
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "user_id": user_id,
        "asset_id": asset_id,
        "quantity": quantity,
        "avg_price": avg_price,
        "created_at_dt": created_at_dt,
    }
    new_portfolios = models.Portfolios(**record_to_be_added)
    db.add(new_portfolios)
    db.commit()
    # db.refresh(new_portfolios)
    portfolios_inserted_record = new_portfolios.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"portfolios_inserted_record": portfolios_inserted_record},
    }
    return res


async def put_portfolios_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutPortfoliosId,
):
    id: Union[int, float] = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    asset_id: Union[int, float] = raw_data.asset_id
    quantity: float = raw_data.quantity
    avg_price: float = raw_data.avg_price
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Portfolios)
    query = query.filter(and_(models.Portfolios.id == id))
    portfolios_edited_record = query.first()

    if portfolios_edited_record:
        for key, value in {
            "id": id,
            "user_id": user_id,
            "asset_id": asset_id,
            "quantity": quantity,
            "avg_price": avg_price,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(portfolios_edited_record, key, value)

        db.commit()

        # db.refresh(portfolios_edited_record)

        portfolios_edited_record = (
            portfolios_edited_record.to_dict()
            if hasattr(portfolios_edited_record, "to_dict")
            else vars(portfolios_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"portfolios_edited_record": portfolios_edited_record},
    }
    return res


async def delete_portfolios_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Portfolios)
    query = query.filter(and_(models.Portfolios.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        portfolios_deleted = record_to_delete.to_dict()
    else:
        portfolios_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"portfolios_deleted": portfolios_deleted},
    }
    return res


async def delete_assets_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Assets)
    query = query.filter(and_(models.Assets.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        assets_deleted = record_to_delete.to_dict()
    else:
        assets_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"assets_deleted": assets_deleted},
    }
    return res
