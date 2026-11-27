"""22 Jan 2026 Shift 1, Maths (Q1-Q25), from Career Point's whole-paper PDF (Maths on pages 1-11)."""
from transcribe.kit import Paper, opts, p

paper = Paper("2026-01-22-s1-mat")
q, img, at = paper.q, paper.img, paper.at

at(1)

q(1, "Vector Algebra",
  p(r"Let \(\overrightarrow{AB} = 2\hat{i} + 4\hat{j} - 5\hat{k}\) and \(\overrightarrow{AD} = \hat{i} + 2\hat{j} + \lambda\hat{k}\), \(\lambda \in \mathbb{R}\). Let the projection of the vector \(\vec{v} = \hat{i} + \hat{j} + \hat{k}\) on the diagonal \(\overrightarrow{AC}\) of the parallelogram ABCD be of length one unit. If \(\alpha, \beta\), where \(\alpha > \beta\), be the roots of the equation \(\lambda^2x^2 - 6\lambda x + 5 = 0\), then \(2\alpha - \beta\) is equal to"),
  opts("1", "4", "3", "6"),
  ["C"],
  p(r"\(\overrightarrow{AC} = 3\hat{i} + 6\hat{j} + (\lambda - 5)\hat{k}\)",
    r"\(\vec{v} \cdot \widehat{AC} = 1 \Rightarrow 3 + 6 + \lambda - 5 = \sqrt{9 + 36 + (\lambda - 5)^2}\)",
    img(1, 1, (185, 693, 457, 887), "parallelogram ABCD with diagonal AC"),
    r"\(\Rightarrow \lambda^2 + 8\lambda + 16 = \lambda^2 - 10\lambda + 70\)",
    r"\(\Rightarrow \lambda = \frac{54}{18} = 3\)",
    r"\(\therefore\) Quadratic : \(9x^2 - 18x + 5 = 0 \Rightarrow x = \frac{1}{3}, \frac{5}{3}\)",
    r"\(\therefore 2\alpha - \beta = \frac{10 - 1}{3} = 3\)"))

q(2, "Relations and Functions",
  p(r"Let the relation R on the set \(M = \lbrace 1, 2, 3, \ldots, 16\rbrace\) be given by \(R = \lbrace (x, y) : 4y = 5x - 3, x, y \in M\rbrace\). Then the minimum number of elements required to be added in R, in order to make the relation symmetric, is equal to"),
  opts("1", "2", "4", "3"),
  ["B"],
  p(r"\(R = \lbrace (3, 3), (7, 8), (11, 13)\rbrace\)",
    "to make it symmetric (8, 7), (13, 11) must be added."))

at(2)

q(3, "Application of Integrals",
  p(r"Let the line \(x = -1\) divide the area of the region \(\lbrace (x, y) : 1 + x^2 \le y \le 3 - x\rbrace\) in the ratio m : n, \(\gcd(m, n) = 1\). Then m + n is equal to"),
  opts("25", "28", "26", "27"),
  ["D"],
  p(img(3, 2, (185, 293, 492, 514), "region between y = 1 + x^2 and y = 3 - x from x = -2 to 1, split by x = -1"),
    r"\(\frac{m}{n} = \frac{\int_{-1}^{1}\left[(3 - x) - \left(1 + x^2\right)\right]dx}{\int_{-2}^{-1}\left[(3 - x) - \left(1 + x^2\right)\right]dx} = \frac{20}{7}\)",
    r"\(\therefore m + n = 20 + 7 = 27\)"))

q(4, "Probability",
  p(r"Two distinct numbers a and b are selected at random from 1, 2, 3, ..., 50. The probability, that their product ab is divisible by 3, is"),
  opts(r"\(\frac{561}{1225}\)", r"\(\frac{664}{1225}\)", r"\(\frac{272}{1225}\)", r"\(\frac{8}{25}\)"),
  ["B"],
  p("Req. probability = 1 &ndash; (product not divisible by 3)",
    "Multiple of 3 = 16",
    "Not multiple of 3 = 34",
    r"\(= 1 - \frac{{}^{34}C_2}{{}^{50}C_2} = \frac{664}{1225}\)"))

q(5, "Application of Derivatives",
  p(r"Let \(f(x) = x^{2025} - x^{2000}\), \(x \in [0, 1]\) and the minimum value of the function f(x) in the interval [0, 1] be \((80)^{80}(n)^{-81}\). Then n is equal to"),
  opts("&ndash;81", "&ndash;40", "&ndash;41", "&ndash;80"),
  ["A"],
  p(r"\(f(x) = x^{2025} - x^{2000}\)",
    r"\(f'(x) = 0 \Rightarrow x = \left(\frac{2000}{2025}\right)^{1/25} = \alpha\) (say)",
    r"\(\therefore f(0) = 0, f(1) = 0, f(\alpha) = \left(\frac{80}{81}\right)^{80} \cdot \frac{-1}{81} = 80^{80} \cdot (-81)^{-81}\)"))

at(3)

q(6, "Three Dimensional Geometry",
  p(r"Let \(P(\alpha, \beta, \gamma)\) be the point on the line \(\frac{x - 1}{2} = \frac{y + 1}{-3} = z\) at a distance \(4\sqrt{14}\) from the point (1, &ndash;1, 0) and nearer to the origin. Then the shortest distance, between the lines \(\frac{x - \alpha}{1} = \frac{y - \beta}{2} = \frac{z - \gamma}{3}\) and \(\frac{x + 5}{2} = \frac{y - 10}{1} = \frac{z - 3}{1}\), is equal to"),
  opts(r"\(7\sqrt{\frac{5}{4}}\)", r"\(4\sqrt{\frac{7}{5}}\)", r"\(4\sqrt{\frac{5}{7}}\)", r"\(2\sqrt{\frac{7}{4}}\)"),
  ["B"],
  p(r"Let \(P(2\lambda + 1, -3\lambda - 1, \lambda)\)",
    r"Then \(4\lambda^2 + 9\lambda^2 + \lambda^2 = 16 \cdot 14 \Rightarrow \lambda = \pm 4 \Rightarrow -4\) (nearer to origin)",
    r"\(\therefore P(-7, 11, -4)\)",
    r"\(\therefore\) Shortest distance \(= \frac{\begin{vmatrix} 2 & -1 & 7 \\ 1 & 2 & 3 \\ 2 & 1 & 1 \end{vmatrix}}{\left|\begin{vmatrix} \hat{i} & \hat{j} & \hat{k} \\ 1 & 2 & 3 \\ 2 & 1 & 1 \end{vmatrix}\right|} = \frac{28}{\sqrt{1 + 25 + 9}} = \frac{4\sqrt{7}}{\sqrt{5}}\)"))

q(7, "Probability",
  p("If a random variable x has the probability distribution",
    r"<table><tr><th>x</th><td>0</td><td>1</td><td>2</td><td>3</td><td>4</td><td>5</td><td>6</td><td>7</td></tr>"
    r"<tr><th>p(x)</th><td>0</td><td>2k</td><td>k</td><td>3k</td><td>\(2k^2\)</td><td>2k</td><td>\(k^2 + k\)</td><td>\(7k^2\)</td></tr></table>",
    r"then \(P(3 \lt x \le 6)\) is equal to"),
  opts("0.34", "0.22", "0.64", "0.33"),
  ["D"],
  p(r"\(\sum P(x_i) = 1\)",
    r"\(\Rightarrow 9k + 10k^2 = 1\)",
    r"\(\Rightarrow 10k^2 + 9k - 1 = 0 \Rightarrow k = \frac{1}{10}\)",
    r"\(P(3 \lt x \le 6) = 3k + 3k^2 = \frac{3}{10} + \frac{3}{100} = 0.33\)"))

q(8, "Complex Numbers and Quadratic Equations",
  p(r"The number of distinct real solutions of the equation \(x|x + 4| + 3|x + 2| + 10 = 0\) is"),
  opts("3", "1", "0", "2"),
  ["B"],
  p(r"<strong>Case I</strong> \(x \lt -4\)",
    r"\(x(-(x + 4)) + 3(-(x + 2)) + 10 = 0\)",
    r"\(x^2 + 7x - 4 = 0 \Rightarrow x = -\frac{7 + \sqrt{65}}{2}\) or \(-\frac{7 - \sqrt{65}}{2}\); only \(-\frac{7 + \sqrt{65}}{2}\) is less than &ndash;4",
    r"<strong>Case II</strong> \(-4 \le x \lt -2\)",
    r"\(x(x + 4) + 3(-(x + 2)) + 10 = 0\)",
    r"\(x^2 + x + 4 = 0\), \(D \lt 0\), No solution",
    r"<strong>Case III</strong> \(x \ge -2\)",
    r"\(x(x + 4) + 3(x + 2) + 10 = 0\)",
    r"\(x^2 + 7x + 16 = 0\), \(D \lt 0\), No solution",
    r"\(\Rightarrow\) No. of solution = 1."),
  note="The source lists both roots in Case I without saying which lies in x < −4; that is added.")

at(4)

q(9, "Differential Equations",
  p(r"Let \(f : [1, \infty) \to \mathbb{R}\) be a differentiable function, If \(6\int_1^x f(t)\,dt = 3xf(x) + x^3 - 4\) for all \(x \ge 1\), then the value of \(f(2) - f(3)\) is"),
  opts("&ndash;4", "&ndash;3", "4", "3"),
  ["D"],
  p(r"\(6\int_1^x f(t)\,dt = 3xf(x) + x^3 - 4\)",
    "Diff. both side",
    r"\(6f(x) = 3xf'(x) + 3f(x) + 3x^2\)",
    r"\(3f(x) = 3xf'(x) + 3x^2\)",
    r"\(x\frac{dy}{dx} - y = -x^2\)",
    r"\(\frac{x\frac{dy}{dx} - y}{x^2} = -1 \Rightarrow \frac{d}{dx}\left(\frac{y}{x}\right) = -1\)",
    r"\(\frac{y}{x} = -x + C \Rightarrow f(x) = -x^2 + Cx\)",
    r"at \(x = 1, y = 1 \Rightarrow C = 2\)",
    r"\(f(x) = -x^2 + 2x\)",
    r"\(f(2) - f(3) = 3\)"))

q(10, "Conic Sections",
  p(r"If the line \(\alpha x + 2y = 1\), where \(\alpha \in \mathbb{R}\), does not meet the hyperbola \(x^2 - 9y^2 = 9\), then a possible value of \(\alpha\) is :"),
  opts("0.6", "0.8", "0.5", "0.7"),
  ["B"],
  p(r"\(y = \frac{1 - \alpha x}{2}\)",
    "Put this in equation of hyperbola",
    r"\(\therefore x^2 - 9\left(\frac{1 - \alpha x}{2}\right)^2 = 9\)",
    r"\(\left(4 - 9\alpha^2\right)x^2 + 18\alpha x - 45 = 0\)",
    r"\(\because\) line does not intersect hyperbola \(\therefore D \lt 0\)",
    r"\(\Rightarrow \alpha^2 - \frac{5}{9} > 0\)",
    r"\(\Rightarrow \alpha \in \left(-\infty, -\frac{\sqrt{5}}{3}\right) \cup \left(\frac{\sqrt{5}}{3}, \infty\right)\)",
    r"Here \(\frac{\sqrt{5}}{3} \simeq 0.74\)"))

at(5)

q(11, "Three Dimensional Geometry",
  p(r"If the image of the point P(1, 2, a) in the line \(\frac{x - 6}{3} = \frac{y - 7}{2} = \frac{7 - z}{2}\) is Q(5, b, c), then \(a^2 + b^2 + c^2\) is equal to"),
  opts("293", "264", "298", "283"),
  ["C"],
  p(img(11, 5, (185, 793, 542, 977), "P(1, 2, a) and its image Q(5, b, c) in the line"),
    r"Point \(M \equiv \left(3, \frac{b}{2} + 1, \frac{c + a}{2}\right)\) satisfies the line",
    r"\(\frac{3 - 6}{3} = \frac{\frac{b}{2} + 1 - 7}{2} = \frac{\frac{c + a}{2} - 7}{-2}\)",
    r"\(-1 = \frac{b - 12}{4} = \frac{c + a - 14}{-4}\)",
    r"\(\Rightarrow b = 8\) ....(1) &amp; \(c + a = 18\) ....(2)",
    r"Now \(PQ \perp L\)",
    r"\(\Rightarrow \left(4\hat{i} + (b - 2)\hat{j} + (c - a)\hat{k}\right) \cdot \left(3\hat{i} + 2\hat{j} - 2\hat{k}\right) = 0\)",
    r"\(\Rightarrow 12 + 2(b - 2) - 2(c - a) = 0 \Rightarrow 6 + (b - 2) - (c - a) = 0\)",
    r"\(\Rightarrow b - c + a + 4 = 0 \Rightarrow 8 - c + a + 4 = 0\)",
    r"\(\Rightarrow c - a = 12\) ....(3)",
    r"From (2) &amp; (3): \(c = 15\) &amp; \(a = 3\)",
    r"So \(a^2 + b^2 + c^2 = 9 + 64 + 225 = 298\)"))

at(6)

q(12, "Conic Sections",
  p(r"Let the set of all values of r, for which the circles \((x + 1)^2 + (y + 4)^2 = r^2\) and \(x^2 + y^2 - 4x - 2y - 4 = 0\) intersect at two distinct points be the interval \((\alpha, \beta)\). Then \(\alpha\beta\) is equal to"),
  opts("25", "20", "21", "24"),
  ["A"],
  p(r"\((x - 2)^2 + (y - 1)^2 = 3^2\) &amp; \((x + 1)^2 + (y + 4)^2 = r^2\)",
    r"\(|r_1 - r_2| \lt c_1c_2 \lt r_1 + r_2\)",
    r"\(|r - 3| \lt \sqrt{(2 + 1)^2 + (1 + 4)^2} \lt r + 3\)",
    r"\(|r - 3| \lt \sqrt{34}\) &amp; \(r + 3 > \sqrt{34}\)",
    r"\(-\sqrt{34} \lt r - 3 \lt \sqrt{34}\) &amp; \(r > \sqrt{34} - 3\)",
    r"i.e. \(r \in \left(3 - \sqrt{34}, 3 + \sqrt{34}\right) \cap \left(\sqrt{34} - 3, \infty\right)\)",
    r"i.e. \(r \in \left(\sqrt{34} - 3, \sqrt{34} + 3\right)\)",
    r"\(\therefore \alpha\beta = \left(\sqrt{34} - 3\right)\left(\sqrt{34} + 3\right) = 34 - 9 = 25\)"))

q(13, "Matrices",
  p(r"If \(A = \begin{bmatrix} 2 & 3 \\ 3 & 5 \end{bmatrix}\), then the determinant of the matrix \(\left(A^{2025} - 3A^{2024} + A^{2023}\right)\) is"),
  opts("28", "12", "24", "16"),
  ["D"],
  p(r"\(A = \begin{bmatrix} 2 & 3 \\ 3 & 5 \end{bmatrix} \Rightarrow A^2 = \begin{bmatrix} 13 & 21 \\ 21 & 34 \end{bmatrix}\)",
    r"\(\left|A^{2025} - 3A^{2024} + A^{2023}\right| = \left|A^{2023}\left(A^2 - 3A + I\right)\right| = |A|^{2023}\left|A^2 - 3A + I\right|\)",
    r"\(= 1 \cdot \begin{vmatrix} 8 & 12 \\ 12 & 20 \end{vmatrix} = 160 - 144 = 16\)"))

q(14, "Inverse Trigonometric Functions",
  p(r"If the domain of the function \(f(x) = \sin^{-1}\left(\frac{5 - x}{3 + 2x}\right) + \frac{1}{\log_e(10 - x)}\) is \((-\infty, \alpha] \cup [\beta, \gamma) - \lbrace \delta\rbrace\), then \(6(\alpha + \beta + \gamma + \delta)\) is equal to"),
  opts("70", "66", "67", "68"),
  ["A"],
  p(r"\(-1 \le \frac{5 - x}{2x + 3} \le 1\) &amp; \(10 - x > 0, 10 - x \ne 1\)",
    r"\(\left|\frac{5 - x}{2x + 3}\right| \le 1\) &amp; \(x \lt 10\) &amp; \(x \ne 9\)",
    r"\((5 - x)^2 - (2x + 3)^2 \le 0\) &amp; \(x \lt 10\) &amp; \(x \ne 9\)",
    r"\((x + 8)(3x - 2) \ge 0\) &amp; \(x \lt 10\) &amp; \(x \ne 9\)",
    r"\(\Rightarrow (-\infty, -8] \cup \left[\frac{2}{3}, 10\right) - \lbrace 9\rbrace\)",
    r"\(\Rightarrow 6(\alpha + \beta + \gamma + \delta) = 6\left(-8 + \frac{2}{3} + 10 + 9\right) = 70\)"),
  note="Corrected source typo in the working: '4x ≠ 9' is x ≠ 9.")

at(7)

q(15, "Integrals",
  p(r"The value of \(\int_{-\frac{\pi}{2}}^{\frac{\pi}{2}}\left(\frac{1}{[x] + 4}\right)dx\), where [&bull;] denotes the greatest integer function, is"),
  opts(r"\(\frac{1}{60}(21\pi - 1)\)", r"\(\frac{1}{60}(\pi - 7)\)", r"\(\frac{7}{60}(3\pi - 1)\)", r"\(\frac{7}{60}(\pi - 3)\)"),
  ["C"],
  p(r"\(I = \int_{-\pi/2}^{\pi/2}\frac{1}{[x] + 4}dx\)",
    r"\(I = \int_{-\pi/2}^{-1}\frac{dx}{2} + \int_{-1}^{0}\frac{dx}{3} + \int_0^1\frac{dx}{4} + \int_1^{\pi/2}\frac{dx}{5}\)",
    r"\(= \frac{1}{2}\left(-1 + \frac{\pi}{2}\right) + \frac{1}{3}(1) + \frac{1}{4}(1) + \left(\frac{\pi}{2} - 1\right)\frac{1}{5}\)",
    r"\(= \frac{7\pi}{20} - \frac{7}{60} = \frac{7}{60}(3\pi - 1)\)"))

q(16, "Binomial Theorem",
  p(r"The coefficient of \(x^{48}\) in \((1 + x) + 2(1 + x)^2 + 3(1 + x)^3 + \ldots + 100(1 + x)^{100}\) is equal to :"),
  opts(r"\(100 \cdot {}^{100}C_{49} - {}^{100}C_{50}\)", r"\({}^{100}C_{50} + {}^{101}C_{49}\)",
       r"\(100 \cdot {}^{100}C_{49} - {}^{100}C_{48}\)", r"\(100 \cdot {}^{101}C_{49} - {}^{101}C_{50}\)"),
  ["D"],
  p(r"Let \(1 + x = r\)",
    r"\(\therefore S = 1 \cdot r + 2 \cdot r^2 + 3 \cdot r^3 + \ldots + 100r^{100}\) ....(1)",
    r"\(rS = 1 \cdot r^2 + 2 \cdot r^3 + \ldots + 99r^{100} + 100r^{101}\) ....(2)",
    "(1) &ndash; (2) gives",
    r"\(S = -\frac{(1 + x)^{101}}{x^2} + \frac{(x + 1)}{x^2} + \frac{100(1 + x)^{101}}{x}\)",
    r"\(\therefore\) coefficient \(x^{48}\) in S \(= -\) coefficient of \(x^{48}\) in \(\frac{(1 + x)^{101}}{x^2}\) + 100 . Coefficient of \(x^{48}\) in \(\frac{(1 + x)^{101}}{x}\)",
    r"\(= 100\,{}^{101}C_{49} - {}^{101}C_{50}\)"))

at(8)

q(17, "Conic Sections",
  p(r"If the chord joining the points \(P_1(x_1, y_1)\) and \(P_2(x_2, y_2)\) on the parabola \(y^2 = 12x\) subtends a right angle at the vertex of the parabola, then \(x_1x_2 - y_1y_2\) is equal to"),
  opts("288", "280", "284", "292"),
  ["A"],
  p(r"\((x_1, y_1) = \left(3t_1^2, 6t_1\right)\) &amp; \((x_2, y_2) = \left(3t_2^2, 6t_2\right)\)",
    r"\(t_1t_2 = -4\)",
    r"\(x_1x_2 = 9(t_1t_2)^2\), \(y_1y_2 = 36t_1t_2\)",
    r"\(x_1x_2 - y_1y_2 = 9(16) - 36(-4) = 144 + 144 = 288\)"))

q(18, "Inverse Trigonometric Functions",
  p(r"The number of solutions of \(\tan^{-1}4x + \tan^{-1}6x = \frac{\pi}{6}\), where \(-\frac{1}{2\sqrt{6}} \lt x \lt \frac{1}{2\sqrt{6}}\) is equal to"),
  opts("3", "0", "1", "2"),
  ["C"],
  p(r"\(\tan^{-1}4x + \tan^{-1}6x = \frac{\pi}{6}\)",
    r"\(\Rightarrow \tan^{-1}\left(\frac{4x + 6x}{1 - 24x^2}\right) = \frac{\pi}{6}\)",
    r"\(\Rightarrow \frac{10x}{1 - 24x^2} = \frac{1}{\sqrt{3}}\)",
    r"\(\Rightarrow 24x^2 + 10\sqrt{3}x - 1 = 0\)",
    r"\(x = \frac{-10\sqrt{3} \pm \sqrt{300 + 96}}{48}\)",
    r"\(x = \frac{\sqrt{396} - 10\sqrt{3}}{48}\)",
    r"Only 1 solution in \(\left(-\frac{1}{2\sqrt{6}}, \frac{1}{2\sqrt{6}}\right)\)"))

q(19, "Differential Equations",
  p(r"Let the solution curve of the differential equation \(x\,dy - y\,dx = \sqrt{x^2 + y^2}\,dx\), \(x > 0\), \(y(1) = 0\), be \(y = y(x)\). Then y(3) is equal to"),
  opts("4", "6", "1", "2"),
  ["A"],
  p(r"\(\frac{x\,dy - y\,dx}{x^2} = \frac{\sqrt{x^2 + y^2}}{x^2}dx\)",
    r"\(d\left(\frac{y}{x}\right) = \sqrt{1 + \frac{y^2}{x^2}} \cdot \frac{1}{x}dx\)",
    r"\(\int\frac{d\left(\frac{y}{x}\right)}{\sqrt{1 + \left(\frac{y}{x}\right)^2}} = \int\frac{1}{x}dx\)",
    r"\(\Rightarrow \ln\left(\frac{y}{x} + \sqrt{1 + \frac{y^2}{x^2}}\right) = \ln x + \ln k = \ln kx\)",
    r"\(\Rightarrow y + \sqrt{x^2 + y^2} = kx^2\)",
    r"\(0 + 1 = k\)",
    r"\(\Rightarrow y + \sqrt{x^2 + y^2} = x^2\)",
    r"\(y + \sqrt{9 + y^2} = 9 \Rightarrow y = 4\)"))

at(9)

q(20, "Sequences and Series",
  p("If the sum of the first four terms of an A.P. is 6 and the sum of its first six terms is 4, then the sum of its first twelve terms is"),
  opts("&ndash;20", "&ndash;24", "&ndash;26", "&ndash;22"),
  ["D"],
  p(r"Sum of first 4 term \(S_4 = 6\): \(\frac{4}{2}(2a + 3d) = 6 \Rightarrow 2a + 3d = 3\) ....(1)",
    r"Sum of first 6 terms \(S_6 = 4\): \(\frac{6}{2}(2a + 5d) = 4 \Rightarrow 2a + 5d = \frac{4}{3}\) ....(2)",
    r"eq.(2) &ndash; eq.(1): \((2a + 5d) - (2a + 3d) = \frac{4}{3} - 3 \Rightarrow d = -\frac{5}{6}\)",
    r"\(\therefore 2a + 3\left(-\frac{5}{6}\right) = 3 \Rightarrow a = \frac{11}{4}\)",
    r"\(S_{12} = \frac{12}{2}\left\lbrace 2 \times \frac{11}{4} + (12 - 1)\left(-\frac{5}{6}\right)\right\rbrace = 6\left(-\frac{22}{6}\right) = -22\)"))

q(21, "Complex Numbers and Quadratic Equations",
  p(r"Let \(\alpha = \frac{-1 + i\sqrt{3}}{2}\) and \(\beta = \frac{-1 - i\sqrt{3}}{2}\), \(i = \sqrt{-1}\). If \((7 - 7\alpha + 9\beta)^{20} + (9 + 7\alpha - 7\beta)^{20} + (-7 + 9\alpha + 7\beta)^{20} + (14 + 7\alpha + 7\beta)^{20} = m^{10}\), then m is ______."),
  [], {"value": 49, "tolerance": 0},
  p(r"\((7 - 7\omega + 9\omega^2)^{20} + (9 + 7\omega - 7\omega^2)^{20} + (-7 + 9\omega + 7\omega^2)^{20} + (14 + 7\omega + 7\omega^2)^{20} = m^{10}\)",
    r"\(\Rightarrow \frac{(7\omega - 7\omega^2 + 9\omega^3)^{20}}{\omega^{20}} + (9 + 7\omega - 7\omega^2)^{20} + \frac{(-7\omega^2 + 9\omega^3 + 7\omega^4)^{20}}{\omega^{40}} + \left(14 + 7(\omega + \omega^2)\right)^{20} = m^{10}\)",
    r"\(\Rightarrow (9 + 7\omega - 7\omega^2)^{20} \cdot \omega + (9 + 7\omega - 7\omega^2)^{20} + (9 + 7\omega - 7\omega^2)^{20} \cdot \omega^2 + (14 - 7)^{20} = m^{10}\)",
    r"\(\Rightarrow 0 + 7^{20} = m^{10}\)",
    r"\(\Rightarrow \left(7^2\right)^{10} = m^{10}\)",
    r"Hence, m = 49"))

at(10)

q(22, "Determinants",
  p(r"Let A be a 3 &times; 3 matrix such that \(A + A^T = O\). If \(A\begin{bmatrix} 1 \\ -1 \\ 0 \end{bmatrix} = \begin{bmatrix} 3 \\ 3 \\ 2 \end{bmatrix}\), \(A^2\begin{bmatrix} 1 \\ -1 \\ 0 \end{bmatrix} = \begin{bmatrix} -3 \\ 19 \\ -24 \end{bmatrix}\) and \(\det(\operatorname{adj}(2\operatorname{adj}(A + I))) = (2)^\alpha \cdot (3)^\beta \cdot (11)^\gamma\), \(\alpha, \beta, \gamma\) are non-negative integers, then \(\alpha + \beta + \gamma\) is equal to ______"),
  [], {"value": 18, "tolerance": 0},
  p(r"\(A\begin{bmatrix} 1 \\ -1 \\ 0 \end{bmatrix} = \begin{bmatrix} 3 \\ 3 \\ 2 \end{bmatrix}\) and \(A^2\begin{bmatrix} 1 \\ -1 \\ 0 \end{bmatrix} = A\begin{bmatrix} 3 \\ 3 \\ 2 \end{bmatrix} = \begin{bmatrix} -3 \\ 19 \\ -24 \end{bmatrix}\)",
    r"\(\det(\operatorname{adj}(2\operatorname{adj}(A + I))) = |2\operatorname{adj}(A + I)|^2 = 64|\operatorname{adj}(A + I)|^2 = 64|A + I|^4\)",
    r"Let \(A = \begin{bmatrix} 0 & a & b \\ -a & 0 & c \\ -b & -c & 0 \end{bmatrix}\) (A is Skew symmetric matrix) \(\Rightarrow -a = 3\), \(-b + c = 2\), \(3a + 2b = -3\)",
    r"\(\Rightarrow a = -3, b = 3, c = 5\)",
    r"\(\therefore |A + I| = \begin{vmatrix} 1 & -3 & 3 \\ 3 & 1 & 5 \\ -3 & -5 & 1 \end{vmatrix} = 44\)",
    r"\(64 \times 44^4 = 2^6 \times 2^8 \times 11^4 = 2^{14} \cdot 3^0 \cdot 11^4 \Rightarrow \alpha + \beta + \gamma = 14 + 0 + 4 = 18\)"),
  note="Corrected source typo: the question prints 'If A A[1, −1, 0]' with A twice. The source solution stops at |A + I| = 44; the last line is added.")

q(23, "Integrals",
  p(r"If \(\int(\sin x)^{-\frac{11}{2}}(\cos x)^{-\frac{5}{2}}dx = -\frac{p_1}{q_1}(\cot x)^{\frac{9}{2}} - \frac{p_2}{q_2}(\cot x)^{\frac{5}{2}} - \frac{p_3}{q_3}(\cot x)^{\frac{1}{2}} + \frac{p_4}{q_4}(\cot x)^{-\frac{3}{2}} + C\), where \(p_i\) and \(q_i\) are positive integers with \(\gcd(p_i, q_i) = 1\) for i = 1, 2, 3, 4 and C is the constant of integration, then \(\frac{15p_1p_2p_3p_4}{q_1q_2q_3q_4}\) is equal to ______."),
  [], {"value": 16, "tolerance": 0},
  p(r"\(\int(\tan x)^{-11/2} \cdot \sec^8 x\,dx = \int(\tan x)^{-11/2}\left(1 + \tan^2 x\right)^3\sec^2 x\,dx\)",
    r"Put \(\tan x = t\), \(\sec^2 x\,dx = dt\)",
    r"\(\Rightarrow \int t^{-11/2}\left(1 + t^2\right)^3dt = \int t^{-11/2}\left(1 + t^6 + 3t^2 + 3t^4\right)dt = \int\left(t^{-11/2} + t^{1/2} + 3t^{-7/2} + 3t^{-3/2}\right)dt\)",
    r"\(= -\frac{2}{9}(\cot x)^{9/2} - \frac{6}{5}(\cot x)^{5/2} - 6(\cot x)^{1/2} + \frac{2}{3}(\cot x)^{-3/2} + C\)",
    r"\(\Rightarrow p_1 = 2, p_2 = 6, p_3 = 6, p_4 = 2\) &amp; \(q_1 = 9, q_2 = 5, q_3 = 1, q_4 = 3\)",
    r"\(\frac{15p_1p_2p_3p_4}{q_1q_2q_3q_4} = \frac{15 \cdot 2 \cdot 6 \cdot 6 \cdot 2}{9 \cdot 5 \cdot 1 \cdot 3} = 16\)"))

at(11)

q(24, "Trigonometric Functions",
  p(r"If \(\frac{\cos^2 48^\circ - \sin^2 12^\circ}{\sin^2 24^\circ - \sin^2 6^\circ} = \frac{\alpha + \beta\sqrt{5}}{2}\), where \(\alpha, \beta \in \mathbb{N}\), then \(\alpha + \beta\) is equal to ______."),
  [], {"value": 4, "tolerance": 0},
  p(r"Use \(\sin(A + B)\sin(A - B) = \sin^2 A - \sin^2 B\)",
    r"\(\cos(A + B)\cos(A - B) = \cos^2 A - \sin^2 B\)",
    r"\(\frac{\cos 60^\circ\cos 36^\circ}{\sin 30^\circ\sin 18^\circ} = \frac{\sqrt{5} + 1}{\sqrt{5} - 1} \times \frac{\sqrt{5} + 1}{\sqrt{5} + 1} = \frac{(\sqrt{5} + 1)^2}{4} = \frac{3 + \sqrt{5}}{2}\)",
    r"\(\alpha = 3; \beta = 1\)",
    r"So, \((\alpha + \beta) = 4\)"),
  note="Corrected source typo: the first identity is printed as sin(A + B)sin(A + B).")

q(25, "Permutations and Combinations",
  p(r"Let ABC be a triangle. Consider four points \(p_1, p_2, p_3, p_4\) on the side AB, five points \(p_5, p_6, p_7, p_8, p_9\) on the side BC and four points \(p_{10}, p_{11}, p_{12}, p_{13}\) on the side AC. None of these points is a vertex of the triangle ABC. Then the total number of pentagons, that can be formed by taking all the vertices from the points \(p_1, p_2, \ldots, p_{13}\), is ______."),
  [], {"value": 660, "tolerance": 0},
  p(r"<strong>Case 1 :</strong> 2 from AB, 2 from BC, 1 from AC: \(\binom{4}{2} \cdot \binom{5}{2} \cdot \binom{4}{1} = 6 \cdot 10 \cdot 4 = 240\)",
    r"<strong>Case 2 :</strong> 2 from AB, 1 from BC, 2 from AC: \(\binom{4}{2} \cdot \binom{5}{1} \cdot \binom{4}{2} = 6 \cdot 5 \cdot 6 = 180\)",
    r"<strong>Case 3 :</strong> 1 from AB, 2 from BC, 2 from AC: \(\binom{4}{1} \cdot \binom{5}{2} \cdot \binom{4}{2} = 4 \cdot 10 \cdot 6 = 240\)",
    "Total = 240 + 180 + 240 = 660"),
  note="The source solution lists the three cases without adding them; the total line is added.")


paper.save()
