"""Run with Python 3.12, httpx, PyYAML and openapi-spec-validator installed."""
import json
import sys
import unittest
from pathlib import Path
from unittest.mock import patch
from zipfile import ZipFile
import yaml
import openapi_spec_validator

base = Path(__file__).resolve().parent
sys.path.insert(0, str(base / 'dify'))
import onefeed_client as client


class Tests(unittest.TestCase):
    def setUp(self):
        self.args = dict(approved='YES', capability='douyin.trends.list',
                         max_price='0.02', request_id='request-00000001', params='{}')
        mocked = patch.object(client.httpx, 'post')
        self.post = mocked.start()
        self.addCleanup(mocked.stop)
        self.reply = {'content': [{'type': 'text', 'text': 'sample'}]}
        self.post.return_value.json.return_value = {'result': self.reply}

    def test_block(self):
        for name, value in [('approved', ''), ('max_price', '0'), ('max_price', '-1'),
                            ('max_price', '1e4'), ('max_price', '0.0000001'),
                            ('request_id', ''), ('params', '[]'), ('params', '{"token":"test"}')]:
            with self.subTest(field=name, value=value), self.assertRaises(ValueError):
                client.execute('fetch_page', {**self.args, name: value}, 'test')
        with self.assertRaises(ValueError):
            client.execute('fetch_page', self.args, '')
        self.post.assert_not_called()

    def test_discovery(self):
        client.execute('describe_api', self.args, 'test')
        self.assertEqual(self.post.call_args.kwargs['headers'], {})

    def test_paid(self):
        self.assertEqual(client.execute('fetch_page', self.args, 'test'), self.reply)
        self.post.assert_called_once()
        kwargs = self.post.call_args.kwargs
        self.assertEqual(kwargs['headers']['Authorization'], 'Bearer test')
        self.assertFalse(kwargs['follow_redirects'])
        args = kwargs['json']['params']['arguments']
        self.assertEqual(args['idempotency_key'], self.args['request_id'])
        self.assertEqual(args['max_price'], '0.02')

    def test_timeout(self):
        self.post.side_effect = TimeoutError()
        with self.assertRaises(RuntimeError):
            client.execute('fetch_page', self.args, 'test')
        self.post.assert_called_once()

    def test_billed_error(self):
        self.reply.update(isError=True, structuredContent={'billing': {'amount': '0.004'}})
        self.assertEqual(client.execute('fetch_page', self.args, 'test'), self.reply)
        self.post.assert_called_once()

    def test_coze(self):
        spec = json.loads((base / 'coze/openapi.json').read_text())
        openapi_spec_validator.validate(spec)
        self.assertEqual(len(spec['paths']), 6)
        for path in spec['paths'].values():
            self.assertEqual({p['name'] for p in path['get']['parameters']
                              if p['in'] == 'header' and p['required']},
                             {'X-Max-Price', 'Idempotency-Key'})

    def test_packages(self):
        for name in ['workbuddy-onefeedapi', 'openclaw-skills']:
            with ZipFile(base / 'packages' / (name+'.zip')) as z:
                self.assertIsNone(z.testzip())
                files = [f for f in z.namelist() if f.endswith('/SKILL.md')]
                self.assertEqual(len(files), 10)
                for f in files:
                    m = yaml.safe_load(z.read(f).decode().split('---', 2)[1])
                    self.assertEqual(m['name'], f.split('/')[-2])
                    if name.startswith('workbuddy'):
                        self.assertTrue(all(m.get(k) for k in ['display_name','display_name_en',
                            'author','version','description_zh','description_en']))
                if name.startswith('workbuddy'):
                    fields = json.loads(z.read('onefeedapi/token-schema.json'))['fields']
                    config = json.loads(z.read('onefeedapi/mcp.json'))['mcpServers']['onefeedapi']
                    self.assertEqual(config['headers']['Authorization'], 'Bearer ${'+fields[0]['key']+'}')
                    self.assertEqual(fields[0]['type'], 'password')


if __name__ == '__main__':
    unittest.main()
