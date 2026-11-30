"""7 Jan 2020 Shift 2, Maths (Q1-Q25), from Career Point's whole-paper questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2020-01-07-s2-mat")
q, img, at = paper.q, paper.img, paper.at

at(21)

q(1, "Permutations and Combinations",
  p(r"The number of ordered pairs (r, k) for which \(6\cdot{}^{35}C_r = (k^2 - 3)\cdot{}^{36}C_{r+1}\), where k is an integer, is:"),
  opts(r"6", r"3", r"2", r"4"),
  ["D"],
  p(r"\(6\cdot{}^{35}C_r = (k^2 - 3)\,{}^{36}C_{r+1}\)",
    r"\(6\cdot{}^{35}C_r = (k^2 - 3)\cdot\frac{36}{r + 1}\,{}^{35}C_r\)",
    r"\(\Rightarrow k^2 - 3 = \frac{r + 1}{6}\)",
    r"\(k \in I \Rightarrow\) r can be",
    r"(1) \(r = 5 \Rightarrow k = \pm 2\)",
    r"(2) \(r = 35 \Rightarrow k = \pm 3\)",
    r"4 ordered pairs \((5, 2), (5, -2), (35, 3), (35, -3)\)"))

q(2, "Integrals",
  p(r"The value of \(\alpha\) for which \(4\alpha\displaystyle\int_{-1}^{2} e^{-\alpha|x|}\,dx = 5\), is:"),
  opts(r"\(\log_e\sqrt{2}\)", r"\(\log_e\left(\frac{3}{2}\right)\)", r"\(\log_e\left(\frac{4}{3}\right)\)", r"\(\log_e 2\)"),
  ["D"],
  p(r"\(4\alpha\displaystyle\int_{-1}^{2} e^{-\alpha|x|}\,dx = 5\)",
    r"\(4\alpha\left[\displaystyle\int_{-1}^{0} e^{\alpha x}\,dx + \int_0^2 e^{-\alpha x}\,dx\right] = 5\)",
    r"\(\Rightarrow 4\alpha\left(\frac{e^{\alpha x}}{\alpha}\right)_{-1}^{0} + 4\alpha\left(\frac{e^{-\alpha x}}{-\alpha}\right)_0^2 = 5\)",
    r"\(\Rightarrow 4\alpha\left(\frac{1 - e^{-\alpha}}{\alpha} - \frac{e^{-2\alpha} - 1}{-\alpha}\right) = 5\)",
    r"Let \(e^{-\alpha} = t\)",
    r"\(\therefore 4t^2 + 4t - 3 = 0\)",
    r"\(\Rightarrow t = \frac{1}{2}\)",
    r"\(e^{-\alpha} = \frac{1}{2}\)",
    r"\(\alpha = \ln 2\)"))

at(22)

q(3, "Application of Derivatives",
  p(r"Let \(f(x)\) be a polynomial of degree 5 such that \(x = \pm 1\) are its critical points. If \(\displaystyle\lim_{x \to 0}\left(2 + \frac{f(x)}{x^3}\right) = 4\), then which one of the following is not true?"),
  opts(r"f is an odd function", r"\(f(1) - 4f(-1) = 4\)",
       r"\(x = 1\) is a point of minima and \(x = -1\) is a point of maxima of f",
       r"\(x = 1\) is a point of maxima and \(x = -1\) is a point of minimum of f"),
  ["D"],
  p(r"\(f'(x) = 0\) at \(x = 1, -1\), also 0 is a repeated root.",
    r"\(\therefore f'(x) = a(x + 1)(x - 1)x^2 = a(x^2 - 1)x^2\)",
    r"\(f'(x) = ax^4 - ax^2\)",
    r"\(f(x) = \frac{ax^5}{5} - \frac{ax^3}{3} + C\)",
    r"\(\because f(0) = 0 \Rightarrow C = 0\)",
    r"\(\lim_{x \to 0}\frac{f(x)}{x^3} = 2\)",
    r"\(\Rightarrow 0 - \frac{a}{3} = 2\)",
    r"\(\Rightarrow a = -6\)",
    r"\(\therefore f(x) = -\frac{6}{5}x^5 + 2x^3\)",
    r"\(\therefore f'(x) = -6(x^2 - 1)(x^2)\)",
    img(3, 22, (395, 745, 590, 832), "number line with points -1, 0 and 1 and the sign of f'(x) on each part: negative for x less than -1, positive between -1 and 0, positive between 0 and 1, negative for x greater than 1, with a dashed wave drawn above"),
    r"Minima at \(x = -1\)",
    r"Maxima at \(x = 1\)"),
  status="NEEDS_REVIEW",
  note="The printed answer is [4], but the printed working shows minima at x = -1 and maxima at x = 1, which makes option (4) true and option (3) the one that is not true. The answer key and the working disagree; check against the NTA key.",
  )

q(4, "Vector Algebra",
  p(r"Let \(\vec{a}, \vec{b}\) and \(\vec{c}\) be three unit vectors such that \(\vec{a} + \vec{b} + \vec{c} = \vec{0}\). If \(\lambda = \vec{a}\cdot\vec{b} + \vec{b}\cdot\vec{c} + \vec{c}\cdot\vec{a}\) and \(\vec{d} = \vec{a} \times \vec{b} + \vec{b} \times \vec{c} + \vec{c} \times \vec{a}\), then the ordered pair, \((\lambda, \vec{d})\) is equal to:"),
  opts(r"\(\left(-\frac{3}{2}, 3\vec{c} \times \vec{b}\right)\)", r"\(\left(-\frac{3}{2}, 3\vec{a} \times \vec{b}\right)\)",
       r"\(\left(\frac{3}{2}, 3\vec{b} \times \vec{c}\right)\)", r"\(\left(\frac{3}{2}, 3\vec{a} \times \vec{c}\right)\)"),
  ["B"],
  p(r"\(|\vec{a} + \vec{b} + \vec{c}|^2 = 0\)",
    r"\(3 + 2(\vec{a}\cdot\vec{b} + \vec{b}\cdot\vec{c} + \vec{c}\cdot\vec{a}) = 0\)",
    r"\(\vec{a}\cdot\vec{b} + \vec{b}\cdot\vec{c} + \vec{c}\cdot\vec{a} = -\frac{3}{2}\)",
    r"\(\lambda = -\frac{3}{2}\)",
    r"\(\vec{d} = \vec{a} \times \vec{b} + \vec{b} \times \vec{c} + \vec{c} \times \vec{a}\)",
    r"\(= \vec{a} \times \vec{b} + \vec{b} \times (-\vec{a} - \vec{b}) + (-\vec{a} - \vec{b}) \times \vec{a}\)",
    r"\(\vec{d} = 3(\vec{a} \times \vec{b})\)"))

at(23)

q(5, "Continuity and Differentiability",
  p(r"Let \(y = y(x)\) be a function of x satisfying \(y\sqrt{1 - x^2} = k - x\sqrt{1 - y^2}\) where k is a constant and \(y\left(\frac{1}{2}\right) = -\frac{1}{4}\). Then \(\frac{dy}{dx}\) at \(x = \frac{1}{2}\), is equal to:"),
  opts(r"\(\frac{2}{\sqrt{5}}\)", r"\(\frac{\sqrt{5}}{2}\)", r"\(-\frac{\sqrt{5}}{4}\)", r"\(-\frac{\sqrt{5}}{2}\)"),
  ["D"],
  p(r"\(y\sqrt{1 - x^2} = k - x\sqrt{1 - y^2}\)",
    r"On differentiating",
    r"\(y\cdot\frac{-2x}{2\sqrt{1 - x^2}} + \sqrt{1 - x^2}\cdot y' = +\frac{x\cdot 2yy'}{2\sqrt{1 - y^2}} - \sqrt{1 - y^2}\)",
    r"Put \(x = \frac{1}{2}, y = -\frac{1}{4}\) and \(x\cdot y = -\frac{1}{8}\)",
    r"On solving we get",
    r"\(y' = \frac{-\sqrt{5}}{2}\)"))

q(6, "Binomial Theorem",
  p(r"The coefficient of \(x^7\) in the expression \((1 + x)^{10} + x(1 + x)^9 + x^2(1 + x)^8 + \ldots + x^{10}\) is:"),
  opts(r"210", r"120", r"330", r"420"),
  ["C"],
  p(r"\((1 + x)^{10} + x(1 + x)^9 + x^2(1 + x)^8 + \ldots + x^{10}\)",
    r"\(= (1 + x)^{10}\,\dfrac{1 - \left(\frac{x}{1 + x}\right)^{11}}{1 - \frac{x}{1 + x}}\)",
    r"\(\Rightarrow (1 + x)^{11} - x^{11}\)",
    r"Coefficient of \(x^7\) is \({}^{11}C_7 = 330\)"))

q(7, "Complex Numbers and Quadratic Equations",
  p(r"Let \(\alpha\) and \(\beta\) be the roots of the equation \(x^2 - x - 1 = 0\). If \(p_k = (\alpha)^k + (\beta)^k\), \(k \ge 1\), then which one of the following statements is not true?"),
  opts(r"\(p_5 = p_2 \cdot p_3\)", r"\(p_3 = p_5 - p_4\)", r"\((p_1 + p_2 + p_3 + p_4 + p_5) = 26\)", r"\(p_5 = 11\)"),
  ["A"],
  p(r"\(p_5 = \alpha^5 + \beta^5\)",
    r"\(\because \alpha^2 = \alpha + 1\)",
    r"\(= (\alpha + 1)^2\cdot\alpha + (\beta + 1)^2\cdot\beta\)",
    r"\(= (\alpha^2 + 2\alpha + 1)\alpha + (\beta^2 + 2\beta + 1)\beta\)",
    r"\(= (3\alpha + 2)\alpha + (3\beta + 2)\beta\)",
    r"\(= 3\alpha^2 + 2\alpha + 3\beta^2 + 2\beta\)",
    r"\(= 5\alpha + 5\beta + 6\)  \([\because \alpha + \beta = 1]\)",
    r"\(= 5(1) + 6 = 11\)",
    r"\(p_2 = \alpha^2 + \beta^2 = \alpha + \beta + 2 = 3\)",
    r"\(p_3 = \alpha^3 + \beta^3 = (\alpha + 1)\alpha + (\beta + 1)\beta\)",
    r"\(= \alpha^2 + \beta^2 + \alpha + \beta\)",
    r"\(= \alpha + \beta + 3\)",
    r"\(= 1 + 3 = 4\)",
    r"Hence \(p_5 \ne p_2 \cdot p_3\)"))

at(24)

q(8, "Sequences and Series",
  p(r"If the sum of the first 40 terms of the series, \(3 + 4 + 8 + 9 + 13 + 14 + 18 + 19 + \ldots\) is \((102)m\), then m is equal to:"),
  opts(r"20", r"25", r"10", r"5"),
  ["A"],
  p(r"\(3 + 4 + 8 + 9 + 13 + 14 + \ldots\) up to 40 terms",
    r"\(\Rightarrow 7 + 17 + 27 + \ldots\) 20 terms",
    r"\(S = \frac{20}{2}[2 \times 7 + 19 \times 10]\)",
    r"\(= 102 \times 20 = 102\,m\)",
    r"\(\therefore m = 20\)"))

q(9, "Application of Integrals",
  p(r"The area (in sq. units) of the region \(\{(x, y) \in R^2 \mid 4x^2 \le y \le 8x + 12\}\) is:"),
  opts(r"\(\frac{128}{3}\)", r"\(\frac{127}{3}\)", r"\(\frac{124}{3}\)", r"\(\frac{125}{3}\)"),
  ["A"],
  p(r"For point of intersection",
    r"\(4x^2 = 8x + 12\)",
    r"\(x = -1, 3\)",
    img(9, 24, (425, 560, 800, 780), "upward parabola y = 4x squared and the line y = 8x + 12 crossing at x = -1 and x = 3, with the region between the line above and the parabola below shaded"),
    r"Area \(= \displaystyle\int_{-1}^{3}[(8x + 12) - 4x^2]\,dx\)",
    r"\(= \left[\frac{8x^2}{2} + 12x - \frac{4x^3}{3}\right]_{-1}^{3}\)",
    r"\(= (36 + 36 - 36) - \left(4 - 12 + \frac{4}{3}\right)\)",
    r"\(= \frac{128}{3}\)"))

q(10, "Sequences and Series",
  p(r"Let \(a_1, a_2, a_3, \ldots\) be a G.P. such that \(a_1 \lt 0\), \(a_1 + a_2 = 4\) and \(a_3 + a_4 = 16\). If \(\displaystyle\sum_{i=1}^{9} a_i = 4\lambda\), then \(\lambda\) is equal to:"),
  opts(r"\(\frac{511}{3}\)", r"\(-171\)", r"\(-513\)", r"171"),
  ["B"],
  p(r"\(a_1 + a_2 = 4 \Rightarrow a_1 + a_1 r = 4\)  ......(i)",
    r"\(a_3 + a_4 = 16 \Rightarrow a_1 r^2 + a_1 r^3 = 16\)  ......(ii)",
    r"equation (i) \(\div\) (ii)",
    r"\(\Rightarrow \frac{1}{r^2} = \frac{1}{4}\)",
    r"\(\Rightarrow r = \pm 2\)",
    r"\(r = 2 \Rightarrow a_1 = \frac{4}{3}\)",
    r"\(r = -2 \Rightarrow a_1 = -4\)",
    r"\(\displaystyle\sum_{i=1}^{9} a_i = \frac{a(r^9 - 1)}{(r - 1)} = (-4)\frac{((-2)^9 - 1)}{(-2 - 1)}\)",
    r"\(= \frac{4}{3}(-513) = 4\lambda\)",
    r"\(\Rightarrow \lambda = -171\)"))

at(25)

q(11, "Integrals",
  p(r"If \(\theta_1\) and \(\theta_2\) be respectively the smallest and the largest values of \(\theta\) in \((0, 2\pi) - \{\pi\}\) which satisfy the equation, \(2\cot^2\theta - \frac{5}{\sin\theta} + 4 = 0\), then \(\displaystyle\int_{\theta_1}^{\theta_2}\cos^2 3\theta\,d\theta\) is equal to:"),
  opts(r"\(\frac{\pi}{3}\)", r"\(\frac{\pi}{9}\)", r"\(\frac{\pi}{3} + \frac{1}{6}\)", r"\(\frac{2\pi}{3}\)"),
  ["A"],
  p(r"\(2\cot^2\theta - \frac{5}{\sin\theta} + 4 = 0\)",
    r"\(2\frac{\cos^2\theta}{\sin^2\theta} - \frac{5}{\sin\theta} + 4 = 0\)",
    r"\(2\sin^2\theta - 5\sin\theta + 2 = 0\)",
    r"\((2\sin\theta - 1)(\sin\theta - 2) = 0\)",
    r"\(\sin\theta = \frac{1}{2}\) only",
    r"\(\therefore \theta = \frac{\pi}{6}, \frac{5\pi}{6}\), so \(\theta_1 = \frac{\pi}{6}\) and \(\theta_2 = \frac{5\pi}{6}\)",
    r"\(\displaystyle\int_{\pi/6}^{5\pi/6}\cos^2 3\theta\,d\theta = \int_{\pi/6}^{5\pi/6}\left(\frac{1 + \cos 6\theta}{2}\right)d\theta\)",
    r"\(= \frac{1}{2}\left(\theta + \frac{\sin 6\theta}{6}\right)_{\pi/6}^{5\pi/6}\)",
    r"\(= \frac{\pi}{3}\)"))

q(12, "Conic Sections",
  p(r"If \(3x + 4y = 12\sqrt{2}\) is a tangent to the ellipse \(\frac{x^2}{a^2} + \frac{y^2}{9} = 1\) for some \(a \in R\), then the distance between the foci of the ellipse is:"),
  opts(r"4", r"\(2\sqrt{2}\)", r"\(2\sqrt{5}\)", r"\(2\sqrt{7}\)"),
  ["D"],
  p(r"\(3x + 4y = 12\sqrt{2}\)",
    r"\(y = -\frac{3x}{4} + 3\sqrt{2}\)",
    r"line is tangent to ellipse",
    r"\(\therefore c^2 = a^2m^2 + b^2\)",
    r"\((3\sqrt{2})^2 = a^2\left(-\frac{3}{4}\right)^2 + 9\)",
    r"\(18 = \frac{9a^2}{16} + 9\)",
    r"\(2 = \frac{a^2}{16} + 1\)",
    r"\(a^2 = 16\)",
    r"\(\therefore e^2 = 1 - \frac{b^2}{a^2}\)",
    r"\(e^2 = 1 - \frac{9}{16}\)",
    r"\(e = \frac{\sqrt{7}}{4}\)",
    r"Distance between foci \(= 2ae\)",
    r"\(= 2 \times 4 \times \frac{\sqrt{7}}{4}\)",
    r"\(= 2\sqrt{7}\)"))

at(26)

q(13, "Determinants",
  p(r"Let \(A = [a_{ij}]\) and \(B = [b_{ij}]\) be two \(3 \times 3\) real matrices such that \(b_{ij} = (3)^{(i + j - 2)}a_{ji}\), where \(i, j = 1, 2, 3\). If the determinant of B is 81, then the determinant of A is:"),
  opts(r"3", r"\(\frac{1}{9}\)", r"\(\frac{1}{81}\)", r"\(\frac{1}{3}\)"),
  ["B"],
  p(r"\(|B| = \begin{vmatrix} b_{11} & b_{12} & b_{13} \\ b_{21} & b_{22} & b_{23} \\ b_{31} & b_{32} & b_{33} \end{vmatrix} = \begin{vmatrix} 3^0 a_{11} & 3^1 a_{21} & 3^2 a_{31} \\ 3^1 a_{12} & 3^2 a_{22} & 3^3 a_{32} \\ 3^2 a_{13} & 3^3 a_{23} & 3^4 a_{33} \end{vmatrix}\)",
    r"\(81 = 3^3 \cdot 3^3 \cdot 3^2\,|A|\)",
    r"\(\Rightarrow |A| = \frac{1}{9}\)"),
  note="The printed working has the factor 3^3 . 3^3 . 3^2, which would give 1/81. Taking out the powers of 3 from the rows and columns gives 3^3 . 3^3 = 729, so |A| = 81/729 = 1/9, which agrees with the printed answer.")

q(14, "Straight Lines",
  p(r"The locus of the mid-points of the perpendiculars drawn from points on the line, \(x = 2y\) to the line \(x = y\) is:"),
  opts(r"\(2x - 3y = 0\)", r"\(5x - 7y = 0\)", r"\(7x - 5y = 0\)", r"\(3x - 2y = 0\)"),
  ["B"],
  p(img(14, 26, (185, 1170, 480, 1405), "the lines y = x and x/2 = y through the origin; A(2 alpha, alpha) on the line x/2 = y, B(beta, beta) on the line y = x, the perpendicular AB with a right angle at B, and its mid-point M(h, k)"),
    r"Slope \(AB = \frac{k - \alpha}{h - 2\alpha} = -1\)",
    r"\(\Rightarrow \alpha = \frac{h + k}{3}\)  ...... (1)",
    r"also \(\frac{\beta + 2\alpha}{2} = h, \frac{\beta + \alpha}{2} = k\)",
    r"\(\alpha = 2h - 2k\)  ...... (2)",
    r"from (1) and (2)",
    r"\(\frac{h + k}{3} = 2h - 2k\)",
    r"\(\Rightarrow 5h = 7k\)",
    r"\(\Rightarrow 5x = 7y\)"))

at(27)

q(15, "Conic Sections",
  p(r"Let the tangents drawn from the origin to the circle, \(x^2 + y^2 - 8x - 4y + 16 = 0\) touch it at the points A and B. The \((AB)^2\) is equal to:"),
  opts(r"\(\frac{56}{5}\)", r"\(\frac{64}{5}\)", r"\(\frac{32}{5}\)", r"\(\frac{52}{5}\)"),
  ["B"],
  p(img(15, 27, (210, 600, 450, 760), "a circle with the origin O to its left; two tangents from O touch the circle at A (top) and B (bottom), and the chord AB is drawn dashed"),
    r"\(OA = \sqrt{S_1}\)",
    r"\(\ell = \sqrt{16} = 4\)",
    r"Radius \(= R = \sqrt{16 + 4 - 16} = 2\)",
    r"Length of \(AB = \frac{2RL}{\sqrt{L^2 + R^2}} = \frac{2 \times 4 \times 2}{\sqrt{16 + 4}} = \frac{16}{\sqrt{20}}\)",
    r"\(AB^2 = \frac{16 \times 16}{20} = \frac{64}{5}\)"))

q(16, "Application of Derivatives",
  p(r"The value of c in the Lagrange's mean value theorem for the function \(f(x) = x^3 - 4x^2 + 8x + 11\), when \(x \in [0, 1]\) is:"),
  opts(r"\(\frac{4 - \sqrt{5}}{3}\)", r"\(\frac{2}{3}\)", r"\(\frac{\sqrt{7} - 2}{3}\)", r"\(\frac{4 - \sqrt{7}}{3}\)"),
  ["D"],
  p(r"\(f(x) = x^3 - 4x^2 + 8x + 11, \quad x \in [0, 1]\)",
    r"Using LMVT",
    r"\(f'(c) = \frac{f(1) - f(0)}{1 - 0}\)",
    r"\(3c^2 - 8c + 8 = \frac{16 - 11}{1 - 0}\)",
    r"\(3c^2 - 8c + 3 = 0\)",
    r"\(c = \frac{4 - \sqrt{7}}{3} \in (0, 1)\)"))

at(28)

q(17, "Sets",
  p(r"Let A, B, C and D be four non-empty sets. The contrapositive statement of \"If \(A \subseteq B\) and \(B \subseteq D\), then \(A \subseteq C\)\" is:"),
  opts(r"If \(A \nsubseteq C\), then \(A \subseteq B\) and \(B \subseteq D\)",
       r"If \(A \nsubseteq C\), then \(A \nsubseteq B\) and \(B \subseteq D\)",
       r"If \(A \nsubseteq C\), then \(A \nsubseteq B\) or \(B \nsubseteq D\)",
       r"If \(A \subseteq C\), then \(B \subset A\) or \(D \subset B\)"),
  ["C"],
  p(r"If \(A \subseteq B\) and \(B \subseteq D\) then \(A \subseteq C\)",
    r"Contrapositive is",
    r"If \(A \nsubseteq C\), then \(A \nsubseteq B\) or \(B \nsubseteq D\)"))

q(18, "Complex Numbers and Quadratic Equations",
  p(r"If \(\frac{3 + i\sin\theta}{4 - i\cos\theta}\), \(\theta \in [0, 2\pi]\), is a real number, then an argument of \(\sin\theta + i\cos\theta\) is:"),
  opts(r"\(\pi - \tan^{-1}\left(\frac{3}{4}\right)\)", r"\(\pi - \tan^{-1}\left(\frac{4}{3}\right)\)",
       r"\(\tan^{-1}\left(\frac{4}{3}\right)\)", r"\(-\tan^{-1}\left(\frac{3}{4}\right)\)"),
  ["B"],
  p(r"Let \(z = \frac{3 + i\sin\theta}{4 - i\cos\theta} \times \frac{(4 + i\cos\theta)}{(4 + i\cos\theta)}\)",
    r"\(= \frac{12 - \sin\theta\cos\theta + i(4\sin\theta + 3\cos\theta)}{16 + \cos^2\theta}\)",
    r"z is real",
    r"\(\therefore 4\sin\theta + 3\cos\theta = 0\)",
    r"\(\Rightarrow \tan\theta = \frac{-3}{4}\)  \([\because \theta\) lies in \(2^{\text{nd}}\) quadrant\(]\)",
    r"\(\arg(\sin\theta + i\cos\theta) = \pi + \tan^{-1}\left(\frac{\cos\theta}{\sin\theta}\right)\)",
    r"\(= \pi - \tan^{-1}\left(\frac{4}{3}\right)\)"))

q(19, "Probability",
  p(r"In a workshop, there are five machines and the probability of any one of them to be out of service on a day is \(\frac{1}{4}\). If the probability that at most two machines will be out of service on the same day is \(\left(\frac{3}{4}\right)^3 k\), then k is equal to:"),
  opts(r"4", r"\(\frac{17}{4}\)", r"\(\frac{17}{8}\)", r"\(\frac{17}{2}\)"),
  ["C"],
  p(r"Prob. (at most two machines will be out of service) \(= \left(\frac{3}{4}\right)^3\cdot k\)",
    r"\(\Rightarrow {}^5C_0\left(\frac{3}{4}\right)^5 + {}^5C_1\left(\frac{1}{4}\right)\left(\frac{3}{4}\right)^4 + {}^5C_2\left(\frac{1}{4}\right)^2\left(\frac{3}{4}\right)^3 = \left(\frac{3}{4}\right)^3\cdot k\)",
    r"\(\Rightarrow \frac{17}{8}\cdot\left(\frac{3}{4}\right)^3 = \left(\frac{3}{4}\right)^3\cdot k\)",
    r"\(\Rightarrow k = \frac{17}{8}\)"))

at(29)

q(20, "Differential Equations",
  p(r"Let \(y = y(x)\) be the solution curve of the differential equation, \((y^2 - x)\frac{dy}{dx} = 1\), satisfying \(y(0) = 1\). This curve intersects the x-axis at a point whose abscissa is:"),
  opts(r"2", r"\(2 + e\)", r"\(2 - e\)", r"\(-e\)"),
  ["C"],
  p(r"\(\frac{dx}{dy} = y^2 - x\)",
    r"\(\frac{dx}{dy} + x = y^2\)",
    r"I.F. \(= e^{\int 1\,dy} = e^y\)",
    r"\(\Rightarrow x\cdot e^y = \displaystyle\int y^2\cdot e^y\,dy\)",
    r"\(x\cdot e^y = y^2\cdot e^y - \displaystyle\int 2y\cdot e^y\,dy\)",
    r"\(xe^y = y^2e^y - 2ye^y + 2e^y + C\)",
    r"\(\because y(0) = 1\)",
    r"\(\Rightarrow C = -e\)",
    r"\(\therefore xe^y = y^2e^y - 2ye^y + 2e^y - e\)",
    r"put \(y = 0\)",
    r"\(\therefore x = 0 - 0 + 2 - e\)",
    r"\(\Rightarrow x = 2 - e\)"))

q(21, "Sets",
  p(r"Let \(X = \{n \in N : 1 \le n \le 50\}\). If \(A = \{n \in X : n\) is a multiple of 2\(\}\) and \(B = \{n \in X : n\) is a multiple of 7\(\}\), then the number of elements in the smallest subset of X containing both A and B is ________."),
  [],
  {"value": 29, "tolerance": 0},
  p(r"\(A = \{2, 4, 6, 8, \ldots, 50\} \Rightarrow 25\) elements",
    r"\(B = \{7, 14, 21, \ldots, 49\} \Rightarrow 7\) elements",
    r"\(A \cap B = \{14, 28, 42\} = 3\) elements",
    r"Required number of elements \(= 25 + 7 - 3 = 29\)"),
  note="The printed working calls the second set A where it should be B (typing slip, no effect on the answer).")

q(22, "Statistics",
  p(r"If the mean and variance of eight numbers 3, 7, 9, 12, 13, 20, x and y be 10 and 25 respectively, then \(x \cdot y\) is equal to ________."),
  [],
  {"value": 54, "tolerance": 0},
  p(r"Mean \(= 10 = \frac{3 + 7 + 9 + 12 + 13 + 20 + x + y}{8}\)",
    r"\(16 = x + y\)  ___(1)",
    r"Variance \(\sigma^2 = 25 = \frac{\sum x_i^2}{8} - (\text{mean})^2\)",
    r"\(25 = \frac{3^2 + 7^2 + 9^2 + 12^2 + 13^2 + 20^2 + x^2 + y^2}{8} - 100\)",
    r"\(125 \times 8 = 9 + 49 + 81 + 144 + 169 + 400 + x^2 + y^2\)",
    r"\(x^2 + y^2 = 148\)  ___(2)",
    r"\((x + y)^2 = x^2 + y^2 + 2xy\)",
    r"\(256 = 148 + 2xy\)",
    r"\(x \cdot y = 54\)"))

at(30)

q(23, "Continuity and Differentiability",
  p(r"If the function f defined on \(\left(-\frac{1}{3}, \frac{1}{3}\right)\) by \(f(x) = \begin{cases} \frac{1}{x}\log_e\left(\frac{1 + 3x}{1 - 2x}\right), & \text{when } x \ne 0 \\ k, & \text{when } x = 0 \end{cases}\) is continuous, then k is equal to ________."),
  [],
  {"value": 5, "tolerance": 0},
  p(r"\(\displaystyle\lim_{x \to 0} f(x) = \lim_{x \to 0}\left(\frac{1}{x}\ln(1 + 3x) - \frac{1}{x}\ln(1 - 2x)\right)\)",
    r"\(= \displaystyle\lim_{x \to 0}\left(\frac{3\ln(1 + 3x)}{3x} - \frac{2\ln(1 - 2x)}{-2x}\right)\)",
    r"\(= 3 + 2 = 5\)",
    r"f is continuous \(\therefore \lim_{x \to 0} f(x) = f(0)\)",
    r"\(\therefore f(0) = 5 = k\)"))

q(24, "Determinants",
  p(r"If the system of linear equations,",
    r"\(x + y + z = 6\)",
    r"\(x + 2y + 3z = 10\)",
    r"\(3x + 2y + \lambda z = \mu\)",
    r"has more than two solutions, then \(\mu - \lambda^2\) is equal to ________."),
  [],
  {"value": 13, "tolerance": 0},
  p(r"\(\Delta = \begin{vmatrix} 1 & 1 & 1 \\ 1 & 2 & 3 \\ 3 & 2 & \lambda \end{vmatrix} = 0\)",
    r"\(\Rightarrow 1(2\lambda - 6) - 1(\lambda - 9) + 1(-4) = 0\)",
    r"\(\Rightarrow 2\lambda - 6 - \lambda + 9 - 4 = 0\)",
    r"\(\Rightarrow \lambda = 1\)",
    r"\(\Delta_x = \begin{vmatrix} 6 & 1 & 1 \\ 10 & 2 & 3 \\ \mu & 2 & \lambda \end{vmatrix} = 0\)",
    r"\(\Rightarrow 6(2\lambda - 6) - 1(10\lambda - 3\mu) + 1(20 - 2\mu) = 0\)",
    r"\(\Rightarrow 12\lambda - 36 - 10\lambda + 3\mu + 20 - 2\mu = 0\)",
    r"\(\Rightarrow 2\lambda + \mu = 16\)",
    r"\(\Rightarrow 2 + \mu = 16\)",
    r"\(\Rightarrow \mu = 14\)",
    r"\(\mu - \lambda^2 = 14 - 1 = 13\)"),
  status="NEEDS_REVIEW",
  note="The printed answer key is empty (Ans. []). The value 13 is taken from the printed working (lambda = 1, mu = 14); confirm against the NTA key.")

q(25, "Three Dimensional Geometry",
  p(r"If the foot of the perpendicular drawn from the point (1, 0, 3) on a line passing through \((\alpha, 7, 1)\) is \(\left(\frac{5}{3}, \frac{7}{3}, \frac{17}{3}\right)\), then \(\alpha\) is equal to ________."),
  [],
  {"value": 4, "tolerance": 0},
  p(r"\(D \equiv \left(\frac{5}{3}, \frac{7}{3}, \frac{17}{3}\right)\)",
    img(25, 31, (285, 108, 580, 322), "a horizontal line through A(alpha, 7, 1) and the foot D(5/3, 7/3, 17/3), with the perpendicular from P(1, 0, 3) meeting it at D at a right angle"),
    r"\(\overrightarrow{AD}\cdot\overrightarrow{PD} = 0\)",
    r"\(\left(\left(\frac{5}{3} - \alpha\right)\hat{i} + \left(\frac{7}{3} - 7\right)\hat{j} + \left(\frac{17}{3} - 1\right)\hat{k}\right)\cdot\left(\frac{2}{3}\hat{i} + \frac{7}{3}\hat{j} + \frac{8}{3}\hat{k}\right) = 0\)",
    r"\(\left(\frac{5}{3} - \alpha\right)\frac{2}{3} + \frac{7}{3}\times\left(\frac{-14}{3}\right) + \frac{14}{3}\times\frac{8}{3} = 0\)",
    r"\(2(5 - 3\alpha) - 14 \times 7 + 14 \times 8 = 0\)",
    r"\(5 - 3\alpha - 49 + 56 = 0\)",
    r"\(3\alpha = 12\)",
    r"\(\alpha = 4\)"))

paper.save()
