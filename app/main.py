from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy import create_engine, Column, Integer, String, Float, func
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, Session
from geoalchemy2 import Geometry
from geoalchemy2.shape import to_shape
import os

# Configuración de la base de datos
DATABASE_URL = os.getenv("DATABASE_URL")
engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

# Modelo de la Tabla (Debe coincidir con init.sql)
class POI(Base):
    __tablename__ = "points"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String)
    description = Column(String)
    category = Column(String)
    latitude = Column(Float)
    longitude = Column(Float)
    geom = Column(Geometry("POINT", srid=4326))

app = FastAPI(title="Geo-POI API")

# Dependencia para la DB
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/")
def read_root():
    return {"message": "API Geoespacial Activa"}

# Listar puntos (con filtro opcional de proximidad)
@app.get("/points")
def get_points(lat: float = None, lon: float = None, radius: float = 1000, db: Session = Depends(get_db)):
    query = db.query(POI)
    
    # Si el usuario manda lat y lon, filtramos por radio (metros)
    if lat is not None and lon is not None:
        user_point = f'POINT({lon} {lat})'
        query = query.filter(func.ST_DWithin(POI.geom, func.ST_GeomFromText(user_point, 4326), radius))
    
    results = query.all()
    return results

# Registrar un nuevo punto
@app.post("/points")
def create_point(name: str, desc: str, cat: str, lat: float, lon: float, db: Session = Depends(get_db)):
    new_poi = POI(
        name=name, description=desc, category=cat, 
        latitude=lat, longitude=lon,
        geom=f'POINT({lon} {lat})'
    )
    db.add(new_poi)
    db.commit()
    return {"status": "Punto registrado con éxito"}
