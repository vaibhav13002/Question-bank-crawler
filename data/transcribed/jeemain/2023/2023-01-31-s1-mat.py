"""31 Jan 2023 Shift 1, Maths (Q61-Q90), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2023-01-31-s1-mat")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(61, "Relations and Functions",
  p(r"If the domain of the function \(f(x) = \frac{[x]}{1 + x^2}\), where \([x]\) is greatest integer \(\le x\), is \([2, 6)\), then its range is"),
  opts(r"\(\left(\frac{5}{37}, \frac{2}{5}\right]\)",
       r"\(\left(\frac{5}{26}, \frac{2}{5}\right] - \left\lbrace\frac{9}{29}, \frac{27}{109}, \frac{18}{89}, \frac{9}{53}\right\rbrace\)",
       r"\(\left(\frac{5}{26}, \frac{2}{5}\right]\)",
       r"\(\left(\frac{5}{37}, \frac{2}{5}\right] - \left\lbrace\frac{9}{29}, \frac{27}{109}, \frac{18}{89}, \frac{9}{53}\right\rbrace\)"),
  ["A"],
  p(r"\(y = \frac{[x]}{1 + x^2} = \begin{cases} \frac{2}{1 + x^2} & ; \ 2 \le x < 3 \\ \frac{3}{1 + x^2} & ; \ 3 \le x < 4 \\ \frac{4}{1 + x^2} & ; \ 4 \le x < 5 \\ \frac{5}{1 + x^2} & ; \ 5 \le x < 6 \end{cases}\)",
    r"Since, \(y = \frac{[x]}{1 + x^2}\) is decreasing on each interval.",
    r"for range, \(f(2) = \frac{2}{5} = 0.4\)",
    r"\(f(3) = \frac{3}{10} = 0.3\)",
    r"\(f(4) = \frac{4}{17} = 0.23\)",
    r"\(f(5) = \frac{5}{26} = 0.19\)",
    r"\(\lim_{x \to 6^-} f(x) = \frac{5}{37} = 0.13\) (not attained)",
    r"So range of \(y \in \left(\frac{5}{37}, \frac{2}{5}\right]\)"),
  key='Verified on review (NTA and Resonance: option 1)',
  note="The source prints the domain as [2, 6) (the transcript had [2, 6]); with [2, 6) the pieces (1/5, 2/5], (3/17, 3/10], (2/13, 4/17], (5/37, 5/26] overlap into (5/37, 2/5], option 1. The working's f(6) = 5/37 is corrected to the limit as x approaches 6.")

q(62, "Probability",
  p(r"A bag contains 6 balls. Two balls are drawn from it at random and both are found to be black. The probability that the bag contains at least 5 black balls is"),
  opts(r"\(\frac{2}{7}\)", r"\(\frac{3}{7}\)", r"\(\frac{5}{7}\)", r"\(\frac{5}{6}\)"),
  ["C"],
  p(r"Total possibility = 2B + 4 others",
    "or",
    r"= 3B + 3 others",
    "or",
    "4B + 2 others",
    "or",
    "5B + 1 others",
    "or",
    "6B + 0 others",
    r"Now required probability \(= \frac{\frac{{}^5C_2}{{}^6C_2} + \frac{{}^6C_2}{{}^6C_2}}{\frac{{}^2C_2}{{}^6C_2} + \frac{{}^3C_2}{{}^6C_2} + \frac{{}^4C_2}{{}^6C_2} + \frac{{}^5C_2}{{}^6C_2} + \frac{{}^6C_2}{{}^6C_2}}\)",
    r"\(= \frac{10 + 15}{1 + 3 + 6 + 10 + 15} = \frac{25}{35} = \frac{5}{7}\)"))

at(3)

q(63, "Sequences and Series",
  p(r"If the sum and product of four positive consecutive terms of a G.P. are 126 and 1296, respectively, then the sum of common ratios of all such GPs is"),
  opts(r"\(\frac{9}{2}\)", "3", "7", "14"),
  ["C"],
  p(r"G.P. \(\Rightarrow \frac{a}{r^3}, \frac{a}{r}, ar, ar^3\)",
    r"given : \(\frac{a}{r^3} \cdot \frac{a}{r} \cdot ar \cdot ar^3 = 1296 \Rightarrow a^4 = 1296 \Rightarrow a = 6\)",
    r"and \(\frac{a}{r^3} + \frac{a}{r} + ar + ar^3 = 126 \Rightarrow \frac{1}{r^3} + \frac{1}{r} + r + r^3 = 21\)",
    r"\(\left(r^3 + \frac{1}{r^3}\right) + \left(r + \frac{1}{r}\right) = 21\)",
    r"\(\Rightarrow \left(r + \frac{1}{r}\right)^3 - 3r \cdot \frac{1}{r}\left(r + \frac{1}{r}\right) + \left(r + \frac{1}{r}\right) = 21\)",
    r"\(t^3 - 2t - 21 = 0\)",
    r"\((t - 3)(t^2 + 3t + 7) = 0\), \(t = 3\)",
    r"\(r + \frac{1}{r} = 3\)",
    r"\(r^2 - 3r + 1 = 0 \ \langle^{r_1}_{r_2}\)",
    r"\(\Rightarrow r_1^2 + r_2^2 = 9 - 2 = 7\)"))

q(64, "Continuity and Differentiability",
  p(r"Let \(y = f(x) = \sin^3\left(\frac{\pi}{3}\cos\left(\frac{\pi}{3\sqrt{2}}\left(-4x^3 + 5x^2 + 1\right)^{\frac{3}{2}}\right)\right)\). Then, at \(x = 1\)."),
  opts(r"\(2y' + \sqrt{3}\pi^2 y = 0\)", r"\(\sqrt{2}y' - 3\pi^2 y = 0\)", r"\(2y' + 3\pi^2 y = 0\)", r"\(y' + 3\pi^2 y = 0\)"),
  ["C"],
  p(r"\(y = f(x) = \sin^3\left(\frac{\pi}{3}\cos\left(\frac{\pi}{3\sqrt{2}}(-4x^3 + 5x^2 + 1)^{3/2}\right)\right)\)",
    r"\(\frac{dy}{dx} = 3\sin^2\left(\frac{\pi}{3}\cos\left(\frac{\pi}{3\sqrt{2}}(-4x^3 + 5x^2 + 1)^{3/2}\right)\right) \times \cos\left(\frac{\pi}{3}\cos\left(\frac{\pi}{3\sqrt{2}}(-4x^3 + 5x^2 + 1)^{3/2}\right)\right) \times \frac{\pi}{3}\left(-\sin\left(\frac{\pi}{3\sqrt{2}}(-4x^3 + 5x^2 + 1)^{3/2}\right)\right) \times \frac{\pi}{3\sqrt{2}}\left(\frac{3}{2}(-4x^3 + 5x^2 + 1)^{1/2}\right)(-12x^2 + 10x)\)",
    "at \\(x = 1\\)",
    r"\(y = f(1) = \sin^3\left(\frac{\pi}{3}\cos\left(\frac{\pi}{3\sqrt{2}} \cdot 2\sqrt{2}\right)\right)\)",
    r"\(= \sin^3\left(\frac{\pi}{3}\left(-\frac{1}{2}\right)\right)\)",
    r"\(= \sin^3\left(-\frac{\pi}{6}\right) = \left(-\frac{1}{2}\right)^3 = -\frac{1}{8}\)",
    r"\(\left(\frac{dy}{dx}\right)_{x=1} = 3\left(-\frac{1}{2}\right)^2 \cdot \left(-\frac{\pi}{3}\right)\left(\frac{\sqrt{3}}{2}\right) \cdot \left(\frac{\sqrt{3}}{2}\right) \cdot \frac{\pi}{3\sqrt{2}}\left(\frac{3}{2}\sqrt{2}\right)(-2)\)",
    r"\(= \frac{3}{4} \cdot \frac{\pi}{3} \cdot \frac{3}{4} \cdot \frac{\pi}{2} \cdot 2 = \frac{3\pi^2}{16}\)",
    r"Now (3) \(2y' + 3\pi^2 y = 2\left(\frac{3\pi^2}{16}\right) + 3\pi^2\left(-\frac{1}{8}\right) = \frac{3\pi^2}{8} - \frac{3\pi^2}{8} = 0\)"))

at(4)

q(65, "Complex Numbers and Quadratic Equations",
  p(r"The number of real roots of the equation \(\sqrt{x^2 - 4x + 3} + \sqrt{x^2 - 9} = \sqrt{4x^2 - 14x + 6}\), is :"),
  opts("2", "3", "1", "0"),
  ["C"],
  p(r"\(\sqrt{(x - 1)(x - 3)} + \sqrt{(x - 3)(x + 3)} = \sqrt{2(2x - 1)(x - 3)}\)",
    r"\(x - 3 = 0\) and \(\sqrt{x - 1} + \sqrt{x + 3} = \sqrt{2(2x - 1)}\) ..........(1)",
    r"Squaring both side ; \(x - 1 + x + 3 + 2\sqrt{(x - 1)(x + 3)} = 4x - 2\)",
    r"\(2\sqrt{(x - 1)(x + 3)} = 2x - 4\)",
    r"\(\sqrt{x^2 + 3x - x - 3} = x - 2\)........(2)",
    r"Squaring both side ; \(x^2 + 2x - 3 = x^2 - 4x + 4\)",
    r"\(6x = 7 \Rightarrow x = \frac{7}{6}\)",
    r"At \(x = \frac{7}{6}\) equation (2) positive = negative",
    "Rejected",
    r"\(\therefore\) real root \(x = 3\)"))

at(5)

TT1 = ("<table><tr><th>p</th><th>q</th><th>p⇒q</th><th>~q</th><th>p∧~q</th><th>(p⇒q)∨(p∧~q)</th></tr>"
       "<tr><td>T</td><td>T</td><td>T</td><td>F</td><td>F</td><td>T</td></tr>"
       "<tr><td>T</td><td>F</td><td>F</td><td>T</td><td>T</td><td>T</td></tr>"
       "<tr><td>F</td><td>T</td><td>T</td><td>F</td><td>F</td><td>T</td></tr>"
       "<tr><td>F</td><td>F</td><td>T</td><td>T</td><td>F</td><td>T</td></tr></table>")
TT2 = ("<table><tr><th>~p</th><th>~q</th><th>~p⇒~q</th><th>~p∨q</th><th>((~p)⇒(~q))∧((~p)∨q)</th></tr>"
       "<tr><td>F</td><td>F</td><td>T</td><td>T</td><td>T</td></tr>"
       "<tr><td>F</td><td>T</td><td>T</td><td>F</td><td>F</td></tr>"
       "<tr><td>T</td><td>F</td><td>F</td><td>T</td><td>F</td></tr>"
       "<tr><td>T</td><td>T</td><td>T</td><td>T</td><td>T</td></tr></table>")

q(66, "Sets",
  p(r"(S1) \((p \Rightarrow q) \vee (p \wedge (\sim q))\) is a tautology",
    r"(S2) \(((\sim p) \Rightarrow (\sim q)) \wedge ((\sim p) \vee q)\) is a contradiction.",
    "Then"),
  opts("both (S1) and (S2) are correct", "Only (S2) is correct", "Only (S1) is correct", "both (S1) and (S2) are wrong"),
  ["C"],
  p(TT1, TT2),
  key='Verified on review (NTA key as quoted by Resonance: option 1; Resonance: option 3)',
  note="(S1) is a tautology, but (S2) simplifies to (p v ~q) ^ (~p v q) = p <=> q, which is true when p, q are both true, so it is not a contradiction. Only (S1) is correct, option 3; NTA's (1) is wrong.")

q(67, "Three Dimensional Geometry",
  p(r"Let the shortest distance between the lines \(L : \frac{x - 5}{-2} = \frac{y - \lambda}{0} = \frac{z + \lambda}{1}, \lambda \ge 0\) and \(L1 : x + 1 = y - 1 = 4 - z\) be \(2\sqrt{6}\). If \((\alpha, \beta, \gamma)\) lies on L, then which of the following is NOT possible?"),
  opts(r"\(\alpha + 2\gamma = 24\)", r"\(2\alpha + \gamma = 7\)", r"\(\alpha - 2\gamma = 19\)", r"\(2\alpha - \gamma = 9\)"),
  ["A"],
  p(r"\(\vec{b}_1 \times \vec{b}_2 = \begin{vmatrix} \hat{i} & \hat{j} & \hat{k} \\ -2 & 0 & 1 \\ 1 & 1 & -1 \end{vmatrix} = -\hat{i} - \hat{j} - 2\hat{k}\)",
    r"\(\vec{a}_2 - \vec{a}_1 = 6\hat{i} + (\lambda - 1)\hat{j} + (-\lambda - 4)\hat{k}\)",
    r"\(2\sqrt{6} = \left|\frac{-6 - \lambda + 1 + 2\lambda + 8}{\sqrt{1 + 1 + 4}}\right|\)",
    r"\(|\lambda + 3| = 12 \Rightarrow \lambda = 9, -15\) but \(\lambda \ge 0 \therefore \lambda = 9\)",
    r"\(\alpha = -2k + 5, \gamma = k - \lambda\) where \(k \in R\)",
    r"\(\Rightarrow \alpha + 2\gamma = 5 - 2\lambda = -13\)."))

at(6)

q(68, "Vector Algebra",
  p(r"Let \(\vec{a} = 2\hat{i} + \hat{j} + \hat{k}\) and \(\vec{b}\) and \(\vec{c}\) be two nonzero vectors such that \(|\vec{a} + \vec{b} + \vec{c}| = |\vec{a} + \vec{b} - \vec{c}|\) and \(\vec{b} \cdot \vec{c} = 0\).",
    "Consider the following two statements :",
    r"(A) \(|\vec{a} + \lambda\vec{c}| \ge |\vec{a}|\) for \(\lambda \in R\)",
    r"(B) \(\vec{a}\) and \(\vec{c}\) are always parallel",
    "Then"),
  opts("Both (A) and (B) are correct", "Only (A) is correct", "Only (B) is correct", "Neither (A) nor (B) is correct"),
  ["B"],
  p(r"\(|\vec{a} + \vec{b} + \vec{c}|^2 = |\vec{a} + \vec{b} - \vec{c}|^2\)",
    r"\(4\vec{b} \cdot \vec{c} + 4\vec{a} \cdot \vec{c} = 0 \Rightarrow \vec{a} \cdot \vec{c} = 0\)",
    r"Statement -1 \(|\vec{a} + \lambda\vec{c}|^2 \ge |\vec{a}|^2\)",
    r"\(a^2 + \lambda^2 c^2 + 2\vec{a} \cdot \vec{c}\lambda \ge a^2\)",
    r"\(\lambda^2 c^2 \ge 0\) which is true",
    "Statement -1 is true",
    r"Statement -2 \(\vec{a}\) & \(\vec{c}\) are perpendicular. So, statement 2 is false"))

q(69, "Integrals",
  p(r"Let \(\alpha \in (0, 1)\) and \(\beta = \log_e(1 - \alpha)\). Let \(P_n(x) = x + \frac{x^2}{2} + \frac{x^3}{3} + \ldots + \frac{x^n}{n}, x \in (0, 1)\).",
    r"Then the integral \(\int_0^{\alpha} \frac{t^{50}}{1 - t}dt\) is equal to"),
  opts(r"\(P_{50}(\alpha) - \beta\)", r"\(-(\beta + P_{50}(\alpha))\)", r"\(\beta + P_{50}(\alpha)\)", r"\(\beta - P_{50}(\alpha)\)"),
  ["B"],
  p(r"\(\int_0^{\alpha} t^{50}(1 - t)^{-1}dt\)",
    r"\(= \int_0^{\alpha} t^{50}\left(1 + t + t^2 + \ldots\infty\right)dt = \left(\frac{t^{51}}{51} + \frac{t^{52}}{52} + \ldots\right)_0^{\alpha} = \frac{\alpha^{51}}{51} + \frac{\alpha^{52}}{52} + \ldots\)",
    r"\(= -\ln(1 - \alpha) - P_{50}(\alpha) = -(\beta + P_{50}(\alpha))\)"))

at(7)

q(70, "Matrices",
  p(r"Let \(A = \begin{pmatrix} 1 & 0 & 0 \\ 0 & 4 & -1 \\ 0 & 12 & -3 \end{pmatrix}\). Then the sum of the diagonal elements of the matrix \((A + I)^{11}\) is equal to :"),
  opts("2050", "4094", "6144", "4097"),
  ["D"],
  p(r"\(A^2 = \begin{bmatrix} 1 & 0 & 0 \\ 0 & 4 & -1 \\ 0 & 12 & -3 \end{bmatrix}\begin{bmatrix} 1 & 0 & 0 \\ 0 & 4 & -1 \\ 0 & 12 & -3 \end{bmatrix} = \begin{bmatrix} 1 & 0 & 0 \\ 0 & 4 & -1 \\ 0 & 12 & -3 \end{bmatrix} = A\)",
    r"Now \((A + I)^{11} = {}^{11}C_0 A^{11} + {}^{11}C_1 A^{10} + \ldots + {}^{11}C_{11} I\)",
    r"\(= A({}^{11}C_0 + {}^{11}C_1 + \ldots + {}^{11}C_{10}) + I\)",
    r"\(= A(2^{11} - 1) + I\)",
    r"Trace of \((A + I)^{11}\)",
    r"\(= 2^{11} + 4(2^{11} - 1) + 1 + (-3)(2^{11} - 1) + 1\)",
    r"\(= 2 \times 2^{11} + 1\)",
    r"\(= 2^{12} + 1\)"))

q(71, "Complex Numbers and Quadratic Equations",
  p(r"For all \(z \in C\) on the curve \(C_1 : |z| = 4\), let the locus of the point \(z + \frac{1}{z}\) be the curve \(C_2\). Then :"),
  opts(r"The curve \(C_1\) lies inside \(C_2\)", r"the curves \(C_1\) and \(C_2\) intersect at 4 points", r"the curve \(C_2\) lies inside \(C_1\)", r"the curves \(C_1\) and \(C_2\) intersect at 2 points"),
  ["B"],
  p(r"\(|z| = 4\) is a circle \(x^2 + y^2 = 16\) and \(z + \frac{1}{z}\) is an ellipse \(\frac{x^2}{\left(\frac{17}{4}\right)^2} + \frac{y^2}{\left(\frac{15}{4}\right)^2} = 1\)",
    r"\(\therefore\) the curves \(C_1\) and \(C_2\) intersect at 4 points",
    img(71, 7, (170, 990, 620, 1200), "Circle x^2 + y^2 = 16 and the ellipse centred at the origin, cutting each other at 4 points")))

q(72, "Inverse Trigonometric Functions",
  p(r"If \(\sin^{-1}\frac{\alpha}{17} + \cos^{-1}\frac{4}{5} - \tan^{-1}\frac{77}{36} = 0\), \(0 < \alpha < 13\), then \(\sin^{-1}(\sin\alpha) + \cos^{-1}(\cos\alpha)\) is equal to"),
  opts(r"\(16 - 5\pi\)", "16", "0", r"\(\pi\)"),
  ["D"],
  p(r"\(\sin^{-1}\frac{\alpha}{17} = \tan^{-1}\frac{77}{36} - \cos^{-1}\frac{4}{5}\)",
    r"\(\sin^{-1}\frac{\alpha}{17} = \tan^{-1}\frac{77}{36} - \sin^{-1}\frac{3}{5}\)",
    r"\(\frac{\alpha}{17} = \sin\left(\tan^{-1}\frac{77}{36}\right)\cos\left(\sin^{-1}\frac{3}{5}\right) - \cos\left(\tan^{-1}\frac{77}{36}\right)\sin\left(\sin^{-1}\frac{3}{5}\right)\)",
    r"\(\frac{\alpha}{17} = \frac{77}{85} \times \frac{4}{5} - \frac{36}{85} \cdot \frac{3}{5}\)",
    r"\(= \frac{308 - 108}{425} = \frac{200}{425} = \frac{8}{17}\)",
    r"\(\alpha = 8\)",
    r"Now \(\sin^{-1}\sin\alpha + \cos^{-1}\cos\alpha\)",
    r"\(= \sin^{-1}\sin 8 + \cos^{-1}\cos 8\)",
    r"\(= -8 + 3\pi + 8 - 2\pi\)",
    r"\(= \pi\)"))

at(8)

q(73, "Determinants",
  p("For the system of linear equations",
    r"\(x + y + z = 6\)",
    r"\(\alpha x + \beta y + 7z = 3\)",
    r"\(x + 2y + 3z = 14\),",
    "which of the following is NOT true?"),
  opts(r"If \(\alpha = \beta\) and \(\alpha \ne 7\), then the system has a unique solution",
       r"There is a unique point \((\alpha, \beta)\) on the line \(x + 2y + 18 = 0\) for which the system has infinitely many solutions",
       r"For every point \((\alpha, \beta) \ne (7, 7)\) on the line \(x - 2y + 7 = 0\), the system has infinitely many solutions",
       r"If \(\alpha = \beta = 7\), then the system has no solution"),
  ["C"],
  p(r"\(x + y + z = 6\)",
    r"\(\alpha x + \beta y + 7z = 3\)",
    r"\(x + 2y + 3z = 14\)",
    r"\(\Rightarrow |A| = \begin{vmatrix} 1 & 1 & 1 \\ \alpha & \beta & 7 \\ 1 & 2 & 3 \end{vmatrix} = 2\beta - \alpha - 7\)",
    r"Clearly if \(\alpha = \beta\) and \(\alpha \ne 7\) then \(|A| \ne 0\) so system has a unique solution \(\Rightarrow\) (1) is true",
    r"and \(\alpha = \beta = 7 \Rightarrow |A| = 0\) and system of equations is",
    r"\(x + y + z = 6\) ... (1)",
    r"\(x + y + z = \frac{3}{7}\) ... (2)",
    r"\(x + 2y + 3z = 14\)",
    r"equation (1) and (2) contradict each other so no solution \(\Rightarrow\) (4) is true",
    r"and for every point \((\alpha, \beta) \ne (7, 7)\) on the line \(x - 2y + 7 = 0\), \(|A| \ne 0\) \(\therefore\) (3) is false"))

at(9)

q(74, "Relations and Functions",
  p(r"Let R be a relation on \(N \times N\) defined by \((a, b) R (c, d)\) if and only if \(ad(b - c) = bc(a - d)\). Then R is"),
  opts("transitive but neither reflexive nor symmetric", "symmetric but neither reflexive nor transitive", "symmetric and transitive but not reflexive", "reflexive and symmetric but not transitive"),
  ["B"],
  p(r"\((a, b) R (c, d) \Leftrightarrow \frac{b - c}{bc} = \frac{a - d}{ad}\)",
    r"\(\frac{1}{c} - \frac{1}{b} = \frac{1}{d} - \frac{1}{a}\)",
    r"\(\frac{1}{a} - \frac{1}{b} = \frac{1}{d} - \frac{1}{c}\)",
    r"Reflexive : \((a, b) R (a, b) \Rightarrow \frac{1}{a} - \frac{1}{b} = \frac{1}{b} - \frac{1}{a}\) false \(\therefore\) not Reflexive",
    r"Symmetric : \((a, b) R (c, d) \Rightarrow \frac{1}{a} - \frac{1}{b} = \frac{1}{d} - \frac{1}{c} \Rightarrow \frac{1}{c} - \frac{1}{d} = \frac{1}{b} - \frac{1}{a} \Rightarrow (c, d) R (a, b)\) \(\therefore\) Symmetric",
    r"Transitive : \((a, b) R (c, d) \Rightarrow \frac{1}{a} - \frac{1}{b} = \frac{1}{d} - \frac{1}{c}\)",
    r"\((c, d) R (e, f) \Rightarrow \frac{1}{c} - \frac{1}{d} = \frac{1}{f} - \frac{1}{e}\)",
    r"\(\Rightarrow \frac{1}{a} - \frac{1}{b} = \frac{1}{e} - \frac{1}{f} \ne (a, b) R (e, f)\) \(\therefore\) not Transitive"))

q(75, "Integrals",
  p(r"The value of \(\int_{\pi/3}^{\pi/2} \frac{(2 + 3\sin x)}{\sin x(1 + \cos x)}dx\) is equal to"),
  opts(r"\(\frac{7}{2} - \sqrt{3} - \log_e\sqrt{3}\)", r"\(\frac{10}{3} - \sqrt{3} - \log_e\sqrt{3}\)", r"\(\frac{10}{3} - \sqrt{3} + \log_e\sqrt{3}\)", r"\(-2 + 3\sqrt{3} + \log_e\sqrt{3}\)"),
  ["C"],
  p(r"\(= \int_{\pi/3}^{\pi/2} \frac{2(1 - \cos x)}{\sin x(1 - \cos^2 x)}dx + \int_{\pi/3}^{\pi/2} \frac{3}{1 + \cos x}dx\)",
    r"\(= \int_{\pi/3}^{\pi/2} \frac{2}{\sin^3 x}dx - 2\int_{\pi/3}^{\pi/2} \cot x \cdot \operatorname{cosec}^2 x\,dx + \frac{3}{2}\int_{\pi/3}^{\pi/2} \sec^2\frac{x}{2}dx\)",
    r"\(= 2\int_{\pi/3}^{\pi/2} \sqrt{1 + \cot^2 x} \cdot \operatorname{cosec}^2 x\,dx - 2\int_{\pi/3}^{\pi/2} \cot x \cdot \operatorname{cosec}^2 x\,dx + 3\left[\tan\frac{x}{2}\right]_{\pi/3}^{\pi/2}\)",
    r"Let \(\cot x = t\)",
    r"\(= -2\int_{1/\sqrt{3}}^{0} \sqrt{1 + t^2}\,dt + 2\int_{1/\sqrt{3}}^{0} t\,dt + 3\left[1 - \frac{1}{\sqrt{3}}\right]\)",
    r"\(= 2\left[\frac{t}{2}\sqrt{1 + t^2} + \frac{1}{2}\log\left(t + \sqrt{1 + t^2}\right)\right]_0^{1/\sqrt{3}} - \left[t^2\right]_0^{1/\sqrt{3}} + 3 - \sqrt{3}\)",
    r"\(= \frac{2}{3} + \log\sqrt{3} - \frac{1}{3} + 3 - \sqrt{3} = \frac{10}{3} - \sqrt{3} + \frac{1}{2}\log 3\)"))

at(10)

q(76, "Application of Derivatives",
  p(r"A wire of length 20 m is to be cut into two pieces. A piece of length \(\ell_1\) is bent to make a square of area \(A_1\) and the other piece of length \(\ell_2\) is made into a circle of area \(A_2\). If \(2A_1 + 3A_2\) is minimum then \((\pi\ell_1) : \ell_2\) is equal to :"),
  opts("6:1", "3:1", "4:1", "1:6"),
  ["A"],
  p(r"\(\ell = 4x + 2\pi r\), where \(x\) = side of square and \(r\) = radius of circle",
    r"now let \(2A_1 + 3A_2 = A\)",
    r"\(A = 2x^2 + 3\pi r^2\)",
    r"\(= 2x^2 + 3\pi\left(\frac{\ell - 4x}{2\pi}\right)^2 = 2x^2 + \frac{3}{4\pi}(\ell - 4x)^2\)",
    r"\(\frac{dA}{dx} = 4x - \frac{2 \times 3 \times 4}{4\pi}(\ell - 4x)\)",
    "for maxima minima",
    r"\(\frac{dA}{dx} = 0\)",
    r"\(\therefore x = \frac{2 \times 3}{4\pi}(\ell - 4x)\)",
    r"\(4\pi x = 6\ell - 24x\)",
    r"\(x = \frac{6\ell}{4\pi + 24}\)",
    r"now \(4x = \ell_1 = \frac{6\ell}{\pi + 6}\) also \(\ell_2 = 2\pi r\)",
    r"\(= \ell - 4x = \ell - \frac{6\ell}{\pi + 6} = \frac{\pi\ell + 6\ell - 6\ell}{\pi + 6} = \frac{\pi\ell}{\pi + 6}\)",
    r"now \(\frac{\pi\ell_1}{\ell_2} = \frac{\frac{\pi(6\ell)}{\pi + 6}}{\frac{\pi\ell}{\pi + 6}} = 6\)"),
  note="The question prints the circle's area as '42', which is a misprint of A2 (the working and the quantity 2A1 + 3A2 use A2); entered as A_2.")

at(11)

q(77, "Conic Sections",
  p(r"If the maximum distance of normal to the ellipse \(\frac{x^2}{4} + \frac{y^2}{b^2} = 1, b < 2\), from the origin is 1, then the eccentricity of the ellipse is :"),
  opts(r"\(\frac{\sqrt{3}}{4}\)", r"\(\frac{\sqrt{3}}{2}\)", r"\(\frac{1}{\sqrt{2}}\)", r"\(\frac{1}{2}\)"),
  ["B"],
  p(r"Normal at \((2\cos\theta, b\sin\theta)\) is",
    r"\(2x\sec\theta - by\operatorname{cosec}\theta = 4 - b^2\)",
    r"Now, \(1 = \left(\frac{4 - b^2}{\sqrt{4\sec^2\theta + b^2\operatorname{cosec}^2\theta}}\right)_{\max}\)",
    r"\(1 = \frac{4 - b^2}{2 + b}\)",
    r"\(2 + b = 4 - b^2\)",
    r"\(b^2 + b - 2 = 0\)",
    r"\(b = -2\) or \(1\)",
    r"so \(b = 1\)",
    r"Now \(e = \sqrt{1 - \frac{1}{4}} = \frac{\sqrt{3}}{2}\)"))

q(78, "Differential Equations",
  p(r"Let a differentiable function f satisfy \(f(x) + \int_3^x \frac{f(t)}{t}dt = \sqrt{x + 1}, x \ge 3\). Then \(12f(8)\) is equal to :"),
  opts("19", "17", "1", "34"),
  ["B"],
  p(r"\(f'(x) + \frac{f(x)}{x} = \frac{1}{2\sqrt{x + 1}}\)",
    r"\(\frac{dy}{dx} + \frac{y}{x} = \frac{1}{2\sqrt{x + 1}}\)",
    r"I.F. \(= e^{\int \frac{1}{x}dx} = x\)",
    r"\(y \cdot x = \int x\frac{1}{2\sqrt{x + 1}}dx + c\) put \(x + 1 = t^2, dx = 2t\,dt\)",
    r"\(y \cdot x = \frac{1}{2}\int \frac{(t^2 - 1)2t\,dt}{t} + c\)",
    r"\(y \cdot x = \frac{1}{2}\left(\frac{2}{3}t^3 - 2t\right) + c\)",
    r"\(y \cdot x = \frac{(\sqrt{x + 1})^3}{3} - \sqrt{x + 1} + c\)",
    r"now \(f(3) = 2\)",
    r"\(6 = \frac{(2)^3}{3} - 2 + c\)",
    r"\(8 - \frac{8}{3} = c\)",
    r"\(\frac{16}{3} = c\)",
    r"\(\therefore f(x) = \frac{1}{x}\left(\frac{(\sqrt{x + 1})^3}{3} - (\sqrt{x + 1}) + \frac{16}{3}\right)\)",
    r"\(\therefore 12f(8) = \frac{12}{8}\left(\frac{27}{3} - 3 + \frac{16}{3}\right)\)",
    r"\(= \frac{3}{2}\left(6 + \frac{16}{3}\right) = 17\)"))

at(12)

q(79, "Inverse Trigonometric Functions",
  p(r"Let \(y = f(x)\) represent a parabola with focus \(\left(-\frac{1}{2}, 0\right)\) and directrix \(y = -\frac{1}{2}\). Then \(S = \left\lbrace x \in R : \tan^{-1}\left(\sqrt{f(x)}\right) + \sin^{-1}\left(\sqrt{f(x) + 1}\right) = \frac{\pi}{2}\right\rbrace\) :"),
  opts("is an empty set", "contains exactly one element", "contains exactly two elements", "is an infinite set"),
  ["C"],
  p(r"Equation of parabola \(\sqrt{\left(x + \frac{1}{2}\right)^2 + y^2} = \left|y + \frac{1}{2}\right|\)",
    r"\(x^2 + \frac{1}{4} + x + y^2 = y^2 + \frac{1}{4} + y\)",
    r"\(x^2 + x = y = f(x)\)",
    r"Now \(\tan^{-1}\sqrt{f(x)} + \sin^{-1}\sqrt{f(x) + 1} = \frac{\pi}{2}\)",
    r"\(\cos^{-1}\frac{1}{\sqrt{1 + f(x)}} + \sin^{-1}\sqrt{f(x) + 1} = \frac{\pi}{2}\)",
    r"So \(\sqrt{f(x) + 1} = \frac{1}{\sqrt{1 + f(x)}}\)",
    r"\(f(x) + 1 = 1\)",
    r"\(f(x) = 0 \Rightarrow x = 0, -1\)"))

q(80, "Conic Sections",
  p(r"Let a circle \(C_1\) be obtained on rolling the circle \(x^2 + y^2 - 4x - 6y + 11 = 0\) upwards 4 units on the tangent T to it at the point \((3, 2)\). Let \(C_2\) be the image of \(C_1\) in T. Let A and B be the centers of circles \(C_1\) and \(C_2\) respectively, and M and N be respectively the feet of perpendiculars drawn from A and B on the x-axis. Then the area of the trapezium AMNB is:"),
  opts(r"\(2(2 + \sqrt{2})\)", r"\(2(1 + \sqrt{2})\)", r"\(4(1 + \sqrt{2})\)", r"\(3 + 2\sqrt{2}\)"),
  ["C"],
  p(r"Given circle \(x^2 + y^2 - 4x - 6y + 11 = 0\)",
    r"tangent at the point \((3, 2)\) is",
    r"\(3x + 2y - 2(x + 3) - 3(y + 2) + 11 = 0\)",
    r"\(\Rightarrow x - y = 1\)",
    r"On rolling the given circle \(x^2 + y^2 - 4x - 6y + 11 = 0\) upwards 4 unit on the tangent T : \(x - y - 1 = 0\) (centre of the circle also moving upward 4 unit on T) Hence centre of new circle \(C_1\) is \(\left(2 + 2\sqrt{2}, 3 + 2\sqrt{2}\right)\) and radius remains same \(\sqrt{2}\)",
    r"\(\Rightarrow C_1 : (x - 2 - 2\sqrt{2})^2 + (y - 3 - 2\sqrt{2})^2 = 2\)",
    r"\(C_2\) is imaged \(C_1\) in T \(\Rightarrow\) centre of \(C_2\) is \(\left(4 + 2\sqrt{2}, 1 + 2\sqrt{2}\right)\)",
    img(80, 13, (470, 300, 790, 530), "Circle rolled along the tangent T from the point of contact to C1 with centre A, its image C2 with centre B, and the feet M and N of the perpendiculars from A and B on the x-axis"),
    r"\(\Rightarrow A\left(2 + 2\sqrt{2}, 3 + 2\sqrt{2}\right)\)",
    r"\(B\left(4 + 2\sqrt{2}, 1 + 2\sqrt{2}\right)\)",
    "Feet of perpendicular of from A and B are",
    r"\(M\left(2 + 2\sqrt{2}, 0\right)\)",
    r"\(N\left(4 + 2\sqrt{2}, 0\right)\)",
    r"\(\Rightarrow\) Area of trapezium AMNB",
    r"\(= \frac{1}{2}\left(3 + 2\sqrt{2} + 1 + 2\sqrt{2}\right)(2) = \left(4 + 4\sqrt{2}\right)\)"))

at(13)

q(81, "Binomial Theorem",
  p(r"Let \(\alpha > 0\), be the smallest number such that the expansion of \(\left(x^{\frac{2}{3}} + \frac{2}{x^3}\right)^{30}\) has a term \(\beta x^{-\alpha}\), \(\beta \in \mathbb{N}\). Then \(\alpha\) is equal to ______"),
  [],
  {"value": 2, "tolerance": 0},
  p(r"\(\alpha > 0\), \(\left(x^{2/3} + \frac{2}{x^3}\right)^{30}\)",
    r"\(T_{r+1} = {}^{30}C_r\left(x^{2/3}\right)^{30 - r}\left(\frac{2}{x^3}\right)^r\)",
    r"\(= {}^{30}C_r\,x^{20 - \frac{2r}{3} - 3r}(2)^r\)",
    r"\(= {}^{30}C_r(2)^r\,x^{\frac{60 - 11r}{3}}\), \(0 \le r \le 30\)",
    r"For \(\beta x^{-\alpha}\), \(\alpha > 0\) the smallest value of \(\alpha\) is 2 (for \(r = 6\))",
    r"\(T_7 = {}^{30}C_6(2)^6 x^{-2}\)",
    r"\(\alpha = 2\)"))

at(14)

q(82, "Three Dimensional Geometry",
  p(r"Let \(\theta\) be the angle between the planes \(P_1 : \vec{r} \cdot \left(\hat{i} + \hat{j} + 2\hat{k}\right) = 9\) and \(P_2 : \vec{r} \cdot \left(2\hat{i} - \hat{j} + \hat{k}\right) = 15\). Let L be the line that meets \(P_2\) at the point \((4, -2, 5)\) and makes an angle \(\theta\) with the normal of \(P_2\). If \(\alpha\) is the angle between L and \(P_2\), then \((\tan^2\theta)(\cot^2\alpha)\) is equal to ______."),
  [],
  {"value": 9, "tolerance": 0},
  p(img(82, 14, (170, 285, 520, 580), "Plane P2 with the point (4, -2, 5), its normal, the line L making angle theta = 90 - alpha with the normal, and the angle alpha between L and the plane"),
    r"\(\cos\theta = \frac{\left(\hat{i} + \hat{j} + 2\hat{k}\right)\left(2\hat{i} - \hat{j} + \hat{k}\right)}{6} = \frac{2 - 1 + 2}{6} = \frac{1}{2}\)",
    r"\(\theta = \pi/3 \qquad \alpha = \pi/6\)",
    r"\(\therefore (\tan^2\theta)(\cot^2\alpha) = (3)(3) = 9\)"))

q(83, "Binomial Theorem",
  p(r"The remainder on dividing \(5^{99}\) by 11 is _______"),
  [],
  {"value": 9, "tolerance": 0},
  p(r"\(5^{99} = 625 \times 5^{95}\)",
    r"\(= 625 \times (3124 + 1)^{19}\)",
    r"\(= 625 \times (11\lambda + 1)^{19}\)",
    r"Remainder = 625 or 9"))

q(84, "Sequences and Series",
  p(r"Let \(a_1, a_2, \ldots, a_n\) be in A.P. If \(a_5 = 2a_7\) and \(a_{11} = 18\), then \(12\left(\frac{1}{\sqrt{a_{10}} + \sqrt{a_{11}}} + \frac{1}{\sqrt{a_{11}} + \sqrt{a_{12}}} + \ldots + \frac{1}{\sqrt{a_{17}} + \sqrt{a_{18}}}\right)\) is equal to _____."),
  [],
  {"value": 8, "tolerance": 0},
  p(r"Given \(a + 4d = 2(a + 6d)\)",
    r"\(a + 8d = 0\) .........(1)",
    r"and \(a_{11} = 18 \Rightarrow a + 10d = 18\) .........(2)",
    r"From (1) and (2)",
    r"\(-8d + 10d = 18 \Rightarrow d = 9\) and \(a = -72\)",
    r"\(a_{10} = a + 9d = -72 + 81 = 9\)",
    r"\(a_{18} = a + 17d = -72 + 153 = 81\)",
    "Now",
    r"\(12\left[\frac{1}{\sqrt{a_{10}} + \sqrt{a_{11}}} + \frac{1}{\sqrt{a_{11}} + \sqrt{a_{12}}} + \ldots + \frac{1}{\sqrt{a_{17}} + \sqrt{a_{18}}}\right]\)",
    r"\(12\left[\frac{\sqrt{a_{10}} - \sqrt{a_{11}}}{-d} + \frac{\sqrt{a_{11}} - \sqrt{a_{12}}}{-d} + \ldots + \frac{\sqrt{a_{17}} - \sqrt{a_{18}}}{-d}\right]\)",
    r"\(12\left[\frac{\sqrt{a_{10}} - \sqrt{a_{18}}}{-d}\right] = 12\left[\frac{3 - 9}{-9}\right] = 12 \times \frac{6}{9} = 8\)"))

at(15)

q(85, "Statistics",
  p("If the variance of the frequency distribution.",
    "<table><tr><td>x<sub>i</sub></td><td>2</td><td>3</td><td>4</td><td>5</td><td>6</td><td>7</td><td>8</td></tr>"
    r"<tr><td>Frequency f<sub>i</sub></td><td>3</td><td>6</td><td>16</td><td>\(\alpha\)</td><td>9</td><td>5</td><td>6</td></tr></table>",
    r"is 3, then \(\alpha\) is equal to _____."),
  [],
  {"value": 5, "tolerance": 0},
  p("<table><tr><th>x<sub>i</sub></th><th>f<sub>i</sub></th><th>d<sub>i</sub> = x<sub>i</sub> − 5</th><th>f<sub>i</sub>d<sub>i</sub><sup>2</sup></th><th>f<sub>i</sub>d<sub>i</sub></th></tr>"
    r"<tr><td>2</td><td>3</td><td>\(-3\)</td><td>27</td><td>\(-9\)</td></tr>"
    r"<tr><td>3</td><td>6</td><td>\(-2\)</td><td>24</td><td>\(-12\)</td></tr>"
    r"<tr><td>4</td><td>16</td><td>\(-1\)</td><td>16</td><td>\(-16\)</td></tr>"
    r"<tr><td>5</td><td>\(\alpha\)</td><td>0</td><td>0</td><td>0</td></tr>"
    r"<tr><td>6</td><td>9</td><td>1</td><td>9</td><td>9</td></tr>"
    r"<tr><td>7</td><td>5</td><td>2</td><td>20</td><td>10</td></tr>"
    r"<tr><td>8</td><td>6</td><td>3</td><td>54</td><td>18</td></tr></table>",
    r"\(\sigma_x^2 = \sigma_d^2 = \frac{\sum f_i d_i^2}{\sum f_i} - \left(\frac{\sum f_i d_i}{\sum f_i}\right)^2\)",
    r"\(= \frac{150}{45 + \alpha} - 0 = 3\)",
    r"\(\Rightarrow 150 = 135 + 3\alpha\)",
    r"\(\Rightarrow 3\alpha = 15 \Rightarrow \alpha = 5\)"))

q(86, "Vector Algebra",
  p(r"Let \(\vec{a}\) and \(\vec{b}\) be two vector such that \(|\vec{a}| = \sqrt{14}, |\vec{b}| = \sqrt{6}\) and \(|\vec{a} \times \vec{b}| = \sqrt{48}\). Then \(\left(\vec{a} \cdot \vec{b}\right)^2\) is equal to ______."),
  [],
  {"value": 36, "tolerance": 0},
  p(r"\(\left(\vec{a} \cdot \vec{b}\right)^2 + \left(\vec{a} \times \vec{b}\right)^2 = |\vec{a}|^2|\vec{b}|^2\)",
    r"\(\left(\vec{a} \cdot \vec{b}\right)^2 + 48 = 14 \times 6\)",
    r"\(\left(\vec{a} \cdot \vec{b}\right)^2 = 84 - 48 = 36\)"))

at(16)

q(87, "Three Dimensional Geometry",
  p(r"Let the line \(L : \frac{x - 1}{2} = \frac{y + 1}{-1} = \frac{z - 3}{1}\) intersect the plane \(2x + y + 3z = 16\) at the point P. Let the point Q be the foot of perpendicular from the point \(R(1, -1, -3)\) on the line L. If \(\alpha\) is the area of triangle PQR, then \(\alpha^2\) is equal to"),
  [],
  {"value": 180, "tolerance": 0},
  p(r"Any point on L \(((2\lambda + 1), (-\lambda - 1), (\lambda + 3))\) lies on plane",
    r"\(\therefore 2(2\lambda + 1) + (-\lambda - 1) + 3(\lambda + 3) = 16\)",
    r"\(6\lambda + 10 = 16 \Rightarrow \lambda = 1\)",
    r"\(\therefore P = (3, -2, 4)\)",
    r"DR of QR \((2\lambda, -\lambda, \lambda + 6)\)",
    r"DR of L \(= (2, -1, 1)\)",
    r"\(\because QR \perp L\) \(\therefore 4\lambda + \lambda + \lambda + 6 = 0\)",
    r"\(6\lambda + 6 = 0 \Rightarrow \lambda = -1\)",
    r"\(Q = (-1, 0, 2)\)",
    r"\(\overrightarrow{QR} = 2\hat{i} - \hat{j} - 5\hat{k}\)",
    r"\(\overrightarrow{QP} = 4\hat{i} - 2\hat{j} + 2\hat{k}\)",
    r"\(\overrightarrow{QR} \times \overrightarrow{QP} = -12\hat{i} - 24\hat{j}\)",
    r"Area \(\alpha = \frac{1}{2}\left|\overrightarrow{QR} \times \overrightarrow{QP}\right|\)",
    r"\(\alpha = \frac{1}{2}\sqrt{144 + 576}\)",
    r"\(\alpha^2 = 180\)"))

q(88, "Permutations and Combinations",
  p(r"Let 5 digit numbers be constructed using the digits 0, 2, 3, 4, 7, 9 with repetition allowed, and are arranged in ascending order with serial numbers. Then the serial number of the number 42923 is__________"),
  [],
  {"value": 2997, "tolerance": 0},
  p(r"Number starting with 2 &3 \(= 2 \times 6^4\)",
    r"Number starting with 40 \(= 6^3\)",
    r"Number starting with 420, 422, 423, 424, 427 \(= 5 \times 6^2\)",
    r"Similarly starting with 4290 \(= 6\)",
    r"Total \(= 2 \times 6^4 + 6^3 + 5 \times 6^2 + 6 + 3 = 2997\)"))

at(17)

q(89, "Sequences and Series",
  p(r"Number of 4-digit numbers that are less than or equal to 2800 and either divisible by 3 or by 11, is equal to__________"),
  [],
  {"value": 710, "tolerance": 0},
  p(r"Number divisible by 3: 1002, 1005.......... 2799",
    r"\(T_n = 1002 + (n - 1)3 = 2799\)",
    r"\(n(3) = 600\)",
    r"Number Divisible by 11: \(n(11) = 164\)",
    r"Number Divisible by 33: \(n(33) = 54\)",
    r"Total number \(= n(3) + n(11) - n(33) = 600 + 164 - 54 = 710\)"))

q(90, "Application of Integrals",
  p(r"Let \(x \in R\), \(f(x) = \frac{x + |x|}{2}\) and \(g(x) = \begin{cases} x, & x < 0 \\ x^2 & x \ge 0 \end{cases}\)",
    r"Then area bounded by the curve \(y = (f \circ g)(x)\) and the line \(y = 0\), \(2y - x = 15\) is equal to _____."),
  [],
  {"value": 72, "tolerance": 0},
  p(r"\(f(x) = \frac{x + |x|}{2} = \begin{cases} x & x \ge 0 \\ 0 & x < 0 \end{cases}\)",
    r"\(g(x) = \begin{cases} x^2 & x \ge 0 \\ x & x < 0 \end{cases}\)",
    r"\(f \circ g(x) = f[g(x)] = \begin{cases} g(x) & g(x) \ge 0 \\ 0 & g(x) < 0 \end{cases}\)",
    r"curve \(f \circ g(x) = \begin{cases} x^2 & x \ge 0 \\ 0 & x < 0 \end{cases}\)",
    r"line \(2y - x = 15\)",
    img(90, 17, (680, 930, 960, 1170), "Region bounded by the parabola y = x^2, the line 2y - x = 15 and the x-axis, with the line meeting the y-axis at (0, 15/2)"),
    r"bounded area \(A = \int_0^3\left(\frac{x + 15}{2} - x^2\right)dx + \frac{1}{2} \times \frac{15}{2} \times 15\)",
    r"\(\left.\frac{x^2}{4} + \frac{15x}{2} - \frac{x^3}{3}\right|_0^3 + \frac{225}{4}\)",
    r"\(\frac{9}{4} + \frac{45}{2} - 9 + \frac{225}{4} = \frac{99 - 36 + 225}{4}\)",
    r"\(= \frac{288}{4} = 72\)"))

paper.save()
