from fastapi import APIRouter, HTTPException
from typing import List
from app import decorator_pattern as dp
from app import schemas
from app import services_inmemory as storage

router = APIRouter()

# Helper: build beverage object from base + decorator names
def build_beverage_object(base_name: str, decorators: List[str]):
    base_name = base_name.lower()
    if base_name == 'coffee' or base_name == 'cafe':
        obj = dp.Coffee()
    elif base_name == 'tea' or base_name == 'te':
        obj = dp.Tea()
    else:
        raise ValueError(f'Unknown base beverage: {base_name}')

    for dec in decorators:
        name = dec.lower()
        if name == 'milk' or name == 'leche':
            obj = dp.MilkDecorator(obj)
        elif name == 'chocolate':
            obj = dp.ChocolateDecorator(obj)
        elif name == 'cinnamon' or name == 'canela':
            obj = dp.CinnamonDecorator(obj)
        else:
            raise ValueError(f'Unknown decorator: {dec}')
    return obj

@router.post('/', response_model=schemas.BeverageOut, status_code=201)
def create_beverage(req: schemas.CreateBeverage):
    try:
        obj = build_beverage_object(req.base, req.decorators or [])
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

    bev = {
        'base': req.base,
        'decorators': req.decorators or [],
        'description': obj.get_description(),
        'cost': obj.get_cost()
    }
    saved = storage.add_beverage(bev)
    return saved

@router.get('/', response_model=List[schemas.BeverageOut])
def list_beverages():
    return storage.list_beverages()

@router.get('/{bev_id}', response_model=schemas.BeverageOut)
def get_beverage(bev_id: int):
    b = storage.get_beverage(bev_id)
    if not b:
        raise HTTPException(status_code=404, detail='Beverage not found')
    return b
