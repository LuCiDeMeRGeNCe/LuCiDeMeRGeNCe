"""Local integrity and comparison checks. Uses generated answer strings only."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

HERE = Path(__file__).resolve().parent

class Tests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.path = Path(self.temp.name)
        self.run_cmd("prepare", "pack", "--seed", (HERE/"example/seed.txt").read_text().strip())
        self.pack = self.path/"pack"
        key = json.loads((self.pack/"key.json").read_text())
        self.a = "".join(k+" "+v["answer"]+"\n" for k,v in key.items())
        self.b = self.a.replace("I 5 5 2 Y","I 1 5 2 Y")
        self.save("a", self.a)
        self.save("b", self.b)
        for name in ("a","b"):
            self.save(name+".lock",self.run_cmd("lock","pack",name))

    def save(self,name,text):
        (self.path/name).write_text(text, encoding="utf-8")

    def run_cmd(self,*args,fail=False):
        r=subprocess.run([sys.executable,str(HERE/"round2.py"),*args],cwd=self.path,
                         capture_output=True,encoding="utf-8")
        self.assertEqual(r.returncode != 0,fail,r.stderr)
        return r.stdout

    def test_reproduction(self):
        for file in self.pack.iterdir():
            self.assertEqual(file.read_text(encoding="utf-8"),(HERE/"example"/file.name).read_text(encoding="utf-8"))
        self.assertEqual(json.loads(self.run_cmd("replay","pack")), json.loads((HERE/"replay.json").read_text()))

    def test_without_key(self):
        (self.pack/"key.json").unlink()
        r=json.loads(self.run_cmd("compare","pack","a","a.lock","b","b.lock"))
        self.assertEqual(r["exact_cases"],11)
        self.assertEqual(r["differences_in_input_order"],{"I":{"detection":["5","1"]}})

    def test_key(self):
        self.assertEqual(json.loads(self.run_cmd("check","pack","a","a.lock"))["exact_cases"],12)
        self.save("pack/key.json","{}")
        self.run_cmd("check","pack","a","a.lock",fail=True)

    def test_changed_reading(self):
        self.save("a",self.b)
        self.run_cmd("compare","pack","a","a.lock","b","b.lock",fail=True)

    def test_changed_packet(self):
        self.save("pack/review.txt","altered")
        self.run_cmd("lock","pack","a",fail=True)

    def test_invalid_rows(self):
        for s in [self.a+self.a, self.a[10:], self.a.replace("A ?","A 9"),
                  self.a.replace("A ?","A -"),self.a.replace(" Y"," yes")]:
            self.save("bad",s)
            self.run_cmd("lock","pack","bad",fail=True)

    def test_custom_case(self):
        self.save("source.json",json.dumps([[{"title":"Test","brief":"No changes needed",
                  "turns":[["participant","Keep it."]],"final":"Kept."},
                  {"answer":"- - ? Y","note":"Already compliant."}]]))
        self.run_cmd("prepare","custom","--source","source.json")
        self.save("single","A - - ? Y")
        self.save("receipt",self.run_cmd("lock","custom","single"))
        self.assertEqual(json.loads(self.run_cmd("check","custom","single","receipt"))["exact_cases"],1)

if __name__=="__main__":
    unittest.main()
