"""Price and event-time validation shared by manual and collector writes."""
import datetime as dt
import math
import re
import unicodedata

_CUR_PREFIX = re.compile(r'^(?:¥|￥|\$|€|£|₩|₹|R\$|RM|Rp)\s*')
_CUR_CODE = re.compile(r'^(?:USD|EUR|CNY|JPY|GBP|KRW|HKD)\s*', re.I)


def amount(value, field='价格', minimum=0):
    if isinstance(value,bool): raise ValueError(field+'必须是数字')
    if isinstance(value, str):
        t = unicodedata.normalize('NFKC', value).strip()
        t = _CUR_PREFIX.sub('', t)
        t = _CUR_CODE.sub('', t)
        if t.endswith('元'):
            t = t[:-1].strip()
        v = t.replace(' ', '')
        if re.search(r',\d{2}$', v) and '.' in v:
            v = v.replace('.', '').replace(',', '.')
        elif re.search(r',\d{2}$', v):
            v = v.replace(',', '.')
        else:
            v = v.replace(',', '')
        value = v
    try: value=float(value)
    except (ValueError,TypeError,OverflowError): raise ValueError(field+'必须是数字')
    if not math.isfinite(value) or value < minimum: raise ValueError(field+'必须是有限非负数')
    return value

def timestamp(value):
    """Naive input keeps historical UTC contract; explicit offsets normalize to UTC."""
    if value in (None,''): return None
    if isinstance(value, bool):
        raise ValueError('时间必须为 ISO 8601')
    if isinstance(value, (int, float)):
        value = str(int(value) if float(value).is_integer() else value)
    if not isinstance(value,str): raise ValueError('时间必须为 ISO 8601')
    raw = value.strip()
    if re.fullmatch(r'\d{10,13}(?:\.\d+)?', raw):
        n = float(raw)
        if n >= 1e12:  # milliseconds
            n = n / 1000.0
        try:
            parsed = dt.datetime.fromtimestamp(n, tz=dt.timezone.utc)
        except (ValueError, OverflowError, OSError):
            raise ValueError('时间必须为 ISO 8601')
        return parsed.strftime('%Y-%m-%d %H:%M:%S')
    s = unicodedata.normalize('NFKC', raw).replace('Z','+00:00')
    s = re.sub(r'^(\d{4})/(\d{1,2})/(\d{1,2})', lambda m: f"{m.group(1)}-{int(m.group(2)):02d}-{int(m.group(3)):02d}", s)
    try:
        parsed=dt.datetime.fromisoformat(s)
        if parsed.tzinfo is None: parsed=parsed.replace(tzinfo=dt.timezone.utc)
        return parsed.astimezone(dt.timezone.utc).strftime('%Y-%m-%d %H:%M:%S')
    except (ValueError,OverflowError): raise ValueError('时间必须为 ISO 8601')

def observations(prices):
    """Ignore legacy malformed/nonfinite rows; stable event-time ordering for forecasting."""
    out=[]
    for i,row in enumerate(prices):
        try:
            value=amount(row.get('price') if isinstance(row,dict) else row)
            ts=timestamp(row.get('ts')) if isinstance(row,dict) else None
        except (ValueError,TypeError): continue
        out.append((ts,i,value))
    if out and all(ts is not None for ts,_,_ in out): out.sort(key=lambda r:(r[0],r[1]))
    return out
