"""Run from any directory with Python 3.10 or newer."""
from pathlib import Path
import re

root = Path(__file__).resolve().parent
def checks(path):
    return [x.lower() == 'x' for x in re.findall(r'^- \[([ xX])\]', path.read_text(encoding='utf-8'), re.M)]

months = checks(root / 'README.md')
assert len(months) == 12
done = sum(months)
hours = 0
for number, reviewed in enumerate(months, 1):
    path = root / 'months' / f'{number:02}.md'
    text = path.read_text(encoding='utf-8')
    title = text.splitlines()[0][2:]
    hours += int(re.search(r'(\d+)h', title)[1])
    topics = checks(path)
    subtasks = re.findall(r'^  - \[([ xX])\]', text, re.M)
    assert len(topics) == 6 and len(subtasks) == 12, path
    done += sum(topics)
    print(f'{sum(topics)}/6  {title}')
    for j, marked in enumerate(topics):
        if marked and ' ' in subtasks[2*j:2*j+2]:
            print(f'  Check unfinished subtasks for topic {j+1}')
    if reviewed and not all(topics):
        print('  Month marked complete before all topics passed')
assert hours == 506
print(f'{done}/84 reviewed ({done/84:.1%}) | {hours} hours planned')
