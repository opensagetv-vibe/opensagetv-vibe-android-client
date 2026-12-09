import importlib.util
from pathlib import Path
import shlex
import unittest

spec=importlib.util.spec_from_file_location('proxy_lease',Path(__file__).resolve().parents[1]/'scripts/android_test_network_proxy.py')
proxy=importlib.util.module_from_spec(spec);spec.loader.exec_module(proxy)


class FakeAdb:
    def __init__(self, values=None):
        self.values=dict(values or {})
        self.effective=None
        self.mutations=[]
    def shell(self, command):
        parts=shlex.split(command)
        action,key=parts[1],parts[3]
        if action=='get':return self.values.get(key,'null')
        self.mutations.append(command)
        if action=='delete':self.values.pop(key,None)
        else:
            value=parts[4];self.values[key]=value
            if key=='http_proxy' and value:
                host,port=proxy._manual(value);self.effective=(host,port)
                self.values.update(global_http_proxy_host=host,global_http_proxy_port=str(port),
                                   global_http_proxy_exclusion_list='',global_proxy_pac_url='')
        return ''


class NetworkProxyLeaseTests(unittest.TestCase):
    def test_deleted_legacy_setting_reproduces_stale_effective_proxy(self):
        adb=FakeAdb();proxy.set_proxy(adb,'192.168.10.66:31911')
        adb.shell('settings delete global http_proxy')
        self.assertEqual('null',adb.shell('settings get global http_proxy'))
        self.assertEqual(('192.168.10.66',31911),adb.effective)

    def test_absent_proxy_restores_effective_none_and_all_absent_keys(self):
        adb=FakeAdb();saved=proxy.capture_proxy(adb)
        proxy.set_proxy(adb,'192.168.10.66:31911');proxy.restore_proxy(adb,saved)
        self.assertEqual(('',0),adb.effective)
        self.assertEqual({},adb.values)
        self.assertIn('settings put global http_proxy :0',adb.mutations)

    def test_modern_only_manual_proxy_restores_exact_representation(self):
        original=dict(global_http_proxy_host='192.168.10.77',global_http_proxy_port='8080',
                      global_http_proxy_exclusion_list='',global_proxy_pac_url='')
        adb=FakeAdb(original);saved=proxy.capture_proxy(adb)
        proxy.set_proxy(adb,'192.168.10.66:31911');proxy.restore_proxy(adb,saved)
        self.assertEqual(('192.168.10.77',8080),adb.effective)
        self.assertEqual(original,adb.values)

    def test_legacy_and_modern_proxy_restore(self):
        adb=FakeAdb();proxy.set_proxy(adb,'192.168.10.77:8080');saved=proxy.capture_proxy(adb)
        proxy.set_proxy(adb,'192.168.10.66:31911');proxy.restore_proxy(adb,saved)
        self.assertEqual(saved,proxy.capture_proxy(adb))
        self.assertEqual(('192.168.10.77',8080),adb.effective)

    def test_complex_ambiguous_or_invalid_state_refuses_without_mutation(self):
        cases=[{'global_proxy_pac_url':'https://example.test/proxy.pac'},
               {'global_http_proxy_exclusion_list':'*.example.test'},
               {'http_proxy':'192.168.10.66:31911'},
               {'global_http_proxy_port':'31911'},
               {'global_http_proxy_host':'bad;command','global_http_proxy_port':'80'}]
        for values in cases:
            adb=FakeAdb(values)
            with self.assertRaises(ValueError):proxy.capture_proxy(adb)
            self.assertEqual([],adb.mutations)
        adb=FakeAdb()
        for invalid in ('192.168.10.66:99999','x;command:80'):
            with self.assertRaises(ValueError):proxy.set_proxy(adb,invalid)
        self.assertEqual([],adb.mutations)


if __name__=='__main__':unittest.main()
