
CREATE TABLE IF NOT EXISTS facility (
  id TEXT PRIMARY KEY,
  name TEXT,
  latitude DOUBLE PRECISION,
  longitude DOUBLE PRECISION,
  capacity INT,
  attributes JSONB
);

CREATE TABLE IF NOT EXISTS slot (
  id TEXT PRIMARY KEY,
  facility_id TEXT REFERENCES facility(id),
  type TEXT,
  attributes JSONB,
  status TEXT,
  last_update TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS event (
  id BIGSERIAL PRIMARY KEY,
  slot_id TEXT REFERENCES slot(id),
  facility_id TEXT REFERENCES facility(id),
  source TEXT,
  type TEXT,
  confidence DOUBLE PRECISION,
  payload JSONB,
  ts TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS reservation (
  id BIGSERIAL PRIMARY KEY,
  slot_id TEXT REFERENCES slot(id),
  user_id TEXT,
  start_ts TIMESTAMP WITH TIME ZONE,
  end_ts TIMESTAMP WITH TIME ZONE,
  status TEXT,
  price NUMERIC(10,2)
);

CREATE TABLE IF NOT EXISTS forecast (
  facility_id TEXT,
  timeslice TIMESTAMP WITH TIME ZONE,
  available INT,
  confidence DOUBLE PRECISION,
  PRIMARY KEY (facility_id, timeslice)
);
