import json, os, subprocess, sys

EDGE = r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe'
prof = os.path.join(os.path.dirname(sys.argv[1]), 'edge-prof')
only = set(sys.argv[2:])
for r in json.load(open(sys.argv[1])):
    if only and os.path.basename(r['png']) not in only:
        continue
    url = 'file:///' + r['html'].replace(os.sep, '/')
    subprocess.run([EDGE, '--headless=new', '--disable-gpu', '--hide-scrollbars', f'--user-data-dir={prof}',
                    '--force-device-scale-factor=2', '--allow-file-access-from-files',
                    f'--window-size={r["w"]},{r["h"]}', f'--screenshot={r["png"]}', url],
                   timeout=90, capture_output=True)
    print(os.path.basename(r['png']), os.path.getsize(r['png']) if os.path.exists(r['png']) else 'YOK')
