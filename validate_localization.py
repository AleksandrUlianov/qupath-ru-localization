from pathlib import Path
from collections import Counter
import hashlib
import re
import sys

ROOT = Path(__file__).resolve().parent
EN = ROOT / 'source/qupath-gui-strings.properties'
RU = ROOT / 'dist/qupath-gui-strings_ru.properties'
REPORT = ROOT / 'reports/QP-VAL-001-local.txt'
EXPECTED_KEYS = 894
EXPECTED_LINES = 1083
EXPECTED_EN_BLOB = '34cdde097af66e4f44b72d86c2442dde48e60708'
EXPECTED_RU_BLOB = 'e9d0d12661ba0aed1741b907c74f0e317ce0e002'
issues = []
report = []

def check(ok, message):
    if not ok:
        issues.append(message)

def blob(data):
    return hashlib.sha1(f'blob {len(data)}\0'.encode() + data).hexdigest()

def continued(line):
    return (len(line) - len(line.rstrip('\\'))) % 2 == 1

# Java Properties recognizes only CR, LF and CRLF as line separators.
def physical(text):
    lines = re.split(r'\r\n|\r|\n', text)
    if lines[-1] == '':
        lines.pop()
    return lines

def split_property(line):
    line = line.lstrip(' \t\f')
    i = 0
    while i < len(line):
        if line[i] == '\\':
            i += 2
            continue
        if line[i] in '=:\t\f ':
            break
        i += 1
    key = line[:i]
    tail = line[i:].lstrip(' \t\f')
    if tail.startswith(('=', ':')):
        tail = tail[1:]
    return key, tail.lstrip(' \t\f')

def unescape(s):
    def replace(m):
        v = m.group(1)
        if v.startswith('u'):
            if not re.fullmatch(r'u[0-9a-fA-F]{4}', v):
                raise ValueError('Malformed Unicode escape: ' + m.group(0))
            return chr(int(v[1:], 16))
        return {'t':'\t','n':'\n','r':'\r','f':'\f'}.get(v,v)
    return re.sub(r'\\(u.{0,4}|[^u])', replace, s)

def parse(path, label):
    data = path.read_bytes()
    text = data.decode('utf-8', errors='strict')
    check(not text.startswith('\ufeff'), f'{label}: unexpected UTF-8 BOM')
    lines = physical(text)
    entries, layout = [], []
    i = 0
    while i < len(lines):
        start = i
        line = lines[i]
        stripped = line.lstrip(' \t\f')
        if not stripped or stripped.startswith(('#','!')):
            layout.append(('comment' if stripped else 'blank', line))
            i += 1
            continue
        logical = line
        while continued(lines[i]):
            layout.append(('continuation-start' if i == start else 'continuation', None))
            i += 1
            if i == len(lines):
                issues.append(f'{label}:{start+1}: dangling continuation')
                logical = logical[:-1]
                break
            logical = logical[:-1] + lines[i].lstrip(' \t\f')
        if i < len(lines):
            layout.append(('property' if i == start else 'continuation-end', None))
        key, value = split_property(logical)
        try:
            decoded_key, decoded_value = unescape(key), unescape(value)
        except ValueError as exc:
            issues.append(f'{label}:{start+1}: {exc}')
            decoded_key, decoded_value = key, value
        entries.append((decoded_key, key, value, decoded_value, start+1, i-start+1))
        i += 1
    report.extend([f'{label}: {path}', f'  Bytes: {len(data)}', f'  Physical lines: {len(lines)}', f'  Keys: {len(entries)}; unique: {len(set(e[0] for e in entries))}', f'  SHA-256: {hashlib.sha256(data).hexdigest()}', f'  Git blob: {blob(data)}'])
    check(len(lines)==EXPECTED_LINES, f'{label}: expected {EXPECTED_LINES} physical lines, got {len(lines)}')
    check(len(entries)==EXPECTED_KEYS, f'{label}: expected {EXPECTED_KEYS} keys, got {len(entries)}')
    for key,count in Counter(e[0] for e in entries).items():
        check(count==1, f'{label}: duplicate key {key!r} ({count})')
    return data, entries, layout

# Java Formatter conversions and MessageFormat argument references.
PRINTF = re.compile(r'%(?:\d+\$)?[-#+ 0,(<]*\d*(?:\.\d+)?(?:[tT][a-zA-Z]|[bBhHsScCdoxXeEfgGaA%n])')
MESSAGE = re.compile(r'\{\d+(?:,[^{}]*)?\}')
ESCAPE = re.compile(r'\\(?:u[0-9a-fA-F]{4}|.)')

def printf_tokens(key, value):
    # Literal percentages in prose can resemble Java Formatter flags.
    # Mask only unambiguous prose patterns (word continuation required).
    value = re.sub(r'%(?= +[A-Za-z]{2,}\b| +\([A-Za-z]{2,}\b)', '\u0000', value)
    return PRINTF.findall(value)

def tokens(key, value):
    return (Counter(printf_tokens(key, value)), Counter(MESSAGE.findall(value)), Counter(ESCAPE.findall(value)), value.count('{{'), value.count('}}'))

def main():
    en_data, en, en_layout = parse(EN, 'EN')
    ru_data, ru, ru_layout = parse(RU, 'RU')
    check(blob(en_data)==EXPECTED_EN_BLOB, 'EN: source baseline Git blob mismatch')
    check(blob(ru_data)==EXPECTED_RU_BLOB, 'RU: assembly baseline Git blob mismatch')
    ek, rk = [e[0] for e in en], [e[0] for e in ru]
    for key in sorted(set(ek)-set(rk)): issues.append(f'Missing key: {key}')
    for key in sorted(set(rk)-set(ek)): issues.append(f'Unexpected key: {key}')
    if ek != rk:
        for i,(a,b) in enumerate(zip(ek,rk),1):
            if a!=b:
                issues.append(f'Key order: position {i}: EN={a!r}; RU={b!r}')
                break
    for i,(a,b) in enumerate(zip(en_layout,ru_layout),1):
        check(a==b, f'Physical layout/comment mismatch at line {i}: EN={a!r}; RU={b!r}')
    check(len(en_layout)==len(ru_layout), 'Physical layout lengths differ')
    rm = {e[0]:e for e in ru}
    for key, raw, value, decoded, line, span in en:
        if key not in rm: continue
        _, rraw, rv, rd, rl, rs = rm[key]
        prefix = f'{key} (EN:{line}, RU:{rl})'
        check(raw==rraw, f'{prefix}: raw key spelling differs')
        check(span==rs, f'{prefix}: physical span {span} != {rs}')
        check(not decoded.strip() or bool(rd.strip()), f'{prefix}: new empty value')
        for name,a,b in zip(('printf','MessageFormat','escapes','opening double braces','closing double braces'),tokens(key, value),tokens(key, rv)):
            check(a==b, f'{prefix}: {name} mismatch: EN={a}; RU={b}')
        # Unindexed printf arguments are positional; order matters.
        check(printf_tokens(key, value)==printf_tokens(key, rv), f'{prefix}: printf token sequence differs')
    report.append('Java runtime validation: NOT RUN')
    report.append('Semantic translation validation: OUT OF SCOPE')

try:
    main()
except (OSError, UnicodeError) as exc:
    report.append(f'BLOCKED: {exc}')
    status = 'BLOCKED'
else:
    status = 'FAIL' if issues else 'PASS'
report.extend(['', f'Findings: {len(issues)}', *issues, '', f'QP-VAL-001: {status}'])
output = '\n'.join(report) + '\n'
REPORT.parent.mkdir(parents=True, exist_ok=True)
REPORT.write_text(output, encoding='utf-8')
print(output)
print(f'Report: {REPORT}')
sys.exit({'PASS':0,'FAIL':1,'BLOCKED':2}[status])
