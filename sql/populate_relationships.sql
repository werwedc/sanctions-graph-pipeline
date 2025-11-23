INSERT INTO public.relationships (source_id, target_id, type, description, start_date, edge_entity_id)
SELECT 
    s.value,
    o.value,
    'association',
    properties #>> '{role, 0}',
    
    CASE 
        WHEN LENGTH(properties #>> '{startDate, 0}') = 4 
            THEN (properties #>> '{startDate, 0}' || '-01-01')::timestamp
        
        WHEN LENGTH(properties #>> '{startDate, 0}') = 7 
            THEN (properties #>> '{startDate, 0}' || '-01')::timestamp
            
        ELSE NULLIF(properties #>> '{startDate, 0}', '')::timestamp
    END,
    
    id
FROM entities
CROSS JOIN jsonb_array_elements_text(properties -> 'subject') as s
CROSS JOIN jsonb_array_elements_text(properties -> 'object') as o
WHERE schema = 'UnknownLink';

INSERT INTO public.relationships (source_id, target_id, type, description, start_date, edge_entity_id)
SELECT 
    o.value,
    a.value,
    'ownership',
    properties #>> '{role, 0}', 
    
    CASE 
        WHEN LENGTH(properties #>> '{startDate, 0}') = 4 
            THEN (properties #>> '{startDate, 0}' || '-01-01')::timestamp
        WHEN LENGTH(properties #>> '{startDate, 0}') = 7 
            THEN (properties #>> '{startDate, 0}' || '-01')::timestamp
        ELSE NULLIF(properties #>> '{startDate, 0}', '')::timestamp
    END,
    
    id
FROM entities
CROSS JOIN jsonb_array_elements_text(properties -> 'owner') as o
CROSS JOIN jsonb_array_elements_text(properties -> 'asset') as a
WHERE schema = 'Ownership';