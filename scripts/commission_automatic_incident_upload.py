#!/usr/bin/env python3
"""Explicit Pro/stock175 incident-upload acceptance; no playback fault injection.

Temporarily disables only the opted-in diagnostic receiver for durable retry.
Restores receiver/general export settings in finally; keeps incident opt-in ON
only with --enable-on-pro. Does not restart a SageTV server or touch Core.
"""
import argparse,hashlib,json,re,time
from pathlib import Path
from sagetv_dev_mcp.adb import AdbClient
from sagetv_dev_mcp.config import load_config,load_test_environment
from sagetv_dev_mcp.core_mcp_api import CoreMcpApiClient
from mcp_smoke_test import MCPProcess,initialize
from mcp_seek_suite import call_dict
from mcp_push_stall_probe_gate import preference_values,REPORT_STATUS_KEYS

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--output',type=Path,required=True)
    p.add_argument('--enable-on-pro',action='store_true');args=p.parse_args()
    if not args.enable_on_pro or args.output.exists():p.error('Explicit --enable-on-pro and unique output required')
    cfg=load_config();env=load_test_environment()
    if env.device().get('alias')!='firetv-pro' or env.server().get('address')!='192.168.10.175':
        raise RuntimeError('Exact commissioned Pro/stock175 required')
    adb=AdbClient(cfg.device,cfg.dev_package,cfg.adb,cfg.aapt,cfg.install_timeout_seconds)
    client=MCPProcess();core=CoreMcpApiClient.discover(env.server()['address'])
    result={'task':'DIAG-015/VCE-024','passed':False,'inducedPlayerFaults':0,'rows':[]}
    receiver_original=None;general_original=None;baseline=None
    def call(name,fields=None):
        reply=call_dict(client,name,fields,timeout=45)
        if reply.get('ok') is False:raise RuntimeError(name+' refused: '+str(reply.get('error','')))
        return reply
    def status():return call('dev_server_diagnostics')
    def wait_for(predicate,budget=90):
        deadline=time.monotonic()+budget
        while True:
            value=status()
            if predicate(value):return value
            if time.monotonic()>deadline:raise RuntimeError('Diagnostic state deadline: '+str(value))
            time.sleep(1)
    def receiver(value):
        before=core._request('companion.config_get',setting='diagnostics.enabled')['value']
        if before!=value:core._request('companion.config_set',setting='diagnostics.enabled',expected=before,value=value,confirm=True)
        if core._request('companion.config_get',setting='diagnostics.enabled')['value']!=value:raise RuntimeError('Receiver CAS readback failed')
    try:
        initialize(client);call('adb_connect');adb.connect()
        if adb.device_info().get('ro.product.model')!='AFTKRT':raise RuntimeError('Wrong model')
        initial=call('dev_player_state')
        if initial.get('serverAddress')!='192.168.10.175' or initial.get('clientId')!=env.device()['client_id']:
            raise RuntimeError('Wrong connected device/server/UI')
        result['beforeHealth']={k:initial.get(k) for k in ('health_isPlaying','health_videoRendered','health_audioRendered','health_playbackSource')}
        baseline=preference_values(adb);result['originalPreferenceCount']=len(baseline)
        result['fileLoggingEnabled']='value="true"' in baseline.get('use_log_to_sdcard','')
        general_original=status().get('serverDiagnosticsEnabled')
        receiver_original=core._request('companion.config_get',setting='diagnostics.enabled')['value']
        if receiver_original!='true':raise RuntimeError('Approved configured receiver must be enabled before gate')
        call('dev_set_player_config',{'server_diagnostics_enabled':False,'automatic_incident_uploads':False})
        before=status();call('dev_server_diagnostics',{'action':'automatic_test'});time.sleep(2)
        off=status()
        if off.get('automaticPendingReports')!=before.get('automaticPendingReports') or off.get('automaticIncidentUploads') is not False:
            raise RuntimeError('Disabled incident option queued a report')
        result['rows'].append({'gate':'opt-out','passed':True})
        call('dev_set_player_config',{'automatic_incident_uploads':True})
        call('dev_server_diagnostics',{'action':'automatic_test'});first_requested=time.monotonic()
        first=wait_for(lambda s:s.get('automaticPendingReports')==0 and str(s.get('automaticIncidentStatus','')).startswith('Stored automatic report'))
        result['firstReceipt']=first['automaticIncidentStatus']
        if 'AUTO-test-' not in result['firstReceipt']:raise RuntimeError('Automatic filename missing')
        result['rows'].append({'gate':'automatic named upload','passed':True})
        # Respect the production30s callback-grouping budget; never weaken it for tests.
        while time.monotonic()-first_requested<31:time.sleep(.5)
        receiver('false')
        call('dev_server_diagnostics',{'action':'automatic_test'})
        pending=wait_for(lambda s:s.get('automaticPendingReports')==1 and 'pending' in str(s.get('automaticIncidentStatus','')).lower())
        result['pendingWhenUnavailable']=pending['automaticPendingReports']
        result['rows'].append({'gate':'receiver unavailable/local durable capture','passed':True})
        # Off retains pending evidence and prevents its upload. Re-enabling later
        # exercises a new explicit drain without changing the original report ID.
        call('dev_set_player_config',{'automatic_incident_uploads':False})
        receiver('true');time.sleep(2)
        if status().get('automaticPendingReports')!=1:raise RuntimeError('Opt-out did not retain pending report')
        result['rows'].append({'gate':'opt-out retains queued evidence','passed':True})
        call('dev_set_player_config',{'automatic_incident_uploads':True})
        second=wait_for(lambda s:s.get('automaticPendingReports')==0 and str(s.get('automaticIncidentStatus','')).startswith('Stored automatic report'))
        result['retryReceipt']=second['automaticIncidentStatus']
        if result['retryReceipt']==result['firstReceipt']:raise RuntimeError('Retry did not acknowledge second distinct incident')
        result['rows'].append({'gate':'reenable drains same-server queue','passed':True})
        after=call('dev_player_state');result['afterHealth']={k:after.get(k) for k in result['beforeHealth']}
        if initial.get('health_isPlaying') and not (after.get('health_isPlaying') and after.get('health_videoRendered',0)>initial.get('health_videoRendered',0)
                and after.get('health_audioRendered',0)>initial.get('health_audioRendered',0)):
            raise RuntimeError('A/V did not advance across uploads')
        result['rows'].append({'gate':'sustained playback during reports','passed':True})
        result['passed']=True
    except Exception as failure:
        result['failure']=type(failure).__name__+': '+str(failure);raise
    finally:
        try:
            if receiver_original is not None:receiver(receiver_original)
            if general_original is not None:call('dev_set_player_config',{'server_diagnostics_enabled':general_original})
            # User requested enabled installation, including after a failed gate;
            # never hide a failure by resetting unrelated settings.
            call('dev_set_player_config',{'automatic_incident_uploads':True})
            result['finalStatus']=status()
            if baseline is not None:
                final=preference_values(adb)
                allowed=REPORT_STATUS_KEYS|{'server_diagnostics/enabled','server_diagnostics/status','server_diagnostics/last_time',
                                           'server_diagnostics/automatic_incidents','server_diagnostics/automatic_status'}
                result['unexpectedPreferenceChanges']=[k for k,v in baseline.items() if final.get(k)!=v and k not in allowed]
                if result['unexpectedPreferenceChanges']:result['passed']=False
        finally:
            adb.close();client.close();args.output.parent.mkdir(parents=True,exist_ok=True)
            args.output.write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
    print(json.dumps({'passed':result['passed'],'rows':len(result['rows']),'output':str(args.output)}))
    if not result['passed']:raise RuntimeError('Unexpected saved preference changes')

if __name__=='__main__':main()
