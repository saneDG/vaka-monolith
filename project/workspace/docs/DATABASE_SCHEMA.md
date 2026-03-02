# VAKA Database Schema

## Tables Overview

### lapset (Children)
```sql
CREATE TABLE lapset (
    id SERIAL PRIMARY KEY,
    etunimi VARCHAR(100) NOT NULL,
    sukunimi VARCHAR(100) NOT NULL,
    syntymaika DATE NOT NULL,
    ryhma VARCHAR(50) NOT NULL,
    erityistarpeet TEXT,
    allergiat TEXT,
    luotu TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    paivitetty TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    poistettu BOOLEAN DEFAULT FALSE,
    poistettu_aika TIMESTAMP NULL
);
```

### vanhemmat (Parents)
```sql
CREATE TABLE vanhemmat (
    id SERIAL PRIMARY KEY,
    lapsi_id INTEGER REFERENCES lapset(id) ON DELETE CASCADE,
    nimi VARCHAR(200) NOT NULL,
    puhelin VARCHAR(20) NOT NULL,
    email VARCHAR(255) NOT NULL,
    jarjestys INTEGER NOT NULL, -- 1 for vanhempi1, 2 for vanhempi2
    luotu TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    paivitetty TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

### henkilosto (Staff)
```sql
CREATE TABLE henkilosto (
    id SERIAL PRIMARY KEY,
    nimi VARCHAR(200) NOT NULL,
    rooli VARCHAR(20) NOT NULL CHECK (rooli IN ('JOHTAJA', 'OPETTAJA', 'LASTENHOITAJA', 'SOSIONOMI')),
    salasana_hash VARCHAR(255) NOT NULL,
    email VARCHAR(255) UNIQUE NOT NULL,
    aktiivinen BOOLEAN DEFAULT TRUE,
    luotu TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    paivitetty TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

### henkilosto_ryhmat (Staff Groups Assignment)
```sql
CREATE TABLE henkilosto_ryhmat (
    id SERIAL PRIMARY KEY,
    henkilosto_id INTEGER REFERENCES henkilosto(id) ON DELETE CASCADE,
    ryhma VARCHAR(50) NOT NULL,
    luotu TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

### kirjautumiset (Attendance Records)
```sql
CREATE TABLE kirjautumiset (
    id SERIAL PRIMARY KEY,
    lapsi_id INTEGER REFERENCES lapset(id) ON DELETE CASCADE,
    timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    tyyppi VARCHAR(10) NOT NULL CHECK (tyyppi IN ('TULO', 'LAHTO')),
    kirjaaja_id INTEGER REFERENCES henkilosto(id),
    huomiot TEXT
);
```

### vasu_suunnitelmat (VASU Plans)
```sql
CREATE TABLE vasu_suunnitelmat (
    id SERIAL PRIMARY KEY,
    lapsi_id INTEGER REFERENCES lapset(id) ON DELETE CASCADE,
    kehitystavoitteet TEXT,
    tuen_tarve TEXT,
    arviointi TEXT,
    luotu TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    paivitetty TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    luoja_id INTEGER REFERENCES henkilosto(id),
    versio INTEGER DEFAULT 1
);
```

### audit_log (Audit Trail)
```sql
CREATE TABLE audit_log (
    id SERIAL PRIMARY KEY,
    kayttaja_id INTEGER REFERENCES henkilosto(id),
    toiminto VARCHAR(50) NOT NULL, -- CREATE, UPDATE, DELETE, LOGIN, etc.
    taulu VARCHAR(50) NOT NULL,
    kohde_id INTEGER,
    vanhat_arvot JSONB,
    uudet_arvot JSONB,
    timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    ip_osoite INET,
    user_agent TEXT
);
```

## Indexes for Performance

```sql
-- Attendance queries
CREATE INDEX idx_kirjautumiset_lapsi_timestamp ON kirjautumiset(lapsi_id, timestamp DESC);
CREATE INDEX idx_kirjautumiset_timestamp ON kirjautumiset(timestamp DESC);

-- Child lookups
CREATE INDEX idx_lapset_ryhma ON lapset(ryhma) WHERE poistettu = FALSE;
CREATE INDEX idx_lapset_nimi ON lapset(sukunimi, etunimi) WHERE poistettu = FALSE;

-- Staff group assignments
CREATE INDEX idx_henkilosto_ryhmat_staff ON henkilosto_ryhmat(henkilosto_id);
CREATE INDEX idx_henkilosto_ryhmat_group ON henkilosto_ryhmat(ryhma);

-- VASU plans
CREATE INDEX idx_vasu_lapsi ON vasu_suunnitelmat(lapsi_id);

-- Audit log
CREATE INDEX idx_audit_timestamp ON audit_log(timestamp DESC);
CREATE INDEX idx_audit_kayttaja ON audit_log(kayttaja_id, timestamp DESC);
```

## Views for Common Queries

### Current Attendance View
```sql
CREATE VIEW nykyinen_lasnaolijat AS
SELECT DISTINCT ON (k1.lapsi_id) 
    l.id,
    l.etunimi,
    l.sukunimi,
    l.ryhma,
    k1.timestamp as viimeisin_kirjautuminen,
    k1.tyyppi
FROM kirjautumiset k1
JOIN lapset l ON k1.lapsi_id = l.id
WHERE l.poistettu = FALSE
ORDER BY k1.lapsi_id, k1.timestamp DESC;
```

### Staff Ratio View
```sql
CREATE VIEW henkilosto_suhde AS
SELECT 
    hr.ryhma,
    COUNT(DISTINCT hr.henkilosto_id) as henkilosto_maara,
    COUNT(DISTINCT nla.id) as lapsi_maara,
    CASE 
        WHEN COUNT(DISTINCT nla.id) = 0 THEN 0
        ELSE ROUND(COUNT(DISTINCT nla.id)::numeric / COUNT(DISTINCT hr.henkilosto_id), 2)
    END as suhde
FROM henkilosto_ryhmat hr
LEFT JOIN nykyinen_lasnaolijat nla ON hr.ryhma = nla.ryhma AND nla.tyyppi = 'TULO'
JOIN henkilosto h ON hr.henkilosto_id = h.id
WHERE h.aktiivinen = TRUE
GROUP BY hr.ryhma;
```

## Data Constraints and Business Rules

### Child Age Calculation
```sql
-- Function to calculate age in years
CREATE OR REPLACE FUNCTION laske_ika(syntymaika DATE)
RETURNS INTEGER AS $$
BEGIN
    RETURN EXTRACT(YEAR FROM AGE(syntymaika));
END;
$$ LANGUAGE plpgsql;
```

### Staff Ratio Validation
```sql
-- Function to check if staff ratio is within legal limits
CREATE OR REPLACE FUNCTION tarkista_henkilosto_suhde(ryhma_nimi VARCHAR)
RETURNS BOOLEAN AS $$
DECLARE
    alle_3v_maara INTEGER;
    yli_3v_maara INTEGER;
    henkilosto_maara INTEGER;
    max_alle_3v INTEGER;
    max_yli_3v INTEGER;
BEGIN
    -- Count children under and over 3 years old currently present
    SELECT 
        COUNT(CASE WHEN laske_ika(l.syntymaika) < 3 THEN 1 END),
        COUNT(CASE WHEN laske_ika(l.syntymaika) >= 3 THEN 1 END)
    INTO alle_3v_maara, yli_3v_maara
    FROM nykyinen_lasnaolijat nla
    JOIN lapset l ON nla.id = l.id
    WHERE nla.ryhma = ryhma_nimi AND nla.tyyppi = 'TULO';
    
    -- Count active staff in group
    SELECT COUNT(DISTINCT hr.henkilosto_id)
    INTO henkilosto_maara
    FROM henkilosto_ryhmat hr
    JOIN henkilosto h ON hr.henkilosto_id = h.id
    WHERE hr.ryhma = ryhma_nimi AND h.aktiivinen = TRUE;
    
    -- Calculate maximum allowed children
    max_alle_3v := henkilosto_maara * 4;  -- 1:4 ratio for under 3
    max_yli_3v := henkilosto_maara * 7;   -- 1:7 ratio for over 3
    
    -- Check if within legal limits
    RETURN (alle_3v_maara <= max_alle_3v AND yli_3v_maara <= max_yli_3v);
END;
$$ LANGUAGE plpgsql;
```

## GDPR Compliance Features

### Soft Delete Implementation
- All child records use `poistettu` flag instead of hard deletion
- `poistettu_aika` timestamp tracks when record was marked deleted
- Views automatically filter out deleted records

### Data Anonymization Function
```sql
CREATE OR REPLACE FUNCTION anonymisoi_lapsi_data(lapsi_id INTEGER)
RETURNS VOID AS $$
BEGIN
    -- Anonymize child data while keeping structure for statistics
    UPDATE lapset SET
        etunimi = 'ANONYMIZED',
        sukunimi = 'ANONYMIZED',
        erityistarpeet = NULL,
        allergiat = NULL
    WHERE id = lapsi_id;
    
    -- Remove parent information
    DELETE FROM vanhemmat WHERE lapsi_id = lapsi_id;
    
    -- Anonymize VASU plans
    UPDATE vasu_suunnitelmat SET
        kehitystavoitteet = 'ANONYMIZED',
        tuen_tarve = 'ANONYMIZED',
        arviointi = 'ANONYMIZED'
    WHERE lapsi_id = lapsi_id;
END;
$$ LANGUAGE plpgsql;
```