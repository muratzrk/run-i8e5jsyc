from pathlib import Path
dest = Path('/output/entry.txt')
joke = 'No alarm, no keys, no me. Just a cat, a mouse, and a box of treats. But the treats were actually cookies from the kitchen.'
dest.write_text(joke, encoding='utf-8')
