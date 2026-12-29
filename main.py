import os
import re

SPECIAL = re.compile(rb'[",]')

def count_fields(line):
    if b'"' not in line:
        return line.count(b',') + 1
    fields = 1
    in_quotes = False
    skip_until = -1
    for match in SPECIAL.finditer(line):
        pos = match.start()
        if pos <= skip_until:
            continue
        ch = line[pos]
        if ch == 34:  # double-quote
            if in_quotes and pos + 1 < len(line) and line[pos + 1] == 34:
                skip_until = pos + 1
            else:
                in_quotes = not in_quotes
        elif not in_quotes:  # comma outside quotes
            fields += 1
    return fields

def main():
    names = os.listdir('/input')
    name = names[0]
    with open('/input/' + name, 'rb') as f:
        data = f.read()
    lines = data.split(b'\n')
    if lines and lines[-1] == b'':
        lines.pop()
    out = '\n'.join(str(count_fields(line)) for line in lines)
    if lines:
        out += '\n'
    os.makedirs('/output', exist_ok=True)
    out_name = name[:-3] + '.out' if name.endswith('.in') else name + '.out'
    with open('/output/' + out_name, 'w', encoding='ascii', newline='\n') as f:
        f.write(out)

if __name__ == '__main__':
    main()
