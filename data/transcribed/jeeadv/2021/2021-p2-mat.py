"""JEE Advanced 2021 Paper 2, Maths (Q1 - Q19 as printed), from Resonance's questions-and-solutions PDF; answers from Resonance's answer key."""
from transcribe.kit import Paper, opts, p

paper = Paper("2021-p2-mat")
q, img, at = paper.q, paper.img, paper.at

at(4)

q(1, "Permutations and Combinations",
  p(r"Let",
    r"\(S_1 = \{(i, j, k) : i, j, k \in \{1, 2, \ldots, 10\}\}\),",
    r"\(S_2 = \{(i, j) : 1 \le i \lt j + 2 \le 10,\ i, j \in \{1, 2, \ldots, 10\}\}\),",
    r"\(S_3 = \{(i, j, k, l) : 1 \le i \lt j \lt k \lt l,\ i, j, k, l \in \{1, 2, \ldots, 10\}\}\)",
    r"and",
    r"\(S_4 = \{(i, j, k, l) : i, j, k \text{ and } l \text{ are distinct elements in } \{1, 2, \ldots, 10\}\}\).",
    r"If the total number of elements in the set \(S_r\) is \(n_r\), \(r = 1, 2, 3, 4\), then which of the following statements is(are) TRUE ?"),
  opts(r"\(n_1 = 1000\)", r"\(n_2 = 44\)", r"\(n_3 = 220\)", r"\(\frac{n_4}{12} = 420\)"),
  ["A", "B", "D"],
  p(r"\(S_1 \to 10 \times 10 \times 10 = 1000 = n_1\)",
    r"\(S_2\): for \(j = 1\), \(i\) can be 1, 2 (2 ways); for \(j = 2\), \(i\) can be 1, 2, 3 (3 ways); \(\ldots\); for \(j = 8\), \(i\) can be 1, 2, 3, \(\ldots\), 9 (9 ways).",
    r"Total \(= \frac{9 \times 10}{2} - 1 = 44 = n_2\)",
    r"\(S_3 \to {}^{10}C_4 = \frac{10 \cdot 9 \cdot 8 \cdot 7}{4 \cdot 3 \cdot 2 \cdot 1} = 210 = n_3\)",
    r"\(S_4 \to {}^{10}C_4 \cdot 4! = 10 \times 9 \times 8 \times 7 = n_4\)",
    r"\(\Rightarrow \frac{n_4}{12} = \frac{10 \cdot 9 \cdot 8 \cdot 7}{12} = 420\)"),
  multi=True)

at(5)

q(2, "Trigonometric Functions",
  p(r"Consider a triangle PQR having sides of lengths p, q and r opposite to the angles P, Q and R, respectively. Then which of the following statements is(are) TRUE ?"),
  opts(r"\(\cos P \ge 1 - \frac{p^2}{2qr}\)",
       r"\(\cos R \ge \left(\frac{q - r}{p + q}\right)\cos P + \left(\frac{p - r}{p + q}\right)\cos Q\)",
       r"\(\frac{q + r}{p} \lt 2\frac{\sqrt{\sin Q \sin R}}{\sin P}\)",
       r"If \(p \lt q\) and \(p \lt r\), then \(\cos Q \gt \frac{p}{r}\) and \(\cos R \gt \frac{p}{q}\)"),
  ["A", "B"],
  p(r"(A) \(\cos P \ge 1 - \frac{p^2}{2qr}\)",
    r"\(\frac{q^2 + r^2 - p^2}{2qr} \ge \frac{2qr - p^2}{2qr}\)",
    r"\(q^2 + r^2 \ge 2qr\)",
    r"A.M. \(\ge\) G.M.  (A) is correct",
    r"(B) \(\cos R \ge \frac{q\cos P + p\cos Q - r(\cos P + \cos Q)}{p + q}\)",
    r"\((p + q)\cos R \ge r - r(\cos P + \cos Q)\)",
    r"\((\sin P + \sin Q)\cos R \ge \sin R - \sin R(\cos P + \cos Q)\)",
    r"\(\sin(P + R) + \sin(Q + R) \ge \sin R\)",
    r"\(\sin Q + \sin P \ge \sin R\)",
    r"\(q + p \ge r\) always  (B) is correct",
    r"(C) \(\frac{q + r}{p} \lt 2\frac{\sqrt{\sin Q \sin R}}{\sin P}\)",
    r"\(\frac{q + r}{p} \lt \frac{2\sqrt{qr}}{p}\)",
    r"\(q + r \lt 2\sqrt{qr}\)",
    r"A.M. \(\lt\) G.M  (C) is wrong",
    r"(D) \(p \lt q\) and \(p \lt r\)",
    r"\(\cos Q \gt \frac{p}{r}\)",
    r"\(\cos Q \gt \frac{\sin P}{\sin R}\)",
    r"\(\sin R\cos Q \gt \sin P\)",
    r"\(\sin R\cos Q \gt \sin(R + Q)\)",
    r"\(0 \gt \cos R\sin Q \Rightarrow \cos R\) must be negative",
    r"and \(\frac{p}{q} \lt \cos R \Rightarrow \frac{p}{q} \lt 0\) (negative). Not possible i.e. (D) is wrong"),
  multi=True)

at(6)

q(3, "Integrals",
  p(r"Let \(f : \left[-\frac{\pi}{2}, \frac{\pi}{2}\right] \to \mathbb{R}\) be a continuous function such that",
    r"\(f(0) = 1\) and \(\int_0^{\pi/3} f(t)\,dt = 0\).",
    r"Then which of the following statements is(are) TRUE ?"),
  opts(r"The equation \(f(x) - 3\cos 3x = 0\) has at least one solution in \(\left(0, \frac{\pi}{3}\right)\)",
       r"The equation \(f(x) - 3\sin 3x = -\frac{6}{\pi}\) has at least one solution in \(\left(0, \frac{\pi}{3}\right)\)",
       r"\(\lim_{x \to 0} \frac{x\int_0^x f(t)\,dt}{1 - e^{x^2}} = -1\)",
       r"\(\lim_{x \to 0} \frac{\sin x \int_0^x f(t)\,dt}{x^2} = -1\)"),
  ["A", "B", "C"],
  p(r"(A) \(\int_0^{\pi/3} (f(x) - 3\cos 3x)\,dx = \int_0^{\pi/3} f(x)\,dx - 3\int_0^{\pi/3} \cos 3x\,dx = 0 - 0 = 0\)",
    r"\(\because\) if \(\int_a^b f(x)\,dx = 0\) then at least one root of \(f(x) = 0\) lies between \((a, b)\).",
    r"Hence option (A) is correct",
    r"(B) \(\because \int_0^{\pi/3} \left(f(x) - 3\sin 3x + \frac{6}{\pi}\right)dx = 0\), \(\therefore\) (B) is also correct",
    r"(C) \(\lim_{x \to 0} \frac{\int_0^x f(t)\,dt}{\left(\frac{1 - e^{x^2}}{x^2}\right)x} = \lim_{x \to 0} \frac{\int_0^x f(t)\,dt}{-x} = \lim_{x \to 0} \frac{f(x)}{-1} = \frac{f(0)}{-1} = -1\)",
    r"(D) \(\lim_{x \to 0} \frac{\frac{\sin x}{x}\int_0^x f(t)\,dt}{x} = \lim_{x \to 0} \frac{\int_0^x f(t)\,dt}{x} = \lim_{x \to 0} \frac{f(x)}{1} = 1\)"),
  multi=True)

at(7)

q(4, "Differential Equations",
  p(r"For any real numbers \(\alpha\) and \(\beta\), let \(y_{\alpha,\beta}(x)\), \(x \in \mathbb{R}\), be the solution of the differential equation \(\frac{dy}{dx} + \alpha y = xe^{\beta x}\), \(y(1) = 1\). Let \(S = \{y_{\alpha,\beta}(x) : \alpha, \beta \in \mathbb{R}\}\). Then which of the following functions belong(s) to the set S ?"),
  opts(r"\(f(x) = \frac{x^2}{2}e^{-x} + \left(e - \frac{1}{2}\right)e^{-x}\)",
       r"\(f(x) = -\frac{x^2}{2}e^{-x} + \left(e + \frac{1}{2}\right)e^{-x}\)",
       r"\(f(x) = \frac{e^x}{2}\left(x - \frac{1}{2}\right) + \left(e - \frac{e^2}{4}\right)e^{-x}\)",
       r"\(f(x) = \frac{e^x}{2}\left(\frac{1}{2} - x\right) + \left(e + \frac{e^2}{4}\right)e^{-x}\)"),
  ["C"],
  p(r"\(\frac{dy}{dx} + \alpha y = xe^{\beta x}\)",
    r"I.F. \(= e^{\int \alpha\,dx} = e^{\alpha x}\)",
    r"\(y e^{\alpha x} = \int e^{\alpha x} \cdot x e^{\beta x}\,dx\)",
    r"\(y e^{\alpha x} = \frac{x e^{(\alpha + \beta)x}}{\alpha + \beta} - \frac{e^{(\alpha + \beta)x}}{(\alpha + \beta)^2} + C\)",
    r"\(x = 1,\ y = 1\)",
    r"\(e^{\alpha} = \frac{e^{(\alpha + \beta)}}{\alpha + \beta} - \frac{e^{\alpha + \beta}}{(\alpha + \beta)^2} + C\)",
    r"\(y = x\frac{e^{\beta x}}{\alpha + \beta} - \frac{e^{\beta x}}{(\alpha + \beta)^2} + e^{-\alpha x}\,e^{\alpha}\left(1 - \frac{e^{\beta}}{\alpha + \beta} + \frac{e^{\beta}}{(\alpha + \beta)^2}\right)\)",
    r"Option A &amp; B \(\to\) Wrong",
    r"(C) Put \(\alpha = 1 = \beta\)",
    r"\(y = x\frac{e^x}{2} - \frac{e^x}{4} + e^{1 - x}\left(1 - \frac{e}{2} + \frac{e}{4}\right)\)",
    r"\(y = \frac{e^x}{2}\left(x - \frac{1}{2}\right) + e^{-x}\left(e - \frac{e^2}{4}\right)\)",
    r"(D) is not possible (possible only if \(\alpha + \beta = -2\), \(\beta = 1\) which is not satisfied)"))

q(5, "Vector Algebra",
  p(r"Let O be the origin and \(\overrightarrow{OA} = 2\hat{i} + 2\hat{j} + \hat{k}\), \(\overrightarrow{OB} = \hat{i} - 2\hat{j} + 2\hat{k}\) and \(\overrightarrow{OC} = \frac{1}{2}\left(\overrightarrow{OB} - \lambda\overrightarrow{OA}\right)\) for some \(\lambda \gt 0\). If \(\left|\overrightarrow{OB} \times \overrightarrow{OC}\right| = \frac{9}{2}\), then which of the following statements is(are) TRUE ?"),
  opts(r"Projection of \(\overrightarrow{OC}\) on \(\overrightarrow{OA}\) is \(-\frac{3}{2}\)",
       r"Area of the triangle OAB is \(\frac{9}{2}\)",
       r"Area of the triangle ABC is \(\frac{9}{2}\)",
       r"The acute angle between the diagonals of parallelogram with adjacent sides \(\overrightarrow{OA}\) and \(\overrightarrow{OC}\) is \(\frac{\pi}{3}\)"),
  ["A", "B", "C"],
  p(r"\(\overrightarrow{OB} \times \overrightarrow{OC} = \overrightarrow{OB} \times \frac{\left(\overrightarrow{OB} - \lambda\overrightarrow{OA}\right)}{2} = -\frac{\lambda}{2}\left(\overrightarrow{OB} \times \overrightarrow{OA}\right)\)",
    r"\(= -\frac{\lambda}{2}(-6\hat{i} + 3\hat{j} + 6\hat{k}) = -\frac{3\lambda}{2}(-2\hat{i} + \hat{j} + 2\hat{k})\)",
    r"\(\left|\overrightarrow{OB} \times \overrightarrow{OA}\right| = \frac{9}{2}|\lambda| = \frac{9}{2}\)",
    r"\(|\lambda| = 1 \Rightarrow \lambda = 1\)",
    r"\(\overrightarrow{OC} = \frac{1}{2}\left(\overrightarrow{OB} - \overrightarrow{OA}\right) = \frac{-\hat{i} - 4\hat{j} + \hat{k}}{2}\)",
    r"(A) \(\overrightarrow{OC} \cdot \frac{\overrightarrow{OA}}{|\overrightarrow{OA}|} = \frac{\overrightarrow{OC} \cdot \overrightarrow{OA}}{3} = \frac{-9}{2(3)} = \frac{-3}{2}\)",
    r"(B) \(\Delta OAB = \frac{1}{2}\left|\overrightarrow{OA} \times \overrightarrow{OB}\right| = \frac{1}{2} \times 9 = \frac{9}{2}\)",
    r"(C) \(\Delta ABC = \frac{1}{2}\left|\overrightarrow{AB} \times \overrightarrow{AC}\right| = \frac{1}{2}\left|2\overrightarrow{OC} \times \left(\overrightarrow{OC} - \overrightarrow{OA}\right)\right| = \left|\overrightarrow{OC} \times \overrightarrow{OA}\right| = \frac{9}{2}\)",
    r"(D) Diagonals \(\to \overrightarrow{OA} + \overrightarrow{OC},\ \overrightarrow{OA} - \overrightarrow{OC}\)",
    r"\(\frac{3\hat{i} + 3\hat{k}}{2},\ \frac{5\hat{i} + 8\hat{j} + \hat{k}}{2}\)",
    r"\(\cos\theta = \frac{\frac{3}{4}(\hat{i} + \hat{k}) \cdot (5\hat{i} + 8\hat{j} + \hat{k})}{\frac{3}{4}\sqrt{2} \times \sqrt{90}} = \frac{1}{\sqrt{5}}\)"),
  multi=True)

at(8)

q(6, "Conic Sections",
  p(r"Let E denote the parabola \(y^2 = 8x\). Let \(P = (-2, 4)\), and let Q and Q&prime; be two distinct points on E such that the lines PQ and PQ&prime; are tangents to E. Let F be the focus of E. Then which of the following statements is(are) TRUE ?"),
  opts(r"The triangle PFQ is a right angled triangle",
       r"The triangle QPQ&prime; is a right - angled triangle",
       r"The distance between P and F is \(5\sqrt{2}\)",
       r"F lies on the line joining Q and Q&prime;"),
  ["A", "B", "D"],
  p(img(6, 9, (170, 150, 490, 455), "the parabola y squared = 8x with its focus F on the x-axis, the point P on the left, tangents PQ and PQ' touching the parabola at Q (above) and Q' (below), and the chord QQ' passing through F"),
    r"\(y^2 = 8x \to a = 2,\ F(2, 0)\), Directrix \(x = -2\)",
    r"\(\because P(-2, 4)\) lies on directrix",
    r"\(\Rightarrow QQ'\) will be a focal chord and tangents are mutually perpendicular.",
    r"\(\Rightarrow \Delta PQQ'\) is right angled.",
    r"\(PF = \sqrt{(-2 - 2)^2 + (4 - 0)^2} = 4\sqrt{2}\)"),
  multi=True)

at(9)

STEM78 = p(r"Consider the region \(R = \{(x, y) \in \mathbb{R} \times \mathbb{R} : x \ge 0 \text{ and } y^2 \le 4 - x\}\). Let F be the family of all circles that are contained in R and have centers on the x-axis. Let C be the circle that has largest radius among the circles in F. Let \((\alpha, \beta)\) be a point where the circle C meets the curve \(y^2 = 4 - x\).")
def SOL78(n):
  return p(img(n, 10, (170, 190, 560, 440), "the parabola y squared = 4 - x opening to the left with a circle centred at c(a, 0) on the x-axis touching it at the point P(alpha, beta) = P(4 - t squared, t)"),
          r"Let \(P(\alpha, \beta) = P(4 - t^2, t)\) be a point on parabola where circle cuts parabola.",
          r"Equation of normal to parabola at \(P(4 - t^2, t)\) is \(y - t = 2t(x - (4 - t^2))\)",
          r"It passes through centre \((a, 0)\) of circle",
          r"\(0 - t = 2t(a - (4 - t^2)) \Rightarrow a = \frac{7}{2} - t^2 \gt 0 \Rightarrow t^2 \lt \frac{7}{2}\)",
          r"Now equation of circle by using family of circle \(S + \lambda L = 0\)",
          r"\((x - (4 - t^2))^2 + (y - t)^2 + \lambda\left(\frac{x}{2t} + y - t - \frac{2}{t} + \frac{t}{2}\right) = 0\)",
          r"Now centre lie on x-axis \(\Rightarrow t - \frac{\lambda}{2} = 0 \Rightarrow \lambda = 2t\)",
          r"Now \((0, 0)\) should lie on or outside circle \(S_1 \ge 0\)",
          r"\((4 - t^2)^2 - 4 \ge 0\)",
          r"\((t^2 - 2)(t^2 - 6) \ge 0\)",
          r"\(t^2 \le 2\) or \(t^2 \ge 6\) (not possible)",
          r"\(t \in [-\sqrt{2}, \sqrt{2}]\)",
          r"\(r = \sqrt{g^2 - c} = \sqrt{\left(\frac{7}{2} - t^2\right)^2 - t^4 + 8t^2 - 12} = \sqrt{t^2 + \frac{1}{4}}\)",
          r"When \(t^2 = 2 \Rightarrow r_{max} = \sqrt{2 + \frac{1}{4}} = \frac{3}{2}\)",
          r"So \(\alpha\) is \(= 4 - t^2 = 2\)")

q(7, "Application of Derivatives",
  STEM78 + p(r"The radius of the circle C is ___."),
  [], {"value": 1.5, "tolerance": 0.01}, SOL78(7))

q(8, "Application of Derivatives",
  STEM78 + p(r"The value of \(\alpha\) is ___."),
  [], {"value": 2, "tolerance": 0}, SOL78(8))

at(10)

STEM910 = p(r"Let \(f_1 : (0, \infty) \to \mathbb{R}\) and \(f_2 : (0, \infty) \to \mathbb{R}\) be defined by",
            r"\[f_1(x) = \int_0^x \prod_{j=1}^{21} (t - j)^j\,dt,\quad x \gt 0\]",
            r"and",
            r"\[f_2(x) = 98(x - 1)^{50} - 600(x - 1)^{49} + 2450,\quad x \gt 0\]",
            r"where, for any positive integer n and real numbers \(a_1, a_2, \ldots, a_n\), \(\prod_{i=1}^{n} a_i\) denotes the product of \(a_1, a_2, \ldots, a_n\). Let \(m_i\) and \(n_i\), respectively, denote the number of points of local minima and the number of points of local maxima of function \(f_i\), \(i = 1, 2\), in the interval \((0, \infty)\).")

q(9, "Application of Derivatives",
  STEM910 + p(r"The value of \(2m_1 + 3n_1 + m_1 n_1\) is ___."),
  [], {"value": 57, "tolerance": 0},
  p(r"\(f_1(x) = \int_0^x \prod_{j=1}^{21} (t - j)^j\,dt\)",
    r"\(f_1'(x) = \prod_{j=1}^{21} (x - j)^j = (x - 1)(x - 2)^2(x - 3)^3 \cdots (x - 21)^{21}\)",
    img(9, 11, (170, 335, 920, 400), "number line with the sign of f1'(x) changing at 1, 3, 5, ..., 21 (the odd integers): minus to plus at 1, plus to minus at 3, and so on alternately"),
    r"minima at \(x = 1, 5, 9, 13, 17, 21 \Rightarrow m_1 = 6\)",
    r"maxima at \(x = 3, 7, 11, 15, 19 \Rightarrow n_1 = 5\)",
    r"\(2m_1 + 3n_1 + m_1 n_1 = 12 + 15 + 30 = 57\)"))

q(10, "Application of Derivatives",
  STEM910 + p(r"The value of \(6m_2 + 4n_2 + 8m_2 n_2\) is ___."),
  [], {"value": 6, "tolerance": 0},
  p(r"\(f_2(x) = 98(x - 1)^{50} - 600(x - 1)^{49}\)",
    r"\(f_2' = 98 \cdot 50(x - 1)^{49} - 600 \cdot 49(x - 1)^{48}\)",
    r"\(= 980 \times 5(x - 1)^{48}(x - 1 - 6)\)",
    r"\(= 980 \times 5(x - 1)^{48}(x - 7)\)",
    r"The sign of \(f_2'\) changes from \(-\) to \(+\) at \(x = 7\).",
    r"minima at \(x = 7 \Rightarrow m_2 = 1\)",
    r"no. maxima \(\Rightarrow n_2 = 0\)",
    r"\(6m_2 + 4n_2 + 8m_2 n_2 = 6\)"))

at(11)

STEM1112 = p(r"Let \(g_i : \left[\frac{\pi}{8}, \frac{3\pi}{8}\right] \to \mathbb{R}\), \(i = 1, 2\), and \(f : \left[\frac{\pi}{8}, \frac{3\pi}{8}\right] \to \mathbb{R}\) be functions such that",
             r"\(g_1(x) = 1\), \(g_2(x) = |4x - \pi|\) and \(f(x) = \sin^2 x\), for all \(x \in \left[\frac{\pi}{8}, \frac{3\pi}{8}\right]\)",
             r"Define \(S_i = \int_{\pi/8}^{3\pi/8} f(x) \cdot g_i(x)\,dx\), \(i = 1, 2\)")

q(11, "Integrals",
  STEM1112 + p(r"The value of \(\frac{16 S_1}{\pi}\) is ___."),
  [], {"value": 2, "tolerance": 0},
  p(r"\(S_1 = \int_{\pi/8}^{3\pi/8} \sin^2 x \cdot 1\,dx = \int_{\pi/8}^{3\pi/8} \left(\frac{1 - \cos 2x}{2}\right)dx = \left(\frac{x}{2} - \frac{\sin 2x}{4}\right)_{\pi/8}^{3\pi/8} = \frac{\pi}{8}\) ......... (i)",
    r"\(2S_1 = \frac{\pi}{4}\)",
    r"\(\frac{16 S_1}{\pi} = 2\)"))

at(11)

q(12, "Integrals",
  STEM1112 + p(r"The value of \(\frac{48 S_2}{\pi^2}\) is ___."),
  [], {"value": 1.5, "tolerance": 0.01},
  p(r"\(S_2 = \int_{\pi/8}^{3\pi/8} \sin^2 x\,|4x - \pi|\,dx\) .......... (i)",
    r"\(S_2 = \int_{\pi/8}^{3\pi/8} \sin^2\left(\frac{3\pi}{8} + \frac{\pi}{8} - x\right)\left|4\left(\frac{3\pi}{8} + \frac{\pi}{8} - x\right) - \pi\right|dx\)",
    r"\(S_2 = \int_{\pi/8}^{3\pi/8} \cos^2 x\,|\pi - 4x|\,dx\) .......... (ii)",
    r"From (i) and (ii), we get",
    r"\(2S_2 = \int_{\pi/8}^{3\pi/8} |4x - \pi|\,dx\)",
    img(12, 12, (225, 990, 700, 1275), "graph of y = |4x - pi| with the two equal triangular areas A1 (from pi/8 to pi/4) and A2 (from pi/4 to 3pi/8), A1 = 1/2 x pi/8 x pi/2 = pi squared/32 = A2"),
    r"\(A_1 = \frac{1}{2} \times \frac{\pi}{8} \times \frac{\pi}{2} = \frac{\pi^2}{32}\)",
    r"\(A_1 = A_2\)",
    r"\(2S_2 = \frac{\pi^2}{16}\)",
    r"\(S_2 = \frac{\pi^2}{32}\)",
    r"\(\Rightarrow \frac{48 S_2}{\pi^2} = \frac{48}{32} = \frac{3}{2} = 1.5\)"))

at(13)

PARA1314 = p(r"Let \(M = \{(x, y) \in \mathbb{R} \times \mathbb{R} : x^2 + y^2 \le r^2\}\), where \(r \gt 0\). Consider the geometric progression \(a_n = \frac{1}{2^{n-1}}\), \(n = 1, 2, 3, \ldots\). Let \(S_0 = 0\) and, for \(n \ge 1\), let \(S_n\) denote the sum of the first n terms of this progression. For \(n \ge 1\), let \(C_n\) denote the circle with centre \((S_{n-1}, 0)\) and radius \(a_n\), and \(D_n\) denote the circle with center \((S_{n-1}, S_{n-1})\) and radius \(a_n\).")

q(13, "Sequences and Series",
  PARA1314 + p(r"Consider M with \(r = \frac{1025}{513}\). Let k be the number of all those circles \(C_n\) that are inside M. Let \(\ell\) be the maximum possible number of circles among these k circles such that no two circles intersect. Then"),
  opts(r"\(k + 2\ell = 22\)", r"\(2k + \ell = 26\)", r"\(2k + 3\ell = 34\)", r"\(3k + 2\ell = 40\)"),
  ["D"],
  p(img(13, 13, (170, 1010, 640, 1290), "the circle M centred at the origin with the circles C1, C2, C3, ... of radii 1, 1/2, 1/4, ... placed side by side along the x-axis inside it, marked with the distances 1, 3/2 and the radius r = 2 - 1/(2^9 + 1)"),
    r"\(S_1 = 1,\ S_2 = 1 + \frac{1}{2},\ S_3 = 1 + \frac{1}{2} + \frac{1}{2^2}\)",
    r"\(S_n = \frac{1\left(1 - \frac{1}{2^n}\right)}{1 - \frac{1}{2}} = 2 - \frac{1}{2^{n-1}}\)",
    r"\(C_1 \equiv\) Circle with centre \((0, 0)\) and radius 1",
    r"\(C_2 \equiv\) Circle with centre \((1, 0)\) and radius \(\frac{1}{2}\)",
    r"\(C_3 \equiv\) Circle with centre \(\left(\frac{3}{2}, 0\right)\) and radius \(\frac{1}{4}\)",
    r"\(C_4 \equiv\) Circle with centre \(\left(\frac{7}{4}, 0\right)\) and radius \(\frac{1}{8}\)",
    r"Number of circles is (k)",
    r"\(\Rightarrow 1 + \frac{1}{2} + \frac{1}{2^2} + \cdots + \frac{1}{2^{k-1}} \le \frac{1025}{513}\)",
    r"\(\Rightarrow 1 - \frac{1}{2^k} \le \frac{1025}{1026}\)",
    r"\(\Rightarrow \frac{1}{1026} \le \frac{1}{2^k} \Rightarrow k = 10\)",
    r"\(\ell\) = maximum number of circles such that no two circles intersect \(= 5\)",
    r"If we select circles 1, 3, 5, 7, 9 or 2, 4, 6, 8, 10",
    r"(D) is correct"))

at(14)

q(14, "Sequences and Series",
  PARA1314 + p(r"Consider M with \(r = \frac{(2^{199} - 1)\sqrt{2}}{2^{198}}\). The number of all those circles \(D_n\) that are inside M is"),
  opts("198", "199", "200", "201"),
  ["B"],
  p(r"Centre \((S_{n-1}, S_{n-1})\), \(r_n = a_n\)",
    r"\(\sqrt{2} \cdot S_{n-1} \lt r - a_n\)",
    r"\(\Rightarrow \sqrt{2}\left(2 - \frac{1}{2^{n-2}}\right) \lt \frac{(2^{199} - 1)\sqrt{2}}{2^{198}} - \frac{1}{2^{n-1}}\)",
    r"\(\Rightarrow \sqrt{2}\frac{(2^{n-1} - 1)}{2^{n-2}} \lt \frac{(2^{199} - 1)\sqrt{2}}{2^{198}} - \frac{1}{2^{n-1}}\)",
    r"\(\Rightarrow \sqrt{2}\frac{(2^{n-1} - 1)}{2^{n-2}} + \frac{1}{2^{n-1}} \lt \frac{(2^{199} - 1)\sqrt{2}}{2^{198}}\)",
    r"\(\Rightarrow n_{max} = 199\)"))

at(15)

PARA1516 = p(r"Let \(\psi_1 : [0, \infty) \to \mathbb{R}\), \(\psi_2 : [0, \infty) \to \mathbb{R}\), \(f : [0, \infty) \to \mathbb{R}\) and \(g : [0, \infty) \to \mathbb{R}\) be functions such that \(f(0) = g(0) = 0\),",
             r"\(\psi_1(x) = e^{-x} + x,\ x \ge 0\),",
             r"\(\psi_2(x) = x^2 - 2x - 2e^{-x} + 2,\ x \ge 0\),",
             r"\(f(x) = \int_{-x}^{x} (|t| - t^2)e^{-t^2}\,dt,\ x \gt 0\)",
             r"and \(g(x) = \int_0^{x^2} \sqrt{t}\,e^{-t}\,dt,\ x \gt 0\).")

q(15, "Application of Derivatives",
  PARA1516 + p(r"Which of the following statements is TRUE ?"),
  opts(r"\(f\left(\sqrt{\ln 3}\right) + g\left(\sqrt{\ln 3}\right) = \frac{1}{3}\)",
       r"For every \(x \gt 1\), there exists an \(\alpha \in (1, x)\) such that \(\psi_1(x) = 1 + \alpha x\)",
       r"For every \(x \gt 0\), there exists a \(\beta \in (0, x)\) such that \(\psi_2(x) = 2x(\psi_1(\beta) - 1)\)",
       r"\(f\) is an increasing function on the interval \(\left[0, \frac{3}{2}\right]\)"),
  ["C"],
  p(r"\(f(x) = 2\int_0^x (t - t^2)e^{-t^2}\,dt\)",
    r"\(g(x) = \int_0^{x^2} \sqrt{t}\,e^{-t}\,dt\)",
    r"\(t \to t^2 \Rightarrow dt \to 2t\,dt\)",
    r"\(g(x) = 2\int_0^x t^2 e^{-t^2}\,dt\)",
    r"\(f(x) = 2\int_0^x t e^{-t^2}\,dt - 2\int_0^x t^2 e^{-t^2}\,dt = 2\int_0^x t e^{-t^2}\,dt - g(x)\)",
    r"\(f(x) + g(x) = 2\int_0^x t e^{-t^2}\,dt = \int_0^x e^{-t^2}\,2t\,dt = \left(-e^{-t^2}\right)_0^x = 1 - e^{-x^2}\)",
    r"\(f\left(\sqrt{\ln 3}\right) + g\left(\sqrt{\ln 3}\right) = 1 - e^{-\ln 3} = 1 - \frac{1}{3} = \frac{2}{3}\)",
    r"\(\Rightarrow\) (A) is wrong",
    r"\(f'(x) = 2(x - x^2)e^{-x^2} = 2x(1 - x)e^{-x^2}\)",
    r"\(\Rightarrow f'(x) \gt 0\) for \(x \in (0, 1)\)",
    r"\(\Rightarrow\) (D) is wrong",
    r"\(\psi_1(x) = e^{-x} + x \Rightarrow \psi_1'(x) = -e^{-x} + 1\)",
    r"\(\psi_1'(x) = 1 - e^{-x} \gt 0\ \forall x \gt 1\)",
    r"\(\Rightarrow \psi_1'(x)_{max} = \psi_1'(\infty) \to 1\)",
    r"slope of \(\psi_1(x)\) is \(1 - e^{-x}\), which is always \(\lt 1\).",
    r"But slope of \(1 + \alpha x\) is \(\alpha \gt 1\) always",
    r"\(\Rightarrow\) (B) is wrong",
    r"LMVT for \(\psi_2(x)\) in \((0, x)\)",
    r"\(\Rightarrow \frac{\psi_2(x) - \psi_2(0)}{x - 0} = \psi_2'(\beta)\) for \(\beta \in (0, x)\)",
    r"\(\Rightarrow \frac{\psi_2(x) - 0}{x} = 2\beta - 2 + 2e^{-\beta}\)",
    r"\(\Rightarrow \psi_2(x) = 2x(e^{-\beta} + \beta - 1) = 2x(\psi_1(\beta) - 1)\)",
    r"\(\Rightarrow\) (C) is true"))

at(16)

q(16, "Application of Derivatives",
  PARA1516 + p(r"Which of the following statements is TRUE ?"),
  opts(r"\(\psi_1(x) \le 1\), for all \(x \gt 0\)",
       r"\(\psi_2(x) \le 0\), for all \(x \gt 0\)",
       r"\(f(x) \ge 1 - e^{-x^2} - \frac{2}{3}x^3 + \frac{2}{5}x^5\), for all \(x \in \left(0, \frac{1}{2}\right)\)",
       r"\(g(x) \le \frac{2}{3}x^3 - \frac{2}{5}x^5 + \frac{1}{7}x^7\), for all \(x \in \left(0, \frac{1}{2}\right)\)"),
  ["D"],
  p(r"(A) \(\psi_1(x) = e^{-x} + x\)",
    r"\(\psi_1'(x) = 1 - e^{-x} = 0\) at \(x = 0\)",
    r"Hence always increasing",
    r"\(\Rightarrow \psi_1(x) \gt 1\)  (\(\because \psi_1(0) = 1\))",
    r"(B) \(\psi_2'(x) = 2x - 2 + 2e^{-x}\)",
    r"\(\psi_2''(x) = 2 - 2e^{-x} \ge 0\ \forall x \gt 0 \Rightarrow \psi_2'(x)\) is increasing \(\Rightarrow \psi_2'(x) \gt \psi_2'(0)\)",
    r"\(\Rightarrow \psi_2'(x) \gt 0,\ \forall x \gt 0\)",
    r"\(\Rightarrow \psi_2(x)\) is increasing \(\forall x \gt 0\)",
    r"\(\Rightarrow \psi_2(x) \gt 0\ \forall x \gt 0\)",
    r"\(\Rightarrow\) (B) is wrong",
    r"(C) \(f(x) = 2\int_0^x (t - t^2)e^{-t^2}\,dt\)",
    r"\(f(x) = \left(-e^{-t^2}\right)_0^x - 2\int_0^x t^2 e^{-t^2}\,dt\)",
    r"\(= 1 - e^{-x^2} - 2\int_0^x t^2\left(1 - t^2 + \frac{t^4}{2!} - \cdots\right)dt\)",
    r"\(= 1 - e^{-x^2} - \frac{2x^3}{3} + \frac{2x^5}{5} - \frac{2x^7}{2 \cdot 7} + \frac{2x^9}{6 \cdot 9} - \cdots\)",
    r"\(= f(x) - 1 + e^{-x^2} + \frac{2x^3}{3} - \frac{2x^5}{5} \lt 0\) in \(\left(0, \frac{1}{2}\right)\)",
    r"(D) \(g(x) = \int_0^{x^2} \sqrt{t}\,e^{-t}\,dt\)",
    r"Put \(t = z^2\)",
    r"\(g(x) = \int_0^x 2z^2 e^{-z^2}\,dz = \int_0^x 2z^2\left(1 - z^2 + \frac{z^4}{2!} - \cdots\right)dz\)",
    r"\(g(x) = \frac{2x^3}{3} - \frac{2x^5}{5} + \frac{2x^7}{2 \cdot 7} - \frac{2x^9}{6 \cdot 9} - \cdots\)",
    r"\(g(x) - \frac{2x^3}{3} + \frac{2x^5}{5} - \frac{2x^7}{2 \cdot 7} \le 0\)."))

at(17)

q(17, "Probability",
  p(r"A number is chosen at random from the set \(\{1, 2, 3, \ldots, 2000\}\). Let p be the probability that the chosen number is a multiple of 3 or a multiple of 7. Then the value of 500p is ___."),
  [], {"value": 214, "tolerance": 0},
  p(r"Multiple of 3 = 3, 6, 9, \(\ldots\), 1998 \(\to\) 666",
    r"Multiple of 7 = 7, 14, \(\ldots\), 1995 \(\to\) 285",
    r"Multiple of 21 = 21, 42, \(\ldots\), 1995 \(\to\) 95",
    r"\(p = \frac{666 + 285 - 95}{2000} = \frac{856}{2000} = \frac{214}{500} = p\)",
    r"\(500p = 214\)"))

q(18, "Conic Sections",
  p(r"Let E be the ellipse \(\frac{x^2}{16} + \frac{y^2}{9} = 1\). For any three distinct points P, Q and Q&prime; on E, let M(P, Q) be the mid-point of the line segment joining P and Q, and M(P, Q&prime;) be the mid-point of the line segment joining P and Q&prime;. Then the maximum possible value of the distance between M(P, Q) and M(P, Q&prime;), as P, Q and Q&prime; vary on E, is ___."),
  [], {"value": 4, "tolerance": 0},
  p(img(18, 18, (170, 240, 610, 420), "the ellipse with major axis A'A on the x-axis, a point P at the top, points Q and Q' on it, M1 the mid-point of PQ and M2 the mid-point of PQ'"),
    r"In a triangle the line joining the mid points of two sides is half of and parallel to the third side",
    r"\(M_1 M_2 = \frac{1}{2}QQ'\)",
    r"Maximum value of \(QQ'\) is \(AA'\)",
    r"Hence maximum value of \(M_1 M_2 = \frac{1}{2}AA' = 4\)"))

at(18)

q(19, "Integrals",
  p(r"For any real number x, let \([x]\) denote the largest integer less than or equal to x. If",
    r"\[I = \int_0^{10} \left[\sqrt{\frac{10x}{x + 1}}\right]dx,\]",
    r"then the value of 9I is ___."),
  [], {"value": 182, "tolerance": 0},
  p(r"\(\frac{10x}{x + 1} = 1 \Rightarrow x = \frac{1}{9}\)",
    r"\(\frac{10x}{x + 1} = 4 \Rightarrow x = \frac{2}{3}\)",
    r"\(\frac{10x}{x + 1} = 9 \Rightarrow x = 9\)",
    r"\(I = \int_0^{1/9} 0\,dx + \int_{1/9}^{2/3} 1\,dx + \int_{2/3}^{9} 2\,dx + \int_9^{10} 3\,dx\)",
    r"\(I = 0 + [x]_{1/9}^{2/3} + [2x]_{2/3}^{9} + [3x]_9^{10}\)",
    r"\(I = \frac{2}{3} - \frac{1}{9} + 18 - \frac{4}{3} + 30 - 27\)",
    r"\(I = 21 - \frac{2}{3} - \frac{1}{9} = \frac{182}{9}\)",
    r"So, \(9I = 182\)"))

paper.save()
