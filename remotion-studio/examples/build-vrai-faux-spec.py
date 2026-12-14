import json

words = json.load(open('words.json'))

# Merge standalone punctuation into the previous token so karaoke never
# highlights a lone ":" or "?".
merged = []
for t, s, e in words:
    if t in {':', '?', '!', '.', ','} and merged:
        # French typography: a narrow no-break space before : ? ! (not . ,).
        sep = '\u202f' if t in {':', '?', '!'} else ''
        merged[-1][0] += sep + t
        merged[-1][2] = e
    else:
        merged.append([t, s, e])

# Caption groups, as token counts over the merged list.
groups = [12, 4, 10, 4, 11, 4, 11, 10, 11]
assert sum(groups) == len(merged), (sum(groups), len(merged))

captions, i = [], 0
for n in groups:
    chunk = merged[i:i + n]
    i += n
    captions.append({
        'start': chunk[0][1],
        'end': chunk[-1][2],
        'text': ' '.join(c[0] for c in chunk),
        'words': [{'text': c[0], 'start': c[1], 'end': c[2]} for c in chunk],
    })

# Shots follow the narration beats; durations sum to the audio length.
beats = [(0, 3.80), (3.80, 9.95), (9.95, 15.80), (15.80, 22.04), (22.04, 28.60)]
# Big centred numeral + label: fills the empty middle band of a text-led shot.
titles = [
    ('90%', 'ACHÈTENT UN FAUX'),
    ('1', 'LA BRILLANCE'),
    ('2', 'LE TOUCHER'),
    ('3', 'LE LAVAGE'),
    ('QUE DU VRAI', None),
]

shots = []
for (a, b), (title, subtitle) in zip(beats, titles):
    shot = {'type': 'gradient', 'durationInSeconds': round(b - a, 2), 'title': title}
    if subtitle:
        shot['subtitle'] = subtitle
    shots.append(shot)

spec = {
    'brand': 'BAZIN MARI FALAH',
    'accent': '#f5c542',
    'dark': '#0c1130',
    'dark2': '#1f2650',
    'audioFile': '/tmp/claude-0/s/518387641815/scratchpad/vo_vrai_faux.mp3',
    'tagline': '',
    'ctaDurationInSeconds': 0,
    'transitionSeconds': 0.3,
    'showVignette': True,
    'shots': shots,
    'captions': captions,
}
json.dump(spec, open('/home/user/arcads-claude-code/remotion-studio/examples/vrai-faux-bazin.json', 'w'),
          ensure_ascii=False, indent=2)
print('shots total:', round(sum(s['durationInSeconds'] for s in shots), 2), 's')
print('captions:', len(captions), '| last caption ends:', captions[-1]['end'])
for c in captions:
    print(f"  {c['start']:6.2f} → {c['end']:6.2f}  {c['text'][:62]}")
