"""Pure cover aggregation; motion and stationary states are exclusive."""
from math import isfinite

STATES = ('open', 'closed', 'opening', 'closing', 'unavailable')
METRICS = ('total', *STATES, 'position_average', 'status')
EXTRA = ('no_area', 'no_floor', 'availability_percentage', 'position_known')

def summarize(rows):
    result = dict.fromkeys(STATES, 0)
    positions = []
    for state, position in rows:
        key = state if state in STATES else 'unavailable'
        result[key] += 1
        if key != 'unavailable' and isinstance(position, (int, float)) and not isinstance(position, bool) and isfinite(position) and 0 <= position <= 100:
            positions.append(position)
    result['total'] = sum(result.values())
    result['position_known'] = len(positions)
    result['position_average'] = round(sum(positions)/len(positions), 1) if positions else None
    return result

def status(d):
    if not d['total']:
        return 'Sem estores'
    if d['closed'] == d['total']:
        return 'Tudo Fechado'
    if d['unavailable'] == d['total']:
        return 'Tudo Indisponível'
    labels = {'open':'aberto(s)', 'opening':'em abertura', 'closing':'em fecho', 'unavailable':'indisponível(is)'}
    parts = [f'{d[k]} {v}' for k,v in labels.items() if d[k]]
    return ' · '.join(parts) or 'Tudo Fechado'
