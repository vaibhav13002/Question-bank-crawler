"""16 Mar 2021 Shift 2, Maths (Q1-Q30), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2021-03-16-s2-mat")
q, img, at = paper.q, paper.img, paper.at

NUM_NOTE = "The PDF numbers the Numerical Value section 1 to 10 again; numbered 21 to 30 here to follow Section A."

at(2)

q(1, "Conic Sections",
  p(r"If the points of intersections of the ellipse \(\frac{x^2}{16} + \frac{y^2}{b^2} = 1\) and the circle \(x^2 + y^2 = 4b\), \(b \gt 4\) lie on the curve \(y^2 = 3x^2\), then b is equal to:"),
  opts("6", "12", "5", "10"),
  ["B"],
  p(r"Let intersection point \(P(t, \pm\sqrt{3}t)\) on the curve \(y^2 = 3x^2\)",
    r"\(x^2 + y^2 = 4b\)",
    r"\(\Rightarrow t^2 + 3t^2 = 4b\)",
    r"\(\Rightarrow t^2 = b\)",
    r"\(\frac{x^2}{16} + \frac{y^2}{b^2} = 1 \Rightarrow \frac{t^2}{16} + \frac{3t^2}{b^2} = 1\)",
    r"\(\Rightarrow \frac{b}{16} + \frac{3b}{b^2} = 1\)",
    r"\(\Rightarrow b^2 - 16b + 48 = 0\)",
    r"\(\Rightarrow (b - 12)(b - 4) = 0\)",
    r"\(\Rightarrow b = 12 \quad \therefore (b \gt 4)\)"))

q(2, "Complex Numbers and Quadratic Equations",
  p(r"Let \(P(x) = x^2 + bx + c\) be a quadratic polynomial with real coefficients such that \(\int_0^1 P(x)dx = 1\) and \(P(x)\) leaves remainder 5 when it is divided by \((x - 2)\). Then the value of \(9(b + c)\) is equal to :"),
  opts("11", "9", "7", "15"),
  ["C"],
  p(r"\(P(x) = x^2 + bx + c\)",
    r"\(P(2) = 5\)",
    r"\(5 = 4 + 2b + c \Rightarrow 2b + c = 1\) ............(1)",
    r"\(\int_0^1 (x^2 + bx + c)dx = 1 \Rightarrow \left.\frac{x^3}{3} + \frac{bx^2}{2} + cx\right|_0^1 = 1\)",
    r"\(\frac{b}{2} + c = \frac{2}{3} \Rightarrow b + 2c = \frac{4}{3}\) .............(2)",
    "After solving (1) & (2) we get",
    r"\(b = \frac{2}{9}\) & \(c = \frac{5}{9}\)",
    r"So, \(9(b + c) = 9\left(\frac{2}{9} + \frac{5}{9}\right) = 7\)"))

at(3)

q(3, "Conic Sections",
  p(r"Let C be the locus of the mirror image of a point on the parabola \(y^2 = 4x\) with respect to the line \(y = x\). Then the equation of tangent to C at \(P(2, 1)\) is :"),
  opts(r"\(x + 3y = 5\)", r"\(2x + y = 5\)", r"\(x + 2y = 4\)", r"\(x - y = 1\)"),
  ["D"],
  p(img(3, 3, (170, 290, 505, 545), "The parabola y squared equals 4x with the points (t squared, 2t) on it, the line y equals x, and the mirror image curve through the origin with the point (2t, t squared) on it"),
    r"Let parametric point on \(y^2 = 4x\) be \(P(t^2, 2t)\)",
    r"Now image of \(P(t^2, 2t)\) about \(y = x\) is",
    r"\(P'(2t, t^2)\)",
    r"So locus of \(P'\) is \(x^2 = 4y\) as \(x = 2t,\ y = t^2\)",
    r"Now tangent of curve \(C : x^2 = 4y\) at \((2, 1)\)",
    r"\(x \cdot 2 = \frac{4(y + 1)}{2}\)",
    r"\(x - y - 1 = 0\)"))

q(4, "Straight Lines",
  p(r"Let \(A(-1, 1)\), \(B(3, 4)\) and \(C(2, 0)\) be given three points. A line \(y = mx\), \(m \gt 0\), intersects lines AC and BC at point P and Q respectively. Let \(A_1\) and \(A_2\) be the areas of \(\triangle ABC\) and \(\triangle PQC\) respectively, such that \(A_1 = 3A_2\), then the value of m is equal to :"),
  opts("2", "1", r"\(\frac{4}{15}\)", "3"),
  ["B"],
  p(r"Area of \(\triangle ABC = \frac{1}{2}\left|\begin{vmatrix} -1 & 1 & 1 \\ 2 & 0 & 1 \\ 3 & 4 & 1 \end{vmatrix}\right| = \frac{13}{2}\)",
    r"Equation of line AC is \(\rightarrow y - 1 = -\frac{1}{3}(x + 1)\)",
    r"Equation of line BC is \(\rightarrow y - 4 = 4(x - 3)\)",
    r"\(P\left(\frac{2}{3m + 1}, \frac{2m}{3m + 1}\right)\) & \(Q\left(\frac{8}{4 - m}, \frac{8m}{4 - m}\right)\)",
    r"Area of \(\triangle PQC = \frac{1}{2}\left|\begin{vmatrix} 2 & 0 & 1 \\ \frac{2}{3m + 1} & \frac{2m}{3m + 1} & 1 \\ \frac{8}{4 - m} & \frac{8m}{4 - m} & 1 \end{vmatrix}\right|\)",
    r"\(\frac{13}{6} = \frac{1}{2}\left|\frac{4m}{3m + 1} - \frac{16m}{4 - m}\right|\)",
    r"\(\frac{13}{3} = \left|\frac{52m^2}{11m - 3m^2 + 4}\right| \Rightarrow \frac{1}{3} = \frac{4m^2}{|3m^2 - 11m - 4|}\)",
    r"Take +ve sign \(3m^2 - 11m - 4 = 12m^2 \Rightarrow 9m^2 + 11m + 4 = 0 \rightarrow\) No solution.",
    r"Take \(-\)ve sign \(3m^2 - 11m - 4 = -12m^2 \Rightarrow 15m^2 - 11m - 4 = 0 \Rightarrow m = 1,\ \frac{-4}{5}\)"))

at(4)

q(5, "Determinants",
  p(r"The maximum value of \(f(x) = \begin{vmatrix} \sin^2 x & 1 + \cos^2 x & \cos 2x \\ 1 + \sin^2 x & \cos^2 x & \cos 2x \\ \sin^2 x & \cos^2 x & \sin 2x \end{vmatrix}\), \(x \in R\) is :"),
  opts("5", r"\(\sqrt{5}\)", r"\(\frac{3}{4}\)", r"\(\sqrt{7}\)"),
  ["B"],
  p(r"\(|A| = \begin{vmatrix} \sin^2 x & 1 + \cos^2 x & \cos 2x \\ 1 + \sin^2 x & \cos^2 x & \cos 2x \\ \sin^2 x & \cos^2 x & \sin 2x \end{vmatrix}\)",
    r"\(C_1 \rightarrow C_1 + C_2\)",
    r"\(|A| = \begin{vmatrix} 2 & 1 + \cos^2 x & \cos 2x \\ 2 & \cos^2 x & \cos 2x \\ 1 & \cos^2 x & \sin 2x \end{vmatrix}\)",
    r"\(R_1 \rightarrow R_1 - R_2\)",
    r"\(|A| = \begin{vmatrix} 0 & 1 & 0 \\ 2 & \cos^2 x & \cos 2x \\ 1 & \cos^2 x & \sin 2x \end{vmatrix}\)",
    r"\(|A| = \cos 2x - 2\sin 2x\)",
    r"\(|A|_{\max} = \sqrt{5}\)"))

at(5)

q(6, "Inverse Trigonometric Functions",
  p(r"Given that the inverse trigonometric functions take principal values only. Then, the number of real values of x which satisfy \(\sin^{-1}\left(\frac{3x}{5}\right) + \sin^{-1}\left(\frac{4x}{5}\right) = \sin^{-1}x\) is equal to :"),
  opts("2", "3", "0", "1"),
  ["B"],
  p(r"\(\sin^{-1}\frac{3x}{5} + \sin^{-1}\frac{4x}{5} = \sin^{-1}x\)",
    "Taking sine both sides, we get",
    r"\(\frac{3x}{25}\sqrt{25 - 16x^2} + \frac{4x}{25}\sqrt{25 - 9x^2} = x\)",
    r"\(3x\sqrt{25 - 16x^2} + 4x\sqrt{25 - 9x^2} = 25x\)",
    r"\(\Rightarrow x = 0\)",
    r"if \(x \neq 0\)",
    r"\(3\sqrt{25 - 16x^2} + 4\sqrt{25 - 9x^2} = 25\)",
    r"\(3\sqrt{25 - 16x^2} = 25 - 4\sqrt{25 - 9x^2}\)",
    r"\(9(25 - 16x^2) = 625 + 16(25 - 9x^2) - 200\sqrt{25 - 9x^2}\)",
    r"\(225 - 144x^2 = 625 + 400 - 144x^2 - 200\sqrt{25 - 9x^2}\)",
    r"\(25 - 9x^2 = 16\)",
    r"\(9 = 9x^2\)",
    r"\(x = \pm 1\)",
    r"Solutions : \(x = 0, +1, -1\)"))

q(7, "Differential Equations",
  p(r"If \(y = y(x)\) is the solution of the differential equation \(\frac{dy}{dx} + (\tan x)y = \sin x\), \(0 \le x \le \frac{\pi}{3}\), with \(y(0) = 0\), then \(y\left(\frac{\pi}{4}\right)\) equal to :"),
  opts(r"\(\left(\frac{1}{2\sqrt{2}}\right)\log_e 2\)", r"\(\log_e 2\)", r"\(\frac{1}{4}\log_e 2\)", r"\(\frac{1}{2}\log_e 2\)"),
  ["A"],
  p(r"\(\frac{dy}{dx} + \tan x \cdot y = \sin x\)",
    r"I.F. \(= e^{\int \tan x\,dx} = e^{\ln\sec x} = \sec x\)",
    r"\(y \cdot \sec x = \int \sin x \cdot \sec x\,dx + c\)",
    r"\(y\sec x = \ln\sec x + c\)",
    r"\(y(0) = 0 \Rightarrow c = 0\)",
    r"\(\therefore y = \cos x\,\ln\sec x\)",
    r"\(\therefore y\left(\frac{\pi}{4}\right) = \frac{1}{\sqrt{2}}\ln\sqrt{2}\)"))

at(6)

q(8, "Vector Algebra",
  p(r"Let \(\vec{a} = \hat{i} + 2\hat{j} - 3\hat{k}\) and \(\vec{b} = 2\hat{i} - 3\hat{j} + 5\hat{k}\). If \(\vec{r} \times \vec{a} = \vec{b} \times \vec{r}\), \(\vec{r} \cdot (\alpha\hat{i} + 2\hat{j} + \hat{k}) = 3\) and \(\vec{r} \cdot (2\hat{i} + 5\hat{j} - \alpha\hat{k}) = -1\), \(\alpha \in R\), then the value of \(\alpha + |\vec{r}|^2\) is equal to :"),
  opts("9", "15", "11", "13"),
  ["B"],
  p(r"\(\vec{r} \times \vec{a} - \vec{b} \times \vec{r} = \vec{0}\)",
    r"\(\Rightarrow \vec{r} \times \vec{a} + \vec{r} \times \vec{b} = \vec{0}\)",
    r"\(\Rightarrow \vec{r} \times (\vec{a} + \vec{b}) = \vec{0}\)",
    r"\(\Rightarrow \vec{r} = \lambda(\vec{a} + \vec{b}) = \lambda(3\hat{i} - \hat{j} + 2\hat{k})\)",
    r"Also \(\vec{r} \cdot (\alpha\hat{i} + 2\hat{j} + \hat{k}) = 3\),",
    r"\(\therefore \lambda(3\alpha - 2 + 2) = 3\)",
    r"\(\therefore \lambda\alpha = 1\)",
    r"\(\vec{r} \cdot (2\hat{i} + 5\hat{j} - \alpha\hat{k}) = -1\)",
    r"\(\lambda(6 - 5 - 2\alpha) = -1\)",
    r"\(\lambda(1 - 2\alpha) = -1\)",
    r"\(\lambda - 2 = -1\)",
    r"\(\lambda = 1\)",
    r"\(\lambda\alpha = 1 \Rightarrow \alpha = 1\)",
    r"\(\vec{r} = 3\hat{i} - \hat{j} + 2\hat{k}\)",
    r"\(\therefore \alpha + |\vec{r}|^2 = 1 + (9 + 1 + 4) = 15\)"))

q(9, "Differential Equations",
  p(r"Let \(C_1\) be the curve obtained by the solution of differential equation \(2xy\frac{dy}{dx} = y^2 - x^2\), \(x \gt 0\). Let the curve \(C_2\) be the solution of \(\frac{2xy}{x^2 - y^2} = \frac{dy}{dx}\). If both the curves pass through \((1, 1)\), then the area enclosed by the curves \(C_1\) and \(C_2\) is equal to :"),
  opts(r"\(\pi - 1\)", r"\(\frac{\pi}{4} + 1\)", r"\(\pi + 1\)", r"\(\frac{\pi}{2} - 1\)"),
  ["D"],
  p(r"\(C_1 \rightarrow \frac{dy}{dx} = \frac{y^2 - x^2}{2xy} \Rightarrow v + x\frac{dv}{dx} = \frac{v^2 - 1}{2v}\)",
    r"\(\Rightarrow x\frac{dv}{dx} = \frac{-(1 + v^2)}{2v} \Rightarrow \int\frac{2v}{(1 + v^2)}dv = -\int\frac{dx}{x}\)",
    r"\(\Rightarrow \ell n(1 + v^2) = -\ell nx + C\)",
    r"passes through \((1, 1) \rightarrow C = \ell n2\)",
    r"equation \(\rightarrow \ell n\left(1 + \frac{y^2}{x^2}\right) = -\ell nx + \ell n2\)",
    r"\(\Rightarrow x^2 + y^2 - 2x = 0\)",
    r"\(C_2 \rightarrow \frac{dy}{dx} = \frac{2xy}{x^2 - y^2} \Rightarrow v + x\frac{dv}{dx} = \frac{2v}{(1 - v^2)} \Rightarrow x\frac{dv}{dx} = \frac{v + v^3}{1 - v^2}\)",
    r"\(\Rightarrow \frac{(1 - v^2)}{v(1 + v^2)}dv = \frac{dx}{x} \Rightarrow \int -\frac{\left(1 - \frac{1}{v^2}\right)}{\left(v + \frac{1}{v}\right)}dv = \int\frac{dx}{x}\)",
    r"\(= -\ell n\left(v + \frac{1}{v}\right) = \ell nx + C\)",
    r"passes through \((1, 1) \Rightarrow C = -\ell n2\)",
    r"equation \(\rightarrow -\ell n\left(\frac{y}{x} + \frac{x}{y}\right) = \ell nx - \ell n2 \Rightarrow x^2 + y^2 - 2y = 0\)",
    img(9, 7, (170, 590, 450, 810), "Two circles through the origin O and the point (1, 1), one centred on the x-axis side and one on the y-axis side, with their common lens-shaped region shaded"),
    r"Area \(2\int_0^1 \left(\sqrt{2x - x^2} - x\right)dx\)",
    r"\(= 2\int_0^1 \left(\sqrt{1 - (x - 1)^2} - x\right)dx\)",
    r"\(2\left(\frac{(x - 1)}{2}\sqrt{2x - x^2} + \frac{1}{2}\sin^{-1}(x - 1) - \frac{x^2}{2}\right)_0^1\)",
    r"\(= 2\left(\frac{-1}{2} + \frac{\pi}{4}\right) = \frac{\pi}{2} - 1\)"))

at(7)

q(10, "Relations and Functions",
  p(r"Let \(A = \{2, 3, 4, 5, \ldots, 30\}\) and '\(\simeq\)' be an equivalence relation on \(A \times A\), defined by \((a, b) \simeq (c, d)\), if and only if \(ad = bc\). Then the number of ordered pairs which satisfy this equivalence relation with ordered pair \((4, 3)\) is equal to:"),
  opts("8", "7", "5", "6"),
  ["B"],
  p(r"\(ad = bc\)",
    r"\(\frac{a}{b} = \frac{c}{d}\)",
    r"\(\Rightarrow \frac{4}{3} = \frac{c}{d}\)",
    r"\(\Rightarrow c = \frac{4d}{3}\) So, \(d = 3k\).",
    r"\(d = 3, 6, 9 \ldots 21\).",
    r"\(\therefore\) The number of pairs equivalent to \((4, 3)\) is 7."))

at(8)

q(11, "Three Dimensional Geometry",
  p(r"If the foot of the perpendicular from point \((4, 3, 8)\) on the line \(L_1 : \frac{x - a}{\ell} = \frac{y - 2}{3} = \frac{z - b}{4}\), \(\ell \neq 0\) is \((3, 5, 7)\), then the shortest distance between the line \(L_1\) and line \(L_2 : \frac{x - 2}{3} = \frac{y - 4}{4} = \frac{z - 5}{5}\) is equal to :"),
  opts(r"\(\sqrt{\frac{2}{3}}\)", r"\(\frac{1}{2}\)", r"\(\frac{1}{\sqrt{3}}\)", r"\(\frac{1}{\sqrt{6}}\)"),
  ["D"],
  p(r"Direction ratio of line \(L_1 : \frac{x - a}{\ell} = \frac{y - 2}{3} = \frac{z - b}{4}\) is \(\ell, 3, 4\).",
    r"Let \(P(4, 3, 8)\), \(Q(3, 5, 7)\)",
    r"Now, direction ratio of \(PQ = -1, 2, -1\)",
    r"\(\therefore PQ \perp L_1 \Rightarrow -\ell + 6 - 4 = 0 \Rightarrow \ell = 2\)",
    r"Now, point \(Q(3, 5, 7)\) satisfies the line \(L_1\)",
    r"\(\Rightarrow a = 1\) & \(b = 3\)",
    r"Now, shortest distance between \(L_1 : \frac{x - 1}{2} = \frac{y - 2}{3} = \frac{z - 3}{4}\) and \(L_2 : \frac{x - 2}{3} = \frac{y - 4}{4} = \frac{z - 5}{5}\)",
    r"Shortest distance \(= \frac{(\vec{b}_1 \times \vec{b}_2) \cdot (\vec{a}_2 - \vec{a}_1)}{|\vec{b}_1 \times \vec{b}_2|}\)",
    r"\(\vec{b}_1 \times \vec{b}_2 = \begin{vmatrix} \hat{i} & \hat{j} & \hat{k} \\ 2 & 3 & 4 \\ 3 & 4 & 5 \end{vmatrix} = -\hat{i} + 2\hat{j} - \hat{k}\)",
    r"\(\vec{a}_2 - \vec{a}_1 = \hat{i} + 2\hat{j} + 2\hat{k}\)",
    r"\(d = \frac{(-\hat{i} + 2\hat{j} - \hat{k})(\hat{i} + 2\hat{j} + 2\hat{k})}{\sqrt{1 + 4 + 1}} = \frac{1}{\sqrt{6}}\)"))

q(12, "Three Dimensional Geometry",
  p(r"If \((x, y, z)\) be an arbitrary point lying on a plane P which passes through the points \((42, 0, 0)\), \((0, 42, 0)\) and \((0, 0, 42)\) then the value of the expression",
    r"\(3 + \frac{x - 11}{(y - 19)^2(z - 12)^2} + \frac{y - 19}{(x - 11)^2(z - 12)^2} + \frac{z - 12}{(x - 11)^2(y - 19)^2} + \frac{x + y + z}{14(x - 11)(y - 19)(z - 12)}\)",
    "is equal to :"),
  opts("3", "-45", "0", "39"),
  ["A"],
  p(r"Equation of plane \(x + y + z = 42\)",
    r"Let \(x - 11 = \alpha\) ; \(y - 19 = \beta\) & \(z - 12 = \gamma\)",
    r"So, \(\alpha + \beta + \gamma = 0\)",
    r"\(\Rightarrow 3 + \frac{\alpha}{\beta^2\gamma^2} + \frac{\beta}{\alpha^2\gamma^2} + \frac{\gamma}{\alpha^2\beta^2} - \frac{42}{14\alpha\beta\gamma}\)",
    r"\(\Rightarrow 3 + \frac{\alpha^3 + \beta^3 + \gamma^3}{\alpha^2\beta^2\gamma^2} - \frac{3}{\alpha\beta\gamma} \Rightarrow 3 + \frac{\alpha^3 + \beta^3 + \gamma^3 - 3\alpha\beta\gamma}{\alpha^2\beta^2\gamma^2} = 3\)"))

at(9)

q(13, "Continuity and Differentiability",
  p(r"Let \(f : S \rightarrow S\) where \(S = (0, \infty)\) be a twice differentiable function such that \(f(x + 1) = xf(x)\). If \(g : S \rightarrow R\) be defined as \(g(x) = \log_e f(x)\), then the value of \(|g''(5) - g''(1)|\) is equal to :"),
  opts("1", r"\(\frac{205}{144}\)", r"\(\frac{187}{144}\)", r"\(\frac{197}{144}\)"),
  ["B"],
  p(r"\(g(x + 1) = \ell n f(x + 1)\)",
    r"\(g(x + 1) = \ell n\,xf(x)\)",
    r"\(g(x + 1) = \ell n\,x + g(x)\)",
    r"\(g'(x + 1) = \frac{1}{x} + g'(x)\)",
    r"\(g''(x + 1) = \frac{-1}{x^2} + g''(x)\)",
    r"\(g''(x + 1) - g''(x) = \frac{-1}{x^2}\) ..........(i)",
    r"Putting \(x = 4, 3, 2, 1\) respectively in equation (i), we get",
    r"\(g''(5) - g''(4) = \frac{-1}{16}\) .............(ii)",
    r"\(g''(4) - g''(3) = \frac{-1}{9}\) ...................(iii)",
    r"\(g''(3) - g''(2) = \frac{-1}{4}\) ..............(iv)",
    r"\(g''(2) - g''(1) = -1\) ................(v)",
    "After adding eqn. (ii), (iii), (iv), (v), we get",
    r"\(|g''(5) - g''(1)| = \left|\frac{-1}{16} - \frac{1}{9} - \frac{1}{4} - 1\right| = \frac{205}{144}\)"))

at(10)

q(14, "Integrals",
  p(r"Consider the integral \(I = \int_0^{10} \frac{[x]e^{[x]}}{e^{x - 1}}dx\), where \([x]\) denotes the greatest integer less than or equal to \(x\). Then the value of \(I\) is equal to :"),
  opts(r"\(45(e - 1)\)", r"\(9(e - 1)\)", r"\(45(e + 1)\)", r"\(9(e + 1)\)"),
  ["A"],
  p(r"\(I = \int_0^{10} \frac{[x]e^{[x]}}{e^{x - 1}}dx\)",
    r"\(= \sum_{n=0}^{9} \int_n^{n+1} \frac{ne^n}{e^{x - 1}}dx\)",
    r"\(= \sum_{n=0}^{9} \int_n^{n+1} ne^n e^{1 - x}dx\)",
    r"\(= \sum_{n=0}^{9} ne^n\left(-e^{1 - x}\right)\Big|_n^{n+1}\)",
    r"\(= -\sum_{n=0}^{9} ne^n(e^{-n} - e^{1 - n})\)",
    r"\(= -\sum_{n=0}^{9} n(1 - e) = 45(e - 1)\)"))

q(15, "Conic Sections",
  p(r"Let the lengths of intercepts on x-axis and y-axis made by the circle \(x^2 + y^2 + ax + 2ay + c = 0\), \((a \lt 0)\) be \(2\sqrt{2}\) and \(2\sqrt{5}\), respectively. Then the shortest distance from origin to a tangent to this circle which is perpendicular to the line \(x + 2y = 0\), is equal to :"),
  opts(r"\(\sqrt{6}\)", r"\(\sqrt{10}\)", r"\(\sqrt{11}\)", r"\(\sqrt{7}\)"),
  ["A"],
  p(r"Circle is \(x^2 + y^2 + ax + 2ay + c = 0\)",
    r"\(2\sqrt{\frac{a^2}{4} - c} = 2\sqrt{2} \Rightarrow \frac{a^2}{4} - c = 2\) .....(i)",
    r"\(2\sqrt{a^2 - c} = 2\sqrt{5} \Rightarrow a^2 - c = 5\) .....(ii)",
    "Equation (ii) \\(-\\) (i)",
    r"\(\frac{3}{4}a^2 = 3 \Rightarrow a^2 = 4 \Rightarrow c = -1\)",
    r"Now let equation of tangent be \(2x - y + \lambda = 0\)",
    r"Centre of circle is \(\left(\frac{-a}{2}, -a\right)\) and radius \(\sqrt{\frac{5a^2}{4} - c} = \sqrt{6}\)",
    r"\(\Rightarrow \frac{|-a + a + \lambda|}{\sqrt{5}} = \sqrt{6} \quad \therefore \lambda = \pm\sqrt{30}\)",
    r"\(\therefore\) So distance of tangent to the circle from origin \(= \frac{|0 + 0 + \lambda|}{\sqrt{5}} = \sqrt{6}\)"))

at(11)

q(16, "Continuity and Differentiability",
  p(r"Let \(\alpha \in R\) be such that the function \(f(x) = \begin{cases} \frac{\cos^{-1}(1 - \{x\}^2)\sin^{-1}(1 - \{x\})}{\{x\} - \{x\}^3}, & x \neq 0 \\ \alpha, & x = 0 \end{cases}\) is continuous at \(x = 0\), where \(\{x\} = x - [x]\), \([x]\) is greatest integer less than or equal to \(x\). Then :"),
  opts(r"\(\alpha = 0\)", r"\(\alpha = \frac{\pi}{\sqrt{2}}\)", r"\(\alpha = \frac{\pi}{4}\)", r"no such \(\alpha\) exists"),
  ["D"],
  p("L.H.L",
    r"\(\lim_{x \to 0^-} \frac{\cos^{-1}(1 - \{x\}^2)\sin^{-1}(1 - \{x\})}{\{x\}(1 - \{x\})(1 + \{x\})}\)",
    r"\(\lim_{x \to 0^-} \frac{\cos^{-1}(1 - (1 + x)^2)\sin^{-1}(-x)}{(1 + x)(-x)(2 + x)} = \frac{\pi}{4}\)",
    "R.H.L",
    r"\(\because \{h\} = h\)",
    r"\(\lim_{x \to 0^+} \frac{\cos^{-1}(1 - \{x\}^2)\sin^{-1}(1 - \{x\})}{\{x\}(1 - \{x\})(1 + \{x\})}\)",
    r"\(= \lim_{x \to 0^+} \frac{\cos^{-1}(1 - x^2)\sin^{-1}(1 - x)}{(x)(1 - x^2)}\)",
    r"\(= \frac{\pi}{\sqrt{2}}\)",
    r"\(\because\) LHL \(\neq\) RHL",
    r"No value of \(\alpha\) exists."))

q(17, "Complex Numbers and Quadratic Equations",
  p(r"The least value of \(|z|\) where \(z\) is complex number which satisfies the inequality \(\exp\left(\frac{(|z| + 3)(|z| - 1)}{||z| + 1|}\log_e 2\right) \ge \log_{\sqrt{2}}|5\sqrt{7} + 9i|\), \(i = \sqrt{-1}\), is equal to :"),
  opts("2", r"\(\sqrt{5}\)", "3", "8"),
  ["C"],
  p(r"\(|z| = t\) (let)",
    r"\(\Rightarrow 2^{\frac{(t + 3)(t - 1)}{t + 1}} \ge \log_{\sqrt{2}}16\)",
    r"\(\Rightarrow 2^{\frac{(t + 3)(t - 1)}{t + 1}} \ge 2^3\)",
    r"\(\Rightarrow \frac{(t + 3)(t - 1)}{t + 1} \ge 3 \Rightarrow \frac{(t + 2)(t - 3)}{t + 1} \ge 0 \Rightarrow t_{\min} = 3\)",
    r"\(|z|_{\min} = 3\)"))

at(12)

q(18, "Permutations and Combinations",
  p(r"Consider a rectangle ABCD having 5, 7, 6, 9 points in the interior of the line segments AB, CD, BC, DA respectively. Let \(\alpha\) be the number of triangles having these points from different sides as vertices and \(\beta\) be the number of quadrilaterals having these points from different sides as vertices. Then \((\beta - \alpha)\) is equal to :"),
  opts("1173", "717", "795", "1890"),
  ["B"],
  p(img(18, 12, (180, 575, 420, 750), "Rectangle ABCD with A at the bottom left, B bottom right, C top right, D top left, and dots marked in the interior of each side: 5 on AB, 7 on CD, 6 on BC and 9 on DA"),
    r"Number of triangles \((\alpha) = 9 \times 6 \times 7 + 9 \times 7 \times 5 + 5 \times 7 \times 6 + 5 \times 6 \times 9\)",
    r"\(= 378 + 315 + 210 + 270 = 1173\)",
    r"Number of quadrilaterals \((\beta) = 5 \times 7 \times 6 \times 9 = 1890\)",
    r"So, \(|\beta - \alpha| = |1890 - 1173| = 717\)"))

q(19, "Probability",
  p(r"Let A denote the event that a 6-digit integer formed by 0, 1, 2, 3, 4, 5, 6 without repetitions, be divisible by 3. Then probability of event A is equal to :"),
  opts(r"\(\frac{4}{9}\)", r"\(\frac{3}{7}\)", r"\(\frac{11}{27}\)", r"\(\frac{9}{56}\)"),
  ["A"],
  p("Favourable cases",
    "1 2 3 4 5 6",
    "0 1 2 4 5 6",
    "0 1 2 3 4 5",
    r"Total favourable numbers which could be formed by the above selection of numbers is \(= 6! + 2 \cdot 6! - 5! = 16 \cdot 5!\)",
    r"Total numbers (six digit) which can be formed the given digits is \(6! + {}^6C_5(6! - 5!) = 36 \cdot 5!\)",
    r"Required probability \(= \frac{16 \cdot 5!}{36 \cdot 5!} = \frac{4}{9}\)"))

at(13)

q(20, "Application of Derivatives",
  p(r"Let f be a real valued function, defined on \(R - \{-1, 1\}\) and given by \(f(x) = 3\log_e\left|\frac{x - 1}{x + 1}\right| - \frac{2}{x - 1}\). Then in which of the following intervals, function \(f(x)\) is increasing ?"),
  opts(r"\(\left(-\infty, \frac{1}{2}\right] - \{-1\}\)", r"\((-\infty, \infty) - \{-1, 1\}\)",
       r"\((-\infty, -1) \cup \left(\left[\frac{1}{2}, \infty\right) - \{1\}\right)\)", r"\(\left(-1, \frac{1}{2}\right]\)"),
  ["C"],
  p(r"\(f'(x) = 3\left(\frac{x + 1}{x - 1}\right)\cdot\frac{2}{(x + 1)^2} + \frac{2}{(x - 1)^2}\)",
    r"\(= \frac{6}{x^2 - 1} + \frac{2}{(x - 1)^2}\)",
    r"\(= \frac{6(x - 1) + 2(x + 1)}{(x - 1)^2(x + 1)}\)",
    r"\(f'(x) = \frac{8x - 4}{(x + 1)(x - 1)^2} = \frac{4(2x - 1)}{(x + 1)(x - 1)^2}\)",
    r"\(\therefore f'(x) \ge 0\ \forall\ x \in (-\infty, -1) \cup \left[\frac{1}{2}, 1\right) \cup (1, \infty)\)"))

q(21, "Binomial Theorem",
  p(r"Let n be a positive integer. Let \(A = \sum_{k=0}^{n}(-1)^k\,{}^nC_k\left[\left(\frac{1}{2}\right)^k + \left(\frac{3}{4}\right)^k + \left(\frac{7}{8}\right)^k + \left(\frac{15}{16}\right)^k + \left(\frac{31}{32}\right)^k\right]\). If \(63A = 1 - \frac{1}{2^{30}}\), then n is equal to _________ :"),
  [], {"value": 6, "tolerance": 0},
  p(r"\(A = \left(\frac{1}{2}\right)^n + \left(\frac{1}{4}\right)^n + \left(\frac{1}{8}\right)^n + \left(\frac{1}{16}\right)^n + \left(\frac{1}{32}\right)^n\)",
    r"\(\frac{1}{2^n} + \frac{1}{2^{2n}} + \frac{1}{2^{3n}} + \frac{1}{2^{4n}} + \frac{1}{2^{5n}}\)",
    r"\(= \frac{1}{2^n}\left(\frac{\left(\frac{1}{2^n}\right)^5 - 1}{\frac{1}{2^n} - 1}\right) = \frac{1}{2^{5n}}\left(\frac{2^{5n} - 1}{2^n - 1}\right) = A\)",
    r"\(63A = \frac{63}{2^{5n}}\left(\frac{2^{5n} - 1}{2^n - 1}\right)\)",
    r"\(\Rightarrow \frac{63}{2^n - 1}\left(1 - \frac{1}{2^{5n}}\right) = \left(1 - \frac{1}{2^{30}}\right)\)",
    r"\(\Rightarrow n = 6\)"),
  note=NUM_NOTE)

at(14)

q(22, "Trigonometric Functions",
  p(r"In \(\triangle ABC\), the lengths of sides AC and AB are 12 cm and 5cm, respectively. If the area of \(\triangle ABC\) is 30 cm\(^2\) and R and r are respectively the radii of circumcircle and incircle of \(\triangle ABC\), then the value of \(2R + r\) (in cm) is equal to :"),
  [], {"value": 15, "tolerance": 0},
  p(r"\(\Delta = \frac{1}{2}bc\sin A\)",
    img(22, 14, (455, 500, 590, 645), "Right triangle ABC with the right angle at A, AB = 5 vertical, AC = 12 horizontal and hypotenuse BC = 13"),
    r"\(30 = \frac{1}{2} \times 5 \times 12\sin A\)",
    r"\(\sin A = 1\)",
    r"\(A = 90^\circ\)",
    r"\(2R = \frac{a}{\sin A}\)",
    r"\(R = \frac{a}{2\sin 90^\circ} = \frac{13}{2}\)",
    r"\(s = \frac{12 + 13 + 5}{2} = 15\)",
    r"\(r = \frac{\Delta}{s} = \frac{30}{15} = 2\)",
    r"\(2R + r = 2 \times \frac{13}{2} + 2 = 15\)"),
  note=NUM_NOTE)

q(23, "Statistics",
  p("Consider the statistics of two sets of observations as follows :",
    r"Observation I: Size 10, Mean 2, Variance 2",
    r"Observation II: Size \(n\), Mean 3, Variance 1",
    r"If the variance of the combined set of these two observations is \(\frac{17}{9}\), then the value of n is equal to _____."),
  [], {"value": 5, "tolerance": 0},
  p("Observation I",
    r"Mean \(= \frac{\sum x_i}{n} \Rightarrow 2 = \frac{\sum x_i}{10} \Rightarrow \sum x_i = 20\)",
    r"Variance \(= \frac{\sum x_i^2}{n} - \left(\frac{\sum x_i}{n}\right)^2\)",
    r"\(2 = \frac{\sum x_i^2}{10} - 4 \Rightarrow \sum x_i^2 = 60\)",
    "Observation II",
    r"\(\frac{\sum z_i}{n} = 3 \Rightarrow \sum z_i = 3n\)",
    r"\(\frac{\sum z_i^2}{n} - 3^2 = 1 \Rightarrow \sum z_i^2 = 10n\)",
    "Now, combined variance",
    r"\(\sigma^2 = \frac{\Sigma(x_i^2 + z_i^2)}{10 + n} - \left(\frac{\Sigma(x_i + z_i)}{10 + n}\right)^2\)",
    r"\(\frac{17}{9} = \frac{60 + 10n}{10 + n} - \frac{(20 + 3n)^2}{(10 + n)^2}\)",
    r"\(\frac{17}{9} = \frac{(60 + 10n)(10 + n)}{(10 + n)^2} - \frac{(20 + 3n)^2}{(10 + n)^2}\)",
    r"\(17(n^2 + 20n + 100) = 9(n^2 + 40n + 200)\)",
    r"\(8n^2 - 20n - 100 = 0\)",
    r"\(2n^2 - 5n - 25 = 0\)",
    r"\((2n + 5)(n - 5) = 0\)",
    r"\(n = 5\)."),
  note=NUM_NOTE)

at(15)

q(24, "Sequences and Series",
  p(r"Let \(\frac{1}{16}\), a and b be in G.P. and \(\frac{1}{a}, \frac{1}{b}, 6\) be in A.P., where \(a, b \gt 0\). Then \(72(a + b)\) is equal to ___."),
  [], {"value": 14, "tolerance": 0},
  p(r"\(a^2 = \frac{b}{16}\) ....(i) \qquad \(\frac{2}{b} = \frac{1}{a} + 6\) ......(ii)",
    r"\(16a^2 = b\)",
    r"\(\Rightarrow \frac{1}{8a^2} = \frac{1}{a} + 6\) \(\left(\frac{1}{a} = t\right)\)",
    r"\(\Rightarrow \frac{t^2}{8} = t + 6\)",
    r"\(\Rightarrow t^2 = 8t + 48\)",
    r"\(\Rightarrow (t - 12)(t + 4) = 0\)",
    r"\(t = 12, -4 \Rightarrow a = \frac{1}{12}\), \(a = -\frac{1}{4}\)",
    r"But \(a \ge 0\) \(\therefore a = \frac{1}{12}\)",
    r"\(a = \frac{1}{12}\), \(b = \frac{1}{9}\)",
    r"Then, \(72(a + b) = 72\left(\frac{1}{12} + \frac{1}{9}\right) = 14\)"),
  note=NUM_NOTE)

at(16)

q(25, "Vector Algebra",
  p(r"Let \(\vec{c}\) be a vector perpendicular to the vectors \(\vec{a} = \hat{i} + \hat{j} - \hat{k}\) and \(\vec{b} = \hat{i} + 2\hat{j} + \hat{k}\). If \(\vec{c} \cdot (\hat{i} + \hat{j} + 3\hat{k}) = 8\) then the value of \(\vec{c} \cdot (\vec{a} \times \vec{b})\) is equal to _______."),
  [], {"value": 28, "tolerance": 0},
  p(r"\(\vec{a} \times \vec{b} = \begin{vmatrix} \hat{i} & \hat{j} & \hat{k} \\ 1 & 1 & -1 \\ 1 & 2 & 1 \end{vmatrix} = 3\hat{i} - 2\hat{j} + \hat{k}\)",
    r"Since \(\vec{c}\) is perpendicular to \(\vec{a}\) and \(\vec{b}\).",
    r"Let \(\vec{c} = \lambda(3\hat{i} - 2\hat{j} + \hat{k})\)",
    r"\(\Rightarrow \vec{c} \cdot (\hat{i} + \hat{j} + 3\hat{k}) = 8 \Rightarrow \lambda(3 - 2 + 3) = 8 \Rightarrow \lambda = 2\)",
    r"\(\vec{c} \cdot (\vec{a} \times \vec{b}) = \lambda|\vec{a} \times \vec{b}|^2 = 2(9 + 4 + 1) = 28\)"),
  note=NUM_NOTE)

q(26, "Sequences and Series",
  p(r"Let \(S_n(x) = \log_{a^{1/2}}x + \log_{a^{1/3}}x + \log_{a^{1/6}}x + \log_{a^{1/11}}x + \log_{a^{1/18}}x + \log_{a^{1/27}}x + \ldots\) up to n-terms, where \(a \gt 1\). If \(S_{24}(x) = 1093\) and \(S_{12}(2x) = 265\), then value of a is equal to _______."),
  [], {"value": 16, "tolerance": 0},
  p(r"\(S_n(x) = \log_a x^2 + \log_a x^3 + \log_a x^6 + \log_a x^{11}\)",
    r"\(S_n(x) = 2\log_a x + 3\log_a x + 6\log_a x + 11\log_a x + \ldots\)",
    r"\(S_n(x) = (\log_a x)(2 + 3 + 6 + 11 + \ldots)\)",
    r"Let \(S_r = 2 + 3 + 6 + 11 + \ldots\)",
    r"general term \(T_r = r^2 - 2r + 3\)",
    r"\(S_n(x) = \sum_{r=1}^{n}\log_a x\,(r^2 - 2r + 3)\)",
    r"\(S_{24}(x) = \sum_{r=1}^{24}\log_a x\,(r^2 - 2r + 3)\)",
    r"\(S_{24}(x) = \log_a x\sum_{r=1}^{24}(r^2 - 2r + 3)\)",
    r"\(1093 = 4372\log_a x\)",
    r"\(\log_a x = \frac{1}{4}\)",
    r"\(x = a^{1/4}\) \(\ldots\)(i)",
    r"\(S_{12}(2x) = \log_a(2x)\sum_{r=1}^{12}(r^2 - 2r + 3)\)",
    r"\(265 = 530\log_a(2x)\)",
    r"\(\log_a(2x) = \frac{1}{2}\)",
    r"\(2x = a^{1/2}\) \(\ldots\)(ii)",
    "after solving (i) and (ii), we get",
    r"\(a^{1/4} = 2\).",
    r"\(a = 16\)."),
  note=NUM_NOTE)

at(17)

q(27, "Continuity and Differentiability",
  p(r"Let \(f : R \to R\) and \(g : R \to R\) be defined as \(f(x) = \begin{cases} x + a, & x \lt 0 \\ |x - 1|, & x \ge 0 \end{cases}\) and \(g(x) = \begin{cases} x + 1, & x \lt 0 \\ (x - 1)^2 + b, & x \ge 0 \end{cases}\) where a, b are non-negative real numbers. If \((gof)(x)\) is continuous for all \(x \in R\), then \(a + b\) is equal to _______."),
  [], {"value": 1, "tolerance": 0},
  p(r"\(f(x)\) should be continuous at \(x = 0\)",
    r"\(\Rightarrow f(0) = f(0^-) \Rightarrow 1 = a\)",
    r"continuity of \(g(f(x))\) should be checked when \(f(x) = 0\)",
    r"\(\Rightarrow\) at \(x = 1\) and at \(x = -a \Rightarrow x = -1\)",
    r"\(g(1) = g(f(1^+)) = g(f(1^-)) \Rightarrow\) continuous at \(x = 1\)",
    r"\(g(f(-1)) = g(f(-1^-))\)",
    r"\(\Rightarrow g(0) = g(0^-) \Rightarrow 1 + b = 1 \Rightarrow b = 0\)",
    r"\(\Rightarrow a + b = 1\)"),
  note=NUM_NOTE)

q(28, "Three Dimensional Geometry",
  p(r"If the distance of the point \((1, -2, 3)\) from the plane \(x + 2y - 3z + 10 = 0\) measured parallel to the line, \(\frac{x - 1}{3} = \frac{2 - y}{m} = \frac{z + 3}{1}\) is \(\sqrt{\frac{7}{2}}\), then the value of \(|m|\) is equal to _______."),
  [], {"value": 2, "tolerance": 0},
  p(img(28, 18, (235, 130, 500, 370), "Point P(1, -2, 3) above a plane with the line from P meeting the plane at Q at angle theta to the plane, the normal at Q, the angle 90 degrees minus theta between the line and the normal, and R the foot of the perpendicular from P to the plane"),
    r"\(PR = \frac{|1 - 4 - 9 + 10|}{\sqrt{14}} = \sqrt{\frac{2}{7}}\)",
    r"\(\cos(90^\circ - \theta) = \frac{3(1) - m(2) + 1(-3)}{\sqrt{14}\cdot\sqrt{10 + m^2}} = \sin\theta = \frac{2}{7}\)",
    r"\(\Rightarrow \sqrt{10 + m^2}\sqrt{\frac{2}{7}} = m\)",
    r"\(\Rightarrow 20 + 2m^2 = 7m^2 \Rightarrow m^2 = 4 \Rightarrow |m| = 2\)"),
  note=NUM_NOTE)

at(18)

q(29, "Integrals",
  p(r"For real numbers \(\alpha, \beta, \gamma\) and \(\delta\), if",
    r"\(\int \frac{(x^2 - 1) + \tan^{-1}\left(\frac{x^2 + 1}{x}\right)}{(x^4 + 3x^2 + 1)\tan^{-1}\left(\frac{x^2 + 1}{x}\right)}dx = \alpha\log_e\left(\tan^{-1}\left(\frac{x^2 + 1}{x}\right)\right) + \beta\tan^{-1}\left(\frac{\gamma(x^2 - 1)}{x}\right) + \delta\tan^{-1}\left(\frac{x^2 + 1}{x}\right) + C\)",
    r"where C is an arbitrary constant, then the value of \(10(\alpha + \beta\gamma + \delta)\) is equal to _____."),
  [], {"value": 6, "tolerance": 0},
  p(r"\(I = \int\frac{(x^2 - 1)}{(x^4 + 3x^2 + 1)\cdot\tan^{-1}\left(\frac{x^2 + 1}{x}\right)}dx + \int\frac{dx}{x^4 + 3x^2 + 1}\)",
    r"\(\Rightarrow \ln\left(\tan^{-1}\frac{x^2 + 1}{x}\right) + \frac{1}{2}\int\frac{\left(1 + \frac{1}{x^2}\right) - \left(1 - \frac{1}{x^2}\right)}{\left(x^2 + \frac{1}{x^2} + 3\right)}dx\) \quad (Let \(\tan^{-1}\left(\frac{x^2 + 1}{x}\right) = t\))",
    r"\(\Rightarrow \ln\left(\tan^{-1}\frac{x^2 + 1}{x}\right) + \frac{1}{2}\int\frac{\left(1 + \frac{1}{x^2}\right)}{\left(x - \frac{1}{x}\right)^2 + 5}dx - \frac{1}{2}\int\frac{\left(1 - \frac{1}{x^2}\right)}{\left(x + \frac{1}{x}\right)^2 + 1}dx\)",
    r"\(\Rightarrow \ln\left(\tan^{-1}\frac{x^2 + 1}{x}\right) + \frac{1}{2\sqrt{5}}\tan^{-1}\left(\frac{x^2 - 1}{\sqrt{5}x}\right) - \frac{1}{2}\tan^{-1}\left(\frac{x^2 + 1}{x}\right)\)",
    r"\(\Rightarrow \alpha = 1,\ \beta = \frac{1}{2\sqrt{5}},\ \gamma = \frac{1}{\sqrt{5}},\ \delta = -\frac{1}{2}\)",
    r"\(\Rightarrow 10(\alpha + \beta\gamma + \delta) = 6\)"),
  note=NUM_NOTE)

at(19)

q(30, "Matrices",
  p(r"Let \(A = \begin{bmatrix} a_1 \\ a_2 \end{bmatrix}\) and \(B = \begin{bmatrix} b_1 \\ b_2 \end{bmatrix}\) be two \(2 \times 1\) matrices with real entries such that \(A = XB\), where \(X = \frac{1}{\sqrt{3}}\begin{bmatrix} 1 & -1 \\ 1 & k \end{bmatrix}\), and \(k \in R\). If \(a_1^2 + a_2^2 = \frac{2}{3}(b_1^2 + b_2^2)\) and \((k^2 + 1)b_2^2 \neq -2b_1b_2\), then the value of k is _____."),
  [], {"value": 1, "tolerance": 0},
  p(r"\(XB = A\)",
    r"\(\frac{1}{\sqrt{3}}\begin{bmatrix} b_1 - b_2 \\ b_1 + kb_2 \end{bmatrix} = \begin{bmatrix} a_1 \\ a_2 \end{bmatrix}\)",
    r"\(b_1 - b_2 = \sqrt{3}a_1 \Rightarrow 3a_1^2 = b_1^2 + b_2^2 - 2b_1b_2\)",
    r"\(b_1 + kb_2 = \sqrt{3}a_2 \Rightarrow 3a_2^2 = b_1^2 + k^2b_2^2 + 2kb_1b_2\)",
    r"\(3(a_1^2 + a_2^2) = 2b_1^2 + (k^2 + 1)\,b_2^2 + 2b_1b_2(k - 1)\)",
    r"\((k^2 - 1)\,b_2^2 + 2b_1b_2(k - 1) = 0\)",
    r"\((k - 1)\left((k + 1)\,b_2^2 + 2b_1b_2\right) = 0\)",
    r"\(\Rightarrow k = 1\)."),
  note=NUM_NOTE)

paper.save()
