import json, tempfile, unittest
from pathlib import Path
from generate import DATA, KEYS, generate, render

class GeneratorTests(unittest.TestCase):
    def test_database(self):
        d = json.loads(DATA.read_text())
        self.assertEqual(len(d), 200)
        self.assertEqual(sum(v["orientation"] == "vertical" for v in d.values()), 29)
        for v in d.values():
            for ext, keys in KEYS.items():
                self.assertEqual(set(v[ext]), keys)
            self.assertEqual(v["opt"]["wswan_rotate_display"], "manual")
            self.assertEqual(v["opt"]["wswan_rotate_keymap"], "enabled" if v["orientation"] == "vertical" else "auto")
            self.assertEqual(v["cfg"]["video_rotation"], "1" if v["orientation"] == "vertical" else "0")
    def test_generate_all(self):
        with tempfile.TemporaryDirectory() as p:
            self.assertEqual(generate(Path(p)/"out"), 400)
            self.assertEqual(len(list((Path(p)/"out"/"Beetle WonderSwan").iterdir())), 400)
    def test_merge(self):
        with tempfile.TemporaryDirectory() as p:
            src = Path(p)/"existing"; src.mkdir()
            f = src/"GunPey (Japan).cfg"; old = 'video_rotation = "0"\ncustom_key = "keep"\n'; f.write_text(old)
            out = Path(p)/"out"; self.assertEqual(generate(out,src,["GunPey (Japan)"]),2)
            s=(out/"Beetle WonderSwan"/f.name).read_text()
            self.assertIn('video_rotation = "1"',s); self.assertIn('custom_key = "keep"',s); self.assertEqual(f.read_text(),old)
    def test_existing_output(self):
        with tempfile.TemporaryDirectory() as p:
            with self.assertRaises(FileExistsError): generate(p)
    def test_unknown(self):
        with tempfile.TemporaryDirectory() as p:
            out=Path(p)/"out"
            with self.assertRaises(ValueError): generate(out,selected=["unknown"])
            self.assertFalse(out.exists())
    def test_input_output_overlap(self):
        with tempfile.TemporaryDirectory() as p:
            with self.assertRaises(ValueError): generate(Path(p)/"out",p)
    def test_duplicate_key(self):
        self.assertEqual(render({"key":"new"},'key = "old"\nkey = "old2"\n'), 'key = "new"\n')
    def test_equal_sign_filename(self):
        with tempfile.TemporaryDirectory() as p:
            out=Path(p)/"out"; name="RUN=DIM - Return to Earth (Japan)"
            self.assertEqual(generate(out,selected=[name]),2)
            self.assertTrue((out/"Beetle WonderSwan"/(name+".opt")).exists())

if __name__ == "__main__": unittest.main()
