"""03 Apr 2025 Shift 1, Maths (Q1-Q25), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2025-04-03-s1-mat")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(1, "Continuity and Differentiability",
  p(r"Let \(f(x) = \begin{cases} (1 + ax)^{1/x}, & x \lt 0 \\ 1 + b, & x = 0 \\ \dfrac{(x + 4)^{1/2} - 2}{(x + c)^{1/3} - 2}, & x \gt 0 \end{cases}\)",
    r"be continuous at \(x = 0\). Then \(e^a bc\) is equal to:"),
  opts("48", "64", "36", "72"),
  ["A"],
  p(r"Hence \(f(0) = b + 1\)",
    r"RHL \(= \lim_{x \to 0^+} \frac{(x + 4)^{1/2} - 2}{(x + c)^{1/3} - 2}\) (for \(\frac{0}{0}\) form, \(c^{1/3} - 2 = 0 \Rightarrow c = 8\))",
    r"\(= \lim_{x \to 0} \frac{2\left(1 + \frac{x}{4}\right)^{1/2} - 2}{2\left(1 + \frac{x}{8}\right)^{1/3} - 2} = \lim_{x \to 0} \frac{1 + \frac{x}{8} - 1}{1 + \frac{x}{8} \cdot \frac{1}{3} - 1} = \frac{\frac{1}{8}}{\frac{1}{8} \cdot \frac{1}{3}} = 3\)",
    r"\(\therefore b + 1 = 3 \Rightarrow b = 2\)",
    r"LHL \(= \lim_{x \to 0} (1 + ax)^{1/x} = \lim_{x \to 0} e^{\frac{1 + ax - 1}{x}} = e^a = 3\)",
    r"\(\therefore e^a \cdot bc = 3 \cdot 2 \cdot 8 = 48\)"))

at(3)

q(2, "Conic Sections",
  p(r"A line passing through the point \(P(\sqrt{5}, \sqrt{5})\) intersects the ellipse \(\frac{x^2}{36} + \frac{y^2}{25} = 1\) at A and B such that \((PA) \cdot (PB)\) is maximum. Then \(5(PA^2 + PB^2)\) is equal to:"),
  opts("218", "290", "338", "377"),
  ["C"],
  p(r"\(\frac{x - \sqrt{5}}{\cos\theta} = \frac{y - \sqrt{5}}{\sin\theta} = r\)",
    r"\(\frac{(r\cos\theta + \sqrt{5})^2}{36} + \frac{(r\sin\theta + \sqrt{5})^2}{25} - 1 = 0\)",
    r"\(25(r\cos\theta + \sqrt{5})^2 + 36(r\sin\theta + \sqrt{5})^2 - 900 = 0\)",
    r"\(r^2(25\cos^2\theta + 36\sin^2\theta) + r(50\sqrt{5}\cos\theta + 72\sqrt{5}\sin\theta) - 595 = 0\), with roots \(r_1\) and \(-r_2\)",
    r"\(r_1(-r_2) = \frac{-595}{25\cos^2\theta + 36 - 36\cos^2\theta}\); for \((r_1 \cdot r_2)_{\max}\), \(\theta = 0\)",
    r"Line is \(y = \sqrt{5}\)",
    r"Now solving with ellipse we get \(A\left(\frac{12}{\sqrt{5}}, \sqrt{5}\right)\), \(B\left(\frac{-12}{\sqrt{5}}, \sqrt{5}\right)\)",
    r"Now \(5(PA^2 + PB^2) = 338\)"))

q(3, "Integrals",
  p(r"Let the domain of the function \(f(x) = \log_2 \log_4 \log_6(3 + 4x - x^2)\) be \((a, b)\). If \(\int_0^{b-a} [x^2]\,dx = p - \sqrt{q} - \sqrt{r}\), \(p, q, r \in \mathbb{N}\), \(\gcd(p, q, r) = 1\), where \([\cdot]\) is the greatest integer function, then \(p + q + r\) is equal to"),
  opts("10", "9", "11", "8"),
  ["A"],
  p("For Domain",
    r"\(3 + 4x - x^2 \gt 0 \Rightarrow x^2 - 4x - 3 \lt 0 \Rightarrow x \in (2 - \sqrt{7}, 2 + \sqrt{7})\)",
    r"and \(3 + 4x - x^2 \gt 1 \Rightarrow x^2 - 4x - 2 \lt 0 \Rightarrow x \in (2 - \sqrt{6}, 2 + \sqrt{6})\)",
    r"Also \(\log_4(\log_6(3 + 4x - x^2)) \gt 0 \Rightarrow \log_6(3 + 4x - x^2) \gt 1 \Rightarrow 3 + 4x - x^2 \gt 6 \Rightarrow 0 \gt x^2 - 4x + 3 \Rightarrow x \in (1, 3)\)",
    r"Final domain \(x \in (1, 3)\)",
    r"Now \(\int_0^2 [x^2]\,dx = \int_0^1 0\,dx + \int_1^{\sqrt{2}} 1\,dx + \int_{\sqrt{2}}^{\sqrt{3}} 2\,dx + \int_{\sqrt{3}}^{2} 3\,dx\)",
    r"\(= (\sqrt{2} - 1) + 2(\sqrt{3} - \sqrt{2}) + 3(2 - \sqrt{3}) = 5 - \sqrt{2} - \sqrt{3}\)",
    r"\(\therefore p + q + r = 5 + 2 + 3 = 10\)"))

at(4)

q(4, "Three Dimensional Geometry",
  p(r"Let a line passing through the point \((4, 1, 0)\) intersect the line \(L_1 : \frac{x - 1}{2} = \frac{y - 2}{3} = \frac{z - 3}{4}\) at the point \(A(\alpha, \beta, \gamma)\) and the line \(L_2 : x - 6 = y = -z + 4\) at the point \(B(a, b, c)\). Then \(\begin{vmatrix} 1 & 0 & 1 \\ \alpha & \beta & \gamma \\ a & b & c \end{vmatrix}\) is equal to"),
  opts("16", "6", "12", "8"),
  ["D"],
  p(img(4, 4, (195, 733, 600, 1075), "line through (4, 1, 0) cutting line 1 at A(α, β, γ) and line 2 at B(a, b, c)"),
    r"Let \(A(\alpha, \beta, \gamma) = A(2\delta + 1, 3\delta + 2, 4\delta + 3)\) and \(B(a, b, c) = B(6 + t, t, 4 - t)\)",
    r"Now \(\frac{2\delta + 1 - 4}{6 + t - 4} = \frac{3\delta + 2 - 1}{t - 1} = \frac{4\delta + 3 - 0}{4 - t}\) ...(1)",
    r"Now \(\frac{2\delta - 3}{2 + t} = \frac{4\delta + 3}{4 - t}\) & \(\frac{3\delta + 1}{t - 1} = \frac{4\delta + 3}{4 - t}\)",
    r"\(\frac{4\delta - 6}{4 + 2t} = \frac{4\delta + 3}{4 - t} = \frac{-9}{3t} = \frac{3\delta + 1}{t - 1} = \frac{\frac{3}{4}(4\delta + 3)}{\frac{3}{4}(4 - t)}\)",
    r"\(\frac{-9}{3t} = \frac{-5}{7t - 16} \Rightarrow t = 3\)",
    r"Put in (1) we get \(\delta = -1\)",
    r"Now \(A(\alpha, \beta, \gamma) = A(-1, -1, -1)\) and \(B(a, b, c) = B(9, 3, 1)\)",
    r"Now \(\begin{vmatrix} 1 & 0 & 1 \\ \alpha & \beta & \gamma \\ a & b & c \end{vmatrix} = 8\)"))

at(5)

q(5, "Binomial Theorem",
  p(r"If \(\sum_{r=1}^{9} \left(\frac{r + 3}{2^r}\right) \cdot {}^{9}C_r = \alpha\left(\frac{3}{2}\right)^9 - \beta\), \(\alpha, \beta \in \mathbb{N}\), then \((\alpha + \beta)^2\) is equal to"),
  opts("81", "18", "9", "27"),
  ["A"],
  p(r"\(= \sum_{r=1}^{9} \frac{r}{2^r} \cdot \frac{9}{r} \cdot {}^{8}C_{r-1} + \sum_{r=1}^{9} \frac{3}{2^r}\left({}^{9}C_r\right)\)",
    r"\(= \frac{9}{2}\sum_{r=1}^{9} {}^{8}C_{r-1} \frac{1}{2^{r-1}} + 3\sum_{r=1}^{9} \frac{{}^{9}C_r}{2^r}\)",
    r"\(= \frac{9}{2}\left(1 + \frac{1}{2}\right)^8 + 3\left[\left(1 + \frac{1}{2}\right)^9 - 1\right]\)",
    r"\(= \frac{9}{2} \times \frac{3^8}{2^8} + 3 \times \frac{3^9}{2^9} - 3 = \frac{3^{10}}{2^9} + \frac{3^{10}}{2^9} - 3\)",
    r"\(= \frac{3^{10}}{2^8} - 3 = 3 \times 2\left(\frac{3}{2}\right)^9 - 3\)",
    r"Now \(\alpha = 6\), \(\beta = 3\)",
    r"\((\alpha + \beta)^2 = 81\)"))

q(6, "Straight Lines",
  p(r"A line passes through the origin and makes equal angles with the positive coordinate axes. It intersects the line \(L_1 : 2x + y + 6 = 0\) and \(L_2 : 4x + 2y - p = 0\), \(p \gt 0\), at the points A and B, respectively. If \(AB = \frac{9}{\sqrt{2}}\) and the foot of the perpendicular from the point A on the line \(L_2\) is M, then \(\frac{AM}{BM}\) is equal to"),
  opts("3", "2", "5", "4"),
  ["A"],
  p(img(6, 6, (180, 128, 580, 360), "parallel lines L1 and L2, line through A on L1 meeting L2 at B at angle θ with AB = 9/√2, perpendicular AM from A to L2"),
    r"\(\tan\theta = \left|\frac{-2 - 1}{1 + (-2)(1)}\right| = \frac{3}{1}\)",
    r"\(\sin\theta = \frac{3}{\sqrt{10}}\)",
    r"\(AM = \frac{3}{\sqrt{10}} \times \frac{9}{\sqrt{2}} = \frac{27}{\sqrt{20}} = \frac{27}{2\sqrt{5}}\)",
    r"Distance between \(L_1\) (\(2x + y + 6 = 0\)) and \(L_2\) (\(2x + y - \frac{p}{2} = 0\)): \(AM = \frac{\left|6 + \frac{p}{2}\right|}{\sqrt{5}} = \frac{27}{2\sqrt{5}}\)",
    r"\(6 + \frac{p}{2} = \frac{27}{2} \Rightarrow p = 15\) as \(p \gt 0\)",
    r"\(BM = \sqrt{\frac{81}{2} - \left(\frac{27}{2\sqrt{5}}\right)^2} = \sqrt{\frac{810 - 729}{20}} = \sqrt{\frac{81}{20}} = \frac{9}{2\sqrt{5}}\)",
    r"Now \(\frac{AM}{BM} = \frac{\frac{27}{2\sqrt{5}}}{\frac{9}{2\sqrt{5}}} = 3\)"),
  note="Solution corrected: source solves the distance equation as 6 + 27/2 = p/2, giving p = 39; correct value is p = 15 (does not affect the answer).")

at(6)

q(7, "Integrals",
  p(r"Let \(f(x) = \int x^3\sqrt{3 - x^2}\,dx\). If \(5f(\sqrt{2}) = -4\), then \(f(1)\) is equal to"),
  opts(r"\(-\frac{8\sqrt{2}}{5}\)", r"\(-\frac{6\sqrt{2}}{5}\)", r"\(-\frac{2\sqrt{2}}{5}\)", r"\(-\frac{4\sqrt{2}}{5}\)"),
  ["B"],
  p(r"\(f(x) = \int x^3\sqrt{3 - x^2}\,dx = \int x^2\sqrt{3 - x^2}\,x\,dx\)",
    r"Let \(3 - x^2 = t \therefore -2x\,dx = dt\)",
    r"\(\therefore f(x) = \int (3 - t)\sqrt{t}\left(-\frac{1}{2}dt\right) = \frac{1}{2}\int (t^{3/2} - 3t^{1/2})\,dt\)",
    r"\(= \frac{1}{2}\frac{t^{5/2}}{5/2} - \frac{3}{2}\frac{t^{3/2}}{3/2} + c = \frac{t^{5/2}}{5} - t^{3/2} + c = \frac{(3 - x^2)^{5/2}}{5} - (3 - x^2)^{3/2} + c\)",
    r"Put \(x = \sqrt{2}\): \(f(\sqrt{2}) = -\frac{4}{5} = \frac{1}{5} - 1 + c\)",
    r"\(-\frac{4}{5} = -\frac{4}{5} + c \Rightarrow c = 0\)",
    r"\(\therefore f(x) = \frac{(3 - x^2)^{5/2}}{5} - (3 - x^2)^{3/2}\)",
    r"\(\therefore f(1) = \frac{2^{5/2}}{5} - 2^{3/2} = \sqrt{2}\left(\frac{4}{5} - 2\right) = \sqrt{2}\left(-\frac{6}{5}\right) = -\frac{6\sqrt{2}}{5}\)"))

q(8, "Determinants",
  p(r"If \(y(x) = \begin{vmatrix} \sin x & \cos x & \sin x + \cos x + 1 \\ 27 & 28 & 27 \\ 1 & 1 & 1 \end{vmatrix}\), \(x \in \mathbb{R}\), then \(\frac{d^2y}{dx^2} + y\) is equal to"),
  opts("27", "28", r"\(-1\)", "1"),
  ["C"],
  p(r"\(y = \sin x(28 - 27) - \cos x(27 - 27) + (\sin x + \cos x + 1)(27 - 28)\)",
    r"\(= \sin x - 0 - \sin x - \cos x - 1\)",
    r"\(y = -\cos x - 1\)",
    r"\(\therefore \frac{dy}{dx} = \sin x \therefore \frac{d^2y}{dx^2} = \cos x\)",
    r"\(\therefore \frac{d^2y}{dx^2} + y = \cos x - \cos x - 1 = -1\)"))

q(9, "Inverse Trigonometric Functions",
  p(r"If the domain of the function \(f(x) = \log_e\left(\frac{2x - 3}{5 + 4x}\right) + \sin^{-1}\left(\frac{4 + 3x}{2 - x}\right)\) is \([\alpha, \beta)\), then \(\alpha^2 + 4\beta\) is equal to"),
  opts("7", "3", "4", "5"),
  ["C"],
  p(r"\(\frac{2x - 3}{5 + 4x} \gt 0 \Rightarrow x \in \left(-\infty, \frac{-5}{4}\right) \cup \left(\frac{3}{2}, \infty\right)\) ...(1)",
    r"& \(-1 \le \frac{4 + 3x}{2 - x} \le 1\)",
    r"\(0 \le \frac{2 - x + 4 + 3x}{2 - x}\) & \(\frac{4 + 3x - 2 + x}{2 - x} \le 0\)",
    r"solving \(x \in \left[-3, \frac{-5}{4}\right)\)",
    r"Now \(\alpha^2 + 4\beta = 9 - 5 = 4\)"))

at(8)

q(10, "Trigonometric Functions",
  p(r"The number of solutions of the equation \(2x + 3\tan x = \pi\), \(x \in [-2\pi, 2\pi] - \left\lbrace \pm\frac{\pi}{2}, \pm\frac{3\pi}{2} \right\rbrace\) is:"),
  opts("4", "6", "6", "5"),
  ["D"],
  p(r"\(\tan x = \frac{\pi - 2x}{3}\)",
    img(10, 8, (180, 695, 640, 970), "graph of y = tan x on [−2π, 2π] with asymptotes and the decreasing line y = (π − 2x)/3 cutting each branch once"),
    "Total 5 solutions"))

q(11, "Conic Sections",
  p(r"The radius of the smallest circle which touches the parabolas \(y = x^2 + 2\) and \(x = y^2 + 2\) is"),
  opts(r"\(\frac{7\sqrt{2}}{8}\)", r"\(\frac{7\sqrt{2}}{2}\)", r"\(\frac{7\sqrt{2}}{4}\)", r"\(\frac{7\sqrt{2}}{16}\)"),
  ["A"],
  p(img(11, 9, (175, 117, 620, 450), "parabolas y = x² + 2 with vertex (0, 2) and x = y² + 2 with vertex (2, 0), symmetric about y = x; A(x, y) on the first parabola and B its foot on y = x"),
    r"\(x^2 + 2 = y\) & \(y^2 + 2 = x\) are inverse of each other",
    r"Let \(A(x_1, y_1)\) lies on \(x^2 + 2 = y\), then normal at A is",
    r"\(y - y_1 = -\frac{1}{2x_1}(x - x_1)\)",
    r"Slope of normal \(= -\frac{1}{2x_1} = -1 \Rightarrow x_1 = \frac{1}{2}\)",
    r"Put in \(x^2 + 2 = y\): \(\frac{1}{4} + 2 = y \Rightarrow y = \frac{9}{4}\)",
    r"radius \(AB = \left|\frac{\frac{1}{2} - \frac{9}{4}}{\sqrt{2}}\right| = \frac{7}{4\sqrt{2}}\)"))

at(9)

q(12, "Complex Numbers and Quadratic Equations",
  p(r"Let \(\alpha\) and \(\beta\) be the roots of \(x^2 + \sqrt{3}x - 16 = 0\), and \(\gamma\) and \(\delta\) be the roots \(x^2 + 3x - 1 = 0\). If \(P_n = \alpha^n + \beta^n\) and \(Q_n = \gamma^n + \delta^n\), then \(\frac{P_{25} + \sqrt{3}P_{24}}{2P_{23}} + \frac{Q_{25} - Q_{23}}{Q_{24}}\) is equal to"),
  opts("3", "5", "7", "4"),
  ["B"],
  p(r"\(\alpha, \beta\) are roots of \(x^2 + \sqrt{3}x - 16 = 0\) and \(P_n = \alpha^n + \beta^n\)",
    r"\(P_n + \sqrt{3}P_{n-1} - 16P_{n-2} = 0\)",
    r"\(\therefore P_{25} + \sqrt{3}P_{24} - 16P_{23} = 0 \Rightarrow \frac{P_{25} + \sqrt{3}P_{24}}{2P_{23}} = 8\)",
    r"Similarly \(Q_n + 3Q_{n-1} - Q_{n-2} = 0\)",
    r"\(\therefore Q_{25} + 3Q_{24} - Q_{23} = 0 \Rightarrow \frac{Q_{25} - Q_{23}}{Q_{24}} = -3\)",
    r"\(\therefore \frac{P_{25} + \sqrt{3}P_{24}}{2P_{23}} + \frac{Q_{25} - Q_{23}}{Q_{24}} = 8 - 3 = 5\)"))

at(10)

q(13, "Three Dimensional Geometry",
  p(r"Line \(L_1\) passes through the point \((1, 2, 3)\) and is parallel to z-axis. Line \(L_2\) passes through the point \((\lambda, 5, 6)\) and is parallel to y-axis. Let for \(\lambda = \lambda_1, \lambda_2\) (\(\lambda_2 \lt \lambda_1\)) the shortest distance between the two lines be 3. Then the square of the distance of the point \((\lambda_1, \lambda_2, 7)\) from the line \(L_1\) is"),
  opts("25", "37", "40", "32"),
  ["A"],
  p(r"Line \(L_1\) is \(\frac{x - 1}{0} = \frac{y - 2}{0} = \frac{z - 3}{1}\); it is parallel to \(\vec{b} = \hat{k}\)",
    r"Line \(L_2\): \(\frac{x - \lambda}{0} = \frac{y - 5}{1} = \frac{z - 6}{0}\); it is parallel to \(\vec{d} = \hat{j}\)",
    r"\(\left|\frac{\left((\lambda - 1)\hat{i} + (5 - 2)\hat{j} + (6 - 3)\hat{k}\right) \cdot (\vec{b} \times \vec{d})}{|\vec{b} \times \vec{d}|}\right| = 3\)",
    r"\(|\lambda - 1| = 3 \Rightarrow \lambda = 4, -2\)",
    r"\(\lambda_1 = 4\) & \(\lambda_2 = -2\) (\(\because \lambda_1 \gt \lambda_2\))",
    r"Now distance of point \((\lambda_1, \lambda_2, 7) = (4, -2, 7)\) from line \(L_1\) is",
    r"\(PQ = \sqrt{(4 - 1)^2 + (-2 - 2)^2 + (7 - 7)^2} = \sqrt{9 + 16 + 0}\)",
    r"\(PQ^2 = 25\)"))

q(14, "Binomial Theorem",
  p(r"The sum of all rational terms in the expansion of \((2 + \sqrt{3})^8\) is"),
  opts("3763", "16923", "18817", "33845"),
  ["C"],
  p(r"\(T_{r+1} = {}^{8}C_r\, 2^{8-r}\, 3^{r/2}\)",
    r"for rational terms \(r = 0, 2, 4, 6, 8\).",
    r"sum \(= {}^{8}C_0 \cdot 2^8 \cdot 3^0 + {}^{8}C_2 \cdot 2^6 \cdot 3^1 + {}^{8}C_4 \cdot 2^4 \cdot 3^2 + {}^{8}C_6 \cdot 2^2 \times 3^3 + {}^{8}C_8 \times 2^0 \times 3^4\)",
    r"\(= 256 + 28 \times 64 \times 3 + 70 \times 16 \times 9 + 28 \times 4 \times 27 + 81\)",
    r"\(= 16[16 + 336 + 630 + 189] + 81 = 16 \times 1171 + 81 = 18817\)"))

at(11)

q(15, "Sequences and Series",
  p(r"Let \(a_1, a_2, a_3, \ldots\) be a G.P. of increasing positive numbers. If \(a_3 \cdot a_5 = 729\) and \(a_2 + a_4 = \frac{111}{4}\), then \(24(a_1 + a_2 + a_3)\) is equal to"),
  opts("129", "131", "128", "130"),
  ["A"],
  p(r"Let \(a_1, a_2, a_3, \ldots\) are in G.P.",
    r"\(a_3 a_5 = 729 \Rightarrow ar^2 \cdot ar^4 = 729 \Rightarrow a^2r^6 = 729 \Rightarrow ar^3 = 27\)",
    r"& \(a_2 + a_4 = \frac{111}{4} \Rightarrow ar + ar^3 = \frac{111}{4}\)",
    r"\(ar = \frac{111}{4} - 27 = \frac{111 - 108}{4} = \frac{3}{4}\)",
    r"\(\therefore \frac{ar^3}{ar} = 27 \times \frac{4}{3} = 9 \times 4\)",
    r"\(r^2 = 36 \therefore r = 6 \therefore a = \frac{3}{4} \times \frac{1}{6} = \frac{1}{8}\)",
    r"\(\therefore 24(a_1 + a_2 + a_3) = 24(a + ar + ar^2) = 24a(1 + r + r^2) = 24 \cdot \frac{1}{8}(1 + 6 + 36) = 129\)"))

q(16, "Relations and Functions",
  p(r"Let \(A = \left\lbrace -3, -2, -1, 0, 1, 2, 3 \right\rbrace\). Let R be a relation on A defined by xRy if and only if \(0 \le x^2 + 2y \le 4\). Let \(\ell\) be the number of elements in R and m be the minimum number of elements required to be added in R to make it a reflexive relation. Then \(\ell + m\) is equal to"),
  opts("20", "18", "17", "19"),
  ["B"],
  p(r"for reflexive \(x = y\)",
    r"\(0 \le x^2 + 2x \le 4\)",
    r"\(x \in (-\infty, -2] \cup [0, \infty)\) and \(x^2 + 2x - 4 \le 0 \Rightarrow x \in [-1 - \sqrt{5}, -1 + \sqrt{5}]\)",
    r"So R has \((-3, -3), (-2, -2), (0, 0), (1, 1)\)",
    r"So 3 elements have to be added for reflexive, hence \(m = 3\)",
    r"also when \(x = 0\), \(y = 0, 1, 2 \Rightarrow\) 3 elements",
    r"when \(x = \pm 1\), \(y = 0, 1 \Rightarrow\) 4 elements",
    r"when \(x = \pm 2\), \(y = -2, -1, 0 \Rightarrow\) 6 elements",
    r"when \(x = \pm 3\), \(y = -3 \Rightarrow\) 2 elements",
    r"So total elements \(\ell = 15\)",
    r"So \(\ell + m = 15 + 3 = 18\)"))

at(12)

q(17, "Determinants",
  p(r"Let A be a matrix of order \(3 \times 3\) and \(|A| = 5\). If \(|2\,\text{adj}(3A\,\text{adj}(2A))| = 2^\alpha \cdot 3^\beta \cdot 5^\gamma\), \(\alpha, \beta, \gamma \in \mathbb{N}\), then \(\alpha + \beta + \gamma\) is equal to"),
  opts("27", "26", "28", "25"),
  ["A"],
  p(r"\(\det(2\,\text{adj}(3A\,\text{adj}(2A)))\)",
    r"\(= 2^3|\text{adj}(3A\,\text{adj}(2A))| = 8|3A\,\text{adj}(2A)|^2\)",
    r"\(= 8 \times 3^6|A\,\text{adj}(2A)|^2 = 2^3 \times 3^6|A|^2|\text{adj}(2A)|^2\)",
    r"\(= 2^3 \times 3^6 \times 5^2|2A|^4 = 2^3 \times 3^6 \times 5^2 \times 2^{12}|A|^4\)",
    r"\(= 2^{15} \times 3^6 \times 5^2 \times 5^4 = 2^{15} \times 3^6 \times 5^6\)",
    r"\(\alpha + \beta + \gamma = 27\)"))

q(18, "Differential Equations",
  p(r"Let g be a differentiable function such that \(\int_0^x g(t)\,dt = x - \int_0^x t\,g(t)\,dt\), \(x \ge 0\) and let \(y = y(x)\) satisfy the differential equation \(\frac{dy}{dx} - y\tan x = 2(x + 1)\sec x\,g(x)\), \(x \in \left[0, \frac{\pi}{2}\right)\). If \(y(0) = 0\), then \(y\left(\frac{\pi}{3}\right)\) is equal to"),
  opts(r"\(\frac{2\pi}{3\sqrt{3}}\)", r"\(\frac{4\pi}{3\sqrt{3}}\)", r"\(\frac{4\pi}{3}\)", r"\(\frac{2\pi}{3}\)"),
  ["C"],
  p(r"\(\int_0^x g(t)\,dt = x - \int_0^x t\,g(t)\,dt\)",
    r"diff. w.r.t. x both sides: \(g(x) = 1 - x\,g(x)\)",
    r"\((1 + x)g(x) = 1 \Rightarrow g(x) = \frac{1}{1 + x}\)",
    r"\(\therefore \frac{dy}{dx} - y\tan x = 2\sec x\)",
    r"I.F. \(= e^{-\int \tan x\,dx} = e^{-\ln \sec x} = \cos x\)",
    r"\(\therefore\) Solution is \(y\cos x = \int 2\sec x \cdot \cos x\,dx\)",
    r"\(y\cos x = 2x + c\)",
    r"\(y(0) = 0 \therefore 0 = 0 + c \Rightarrow c = 0\)",
    r"\(\therefore y = 2x\sec x\)",
    r"\(\therefore y\left(\frac{\pi}{3}\right) = 2 \cdot \frac{\pi}{3} \cdot \sec\frac{\pi}{3} = \frac{4\pi}{3}\)"))

at(13)

q(19, "Sequences and Series",
  p(r"The sum \(1 + 3 + 11 + 25 + 45 + 71 + \ldots\) upto 20 terms, is equal to"),
  opts("8124", "7240", "6982", "7130"),
  ["B"],
  p(r"\(S = 1 + 3 + 11 + 25 + \ldots\)",
    r"\(t_n = an^2 + bn + c\)",
    r"\(t_1 = a + b + c = 1\), \(t_2 = 4a + 2b + c = 3\), \(t_3 = 9a + 3b + c = 11\)",
    r"\(\therefore 5a + b = 8\), \(3a + b = 2\)",
    r"\(2a = 6 \therefore a = 3 \therefore b = -7, c = 5\)",
    r"\(\therefore t_n = 3n^2 - 7n + 5\)",
    r"\(\therefore S_n = \sum t_n = 3\sum n^2 - 7\sum n + \sum 5\)",
    r"\(S_n = 3 \cdot \frac{n(n + 1)(2n + 1)}{6} - 7 \cdot \frac{n(n + 1)}{2} + 5n\)",
    r"\(\therefore S_{20} = 3 \cdot \frac{20 \cdot 21 \cdot 41}{6} - \frac{7}{2} \cdot 20 \cdot 21 + 100 = 8610 - 1470 + 100 = 7240\)"))

q(20, "Complex Numbers and Quadratic Equations",
  p(r"Let \(z \in \mathbb{C}\) be such that \(\frac{z^2 + 3i}{z - 2 + i} = 2 + 3i\). Then the sum of all possible values of \(z^2\) is"),
  opts(r"\(-19 - 2i\)", r"\(-19 + 2i\)", r"\(19 - 2i\)", r"\(19 + 2i\)"),
  ["A"],
  p(r"\(z^2 + 3i = (2 + 3i)z + (i - 2)(2 + 3i)\)",
    r"\(z^2 - (2 + 3i)z + 3i - 2i + 3 + 4 + 6i = 0\)",
    r"\(z^2 - (2 + 3i)z + 7 + 7i = 0\)",
    r"roots are \(\alpha, \beta\)",
    r"then \(\alpha^2 + \beta^2 = (\alpha + \beta)^2 - 2\alpha\beta = (2 + 3i)^2 - 2(7 + 7i) = -19 - 2i\)"))

q(21, "Conic Sections",
  p(r"Let the product of the focal distances of the point \(P(4, 2\sqrt{3})\) on the hyperbola \(H : \frac{x^2}{a^2} - \frac{y^2}{b^2} = 1\) be 32. Let the length of the conjugate axis of H be p and the length of its latus rectum be q. Then \(p^2 + q^2\) is equal to ______."),
  [], {"value": 120, "tolerance": 0},
  p(r"product of focal distances of point \(P(4, 2\sqrt{3}) = 32\)",
    r"\(PS_1 \times PS_2 = 32\)",
    r"\((ex_1 - a)(ex_1 + a) = 32\)",
    r"\(e^2 \times 16 - a^2 = 32\)",
    r"\(16\left(1 + \frac{b^2}{a^2}\right) - a^2 = 32\)",
    r"\(16a^2 + 16b^2 - a^4 = 32a^2\)",
    r"\(16b^2 - 16a^2 = a^4\) ...(1)",
    r"also \(P(4, 2\sqrt{3})\) lies on H: \(\frac{16}{a^2} - \frac{12}{b^2} = 1 \Rightarrow \frac{16 - a^2}{a^2} = \frac{12}{b^2}\) ...(2)",
    r"Solving (1) & (2): \(16\left(\frac{a^2}{16 - a^2}\right) \times 12 - 16a^2 = a^4\)",
    r"\(192a^2 - 16a^2(16 - a^2) = a^4(16 - a^2)\)",
    r"\(192 - 256 + 16a^2 = 16a^2 - a^4\)",
    r"\(a^4 = 64 \Rightarrow a^2 = 8\)",
    r"and \(b^2 = \frac{12a^2}{16 - a^2} = \frac{96}{8} = 12\)",
    r"now length of conjugate axis \(= 2b = 4\sqrt{3}\)",
    r"and \(\ell(\text{LR}) = \frac{2b^2}{a} = \frac{2 \times 12}{2\sqrt{2}} = 6\sqrt{2}\)",
    r"Now \(p^2 + q^2 = 48 + 72 = 120\)"))

at(14)

q(22, "Application of Integrals",
  p(r"The area of the region bounded by the curve \(y = \max\left\lbrace |x|, x|x - 2| \right\rbrace\), the x-axis and the lines \(x = -2\) and \(x = 4\) is equal to ______."),
  [], {"value": 12, "tolerance": 0},
  p(img(22, 14, (195, 775, 735, 1175), "shaded region under y = max{|x|, x|x − 2|} from x = −2 to x = 4: triangle from (−2, 2) to the origin, the arc 2x − x² from 0 to 1, the line y = x from 1 to 3, and the curve x² − 2x from 3 to 4 up to Q"),
    r"Required area \(= \frac{1}{2} \times 2 \times 2 + \int_0^1 (2x - x^2)\,dx + \frac{1}{2}(2)(1 + 3) + \int_3^4 (x^2 - 2x)\,dx\)",
    r"\(= 2 + \left(x^2 - \frac{x^3}{3}\right)_0^1 + 4 + \left(\frac{x^3}{3} - x^2\right)_3^4\)",
    r"\(= 2 + \left(1 - \frac{1}{3}\right) + 4 + \left(\frac{64}{3} - 16\right) - (9 - 9)\)",
    r"\(= \frac{8}{3} + 4 + \frac{16}{3} = 12\)"))

at(15)

q(23, "Vector Algebra",
  p(r"Let \(\vec{a} = \hat{i} + \hat{j} + \hat{k}\), \(\vec{b} = 3\hat{i} + 2\hat{j} - \hat{k}\), \(\vec{c} = \lambda\hat{j} + \mu\hat{k}\) and \(\hat{d}\) be a unit vector such that \(\vec{a} \times \hat{d} = \vec{b} \times \hat{d}\) and \(\vec{c} \cdot \hat{d} = 1\). If \(\vec{c}\) is perpendicular to \(\vec{a}\), then \(|3\lambda\hat{d} + \mu\vec{c}|^2\) is equal to ______."),
  [], {"value": 5, "tolerance": 0},
  p(r"\((\vec{a} - \vec{b}) \times \vec{d} = 0\)",
    r"\(\vec{d} = \delta(\vec{a} - \vec{b}) = \delta(-2\hat{i} - \hat{j} + 2\hat{k})\)",
    r"\(\vec{c}\) is \(\perp\) to \(\vec{a}\), so \(\vec{c} \cdot \vec{a} = 0\)",
    r"\(\lambda + \mu = 0 \Rightarrow \lambda = -\mu\)",
    r"So \(\vec{c} = \lambda(\hat{j} - \hat{k})\)",
    r"\(\vec{d}\) is unit vector, so \(\vec{d} = \pm\left(\frac{-2\hat{i} - \hat{j} + 2\hat{k}}{3}\right)\)",
    r"Now \(\vec{c} \cdot \vec{d} = 1\)",
    r"\(\left(\frac{-\lambda}{3} - \frac{2\lambda}{3}\right) = \pm 1 \Rightarrow -\lambda = \pm 1 \Rightarrow \lambda = \pm 1\)",
    r"Now \(|3\lambda\vec{d} + \mu\vec{c}|^2 = |3\vec{d} - \vec{c}|^2 = 9d^2 + c^2 - 6\vec{c} \cdot \vec{d} = 9 + 2 - 6 = 5\)"))

q(24, "Probability",
  p(r"All five letter words are made using all the letters A, B, C, D, E and arranged as in an English dictionary with serial numbers. Let the word at serial number n be denoted by \(W_n\). Let the probability \(P(W_n)\) of choosing the word \(W_n\) satisfy \(P(W_n) = 2P(W_{n-1})\), \(n \gt 1\). If \(P(\text{CDBEA}) = \frac{2^\alpha}{2^\beta - 1}\), \(\alpha, \beta \in \mathbb{N}\), then \(\alpha + \beta\) is equal to ______."),
  [], {"value": 183, "tolerance": 0},
  p(r"Total words of 5 letters = 120",
    r"\(P(W_1) + P(W_2) + \ldots + P(W_{120}) = 1\)",
    r"\(P(W_n) = 2P(W_{n-1})\)",
    r"\(P(W_1)[1 + 2 + 2^2 + \ldots + 2^{119}] = 1\)",
    r"\(P(W_1) = \frac{1}{2^{120} - 1}\)",
    r"\(P(W_n) = \frac{2^{n-1}}{2^{120} - 1}\)",
    r"\(\therefore P(\text{CDBEA}) = P(W_{64})\) (as rank is 64) \(= \frac{2^{63}}{2^{120} - 1}\)",
    r"Hence \(\alpha + \beta = 183\)"))

at(16)

q(25, "Permutations and Combinations",
  p(r"If the number of seven-digit numbers, such that the sum of their digits is even, is \(m \cdot n \cdot 10^n\); \(m, n \in \left\lbrace 1, 2, 3, \ldots, 9 \right\rbrace\), then \(m + n\) is equal to ______."),
  [], {"value": 14, "tolerance": 0},
  p(r"Total 7 digit numbers \(= 9 \times 10^6\)",
    r"\(\therefore\) Total 7 digit numbers in which sum of digits is even \(= 45 \times 10^5 = 9 \times 5 \times 10^5\)",
    r"\(\therefore m = 9, n = 5\)",
    r"so \(m + n = 14\)"))

paper.save()
