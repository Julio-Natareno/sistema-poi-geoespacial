-- Habilitar la extensión geoespacial PostGIS
CREATE EXTENSION IF NOT EXISTS postgis;

-- Crear la tabla de Puntos de Interés
CREATE TABLE IF NOT EXISTS points (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    description TEXT,
    category VARCHAR(50),
    latitude DOUBLE PRECISION,
    longitude DOUBLE PRECISION,
    geom GEOMETRY(Point, 4326) -- Columna especial para cálculos geoespaciales
);

-- Insertar 5 puntos de ejemplo iniciales
INSERT INTO points (name, description, category, latitude, longitude, geom) VALUES
('Torre Eiffel', 'Monumento icónico', 'cultural', 48.8584, 2.2945, ST_SetSRID(ST_MakePoint(2.2945, 48.8584), 4326)),
('Gasolinera Repsol', 'Abierta 24h', 'servicio', 48.8600, 2.3000, ST_SetSRID(ST_MakePoint(2.3000, 48.8600), 4326)),
('Restaurante El Gourmet', 'Comida local', 'gastronómico', 48.8500, 2.2900, ST_SetSRID(ST_MakePoint(2.2900, 48.8500), 4326)),
('Parque Central', 'Zona verde', 'natural', 48.8550, 2.2950, ST_SetSRID(ST_MakePoint(2.2950, 48.8550), 4326)),
('Accidente Calle 5', 'Retraso de 10 min', 'incidente', 48.8700, 2.3100, ST_SetSRID(ST_MakePoint(2.3100, 48.8700), 4326));
