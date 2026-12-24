"""Workshop kayıtlarının ŞİFRELİ yedeği. Anahtar burada yoktur; içerik okunamaz, yalnız kopyalanır."""
import json, sys, time, urllib.error, urllib.parse, urllib.request
KOL = 'https://firestore.googleapis.com/v1/projects/shaped-totem-481514-c5/databases/(default)/documents/ozgun_workshop_kayit'
hepsi, sayfa = [], ''
try:
    while True:
        u = KOL + '?pageSize=300' + ('&pageToken=' + urllib.parse.quote(sayfa) if sayfa else '')
        with urllib.request.urlopen(u, timeout=30) as y:
            j = json.load(y)
        hepsi += j.get('documents', [])
        sayfa = j.get('nextPageToken')
        if not sayfa:
            break
except urllib.error.HTTPError as e:
    try: durum = json.load(e).get('error', {}).get('status', '')
    except Exception: durum = ''
    print(f'::warning::Liste okunamadi: HTTP {e.code} {durum}. Eski yedek korunuyor.')
    sys.exit(0)
def dolu(d): return d.get('fields', {}).get('v', {}).get('stringValue')
belgeler = [{'name': d['name'], 'fields': d['fields']} for d in hepsi if dolu(d)]
json.dump({'t': int(time.time() * 1000), 'documents': belgeler}, open(sys.argv[1], 'w'))
print(f'::notice::Okundu: {len(hepsi)} belge, yedeklenen {len(belgeler)}')
