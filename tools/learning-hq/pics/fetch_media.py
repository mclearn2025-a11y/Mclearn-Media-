#!/usr/bin/env python3
"""Brings real photos and short video clips from Wikimedia Commons into the learning app.
Usage: python3 fetch_media.py [media-list.txt]      Needs: internet, ffmpeg, Pillow.
For every line in the list it asks Commons for the license. Only public domain, CC0 and CC BY files are kept
(never share-alike, non-commercial or no-changes licenses). Photos become 480 x 480 JPEGs, clips become short silent MP4s.
Writes learn/pics/photo, learn/clips, both CREDITS.txt files, photos.txt and clips.txt. Then run build.py and rebuild the app."""
import html, io, json, os, re, subprocess, sys, tempfile, time, urllib.parse, urllib.request
H = os.path.dirname(os.path.abspath(__file__)); LEARN = os.environ.get('LEARN') or os.path.join(H, '..', '..', '..', 'learn'); DATA = os.environ.get('DATA') or H
API = os.environ.get('COMMONS_API', 'https://commons.wikimedia.org/w/api.php'); UA = 'LearningAppMediaHelper/1.0 (https://mclearn-media.pages.dev)'
OK = re.compile(r'^(public domain|pd\b.*|cc0( 1\.0)?|cc by [1-4]\.\d( [a-z]{2})?|attribution|no restrictions)$', re.I)
def get(u, tries=4):
    for n in range(tries):
        try:
            with urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': UA}), timeout=120) as r: return r.read()
        except Exception as e:
            if n == tries - 1: raise
            time.sleep(4 * (n + 1))
def info(name, width=0):
    q = {'action': 'query', 'format': 'json', 'formatversion': 2, 'prop': 'imageinfo', 'iiprop': 'url|size|extmetadata', 'iiextmetadatafilter': 'LicenseShortName|Artist|LicenseUrl', 'titles': 'File:' + name}
    if width: q['iiurlwidth'] = width
    p = json.loads(get(API + '?' + urllib.parse.urlencode(q)))['query']['pages'][0]
    if 'imageinfo' not in p: raise ValueError('not found on Commons')
    i = p['imageinfo'][0]; m = i.get('extmetadata', {}); txt = lambda k: re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', m.get(k, {}).get('value', '')))).strip()
    lic = txt('LicenseShortName')
    if not OK.match(lic): raise ValueError(f'license not allowed: {lic or "none listed"}')
    if re.match(r'(cc by|attribution)', lic, re.I) and not txt('Artist'): raise ValueError('needs a credit but no author is listed')
    return i, lic, (txt('Artist') or 'author not listed')[:110]
def main():
    from PIL import Image, ImageOps
    PH, CL = os.path.join(LEARN, 'pics', 'photo'), os.path.join(LEARN, 'clips'); os.makedirs(PH, exist_ok=True)
    photos, clips, pc, cc, bad = [], [], [], [], []
    for l in open(sys.argv[1] if len(sys.argv) > 1 else os.path.join(H, 'media-list.txt'), encoding='utf-8'):
        if not l.strip() or l[0] == '#': continue
        F = [x.strip() for x in l.split(' | ')]; kind, key, uses, name = F[:4]
        assert re.fullmatch(r'[\w-]+', key), key
        try:
            i, lic, who = info(name, 960 if kind == 'photo' else 0); page = 'https://commons.wikimedia.org/wiki/File:' + urllib.parse.quote(name.replace(' ', '_')); credit = f'"{os.path.splitext(name)[0]}" by {who}. {lic}. {page}'
            if kind == 'photo':
                im = ImageOps.exif_transpose(Image.open(io.BytesIO(get(i.get('thumburl') or i['url'])))).convert('RGB')
                if min(im.size) < 300: raise ValueError(f'too small: {im.size}')
                ImageOps.fit(im, (480, 480), Image.LANCZOS).save(os.path.join(PH, key + '.jpg'), quality=82, progressive=True)
                photos += [f'{e} {key}' for e in uses.split()]; pc.append(f'{key}.jpg: {credit} Cropped and resized.')
            else:
                if i.get('size', 0) > 900e6: raise ValueError('file is over 900 MB')
                os.makedirs(CL, exist_ok=True); start, secs, title = F[4:7]; out = os.path.join(CL, key)
                with tempfile.NamedTemporaryFile(suffix=os.path.splitext(name)[1]) as t:
                    t.write(get(i['url'])); t.flush()
                    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', start, '-i', t.name, '-t', secs, '-an', '-vf', "scale='min(854,iw)':-2,fps=25,format=yuv420p", '-c:v', 'libx264', '-preset', 'slow', '-crf', '27', '-movflags', '+faststart', out + '.mp4'], check=True)
                n = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', out + '.mp4'], capture_output=True, text=True).stdout or 0)
                if n < 1.5: raise ValueError(f'clip came out only {n:.1f} seconds long')
                subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(n / 3), '-i', out + '.mp4', '-frames:v', '1', '-q:v', '4', out + '.jpg'], check=True)
                clips.append(f'{key} | {uses} | {title}'); cc.append(f'{key}.mp4: {credit} Shortened, resized, sound removed.')
            print('ok  ', kind, key, '|', lic, '|', who)
        except Exception as e: bad.append(f'{kind} {key}: {e}'); print('SKIP', kind, key, '|', e)
        time.sleep(float(os.environ.get('WAIT', 1)))
    # Photos that were already in the app stay unless the list replaces them.
    old = os.path.join(DATA, 'photos.txt'); have = {p.split()[0] for p in photos}
    keep = [x.strip() for x in open(old, encoding='utf-8')] if os.path.exists(old) else []
    open(old, 'w', encoding='utf-8').write('\n'.join([k for k in keep if k and k.split()[0] not in have] + photos) + '\n')
    c = os.path.join(LEARN, 'pics', 'CREDITS.txt'); s = open(c, encoding='utf-8').read(); a, z = 'Photos from Wikimedia Commons\n', '\nMIT License (Fluent Emoji)'
    if a in s: s = s[:s.index(a)] + s[s.index(z) + 1:]
    k = s.index(z) + 1; open(c, 'w', encoding='utf-8').write(s[:k] + a + '\n'.join(pc) + '\n\n' + s[k:])
    if clips:
        open(os.path.join(DATA, 'clips.txt'), 'w', encoding='utf-8').write('\n'.join(clips) + '\n')
        open(os.path.join(CL, 'CREDITS.txt'), 'w', encoding='utf-8').write('Real video clips in McLearn Learning Headquarters\n\n' + '\n'.join(cc) + '\n')
    print(f'\n{len(pc)} photos, {len(clips)} clips, {len(bad)} skipped'); [print('  -', b) for b in bad]
    if not pc and not clips: sys.exit('Nothing was brought in.')
main()
