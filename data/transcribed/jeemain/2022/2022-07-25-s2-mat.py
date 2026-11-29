"""25 Jul 2022 Shift 2, Maths (Q1-Q30), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2022-07-25-s2-mat")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(1, "Complex Numbers and Quadratic Equations",
  p(r"For \(z \in \mathbb{C}\) if the minimum value of \(\left(\left|z - 3\sqrt{2}\right| + \left|z - p\sqrt{2}i\right|\right)\) is \(5\sqrt{2}\), then a value of \(p\) is"),
  opts("3", r"\(\frac{7}{2}\)", "4", r"\(\frac{9}{2}\)"),
  ["C"], None)

q(2, "Determinants",
  p(r"The number of real values of \(\lambda\), such that the system of linear equations",
    r"\(2x - 3y + 5z = 9\)",
    r"\(x + 3y - z = -18\)",
    r"\(3x - y + (\lambda^2 - |\lambda|)z = 16\)",
    "has no solutions, is"),
  opts("0", "1", "2", "4"),
  ["C"], None)

q(3, "Permutations and Combinations",
  p(r"The number of bijective functions \(f : \{1, 3, 5, 7, \ldots, 99\} \to \{2, 4, 6, 8, \ldots, 100\}\), such that \(f(3) \ge f(9) \ge f(15) \ge f(21) \ge \ldots \ge f(99)\), is"),
  opts(r"\({}^{50}P_{17}\)", r"\({}^{50}P_{33}\)", r"\(33! \times 17!\)", r"\(\frac{50!}{2}\)"),
  ["B"],
  p(r"Let number of terms in sequence",
    r"\(\Rightarrow 3, 9, 15, \ldots, 99\) be \(n\)",
    r"\(\Rightarrow 99 = 3 + (n - 1)6 \Rightarrow n = 17\)",
    r"number of bijective functions \(= {}^{50}C_{17} \cdot 33!\)",
    r"\(= {}^{50}C_{33} \cdot 33! = {}^{50}P_{33}\)"))

at(3)

q(4, "Binomial Theorem",
  p(r"The remainder when \((11)^{1011} + (1011)^{11}\) is divided by 9 is"),
  opts("1", "4", "6", "8"),
  ["D"], None)

q(5, "Sequences and Series",
  p(r"The sum \(\sum_{n=1}^{21} \frac{3}{(4n - 1)(4n + 3)}\) is equal to"),
  opts(r"\(\frac{7}{87}\)", r"\(\frac{7}{29}\)", r"\(\frac{14}{87}\)", r"\(\frac{21}{29}\)"),
  ["B"],
  p(r"\(\frac{3}{4}\sum_{n=1}^{21}\left(\frac{1}{4n - 1} - \frac{1}{4n + 3}\right)\)",
    r"\(= \frac{3}{4}\left[\left(\frac{1}{3} - \frac{1}{7}\right) + \left(\frac{1}{7} - \frac{1}{11}\right) + \left(\frac{1}{11} - \frac{1}{15}\right) + \ldots\ldots + \left(\frac{1}{83} - \frac{1}{87}\right)\right]\)",
    r"\(= \frac{3}{4}\left[\frac{1}{3} - \frac{1}{87}\right] = \frac{3}{4}\left(\frac{84}{3 \times 87}\right) = \frac{7}{29}\)"))

q(6, "Limits and Derivatives",
  p(r"\(\lim_{x \to \frac{\pi}{4}} \frac{8\sqrt{2} - (\cos x + \sin x)^7}{\sqrt{2} - \sqrt{2}\sin 2x}\) is equal to"),
  opts("14", "7", r"\(14\sqrt{2}\)", r"\(7\sqrt{2}\)"),
  ["A"],
  p(r"\(\lim_{x \to \frac{\pi}{4}} \frac{8\sqrt{2} - (\sqrt{2})^7\left(\cos\left(x - \frac{\pi}{4}\right)\right)^7}{\sqrt{2}(1 - \sin 2x)}\)",
    r"\(x = \frac{\pi}{4} + h\)",
    r"\(\lim_{h \to 0} \frac{8\sqrt{2}(1 - \cos^7 h)}{\sqrt{2}(1 - \cos 2h)}\)",
    "L-Hospital",
    r"\(\lim_{h \to 0} 8\left(\frac{-7\cos^6 h(-\sin h)}{\sin 2h \cdot 2}\right)\)",
    r"\(\lim_{h \to 0} \frac{8 \times 7\sin h\cos^6 h}{4\sin h\cos h}\)",
    r"\(= \lim_{h \to 0} \frac{8 \times 7}{4}\cos^5 h = 14\)"))

at(4)

q(7, "Integrals",
  p(r"\(\lim_{n \to \infty} \frac{1}{2^n}\left(\frac{1}{\sqrt{1 - \frac{1}{2^n}}} + \frac{1}{\sqrt{1 - \frac{2}{2^n}}} + \frac{1}{\sqrt{1 - \frac{3}{2^n}}} + \ldots + \frac{1}{\sqrt{1 - \frac{2^n - 1}{2^n}}}\right)\) is equal to"),
  opts(r"\(\frac{1}{2}\)", "1", "2", "-2"),
  ["C"], None)

q(8, "Probability",
  p(r"If \(A\) and \(B\) are two events such that \(P(A) = \frac{1}{3}\), \(P(B) = \frac{1}{5}\) and \(P(A \cup B) = \frac{1}{2}\), then \(P(A \mid B') + P(B \mid A')\) is equal to"),
  opts(r"\(\frac{3}{4}\)", r"\(\frac{5}{8}\)", r"\(\frac{5}{4}\)", r"\(\frac{7}{8}\)"),
  ["B"],
  p(r"\(P(A \cup B) = P(A) + P(B) - P(A \cap B)\)",
    r"\(\Rightarrow \frac{1}{2} = \frac{1}{3} + \frac{1}{5} - P(A \cap B)\)",
    r"\(\Rightarrow P(A \cap B) = \frac{8}{15} - \frac{1}{2} = \frac{1}{30}\)",
    r"\(P\left(\frac{A}{B'}\right) = \frac{P(A \cap B')}{P(B')} = \frac{P(A) - P(A \cap B)}{1 - P(B)}\)",
    r"\(= \frac{\frac{1}{3} - \frac{1}{30}}{1 - \frac{1}{5}} = \frac{\frac{9}{30}}{\frac{4}{5}} = \frac{3}{8}\)",
    r"\(P\left(\frac{B}{A'}\right) = \frac{P(B \cap A')}{P(A')} = \frac{P(B) - P(A \cap B)}{1 - P(A)} = \frac{\frac{1}{5} - \frac{1}{30}}{1 - \frac{1}{3}} = \frac{\frac{5}{30}}{\frac{2}{3}} = \frac{1}{4}\)",
    r"\(P\left(\frac{A}{B'}\right) + P\left(\frac{B}{A'}\right) = \frac{3}{8} + \frac{1}{4} = \frac{5}{8}\)"))

at(5)

q(9, "Integrals",
  p(r"Let \([t]\) denote the greatest integer less than or equal to \(t\). Then the value of the integral \(\int_{-3}^{101}\left([\sin(\pi x)] + e^{[\cos(2\pi x)]}\right)dx\) is equal to"),
  opts(r"\(\frac{52(1 - e)}{e}\)", r"\(\frac{52}{e}\)", r"\(\frac{52(2 + e)}{e}\)", r"\(\frac{104}{e}\)"),
  ["B"], None)

q(10, "Straight Lines",
  p(r"Let the point \(P(\alpha, \beta)\) be at a unit distance from each of the two lines \(L_1 : 3x - 4y + 12 = 0\), and \(L_2 : 8x + 6y + 11 = 0\). If \(P\) lies below \(L_1\) and above \(L_2\), then \(100(\alpha + \beta)\) is equal to"),
  opts("-14", "42", "-22", "14"),
  ["D"], None)

q(11, "Differential Equations",
  p(r"Let a smooth curve \(y = f(x)\) be such that the slope of the tangent at any point \((x, y)\) on it is directly proportional to \(\left(\frac{-y}{x}\right)\). If the curve passes through the points \((1, 2)\) and \((8, 1)\), then \(\left|y\left(\frac{1}{8}\right)\right|\) is equal to"),
  opts(r"\(2\log_e 2\)", "4", "1", r"\(4\log_e 2\)"),
  ["B"],
  p(r"\(\frac{dy}{dx} \propto \frac{-y}{x} \Rightarrow \frac{dy}{dx} = \frac{-ky}{x}\)",
    r"\(\frac{1}{y}dy = -\frac{k}{x}dx\)",
    "Integration",
    r"\(\Rightarrow \ell n y = -k\ell n x + \ell n c\) ...(1)",
    r"\(x^k \cdot y = c\)",
    r"It passes through \((1, 2)\) and \((8, 1)\) so curve is \(y = \frac{2}{x^{1/3}}\)",
    r"\(\Rightarrow f\left(\frac{1}{8}\right) = 4\)"))

at(6)

q(12, "Conic Sections",
  p(r"If the ellipse \(\frac{x^2}{a^2} + \frac{y^2}{b^2} = 1\) meets the line \(\frac{x}{7} + \frac{y}{2\sqrt{6}} = 1\) on the \(x\)-axis and the line \(\frac{x}{7} - \frac{y}{2\sqrt{6}} = 1\) on the \(y\)-axis, then the eccentricity of the ellipse is"),
  opts(r"\(\frac{5}{7}\)", r"\(\frac{2\sqrt{6}}{7}\)", r"\(\frac{3}{7}\)", r"\(\frac{2\sqrt{5}}{7}\)"),
  ["A"], None)

q(13, "Conic Sections",
  p(r"The tangents at the points \(A(1, 3)\) and \(B(1, -1)\) on the parabola \(y^2 - 2x - 2y = 1\) meet at the point \(P\). Then the area (in unit\(^2\)) of the triangle \(PAB\) is:"),
  opts("4", "6", "7", "8"),
  ["D"],
  p(r"Let \(P\) be \((\alpha, \beta)\)",
    r"Chord of contact \(AB \to T = 0\)",
    r"\(\Rightarrow \beta y - (x + \alpha) - (y + \beta) = 1\)",
    r"\(\Rightarrow x + y(1 - \beta) + \alpha + \beta + 1 = 0\) ...(1)",
    r"Equation of \(AB \to x = 1\) ...(2)",
    r"Comparing (1) and (2) \(\to \beta = 1\) and \(\alpha + \beta + 1 = -1 \Rightarrow \alpha = -3\)",
    r"\(\Rightarrow P(-3, 1)\)",
    r"\(\Delta PAB = \frac{1}{2}\begin{vmatrix} 1 & -1 & 1 \\ 1 & 3 & 1 \\ -3 & 1 & 1 \end{vmatrix} = \frac{1}{2}(2 + 4 + 10) = 8\)"))

at(7)

q(14, "Conic Sections",
  p(r"Let the foci of the ellipse \(\frac{x^2}{16} + \frac{y^2}{7} = 1\) and the hyperbola \(\frac{x^2}{144} - \frac{y^2}{\alpha} = \frac{1}{25}\) coincide. Then the length of the latus rectum of the hyperbola is :"),
  opts(r"\(\frac{32}{9}\)", r"\(\frac{18}{5}\)", r"\(\frac{27}{4}\)", r"\(\frac{27}{10}\)"),
  ["D"],
  p(r"\(a_1 = 4,\ b_1 = \sqrt{7},\ e_1 = \sqrt{1 - \frac{b_1^2}{a_1^2}} = \sqrt{1 - \frac{7}{16}} = \frac{3}{4}\)",
    r"Hyperbola \(\to \frac{x^2}{\left(\frac{144}{25}\right)} - \frac{y^2}{\left(\frac{\alpha}{25}\right)} = 1\)",
    r"\(a_2^2 = \frac{144}{25},\ b_2^2 = \frac{\alpha}{25}\)",
    r"\(a_1 e_1 = a_2 e_2\)",
    r"\(\Rightarrow 4 \cdot \frac{3}{4} = \frac{12}{5}e_2 \Rightarrow e_2 = \frac{5}{4}\)",
    r"\(\sqrt{1 + \frac{b_2^2}{a_2^2}} = \frac{5}{4}\)",
    r"\(1 + \frac{\alpha}{144} = \frac{25}{16}\)",
    r"\(\alpha = 81\)",
    r"L.R. \(= \frac{2b_2^2}{a_2} = \frac{27}{10}\)"))

at(8)

q(15, "Three Dimensional Geometry",
  p(r"A plane \(E\) is perpendicular to the two planes \(2x - 2y + z = 0\) and \(x - y + 2z = 4\), and passes through the point \(P(1, -1, 1)\). If the distance of the plane \(E\) from the point \(Q(a, a, 2)\) is \(3\sqrt{2}\), then \((PQ)^2\) is equal to"),
  opts("9", "12", "21", "33"),
  ["C"], None)

q(16, "Three Dimensional Geometry",
  p(r"The shortest distance between the lines \(\frac{x + 7}{-6} = \frac{y - 6}{7} = z\) and \(\frac{7 - x}{2} = y - 2 = z - 6\) is"),
  opts(r"\(2\sqrt{29}\)", "1", r"\(\sqrt{\frac{37}{29}}\)", r"\(\frac{\sqrt{29}}{2}\)"),
  ["A"],
  p(r"\(A(-7, 6, 0),\ C(7, 2, 6),\ \vec{b} = -6\hat{i} + 7\hat{j} + \hat{k},\ \vec{d} = -2\hat{i} + \hat{j} + \hat{k}\)",
    r"\(\overrightarrow{AC} = 14\hat{i} - 4\hat{j} + 6\hat{k}\)",
    r"Shortest distance \(= \frac{[\overrightarrow{AC}\ \vec{b}\ \vec{d}]}{|\vec{b} \times \vec{d}|}\)",
    r"\(\vec{b} \times \vec{d} = \begin{vmatrix} \hat{i} & \hat{j} & \hat{k} \\ -6 & 7 & 1 \\ -2 & 1 & 1 \end{vmatrix} = 6\hat{i} + 4\hat{j} + 8\hat{k}\)",
    r"Shortest distance \(= \frac{84 - 16 + 48}{\sqrt{116}} = 2\sqrt{29}\)"))

q(17, "Vector Algebra",
  p(r"Let \(\vec{a} = \hat{i} - \hat{j} + 2\hat{k}\) and let \(\vec{b}\) be a vector such that \(\vec{a} \times \vec{b} = 2\hat{i} - \hat{k}\) and \(\vec{a} \cdot \vec{b} = 3\). Then the projection of \(\vec{b}\) on the vector \(\vec{a} - \vec{b}\) is :"),
  opts(r"\(\frac{2}{\sqrt{21}}\)", r"\(2\sqrt{\frac{3}{7}}\)", r"\(\frac{2}{3}\sqrt{\frac{7}{3}}\)", r"\(\frac{2}{3}\)"),
  ["A"],
  p(r"\(|\vec{a} \times \vec{b}|^2 + |\vec{a} \cdot \vec{b}|^2 = |\vec{a}|^2 \cdot |\vec{b}|^2\)",
    r"\(\Rightarrow 5 + 9 = 6|\vec{b}|^2\)",
    r"\(\Rightarrow |\vec{b}|^2 = \frac{7}{3}\)",
    r"\(|\vec{a} - \vec{b}| = \sqrt{|\vec{a}|^2 + |\vec{b}|^2 - 2\vec{a} \cdot \vec{b}} = \sqrt{6 + \frac{7}{3} - 2(3)} = \sqrt{\frac{7}{3}}\)",
    r"Projection of \(\vec{b}\) on \(\vec{a} - \vec{b} = \frac{\vec{b} \cdot (\vec{a} - \vec{b})}{|\vec{a} - \vec{b}|}\)",
    r"\(\frac{\vec{b} \cdot \vec{a} - |\vec{b}|^2}{|\vec{a} - \vec{b}|} = \frac{3 - \frac{7}{3}}{\sqrt{\frac{7}{3}}} = \frac{\frac{2}{3}}{\sqrt{\frac{7}{3}}} = \frac{2}{\sqrt{21}}\)"))

at(9)

q(18, "Statistics",
  p(r"If the mean deviation about median for the numbers 3, 5, 7, 2k, 12, 16, 21, 24, arranged in the ascending order, is 6 then the median is"),
  opts("11.5", "10.5", "12", "11"),
  ["D"],
  p(r"Median \(= \frac{2k + 12}{2} = k + 6\)",
    r"M.D. \(= \frac{\sum |x_i - M|}{n} = 6\)",
    r"\(= \frac{(k + 3) + (k + 1) + (k - 1) + (6 - k) + (6 - k) + (10 - k) + (15 - k) + (18 - k)}{8}\)",
    r"\(\Rightarrow \frac{58 - 2k}{8} = 6\)",
    r"\(\Rightarrow k = 5\)",
    r"Median \(= 5 + 6 = 11\)"))

at(10)

q(19, "Trigonometric Functions",
  p(r"\(2\sin\left(\frac{\pi}{22}\right)\sin\left(\frac{3\pi}{22}\right)\sin\left(\frac{5\pi}{22}\right)\sin\left(\frac{7\pi}{22}\right)\sin\left(\frac{9\pi}{22}\right)\) is equal to :"),
  opts(r"\(\frac{3}{36}\)", r"\(\frac{1}{16}\)", r"\(\frac{1}{32}\)", r"\(\frac{9}{32}\)"),
  ["B"],
  p(r"\(2\sin\frac{\pi}{22}\sin\frac{3\pi}{22}\sin\frac{5\pi}{22}\sin\frac{7\pi}{22}\sin\frac{9\pi}{22}\)",
    r"\(2\sin\left(\frac{11\pi - 10\pi}{22}\right)\sin\left(\frac{11\pi - 8\pi}{22}\right)\sin\left(\frac{11\pi - 6\pi}{22}\right)\sin\left(\frac{11\pi - 4\pi}{22}\right)\sin\left(\frac{11\pi - 2\pi}{22}\right)\)",
    r"\(2\cos\frac{\pi}{11}\cos\frac{2\pi}{11}\cos\frac{3\pi}{11}\cos\frac{4\pi}{11}\cos\frac{5\pi}{11}\)",
    r"\(2\cos\frac{\pi}{11}\cos\frac{2\pi}{11}\cos\frac{4\pi}{11}\cos\frac{8\pi}{11}\cos\frac{16\pi}{11} = 2\frac{\sin\frac{32\pi}{11}}{2^5\sin\frac{\pi}{11}} = \frac{1}{16}\)"))

q(20, "Sets",
  p(r"The negation of the statement “Ramu is intelligent and honest if and only if Ramu is not rich” can be expressed as :"),
  opts(r"\(((P \wedge (\sim R)) \wedge Q) \wedge ((\sim Q) \wedge ((\sim P) \vee R))\)",
       r"\(((P \wedge R) \wedge Q) \vee ((\sim Q) \wedge ((\sim P) \vee (\sim R)))\)",
       r"\(((P \wedge R) \wedge Q) \wedge ((\sim Q) \wedge ((\sim P) \vee (\sim R)))\)",
       r"\(((P \wedge (\sim R)) \wedge Q) \vee ((\sim Q) \wedge ((\sim P) \vee R))\)"),
  ["D"], None,
  note="The taxonomy has no Mathematical Reasoning chapter, so this question is filed under Sets.")

q(21, "Sets",
  p(r"Let \(A = \{1, 2, 3, 4, 5, 6, 7\}\). Define \(B = \{T \subseteq A : \text{either } 1 \notin T \text{ or } 2 \in T\}\) and \(C = \{T \subseteq A : T \text{ the sum of all the elements of } T \text{ is a prime number}\}\). Then the number of elements in the set \(B \cup C\) is"),
  [], {"value": 107, "tolerance": 0}, None)

at(11)

q(22, "Relations and Functions",
  p(r"Let \(f(x)\) be a quadratic polynomial with leading coefficient 1 such that \(f(0) = p,\ p \ne 0\), and \(f(1) = \frac{1}{3}\). If the equations \(f(x) = 0\) and \(f \circ f \circ f \circ f(x) = 0\) have a common real root, then \(f(-3)\) is equal to"),
  [], {"value": 25, "tolerance": 0}, None)

q(23, "Matrices",
  p(r"Let \(A = \begin{bmatrix} 1 & a & a \\ 0 & 1 & b \\ 0 & 0 & 1 \end{bmatrix}\), \(a, b \in \mathbb{R}\). If for some \(n \in \mathbb{N}\), \(A^n = \begin{bmatrix} 1 & 48 & 2160 \\ 0 & 1 & 96 \\ 0 & 0 & 1 \end{bmatrix}\) then \(n + a + b\) is equal to"),
  [], {"value": 24, "tolerance": 0},
  p(r"\(A = \begin{bmatrix} 1 & a & a \\ 0 & 1 & b \\ 0 & 0 & 1 \end{bmatrix} \Rightarrow A^2 = \begin{bmatrix} 1 & 2a & 2a + ab \\ 0 & 1 & 2b \\ 0 & 0 & 1 \end{bmatrix}\)",
    r"\(\Rightarrow A^3 = \begin{bmatrix} 1 & 3a & 3a + 3ab \\ 0 & 1 & 3b \\ 0 & 0 & 1 \end{bmatrix} \Rightarrow A^4 = \begin{bmatrix} 1 & 4a & 4a + 6ab \\ 0 & 1 & 4b \\ 0 & 0 & 1 \end{bmatrix}\)",
    r"\(A^n = \begin{bmatrix} 1 & na & na + \frac{n^2 - n}{2}ab \\ 0 & 1 & nb \\ 0 & 0 & 1 \end{bmatrix} = \begin{bmatrix} 1 & 48 & 2160 \\ 0 & 1 & 96 \\ 0 & 0 & 1 \end{bmatrix}\)",
    r"\(\Rightarrow na = 48 \Rightarrow nb = 96\) and \(na + \left(\frac{n^2 - n}{2}\right)ab = 2160\)",
    r"\(a = 4,\ b = 8,\ n = 12\)",
    r"\(a + b + n = 24\)"))

q(24, "Relations and Functions",
  p(r"The sum of the maximum and minimum values of the function \(f(x) = |5x - 7| + [x^2 + 2x]\) in the interval \(\left[\frac{5}{4}, 2\right]\), where \([t]\) is the greatest integer \(\le t\), is"),
  [], {"value": 15, "tolerance": 0}, None)

q(25, "Differential Equations",
  p(r"Let \(y = y(x)\) be the solution of the differential equation \(\frac{dy}{dx} = \frac{4y^3 + 2yx^2}{3xy^2 + x^3}\), \(y(1) = 1\). If for some \(n \in \mathbb{N}\), \(y(2) \in [n - 1, n)\), then \(n\) is equal to"),
  [], {"value": 3, "tolerance": 0}, None)

at(12)

q(26, "Integrals",
  p(r"Let \(f\) be a twice differentiable function on \(\mathbb{R}\). If \(f'(0) = 4\) and \(f(x) + \int_0^x (x - t)f'(t)\,dt = (e^{2x} + e^{-2x})\cos 2x + \frac{2}{a}x\), then \((2a + 1)^5 a^2\) is equal to"),
  [], {"value": 8, "tolerance": 0}, None)

q(27, "Integrals",
  p(r"Let \(a_n = \int_{-1}^{n}\left(1 + \frac{x}{2} + \frac{x^2}{3} + \ldots\ldots + \frac{x^{n-1}}{n}\right)dx\) for every \(n \in \mathbb{N}\). Then the sum of all the elements of the set \(\{n \in \mathbb{N} : a_n \in (2, 30)\}\) is"),
  [], {"value": 5, "tolerance": 0}, None)

q(28, "Conic Sections",
  p(r"If the circles \(x^2 + y^2 + 6x + 8y + 16 = 0\) and \(x^2 + y^2 + 2(3 - \sqrt{3})x + 2(4 - \sqrt{6})y = k + 6\sqrt{3} + 8\sqrt{6}\), \(k \gt 0\), touch internally at the point \(P(\alpha, \beta)\), then \((\alpha + \sqrt{3})^2 + (\beta + \sqrt{6})^2\) is equal to"),
  [], {"value": 25, "tolerance": 0}, None)

q(29, "Application of Integrals",
  p(r"Let the area enclosed by the \(x\)-axis, and the tangent and normal drawn to the curve \(4x^3 - 3xy^2 + 6x^2 - 5xy - 8y^2 + 9x + 14 = 0\) at the point \((-2, 3)\) be \(A\). Then \(8A\) is equal to"),
  [], {"value": 170, "tolerance": 0}, None)

q(30, "Inverse Trigonometric Functions",
  p(r"Let \(x = \sin(2\tan^{-1}\alpha)\) and \(y = \sin\left(\frac{1}{2}\tan^{-1}\frac{4}{3}\right)\). If \(S = \{\alpha \in \mathbb{R} : y^2 = 1 - x\}\), then \(\sum 16\alpha^3\) is equal to"),
  [], {"value": 130, "tolerance": 0}, None)

paper.save()
