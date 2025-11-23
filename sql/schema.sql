-- Entities
CREATE TABLE entities (
	id TEXT PRIMARY KEY, 
	caption TEXT,
	schema TEXT, -- "Person", "Company", etc.
	is_target BOOLEAN DEFAULT FALSE,
	first_seen TIMESTAMP,
	last_seen TIMESTAMP,
	last_change TIMESTAMP,
	properties JSONB
);

CREATE INDEX idx_schema ON entities(schema);
CREATE INDEX idx_properties ON entities USING GIN (properties);

-- Relashionships
CREATE TABLE relationships (
    id SERIAL PRIMARY KEY,
    source_id TEXT,
    target_id TEXT,
    type TEXT,
    description TEXT,
    start_date TIMESTAMP,          
    edge_entity_id TEXT,
    
    FOREIGN KEY (source_id) REFERENCES entities(id),
    FOREIGN KEY (target_id) REFERENCES entities(id)
);

CREATE INDEX idx_rel_source ON relationships(source_id);
CREATE INDEX idx_rel_target ON relationships(target_id);