"""Regression tests for reading attribute values while a device reconnects.

Run with ``python -m unittest discover -s tests -v``. Like ``test_sensor.py``,
this loads the real ``RefossAttributeEntity`` class from its source AST with
lightweight stand-ins, so no Home Assistant install is needed.

See https://github.com/Refoss/refoss_rpc/issues/27: after a WebSocket
disconnect the coordinator notifies listeners while ``device.status`` raises
``aiorefoss.exceptions.NotInitialized``.
"""

from __future__ import annotations

import ast
import logging
from pathlib import Path
from types import SimpleNamespace
from typing import Any, cast
import unittest


class NotInitialized(Exception):
    """Stand-in for aiorefoss.exceptions.NotInitialized."""


class Device:
    """Device whose status can be swapped between ready and not initialized."""

    def __init__(self, status=None):
        self._status = status

    @property
    def status(self):
        if self._status is None:
            raise NotInitialized
        return self._status


class RefossEntity:
    """Mirror the real base: ``status`` reads ``device.status[self.key]``."""

    name = "Refoss test"

    def __init__(self, coordinator, key):
        self.coordinator = coordinator
        self.key = key

    @property
    def unique_id(self):
        return f"mac-{self.key}"

    @property
    def status(self):
        return cast(dict, self.coordinator.device.status[self.key])


def merge_channel_get_status(status, key, sub_key):
    """Stand-in that only needs the status mapping to be readable."""
    return status[key][sub_key]


SOURCE = Path(__file__).resolve().parents[1] / "custom_components/refoss_rpc/entity.py"
TREE = ast.parse(SOURCE.read_text(encoding="utf-8"))
ENTITY_CLASS = next(
    node for node in TREE.body
    if isinstance(node, ast.ClassDef) and node.name == "RefossAttributeEntity"
)
NAMESPACE = {
    "Any": Any,
    "NotInitialized": NotInitialized,
    "RefossEntity": RefossEntity,
    "RefossCoordinator": object,
    "RefossEntityDescription": object,
    "StateType": object,
    "LOGGER": logging.getLogger("refoss_rpc.test"),
    "get_refoss_entity_name": lambda **_: "Refoss test",
    "merge_channel_get_status": merge_channel_get_status,
}
MODULE = ast.Module(
    body=[
        ast.ImportFrom(
            module="__future__", names=[ast.alias(name="annotations")], level=0
        ),
        ENTITY_CLASS,
    ],
    type_ignores=[],
)
exec(compile(ast.fix_missing_locations(MODULE), str(SOURCE), "exec"), NAMESPACE)
RefossAttributeEntity = NAMESPACE["RefossAttributeEntity"]


def make_entity(key, status=None):
    coordinator = SimpleNamespace(device=Device(status))
    description = SimpleNamespace(name="Energy", sub_key="month_energy", value=None)
    return RefossAttributeEntity(coordinator, key, "em_month_energy", description)


class AttributeValueTests(unittest.TestCase):
    """attribute_value must not raise while the device is not initialized."""

    def test_entity_module_imports_not_initialized(self):
        imported = {
            alias.name
            for node in TREE.body
            if isinstance(node, ast.ImportFrom) and node.module == "aiorefoss.exceptions"
            for alias in node.names
        }
        self.assertIn("NotInitialized", imported)

    def test_channel_value_is_none_while_not_initialized(self):
        self.assertIsNone(make_entity("em:1").attribute_value)

    def test_merged_channel_value_is_none_while_not_initialized(self):
        self.assertIsNone(make_entity("emmerge:1").attribute_value)

    def test_value_resumes_after_reconnect(self):
        entity = make_entity("em:1")
        self.assertIsNone(entity.attribute_value)
        entity.coordinator.device._status = {"em:1": {"month_energy": 12.5}}
        self.assertEqual(entity.attribute_value, 12.5)

    def test_missing_sub_key_still_returns_none(self):
        self.assertIsNone(make_entity("em:1", {"em:1": {}}).attribute_value)


if __name__ == "__main__":
    unittest.main()
