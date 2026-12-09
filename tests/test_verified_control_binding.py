"""Exact public-MCP ownership may be shared, never guessed or replayed."""
import ast,unittest
from pathlib import Path
from urllib.parse import urlparse

source=Path(__file__).resolve().parents[1]/'mcp/src/sagetv_dev_mcp/server.py'
tree=ast.parse(source.read_text());node=next(n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name=='bind_verified_sage_control_session')
class Core:
 def __init__(self,host='192.168.10.172',context='444556303031'):
  self.base_url='http://'+host+':8270';self.context=context;self.queries=[]
 def resolve_context(self,client):self.queries.append(client);return self.context

class VerifiedBinding(unittest.TestCase):
 def setUp(self):
  self.cache={};scope=dict(CoreMcpApiClient=Core,urlparse=urlparse,_sage_control_sessions=self.cache)
  exec(compile(ast.Module(body=[node],type_ignores=[]),str(source),'exec'),scope);self.bind=scope[node.name]
 def test_exact_public_context_is_reused_after_one_read_only_verification(self):
  control=Core();self.bind('192.168.10.172','44:45:56:30:30:31',control,'444556303031')
  self.assertEqual(control.queries,['44:45:56:30:30:31']);self.assertEqual(self.cache[('192.168.10.172','44:45:56:30:30:31')],(control,'444556303031'))
 def test_foreign_host_and_legacy_clients_cannot_replace_cache(self):
  for control in (Core('192.168.10.175'),object()):
   with self.assertRaises(ValueError):self.bind('192.168.10.172','44',control,'444556303031')
  self.assertFalse(self.cache)
 def test_context_mismatch_or_missing_identity_is_not_a_sole_ui_fallback(self):
  for host,client,context in [('192.168.10.172','44','other'),('','44','444556303031'),('192.168.10.172','','444556303031')]:
   with self.assertRaises(ValueError):self.bind(host,client,Core(),context)
  self.assertFalse(self.cache)
 def test_failed_read_only_validation_is_not_retried(self):
  control=Core()
  def failed(client):control.queries.append(client);raise TimeoutError('connect timeout')
  control.resolve_context=failed
  with self.assertRaises(TimeoutError):self.bind('192.168.10.172','44',control,'444556303031')
  self.assertEqual(control.queries,['44']);self.assertFalse(self.cache)
 def test_no_url_credentials_or_other_protocols(self):
  for base in ('ftp://192.168.10.172:8270','http://user:secret@192.168.10.172:8270'):
   control=Core();control.base_url=base
   with self.assertRaises(ValueError):self.bind('192.168.10.172','44',control,'444556303031')
   self.assertFalse(control.queries)
if __name__=='__main__':unittest.main()
