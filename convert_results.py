"""Convert Semgrep and Trivy JSON results into CSV files for triage."""
import json, csv, os

h = os.path.expanduser('~/results')

s = json.load(open(h + '/semgrep.json'))
with open(h + '/semgrep_findings.csv', 'w', newline='') as f:
    w = csv.writer(f)
    w.writerow(['Rule', 'File', 'Line', 'Severity', 'Message'])
    for r in s['results']:
        w.writerow([r['check_id'], r['path'], r['start']['line'],
                    r['extra'].get('severity', ''),
                    r['extra'].get('message', '').replace('\n', ' ')])

t = json.load(open(h + '/trivy.json'))
with open(h + '/trivy_findings.csv', 'w', newline='') as f:
    w = csv.writer(f)
    w.writerow(['CVE', 'Package', 'Installed', 'Fixed In', 'Severity', 'Title'])
    for res in t.get('Results', []):
        for v in res.get('Vulnerabilities', []) or []:
            w.writerow([v.get('VulnerabilityID', ''), v.get('PkgName', ''),
                        v.get('InstalledVersion', ''), v.get('FixedVersion', ''),
                        v.get('Severity', ''), v.get('Title', '')])

print('done')
