"""ladder.js와 따로 짠 분수 계산, 그리고 작은 사다리를 모두 늘어놓아 센 값이 같은지 본다."""
import itertools, json, re, subprocess, unittest
from fractions import Fraction as F
from pathlib import Path

ROOT = Path(__file__).parent.parent


def js(code):
    return json.loads(subprocess.run(['node', '-e', "const L=require('./ladder.js');console.log(JSON.stringify(" + code + "))"], cwd=ROOT, capture_output=True, check=True).stdout)


def exact(n, k, goal):
    v = [F(int(j == goal)) for j in range(n)]
    for _ in range(k):
        w = [F(0)] * n
        for g in range(n - 1):            # 가로줄이 g칸에 있으면 g와 g+1이 자리를 바꾼다
            u = v[:]; u[g], u[g + 1] = u[g + 1], u[g]
            w = [a + b / (n - 1) for a, b in zip(w, u)]
        v = w
    return v


class Test(unittest.TestCase):
    def test_same_as_fractions(self):
        for n, k in ((3, 7), (4, 8), (6, 18), (10, 30), (12, 60)):
            for goal in (0, n // 2, n - 1):
                for a, b in zip(js(f'L.chances({n},{k},{goal})'), exact(n, k, goal)):
                    self.assertAlmostEqual(a, float(b), places=12)

    def test_all_small_ladders(self):
        n, k = 4, 6
        win = [[0] * n for _ in range(n)]
        for rungs in itertools.product(range(n - 1), repeat=k):
            for s in range(n):
                p = s
                for g in rungs:
                    p = p + 1 if g == p else p - 1 if g == p - 1 else p
                win[p][s] += 1
        for goal in range(n):
            self.assertEqual([F(c, (n - 1) ** k) for c in win[goal]], exact(n, k, goal))

    def test_trace_is_a_shuffle(self):
        self.assertTrue(js("[...Array(300)].every(()=>{const r=L.draw(7,20);return new Set([...Array(7)].map((_,i)=>L.trace(r,i).end)).size===7})"))

    def test_text(self):
        text = (ROOT / 'README.md').read_text(encoding='utf-8')
        page = (ROOT / 'index.html').read_text(encoding='utf-8')
        c = js('L.chances(6,18,0)')
        for s in (f'{100*c[0]:.0f}%', f'{100*c[5]:.0f}%'):
            self.assertIn(s, text); self.assertIn(s, page)
        for n, a, b in re.findall(r'\| (\d+)명 \| ([\d,]+) \| ([\d,]+) \|', text):
            self.assertEqual([int(a.replace(',', '')), int(b.replace(',', ''))], js(f'[L.enough({n},1.5),L.enough({n},1.1)]'))


if __name__ == '__main__':
    unittest.main()
