"""离线运行真实 Actions 脚本，仅用函数模拟远程分支状态。"""
import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import textwrap
import unittest

ROOT = Path(__file__).resolve().parents[1]
BASH = str(Path(shutil.which("git")).resolve().parents[1] / "bin/bash.exe") if os.name == "nt" else "bash"


def step(workflow, name):
    """截取指定的多行 shell 步骤，无需安装 Actions 或 YAML 库。"""
    content = (ROOT / ".github/workflows" / (workflow + ".yml")).read_text(encoding="utf-8")
    return textwrap.dedent(content.split("- name: " + name, 1)[1].split("run: |", 1)[1].split("\n      - name:", 1)[0])


def invoke(script, **values):
    """禁止访问真实远程，也不允许打标签或执行推送。"""
    setup = r"""
set -e
export GITHUB_OUTPUT=out GITHUB_ENV=out
# 所有发布动作只写入临时标记。请求返回码和 HTTP 状态分别模拟。
gh() {
  if [[ "$1" == api ]]; then
    printf 'HTTP/2.0 %s\r\n\r\n' "$HTTP_STATUS"
    [[ "$HTTP_STATUS" == 200 ]]
    return
  fi
  if [[ "$2" == view ]]; then [[ "$HTTP_STATUS" == 200 ]]; return; fi
  echo "$*" >> mutations
}
git() {
  if [[ "$1" == ls-remote ]]; then return "$STATUS"; fi
  if [[ "$1" == fetch ]]; then return 0; fi
  if [[ "$1" == rev-parse ]]; then return 1; fi
  echo "$1" >> mutations
}
"""
    with tempfile.TemporaryDirectory() as tmp:
        # 只生成测试用的 Swagger 元数据。
        Path(tmp, "swagger.v1.json").write_text(json.dumps({"info": {"version": values.get("SPEC", "")}}))
        result = subprocess.run([BASH, "-c", setup+script], cwd=tmp, env=dict(os.environ, **values),
                                capture_output=True, timeout=40)
        output = Path(tmp, "out")
        return result.returncode, output.read_text() if output.exists() else "", Path(tmp, "mutations").exists()


class ReleaseChecks(unittest.TestCase):
    def test_lookup_failure_does_not_mean_missing(self):
        script = step("upstream-release-branch", "Skip existing release branch")
        for status, expected in (("0", "true"), ("2", "false"), ("128", None)):
            rc, out, mutation = invoke(script, STATUS=status)
            self.assertEqual(rc == 0, expected is not None)
            self.assertEqual(out.strip(), "exists="+expected if expected else "")
            self.assertFalse(mutation)

    def test_no_tag_on_lookup_failure(self):
        script = step("swagger-regenerate", "Create tag if missing")
        rc, _, mutation = invoke(script, STATUS="128", VERSION="1.22.0", RELEASE_SHA="mock")
        self.assertFalse(mutation)
        self.assertNotEqual(rc, 0)

    def test_tag_must_be_one_line(self):
        for file, name, prefix in (("upstream-release-branch", "Validate requested upstream tag", "v"),
                                   ("release", "Resolve release tag", "")):
            script = step(file, name)
            self.assertEqual(invoke(script, REQUESTED_TAG=prefix+"1.23.4")[0], 0)
            self.assertNotEqual(invoke(script, REQUESTED_TAG=prefix+"1.23.4\nother")[0], 0)

    def test_release_only_after_confirmed_absence(self):
        """发布记录不存在与网络或权限异常必须分开。"""
        script = step("swagger-regenerate", "Create GitHub release if missing")
        for status in ("200", "404", "403", "502", ""):
            with self.subTest(status=status):
                rc, _, mutation = invoke(script, HTTP_STATUS=status, VERSION="1.23.4", GITHUB_REPOSITORY="demo/sdk")
                self.assertEqual(rc == 0, status in ("200", "404"))
                self.assertEqual(mutation, status == "404")

    def test_spec_matches_release_branch(self):
        """避免版本写错分支或多行值进入环境文件。"""
        script = step("swagger-regenerate", "Read version from swagger.v1.json")
        for value in ("1.23.4", "1.23.5", "1.23.4\n", "1.23.4\nOTHER=1", "v1.23.4"):
            with self.subTest(value=value):
                rc, out, _ = invoke(script, SPEC=value, GITHUB_REF="refs/heads/release/1.23.4")
                self.assertEqual(rc == 0, value == "1.23.4")
                self.assertEqual(out.strip(), "VERSION=1.23.4" if rc == 0 else "")
