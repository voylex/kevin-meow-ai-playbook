"""Compare manually transcribed US auto quotes offline. Python 3, no packages."""
import csv
import sys
from decimal import Decimal, InvalidOperation
from pathlib import Path

FIELDS = 'Name名称 Term期限 Start生效日 Payment付款 Liability责任险 Collision碰撞自付额 Comprehensive综合自付额 UM_UIM保障 Medical医疗 Other附加保障 Exclusions除外条件 Discounts折扣条件 Total含费总价 Fees已含费用 Verified已核实'.split()

def money(value):
    try:
        n = Decimal(value)
        if n.is_finite() and 0 <= n <= 10000000 and n == n.quantize(Decimal('0.01')):
            return n
    except InvalidOperation:
        pass
    raise ValueError('Check dollar amount / 请核对金额')

def check(row):
    missing = [k for k, v in zip(FIELDS, row) if v.lower() in ('','?','待确认','未知','unknown','tbd','pending')]
    if missing:
        raise ValueError('Missing / 请补充 ' + ', '.join(missing))
    if row[-1].upper() != 'YES':
        raise ValueError('Unverified / 待核实')
    total, fee = map(money, row[-3:-1])
    if total <= 0 or fee > total:
        raise ValueError('Check fees / 请核对含费总价')
    return total

def main(path):
    with Path(path).open(encoding='utf-8-sig',newline='') as f:
        data = [[x.strip() for x in row] for row in csv.reader(f,delimiter='\t') if any(x.strip() for x in row)]
    if not data or data[0] != FIELDS or len(data)<3 or any(len(row)!=len(FIELDS) for row in data):
        raise ValueError('Use the TSV template with a renewal and a quote / 请按模板填入续保及至少一份报价')
    base = data[1]
    price = check(base)
    for row in data[2:]:
        print(row[0],end='  ')
        try:
            total = check(row)
        except ValueError as err:
            print(err)
            continue
        diff = [f'{FIELDS[i]} ({base[i]} → {row[i]})' for i in range(1,12) if base[i].casefold()!=row[i].casefold()]
        if diff:
            print('Review / 条件不同  '+' | '.join(diff))
        else:
            label = 'Lower / 低' if price>total else 'Higher / 高' if price<total else 'Same / 相同'
            print(f'{label} ${abs(price-total):,.2f}')
if __name__=='__main__':
    try:
        main(sys.argv[1] if len(sys.argv)>1 else 'example.tsv')
    except (OSError,ValueError,csv.Error) as exc:
        sys.exit(str(exc))
