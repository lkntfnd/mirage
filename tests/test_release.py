"""What a release publishes must agree: the manifests, the validator and the install commands."""

from __future__ import annotations

import json
import re
import unittest

from support import REPO, check

PLUGIN = json.loads((REPO / ".claude-plugin" / "plugin.json").read_text(encoding="utf-8"))
MARKETPLACE = json.loads((REPO / ".claude-plugin" / "marketplace.json").read_text(encoding="utf-8"))

# Where the documentation says each marketplace a dependency comes from is added from.
MARKETPLACE_SOURCES = {"claude-plugins-official": "anthropics/claude-plugins-official"}


class TestRelease(unittest.TestCase):
    def test_the_validator_and_the_plugin_have_one_version(self):
        self.assertEqual(PLUGIN["version"], check.MIRAGE_VERSION)

    def test_the_readme_adds_every_marketplace_before_it_installs(self):
        """Without a dependency's marketplace the install succeeds and the plugin does not load."""
        readme = (REPO / "README.md").read_text(encoding="utf-8")
        block = next(b for b in re.findall(r"```\n(.*?)```", readme, re.S) if "/plugin install mirage@mirage" in b)
        before = block.split("/plugin install mirage@mirage")[0]
        added = re.findall(r"/plugin marketplace add (\S+)", before)
        for dependency in PLUGIN["dependencies"]:
            self.assertIn(MARKETPLACE_SOURCES[dependency["marketplace"]], added)
            self.assertIn(dependency["marketplace"], MARKETPLACE["allowCrossMarketplaceDependenciesOn"])


if __name__ == "__main__":
    unittest.main()
