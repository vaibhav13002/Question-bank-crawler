"""JEE Advanced 2017 Paper 2, Maths (Q37 - Q54 as printed), from the official paper (Code 1) with its printed answers; worked solutions are Resonance's (Code 8, matched by content)."""
from transcribe.kit import Paper, opts, p

paper = Paper("2017-p2-mat")
q, img, at = paper.q, paper.img, paper.at

at(24)

q(37, "Three Dimensional Geometry",
  p(r"The equation of the plane passing through the point (1, 1, 1) and perpendicular to the planes \(2x + y - 2z = 5\) and \(3x - 6y - 2z = 7\), is"),
  opts(r"\(14x + 2y - 15z = 1\)", r"\(14x - 2y + 15z = 27\)", r"\(14x + 2y + 15z = 31\)", r"\(-14x + 2y + 15z = 3\)"),
  ["C"],
  p(r"Let the plane be \(a(x - 1) + b(y - 1) + c(z - 1) = 0\).",
    r"Direction ratios of its normal \(= \begin{vmatrix} \hat{i} & \hat{j} & \hat{k} \\ 2 & 1 & -2 \\ 3 & -6 & -2 \end{vmatrix} = \hat{i}(-14) - \hat{j}(2) + \hat{k}(-15)\)",
    r"So, \(-14(x - 1) - 2(y - 1) - 15(z - 1) = 0\)",
    r"\(14x + 2y + 15z = 31\)"))

q(38, "Vector Algebra",
  p(r"Let \(O\) be the origin and let \(PQR\) be an arbitrary triangle. The point \(S\) is such that",
    r"\[\overrightarrow{OP} \cdot \overrightarrow{OQ} + \overrightarrow{OR} \cdot \overrightarrow{OS} = \overrightarrow{OR} \cdot \overrightarrow{OP} + \overrightarrow{OQ} \cdot \overrightarrow{OS} = \overrightarrow{OQ} \cdot \overrightarrow{OR} + \overrightarrow{OP} \cdot \overrightarrow{OS}\]",
    r"Then the triangle \(PQR\) has \(S\) as its"),
  opts("centroid", "circumcentre", "incentre", "orthocenter"),
  ["D"],
  p(img(38, 41, (170, 370, 380, 520), "triangle PQR with position vectors p, q, r and the origin O inside it", src="sol"),
    r"\(\vec{p}\cdot\vec{q} + \vec{r}\cdot\vec{s} = \vec{r}\cdot\vec{p} + \vec{q}\cdot\vec{s} = \vec{q}\cdot\vec{r} + \vec{p}\cdot\vec{s}\)",
    r"\(\Rightarrow \vec{p}\cdot(\vec{q} - \vec{r}) - \vec{s}\cdot(\vec{q} - \vec{r}) = 0 \Rightarrow \overrightarrow{PS}\cdot\overrightarrow{QR} = 0\)",
    r"Similarly \(\overrightarrow{PQ}\cdot\overrightarrow{SR} = 0\)",
    r"\(\Rightarrow S\) is the orthocentre of the triangle."))

at(25)

q(39, "Differential Equations",
  p(r"If \(y = y(x)\) satisfies the differential equation",
    r"\[8\sqrt{x}\left(\sqrt{9 + \sqrt{x}}\right) dy = \left(\sqrt{4 + \sqrt{9 + \sqrt{x}}}\right)^{-1} dx, \quad x \gt 0\]",
    r"and \(y(0) = \sqrt{7}\), then \(y(256) =\)"),
  opts("3", "9", "16", "80"),
  ["A"],
  p(r"\(\frac{dy}{dx} = \frac{\left(\sqrt{4 + \sqrt{9 + \sqrt{x}}}\right)^{-1}}{8\sqrt{x}\sqrt{9 + \sqrt{x}}}\)",
    r"\(dy = \frac{1}{\sqrt{4 + \sqrt{9 + \sqrt{x}}}} \cdot \frac{1}{\sqrt{9 + \sqrt{x}}} \cdot \frac{1}{8\sqrt{x}}\, dx\)",
    r"Let \(4 + \sqrt{9 + \sqrt{x}} = t \Rightarrow \frac{1}{2\sqrt{9 + \sqrt{x}}} \times \frac{1}{2\sqrt{x}}\, dx = dt\)",
    r"\(\int dy = \int \frac{1}{\sqrt{t}} \cdot \frac{1}{2}\, dt\)",
    r"\(y = \sqrt{t} + c\)",
    r"\(y = \sqrt{4 + \sqrt{9 + \sqrt{x}}} + c\)",
    r"At \(x = 0\), \(y = \sqrt{7}\): \(\sqrt{7} = \sqrt{7} + c \Rightarrow c = 0\)",
    r"\(y = \sqrt{4 + \sqrt{9 + \sqrt{x}}}\)",
    r"At \(x = 256\): \(y = \sqrt{4 + \sqrt{9 + \sqrt{256}}} = 3\)"))

q(40, "Application of Derivatives",
  p(r"If \(f: \mathbb{R} \to \mathbb{R}\) is a twice differentiable function such that \(f''(x) \gt 0\) for all \(x \in \mathbb{R}\), and \(f\left(\frac{1}{2}\right) = \frac{1}{2}, f(1) = 1\), then"),
  opts(r"\(f'(1) \le 0\)", r"\(0 \lt f'(1) \le \frac{1}{2}\)", r"\(\frac{1}{2} \lt f'(1) \le 1\)", r"\(f'(1) \gt 1\)"),
  ["D"],
  p(r"\(f''(x) \gt 0\) for all \(x \in R\), \(f(1/2) = 1/2\), \(f(1) = 1\)",
    r"\(\Rightarrow f'(x)\) increases",
    r"Let \(g(x) = f(x) - x\), \(x \in [1/2, 1]\)",
    r"Then \(g'(x) = 0\) has at least one real root in \((1/2, 1)\)",
    r"\(f'(x) = 1\) has at least one real root in \((1/2, 1)\)",
    r"Hence \(f'(x)\) increases \(\Rightarrow f'(1) \gt 1\)"))

at(26)

q(41, "Permutations and Combinations",
  p(r"How many \(3 \times 3\) matrices \(M\) with entries from \(\{0, 1, 2\}\) are there, for which the sum of the diagonal entries of \(M^T M\) is 5?"),
  opts("126", "198", "162", "135"),
  ["B"],
  p(r"\(\begin{bmatrix} a & b & c \\ d & e & f \\ g & h & i \end{bmatrix}\begin{bmatrix} a & d & g \\ b & e & h \\ c & f & i \end{bmatrix}\)",
    r"\(a^2 + b^2 + c^2 + d^2 + e^2 + f^2 + g^2 + h^2 + i^2 = 5\)",
    r"Case I: five (1's) and four (0's): \({}^9C_5 = 126\)",
    r"Case II: one (2) and one (1): \({}^9C_2 \times 2! = 72\)",
    r"\(\therefore\) Total \(= 198\)"))

q(42, "Permutations and Combinations",
  p(r"Let \(S = \{1, 2, 3, \ldots, 9\}\). For \(k = 1, 2, \ldots, 5\), let \(N_k\) be the number of subsets of \(S\), each containing five elements out of which exactly \(k\) are odd. Then \(N_1 + N_2 + N_3 + N_4 + N_5 =\)"),
  opts("210", "252", "125", "126"),
  ["D"],
  p(r"\(N_1 = {}^5C_1 \cdot {}^4C_4 = 5\)",
    r"\(N_2 = {}^5C_2 \cdot {}^4C_3 = 40\)",
    r"\(N_3 = {}^5C_3 \cdot {}^4C_2 = 60\)",
    r"\(N_4 = {}^5C_4 \cdot {}^4C_1 = 20\)",
    r"\(N_5 = {}^5C_5 \cdot {}^4C_0 = 1\)",
    r"\(\therefore\) Total \(= 126\)"))

q(43, "Probability",
  p(r"Three randomly chosen nonnegative integers \(x, y\) and \(z\) are found to satisfy the equation \(x + y + z = 10\). Then the probability that \(z\) is even, is"),
  opts(r"\(\frac{36}{55}\)", r"\(\frac{6}{11}\)", r"\(\frac{1}{2}\)", r"\(\frac{5}{11}\)"),
  ["B"],
  p(r"\(x + y + z = 10\)",
    r"Total number of non-negative solutions \(= {}^{10+3-1}C_{3-1} = {}^{12}C_2 = 66\)",
    r"Now let \(z = 2n\).",
    r"\(x + y + 2n = 10\); \(n \ge 0\)",
    r"Total number of non-negative solutions \(= 11 + 9 + 7 + 5 + 3 + 1 = 36\)",
    r"Required probability \(= \frac{36}{66} = \frac{6}{11}\)"))

at(27)

q(44, "Integrals",
  p(r"If \(g(x) = \int_{\sin x}^{\sin(2x)} \sin^{-1}(t)\, dt\), then"),
  opts(r"\(g'\left(\frac{\pi}{2}\right) = -2\pi\)", r"\(g'\left(-\frac{\pi}{2}\right) = 2\pi\)", r"\(g'\left(\frac{\pi}{2}\right) = 2\pi\)", r"\(g'\left(-\frac{\pi}{2}\right) = -2\pi\)"),
  ["A", "B", "C", "D"],
  p(r"\(g(x) = \int_{\sin x}^{\sin 2x} \sin^{-1}(t)\, dt\)",
    r"\(g'(x) = \sin^{-1}(\sin 2x) \cdot \cos 2x \cdot 2 - \sin^{-1}(\sin x) \cdot \cos x\)",
    r"\(= 2\cos 2x \cdot \sin^{-1}(\sin 2x) - \cos x \cdot \sin^{-1}(\sin x)\)",
    r"\(g'\left(-\frac{\pi}{2}\right) = 2\cos(-\pi)\sin^{-1}(\sin(-\pi)) - \cos\left(-\frac{\pi}{2}\right)\sin^{-1}\left(\sin\left(-\frac{\pi}{2}\right)\right) = 0\)",
    r"\(g'\left(\frac{\pi}{2}\right) = 2\cos(\pi)\sin^{-1}(\sin(\pi)) - \cos\left(\frac{\pi}{2}\right)\sin^{-1}\left(\sin\left(\frac{\pi}{2}\right)\right) = 0\)"),
  multi=True, status="BONUS",
  note="The paper prints: due to internal review, all candidates are awarded +4 marks. (The printed working gives g'(+-pi/2) = 0, so none of the options is correct.)")

q(45, "Trigonometric Functions",
  p(r"Let \(\alpha\) and \(\beta\) be nonzero real numbers such that \(2(\cos\beta - \cos\alpha) + \cos\alpha\cos\beta = 1\). Then which of the following is/are true?"),
  opts(r"\(\tan\left(\frac{\alpha}{2}\right) + \sqrt{3}\tan\left(\frac{\beta}{2}\right) = 0\)",
       r"\(\sqrt{3}\tan\left(\frac{\alpha}{2}\right) + \tan\left(\frac{\beta}{2}\right) = 0\)",
       r"\(\tan\left(\frac{\alpha}{2}\right) - \sqrt{3}\tan\left(\frac{\beta}{2}\right) = 0\)",
       r"\(\sqrt{3}\tan\left(\frac{\alpha}{2}\right) - \tan\left(\frac{\beta}{2}\right) = 0\)"),
  ["A", "B", "C", "D"],
  p(r"\(\cos\alpha = \frac{1 - a}{1 + a}\); \(a = \tan^2\frac{\alpha}{2}\)",
    r"\(\cos\beta = \frac{1 - b}{1 + b}\); \(b = \tan^2\frac{\beta}{2}\)",
    r"\(2\left(\frac{1 - b}{1 + b} - \frac{1 - a}{1 + a}\right) + \left(\frac{1 - a}{1 + a}\right)\left(\frac{1 - b}{1 + b}\right) = 1\)",
    r"\(\Rightarrow 2\big((1 - b)(1 + a) - (1 - a)(1 + b)\big) + (1 - a)(1 - b) = (1 + a)(1 + b)\)",
    r"\(\Rightarrow 2\big(1 + a - b - ab - (1 + b - a - ab)\big) + 1 - a - b + ab = 1 + a + b + ab\)",
    r"\(\Rightarrow 4(a - b) = 2(a + b)\)",
    r"\(\Rightarrow 2a - 2b = a + b\)",
    r"\(\Rightarrow a = 3b\)",
    r"\(\tan^2\frac{\alpha}{2} = 3\tan^2\frac{\beta}{2}\)",
    r"\(\tan\frac{\alpha}{2} = \pm\sqrt{3}\tan\left(\frac{\beta}{2}\right)\)"),
  multi=True, status="BONUS",
  note="The paper prints: due to internal review, all candidates are awarded +4 marks. Resonance's working gives tan(alpha/2) = +-sqrt(3) tan(beta/2), i.e. options A and C, and Resonance's answer is those two (in its own option order).")

at(28)

q(46, "Application of Derivatives",
  p(r"If \(f: \mathbb{R} \to \mathbb{R}\) is a differentiable function such that \(f'(x) \gt 2f(x)\) for all \(x \in \mathbb{R}\), and \(f(0) = 1\), then"),
  opts(r"\(f(x)\) is increasing in \((0, \infty)\)", r"\(f(x)\) is decreasing in \((0, \infty)\)", r"\(f(x) \gt e^{2x}\) in \((0, \infty)\)", r"\(f'(x) \lt e^{2x}\) in \((0, \infty)\)"),
  ["A", "C"],
  p(r"\(f'(x) - 2f(x) \gt 0\)",
    r"\(\Rightarrow \frac{d}{dx}\left(f(x)e^{-2x}\right) \gt 0 \Rightarrow g(x) = f(x)e^{-2x}\) is an increasing function.",
    r"For \(x \gt 0\), \(g(x) \gt g(0)\)",
    r"\(\Rightarrow f(x)e^{-2x} \gt 1 \Rightarrow f(x) \gt e^{2x}\)",
    r"Now \(f'(x) \gt 2f(x) \gt 2e^{2x}\)",
    r"\(\therefore f(x)\) is an increasing function"),
  multi=True)

q(47, "Limits and Derivatives",
  p(r"Let \(f(x) = \frac{1 - x(1 + |1 - x|)}{|1 - x|}\cos\left(\frac{1}{1 - x}\right)\) for \(x \ne 1\). Then"),
  opts(r"\(\lim_{x \to 1^-} f(x) = 0\)", r"\(\lim_{x \to 1^-} f(x)\) does not exist", r"\(\lim_{x \to 1^+} f(x) = 0\)", r"\(\lim_{x \to 1^+} f(x)\) does not exist"),
  ["A", "D"],
  p(r"\(f(1^+) = \lim_{h \to 0}\frac{1 - (1 + h)(1 + h)}{h}\cos\frac{1}{h}\)",
    r"\(= \lim_{h \to 0}\frac{1 - (1 + h)^2}{h}\cos\frac{1}{h}\)",
    r"\(= \lim_{h \to 0}\frac{-h^2 - 2h}{h}\cos\frac{1}{h}\)",
    r"\(= \lim_{h \to 0}(-h - 2)\cos\frac{1}{h}\)",
    r"\(\Rightarrow \lim_{h \to 0} f(1^+)\) does not exist",
    r"\(f(1^-) = \lim_{h \to 0}\frac{1 - (1 - h)(1 + h)}{h}\cos\frac{1}{h}\)",
    r"\(= \lim_{h \to 0}\frac{1 - (1 - h^2)}{h}\cos\frac{1}{h}\)",
    r"\(= \lim_{h \to 0}\frac{h^2}{h}\cos\frac{1}{h}\)",
    r"\(= \lim_{h \to 0} h\cos\frac{1}{h} = 0\)"),
  multi=True)

q(48, "Determinants",
  p(r"If \(f(x) = \begin{vmatrix} \cos(2x) & \cos(2x) & \sin(2x) \\ -\cos x & \cos x & -\sin x \\ \sin x & \sin x & \cos x \end{vmatrix}\), then"),
  opts(r"\(f'(x) = 0\) at exactly three points in \((-\pi, \pi)\)",
       r"\(f'(x) = 0\) at more than three points in \((-\pi, \pi)\)",
       r"\(f(x)\) attains its maximum at \(x = 0\)",
       r"\(f(x)\) attains its minimum at \(x = 0\)"),
  ["B", "C"],
  p(r"\(f(x) = \cos 2x - \cos 2x(-\cos^2 x + \sin^2 x) + \sin 2x(-2\sin x\cos x)\)",
    r"\(f(x) = \cos 4x + \cos 2x\)",
    r"\(\therefore f(x) = 2\cos^2 2x + \cos 2x - 1\)",
    r"Let \(\cos 2x = t\)",
    r"\(\Rightarrow f(x) = 2t^2 + t - 1\) and \(t \in [-1, 1]\)",
    r"\(f(x)\) attains its minima at \(t = -\frac{1}{4} \in [-1, 1]\)",
    r"\(\therefore f(x)\big|_{\min} = \frac{2}{16} - \frac{1}{4} - 1 = \frac{-9}{8}\)",
    r"\(\therefore f(x)\big|_{\max} = 2 + 1 - 1 = 2\) (when \(\cos 2x = 1\))",
    r"\(f'(x) = -4\sin 4x - 2\sin 2x\)",
    r"\(f'(x) = 0 \Rightarrow 4\sin 4x + 2\sin 2x = 0\)",
    r"\(\Rightarrow 8\sin 2x\cos 2x + 2\sin 2x = 0\)",
    r"\(\Rightarrow 2\sin 2x(4\cos 2x + 1) = 0 \Rightarrow \sin 2x = 0\) or \(\cos 2x = -\frac{1}{4}\)",
    img(48, 47, (240, 1225, 680, 1300), "graphs of y = sin 2x and y = cos 2x on (-pi, pi), the latter crossed by the line y = -1/4", src="sol"),
    r"Hence options (B), (C) are correct."),
  multi=True)

at(29)

q(49, "Application of Integrals",
  p(r"If the line \(x = \alpha\) divides the area of region \(R = \{(x, y) \in \mathbb{R}^2 : x^3 \le y \le x, 0 \le x \le 1\}\) into two equal parts, then"),
  opts(r"\(0 \lt \alpha \le \frac{1}{2}\)", r"\(\frac{1}{2} \lt \alpha \lt 1\)", r"\(2\alpha^4 - 4\alpha^2 + 1 = 0\)", r"\(\alpha^4 + 4\alpha^2 - 1 = 0\)"),
  ["B", "C"],
  p(r"\(\int_0^1 (x - x^3)\,dx = \frac{1}{2} - \frac{1}{4} = \frac{1}{4}\)",
    r"\(\int_0^{\alpha} (x - x^3)\,dx = \frac{1}{8}\)",
    r"\(4\alpha^2 - 2\alpha^4 = 1\)",
    r"\(2\alpha^4 - 4\alpha^2 + 1 = 0\)",
    r"\(2t^2 - 4t + 1 = 0\) (taking \(t = \alpha^2\))",
    r"\(t = \frac{4 \pm \sqrt{16 - 8}}{4} = \frac{4 \pm 2\sqrt{2}}{4}\)",
    r"\(t = \alpha^2 = 1 \pm \frac{1}{\sqrt{2}}\)",
    r"\(\therefore \alpha^2 = 1 - \frac{1}{\sqrt{2}} \Rightarrow \frac{1}{2} \lt \alpha \lt 1\)"),
  multi=True)

q(50, "Integrals",
  p(r"If \(I = \sum_{k=1}^{98}\int_k^{k+1}\frac{k+1}{x(x+1)}\,dx\), then"),
  opts(r"\(I \gt \log_e 99\)", r"\(I \lt \log_e 99\)", r"\(I \lt \frac{49}{50}\)", r"\(I \gt \frac{49}{50}\)"),
  ["B", "D"],
  p(r"Put \(x - k = p\)",
    r"\(I = \sum_{k=1}^{98}\int_0^1 \frac{k+1}{(k+p)(k+p+1)}\,dp\)",
    r"\(I \gt \sum_{k=1}^{98}\int_0^1 \frac{k+1}{(k+p+1)^2}\,dp\)",
    r"\(I \gt \sum_{k=1}^{98}(k+1)\left(\frac{-1}{k+p+1}\right)_0^1\)",
    r"\(I \gt \sum_{k=1}^{98}(k+1)\left(\frac{1}{k+1} - \frac{1}{k+2}\right)\)",
    r"\(I \gt \sum_{k=1}^{98}\frac{1}{k+2} = \frac{1}{3} + \cdots + \frac{1}{100}\)",
    r"\(I \gt \frac{1}{100} + \cdots + \frac{1}{100} = \frac{98}{100}\)",
    r"\(I \gt \frac{49}{50}\)",
    r"\(\sum_{k=1}^{98}\int_k^{k+1}\frac{k+1}{x(x+1)}\,dx\)",
    r"\(\frac{k+1}{x(x+1)} \lt \frac{k+1}{x(k+1)}\) (\(\because\) least value of \(x + 1\) is \(k + 1\))",
    r"\(\Rightarrow \frac{k+1}{x(x+1)} \lt \frac{1}{x}\)",
    r"\(\Rightarrow I \lt \sum_{k=1}^{98}\int_k^{k+1}\frac{1}{x}\,dx\)",
    r"\(\Rightarrow I \lt \sum_{k=1}^{98}\ln(k+1) - \ln k \Rightarrow I \lt \ln 99\)"),
  multi=True)

at(30)

PARA1 = r"Let \(O\) be the origin, and \(\overrightarrow{OX}, \overrightarrow{OY}, \overrightarrow{OZ}\) be three unit vectors in the directions of the sides \(\overrightarrow{QR}, \overrightarrow{RP}, \overrightarrow{PQ}\), respectively, of a triangle \(PQR\)."

q(51, "Vector Algebra",
  p(PARA1, r"\(|\overrightarrow{OX} \times \overrightarrow{OY}| =\)"),
  opts(r"\(\sin(P + Q)\)", r"\(\sin 2R\)", r"\(\sin(P + R)\)", r"\(\sin(Q + R)\)"),
  ["A"],
  p(img(51, 49, (170, 265, 400, 420), "triangle PQR with the unit vectors OX along QR, OY along RP and OZ along PQ", src="sol"),
    r"\(\cos R = -\,\hat{OX}\cdot\hat{OY}\)",
    r"\(\Rightarrow |\cos R| = |\hat{OX}\cdot\hat{OY}|\)",
    r"\(|\hat{OX} \times \hat{OY}| = |\sin R| = |\sin(\pi - (P + Q))| = |\sin(P + Q)| = \sin(P + Q)\)"))

q(52, "Trigonometric Functions",
  p(PARA1, r"If the triangle \(PQR\) varies, then the minimum value of \(\cos(P + Q) + \cos(Q + R) + \cos(R + P)\) is"),
  opts(r"\(-\frac{5}{3}\)", r"\(-\frac{3}{2}\)", r"\(\frac{3}{2}\)", r"\(\frac{5}{3}\)"),
  ["B"],
  p(img(52, 48, (170, 1014, 340, 1160), "a triangle PQR", src="sol"),
    r"\(\cos(P + Q) + \cos(Q + R) + \cos(R + P) = -\cos R - \cos P - \cos Q\)",
    r"In any triangle \(\Delta\), maximum of \(\cos P + \cos Q + \cos R = \frac{3}{2}\)",
    r"So the minimum value of the given expression is \(-\frac{3}{2}\)"))

at(31)

PARA2 = r"Let \(p, q\) be integers and let \(\alpha, \beta\) be the roots of the equation \(x^2 - x - 1 = 0\), where \(\alpha \ne \beta\). For \(n = 0, 1, 2, \ldots\), let \(a_n = p\alpha^n + q\beta^n\)."
FACT = r"FACT: If \(a\) and \(b\) are rational numbers and \(a + b\sqrt{5} = 0\), then \(a = 0 = b\)."

q(53, "Sequences and Series",
  p(PARA2, FACT, r"\(a_{12} =\)"),
  opts(r"\(a_{11} - a_{10}\)", r"\(a_{11} + a_{10}\)", r"\(2a_{11} + a_{10}\)", r"\(a_{11} + 2a_{10}\)"),
  ["B"],
  p(r"As \(\alpha\) and \(\beta\) are roots of the equation \(x^2 - x - 1 = 0\), we get:",
    r"\(\alpha^2 - \alpha - 1 = 0 \Rightarrow \alpha^2 = \alpha + 1\)",
    r"\(\beta^2 - \beta - 1 = 0 \Rightarrow \beta^2 = \beta + 1\)",
    r"\(\therefore a_{11} + a_{10} = p\alpha^{11} + q\beta^{11} + p\alpha^{10} + q\beta^{10}\)",
    r"\(= p\alpha^{10}(\alpha + 1) + q\beta^{10}(\beta + 1)\)",
    r"\(= p\alpha^{10} \times \alpha^2 + q\beta^{10} \times \beta^2\)",
    r"\(= p\alpha^{12} + q\beta^{12}\)",
    r"\(= a_{12}\)"))

q(54, "Sequences and Series",
  p(PARA2, FACT, r"If \(a_4 = 28\), then \(p + 2q =\)"),
  opts("21", "14", "7", "12"),
  ["D"],
  p(r"\(a_{n+2} = a_{n+1} + a_n\)",
    r"\(a_4 = a_3 + a_2 = 3a_1 + 2a_0 = 3p\alpha + 3q\beta + 2(p + q)\)",
    r"As \(\alpha = \frac{1 + \sqrt{5}}{2}\), \(\beta = \frac{1 - \sqrt{5}}{2}\), we get",
    r"\(a_4 = 3p\left(\frac{1 + \sqrt{5}}{2}\right) + 3q\left(\frac{1 - \sqrt{5}}{2}\right) + 2p + 2q = 28\)",
    r"\(\Rightarrow \left(\frac{3p}{2} + \frac{3q}{2} + 2p + 2q - 28\right) + \sqrt{5}\left(\frac{3p}{2} - \frac{3q}{2}\right) = 0\) \(\ldots\)(i)",
    r"and \(\frac{3p}{2} - \frac{3q}{2} = 0\) \(\ldots\)(ii)",
    r"\(\Rightarrow p = q\) (from (ii))",
    r"\(\Rightarrow 7p = 28\) (from (i) and (ii))",
    r"\(\Rightarrow p = 4\), \(q = 4\)",
    r"\(\Rightarrow p + 2q = 12\)"))

paper.save()
