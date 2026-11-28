"""30 Jan 2024 Shift 2, Maths (Q61-Q90), from Career Point's whole-paper questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2024-01-30-s2-mat")
q, img, at = paper.q, paper.img, paper.at

at(19)

q(61, "Continuity and Differentiability",
  p(r"Let \(f : \mathbb{R} - \left\lbrace 0 \right\rbrace \rightarrow \mathbb{R}\) be a function satisfying \(f\left(\frac{x}{y}\right) = \frac{f(x)}{f(y)}\) for all x, y, \(f(y) \neq 0\). If \(f'(1) = 2024\), then"),
  opts(r"\(xf'(x) - 2024 f(x) = 0\)", r"\(xf'(x) - 2023 f(x) = 0\)",
       r"\(xf'(x) + 2024 f(x) = 0\)", r"\(xf'(x) + f(x) = 2024\)"),
  ["A"],
  p(r"\(f\left(\frac{x}{y}\right) = \frac{f(x)}{f(y)}\)",
    r"Put \(x = y = 1\)",
    r"\(f(1) = 1\)",
    r"Now put \(x = 1\)",
    r"\(\Rightarrow f\left(\frac{1}{y}\right) = \frac{1}{f(y)}\)",
    r"\(f(y) = \pm y^n\)",
    r"but \(f(1) = 1 \Rightarrow f(y) = y^n\)",
    r"\(f'(y) = ny^{n-1}\)",
    r"\(f'(1) = n = 2024\)",
    r"\(\therefore f(x) = x^{2024}\)",
    r"\(f'(x) = 2024x^{2023}\)",
    r"\(\Rightarrow xf'(x) = 2024f(x)\)",
    r"\(\Rightarrow xf'(x) - 2024f(x) = 0\)"))

q(62, "Vector Algebra",
  p(r"Let \(\vec{a}\) and \(\vec{b}\) be two vectors such that \(|\vec{b}| = 1\) and \(|\vec{b} \times \vec{a}| = 2\). Then \(\left|(\vec{b} \times \vec{a}) - \vec{b}\right|^2\) is equal to"),
  opts("5", "1", "3", "4"),
  ["A"],
  p(r"\(|\vec{b}| = 1\) and \(|\vec{b} \times \vec{a}| = 2\)",
    r"Now, \(\left|(\vec{b} \times \vec{a}) - \vec{b}\right|^2 = |\vec{b} \times \vec{a}|^2 + |\vec{b}|^2 - 2\vec{b} \cdot (\vec{b} \times \vec{a})\)",
    r"\(= (2)^2 + (1)^2 - 0 = 5\)"))

q(63, "Conic Sections",
  p(r"Let \(A(\alpha, 0)\) and \(B(0, \beta)\) be the points on the line \(5x + 7y = 50\). Let the point P divide the line segment AB internally in the ratio 7 : 3. Let \(3x - 25 = 0\) be a directrix of the ellipse \(E : \frac{x^2}{a^2} + \frac{y^2}{b^2} = 1\) and the corresponding focus be S. If from S, the perpendicular on the x-axis passes through P, then the length of the latus rectum of E is equal to"),
  opts(r"\(\frac{32}{5}\)", r"\(\frac{25}{3}\)", r"\(\frac{32}{9}\)", r"\(\frac{25}{9}\)"),
  ["A"],
  p(r"\(5x + 7y = 50\)",
    r"When \(x = 0\), \(y = \frac{50}{7} \Rightarrow B\left(0, \frac{50}{7}\right)\)",
    r"When \(y = 0\), \(x = 10 \Rightarrow A(10, 0)\)",
    r"\(P = \left(\frac{0 + 3 \times 10}{10}, \frac{7 \times \frac{50}{7} + 0}{10}\right) = (3, 5)\)",
    img(63, 20, (180, 212, 560, 442), "Ellipse with focus S on the x-axis, P(3, 5) vertically above S, and directrix x = 25/3"),
    r"\(ae = 3\)",
    r"\(\frac{a}{e} = \frac{25}{3}\)",
    r"\(\Rightarrow a = 5, b = 4\)",
    r"Length of latus rectum \(= \frac{2b^2}{a} = \frac{32}{5}\)"))

at(20)

q(64, "Integrals",
  p(r"Let \(y = f(x)\) be a thrice differentiable function in \((-5, 5)\). Let the tangents to the curve \(y = f(x)\) at \((1, f(1))\) and \((3, f(3))\) makes angle \(\frac{\pi}{6}\) and \(\frac{\pi}{4}\), respectively with positive x-axis. If \(27\int_1^3 \left((f'(t))^2 + 1\right) f''(t)\,dt = \alpha + \beta\sqrt{3}\), where \(\alpha, \beta\) are integers, then the value of \(\alpha + \beta\) equal"),
  opts("–14", "–16", "36", "26"),
  ["D"],
  p(r"\(f'(1) = \tan\frac{\pi}{6} = \frac{1}{\sqrt{3}}\)",
    r"\(f'(3) = \tan\frac{\pi}{4} = 1\)",
    r"\(I = 27\int_1^3 \left((f'(t))^2 + 1\right) f''(t)\,dt\)",
    r"Let \(f'(t) = u\)",
    r"\(f''(t)dt = du\)",
    r"\(I = 27\int_{\frac{1}{\sqrt{3}}}^{1} \left(u^2 + 1\right) du\)",
    r"\(= 27\left[\frac{u^3}{3} + u\right]_{1/\sqrt{3}}^{1}\)",
    r"\(= 27\left[\frac{1}{3} + 1 - \frac{1}{9\sqrt{3}} - \frac{1}{\sqrt{3}}\right]\)",
    r"\(= 27\left[\frac{4}{3} - \frac{10}{9\sqrt{3}}\right]\)",
    r"\(= \left[36 - \frac{30}{\sqrt{3}}\right] = 36 - 10\sqrt{3}\)",
    r"\(\alpha = 36, \beta = -10\)",
    r"\(\Rightarrow \alpha + \beta = 36 - 10 = 26\)"))

at(21)

q(65, "Continuity and Differentiability",
  p(r"Let a and b be real constants such that the function f defined by \(f(x) = \begin{cases} x^2 + 3x + a, & x \leq 1 \\ bx + 2, & x \gt 1 \end{cases}\) be differentiable on \(\mathbb{R}\). Then, the value of \(\int_{-2}^{2} f(x)\,dx\) equals"),
  opts(r"\(\frac{15}{6}\)", "17", "21", r"\(\frac{19}{6}\)"),
  ["B"],
  p("Given function",
    r"\(f(x) = \begin{cases} x^2 + 3x + a, & x \leq 1 \\ bx + 2, & x \gt 1 \end{cases}\) is differentiable on \(\mathbb{R}\)",
    r"\(\therefore\) f(x) is continuous at \(x = 1\),",
    r"\(\Rightarrow f(1) = \lim_{x \to 1^+} f(x)\)",
    r"\(\Rightarrow a + 4 = b + 2\)",
    r"\(\Rightarrow -a + b = 2\) ....(1)",
    r"also, \(f'(x) = \begin{cases} 2x + 3, & x \leq 1 \\ b, & x \gt 1 \end{cases}\)",
    r"\(\because\) f is differentiable at \(x = 1\)",
    r"\(\Rightarrow b = 5\)",
    r"\(\therefore\) from equation (1), \(a = 3\)",
    r"\(\therefore \int_{-2}^{2} f(x)\,dx = \int_{-2}^{1} (x^2 + 3x + 3)\,dx + \int_{1}^{2} (5x + 2)\,dx\)",
    r"\(= \left[\frac{x^3}{3} + \frac{3x^2}{2} + 3x\right]_{-2}^{1} + \left[\frac{5x^2}{2} + 2x\right]_{1}^{2}\)",
    r"\(= 6 + \frac{3}{2} + 12 - \frac{5}{2}\)",
    r"\(= 18 - 1 = 17\)"))

q(66, "Relations and Functions",
  p(r"If the domain of the function \(f(x) = \log_e\left(\frac{2x + 3}{4x^2 + x - 3}\right) + \cos^{-1}\left(\frac{2x - 1}{x + 2}\right)\) is \((\alpha, \beta]\), then the value of \(5\beta - 4\alpha\) is equal to"),
  opts("10", "11", "12", "9"),
  ["C"],
  p("Given function,",
    r"\(f(x) = \log_e\left(\frac{2x + 3}{4x^2 + x - 3}\right) + \cos^{-1}\left(\frac{2x - 1}{x + 2}\right)\)",
    r"Clearly, \(\frac{2x + 3}{4x^2 + x - 3} \gt 0\)",
    r"\(\Rightarrow \frac{2x + 3}{(4x - 3)(x + 1)} \gt 0\)",
    r"Sign scheme: \(-\) on \(\left(-\infty, -\frac{3}{2}\right)\), \(+\) on \(\left(-\frac{3}{2}, -1\right)\), \(-\) on \(\left(-1, \frac{3}{4}\right)\), \(+\) on \(\left(\frac{3}{4}, \infty\right)\)",
    r"\(\therefore x \in \left(\frac{-3}{2}, -1\right) \cup \left(\frac{3}{4}, \infty\right)\)",
    r"Also, \(-1 \leq \frac{2x - 1}{x + 2} \leq 1\)",
    r"\(\Rightarrow \frac{2x - 1}{x + 2} + 1 \geq 0 \Rightarrow \frac{3x + 1}{x + 2} \geq 0\) and \(\frac{2x - 1}{x + 2} - 1 \leq 0 \Rightarrow \frac{x - 3}{x + 2} \leq 0\)",
    r"Sign schemes: \(\frac{3x + 1}{x + 2}\): \(+\), \(-\), \(+\) about \(-2\) and \(-\frac{1}{3}\); \(\frac{x - 3}{x + 2}\): \(+\), \(-\), \(+\) about \(-2\) and 3",
    r"\(\therefore x \in (-\infty, -2) \cup \left[-\frac{1}{3}, \infty\right)\) and \(x \in (-2, 3]\)",
    r"\(\therefore x \in \left(\frac{3}{4}, 3\right] \equiv (\alpha, \beta]\)",
    r"\(\therefore 5\beta - 4\alpha = 15 - 3 = 12\)"))

at(22)

q(67, "Vector Algebra",
  p(r"Let \(\vec{a} = \hat{i} + \alpha\hat{j} + \beta\hat{k}\), \(\alpha, \beta \in \mathbb{R}\). Let a vector \(\vec{b}\) be such that the angle between \(\vec{a}\) and \(\vec{b}\) is \(\frac{\pi}{4}\) and \(|\vec{b}|^2 = 6\). If \(\vec{a} \cdot \vec{b} = 3\sqrt{2}\), then the value of \((\alpha^2 + \beta^2)\,|\vec{a} \times \vec{b}|^2\) is"),
  opts("75", "85", "90", "95"),
  ["C"],
  p(r"\(\vec{a} \cdot \vec{b} = 3\sqrt{2}\)",
    r"\(|\vec{a}||\vec{b}|\cos\frac{\pi}{4} = 3\sqrt{2}\)",
    r"\(|\vec{a}|\sqrt{6} \cdot \frac{1}{\sqrt{2}} = 3\sqrt{2}\)",
    r"\(|\vec{a}| = \sqrt{6} = \sqrt{1 + \alpha^2 + \beta^2}\)",
    r"\(\alpha^2 + \beta^2 = 5\)",
    r"\(|\vec{a} \times \vec{b}|^2 = |\vec{a}|^2|\vec{b}|^2\sin^2\frac{\pi}{4}\)",
    r"\(= 6 \times 6 \times \frac{1}{2} = 18\)",
    r"So, \((\alpha^2 + \beta^2)|\vec{a} \times \vec{b}|^2 = 5 \times 18 = 90\)"))

q(68, "Integrals",
  p(r"Let \(f : \mathbb{R} \rightarrow \mathbb{R}\) be a function defined by \(f(x) = \frac{x}{(1 + x^4)^{1/4}}\), and \(g(x) = f(f(f(f(x))))\). Then \(18\int_0^{\sqrt{2\sqrt{5}}} x^2 g(x)\,dx\) is equal to"),
  opts("33", "39", "36", "42"),
  ["B"],
  p(r"\(f(x) = \frac{x}{(1 + x^4)^{1/4}}\)",
    r"\(f(f(x)) = \frac{x}{(1 + 2x^4)^{\frac{1}{4}}}\)",
    r"\(f(f(f(x))) = \frac{x}{(1 + 3x^4)^{\frac{1}{4}}}\)",
    r"\(\therefore g(x) = f(f(f(f(x)))) = \frac{x}{(1 + 4x^4)^{\frac{1}{4}}}\)",
    r"\(\therefore I = 18\int_0^{\sqrt{2\sqrt{5}}} x^2 g(x)\,dx = 18\int_0^{\sqrt{2\sqrt{5}}} \frac{x^3}{(1 + 4x^4)^{\frac{1}{4}}}\,dx\)",
    r"Put \(1 + 4x^4 = t^4\)",
    r"\(\Rightarrow 16x^3dx = 4t^3dt \Rightarrow 4x^3dx = t^3dt\)",
    r"\(\therefore I = 18\int_1^3 \frac{t^2}{4}\,dt\)",
    r"\(= 18\left(\frac{1}{12}(3^3 - 1^3)\right) = \frac{13}{6} \times 18 = 39\)"))

at(23)

q(69, "Complex Numbers and Quadratic Equations",
  p(r"If z is a complex number, then the number of common roots of the equations \(z^{1985} + z^{100} + 1 = 0\) and \(z^3 + 2z^2 + 2z + 1 = 0\), is equal to"),
  opts("2", "1", "0", "3"),
  ["A"],
  p(r"Given \(z^{1985} + z^{100} + 1 = 0\) and",
    r"\(z^3 + 2z^2 + 2z + 1 = 0\)",
    r"\((z + 1)(z^2 + z + 1) = 0\)",
    r"\(z = -1, \omega, \omega^2\)",
    r"but '–1' not satisfies \(z^{1985} + z^{100} + 1 = 0\)",
    r"So the roots of \(z^{1985} + z^{100} + 1 = 0\) be \(\omega\) & \(\omega^2\).",
    r"\(\therefore \omega\) and \(\omega^2\) are common solutions (where \(\omega\) is cube root of unity)",
    r"\(\therefore\) 2 solutions",
    "Option (1) is correct."))

q(70, "Matrices",
  p(r"Let \(R = \begin{pmatrix} x & 0 & 0 \\ 0 & y & 0 \\ 0 & 0 & z \end{pmatrix}\) be a non-zero 3 × 3 matrix, where \(x\sin\theta = y\sin\left(\theta + \frac{2\pi}{3}\right) = z\sin\left(\theta + \frac{4\pi}{3}\right) \neq 0\), \(\theta \in (0, 2\pi)\). For a square matrix M, let trace (M) denote the sum of all the diagonals entries of M. Then, among the statements:",
    "(I) Trace (R) = 0",
    "(II) If trace (adj(adj(R)) = 0, then R has exactly one non-zero entry."),
  opts("Only (II) is true", "Only (I) is true", "Both (I) and (II) are true", "Neither (I) nor (II) is true"),
  ["D"],
  p(r"\(x\sin\theta = y\sin\left(\theta + \frac{2\pi}{3}\right) = z\sin\left(\theta + \frac{4\pi}{3}\right) \neq 0\),",
    r"\(\therefore y = \frac{x\sin\theta}{\sin\left(\theta + \frac{2\pi}{3}\right)}, z = \frac{x\sin\theta}{\sin\left(\theta + \frac{4\pi}{3}\right)}\)",
    r"\(\therefore x + y + z = \frac{-3x}{4\sin\left(\theta + \frac{2\pi}{3}\right)\sin\left(\theta + \frac{4\pi}{3}\right)} \neq 0\)",
    r"\(\Rightarrow\) statement 1 is wrong.",
    r"\(R = \begin{bmatrix} x & 0 & 0 \\ 0 & y & 0 \\ 0 & 0 & z \end{bmatrix}\)",
    r"\(\text{adj}R = \begin{bmatrix} yz & 0 & 0 \\ 0 & xz & 0 \\ 0 & 0 & xy \end{bmatrix}\)",
    r"\(\text{adj}(\text{adj}R) = \begin{bmatrix} x^2yz & 0 & 0 \\ 0 & y^2xz & 0 \\ 0 & 0 & z^2xy \end{bmatrix}\)",
    r"\(\therefore\) Trace \((\text{adj}(\text{adj}R)) = xyz(x + y + z) \neq 0\)",
    "Statement (2) is wrong",
    r"\(\therefore\) Option (4) is correct."),
  note="Checked: x, y, z are all non-zero and x + y + z ≠ 0, so trace(R) ≠ 0 and trace(adj(adj R)) = xyz(x + y + z) ≠ 0; key (4) as printed.")

at(24)

q(71, "Probability",
  p("Bag A contains 3 white, 7 red balls and Bag B contains 3 white, 2 red balls. One bag is selected at random and a ball is drawn from it. The probability of drawing the ball from the bag A, if the ball drawn is white, is"),
  opts(r"\(\frac{1}{3}\)", r"\(\frac{1}{4}\)", r"\(\frac{1}{9}\)", r"\(\frac{3}{10}\)"),
  ["A"],
  p("Bag A contains 3 white, 7 red balls",
    "Bag B contains 3 white, 2 red balls",
    "Given, drawn ball is white",
    "So, probability that ball has drawn from bag A",
    r"\(= \frac{\frac{1}{2} \times \frac{3}{10}}{\frac{1}{2} \times \frac{3}{10} + \frac{1}{2} \times \frac{3}{5}}\)",
    r"\(= \frac{\frac{3}{20}}{\frac{3}{20} + \frac{3}{10}} = \frac{\frac{3}{20}}{\frac{3 + 6}{20}} = \frac{3}{9} = \frac{1}{3}\)"))

at(25)

q(72, "Three Dimensional Geometry",
  p(r"Let \(L_1 : \vec{r} = (\hat{i} - \hat{j} + 2\hat{k}) + \lambda(\hat{i} - \hat{j} + 2\hat{k})\), \(\lambda \in \mathbb{R}\),",
    r"\(L_2 : \vec{r} = (\hat{j} - \hat{k}) + \mu(3\hat{i} + \hat{j} + p\hat{k})\), \(\mu \in \mathbb{R}\), and",
    r"\(L_3 : \vec{r} = \delta(\ell\hat{i} + m\hat{j} + n\hat{k})\), \(\delta \in \mathbb{R}\) be three lines such that \(L_1\) is perpendicular to \(L_2\) and \(L_3\) is perpendicular to both \(L_1\) and \(L_2\). Then the point which lies on \(L_3\) is"),
  opts("(–1, 7, 4)", "(1, –7, 4)", "(1, 7, –4)", "(–1, –7, 4)"),
  ["A"],
  p(r"\(L_1 : \vec{r} = (\hat{i} - \hat{j} + 2\hat{k}) + \lambda(\hat{i} - \hat{j} + 2\hat{k})\)",
    r"\(L_2 : \vec{r} = (\hat{j} - \hat{k}) + \mu(3\hat{i} + \hat{j} + p\hat{k})\)",
    r"\(L_3 : \vec{r} = \delta(\ell\hat{i} + m\hat{j} + n\hat{k})\)",
    r"\(L_1 \perp L_2\)",
    r"\(3 - 1 + 2p = 0\)",
    r"\(\Rightarrow p = -1\)",
    r"\(L_3 \perp L_1 \Rightarrow \ell - m + 2n = 0\) .....(1)",
    r"\(L_2 \perp L_3 \Rightarrow 3\ell + m + np = 0\)",
    r"\(3\ell + m - n = 0\) .....(2)",
    "So, we need to check point which satisfy both equations",
    r"(–1, 7, 4) satisfies the line \(L_3\)"))

q(73, "Determinants",
  p(r"Consider the system of linear equations",
    r"\(x + y + z = 5\), \(x + 2y + \lambda^2 z = 9\), \(x + 3y + \lambda z = \mu\), where \(\lambda, \mu \in \mathbb{R}\). Then, which of the following statement is <strong>NOT</strong> correct?"),
  opts(r"System has unique solution if \(\lambda \neq 1\) and \(\mu \neq 13\)",
       r"System is inconsistent if \(\lambda = 1\) and \(\mu \neq 13\)",
       r"System has infinite number of solutions if \(\lambda = 1\) and \(\mu = 13\)",
       r"System is consistent if \(\lambda \neq 1\) and \(\mu = 13\)"),
  ["A"],
  p(r"Given equation: \(x + y + z = 5\)",
    r"\(x + 2y + \lambda^2 z = 9\)",
    r"\(x + 3y + \lambda z = \mu\)",
    r"\(\Delta = \begin{vmatrix} 1 & 1 & 1 \\ 1 & 2 & \lambda^2 \\ 1 & 3 & \lambda \end{vmatrix}\)",
    r"\(= -(2\lambda + 1)(\lambda - 1)\)",
    r"For \(\lambda = \frac{-1}{2}\) the equation reduces to",
    r"\(x + y + z = 5\) ...(i)",
    r"\(4x + 8y + z = 36\) ...(ii)",
    r"\(2x + 6y - z = 2\mu\) ...(iii)",
    r"Taking \(z = k\) in (i) and (ii) and solving for x and y",
    r"gives \(x = 1 - \frac{7k}{4}\) and \(y = 4 + \frac{3k}{4}\)",
    r"Putting in (iii) gives \(\mu = 13\)",
    r"Hence, for \(\lambda = \frac{-1}{2}\) \((\lambda \neq 1)\) & \(\mu \neq 13\)",
    "The system of equation has no solution.",
    "Hence, statement given in option (1) is not correct."))

at(26)

q(74, "Application of Derivatives",
  p(r"Let \(f(x) = (x + 3)^2(x - 2)^3\), \(x \in [-4, 4]\). If M and m are the maximum and minimum values of f, respectively in \([-4, 4]\), then the value of \(M - m\) is"),
  opts("108", "608", "600", "392"),
  ["B"],
  p(r"\(f(x) = (x + 3)^2(x - 2)^3 \ \forall x \in [-4, 4]\)",
    r"\(f'(x) = 5(x - 2)^2(x + 1)(x + 3)\)",
    r"Sign variation of \(f'(x)\) on \(x \in [-4, 4]\): \(+\) on \((-4, -3)\), \(-\) on \((-3, -1)\), \(+\) on \((-1, 2)\), \(+\) on \((2, 4)\)",
    "By first derivative test",
    "Points of local minimum are",
    r"\(x = -4\) and \(x = -1\)",
    r"\(f(-4) = -216\) and \(f(-1) = -108\)",
    "Points of local maximum are",
    r"\(x = -3\) and \(x = 4\)",
    r"\(f(-3) = 0\) and \(f(4) = 392\)",
    r"Hence, \(M = 392\) and \(m = -216\)",
    r"\(M - m = 608\)"))

q(75, "Straight Lines",
  p(r"If \(x^2 - y^2 + 2hxy + 2gx + 2fy + c = 0\) is the locus of a point, which moves such that it is always equidistant from the lines \(x + 2y + 7 = 0\) and \(2x - y + 8 = 0\), then the value of \(g + c + h - f\) equals"),
  opts("29", "8", "14", "6"),
  ["C"],
  p(r"Locus of the point which moves equidistant from given lines \(x + 2y + 7 = 0\) and \(2x - y + 8 = 0\)",
    r"\(\left(\frac{x + 2y + 7}{\sqrt{1^2 + 2^2}}\right)^2 = \left(\frac{2x - y + 8}{\sqrt{2^2 + 1^2}}\right)^2\)",
    "On simplifying",
    r"\(x^2 - y^2 + \left(-\frac{8}{3}\right)xy + \left(\frac{18}{3}\right)x + \left(\frac{-44}{3}\right)y + 5 = 0\)",
    r"Given, \(x^2 - y^2 + 2hxy + 2gx + 2fy + c = 0\)",
    r"Hence, \(h = -\frac{4}{3}, g = \frac{9}{3}, f = \frac{-22}{3}, c = 5\)",
    r"\(\therefore g + c + h - f = 14\)"))

q(76, "Conic Sections",
  p(r"Let P be a point on the hyperbola \(H : \frac{x^2}{9} - \frac{y^2}{4} = 1\), in the first quadrant such that the area of triangle formed by P and the two foci of H is \(2\sqrt{13}\). Then, the square of the distance of P from the origin is"),
  opts("22", "20", "26", "18"),
  ["A"],
  p(img(76, 27, (180, 135, 470, 332), "Hyperbola with foci F1, F2 on the x-axis, origin O and point P(α, β) on the right branch"),
    r"\(e = \sqrt{1 + \frac{4}{9}} = \frac{\sqrt{13}}{3}\)",
    r"\(F_1 = (\sqrt{13}, 0)\)",
    r"\(F_2 = (-\sqrt{13}, 0)\)",
    r"Area of \(\Delta PF_1F_2 = 2\sqrt{13}\)",
    r"\(\Rightarrow \frac{1}{2} \cdot \beta(2\sqrt{13}) = 2\sqrt{13}\)",
    r"\(\Rightarrow \beta = 2\)",
    r"\((\alpha, \beta)\) lie on hyperbola",
    r"\(\Rightarrow \frac{\alpha^2}{9} - 1 = 1 \Rightarrow \alpha = \sqrt{18} = 3\sqrt{2}\)",
    r"\(\Rightarrow (\alpha, \beta) = (3\sqrt{2}, 2)\)",
    r"\((\text{Distance of P from origin})^2 = \left(\sqrt{18 + 4}\right)^2 = 22\)"))

at(27)

q(77, "Sequences and Series",
  p(r"Let a and b be two distinct real numbers. Let 11<sup>th</sup> term of a GP, whose first term is a and third term is b, is equal to p<sup>th</sup> term of another GP, whose first term is a and fifth term is b. Then p is equal to"),
  opts("25", "24", "21", "20"),
  ["C"],
  p(r"G.P first: \(T_1 = a\), \(T_3 = b\)",
    r"\(\Rightarrow T_3 = ar^2 = b\)",
    r"\(\Rightarrow r = \pm\sqrt{\frac{b}{a}}\)",
    r"G.P second: \(T_1' = a\), \(T_5' = b\)",
    r"\(\Rightarrow T_5' = ar_1^4 = b\)",
    r"\(\Rightarrow r_1 = \pm\left(\frac{b}{a}\right)^{\frac{1}{4}}\)",
    r"\(\Rightarrow T_{11} = ar^{10}\)",
    r"\(T_p' = ar_1^{p-1}\)",
    r"\(\Rightarrow T_{11} = T_p' \Rightarrow r^{10} = r_1^{p-1}\)",
    r"\(\Rightarrow \frac{b^5}{a^5} = \left(\frac{b}{a}\right)^{\frac{p-1}{4}} \Rightarrow \frac{p-1}{4} = 5 \Rightarrow p = 21\)"))

at(28)

q(78, "Binomial Theorem",
  p(r"Suppose \(2 - p, p, 2 - \alpha, \alpha\) are the coefficients of four consecutive terms in the expansion of \((1 + x)^n\). Then the value of \(p^2 - \alpha^2 + 6\alpha + 2p\) equals"),
  opts("8", "4", "10", "6"),
  ["A", "B", "C", "D"],
  p(r"Let 4 consecutive terms",
    r"\(\Rightarrow {}^nC_r, {}^nC_{r+1}, {}^nC_{r+2}, {}^nC_{r+3}\)",
    r"\(2 - p = {}^nC_r\), \(p = {}^nC_{r+1}\) and \(2 - \alpha = {}^nC_{r+2}\), \(\alpha = {}^nC_{r+3}\)",
    r"\(\Rightarrow {}^nC_r + {}^nC_{r+1} = 2\)",
    r"Similarly, \({}^nC_{r+2} + {}^nC_{r+3} = 2\)",
    r"\(\Rightarrow {}^{n+1}C_{r+1} = 2\)",
    r"\(\Rightarrow {}^{n+1}C_{r+3} = 2\)",
    r"\(\Rightarrow {}^{n+1}C_{r+1} = {}^{n+1}C_{r+3} \Rightarrow r + 1 = r + 3 \Rightarrow\) absurd",
    r"\(\Rightarrow (r + 1) + (r + 3) = n + 1\)",
    r"\(\Rightarrow n = 2r + 3\)",
    r"\(\Rightarrow {}^{2r+4}C_{r+1} = 2 \Rightarrow\) no such r exists",
    "Data inconsistent"),
  status="BONUS",
  key="Career Point: Bonus (data inconsistent)",
  note="Bonus: nCr + nC(r+1) = 2 forces n + 1 = 2, r = 0, but then nC(r+2) + nC(r+3) = 0 ≠ 2, so no such n exists.")

q(79, "Trigonometric Functions",
  p(r"For \(\alpha, \beta \in \left(0, \frac{\pi}{2}\right)\), let \(3\sin(\alpha + \beta) = 2\sin(\alpha - \beta)\) and a real number k be such that \(\tan\alpha = k\tan\beta\). Then, the value of k is equal to"),
  opts(r"\(\frac{2}{3}\)", "– 5", "5", r"\(-\frac{2}{3}\)"),
  ["A", "B", "C", "D"],
  p(r"\(3\sin(\alpha + \beta) = 2\sin(\alpha - \beta)\)",
    r"\(\frac{\sin(\alpha + \beta)}{\sin(\alpha - \beta)} = \frac{2}{3}\)",
    r"\(\frac{\sin(\alpha + \beta) + \sin(\alpha - \beta)}{\sin(\alpha + \beta) - \sin(\alpha - \beta)} = \frac{2 + 3}{2 - 3}\)",
    r"\(\frac{2\sin\alpha\cos\beta}{2\sin\beta\cos\alpha} = -5\)",
    r"\(\Rightarrow \tan\alpha = -5\tan\beta\)",
    r"Not possible because \(\alpha, \beta \in \left(0, \frac{\pi}{2}\right) \Rightarrow \tan\alpha, \tan\beta \gt 0\)",
    r"\(\Rightarrow\) Data inconsistent"),
  status="BONUS",
  key="Career Point: Bonus (data inconsistent)",
  note="Bonus: the identity gives tan α = −5 tan β (formally k = −5, option 2), which is impossible for α, β in (0, π/2).")

q(80, "Integrals",
  p(r"Let \(f : \mathbb{R} \rightarrow \mathbb{R}\) be defined as \(f(x) = ae^{2x} + be^x + cx\). If \(f(0) = -1\), \(f'(\log_e 2) = 21\) and \(\int_0^{\log_e 4} (f(x) - cx)\,dx = \frac{39}{2}\), then the value of \(|a + b + c|\) equals"),
  opts("12", "16", "10", "8"),
  ["D"],
  p(r"\(f(x) = ae^{2x} + be^x + cx\)",
    r"\(f(0) = a + b = -1\) ...(1)",
    r"\(f'(x) = 2ae^{2x} + be^x + c\)",
    r"\(f'(\ln 2) = 2ae^{\ln 4} + be^{\ln 2} + c\)",
    r"\(= 8a + 2b + c = 21\) ...(2)",
    r"\(\Rightarrow \int_0^{\ln 4} (f(x) - cx)\,dx = \int_0^{\ln 4} (ae^{2x} + be^x)\,dx\)",
    r"\(= \left.\frac{ae^{2x}}{2} + be^x\right|_0^{\ln 4} = \left(\frac{a}{2}(16) + b(4)\right) - \left(\frac{a}{2} + b\right)\)",
    r"\(= 8a + 4b - \frac{a}{2} - b = \frac{15a}{2} + 3b = \frac{39}{2}\)",
    r"\(\Rightarrow 15a + 6b = 39\) ...(3)",
    "Using (1), (2) and (3)",
    r"\(a = 5, b = -6, c = -7 \Rightarrow |a + b + c| = 8\)"))

at(29)

q(81, "Permutations and Combinations",
  p("In an examination of Mathematics paper, there are 20 questions of equal marks and the questions paper is divided into three sections: A, B and C. A student is required to attempt total 15 questions taking at least 4 questions from each section. If section A has 8 questions, section B has 6 questions and section C has 6 questions then the total number of ways a student can select 15 questions is ________."),
  [],
  {"value": 11376, "tolerance": 0},
  p(r"<table><tr><th>A</th><th>B</th><th>C</th><th>No. of ways</th><th>Total</th></tr>"
    r"<tr><td>4</td><td>5</td><td>6</td><td>\({}^8C_4\,{}^6C_5\,{}^6C_6\)</td><td>\(6 \times {}^8C_4\)</td></tr>"
    r"<tr><td>4</td><td>6</td><td>5</td><td>\({}^8C_4\,{}^6C_6\,{}^6C_5\)</td><td>\(6 \times {}^8C_4\)</td></tr>"
    r"<tr><td>7</td><td>4</td><td>4</td><td>\({}^8C_7\,{}^6C_4\,{}^6C_4\)</td><td>\(8 \times (15)^2\)</td></tr>"
    r"<tr><td>6</td><td>5</td><td>4</td><td>\({}^8C_6\,{}^6C_5\,{}^6C_4\)</td><td>\(28 \times 6 \times 15\)</td></tr>"
    r"<tr><td>6</td><td>4</td><td>5</td><td>\({}^8C_6\,{}^6C_4\,{}^6C_5\)</td><td>\(28 \times 15 \times 6\)</td></tr>"
    r"<tr><td>5</td><td>5</td><td>5</td><td>\({}^8C_5\,{}^6C_5\,{}^6C_5\)</td><td>\({}^8C_5 \times 36\)</td></tr>"
    r"<tr><td>5</td><td>6</td><td>4</td><td>\({}^8C_5\,{}^6C_6\,{}^6C_4\)</td><td>\({}^8C_5 \times 15\)</td></tr>"
    r"<tr><td>5</td><td>4</td><td>6</td><td>\({}^8C_5\,{}^6C_4\,{}^6C_6\)</td><td>\({}^8C_5 \times 15\)</td></tr></table>",
    "Total ways of select = 11376"))

q(82, "Complex Numbers and Quadratic Equations",
  p(r"The number of real solution of the equation \(x(x^2 + 3|x| + 5|x - 1| + 6|x - 2|) = 0\) is _____."),
  [],
  {"value": 1, "tolerance": 0},
  p(r"\(x = 0\) and \(x^2 + 3|x| + 5|x - 1| + 6|x - 2| = 0\) (all the terms are positive so no real values)",
    r"only solution \(x = 0\)",
    "No. of solution = 1"))

q(83, "Sequences and Series",
  p(r"Let \(S_n\) be the sum to n-terms of an arithmetic progression 3, 7, 11, ...... If \(40 \lt \left(\frac{6}{n(n + 1)}\sum_{k=1}^{n} S_k\right) \lt 42\), then n equals _____."),
  [],
  {"value": 9, "tolerance": 0},
  p(r"\(S_k = 3 + 7 + 11 + \ldots\) up to k term",
    r"\(= \frac{k}{2}[6 + (k - 1)4] = k(2k + 1)\)",
    r"\(\sum_{k=1}^{n}(2k^2 + k) = \frac{2n(n + 1)(2n + 1)}{6} + \frac{n(n + 1)}{2}\)",
    r"\(40 \lt 2(2n + 1) + 3 \lt 42\)",
    r"\(35 \lt 4n \lt 37\)",
    r"\(8.75 \lt n \lt 9.25\)",
    r"\(\Rightarrow n = 9\)"))

at(30)

q(84, "Application of Integrals",
  p(r"The area of the region enclosed by the parabola \((y - 2)^2 = x - 1\), the line \(x - 2y + 4 = 0\) and the positive coordinate axes is _____."),
  [],
  {"value": 5, "tolerance": 0},
  p(r"Solving \(y - 2 = \frac{x}{2}\) and \((y - 2)^2 = x - 1\)",
    r"We will get \(x = 2, y = 3\)",
    img(84, 30, (470, 500, 755, 715), "Shaded region bounded by the parabola, the line x − 2y + 4 = 0 and the positive axes, with (0, 2) and (0, 3) marked"),
    r"Area \(= \int_0^3 (x_P - x_L)\,dy\)",
    r"\(= \int_0^3 ((y - 2)^2 + 1 - 2y + 4)\,dy\)",
    r"\(\int_0^3 (y - 3)^2\,dy = \left[\frac{(y - 3)^3}{3}\right]_0^3 = 9\)",
    r"\(\therefore\) Required area \(= 9 - \frac{1}{2} \times 4 \times 2 = 5\)"))

q(85, "Relations and Functions",
  p(r"The number of symmetric relations defined on the set \(\left\lbrace 1, 2, 3, 4 \right\rbrace\) which are not reflexive is ______."),
  [],
  {"value": 960, "tolerance": 0},
  p(r"\(A = \left\lbrace 1, 2, 3, 4 \right\rbrace\)",
    r"\(n(A) = 4\)",
    r"Number of symmetric relations \(= 2^{\frac{n^2 + n}{2}} = 2^{10}\) \((\because n = 4)\)",
    r"Number of reflexive and symmetric relations \(= 2^{\frac{n^2 - n}{2}} = 2^6\) \((\because n = 4)\)",
    r"\(\therefore\) Number of relations which is symmetric but not reflexive \(= 2^{10} - 2^6 = 960\)"))

at(31)

q(86, "Binomial Theorem",
  p(r"Let \(\alpha = \sum_{k=0}^{n}\left(\frac{({}^nC_k)^2}{k + 1}\right)\) and \(\beta = \sum_{k=0}^{n-1}\left(\frac{{}^nC_k\,{}^nC_{k+1}}{k + 2}\right)\). If \(5\alpha = 6\beta\), then n equals _____."),
  [],
  {"value": 10, "tolerance": 0},
  p(r"\(\alpha = \sum_{k=0}^{n} \frac{{}^nC_k \cdot {}^nC_k}{k + 1} \times \frac{n + 1}{n + 1}\)",
    r"\(= \frac{1}{n + 1}\sum_{k=0}^{n} {}^{n+1}C_{k+1} \cdot {}^nC_{n-k}\) \(\quad \because \left(\frac{n + 1}{k + 1} \cdot {}^nC_k = {}^{n+1}C_{k+1}\right)\)",
    r"\(\alpha = \frac{1}{n + 1}\,{}^{2n+1}C_{n+1}\)",
    r"\(\beta = \sum_{k=0}^{n-1} \frac{{}^nC_k \cdot {}^nC_{k+1}}{k + 2} \times \frac{n + 1}{n + 1}\)",
    r"\(= \frac{1}{n + 1}\sum_{k=0}^{n-1} {}^nC_{n-k} \cdot {}^{n+1}C_{k+2}\)",
    r"\(= \frac{1}{n + 1}\,{}^{2n+1}C_{n+2}\)",
    r"\(\Rightarrow \frac{\beta}{\alpha} = \frac{{}^{2n+1}C_{n+2}}{{}^{2n+1}C_{n+1}} = \frac{2n + 1 - (n + 2) + 1}{n + 2}\)",
    r"\(\frac{\beta}{\alpha} = \frac{n}{n + 2} = \frac{5}{6}\)",
    r"\(\Rightarrow n = 10\)"))

q(87, "Three Dimensional Geometry",
  p(r"Let a line passing through the point \((-1, 2, 3)\) intersect the lines \(L_1 : \frac{x - 1}{3} = \frac{y - 2}{2} = \frac{z + 1}{-2}\) at \(M(\alpha, \beta, \gamma)\) and \(L_2 : \frac{x + 2}{-3} = \frac{y - 2}{-2} = \frac{z - 1}{4}\) at \(N(a, b, c)\). Then the value of \(\frac{(\alpha + \beta + \gamma)^2}{(a + b + c)^2}\) equals _____."),
  [],
  {"value": 196, "tolerance": 0},
  p(r"\(M \equiv (\alpha, \beta, \gamma) \equiv (3\lambda + 1, 2\lambda + 2, -2\lambda - 1)\)",
    r"\(N \equiv (a, b, c) \equiv (-3t - 2, -2t + 2, 4t + 1)\)",
    r"\(A(-1, 2, 3)\)",
    r"Direction ratios of line passing through \(A(-1, 2, 3)\) are \(3\lambda + 2, 2\lambda, -2\lambda - 4\) or \(-3t - 1, -2t, 4t - 2\)",
    r"\(\Rightarrow \frac{3\lambda + 2}{-3t - 1} = \frac{2\lambda}{-2t} = \frac{-2\lambda - 4}{4t - 2}\)",
    r"\(\Rightarrow \lambda = 4, t = 2\)",
    r"\(\Rightarrow M(13, 10, -9), N(-8, -2, 9)\)",
    r"\(\Rightarrow \left(\frac{\alpha + \beta + \gamma}{a + b + c}\right)^2 = 196\)"))

at(32)

q(88, "Statistics",
  p(r"The variance \(\sigma^2\) of the data",
    r"<table><tr><th>\(x_i\)</th><td>0</td><td>1</td><td>5</td><td>6</td><td>10</td><td>12</td><td>17</td></tr>"
    r"<tr><th>\(f_i\)</th><td>3</td><td>2</td><td>3</td><td>2</td><td>6</td><td>3</td><td>3</td></tr></table>",
    "is ______."),
  [],
  {"value": 29, "tolerance": 0},
  p(r"\(\bar{x} = \frac{3 \times 0 + 2 \times 1 + 3 \times 5 + 2 \times 6 + 6 \times 10 + 3 \times 12 + 3 \times 17}{3 + 2 + 3 + 2 + 6 + 3 + 3}\)",
    r"\(= 8\)",
    r"\(\sigma^2 = \frac{1}{22}\left(3 \times (8 - 0)^2 + 2 \times (8 - 1)^2 + 3 \times (8 - 5)^2 + 2 \times (8 - 6)^2 + 6 \times (8 - 10)^2 + 3 \times (8 - 12)^2 + 3 \times (8 - 17)^2\right)\)",
    r"\(= \frac{1}{22}(640) = 29.09\)"))

q(89, "Conic Sections",
  p(r"Consider two circles \(C_1 : x^2 + y^2 = 25\) and \(C_2 : (x - \alpha)^2 + y^2 = 16\), where \(\alpha \in (5, 9)\). Let the angle between the two radii (one to each circle) drawn from one of the intersection points of \(C_1\) and \(C_2\) be \(\sin^{-1}\left(\frac{\sqrt{63}}{8}\right)\). If the length of common chord of \(C_1\) and \(C_2\) is \(\beta\), then the value of \((\alpha\beta)^2\) equals ______."),
  [],
  {"value": 1575, "tolerance": 0},
  p(img(89, 32, (185, 630, 490, 795), "Circles C1 centred at A(0, 0) with radius 5 and C2 centred at B(α, 0) with radius 4, meeting at P; common chord through M"),
    r"\(\because \sin\theta = \frac{\sqrt{63}}{8}\)",
    r"area of \(\Delta ABP = \frac{1}{2} \times \alpha \times \frac{\beta}{2} = \frac{1}{2} \times 5 \times 4 \times \sin\theta\)",
    r"\(\alpha\beta = 5\sqrt{63} \Rightarrow (\alpha\beta)^2 = 25 \times 63 = 1575\)"))

q(90, "Differential Equations",
  p(r"Let \(Y = Y(X)\) be a curve lying in the first quadrant such that the area enclosed by the line \(Y - y = Y'(x)(X - x)\) and the co-ordinate axes, where (x, y) is any point on the curve, is always \(\frac{-y^2}{2Y'(x)} + 1\), \(Y'(x) \neq 0\). If \(Y(1) = 1\), then \(12Y(2)\) equals _____."),
  [],
  {"value": 20, "tolerance": 0},
  p(img(90, 32, (180, 1120, 615, 1385), "Curve Y = Y(x) with tangent at (x, y) meeting the y-axis at (0, y − xY'(x)) and the x-axis at (x − y/Y'(x), 0)"),
    r"\(\Rightarrow \frac{1}{2}(y - xY'(x))\left(x - \frac{y}{Y'(x)}\right) = -\frac{y^2}{2Y'(x)} + 1\)",
    r"\((y - xY'(x))(xY'(x) - y) = -y^2 + 2Y'(x)\)",
    r"\(yxY'(x) - y^2 - x^2(Y'(x))^2 + xyY'(x) = -y^2 + 2Y'(x)\)",
    r"\(\left(y - x\frac{dy}{dx}\right)\left(x\frac{dy}{dx} - y\right) = -y^2 + 2\frac{dy}{dx}\)",
    r"\(-y^2 - x^2\left(\frac{dy}{dx}\right)^2 + 2xy\left(\frac{dy}{dx}\right) = -y^2 + 2\frac{dy}{dx}\)",
    r"\(-x^2\frac{dy}{dx} + 2xy = 2\)",
    r"\(\Rightarrow \frac{dy}{dx} + \left(-\frac{2}{x}\right)y = \left(-\frac{2}{x^2}\right)\)",
    r"I.F. \(= \frac{1}{x^2}\)",
    r"\(\Rightarrow\) Solution is \(\frac{y}{x^2} = \frac{-2 \cdot x^{-3}}{-3} + c\), \(\because y(1) = 1\)",
    r"\(\Rightarrow c = \frac{1}{3}\)",
    r"\(\frac{y}{x^2} = \frac{2}{3x^3} + \frac{1}{3}\), when \(x = 2\), \(y = 4\left(\frac{1}{12} + \frac{1}{3}\right) = \frac{5}{3}\)",
    r"\(\Rightarrow 12y(2) = 20\)"))

paper.save()
