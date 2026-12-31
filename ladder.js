// 세로줄 n개, 가로줄 k개. 가로줄마다 이웃한 두 세로줄 사이 n-1칸 가운데 하나를 고르게 고른다고 본다.
function step(row) { // 가로줄 하나를 지난 뒤, 한 사람이 각 세로줄에 있을 확률
  const n = row.length, out = Array(n).fill(0);
  row.forEach((v, j) => {
    const left = j > 0 ? 1 : 0, right = j < n - 1 ? 1 : 0;
    out[j] += v * (n - 1 - left - right) / (n - 1);
    if (left) out[j - 1] += v / (n - 1);
    if (right) out[j + 1] += v / (n - 1);
  });
  return out;
}
// 당첨이 goal 아래에 있을 때, 어디서 출발하면 당첨될 확률이 얼마인가 (행렬이 대칭이라 거꾸로 걸어도 같다)
function chances(n, k, goal) {
  let row = Array.from({ length: n }, (_, j) => +(j === goal));
  for (let i = 0; i < k; i++) row = step(row);
  return row;
}
// 어느 출발점과 당첨 자리를 골라도 확률이 1/n의 most배를 넘지 않게 되는 가장 적은 가로줄 수
function enough(n, most) {
  let rows = Array.from({ length: n }, (_, i) => chances(n, 0, i));
  for (let k = 0; ; k++) {
    if (Math.max(...rows.flat()) * n <= most + 1e-12) return k;
    rows = rows.map(step);
  }
}
function trace(rungs, start) { // 실제로 타 본다. 지나간 자리도 돌려준다
  let p = start; const path = [p];
  for (const g of rungs) { if (g === p) p++; else if (g === p - 1) p--; path.push(p); }
  return { end: p, path };
}
const draw = (n, k, random = Math.random) => Array.from({ length: k }, () => Math.floor(random() * (n - 1)));
if (typeof module !== 'undefined') module.exports = { step, chances, enough, trace, draw };
