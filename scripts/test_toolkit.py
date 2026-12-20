#!/usr/bin/env python3
"""
Smoke tests for the toolkit scripts. Run from the repository root:
  python -m unittest scripts/test_toolkit.py -v
gif_builder tests are skipped when pillow, numpy or imageio is missing.
"""
from __future__ import annotations

import importlib.util
import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRIPTS = ROOT / "scripts"
ENV = {**os.environ, "PYTHONIOENCODING": "utf-8"}


def run(*args: str) -> subprocess.CompletedProcess:
    return subprocess.run(
        [sys.executable, *args], cwd=ROOT, env=ENV, capture_output=True, text=True, encoding="utf-8"
    )


def has(*modules: str) -> bool:
    return all(importlib.util.find_spec(m) is not None for m in modules)


class DesignAuditTests(unittest.TestCase):
    def test_contrast_pass(self):
        res = run("scripts/design_audit.py", "contrast", "#141413", "#faf9f5", "--strict")
        self.assertEqual(res.returncode, 0, res.stdout + res.stderr)
        self.assertIn("17.50:1", res.stdout)

    def test_contrast_fail_suggests_fix(self):
        res = run("scripts/design_audit.py", "contrast", "#999999", "#ffffff", "--strict")
        self.assertEqual(res.returncode, 1)
        self.assertIn("Nearest AA", res.stdout)

    def test_a11y_scan_flags_missing_alt(self):
        with tempfile.TemporaryDirectory() as tmp:
            Path(tmp, "page.html").write_text('<img src="a.png"><div onclick="x()">x</div>', encoding="utf-8")
            res = run("scripts/design_audit.py", "a11y-scan", tmp, "--strict")
            self.assertEqual(res.returncode, 1, res.stdout)


class LightingToolsTests(unittest.TestCase):
    def test_rig_preset_prints_code(self):
        res = run("scripts/lighting_tools.py", "rig-preset", "studio-product")
        self.assertEqual(res.returncode, 0, res.stderr)
        self.assertIn("Light", res.stdout)

    def test_audit_three_flags_legacy_setup(self):
        with tempfile.TemporaryDirectory() as tmp:
            Path(tmp, "scene.js").write_text(
                "import * as THREE from 'three';\nconst l = new THREE.PointLight(0xffffff, 1);\n"
                "const r = new THREE.WebGLRenderer();\n",
                encoding="utf-8",
            )
            res = run("scripts/lighting_tools.py", "audit-three", tmp)
            self.assertEqual(res.returncode, 0, res.stderr)
            self.assertTrue(res.stdout.strip())


class DesignDataSearchTests(unittest.TestCase):
    def test_domain_search(self):
        res = run("scripts/design_data_search.py", "fintech dashboard", "--domain", "color", "--json")
        self.assertEqual(res.returncode, 0, res.stderr)
        data = json.loads(res.stdout)
        self.assertTrue(data.get("results"))

    def test_stack_search(self):
        res = run("scripts/design_data_search.py", "forms", "--stack", "react")
        self.assertEqual(res.returncode, 0, res.stderr)
        self.assertIn("uipro-stack-react.csv", res.stdout)

    def test_design_system(self):
        res = run("scripts/design_data_search.py", "calm wellness app", "--design-system", "-f", "markdown")
        self.assertEqual(res.returncode, 0, res.stderr)
        self.assertTrue(res.stdout.strip())


class DataFileTests(unittest.TestCase):
    def test_themes(self):
        data = json.loads((ROOT / "tools" / "themes.json").read_text(encoding="utf-8"))
        self.assertEqual(len(data["themes"]), 10)
        for theme in data["themes"]:
            self.assertEqual(len(theme["colors"]), 4, theme["id"])

    def test_json_tools_parse(self):
        for path in (ROOT / "tools").glob("*.json"):
            json.loads(path.read_text(encoding="utf-8"))


@unittest.skipUnless(has("PIL", "numpy", "imageio"), "gif_builder dependencies missing")
class GifBuilderTests(unittest.TestCase):
    def test_demo_and_validate(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp, "demo.gif")
            self.assertEqual(run("scripts/gif_builder.py", "demo", str(out)).returncode, 0)
            self.assertTrue(out.is_file())
            res = run("scripts/gif_builder.py", "validate", str(out), "--emoji")
            self.assertEqual(res.returncode, 0, res.stdout)


class LayoutTests(unittest.TestCase):
    def test_toolkit_layout(self):
        res = run("scripts/validate_toolkit.py", "--allow-temp")
        self.assertEqual(res.returncode, 0, res.stdout)


if __name__ == "__main__":
    unittest.main()
