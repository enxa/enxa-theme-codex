"""Bash installer/launcher tests: use temporary homes and a fake Codex, never a real model request."""
from pathlib import Path
import os
import shutil
import subprocess
import tempfile
import unittest

ROOT=Path(__file__).resolve().parents[1]


def find_bash():
    candidates=[os.environ.get('BASH_EXE'),shutil.which('bash')]
    git=shutil.which('git')
    if git and os.name=='nt':
        for parent in list(Path(git).parents)[:4]:
            candidates.extend([str(parent/'usr/bin/bash.exe'),str(parent/'bin/bash.exe')])
    for candidate in candidates:
        if candidate and Path(candidate).is_file() and 'windows/system32' not in candidate.replace('\\','/').lower():
            return candidate
    return None


def bash_path(path):
    value=str(Path(path).resolve())
    if os.name=='nt':
        return '/'+value[0].lower()+value[2:].replace('\\','/')
    return value


BASH=find_bash()


@unittest.skipUnless(BASH,'Git Bash / Bash is not available')
class ThemeLauncherTests(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory(prefix='enxa-launcher-')
        self.addCleanup(self.temp.cleanup)
        self.base=Path(self.temp.name).resolve()
        allowed_temp=Path(tempfile.gettempdir()).resolve()
        # Cleanup is recursive: confirm the generated absolute directory stays in temp.
        self.assertIn(allowed_temp,self.base.parents)
        self.project=self.base/'project with spaces'
        (self.project/'scripts').mkdir(parents=True)
        (self.project/'themes').mkdir()
        shutil.copyfile(ROOT/'scripts/test-theme.sh',self.project/'scripts/test-theme.sh')
        shutil.copyfile(ROOT/'scripts/install.sh',self.project/'scripts/install.sh')
        shutil.copyfile(ROOT/'themes/enxa.tmTheme',self.project/'themes/enxa.tmTheme')
        shutil.copyfile(ROOT/'PREVIEW.md',self.project/'PREVIEW.md')
        self.home=self.base/'codex home'
        self.mock=self.base/'fake codex.sh'
        self.mock.write_text('#!/usr/bin/env bash\nprintf "MOCK-CODEX\\n"\nprintf "%s\\n" "$@"\n',encoding='utf-8',newline='\n')
        self.mock.chmod(0o755)
        self.env=os.environ.copy()
        self.env['CODEX_HOME']=str(self.home)
        self.env['CODEX_BIN']=bash_path(self.mock)

    def run_script(self,*args):
        return subprocess.run([BASH,bash_path(self.project/'scripts/test-theme.sh'),*args],cwd=self.base,env=self.env,capture_output=True,text=True,encoding='utf-8',timeout=20)

    def test_bash_syntax(self):
        for script in ('install.sh','test-theme.sh'):
            with self.subTest(script=script):
                result=subprocess.run([BASH,'-n',bash_path(ROOT/'scripts'/script)],capture_output=True,text=True,encoding='utf-8',timeout=20)
                self.assertEqual(result.returncode,0,result.stderr)

    def test_help_has_no_writes_or_launch(self):
        result=self.run_script('--help')
        self.assertEqual(result.returncode,0,result.stderr)
        self.assertFalse(self.home.exists())
        self.assertNotIn('MOCK-CODEX',result.stdout)

    def test_dry_run_install_full_preview_does_not_write_or_launch(self):
        result=self.run_script('--install','--dry-run')
        self.assertEqual(result.returncode,0,result.stderr)
        self.assertFalse(self.home.exists())
        self.assertNotIn('MOCK-CODEX',result.stdout)
        self.assertIn('dry-run',result.stdout)
        self.assertIn('保留所有表格',result.stdout)
        self.assertIn('将全部内容直接作为 Markdown 回复输出',result.stdout)
        self.assertNotIn('只输出',result.stdout)
        self.assertIn('PREVIEW.md',result.stdout)

    def test_install_and_launch_uses_mock_and_preserves_global_config(self):
        self.home.mkdir()
        config=self.home/'config.toml'
        original='[tui]\ntheme = "existing-theme"\n'
        config.write_text(original,encoding='utf-8',newline='\n')
        result=self.run_script('--install')
        self.assertEqual(result.returncode,0,result.stderr)
        self.assertEqual((self.home/'themes/enxa.tmTheme').read_bytes(),(self.project/'themes/enxa.tmTheme').read_bytes())
        self.assertEqual(config.read_text(encoding='utf-8'),original)
        self.assertIn('MOCK-CODEX',result.stdout)
        self.assertIn('tui.theme="enxa"',result.stdout)
        self.assertIn('--cd',result.stdout)
        self.assertIn('read-only',result.stdout)
        self.assertIn('--no-alt-screen',result.stdout)
        self.assertIn('保留所有表格',result.stdout)
        self.assertIn('将全部内容直接作为 Markdown 回复输出',result.stdout)
        self.assertNotIn('只输出',result.stdout)
        self.assertIn('PREVIEW.md',result.stdout)

    def test_missing_installed_theme_stops_before_launch(self):
        result=self.run_script()
        self.assertNotEqual(result.returncode,0)
        self.assertNotIn('MOCK-CODEX',result.stdout)
        self.assertFalse(self.home.exists())

    def test_stale_theme_stops_before_launch(self):
        (self.home/'themes').mkdir(parents=True)
        (self.home/'themes/enxa.tmTheme').write_text('old theme',encoding='utf-8')
        result=self.run_script()
        self.assertNotEqual(result.returncode,0)
        self.assertNotIn('MOCK-CODEX',result.stdout)
        self.assertEqual((self.home/'themes/enxa.tmTheme').read_text(encoding='utf-8'),'old theme')

    def test_default_launch_requests_full_preview_without_reinstall(self):
        (self.home/'themes').mkdir(parents=True)
        shutil.copyfile(self.project/'themes/enxa.tmTheme',self.home/'themes/enxa.tmTheme')
        result=self.run_script()
        self.assertEqual(result.returncode,0,result.stderr)
        self.assertIn('MOCK-CODEX',result.stdout)
        self.assertIn('将全部内容直接作为 Markdown 回复输出',result.stdout)
        self.assertIn('保留所有表格',result.stdout)
        self.assertNotIn('只输出',result.stdout)

    def test_removed_tables_option_does_not_launch(self):
        result=self.run_script('--tables')
        self.assertNotEqual(result.returncode,0)
        self.assertNotIn('MOCK-CODEX',result.stdout)
        self.assertFalse(self.home.exists())

    def test_unknown_option_does_not_launch(self):
        result=self.run_script('--invalid')
        self.assertNotEqual(result.returncode,0)
        self.assertNotIn('MOCK-CODEX',result.stdout)
        self.assertFalse(self.home.exists())


    def run_installer(self,*args):
        return subprocess.run([BASH,bash_path(self.project/'scripts/install.sh'),*args],cwd=self.base,env=self.env,capture_output=True,text=True,encoding='utf-8',timeout=20)

    def test_installer_help_does_not_write_or_launch(self):
        result=self.run_installer('--help')
        self.assertEqual(result.returncode,0,result.stderr)
        self.assertFalse(self.home.exists())
        self.assertNotIn('MOCK-CODEX',result.stdout)

    def test_installer_dry_run_does_not_write_or_launch(self):
        result=self.run_installer('--dry-run')
        self.assertEqual(result.returncode,0,result.stderr)
        self.assertFalse(self.home.exists())
        self.assertIn('dry-run',result.stdout)
        self.assertIn('enxa.tmTheme',result.stdout)
        self.assertNotIn('MOCK-CODEX',result.stdout)

    def test_installer_default_copies_without_codex_or_preview(self):
        self.env['CODEX_BIN']='definitely-not-a-codex-executable'
        (self.project/'PREVIEW.md').unlink()
        result=self.run_installer()
        self.assertEqual(result.returncode,0,result.stderr)
        self.assertEqual((self.home/'themes/enxa.tmTheme').read_bytes(),(self.project/'themes/enxa.tmTheme').read_bytes())
        self.assertFalse((self.home/'config.toml').exists())
        self.assertNotIn('MOCK-CODEX',result.stdout)

    def test_installer_preserves_config_and_other_themes(self):
        (self.home/'themes').mkdir(parents=True)
        config=self.home/'config.toml'
        config.write_text('[tui]\ntheme = "existing-theme"\n',encoding='utf-8')
        other=self.home/'themes/other.tmTheme'
        other.write_bytes(b'other theme')
        installed=self.home/'themes/enxa.tmTheme'
        installed.write_bytes(b'old Enxa')
        original_config=config.read_bytes()
        dry=self.run_installer('--dry-run')
        self.assertEqual(dry.returncode,0,dry.stderr)
        self.assertEqual(installed.read_bytes(),b'old Enxa')
        result=self.run_installer()
        self.assertEqual(result.returncode,0,result.stderr)
        self.assertEqual(installed.read_bytes(),(self.project/'themes/enxa.tmTheme').read_bytes())
        self.assertEqual(config.read_bytes(),original_config)
        self.assertEqual(other.read_bytes(),b'other theme')
        again=self.run_installer()
        self.assertEqual(again.returncode,0,again.stderr)
        self.assertIn('Already up to date',again.stdout)

    def test_installer_missing_source_stops_before_writes(self):
        (self.project/'themes/enxa.tmTheme').unlink()
        result=self.run_installer()
        self.assertNotEqual(result.returncode,0)
        self.assertFalse(self.home.exists())
        self.assertNotIn('MOCK-CODEX',result.stdout)

    def test_installer_unknown_option_stops_before_writes(self):
        result=self.run_installer('--invalid')
        self.assertNotEqual(result.returncode,0)
        self.assertFalse(self.home.exists())
        self.assertNotIn('MOCK-CODEX',result.stdout)

    def test_installer_relative_codex_home(self):
        self.env['CODEX_HOME']='relative codex home'
        result=self.run_installer()
        self.assertEqual(result.returncode,0,result.stderr)
        self.assertEqual((self.base/'relative codex home/themes/enxa.tmTheme').read_bytes(),(self.project/'themes/enxa.tmTheme').read_bytes())


if __name__=='__main__':
    unittest.main()
