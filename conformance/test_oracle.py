import json
from pathlib import Path
import unittest

V = json.loads(Path(__file__).with_name("vectors.json").read_text())

def legal(w):
    op, d, a, b = w >> 12, (w >> 8)&15, (w >> 4)&15, w&15
    if op == 0: return d in (0,1) and (w&255)==0
    if op == 1: return b == 0
    if op in (9,10): return a != 0
    if op == 14: return b in (0,1,2)
    return op != 15

def alu(w, a, b):
    if not legal(w): raise ValueError("illegal")
    op, d, mode = w>>12, (w>>8)&15, w&15
    if op == 1: r = a
    elif op == 2: r = a+b
    elif op == 3: r = a-b
    elif op == 4: r = a&b
    elif op == 5: r = a|b
    elif op == 6: r = a^b
    elif op == 7: r = a + (mode-16 if mode>=8 else mode)
    elif op == 8: r = w&255
    elif op == 13: r = a*b
    elif op == 14:
        r = a<<1 if mode==0 else a>>1 if mode==1 else (a-65536 if a>=32768 else a)>>1
    else: raise ValueError("not ALU")
    return 0 if d==0 else r&65535

def interpolate(a,b,f):
    return (a*(2**24-f)+b*f)//2**24

def event_count(ticks, rate, phase=0):
    return divmod(ticks*rate+phase,40_000_000)

class OracleTests(unittest.TestCase):
    def test_alu_vectors(self):
        for v in V["alu"]:
            with self.subTest(word=v["word"]):
                self.assertEqual(alu(int(v["word"],16),v["a"],v["b"]),v["expect"])
    def test_illegal(self):
        for w in V["illegal"]:
            self.assertFalse(legal(int(w,16)), w)
    def test_zero_register(self):
        self.assertEqual(alu(0x2023,1,2),0)
    def test_sample_vectors(self):
        for v in V["sample"]:
            self.assertEqual(interpolate(v["first"],v["second"],v["fraction"]),v["expect"])
    def test_clock(self):
        for rate in (48_000,60):
            self.assertEqual(event_count(40_000_000,rate),(rate,0))
            n,p=event_count(1234567,rate)
            m,q=event_count(40_000_000-1234567,rate,p)
            self.assertEqual((n+m,q),(rate,0))

if __name__ == "__main__": unittest.main()
