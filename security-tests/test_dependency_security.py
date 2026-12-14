"""Check dependency floors without installing packages or importing the application."""
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]


def version(value):
    match = re.fullmatch(r"[~^]?(\d+(?:\.\d+)*)(?:\.Final|\.RELEASE)?", value)
    if not match:
        raise ValueError(f"Expected a numeric release, got {value!r}")
    return tuple(map(int, match[1].split(".")))


def check_lock(path, package, previous, floor):
    # Match every selector group, including scoped and nested dependencies.
    text = (ROOT / path).read_text(encoding="utf-8")
    pattern = rf'^"?{re.escape(package)}@[^\n]+:\n  version "([^"]+)"'
    releases = re.findall(pattern, text, re.MULTILINE)
    if previous in releases:
        raise AssertionError(f"{path} still resolves {package}@{previous}")
    return [v for v in releases if version(v) >= version(floor)]


class DependencySecurity(unittest.TestCase):
    def test_yarn_lock_electron(self):
        values = check_lock("yarn.lock", "electron", "2.0.8", "22.3.25")
        self.assertTrue(values, "Missing yarn.lock electron")
        for value in values:
            self.assertGreaterEqual(version(value), version("22.3.25"))

    def test_yarn_lock_get_func_name(self):
        values = check_lock("yarn.lock", "get-func-name", "2.0.0", "2.0.2")
        self.assertTrue(values, "Missing yarn.lock get-func-name")
        for value in values:
            self.assertGreaterEqual(version(value), version("2.0.2"))

    def test_yarn_lock_semver(self):
        values = check_lock("yarn.lock", "semver", "5.4.1", "5.7.2")
        self.assertTrue(values, "Missing yarn.lock semver")
        for value in values:
            self.assertGreaterEqual(version(value), version("5.7.2"))

    def test_yarn_lock_ua_parser_js(self):
        values = check_lock("yarn.lock", "ua-parser-js", "0.7.14", "0.7.33")
        self.assertTrue(values, "Missing yarn.lock ua-parser-js")
        for value in values:
            self.assertGreaterEqual(version(value), version("0.7.33"))

    def test_yarn_lock_rgb2hex(self):
        values = check_lock("yarn.lock", "rgb2hex", "0.1.0", "0.1.10")
        self.assertTrue(values, "Missing yarn.lock rgb2hex")
        for value in values:
            self.assertGreaterEqual(version(value), version("0.1.10"))

    def test_yarn_lock_express(self):
        values = check_lock("yarn.lock", "express", "4.16.2", "4.18.2")
        self.assertTrue(values, "Missing yarn.lock express")
        for value in values:
            self.assertGreaterEqual(version(value), version("4.18.2"))

    def test_yarn_lock_qs(self):
        values = check_lock("yarn.lock", "qs", "6.4.0", "6.4.1")
        self.assertTrue(values, "Missing yarn.lock qs")
        for value in values:
            self.assertGreaterEqual(version(value), version("6.4.1"))

    def test_yarn_lock_decode_uri_component(self):
        values = check_lock("yarn.lock", "decode-uri-component", "0.2.0", "0.2.2")
        self.assertTrue(values, "Missing yarn.lock decode-uri-component")
        for value in values:
            self.assertGreaterEqual(version(value), version("0.2.2"))

    def test_yarn_lock_css_what(self):
        values = check_lock("yarn.lock", "css-what", "2.1.0", "2.1.3")
        self.assertTrue(values, "Missing yarn.lock css-what")
        for value in values:
            self.assertGreaterEqual(version(value), version("2.1.3"))

    def test_yarn_lock_lodash_es(self):
        values = check_lock("yarn.lock", "lodash-es", "4.17.8", "4.17.21")
        self.assertTrue(values, "Missing yarn.lock lodash-es")
        for value in values:
            self.assertGreaterEqual(version(value), version("4.17.21"))

    def test_yarn_lock_chownr(self):
        values = check_lock("yarn.lock", "chownr", "1.0.1", "1.1.4")
        self.assertTrue(values, "Missing yarn.lock chownr")
        for value in values:
            self.assertGreaterEqual(version(value), version("1.1.4"))

    def test_yarn_lock_pathval(self):
        values = check_lock("yarn.lock", "pathval", "1.1.0", "1.1.1")
        self.assertTrue(values, "Missing yarn.lock pathval")
        for value in values:
            self.assertGreaterEqual(version(value), version("1.1.1"))

    def test_yarn_lock_shelljs(self):
        values = check_lock("yarn.lock", "shelljs", "0.8.1", "0.8.5")
        self.assertTrue(values, "Missing yarn.lock shelljs")
        for value in values:
            self.assertGreaterEqual(version(value), version("0.8.5"))

    def test_yarn_lock_path_parse(self):
        values = check_lock("yarn.lock", "path-parse", "1.0.5", "1.0.7")
        self.assertTrue(values, "Missing yarn.lock path-parse")
        for value in values:
            self.assertGreaterEqual(version(value), version("1.0.7"))

    def test_yarn_lock_tar(self):
        values = check_lock("yarn.lock", "tar", "2.2.1", "2.2.2")
        self.assertTrue(values, "Missing yarn.lock tar")
        for value in values:
            self.assertGreaterEqual(version(value), version("2.2.2"))

    def test_yarn_lock_set_getter(self):
        values = check_lock("yarn.lock", "set-getter", "0.1.0", "0.1.1")
        self.assertTrue(values, "Missing yarn.lock set-getter")
        for value in values:
            self.assertGreaterEqual(version(value), version("0.1.1"))

    def test_yarn_lock_dns_packet(self):
        values = check_lock("yarn.lock", "dns-packet", "1.2.2", "1.3.4")
        self.assertTrue(values, "Missing yarn.lock dns-packet")
        for value in values:
            self.assertGreaterEqual(version(value), version("1.3.4"))

    def test_yarn_lock_hosted_git_info(self):
        values = check_lock("yarn.lock", "hosted-git-info", "2.5.0", "2.8.9")
        self.assertTrue(values, "Missing yarn.lock hosted-git-info")
        for value in values:
            self.assertGreaterEqual(version(value), version("2.8.9"))

    def test_yarn_lock_y18n(self):
        values = check_lock("yarn.lock", "y18n", "3.2.1", "3.2.2")
        self.assertTrue(values, "Missing yarn.lock y18n")
        for value in values:
            self.assertGreaterEqual(version(value), version("3.2.2"))

    def test_yarn_lock_react_dev_utils(self):
        values = check_lock("yarn.lock", "react-dev-utils", "5.0.1", "5.0.3")
        self.assertTrue(values, "Missing yarn.lock react-dev-utils")
        for value in values:
            self.assertGreaterEqual(version(value), version("5.0.3"))

    def test_yarn_lock_elliptic(self):
        values = check_lock("yarn.lock", "elliptic", "6.4.0", "6.5.4")
        self.assertTrue(values, "Missing yarn.lock elliptic")
        for value in values:
            self.assertGreaterEqual(version(value), version("6.5.4"))

    def test_yarn_lock_ini(self):
        values = check_lock("yarn.lock", "ini", "1.3.4", "1.3.8")
        self.assertTrue(values, "Missing yarn.lock ini")
        for value in values:
            self.assertGreaterEqual(version(value), version("1.3.8"))

    def test_yarn_lock_highlight_js(self):
        values = check_lock("yarn.lock", "highlight.js", "9.12.0", "9.18.5")
        self.assertTrue(values, "Missing yarn.lock highlight.js")
        for value in values:
            self.assertGreaterEqual(version(value), version("9.18.5"))

    def test_yarn_lock_http_proxy(self):
        values = check_lock("yarn.lock", "http-proxy", "1.16.2", "1.18.1")
        self.assertTrue(values, "Missing yarn.lock http-proxy")
        for value in values:
            self.assertGreaterEqual(version(value), version("1.18.1"))

    def test_yarn_lock_tree_kill(self):
        values = check_lock("yarn.lock", "tree-kill", "1.1.0", "1.2.2")
        self.assertTrue(values, "Missing yarn.lock tree-kill")
        for value in values:
            self.assertGreaterEqual(version(value), version("1.2.2"))

    def test_src_yarn_lock_semver(self):
        values = check_lock("src/yarn.lock", "semver", "5.4.1", "5.7.2")
        self.assertTrue(values, "Missing src/yarn.lock semver")
        for value in values:
            self.assertGreaterEqual(version(value), version("5.7.2"))

    def test_src_yarn_lock_ua_parser_js(self):
        values = check_lock("src/yarn.lock", "ua-parser-js", "0.7.14", "0.7.33")
        self.assertTrue(values, "Missing src/yarn.lock ua-parser-js")
        for value in values:
            self.assertGreaterEqual(version(value), version("0.7.33"))

    def test_src_yarn_lock_underscore(self):
        values = check_lock("src/yarn.lock", "underscore", "1.9.1", "1.12.1")
        self.assertTrue(values, "Missing src/yarn.lock underscore")
        for value in values:
            self.assertGreaterEqual(version(value), version("1.12.1"))

    def test_src_yarn_lock_y18n(self):
        values = check_lock("src/yarn.lock", "y18n", "3.2.1", "3.2.2")
        self.assertTrue(values, "Missing src/yarn.lock y18n")
        for value in values:
            self.assertGreaterEqual(version(value), version("3.2.2"))

    def test_src_yarn_lock_react_dom(self):
        values = check_lock("src/yarn.lock", "react-dom", "16.4.0", "16.4.2")
        self.assertTrue(values, "Missing src/yarn.lock react-dom")
        for value in values:
            self.assertGreaterEqual(version(value), version("16.4.2"))


if __name__ == "__main__":
    unittest.main()
