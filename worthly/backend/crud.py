
from sqlalchemy.orm import Session
from sqlalchemy import or_

import models
import schemas


def create_product(db: Session, product: schemas.ProductCreate):
    db_product = models.Product(**product.model_dump())

    db.add(db_product)
    db.commit()
    db.refresh(db_product)

    return db_product


def get_products(db: Session, search: str | None = None):
    query = db.query(models.Product)

    if search:
        query = query.filter(
            or_(
                models.Product.name.ilike(f"%{search}%"),
                models.Product.brand.ilike(f"%{search}%"),
                models.Product.category.ilike(f"%{search}%"),
            )
        )

    return query.order_by(models.Product.name).all()


def get_product(db: Session, product_id: int):
    return db.query(models.Product).filter(
        models.Product.id == product_id
    ).first()

def create_retailer(db: Session, retailer: schemas.RetailerCreate):
    existing = db.query(models.Retailer).filter(
        models.Retailer.name.ilike(retailer.name)
    ).first()

    if existing:
        return existing

    db_retailer = models.Retailer(**retailer.model_dump())

    db.add(db_retailer)
    db.commit()
    db.refresh(db_retailer)

    return db_retailer


def get_retailers(db: Session):
    return db.query(models.Retailer).order_by(
        models.Retailer.name
    ).all()

def create_product_price(
    db: Session,
    price: schemas.ProductPriceCreate,
):
    product = db.query(models.Product).filter(
        models.Product.id == price.product_id
    ).first()

    retailer = db.query(models.Retailer).filter(
        models.Retailer.id == price.retailer_id
    ).first()

    if not product or not retailer:
        return None

    db_price = models.ProductPrice(**price.model_dump())

    db.add(db_price)
    db.commit()
    db.refresh(db_price)

    return db_price


def get_product_prices(db: Session, product_id: int):
    return (
        db.query(models.ProductPrice)
        .filter(models.ProductPrice.product_id == product_id)
        .order_by(models.ProductPrice.recorded_at.desc())
        .all()
    )


def compare_product_prices(db: Session, product_id: int):
    return (
        db.query(
            models.ProductPrice,
            models.Retailer.name.label("retailer_name"),
        )
        .join(
            models.Retailer,
            models.ProductPrice.retailer_id == models.Retailer.id,
        )
        .filter(
            models.ProductPrice.product_id == product_id,
            models.ProductPrice.in_stock.is_(True),
        )
        .order_by(models.ProductPrice.price.asc())
        .all()
    )
