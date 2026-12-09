#!/usr/bin/env python3
"""Read-only callback phase analysis; not a playback control or clock guess."""
import argparse
import hashlib
import json
from pathlib import Path
from transcoded_latency_evidence import push_seek_phases


def summarize(receipt):
    report={'scope':'within-device callbacks; upstream wait includes server/encoder/transport, not proven attribution',
            'passedGate':receipt.get('passed'),'rows':[],
            'restoration':{key:receipt.get(key) for key in ('userPreferenceVerification','finalActivity','finalProviderSessions')},
            'restoredSitePolicy':receipt.get('runtimeSiteRestore',{}).get('value'),
            'restoredPower':receipt.get('powerRestore',{}).get('restored')}
    for row in receipt['rows']:
        if row['mode']!='transcoded_push':continue
        events=[json.loads(line) for line in Path(row['trace']).read_text().splitlines() if line.strip()]
        samples=[]
        for sample in row['samples']:
            phases=push_seek_phases(events,sample['afterMonotonicMs'])
            samples.append(dict(targetMs=sample['targetMs'],verifierWallMs=sample['observedMs'],**phases))
        report['rows'].append({'mode':row['mode'],'observedStartupMs':row['firstObservedAvMs'],
                               'seeks':samples,'producerAtStart':row.get('gpuProducerAtStart'),
                               'terminalRestartVerified':row.get('terminalRestart',{}).get('verified',False)})
    if not report['rows']:raise ValueError('No actual Transcoded Push rows')
    return report


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('receipt',type=Path);parser.add_argument('--output',type=Path,required=True)
    args=parser.parse_args()
    report=summarize(json.loads(args.receipt.read_text()))
    report['sourceReceiptSha256']=hashlib.sha256(args.receipt.read_bytes()).hexdigest()
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(report,indent=2))
