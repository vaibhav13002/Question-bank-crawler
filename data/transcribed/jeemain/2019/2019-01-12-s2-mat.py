"""12 Jan 2019 Shift 2, Maths (Q1-Q30), from Career Point's whole-paper questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2019-01-12-s2-mat")
q, img, at = paper.q, paper.img, paper.at

at(29)

q(1, "Limits and Derivatives",
  p(r"\(\displaystyle\lim_{x \to 1^-} \frac{\sqrt{\pi} - \sqrt{2\sin^{-1}x}}{\sqrt{1 - x}}\) is equal to :"),
  opts(r"\(\sqrt{\dfrac{2}{\pi}}\)", r"\(\dfrac{1}{\sqrt{2\pi}}\)", r"\(\sqrt{\dfrac{\pi}{2}}\)", r"\(\sqrt{\pi}\)"),
  ["A"],
  p(r"\(\displaystyle\lim_{h \to 0} \frac{\sqrt{\pi} - \sqrt{2\sin^{-1}(1 - h)}}{\sqrt{1 - (1 - h)}}\)",
    r"\(= \displaystyle\lim_{h \to 0} \frac{\sqrt{\pi} - \sqrt{2\sin^{-1}(1 - h)}}{\sqrt{h}}\)",
    r"\(= \displaystyle\lim_{h \to 0} \frac{\sqrt{\pi} - \sqrt{2\sin^{-1}(1 - h)}}{\sqrt{h}} \times \frac{\sqrt{\pi} + \sqrt{2\sin^{-1}(1 - h)}}{\sqrt{\pi} + \sqrt{2\sin^{-1}(1 - h)}}\)",
    r"\(= \displaystyle\lim_{h \to 0} \frac{(\pi) - 2\sin^{-1}(1 - h)}{\sqrt{h}\left(\sqrt{\pi} + \sqrt{2\sin^{-1}(1 - h)}\right)}\)",
    r"\(= 2\displaystyle\lim_{h \to 0} \frac{\left(\frac{\pi}{2} - \sin^{-1}(1 - h)\right)}{\sqrt{h}\left(\sqrt{\pi} + \sqrt{2\sin^{-1}(1 - h)}\right)}\)",
    r"\(= 2\displaystyle\lim_{h \to 0} \frac{\cos^{-1}(1 - h)}{\sqrt{h}\left(\sqrt{\pi} + \sqrt{2 \cdot \frac{\pi}{2}}\right)}\)",
    r"\(= 2\displaystyle\lim_{h \to 0} \frac{\cos^{-1}(1 - h)}{\sqrt{h}\,(2\sqrt{\pi})}\)",
    r"\(= \dfrac{1}{\sqrt{\pi}} \displaystyle\lim_{h \to 0} \frac{\cos^{-1}(1 - h)}{\sqrt{h}}\)",
    r"Using L' hospital rule",
    r"\(= \sqrt{\dfrac{2}{\pi}}\)"))

at(30)

q(2, "Sets",
  p(r"The expression \(\sim (\sim p \rightarrow q)\) is logically equivalent to :"),
  opts(r"\(p \wedge q\)", r"\(\sim p \wedge \sim q\)", r"\(p \wedge \sim q\)", r"\(\sim p \wedge q\)"),
  ["B"],
  '<table><tr><th>p</th><th>q</th><th>\\(\\sim p\\)</th><th>\\(\\sim p \\rightarrow q\\)</th><th>\\(\\sim(\\sim p \\rightarrow q)\\)</th><th>\\(\\sim p \\wedge \\sim q\\)</th></tr>'
  '<tr><td>T</td><td>T</td><td>F</td><td>T</td><td>F</td><td>F</td></tr>'
  '<tr><td>F</td><td>T</td><td>T</td><td>T</td><td>F</td><td>F</td></tr>'
  '<tr><td>T</td><td>F</td><td>F</td><td>T</td><td>F</td><td>F</td></tr>'
  '<tr><td>F</td><td>F</td><td>T</td><td>F</td><td>T</td><td>T</td></tr></table>')

q(3, "Conic Sections",
  p(r"The equation of a tangent to the parabola, \(x^2 = 8y\), which makes an angle \(\theta\) with the positive directions of x-axis, is :"),
  opts(r"\(x = y\cot\theta - 2\tan\theta\)", r"\(y = x\tan\theta + 2\cot\theta\)",
       r"\(x = y\cot\theta + 2\tan\theta\)", r"\(y = x\tan\theta - 2\cot\theta\)"),
  ["C"],
  p(r"\(x^2 = 8y\)",
    r"Equation of tangent",
    r"\(y = mx - am^2\)",
    r"\(y = \tan\theta\, x - 2\tan^2\theta\)",
    r"divide by \(\tan\theta\)",
    r"\(\cot\theta\, y = x - 2\tan\theta\)",
    r"\(x = y\cot\theta + 2\tan\theta\)"))

q(4, "Sequences and Series",
  p(r"If the sum of the first 15 terms of the series \(\left(\frac{3}{4}\right)^3 + \left(1\frac{1}{2}\right)^3 + \left(2\frac{1}{4}\right)^3 + 3^3 + \left(3\frac{3}{4}\right)^3 + \ldots\) is equal to \(225k\), then k is equal to :"),
  opts(r"9", r"108", r"27", r"54"),
  ["C"],
  p(r"Given \(\left(\frac{3}{4}\right)^3 + \left(\frac{6}{4}\right)^3 + \left(\frac{9}{4}\right)^3 + \ldots\) 15 terms \(= 225k\)",
    r"\(= \left(\frac{3}{4}\right)^3 \left[1^3 + 2^3 + 3^3 + \ldots \text{ 15 terms}\right] = 225k\)",
    r"\(= \frac{27}{64} \times (15 \times 8)^2 = 225k \Rightarrow k = 27\)"))

q(5, "Permutations and Combinations",
  p(r"There are m men and two women participating in a chess tournament. Each participant plays two games with every other participant. If the number of games played by the men between themselves exceeds the number of games played between the men and the women by 84, then the value of m is :"),
  opts(r"12", r"9", r"7", r"11"),
  ["A"],
  p(r"Let m men, 2 women",
    r"\({}^mC_2 \times 2 = {}^mC_1 \cdot {}^2C_1 \cdot 2 + 84\)",
    r"\(m^2 - 5m - 84 = 0\)",
    r"\((m - 12)(m + 7) = 0\)",
    r"\(m = 12\)"))

at(31)

q(6, "Probability",
  p(r"In a game, a man wins Rs. 100 if he gets 5 or 6 on a throw of a fair die and loses Rs. 50 for getting any other number on the die. If he decides to throw the die either till he gets a five or a six or to a maximum of three throws, then his expected gain/loss (in rupees) is :"),
  opts(r"\(\dfrac{400}{3}\) loss", r"0", r"\(\dfrac{400}{9}\) loss", r"\(\dfrac{400}{3}\) gain"),
  ["B"],
  '<table><tr><th>x</th><td>0</td><td>50</td><td>100</td><td>\\(-150\\)</td></tr>'
  '<tr><th>P(x)</th><td>\\(\\frac{4}{27}\\)</td><td>\\(\\frac{2}{9}\\)</td><td>\\(\\frac{1}{3}\\)</td><td>\\(\\frac{8}{27}\\)</td></tr></table>'
  + p(r"\(\sum P(x) = \frac{4}{27} + \frac{2}{9} + \frac{1}{3} + \frac{8}{27} = \frac{4 + 6 + 9 + 8}{27}\)",
      r"\(\sum P(x) = 1\)",
      r"Req. \(E(x) = \displaystyle\sum_{i=1}^{n} x_i P(x_i)\)",
      r"\(= 0 + \frac{50 \times 2}{9} + \frac{100}{3} - \frac{150 \times 8}{27}\)",
      r"\(= 0\)"))

q(7, "Differential Equations",
  p(r"If a curve passes through the point \((1, -2)\) and has slope of the tangent at any point \((x, y)\) on it as \(\frac{x^2 - 2y}{x}\), then the curve also passes through the point :"),
  opts(r"\((-1, 2)\)", r"\((-\sqrt{2}, 1)\)", r"\((\sqrt{3}, 0)\)", r"\((3, 0)\)"),
  ["C"],
  p(r"\(\dfrac{dy}{dx} = \dfrac{x^2 - 2y}{x}\)",
    r"\(\dfrac{dy}{dx} + \left(\dfrac{2}{x}\right)y = x\)",
    r"I.F. \(= e^{\int \frac{2}{x}dx} = e^{2\ln x} = x^2\)",
    r"\(y \cdot x^2 = \int x^2 \cdot x\, dx + C\)",
    r"\(y \cdot x^2 = \dfrac{x^4}{4} + C\) \(\qquad \ldots\)(i)",
    r"curve passes through \((1, -2)\)",
    r"\(-2 \times 1^2 = \dfrac{1}{4} + c\)",
    r"\(c = -2 - \dfrac{1}{4} = \dfrac{-9}{4}\)",
    r"\(y \cdot x^2 = \dfrac{x^4}{4} - \dfrac{9}{4}\)",
    r"\(4x^2 y = x^4 - 9\)",
    r"which satisfy \((\sqrt{3}, 0)\)"))

at(32)

q(8, "Integrals",
  p(r"The integral \(\displaystyle\int_1^e \left\{\left(\frac{x}{e}\right)^{2x} - \left(\frac{e}{x}\right)^x\right\} \log_e x\, dx\) is equal to :"),
  opts(r"\(-\dfrac{1}{2} + \dfrac{1}{e} - \dfrac{1}{2e^2}\)", r"\(\dfrac{3}{2} - e - \dfrac{1}{2e^2}\)",
       r"\(\dfrac{1}{2} - e - \dfrac{1}{e^2}\)", r"\(\dfrac{3}{2} - \dfrac{1}{e} - \dfrac{1}{2e^2}\)"),
  ["B"],
  p(r"\(\displaystyle\int_1^e \left(\left(\frac{x}{e}\right)^{2x} - \left(\frac{e}{x}\right)^x\right) \log x \cdot dx\)",
    r"\(= \displaystyle\int_1^e \left(\frac{x}{e}\right)^{2x} \log_e x \cdot dx - \int_1^e \left(\frac{e}{x}\right)^x \log_e x \cdot dx\)",
    r"put \(\left(\dfrac{x}{e}\right)^{2x} = u\) ; put \(\left(\dfrac{e}{x}\right)^x = v\)",
    r"\(= \dfrac{1}{2}\displaystyle\int_{(1/e)^2}^{1} du + \int_e^1 dv\)",
    r"\(= \dfrac{1}{2}(u)_{1/e^2}^{1} + (v)_e^1\)",
    r"\(= \dfrac{1}{2}\left(1 - \dfrac{1}{e^2}\right) + 1 - e\)",
    r"\(= \dfrac{3}{2} - \dfrac{1}{2e^2} - e\)"))

q(9, "Trigonometric Functions",
  p(r"If \(\sin^4\alpha + 4\cos^4\beta + 2 = 4\sqrt{2}\,\sin\alpha\cos\beta\) ; \(\alpha, \beta \in [0, \pi]\), then \(\cos(\alpha + \beta) - \cos(\alpha - \beta)\) is equal to :"),
  opts(r"\(-\sqrt{2}\)", r"0", r"\(-1\)", r"\(\sqrt{2}\)"),
  ["A"],
  p(r"A.M. \(\ge\) G.M.",
    r"\(\dfrac{\sin^4\alpha + 4\cos^4\beta + 1 + 1}{4} \ge (\sin^4\alpha \cdot 4\cos^4\beta \cdot 1 \cdot 1)^{1/4}\)",
    r"\(\sin^4\alpha + 4\cos^4\beta + 2 \ge 4\sqrt{2}\,\sin\alpha\cos\beta\)",
    r"Note it is given that \(\sin^4\alpha + 4\cos^4\beta + 2 = 4\sqrt{2}\,\sin\alpha\cos\beta\)",
    r"Hence A.M. = G.M.",
    r"Can be possible when \(\sin^4\alpha = 1 = 4\cos^4\beta\)",
    r"\(\sin\alpha = 1\), \(\alpha = \dfrac{\pi}{2}\)",
    r"\(\cos\beta = \pm\dfrac{1}{\sqrt{2}}\), \(\sin\beta = \dfrac{1}{\sqrt{2}}\), \(\beta \in [0, \pi]\)",
    r"Now, \(\cos(\alpha + \beta) - \cos(\alpha - \beta) = -2\sin\alpha\sin\beta\)",
    r"\(= -2 \times 1 \times \dfrac{1}{\sqrt{2}} = -\sqrt{2}\)"))

at(33)

q(10, "Conic Sections",
  p(r"If a circle of radius R passes through the origin O and intersects the coordinates axes at A and B, then the locus of the foot of perpendicular from O on AB is :"),
  opts(r"\((x^2 + y^2)^2 = 4R^2x^2y^2\)", r"\((x^2 + y^2)(x + y) = R^2xy\)",
       r"\((x^2 + y^2)^2 = 4Rx^2y^2\)", r"\((x^2 + y^2)^3 = 4R^2x^2y^2\)"),
  ["D"],
  p(img(10, 33, (185, 245, 480, 475), "a circle through the origin O cutting the positive x-axis at A and the positive y-axis at B; the chord AB is drawn, and P(h, k) is the foot of the perpendicular from O to AB, with a right-angle mark at P"),
    r"Equation of OP is",
    r"\(y - k = -\dfrac{h}{k}(x - h)\)",
    r"\(hx + ky = h^2 + k^2\)",
    r"\(OA = \dfrac{h^2 + k^2}{h}\), \(OB = \dfrac{h^2 + k^2}{k}\)",
    r"Now, \(OA^2 + OB^2 = AB^2\)",
    r"\(\dfrac{(h^2 + k^2)^2}{h^2} + \dfrac{(h^2 + k^2)^2}{k^2} = 4R^2\)",
    r"\((x^2 + y^2)^3 = 4R^2x^2y^2\)"))

q(11, "Integrals",
  p(r"The integral \(\displaystyle\int \frac{3x^{13} + 2x^{11}}{(2x^4 + 3x^2 + 1)^4}\,dx\) is equal to : (where C is a constant of integration)"),
  opts(r"\(\dfrac{x^{12}}{6(2x^4 + 3x^2 + 1)^3} + C\)", r"\(\dfrac{x^4}{6(2x^4 + 3x^2 + 1)^3} + C\)",
       r"\(\dfrac{x^{12}}{(2x^4 + 3x^2 + 1)^3} + C\)", r"\(\dfrac{x^4}{(2x^4 + 3x^2 + 1)^3} + C\)"),
  ["A"],
  p(r"\(\displaystyle\int \frac{3x^{13} + 2x^{11}}{(2x^4 + 3x^2 + 1)^4}\,dx\)",
    r"\(= \displaystyle\int \frac{(3x^{13} + 2x^{11})}{(x^4)^4\left(2 + \frac{3}{x^2} + \frac{1}{x^4}\right)^4}\,dx\)",
    r"\(= \displaystyle\int \frac{3x^{-3} + 2x^{-5}}{(2 + 3x^{-2} + x^{-4})^4}\,dx\)",
    r"\(= -\dfrac{1}{2}\displaystyle\int \frac{dt}{t^4}\) \(\qquad\) Put \(t = 2 + 3x^{-2} + x^{-4}\)",
    r"\(\dfrac{dt}{dx} = 0 - 6x^{-3} - 4x^{-5}\)",
    r"\(\dfrac{dt}{-2} = (3x^{-3} + 2x^{-5})\,dx\)",
    r"\(= -\dfrac{1}{2}\displaystyle\int t^{-4}\,dt\)",
    r"\(= -\dfrac{1}{2}\dfrac{t^{-3}}{-3} + C\)",
    r"\(= \dfrac{1}{6t^3}\)",
    r"\(= \dfrac{1}{6\left(2 + \frac{3}{x^2} + \frac{1}{x^4}\right)^3} + C\)",
    r"\(= \dfrac{x^{12}}{6(2x^4 + 3x^2 + 1)^3} + C\)"))

at(34)

q(12, "Conic Sections",
  p(r"Let S and S' be the foci of an ellipse and B be any one of the extremities of its minor axis. If \(\Delta S'BS\) is a right angled triangle with right angle at B and area \((\Delta S'BS) = 8\) sq. units, then the length of a latus rectum of the ellipse is :"),
  opts(r"2", r"\(4\sqrt{2}\)", r"4", r"\(2\sqrt{2}\)"),
  ["C"],
  p(img(12, 34, (185, 620, 515, 885), "an ellipse centred at O with foci S'(-ae, 0) and S(ae, 0) on the x-axis and the end of the minor axis B(0, b) on the y-axis; dashed lines join B to S' and S, with a right-angle mark at B"),
    r"\(\because \angle SBS' = 90^\circ\)",
    r"\(\therefore \angle BS'O = 45^\circ\)",
    r"\(\tan 45^\circ = \dfrac{b}{ae}\)",
    r"\(b = ae\)",
    r"\(\therefore b^2 = a^2 - a^2e^2\)",
    r"\(a^2e^2 = a^2 - a^2e^2\)",
    r"\(e = \dfrac{1}{\sqrt{2}}\)",
    r"Now area \(\Delta SS'B = 8\)",
    r"\(\dfrac{1}{2} \times 2ae \cdot b = 8\)",
    r"\((ae)^2 = 8\)",
    r"\(ae = 2\sqrt{2}\)",
    r"\(a = 4\)",
    r"\(\therefore b = 2\sqrt{2}\)",
    r"Length of L.R. \(= \dfrac{2b^2}{a} = \dfrac{2 \times 8}{4} = 4\)"))

at(35)

q(13, "Sets",
  p(r"Let Z be the set of integers. If \(A = \{x \in Z : 2^{(x+2)(x^2 - 5x + 6)} = 1\}\) and \(B = \{x \in Z : -3 \lt 2x - 1 \lt 9\}\), then the number of subsets of the set \(A \times B\), is :"),
  opts(r"\(2^{12}\)", r"\(2^{18}\)", r"\(2^{10}\)", r"\(2^{15}\)"),
  ["D"],
  p(r"\(A = \{x \in Z : 2^{(x+2)(x^2 - 5x + 6)} = 1\}\)",
    r"\((x + 2)(x^2 - 5x + 6) = 0\)",
    r"\((x + 2)(x - 2)(x - 3) = 0\)",
    r"\(x = -2, 2, 3\)",
    r"\(A = \{-2, 2, 3\}\)",
    r"\(B = \{x \in Z : -3 \lt 2x - 1 \lt 9\}\)",
    r"\(-3 \lt 2x - 1 \lt 9\)",
    r"\(-2 \lt 2x \lt 10\)",
    r"\(-1 \lt x \lt 5\)",
    r"\(B = \{0, 1, 2, 3, 4\}\)",
    r"\(A \times B\) has 15 elements so number of subset of \(A \times B\) is \(2^{15}\)"))

q(14, "Three Dimensional Geometry",
  p(r"Let S be the set of all real values of \(\lambda\) such that a plane passing through the points \((-\lambda^2, 1, 1)\), \((1, -\lambda^2, 1)\) and \((1, 1, -\lambda^2)\) also passes through the point \((-1, -1, 1)\). Then S is equal to :"),
  opts(r"\(\{1, -1\}\)", r"\(\{3, -3\}\)", r"\(\{\sqrt{3}\}\)", r"\(\{\sqrt{3}, -\sqrt{3}\}\)"),
  ["D"],
  p(r"All four points are coplanar so",
    r"\(A(-\lambda^2, 1, 1)\) \(\quad B(1, -\lambda^2, 1)\) \(\quad C(1, 1, -\lambda^2)\) \(\quad D(-1, -1, 1)\)",
    r"\([\overrightarrow{AB}\ \overrightarrow{AC}\ \overrightarrow{AD}] = 0\)",
    r"\(\begin{vmatrix} 1 + \lambda^2 & 1 + \lambda^2 & 0 \\ 1 + \lambda^2 & 0 & -(\lambda^2 + 1) \\ \lambda^2 - 1 & -2 & 0 \end{vmatrix} = 0\)",
    r"\(-(1 + \lambda^2) \cdot 2(1 + \lambda^2) + (1 + \lambda^2)(\lambda^2 + 1)(\lambda^2 - 1) = 0\)",
    r"\((1 + \lambda^2)^2(-2 + \lambda^2 - 1) = 0\)",
    r"\((1 + \lambda^2)^2(\lambda^2 - 3) = 0\)",
    r"\(\lambda = \pm\sqrt{3}\)"))

q(15, "Application of Derivatives",
  p(r"If the function f given by \(f(x) = x^3 - 3(a - 2)x^2 + 3ax + 7\), for some \(a \in R\) is increasing in (0, 1] and decreasing in [1, 5), then a root of the equation, \(\dfrac{f(x) - 14}{(x - 1)^2} = 0\) \((x \ne 1)\) is :"),
  opts(r"\(-7\)", r"5", r"7", r"6"),
  ["C"],
  p(r"\(f(x) = x^3 - 3(a - 2)x^2 + 3ax + 7\)",
    r"\(f'(x) = 3x^2 - 6(a - 2)x + 3a \ge 0\), \(x \in [0, 1]\)",
    r"also \(f'(x) \le 0\), \(x \in [1, 5]\)",
    r"hence \(f'(x) = 0\) at \(x = 1\)",
    r"\(f'(x) = 3x^2 - 6(a - 2)x + 3a\)",
    r"\(f'(1) = 3 - 6(a - 2) + 3a = 0\)",
    r"\(= 1 - 2a + 4 + a = 0\)",
    r"\(\Rightarrow a = 5\)",
    r"at \(a = 5\)",
    r"\(f(x) = x^3 - 9x^2 + 15x + 7\)",
    r"\(f(x) - 14 = x^3 - 9x^2 + 15x - 7\)",
    r"\(= (x - 1)^2(x - 7)\)",
    r"\(\dfrac{f(x) - 14}{(x - 1)^2} = x - 7\)",
    r"Root of equation \(x = 7\)"))

at(36)

q(16, "Integrals",
  p(r"\(\displaystyle\lim_{n \to \infty}\left(\frac{n}{n^2 + 1^2} + \frac{n}{n^2 + 2^2} + \frac{n}{n^2 + 3^2} + \ldots + \frac{1}{5n}\right)\) is equal to :"),
  opts(r"\(\tan^{-1}(2)\)", r"\(\tan^{-1}(3)\)", r"\(\dfrac{\pi}{4}\)", r"\(\dfrac{\pi}{2}\)"),
  ["A"],
  p(r"\(\displaystyle\lim_{n \to \infty} \sum_{r=1}^{2n} \frac{n}{n^2 + r^2}\)",
    r"\(= \displaystyle\lim_{n \to \infty} \sum_{r=1}^{2n} \frac{n}{n^2\left(1 + \frac{r^2}{n^2}\right)}\)",
    r"\(= \displaystyle\int_0^2 \frac{dx}{(1 + x^2)} = [\tan^{-1}x]_0^2 = \tan^{-1}2\)"))

q(17, "Probability",
  p(r"In a class of 60 students, 40 opted for NCC, 30 opted for NSS and 20 opted for both NCC and NSS. If one of these students is selected at random, then the probability that the students selected has opted neither for NCC nor for NSS is :"),
  opts(r"\(\dfrac{1}{3}\)", r"\(\dfrac{1}{6}\)", r"\(\dfrac{2}{3}\)", r"\(\dfrac{5}{6}\)"),
  ["B"],
  p(img(17, 36, (185, 1075, 487, 1258), "a Venn diagram in a rectangle with two overlapping circles A and B; the part of A alone is marked 20, the overlap is marked 20 and the part of B alone is marked 10"),
    r"A opted NCC",
    r"B opted NSS",
    r"\(P(\text{neither A nor B}) = \dfrac{10}{60} = \dfrac{1}{6}\)"))

at(37)

q(18, "Determinants",
  p(r"If \(A = \begin{bmatrix} 1 & \sin\theta & 1 \\ -\sin\theta & 1 & \sin\theta \\ -1 & -\sin\theta & 1 \end{bmatrix}\); then for all \(\theta \in \left(\frac{3\pi}{4}, \frac{5\pi}{4}\right)\), det (A) lies in the interval :"),
  opts(r"\(\left(\dfrac{3}{2}, 3\right]\)", r"\(\left(0, \dfrac{3}{2}\right]\)", r"\(\left[\dfrac{5}{2}, 4\right)\)", r"\(\left(1, \dfrac{5}{2}\right]\)"),
  ["A"],
  p(r"\(|A| = 2(1 + \sin^2\theta)\) ; \(\theta \in \left[\dfrac{3\pi}{4}, \dfrac{5\pi}{4}\right]\)",
    r"\(\sin^2\theta \in \left[0, \dfrac{1}{2}\right]\)",
    r"\(2\left(1 + \left[0, \dfrac{1}{2}\right]\right)\)",
    r"\(2\left[1, \dfrac{3}{2}\right]\)",
    r"\(\det A \in [2, 3]\)"))

q(19, "Complex Numbers and Quadratic Equations",
  p(r"Let \(z_1\) and \(z_2\) be two complex numbers satisfying \(|z_1| = 9\) and \(|z_2 - 3 - 4i| = 4\). Then the minimum value of \(|z_1 - z_2|\) is :"),
  opts(r"0", r"1", r"2", r"\(\sqrt{2}\)"),
  ["A"],
  p(r"\(|z_1| = 9\)",
    r"\(x^2 + y^2 = 81\)",
    r"\(|z_2 - 3i - 4| = 4\)",
    r"\((x - 3)^2 + (y - 4)^2 = 16\)",
    r"\(C_1C_2 = \sqrt{3^2 + 4^2} = 5\)",
    r"\(r_1 = 9\)",
    r"\(r_2 = 4\)",
    r"\(C_1C_2 = r_1 - r_2\)",
    r"Internal touching."))

q(20, "Binomial Theorem",
  p(r"If \({}^nC_4\), \({}^nC_5\) and \({}^nC_6\) are in A.P., then n can be :"),
  opts(r"11", r"12", r"9", r"14"),
  ["D"],
  p(r"\(2\,{}^nC_5 = {}^nC_4 + {}^nC_6\)",
    r"\(\Rightarrow \dfrac{2 \times n!}{(n - 1)!\,5!} = \dfrac{n!}{4!\,(n - 4)!} + \dfrac{n!}{6!\,(n - 6)!}\)",
    r"\(\Rightarrow \dfrac{2}{5(n - 5)} = \dfrac{1}{(n - 4)(n - 5)} + \dfrac{1}{30}\)",
    r"\(\Rightarrow n^2 - 21n + 98 = 0\)",
    r"\(\Rightarrow n = 14\) and \(n = 7\)"))

at(38)

q(21, "Trigonometric Functions",
  p(r"If the angle of elevation of a cloud from a point P which is 25 m above a lake be \(30^\circ\) and the angle of depression of reflection of the cloud in the lake from P be \(60^\circ\), then the height of the cloud (in meters) from the surface of the lake is :"),
  opts(r"45", r"42", r"50", r"60"),
  ["C"],
  p(r"\(\tan 30^\circ = \dfrac{h}{x}\)",
    img(21, 38, (185, 300, 570, 662), "point P is 25 m above the lake surface, level with M on the vertical through the cloud C; the cloud is h above M, N is the foot of that vertical on the lake surface, MN is 25 m, and the reflection of the cloud lies a further h + 25 below N; the elevation of C from P is 30 degrees and the depression of the reflection from P is 60 degrees, shown by a dashed line"),
    r"\(x = \sqrt{3}\,h\) \(\qquad \ldots\)(1)",
    r"\(\tan 60^\circ = \dfrac{h + 50}{x}\)",
    r"\(\sqrt{3}\,x = h + 50\)",
    r"\(\sqrt{3}(\sqrt{3}\,h) = h + 50\)",
    r"\(h = 25\)"),
  note="The printed working ends at h = 25 (the height of the cloud above P's level); the height from the lake surface is h + 25 = 50 m, option (3). The printed '+ 5' in the line before '(sqrt 3)(sqrt 3 h) = h + 50' was corrected to '+ 50'.")

q(22, "Continuity and Differentiability",
  p(r"Let f be a differentiable function such that \(f(1) = 2\) and \(f'(x) = f(x)\) for all \(x \in R\). If \(h(x) = f(f(x))\), then \(h'(1)\) is equal to :"),
  opts(r"\(4e\)", r"\(2e^2\)", r"\(4e^2\)", r"\(2e\)"),
  ["A"],
  p(r"\(f'(x) = f(x)\)",
    r"\(\ln(f(x)) = x + c\)",
    r"\(f(x) = e^{x + c}\)",
    r"\(f(x) = ke^x\)",
    r"\(f(1) = k \cdot e^1\)",
    r"\(2 = k \cdot e\)",
    r"\(k = 2/e\)",
    r"\(f(x) = ke^x\)",
    r"\(f'(x) = k \cdot e^x\)",
    r"\(h'(x) = f'(f(x)) \cdot f'(x)\)",
    r"\(h'(1) = f'(f(1)) \cdot f'(1)\)",
    r"\(= f'(2) \cdot \left(\dfrac{2}{e} \times e\right)\)",
    r"\(= \dfrac{2}{e} \cdot e^2 \cdot 2 = 4e\)"))

at(39)

q(23, "Three Dimensional Geometry",
  p(r"If an angle between the line, \(\dfrac{x + 1}{2} = \dfrac{y - 2}{1} = \dfrac{z - 3}{-2}\) and the plane, \(x - 2y - kz = 3\) is \(\cos^{-1}\left(\dfrac{2\sqrt{2}}{3}\right)\), then a value of k is :"),
  opts(r"\(\sqrt{\dfrac{3}{5}}\)", r"\(-\dfrac{5}{3}\)", r"\(-\dfrac{3}{5}\)", r"\(\sqrt{\dfrac{5}{3}}\)"),
  ["D"],
  p(r"Direction ratio of line are \(2, 1, -2\)",
    r"Normal vector of plane is \(\hat{i} - 2\hat{j} - k\hat{k}\)",
    r"\(\sin\alpha = \dfrac{(2\hat{i} - \hat{j} - 2\hat{k}) \cdot (\hat{i} - 2\hat{j} - k\hat{k})}{3\sqrt{1 + 4 + k^2}}\)",
    r"\(\sin\alpha = \dfrac{2k}{3\sqrt{k^2 + 5}}\) \(\qquad \ldots\)(1)",
    r"\(\cos\alpha = \dfrac{2\sqrt{2}}{3}\) \(\qquad \ldots\)(2)",
    r"Squaring and add",
    r"\(1 = \dfrac{4k^2}{9(k^2 + 5)} + \dfrac{4 \times 2}{9}\)",
    r"\(9k^2 + 45 = 4k^2 + 8(k^2 + 5)\)",
    r"\(k^2 = \dfrac{5}{3}\)",
    r"\(k = \sqrt{\dfrac{5}{3}}\)"))

q(24, "Straight Lines",
  p(r"If a straight line passing through the point P(\(-3\), 4) is such that its intercepted portion between the coordinate axes is bisected at P, then its equation is :"),
  opts(r"\(x - y + 7 = 0\)", r"\(4x - 3y + 24 = 0\)", r"\(4x + 3y = 0\)", r"\(3x - 4y + 25 = 0\)"),
  ["B"],
  p(r"\(a/2 = -3 \Rightarrow a = -6\)",
    r"\(b/2 = 4 \Rightarrow b = 8\)",
    img(24, 39, (185, 1010, 480, 1210), "a line cutting the y-axis at (0, b) and the x-axis at (a, 0), with the point (-3, 4) marked as the midpoint of the intercepted segment, and the origin O"),
    r"\(\dfrac{x}{-6} + \dfrac{y}{8} = 1\)",
    r"\(\dfrac{-4x + 3y}{24} = 1\)",
    r"\(-4x + 3y = 24\)",
    r"\(4x - 3y = -24\)",
    r"\(4x - 3y + 24 = 0\)"))

at(40)

q(25, "Vector Algebra",
  p(r"Let \(\vec{a}, \vec{b}\) and \(\vec{c}\) be three unit vectors, out of which vectors \(\vec{b}\) and \(\vec{c}\) are non-parallel. If \(\alpha\) and \(\beta\) are the angles which vector \(\vec{a}\) makes with vectors \(\vec{b}\) and \(\vec{c}\) respectively and \(\vec{a} \times (\vec{b} \times \vec{c}) = \dfrac{1}{2}\vec{b}\), then \(|\alpha - \beta|\) is equal to :"),
  opts(r"\(90^\circ\)", r"\(30^\circ\)", r"\(45^\circ\)", r"\(60^\circ\)"),
  ["B"],
  p(r"\((\vec{a} \cdot \vec{c})\vec{b} - (\vec{a} \cdot \vec{b})\vec{c} = \dfrac{1}{2}\vec{b}\)",
    r"\(\left(\vec{a} \cdot \vec{c} - \dfrac{1}{2}\right)\vec{b} - (\vec{a} \cdot \vec{b})\vec{c} = 0\)",
    r"\(\vec{a} \cdot \vec{c} = \dfrac{1}{2}\)",
    r"\(\cos\theta = \dfrac{1}{2}\)",
    r"\(\theta = \pi/3\)",
    r"\(\vec{a} \cdot \vec{b} = 0\)",
    r"\(\cos\theta = 0\)",
    r"\(\theta = \dfrac{\pi}{2}\)",
    r"\(|\alpha - \beta| = \left|\dfrac{\pi}{2} - \dfrac{\pi}{3}\right| = \dfrac{\pi}{6}\)"))

q(26, "Statistics",
  p(r"The mean and the variance of five observations are 4 and 5.20, respectively. If three of the observations are 3, 4 and 4 ; then the absolute value of the difference of the other two observations, is :"),
  opts(r"1", r"7", r"3", r"5"),
  ["B"],
  p(r"\(\dfrac{3 + 4 + 4 + x + y}{5} = 4\)",
    r"\(11 + x + y = 20\)",
    r"\(x + y = 9\)",
    r"\(\dfrac{1}{5}(9 + 16 + 16 + x^2 + y^2) - 16 = 5.2\)",
    r"\(41 + x^2 + y^2 = 106\)",
    r"\(x^2 + y^2 = 65\)",
    r"\((x + y)^2 - 2xy = 65\)",
    r"\(81 - 65 = 2xy\)",
    r"\(xy = 8\)",
    r"\((x - y)^2 = x^2 + y^2 - 2xy\)",
    r"\(= 65 - 2 \times 8 = 49\)",
    r"\(\therefore |x - y| = 7\)"))

at(41)

q(27, "Application of Derivatives",
  p(r"The tangent to the curve \(y = x^2 - 5x + 5\), parallel to the line \(2y = 4x + 1\), also passes through the point :"),
  opts(r"\(\left(\dfrac{1}{4}, \dfrac{7}{2}\right)\)", r"\(\left(-\dfrac{1}{8}, 7\right)\)",
       r"\(\left(\dfrac{7}{2}, \dfrac{1}{4}\right)\)", r"\(\left(\dfrac{1}{8}, -7\right)\)"),
  ["D"],
  p(r"\(\dfrac{dy}{dx} = 2x - 5\Big|_{x = x_1} = 2\)",
    r"\(2x_1 = 7 \Rightarrow x_1 = \dfrac{7}{2}\)",
    r"\(y_1 = \dfrac{49}{4} - \dfrac{35}{2} + 5\)",
    r"\(= \dfrac{49 - 70 + 20}{4} = -\dfrac{1}{4}\)",
    r"\(y + \dfrac{1}{4} = 2\left(x - \dfrac{7}{2}\right)\) \(\qquad \left(\dfrac{7}{2}, -\dfrac{1}{4}\right)\)",
    r"\(4y + 1 = 8x - 28 \Rightarrow 8x - 4y - 29 = 0\)",
    r"Now check options \(x = \dfrac{1}{8}, y = -7\)"))

q(28, "Determinants",
  p(r"The set of all values of \(\lambda\) for which the system of linear equations",
    r"\(x - 2y - 2z = \lambda x\)",
    r"\(x + 2y + z = \lambda y\)",
    r"\(-x - y = \lambda z\)",
    r"has a non-trivial solutions :"),
  opts(r"is an empty set", r"contains more than two elements", r"is a singleton", r"contains exactly two elements"),
  ["C"],
  p(r"\(\begin{vmatrix} \lambda - 1 & 2 & 2 \\ 1 & 2 - \lambda & 1 \\ 1 & 1 & \lambda \end{vmatrix} = 0\)",
    r"\((\lambda - 1)(2\lambda - \lambda^2 - 1) - 2(\lambda - 1) + 2(1 - 2 + \lambda) = 0\)",
    r"\(= (\lambda - 1)^3 = 0\)",
    r"\(\lambda = 1\) is a singleton"))

at(42)

q(29, "Complex Numbers and Quadratic Equations",
  p(r"The number of integral values of m for which the quadratic expression, \((1 + 2m)x^2 - 2(1 + 3m)x + 4(1 + m)\), \(x \in R\), is always positive, is :"),
  opts(r"7", r"8", r"3", r"6"),
  ["A"],
  p(r"\((1 + 2m)x^2 - 2(1 + 3m)x + 4(1 + m)\) is always positive, hence",
    r"\(2m + 1 \gt 0\) and \(D \lt 0\)",
    r"\(m \gt -1/2\)",
    r"\(4(1 + 3m)^2 - 4(1 + 2m)\,4(1 + m) \lt 0\)",
    r"\(m^2 - 6m - 3 \lt 0\)",
    r"\(3 - \sqrt{12} \lt m \lt 3 + \sqrt{12}\)",
    r"Integral value of \(m = \{0, 1, 2, 3, 4, 5, 6\}\)"))

q(30, "Binomial Theorem",
  p(r"The total number of irrational terms in the binomial expansion of \((7^{1/5} - 3^{1/10})^{60}\) is :"),
  opts(r"54", r"55", r"49", r"48"),
  ["A"],
  p(r"General term \(T_{r+1} = {}^{60}C_r \cdot 7^{\frac{60 - r}{5}} \cdot 3^{\frac{r}{10}}\)",
    r"For rational term",
    r"\(r = 0, 10, 20, 30, 40, 50, 60\)",
    r"No. of rational terms = 7",
    r"Number of irrational terms = 54"))

paper.save()
