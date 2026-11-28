"""
Unit tests for the SupervisorAPI result cache
"""

import unittest
from unittest.mock import patch
from supervisor_api import SupervisorAPI


class TestSupervisorCache(unittest.TestCase):
    """Test that slow-changing lookups are cached"""

    def setUp(self):
        self.api = SupervisorAPI()

    def test_ip_address_is_cached(self):
        with patch.object(self.api, '_fetch_ip_address', return_value='192.168.1.10') as fetch:
            self.assertEqual(self.api.get_ip_address(), '192.168.1.10')
            self.assertEqual(self.api.get_ip_address(), '192.168.1.10')
            self.assertEqual(fetch.call_count, 1)

    def test_failed_ip_lookup_is_not_cached(self):
        with patch.object(self.api, '_fetch_ip_address', side_effect=['No Network', '10.0.0.2']) as fetch:
            self.assertEqual(self.api.get_ip_address(), 'No Network')
            self.assertEqual(self.api.get_ip_address(), '10.0.0.2')
            self.assertEqual(fetch.call_count, 2)

    def test_cache_expires(self):
        with patch.object(self.api, '_fetch_ip_address', return_value='192.168.1.10') as fetch, \
             patch('supervisor_api.time.monotonic', side_effect=[0, 10, 1000]):
            self.api.get_ip_address()
            self.api.get_ip_address()
            self.api.get_ip_address()
            self.assertEqual(fetch.call_count, 2)

    def test_unknown_status_is_not_cached(self):
        unknown = {'updates': 0, 'repairs': 0, 'last_backup': None, 'backup_state': 'Unknown'}
        with patch.object(self.api, '_fetch_ha_system_status', return_value=unknown) as fetch:
            self.api.get_ha_system_status()
            self.api.get_ha_system_status()
            self.assertEqual(fetch.call_count, 2)

    def test_cache_can_be_disabled(self):
        api = SupervisorAPI(use_cache=False)
        with patch.object(api, '_fetch_ip_address', return_value='192.168.1.10') as fetch:
            api.get_ip_address()
            api.get_ip_address()
            self.assertEqual(fetch.call_count, 2)


if __name__ == '__main__':
    unittest.main()
