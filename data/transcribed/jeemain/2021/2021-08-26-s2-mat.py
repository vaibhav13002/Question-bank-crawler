"""26 Aug 2021 Shift 2, Maths (Q1-Q30), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2021-08-26-s2-mat")
q, img, at = paper.q, paper.img, paper.at

NUM = "The PDF numbers this Section B question 1-10 (restarting after Section A); numbered 21-30 here to follow the 20 Section A questions."

at(2)

q(1, "Complex Numbers and Quadratic Equations",
  p(r"If \((\sqrt{3} + i)^{100} = 2^{99}(p + iq)\) then p and q are roots of the equation :"),
  opts(r"\(x^2 + (\sqrt{3} + 1)x + \sqrt{3} = 0\)", r"\(x^2 - (\sqrt{3} + 1)x + \sqrt{3} = 0\)",
       r"\(x^2 + (\sqrt{3} - 1)x - \sqrt{3} = 0\)", r"\(x^2 - (\sqrt{3} - 1)x - \sqrt{3} = 0\)"),
  ["D"],
  p(r"\((\sqrt{3} + i)^{100} = 2^{99}(p + iq)\)",
    r"\(2^{100}\left(\cos\frac{\pi}{6} + i\sin\frac{\pi}{6}\right)^{100} = 2^{99}(p + iq)\)",
    r"\(2^{100}e^{i\frac{50\pi}{3}} = 2^{99}(p + iq)\)",
    r"\(2\left(\cos\frac{50\pi}{3} + i\sin\frac{50\pi}{3}\right) = p + iq\)",
    r"\(2\left(\frac{-1}{2} + \frac{i\sqrt{3}}{2}\right) = p + iq\)",
    r"\(p = -1\ \&\ q = \sqrt{3}\)",
    "p and q Roots of the equation",
    r"\(x^2 - (\sqrt{3} - 1)x - \sqrt{3} = 0\)"))

q(2, "Inverse Trigonometric Functions",
  p(r"If \(\sum_{r=1}^{50}\tan^{-1}\frac{1}{2r^2} = p\), then the value of \(\tan p\) is :"),
  opts(r"\(\frac{101}{102}\)", r"\(\frac{50}{51}\)", "100", r"\(\frac{51}{50}\)"),
  ["B"],
  p(r"\(\tan^{-1}\left(\frac{1}{2r^2}\right) = \tan^{-1}\left(\frac{2}{4r^2}\right)\)",
    r"\(= \tan^{-1}\left(\frac{2}{1 + 4r^2 - 1}\right)\)",
    r"\(= \tan^{-1}\left(\frac{2}{1 + (2r - 1)(2r + 1)}\right)\)",
    r"\(= \tan^{-1}\left(\frac{(2r + 1) - (2r - 1)}{1 + (2r + 1)(2r - 1)}\right)\)",
    r"\(= \tan^{-1}(2r + 1) - \tan^{-1}(2r - 1)\)",
    r"So, \(\sum_{r=1}^{50}\tan^{-1}\left(\frac{1}{2r^2}\right) = \tan^{-1}(3) - \tan^{-1}(1) + \tan^{-1}(5) - \tan^{-1}(3) + \tan^{-1}(7) - \tan^{-1}(5) + \dots + \tan^{-1}(101) - \tan^{-1}(99)\)",
    r"\(= \tan^{-1}(101) - \tan^{-1}(1)\)",
    r"\(= \tan^{-1}\left(\frac{101 - 1}{1 + 101}\right)\)",
    r"\(= \tan^{-1}\left(\frac{100}{102}\right) = P\)",
    r"So, \(\tan P = \frac{100}{102} = \frac{50}{51}\)"))

at(3)

q(3, "Differential Equations",
  p(r"If y (x) be the solution of the differential equation \(2x^2\,dy + (e^y - 2x)\,dx = 0,\ x \gt 0\). If \(y(e) = 1\), then \(y(1)\) is equal to :"),
  opts(r"\(\log_e 2\)", "0", r"\(\log_e(2e)\)", "2"),
  ["A"],
  p(r"\(\frac{dy}{dx} = \frac{-e^y}{2x^2} + \frac{1}{x}\)",
    r"\(\frac{e^{-y}\,dy}{dx} = \frac{+e^y}{x} + \frac{-1}{2x^2}\)",
    r"Let \(e^{-y} = t\) ...................(1)",
    r"\(e^{-y}(-1)\frac{dy}{dx} = \frac{dt}{dx}\)",
    r"\(\frac{dt}{dx} + \frac{t}{x} = \frac{1}{2x^2}\)",
    r"I.F. \(= e^{\int\frac{1}{x}dx} = e^{\ell nx} = x\)",
    r"\(tx = \int\frac{1}{2x^2}\cdot x\,dx + C\)",
    "Using equation (1)",
    r"\(e^{-y}x = \frac{1}{2}\ell nx + C\)",
    r"\(e^{-1}e = \frac{1}{2} + C \Rightarrow C = \frac{1}{2}\)",
    r"\(e^{-y}x = \frac{1}{2}(1 + \ell nx)\)",
    r"Put \(x = 1\) then y is \(\Rightarrow y = \ell n2\)"),
  note=r"In the printed working the second line has \(\frac{+e^y}{x}\); it should be \(\frac{e^{-y}}{x}\) (the next lines are correct). The answer is not affected.")

at(4)

q(4, "Integrals",
  p(r"The value of \(\int_{-\frac{\pi}{2}}^{\frac{\pi}{2}}\left(\frac{1 + \sin^2 x}{1 + \pi^{\sin x}}\right)dx\) is :"),
  opts(r"\(\frac{\pi}{2}\)", r"\(\frac{3\pi}{2}\)", r"\(\frac{5\pi}{4}\)", r"\(\frac{3\pi}{4}\)"),
  ["D"],
  p(r"\(I = \int_a^b f(x)dx\)",
    r"\(f(a + b - x) = f(x)\)",
    r"\(I = \int_{-\frac{\pi}{2}}^{\frac{\pi}{2}}\frac{1 + \sin^2 x}{1 + \pi^{\sin x}}dx\) .......( i)",
    r"\(I = \int_{-\frac{\pi}{2}}^{\frac{\pi}{2}}\frac{1 + \sin^2 x}{1 + \pi^{-\sin x}}dx\) .......( ii)",
    "Add equation (i) and (ii)",
    r"\(2I = \int_{-\frac{\pi}{2}}^{\frac{\pi}{2}}(1 + \sin^2 x)dx\)",
    r"\(2I = \pi + \frac{1}{2}\int_{-\frac{\pi}{2}}^{\frac{\pi}{2}}(1 - \cos 2x)dx\)",
    r"\(2I = \pi + \frac{1}{2}\left[x - \frac{\sin 2x}{2}\right]_{-\frac{\pi}{2}}^{\frac{\pi}{2}}\)",
    r"\(2I = \pi + \frac{1}{2}\pi = \frac{3\pi}{2}\)",
    r"\(\Rightarrow I = \frac{3\pi}{4}\)"))

at(5)

q(5, "Continuity and Differentiability",
  p(r"Let \([t]\) denote the greatest integer less than or equal to t.",
    r"Let \(f(x) = x - [x]\), \(g(x) = 1 - x + [x]\), and \(h(x) = \min\{f(x), g(x)\}\), \(x \in [-2, 2]\). Then h is."),
  opts(r"continuous in \([-2, 2]\) but not differentiable at more than four points in \((-2, 2)\)",
       r"continuous in \([-2, 2]\) but not differentiable at exactly three points in \((-2, 2)\)",
       r"not continuous at exactly four points in \([-2, 2]\)",
       r"not continuous at exactly three points in \([-2, 2]\)"),
  ["A"],
  p(r"\(f(x) = x - [x] = \{x\}\)",
    r"\(g(x) = 1 - x + [x] = 1 - \{x\}\)",
    r"Now, Graph of \(\min\{f(x), g(x)\}\)",
    img(5, 5, (565, 950, 965, 1195), "Graphs of f(x) = {x} and g(x) = 1 - {x} on the interval from -2 to 2: rising and falling straight-line segments crossing between consecutive integers, drawn with dashed verticals at -1, 1 and 2"),
    img(5, 5, (130, 1130, 515, 1288), "Graph of min{f(x), g(x)}: a zigzag of triangles on [-2, 2] touching the x-axis at each integer, with peak height 1/2 midway between integers"),
    r"Clearly graph is continuous in \([-2, 2]\) but non differentiable at 7 points (i.e. greater than 4) in \((-2, 2)\)"),
  note=r"The printed working writes g(x) as 9(x) (a typo for g(x)).")

at(6)

q(6, "Probability",
  p(r"A fair die is tossed until six is obtained on it. Let X be the number required tosses, then the conditional probability \(P(X \ge 5 \mid X \gt 2)\) is :"),
  opts(r"\(\frac{5}{6}\)", r"\(\frac{125}{216}\)", r"\(\frac{25}{36}\)", r"\(\frac{11}{36}\)"),
  ["C"],
  p(r"\(P\left(\frac{X \ge 5}{X \gt 2}\right) = \frac{P(X \ge 5 \cap X \gt 2)}{P(X \gt 2)}\)",
    r"\(= \frac{P(X = 5) + P(X = 6) + P(X = 7) + \dots}{P(X = 3) + P(X = 4) + P(X = 5) + \dots}\)",
    r"\(= \frac{\left(\frac{5}{6}\right)^4\frac{1}{6} + \left(\frac{5}{6}\right)^5\frac{1}{6} + \dots}{\left(\frac{5}{6}\right)^2\cdot\frac{1}{6} + \left(\frac{5}{6}\right)^3\frac{1}{6} + \dots}\)",
    r"\(= \frac{\frac{\left(\frac{5}{6}\right)^4\cdot\frac{1}{6}}{1 - \frac{5}{6}}}{\frac{\left(\frac{5}{6}\right)^2\frac{1}{6}}{1 - \frac{5}{6}}} = \left(\frac{5}{6}\right)^2 = \frac{25}{36}\)"))

q(7, "Inverse Trigonometric Functions",
  p(r"The domain of the function \(\text{cosec}^{-1}\left(\frac{1 + x}{x}\right)\) is :"),
  opts(r"\(\left(-\frac{1}{2}, \infty\right) - \{0\}\)", r"\(\left[-\frac{1}{2}, \infty\right) - \{0\}\)",
       r"\(\left(-1, -\frac{1}{2}\right] \cup (0, \infty)\)", r"\(\left[-\frac{1}{2}, 0\right) \cup [1, \infty)\)"),
  ["B"],
  p(r"\(\frac{1 + x}{x} \le -1\) or \(\frac{1 + x}{x} \ge 1\)",
    r"\(\frac{1 + x + x}{x} \le 0\) or \(\frac{1 + x - x}{x} \ge 0\)",
    r"\(\frac{2x + 1}{x} \le 0\) or \(\frac{1}{x} \ge 0\)",
    r"Sign scheme: \(+\) for \(x \lt -\frac{1}{2}\), \(-\) for \(-\frac{1}{2} \lt x \lt 0\), \(+\) for \(x \gt 0\) (with \(-\frac{1}{2}\) included and 0 excluded) or \(-\) for \(x \lt 0\), \(+\) for \(x \gt 0\) (0 excluded)",
    r"\(x \in \left[\frac{-1}{2}, 0\right)\) or \(x \in (0, \infty)\)",
    r"\(x \in \left[-\frac{1}{2}, \infty\right) - \{0\}\)"))

at(7)

q(8, "Application of Derivatives",
  p(r"The local maximum value of the function \(f(x) = \left(\frac{2}{x}\right)^{x^2}\), \(x \gt 0\), is :"),
  opts(r"\((e)^{\frac{2}{e}}\)", r"\((2\sqrt{e})^{\frac{1}{e}}\)", r"\(\left(\frac{4}{\sqrt{e}}\right)^{\frac{e}{4}}\)", "1"),
  ["A"],
  p(r"\(f'(x) = 0\) for maximum value",
    r"Let \(y = \left(\frac{2}{x}\right)^{x^2}\)",
    r"\(\ell ny = x^2\,\ell n\frac{2}{x}\)",
    r"\(\frac{1}{y}y' = 2x\,\ell n\frac{2}{x} + x^2\cdot\frac{1}{\frac{2}{x}}\times\frac{-2}{x^2}\)",
    r"\(y' = (xy)\left(2\ell n\frac{2}{x} - 1\right)\)",
    r"\(y' = \left(\frac{2}{x}\right)^{x^2}(x)\left(2\ell n\frac{2}{x} - 1\right)\)",
    r"\(2\ell n\frac{2}{x} = 1\)",
    r"\(\left(\frac{2}{x}\right) = e^{\frac{1}{2}}\)",
    r"\(x = 2e^{-\frac{1}{2}}\)",
    "Then maximum value will be",
    r"\(f\left(2e^{-\frac{1}{2}}\right) = \left(\frac{2}{2e^{-\frac{1}{2}}}\right)^{4e^{-1}} = e^{2e^{-1}}\)"))

at(8)

q(9, "Conic Sections",
  p(r"The locus of the mid points of the chords of the hyperbola \(x^2 - y^2 = 4\), which touch the parabola \(y^2 = 8x\), is :"),
  opts(r"\(x^3(x - 2) = y^2\)", r"\(y^2(x - 2) = x^3\)", r"\(y^3(x - 2) = x^2\)", r"\(x^2(x - 2) = y^3\)"),
  ["B"],
  p(r"Tangent to \(y^2 = 8x\) is \(y = mx + \frac{2}{m}\)",
    r"\(y = \frac{xh}{k} + \frac{k^2 - h^2}{k}\) is the equation of chord with mid-point \((h, k)\)",
    "Comparing the above equations we get,",
    r"\(m = \frac{h}{k}\) and \(\frac{2}{m} = \frac{k^2 - h^2}{k}\)",
    r"\(\Rightarrow \frac{2k}{h} = \frac{k^2 - h^2}{k}\)",
    r"\(\Rightarrow h^3 + 2k^2 - k^2h = 0\)",
    r"\(\therefore\) Equation of locus is \(x^3 + 2y^2 - y^2x = 0\)"))

q(10, "Determinants",
  p(r"Two fair dice are thrown. The numbers on them are taken as \(\lambda\) and \(\mu\), and a system of linear equations",
    r"\(x + y + z = 5\)",
    r"\(x + 2y + 3z = \mu\)",
    r"\(x + 3y + \lambda z = 1\)",
    r"is constructed. If p is the probability that the system has a unique solution and q is the probability that the system has no solution, then :"),
  opts(r"\(p = \frac{1}{6}\) and \(q = \frac{5}{36}\)", r"\(p = \frac{5}{6}\) and \(q = \frac{1}{36}\)",
       r"\(p = \frac{1}{6}\) and \(q = \frac{1}{36}\)", r"\(p = \frac{5}{6}\) and \(q = \frac{5}{36}\)"),
  ["D"],
  p(r"\(\Delta = \begin{vmatrix} 1 & 1 & 1 \\ 1 & 2 & 3 \\ 1 & 3 & \lambda \end{vmatrix} = \lambda - 5\)",
    r"\(\Delta_1 = \begin{vmatrix} 1 & 1 & 5 \\ 2 & 3 & \mu \\ 3 & \lambda & 1 \end{vmatrix} = 10\lambda + 3\mu - \lambda\mu - 44\)",
    r"\(\Delta_2 = \begin{vmatrix} 1 & 1 & 5 \\ 1 & 3 & \mu \\ 1 & \lambda & 1 \end{vmatrix} = 5\lambda + \mu - \lambda\mu - 13\)",
    r"\(\Delta_3 = \begin{vmatrix} 1 & 1 & 5 \\ 1 & 2 & \mu \\ 1 & 3 & 1 \end{vmatrix} = -2\mu + 6\)",
    "For unique solution",
    r"\(\lambda \ne 5,\ \mu \in \{1, 2, 3, 4, 5, 6\}\)",
    r"\(\Rightarrow p = \frac{5}{6} \times 1 = \frac{5}{6}\)",
    "For No Solution",
    r"\(\lambda = 5,\ \mu \ne 3\)",
    r"\(\Rightarrow q = \frac{1}{6} \times \frac{5}{6} = \frac{5}{36}\)"))

at(9)

q(11, "Sets",
  p("Consider the two statements",
    r"(S1) : \((p \to q) \vee (\sim q \to p)\) is a tautology.",
    r"(S2) : \((p \wedge \sim q) \wedge (\sim p \vee q)\) is a fallacy.",
    "Then :"),
  opts(r"only (S2) is true", r"only (S1) is true.", r"both (S1) and (S2) are false.", r"both (S1) and (S2) are true."),
  ["D"],
  p(img(11, 9, (168, 1060, 992, 1220), "Truth table with columns p, q, ~p, ~q, p->q, ~q->p, (p->q) or (~q->p), p and ~q, ~p or q, and (p and ~q) and (~p or q). Rows TT, TF, FT, FF. The column (p->q) or (~q->p) is T in every row; the last column is F in every row"),
    "From table",
    r"\((p \to q) \vee (\sim q \to p)\) is tautology",
    r"and \((p \wedge \sim q) \wedge (\sim p \vee q)\) is fallacy"))

at(10)

q(12, "Conic Sections",
  p(r"The point \(P(-2\sqrt{6}, \sqrt{3})\) lies on the hyperbola \(\frac{x^2}{a^2} - \frac{y^2}{b^2} = 1\) having eccentricity \(\frac{\sqrt{5}}{2}\). If the tangent and normal at P to the hyperbola intersect its conjugate axis at the points Q and R respectively, the QR is equal to :"),
  opts("6", r"\(4\sqrt{3}\)", r"\(3\sqrt{6}\)", r"\(6\sqrt{3}\)"),
  ["D"],
  p(r"As point \(P(-2\sqrt{6}, \sqrt{3})\) lies on hyperbola.",
    r"\(\frac{24}{a^2} - \frac{3}{b^2} = 1\) .........(1)",
    r"\(e^2 = \frac{5}{4}\)",
    r"\(\frac{a^2 + b^2}{a^2} = \frac{5}{4}\)",
    r"\(a^2 = 4b^2\) ____ putting in (1)",
    r"\(\frac{6}{b^2} - \frac{3}{b^2} = 1\)",
    r"\(b^2 = 3\ \&\ a^2 = 12\)",
    r"Hyperbola \(\frac{x^2}{12} - \frac{y^2}{3} = 1\)",
    r"\(\frac{2x}{12} - \frac{2y\cdot y'}{3} = 0\)",
    r"\(y'\Big|_{(-2\sqrt{6}, \sqrt{3})} = -\frac{1}{\sqrt{2}}\)",
    r"eq\(^n\) of tangent \(\left(y - \sqrt{3}\right) = -\frac{1}{\sqrt{2}}\left(x + 2\sqrt{6}\right)\)",
    r"at \(x = 0,\ y = -\sqrt{3}\), \(Q(0, -\sqrt{3})\)",
    r"eq\(^n\) of normal \(\left(y - \sqrt{3}\right) = \sqrt{2}\left(x + 2\sqrt{6}\right)\)",
    r"at \(x = 0,\ y = 5\sqrt{3}\)",
    r"\(R\left(0, 5\sqrt{3}\right)\)",
    r"\(QR = 6\sqrt{3}\)"))

at(11)

q(13, "Three Dimensional Geometry",
  p(r"A hall has a square floor of dimension \(10\text{ m} \times 10\text{ m}\) (see the figure) and vertical walls. If the angle GPH between the diagonals AG and BH is \(\cos^{-1}\frac{1}{5}\), then the height of the hall (in meters) is :",
    img(13, 11, (168, 232, 345, 392), "Rectangular box with a square floor ABCD of side 10 m and vertical walls; top corners E, F, G, H above A, B, C, D respectively. The diagonals AG and BH cross at P and the angle GPH is marked at P")),
  opts(r"\(5\sqrt{3}\)", r"\(5\sqrt{2}\)", r"\(2\sqrt{10}\)", "5"),
  ["B"],
  p(img(13, 11, (365, 885, 830, 1295), "The hall placed in axes with x along AB, y vertical and z along AD: A (0,0,0), B (10,0,0) and the top corners labelled (10,h,10); diagonals AG and BH intersect at P with the angle GPH marked"),
    r"\(\overrightarrow{AG} = 10\hat{i} + h\hat{j} - 10\hat{k}\)",
    r"\(\overrightarrow{BH} = -10\hat{i} + h\hat{j} - 10\hat{k}\)",
    r"\(\cos\theta = \frac{-100 + h^2 + 100}{\left(\sqrt{200 + h^2}\right)^2}\)",
    r"\(\frac{1}{5} = \frac{h^2}{200 + h^2}\)",
    r"\(200 = 4h^2\)",
    r"\(h^2 = 50\)",
    r"\(\Rightarrow h = 5\sqrt{2}\)"))

at(12)

q(14, "Three Dimensional Geometry",
  p(r"Let P be the plane passing through the point \((1, 2, 3)\) and the line of intersection of the planes \(\vec{r}\cdot(\hat{i} + \hat{j} + 4\hat{k}) = 16\) and \(\vec{r}\cdot(-\hat{i} + \hat{j} + \hat{k}) = 6\).",
    "Then which of the following points does NOT lie on P?"),
  opts("(4, 2, 2)", "(−8, 8, 6)", "(3, 3, 2)", "(6, −6, 2)"),
  ["A"],
  p("Equation of the plane",
    r"\((x + y + 4z - 16) + \lambda(-x + y + z - 6) = 0\)",
    r"it passes through the point \((1, 2, 3)\)",
    r"\((1 + 2 + 12 - 16) + \lambda(-1 + 2 + 3 - 6) = 0\)",
    r"\(\Rightarrow -1 - 2\lambda = 0 \Rightarrow \lambda = -\frac{1}{2}\)",
    r"Plane P ; \((1 - \lambda)x + (1 + \lambda)y + (4 + \lambda)z = 16 + 6\lambda\)",
    r"\(\Rightarrow \frac{3}{2}x + \frac{1}{2}y + \frac{7}{2}z = 13\)",
    r"\(\Rightarrow 3x + y + 7z = 26\)"))

q(15, "Integrals",
  p(r"If the value of the integral \(\int_0^5\frac{x + [x]}{e^{x - [x]}}dx = \alpha e^{-1} + \beta\), where \(\alpha, \beta \in R\), \(5\alpha + 6\beta = 0\), and \([x]\) denotes the greatest integer less than or equal to x, then the value of \((\alpha + \beta)^2\) is equal to :"),
  opts("25", "36", "16", "100"),
  ["A"],
  p(r"\(\int_0^5\frac{x + [x]}{e^{x - [x]}}dx = \alpha e^{-1} + \beta\)",
    r"\(\Rightarrow \int_0^1\frac{x}{e^x}dx + \int_1^2\frac{x + 1}{e^{x-1}}dx + \int_2^3\frac{x + 2}{e^{x-2}}dx + \int_3^4\frac{x + 3}{e^{x-3}}dx + \int_4^5\frac{x + 4}{e^{x-4}}dx\)",
    r"\(x = p + 1,\quad x = q + 2,\quad x = r + 3,\quad x = w + 4\)",
    r"\(\Rightarrow \int_0^1\frac{x}{e^x}dx + \int_0^1\frac{p + 2}{e^p}dp + \int_0^1\frac{q + 4}{e^q} + \int_0^1\frac{r + 6}{e^r} + \int_0^1\frac{w + 8}{p^w}dw\)",
    r"\(= \int_0^1\frac{5x + 20}{e^x}dx = 5\int_0^1\frac{x + 4}{e^x}dx\)",
    r"\(= 5\left[(x + 4)\frac{e^{-x}}{-1}\Big|_0^1 - \int_0^1\frac{e^{-x}}{-1}dx\right]\)",
    r"\(= 5[-5e^{-1} + 4 + (-e^{-1} + 1)]\)",
    r"\(= 5(-6e^{-1} + 5) = -30e^{-1} + 25 = -30e^{-1} + 25\)",
    r"\(\alpha = -30,\ \beta = 25\)",
    r"\((\alpha + \beta)^2 = 25\)"))

at(13)

q(16, "Matrices",
  p(r"Let \(A = \begin{pmatrix} 1 & 0 & 0 \\ 0 & 1 & 1 \\ 1 & 0 & 0 \end{pmatrix}\). Then \(A^{2025} - A^{2020}\) is equal to :"),
  opts(r"\(A^6\)", r"\(A^6 - A\)", r"\(A^5 - A\)", r"\(A^5\)"),
  ["B"],
  p(r"\(A = \begin{bmatrix} 1 & 0 & 0 \\ 0 & 1 & 1 \\ 1 & 0 & 0 \end{bmatrix}\)",
    r"\(A^2 = \begin{bmatrix} 1 & 0 & 0 \\ 0 & 1 & 1 \\ 1 & 0 & 0 \end{bmatrix}\begin{bmatrix} 1 & 0 & 0 \\ 0 & 1 & 1 \\ 1 & 0 & 0 \end{bmatrix} = \begin{bmatrix} 1 & 0 & 0 \\ 1 & 1 & 1 \\ 1 & 0 & 0 \end{bmatrix}\)",
    r"\(A^3 = \begin{bmatrix} 1 & 0 & 0 \\ 1 & 1 & 1 \\ 1 & 0 & 0 \end{bmatrix}\begin{bmatrix} 1 & 0 & 0 \\ 0 & 1 & 1 \\ 1 & 0 & 0 \end{bmatrix} = \begin{bmatrix} 1 & 0 & 0 \\ 2 & 1 & 1 \\ 1 & 0 & 0 \end{bmatrix}\)",
    r"\(A^4 = \begin{bmatrix} 1 & 0 & 0 \\ 3 & 1 & 1 \\ 1 & 0 & 0 \end{bmatrix}\)",
    r"\(A^n = \begin{bmatrix} 1 & 0 & 0 \\ n - 1 & 1 & 1 \\ 1 & 0 & 0 \end{bmatrix}\)",
    r"\(A^{2025} - A^{2020} = \begin{bmatrix} 1 & 0 & 0 \\ 2024 & 1 & 1 \\ 1 & 0 & 0 \end{bmatrix} - \begin{bmatrix} 1 & 0 & 0 \\ 2019 & 1 & 1 \\ 1 & 0 & 0 \end{bmatrix}\)",
    r"\(= \begin{bmatrix} 0 & 0 & 0 \\ 5 & 0 & 0 \\ 0 & 0 & 0 \end{bmatrix} = A^6 - A\)"))

at(14)

q(17, "Trigonometric Functions",
  p(r"The value of \(2\sin\left(\frac{\pi}{8}\right)\sin\left(\frac{2\pi}{8}\right)\sin\left(\frac{3\pi}{8}\right)\sin\left(\frac{5\pi}{8}\right)\sin\left(\frac{6\pi}{8}\right)\sin\left(\frac{7\pi}{8}\right)\) is :"),
  opts(r"\(\frac{1}{8}\)", r"\(\frac{1}{4\sqrt{2}}\)", r"\(\frac{1}{8\sqrt{2}}\)", r"\(\frac{1}{4}\)"),
  ["A"],
  p(r"\(\Rightarrow 2\sin\left(\frac{\pi}{8}\right)\sin\left(\frac{2\pi}{8}\right)\sin\left(\frac{3\pi}{8}\right)\dots\sin\left(\frac{7\pi}{8}\right) \Rightarrow 2\sin\left(\frac{\pi}{8}\right)\sin\left(\frac{2\pi}{8}\right)\sin\left(\frac{3\pi}{8}\right)\dots\sin\left(\pi - \frac{2\pi}{8}\right)\sin\left(\pi - \frac{\pi}{8}\right)\)",
    r"\(\Rightarrow 2\sin^2\frac{\pi}{8}\sin^2\left(\frac{2\pi}{8}\right)\sin^2\left(\frac{3\pi}{8}\right)\cdot\sin\left(\frac{\pi}{2}\right)\)",
    r"\(\Rightarrow \sin^2\frac{\pi}{8}\sin^2\left(\frac{\pi}{2} - \frac{\pi}{8}\right) \Rightarrow \sin^2\frac{\pi}{8}\cos^2\frac{\pi}{8} = \frac{1}{4}\sin^2\frac{\pi}{4} = \frac{1}{8}\)"))

q(18, "Straight Lines",
  p(r"A 10 inches long pencil AB which mid point C and a small eraser P are placed on the horizontal top of a table such that \(PC = \sqrt{5}\) inches and \(\angle PCB = \tan^{-1}(2)\).",
    "The acute angle through which the pencil must be rotated about C so that the perpendicular distance between eraser and pencil becomes exactly 1 inch is :",
    img(18, 14, (168, 1183, 345, 1292), "Pencil AB lying horizontally with midpoint C, AC = CB = 5 in; the eraser P lies above the pencil at distance root 5 in from C, on the B side")),
  opts(r"\(\tan^{-1}\left(\frac{1}{2}\right)\)", r"\(\tan^{-1}\left(\frac{4}{3}\right)\)", r"\(\tan^{-1}\left(\frac{3}{4}\right)\)", r"\(\tan^{-1}(1)\)"),
  ["C"],
  p(img(18, 15, (168, 500, 475, 642), "Pencil rotated by angle alpha about C from the horizontal; the eraser is at distance root 5 along a line making angle beta with the rotated pencil, and its perpendicular distance of 1 to the pencil is shown dashed"),
    r"\(\sin\beta = \frac{1}{\sqrt{5}} \Rightarrow \tan\beta = \frac{1}{2}\)",
    r"\(\tan\alpha = 2\)",
    r"\(\tan(\alpha - \beta) = \frac{2 - \frac{1}{2}}{1 + 2 \times \frac{1}{2}} = \frac{\frac{3}{2}}{2} = \frac{3}{4}\)",
    r"\(\alpha - \beta = \tan^{-1}\left(\frac{3}{4}\right)\)"),
  note=r"The printed working writes \(\tan\rho = \frac{1}{2}\) where it means \(\tan\beta\). The answer is not affected.")

at(15)

q(19, "Conic Sections",
  p(r"A circle C touches the line \(x = 2y\) at the point \((2, 1)\) and intersects the circle \(C_1 : x^2 + y^2 + 2y - 5 = 0\) at two points P and Q such that PQ is a diameter of \(C_1\). Then the diameter of C is :"),
  opts(r"\(4\sqrt{15}\)", r"\(7\sqrt{5}\)", "15", r"\(\sqrt{245}\)"),
  ["D"],
  p(r"Family of circle touching line \(2y = x\) at point \((2, 1)\)",
    r"\((x - 2)^2 + (y - 1)^2 + \lambda(x - 2y) = 0\) ......(1)",
    r"common chord PQ is",
    r"\((x - 2)^2 + (y - 1)^2 + \lambda(x - 2y) - x^2 - y^2 - 2y + 5 = 0\)",
    r"(diameter of \(C_1\) passes through \((0, -1)\))",
    r"\(4 + 4 + 2\lambda - 1 + 2 + 5 = 0\)",
    r"\(\lambda = -7\) put in (1)",
    r"\((x - 2)^2 + (y - 1)^2 - 7(x - 2y) = 0\)",
    r"\(x^2 + y^2 - 11x + 12y + 5 = 0\)",
    r"\(r = \sqrt{\frac{121}{4} + 36 - 5} = \sqrt{\frac{121 + 124}{4}} = \sqrt{\frac{245}{4}} = \frac{\sqrt{245}}{2} \Rightarrow\) diameter \(= \sqrt{245}\)"))

at(16)

q(20, "Limits and Derivatives",
  p(r"\(\lim_{x \to 2}\left(\sum_{n=1}^{9}\frac{x}{n(n + 1)x^2 + 2(2n + 1)x + 4}\right)\) is equal to :"),
  opts(r"\(\frac{5}{24}\)", r"\(\frac{1}{5}\)", r"\(\frac{9}{44}\)", r"\(\frac{7}{36}\)"),
  ["C"],
  p(r"\(\lim_{x \to 2}\sum_{n=1}^{9}\left(\frac{x}{n(n + 1)x^2 + 2(2n + 1)x + 2}\right)\)",
    r"\(\lim_{x \to 2}\sum_{n=1}^{9}\left(\frac{x}{(nx + 2)x^2 + ((n + 1)x + 2)}\right)\)",
    r"\(\lim_{x \to 2}\sum_{n=1}^{9}\left(\frac{1}{(nx + 2)} - \frac{1}{(n + 1)x + 2}\right)\)",
    r"\(= \frac{1}{x + 2} - \frac{1}{2x + 2}\)",
    r"\(\frac{1}{2x + 2} - \frac{1}{3x + 2}\)",
    r"\(\vdots\)",
    r"\(+\frac{1}{9x + 2} - \frac{1}{10x + 2}\)",
    r"\(\frac{1}{x + 2} - \frac{1}{10x + 2}\)",
    r"\(\Rightarrow \lim_{x \to 2}\left(\frac{1}{x + 2} - \frac{1}{10x + 2}\right) = \frac{9}{44}\)"),
  note=r"The printed working has typos: the constant term of the denominator in the first line is written 2 instead of 4, and the second line should read \((nx + 2)((n + 1)x + 2)\). The answer is not affected.")

at(17)

q(21, "Vector Algebra",
  p(r"If the projection of the vector \(\hat{i} + 2\hat{j} + \hat{k}\) on the sum of two vectors \(2\hat{i} + 4\hat{j} - 5\hat{k}\) and \(-\lambda\hat{i} + 2\hat{j} + 3\hat{k}\) is 1, then \(\lambda\) is equal to _________."),
  [],
  {"value": 5, "tolerance": 0},
  p(r"Sum of two vectors \(= 2\hat{i} + 4\hat{j} - 5\hat{k} + (-\lambda\hat{i} + 2\hat{j} + 3\hat{k}) = (2 - \lambda)\hat{i} + 6\hat{j} - 2\hat{k}\)",
    r"Projection \(= 1 = \frac{1(2 - \lambda) + 2(6) + 1 \times (-2)}{\sqrt{(2 - \lambda)^2 + 6^2 + 2^2}}\)",
    r"\(\Rightarrow \frac{12 - \lambda}{\sqrt{\lambda^2 - 4\lambda + 44}} = 1\)",
    r"\(\Rightarrow (12 - \lambda)^2 = \lambda^2 - 4\lambda + 44\)",
    r"\(\Rightarrow 144 + \lambda^2 - 24\lambda = \lambda^2 - 4\lambda + 44\)",
    r"\(\Rightarrow 100 = 20\lambda\)",
    r"\(\Rightarrow \lambda = 5\)"),
  note=NUM)

q(22, "Complex Numbers and Quadratic Equations",
  p(r"The least positive integer n such that \(\frac{(2i)^n}{(1 - i)^{n-2}}\), \(i = \sqrt{-1}\), is a positive integer, is _______."),
  [],
  {"value": 6, "tolerance": 0},
  p(r"\(\frac{(2i)^n}{(-2i)^{n-2}} = \frac{(2i)^{\frac{n+2}{2}}}{(-1)^{\frac{n-2}{2}}}\) is positive integer",
    "Clearly n must be even n = 2, 4 rejected",
    "So for n = 6"),
  note=NUM + r" In the printed working the left denominator is written \((-2i)^{n-2}\); it should be \((-2i)^{\frac{n-2}{2}}\) (the next step is correct). The answer is not affected.")

q(23, "Application of Integrals",
  p(r"Let a and b respectively be the points of local maximum and local minimum of the function \(f(x) = 2x^3 - 3x^2 - 12x\).",
    r"If A is the total area of the region bounded by \(y = f(x)\), the x-axis and the lines \(x = a\) and \(x = b\), then 4A is equal to _______."),
  [],
  {"value": 114, "tolerance": 0},
  p(r"\(f'(x) = 6x^2 - 6x - 12 = 6(x^2 - x = 2)\)",
    r"\(= 6(x - 2)(x + 1)\)",
    r"Sign scheme of \(f'(x)\): \(+\) for \(x \lt -1\), \(-\) for \(-1 \lt x \lt 2\), \(+\) for \(x \gt 2\)",
    r"\(-1 = a\), \(2 = b\)",
    r"\(A = \int_{-1}^{0}(2x^3 - 3x^2 - 12x)dx - \int_0^2(2x^3 - 3x^2 - 12x)dx\)",
    r"\(= \left(\frac{x^4}{2} - x^3 - 6x^2\right)_{-1}^{0} - \left(\frac{x^4}{2} - x^3 - 6x^2\right)_0^2\)",
    r"\(= -\left(\frac{1}{2} + 1 - 6\right) - (8 - 8 - 24)\)",
    r"\(= \frac{9}{2} + 24 = \frac{57}{2} \Rightarrow 4A = 114\)"),
  note=NUM + r" In the printed working \(6(x^2 - x = 2)\) should be \(6(x^2 - x - 2)\). The answer is not affected.")

at(18)

q(24, "Statistics",
  p(r"Let the mean and variance of four numbers 3, 7, x and y \((x \gt y)\) be 5 and 10 respectively. Then the mean of four numbers \(3 + 2x,\ 7 + 2y,\ x + y\) and \(x - y\) is _______."),
  [],
  {"value": 12, "tolerance": 0},
  p(r"Mean \(= 5\), Variance \(= 10\)",
    r"\(\frac{3 + 7 + x + y}{4} = 5,\quad 10 = \frac{\sum x_i^2}{4} - (\bar{x})^2\)",
    r"\(10 + x + y = 20,\quad 10 = \frac{\sum x_i^2}{4} - 25\)",
    r"\(x + y = 10\)",
    r"\(y = 10 - x,\quad 40 = \sum x_i^2 - 100\)",
    r"\(140 = \sum x_i^2\)",
    r"\(140 = 9 + 49 + x^2 + y^2\)",
    r"\(140 = 58 + x^2 + y^2\)",
    r"\(x^2 + y^2 = 82\)",
    r"\((x^2 + y^2) = x^2 + y^2 + 2xy\)",
    r"\(100 - 82 = 2xy\)",
    r"\(18 = 2xy\)",
    r"\(xy = 9\)",
    r"\(x(10 - x) = 9\)",
    r"\(\Rightarrow x^2 - 10x + 9 = 0\)",
    r"\(= x = 1, 9\)",
    r"\(y = 9, 1\)",
    r"As \(x \gt y\) So, \(x = 9,\ y = 1\)",
    r"\(\bar{x} = \frac{3 + 2x + 7 + 2y + x + y + x - y}{4}\)",
    r"\(\Rightarrow \frac{10 + 4x + 2y}{4}\)",
    r"\(\Rightarrow \frac{5 + 2x + y}{2}\)",
    r"\(\Rightarrow \frac{5 + 18 + 1}{2} = \frac{24}{2} = 12\)"),
  note=NUM + r" In the printed working \((x^2 + y^2) = x^2 + y^2 + 2xy\) should read \((x + y)^2 = x^2 + y^2 + 2xy\). The answer is not affected.")

at(19)

q(25, "Sequences and Series",
  p(r"The sum of all 3-digit numbers less than or equal to 500, that are formed without using the digit \"1\" and they all are multiple of 11, is _________."),
  [],
  {"value": 7744, "tolerance": 0},
  p(r"\(S = (209 + 220 + 231 \dots\dots 495) - (231 + 319 + 418 + 341 + 451)\)",
    r"\(S = \frac{27}{2}(704) - (1760)\)",
    r"\(S = 9504 - 1760 = 7744\)"),
  note=NUM)

q(26, "Determinants",
  p(r"Let A be a \(3 \times 3\) real matrix. If \(\det(2\,\text{Adj}(2\,\text{Adj}(\text{Adj}(2A)))) = 2^{41}\), then value of \(\det(A^2)\) equals _____."),
  [],
  {"value": 4, "tolerance": 0},
  p(r"\(\therefore |KA| = K^n|A|\), If A is \(n \times n\) matrices",
    r"\(|\text{Adj}\,A| = |A|^{n-1}\) If A is \(n \times n\) matrices",
    r"\(|2\text{Adj}(2\,\text{Adj}(\text{Adj}(2A)))| = 2^{41}\)",
    r"\(\Rightarrow 2^3|\text{Adj}(2\,\text{Adj}(\text{Adj}(2A)))| = 2^{41}\)",
    r"\(\Rightarrow |\text{Adj}(2\,\text{Adj}(\text{Adj}(2A)))| = 2^{38}\)",
    r"\(\Rightarrow (|2\,\text{Adj}(\text{Adj}(2A))|)^2 = 2^{38}\)",
    r"\(\Rightarrow |2\,\text{Adj}(\text{Adj}(2A))| = 2^{19}\)",
    r"\(\Rightarrow 2^3|\text{Adj}(\text{Adj}(2A))| = 2^{19}\)",
    r"\(\Rightarrow |\text{Adj}(\text{Adj}(2A))| = 2^{16}\)",
    r"\(\Rightarrow (|\text{Adj}(2A)|)^2 = 2^{16}\)",
    r"\(\Rightarrow |\text{Adj}(2A)| = 2^8\)",
    r"\(\Rightarrow |(2A)|^2 = 2^8\)",
    r"\(\Rightarrow |(2A)| = 2^4\)",
    r"\(\Rightarrow 2^3|A| = 2^4\)",
    r"\(\Rightarrow |A| = 2\)",
    r"So, \(|A^2| = 4\)"),
  note=NUM)

at(20)

q(27, "Binomial Theorem",
  p(r"Let \(\binom{n}{k}\) denote \(^nC_k\) and \(\left[\begin{matrix} n \\ k \end{matrix}\right] = \begin{cases} \binom{n}{k}, & \text{if } 0 \le k \le n \\ 0, & \text{otherwise.} \end{cases}\)",
    r"if \(A_k = \sum_{i=0}^{9}\binom{9}{i}\left[\begin{matrix} 12 \\ 12 - k + i \end{matrix}\right] + \sum_{i=0}^{8}\binom{8}{i}\left[\begin{matrix} 13 \\ 13 - k + i \end{matrix}\right]\) and \(A_4 - A_3 = 190\,p\), then p is equal to _________."),
  [],
  {"value": 49, "tolerance": 0},
  p(r"\(A_4 = \sum_{i=0}^{9}{}^9C_i\cdot{}^{12}C_{8+i} + \sum_{i=0}^{8}{}^8C_i\cdot{}^{13}C_{9+i}\)",
    r"\(= {}^{21}C_4 + {}^{21}C_4 = 2({}^{21}C_4)\)",
    r"\(A_3 = {}^{21}C_3 + {}^{21}C_3 = 2({}^{21}C_3)\)",
    r"\(A_4 - A_3 = 2({}^{21}C_4 - {}^{21}C_3) = 190P\)",
    r"\(\Rightarrow P = 49\)"),
  note=NUM)

q(28, "Sequences and Series",
  p(r"Let \(a_1, a_2, \dots, a_{10}\) be an AP with common difference \(-3\) and \(b_1, b_2, \dots, b_{10}\) be a GP with common ratio 2. Let \(c_k = a_k + b_k\), \(k = 1, 2, \dots, 10\). If \(c_2 = 12\) and \(c_3 = 13\), then \(\sum_{k=1}^{10}c_k\) is equal to _______."),
  [],
  {"value": 2021, "tolerance": 0},
  p(r"\(c_k = a_k + b_k\)",
    r"where \(a_k = a_1 + (k - 1)(-3)\)",
    r"and \(b_k = b_1\,2^{k-1}\)",
    r"\(c_k = a_1 + (k - 1)(-3) + b_1\,2^{k-1}\)",
    r"\(\sum_{k=1}^{10}c_k = \sum_{k=1}^{10}a_k + \sum_{k=1}^{10}b_k\)",
    r"\(c_2 = a_1 - 3 + b_1(2) = 12\)",
    r"\(c_3 = a_1 - 6 + 4b_1 = 13\)",
    "by solving",
    r"\(2b_1 - 3 = 1 \Rightarrow b_1 = 2\) and \(a_1 = 11\)",
    r"\(\sum_{k=1}^{10}c_k = \frac{10}{2}(22 + 9(-3)) + 2(2^{10} - 1)\)",
    r"\(= -25 + 2046 = 2021\)"),
  note=NUM)

at(21)

q(29, "Complex Numbers and Quadratic Equations",
  p(r"Let \(\lambda \ne 0\) be in R. If \(\alpha\) and \(\beta\) are the roots of the equation \(x^2 - x + 2\lambda = 0\), and \(\alpha\) and \(\gamma\) are the roots of the equation \(3x^2 - 10x + 27\lambda = 0\), then \(\frac{\beta\gamma}{\lambda}\) is equal to _________."),
  [],
  {"value": 18, "tolerance": 0},
  p(r"\(\alpha + \beta = 1\) ....(i)",
    r"\(\alpha\beta = 2\lambda\) ....(ii)",
    r"\(\alpha + \gamma = \frac{10}{3}\) ....(iii)",
    r"\(\alpha\gamma = 9\lambda\) ....(iv)",
    r"from (iv)/(ii)",
    r"\(\frac{\gamma}{\beta} = \frac{9}{2}\) .......(v)",
    r"from (iii) \(-\) (i)",
    r"\(\gamma - \beta = \frac{10}{3} - 1 = \frac{7}{3}\) .......(vi)",
    "from (v) and (vi)",
    r"\(\beta = \frac{2}{3},\ \gamma = 3\)",
    r"from (i) \(\alpha = 1 - \beta = 1 - \frac{2}{3} = \frac{1}{3}\)",
    r"from (ii) \(\lambda = \frac{\alpha\beta}{2} = \frac{\frac{1}{3} \times \frac{2}{3}}{2} = \frac{1}{9}\)",
    r"So \(\frac{\beta\gamma}{\gamma} = \frac{\frac{2}{3} \times 3}{\frac{1}{9}} = 18\)"),
  note=NUM + r" The printed question reads \(27\gamma\) in the second equation and omits the symbol in 'and a and \(\gamma\)'; the working shows these are \(27\lambda\) and 'α and γ', so they are corrected here. The printed final step writes \(\frac{\beta\gamma}{\gamma}\) for \(\frac{\beta\gamma}{\lambda}\). The answer is not affected.")

q(30, "Three Dimensional Geometry",
  p(r"Let Q be the foot of the perpendicular from the point \(P(7, -2, 13)\) on the plane containing the lines \(\frac{x + 1}{6} = \frac{y - 1}{7} = \frac{z - 3}{8}\) and \(\frac{x - 1}{3} = \frac{y - 2}{5} = \frac{z - 3}{7}\). Then \((PQ)^2\), is equal to _________."),
  [],
  {"value": 96, "tolerance": 0},
  p("Equation of the plane",
    r"\(A(x + 1) + B(y - 1) + C(z - 3) = 0\)",
    r"where \(6A + 7B + 8C = 0\) and \(3A + 5B + 7C = 0\)",
    r"\(\frac{A}{1} = \frac{B}{-2} = \frac{C}{1}\)",
    r"\(\Rightarrow 1(x + 1) - 2(y - 1) + 1(z - 3) = 0 \Rightarrow x - 2y + z = 0\)",
    r"Let \(Q(\alpha, \beta, \gamma)\)",
    r"\(\frac{\alpha - 7}{1} = \frac{\beta + 2}{-2} = \frac{\gamma - 13}{1} = \frac{-(7 + 4 + 13)}{1 + 4 + 1} = -4\)",
    r"\(Q(\alpha, \beta, \gamma) \equiv (3, 6, 9)\)",
    r"\((PQ)^2 = 16 + 64 + 16\)",
    r"\((PQ)^2 = 96\)"),
  note=NUM)

paper.save()
