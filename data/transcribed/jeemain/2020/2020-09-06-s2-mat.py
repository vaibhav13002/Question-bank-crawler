"""6 Sep 2020 Shift 2, Maths (Q1-Q25), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2020-09-06-s2-mat")
q, img, at = paper.q, paper.img, paper.at

at(3)

q(1, "Matrices",
  p(r"Let \(\theta = \frac{\theta}{5}\) and \(A = \begin{bmatrix}\cos\theta & \sin\theta \\ -\sin\theta & \cos\theta\end{bmatrix}\). If \(B = A + A^4\), then det (B) :"),
  opts("is zero", "is one", r"lies in \((2, 3)\)", r"lies in \((1, 2)\)"),
  ["D"],
  p(r"\(A^2 = \begin{bmatrix}\cos\theta & \sin\theta \\ -\sin\theta & \cos\theta\end{bmatrix}\begin{bmatrix}\cos\theta & \sin\theta \\ -\sin\theta & \cos\theta\end{bmatrix}\)",
    r"\(A^2 = \begin{bmatrix}\cos 2\theta & \sin 2\theta \\ -\sin 2\theta & \cos 2\theta\end{bmatrix}\)",
    r"\(\Rightarrow A^4 = \begin{bmatrix}\cos 4\theta & \sin 4\theta \\ -\sin 4\theta & \cos 4\theta\end{bmatrix}\)",
    r"\(B = \begin{bmatrix}\cos 4\theta & \sin 4\theta \\ -\sin 4\theta & \cos 4\theta\end{bmatrix} + \begin{bmatrix}\cos\theta & \sin\theta \\ -\sin\theta & \cos\theta\end{bmatrix}\)",
    r"\(= \begin{bmatrix}\cos 4\theta + \cos\theta & \sin 4\theta + \sin\theta \\ -(\sin 4\theta + \sin\theta) & \cos 4\theta + \cos\theta\end{bmatrix}\)",
    r"\(B = (\cos 4\theta + \cos\theta)^2 + (\sin 4\theta + \sin\theta)^2\)",
    r"\(= 2 + 2(\cos 4\theta\cdot\cos\theta + \sin 4\theta\cdot\sin\theta)\)",
    r"\(= 2 + 2\cos(4\theta - \theta)\)",
    r"\(= 2 + 2\cos 3\theta\)",
    r"\(|B| = 2 + 2\cos\frac{3\pi}{5}\)",
    r"\(= 2 - \left(\frac{\sqrt{5} - 1}{2}\right) = \frac{5 - \sqrt{5}}{2} \in (1, 2)\)"),
  note=r"The question prints \(\theta = \frac{\theta}{5}\); the solution uses \(\theta = \frac{\pi}{5}\) (it evaluates \(\cos\frac{3\pi}{5}\)). Kept as printed.")

q(2, "Application of Integrals",
  p(r"The area (in sq. units) of the region enclosed by the curves \(y = x^2 - 1\) and \(y = 1 - x^2\) is equal to :"),
  opts(r"\(\frac{8}{3}\)", r"\(\frac{7}{2}\)", r"\(\frac{4}{3}\)", r"\(\frac{16}{3}\)"),
  ["A"],
  p(img(2, 4, (170, 165, 460, 425), "Graph of the parabolas y = x^2 - 1 and y = 1 - x^2 crossing at (-1, 0) and (1, 0), with the lens-shaped region between them, from y = -1 to y = 1, shaded"),
    r"Given curves are \(y = x^2 - 1\) and \(y = 1 - x^2\) so intersection points are \((\pm 1, 0)\)",
    r"bounded area \(= 4\int_0^1 (1 - x^2)\,dx = 4\left[x - \frac{x^3}{3}\right]_0^1 = 4\left(1 - \frac{1}{3}\right) = \frac{8}{3}\) sq. units"))

at(4)

q(3, "Straight Lines",
  p(r"Let L denote the line in the xy-plane with x and y intercepts as 3 respectively. Then the image of the point \((-1, -4)\) in the line is:"),
  opts(r"\(\left(\frac{8}{5}, \frac{29}{5}\right)\)", r"\(\left(\frac{11}{5}, \frac{28}{5}\right)\)",
       r"\(\left(\frac{29}{5}, \frac{8}{5}\right)\)", r"\(\left(\frac{29}{5}, \frac{11}{5}\right)\)"),
  ["B"],
  p("Equation of line is",
    r"\(\frac{x}{3} + \frac{y}{1} = 1 \Rightarrow x + 3y - 3 = 0\)",
    r"If image is \((x_1, y_1)\) then",
    r"\(\frac{x_1 + 1}{1} = \frac{y_1 + 4}{3} = -2\,\frac{-1 - 12 - 3}{10}\)",
    r"\(x_1 + 1 = \frac{y_1 + 4}{3} = \frac{16}{5}\)",
    r"\(\Rightarrow x_1 = \frac{11}{5},\ y_1 + 1 = \frac{28}{5}\)"),
  note=r'''The question says intercepts "3 respectively" (the y-intercept 1 is missing); the solution uses x-intercept 3 and y-intercept 1. In the solution the first line is printed as \(\frac{x}{y} + \frac{y}{1} = 1\) and the last step as \(y_1 + 1 = \frac{28}{5}\); read as \(\frac{x}{3}\) and \(y_1 = \frac{28}{5}\).''')

q(4, "Complex Numbers and Quadratic Equations",
  p(r"If \(\alpha\) and \(\beta\) are the roots of the equation \(2x(2x + 1) = 1\), then \(\beta\) is equal to :"),
  opts(r"\(2\alpha(\alpha - 1)\)", r"\(2\alpha(\alpha + 1)\)", r"\(2\alpha^2\)", r"\(-2\alpha(\alpha + 1)\)"),
  ["D"],
  p(r"Given equation is \(2x(2x + 1) = 1 \Rightarrow 4x^2 + 2x - 1 = 0\) ...........(1)",
    r"roots of equation (1) are \(\alpha\) and \(\beta\)",
    r"\(\therefore \alpha + \beta = -\frac{1}{2} \Rightarrow \beta = -\frac{1}{2} - \alpha\) ...........(2)",
    "and",
    r"\(4\alpha^2 + 2\alpha - 1 = 0 \Rightarrow \alpha^2 = \frac{1}{4} - \frac{\alpha}{2}\) ...........(3)",
    "now",
    r"\(-2\alpha(\alpha + 1) = -2\alpha^2 - 2\alpha\)",
    r"\(= -2\left(\frac{1}{4} - \frac{\alpha}{2}\right) - 2\alpha = -\frac{1}{2} - \alpha = \beta\)"))

at(5)

q(5, "Relations and Functions",
  p(r"For a suitably chosen real constant a, let a function, \(f: \mathbf{R} - \{-a\} \rightarrow \mathbf{R}\) be defined by \(f(x) = \frac{a - x}{a + x}\). Further suppose that for any real number \(x \ne -a\) and \(f(x) \ne -a\), \((f \circ f)(x) = x\). Then \(f\left(-\frac{1}{2}\right)\) is equal to :"),
  opts("3", "-3", r"\(\frac{1}{3}\)", r"\(-\frac{1}{3}\)"),
  ["A"],
  p(r"\(f \circ f(x) = \frac{a - f(x)}{a + f(x)} = x\)",
    r"\(\Rightarrow \frac{a - ax}{1 + x} = f(x)\)",
    r"\(\Rightarrow \frac{a(1 - x)}{1 + x} = \frac{a - x}{a + x}\)",
    r"\(\Rightarrow a = 1\)",
    r"so \(f(x) = \frac{1 - x}{1 + x}\)",
    r"\(f\left(-\frac{1}{2}\right) = 3\)"))

q(6, "Application of Derivatives",
  p(r"If the tangent to the curve, \(y = f(x) = x\log_e x\), \((x > 0)\) at a point \((c, f(c))\) is parallel to the line-segment joining the points \((1, 0)\) and \((e, e)\), then c is equal to:"),
  opts(r"\(\frac{e - 1}{e}\)", r"\(\frac{1}{e - 1}\)", r"\(e^{\left(\frac{1}{e - 1}\right)}\)", r"\(e^{\left(\frac{1}{1 - e}\right)}\)"),
  ["C"],
  p(r"\(f'(c) = 1 + \ell n c = \frac{e}{e - 1}\)",
    r"\(\ell n c = \frac{1}{e - 1}\)",
    r"\(c = e^{\frac{1}{e - 1}}\)"))

q(7, "Binomial Theorem",
  p(r"If the constant term in the binomial expansion of \(\left(\sqrt{x} - \frac{k}{x^2}\right)^{10}\) is 405, then \(|k|\) equals:"),
  opts("3", "2", "1", "9"),
  ["A"],
  p(r"\(T_{r+1} = {}^{10}C_r\left(\frac{-K}{x^2}\right)^r(\sqrt{x})^{10-r}\)",
    r"\(= {}^{10}C_r\,(-K)^r\,x^{5 - \frac{5r}{2}}\)",
    r"for constant term \(\Rightarrow 5 - \frac{5r}{2} = 0 \Rightarrow r = 2\)",
    r"\(\Rightarrow T_3 = {}^{10}C_2\,K^2 = 405\)",
    r"\(\Rightarrow \frac{10(9)}{2}K^2 = 405 \Rightarrow K^2 = 9 \Rightarrow |K| = 3\)"))

at(6)

q(8, "Probability",
  p(r"The probabilities of three events A, B and C are given P(A) = 0.6, P(B) = 0.4 and P(C) = 0.5. If \(P(A \cup B) = 0.8\), \(P(A \cap C) = 0.3\), \(P(A \cap B \cap C) = 0.2\), \(P(B \cap C) = \beta\) and \(P(A \cup B \cup C) = \alpha\), where \(0.85 \le \alpha \le 0.95\), then \(\beta\) lies in the interval:"),
  opts("[0.36, 0.40]", "[0.35, 0.36]", "[0.25, 0.35]", "[0.20, 0.25]"),
  ["C"],
  p(r"\(P(A \cup B \cup C) = P(A) + P(B) + P(C) - P(A \cap B) - P(B \cap C) - P(C \cap A) + P(A \cap B \cap C)\)",
    r"\(\Rightarrow \alpha = 1.4 - P(A \cap B) - \beta \Rightarrow \alpha + \beta = 1.4 - P(A \cap B)\) ............(1)",
    "again",
    r"\(P(A \cup B) = P(A) + P(B) - P(A \cap B) \Rightarrow P(A \cap B) = 0.2\) .............. (2)",
    r"by (1) and (2) \(\alpha = 1.2 - \beta\)",
    r"now \(0.85 \le \alpha \le 0.95\)",
    r"\(\Rightarrow 0.85 \le 1.2 - \beta \le 0.95 \Rightarrow \beta \in [0.25, 0.35]\)"))

q(9, "Integrals",
  p(r"The integral \(\int_1^2 e^x\cdot x^x(2 + \log_e x)\,dx\) equals:"),
  opts(r"\(e(2e - 1)\)", r"\(e(4e + 1)\)", r"\(4e^2 - 1\)", r"\(e(4e - 1)\)"),
  ["D"],
  p(r"Let \(y = (ex)^x\)",
    r"\(\ell n y = x[1 + \ell n x]\)",
    r"\(\frac{1}{y}\frac{dy}{dx} = (2 + \ell n x)\)",
    r"\(\Rightarrow dy = (ex)^x(2 + \ell n x)\,dx\)",
    r"\(\int_1^2 e^x\cdot x^x(2 + \log_e x)\,dx = \left(y\right)_1^2 = \left((ex)^x\right)_1^2 = 4e^2 - e\)"))

q(10, "Sequences and Series",
  p(r"The common difference of the A.P. \(b_1, b_2, \ldots, b_m\) is 2 more than common difference of A.P. \(a_1, a_2, \ldots, a_n\). If \(a_{40} = -159\), \(a_{100} = -399\) and \(b_{100} = a_{70}\), then \(b_1\) is equal to :"),
  opts("127", "81", "-127", "-81"),
  ["D"],
  p(r"Let \(a_1, a_1 + d, a_1 + 2d\) ...... first A.P.",
    r"\(a_{40} = a_1 + 39d = -159\) ..........(1)",
    r"\(a_{100} = a_1 + 99d = -399\) ..........(2)",
    "from equation (1) and (2)",
    r"\(d = -4,\ a_1 = -3\)",
    "now",
    r"\(b_{100} = a_{70}\)",
    r"\(\Rightarrow b_1 + 99D = a_1 + 69d\)",
    r"\(b_1 + 99 \times -2 = -3 + 69 \times -4\) (According to question \(D = d + 2\))",
    r"\(\Rightarrow b_1 = -81\)"))

q(11, "Conic Sections",
  p(r"If the normal at an end of latus rectum of an ellipse passes through an extremity of the minor axis, the eccentricity e of the ellipse satisfies:"),
  opts(r"\(e^4 + 2e^2 - 1 = 0\)", r"\(e^2 + e - 1 = 0\)", r"\(e^2 + 2e - 1 = 0\)", r"\(e^4 + e^2 - 1 = 0\)"),
  ["D"],
  p(r"Equation of normal at \(\left(ae, \frac{b^2}{a}\right)\)",
    r"\(\frac{a^2x}{ae} - \frac{b^2y}{b^2/a} = a^2 - b^2\)",
    r"It passes through \((0, -b)\)",
    r"\(ab = a^2e^2\)",
    r"\(a^2b^2 = a^4e^4\) \((b^2 = a^2(1 - e^2))\)",
    r"\(1 - e^2 = e^4\)"))

at(7)

q(12, "Continuity and Differentiability",
  p(r"Let \(f: \mathbf{R} \rightarrow \mathbf{R}\) be a function defined by \(f(x) = \max\{x, x^2\}\). Let S denote the set of all points in \(\mathbf{R}\), where f is not differentiable. Then:"),
  opts(r"\(\phi\) (an empty set)", r"\(\{1\}\)", r"\(\{0\}\)", r"\(\{0, 1\}\)"),
  ["D"],
  p(img(12, 7, (170, 510, 560, 810), "Graphs of y = x^2 (parabola) and y = x (straight line) meeting at the origin (0, 0) and at (1, 1); the upper of the two curves is drawn dotted")),
  note="The printed solution is only the graph.")

q(13, "Application of Derivatives",
  p(r"The set of all real values \(\lambda\) for which the function \(f(x) = (1 - \cos^2 x)\cdot(\lambda + \sin x)\), \(x \in \left(-\frac{\pi}{2}, \frac{\pi}{2}\right)\), has exactly one maxima and exactly one minima, is :"),
  opts(r"\(\left(-\frac{1}{2}, \frac{1}{2}\right) - \{0\}\)", r"\(\left(-\frac{3}{2}, \frac{3}{2}\right)\)",
       r"\(\left(-\frac{1}{2}, \frac{1}{2}\right)\)", r"\(\left(-\frac{3}{2}, \frac{3}{2}\right) - \{0\}\)"),
  ["D"],
  p(r"\(f(x) = \sin^2 x\,(\lambda + \sin x)\)",
    r"\(f'(x) = \sin x\cos x\,(2\lambda + 3\sin x)\)",
    r"\(\sin x = 0\) (one point)",
    r"\(\sin x = -\frac{2\lambda}{3} \in (-1, 1) - \{0\}\) ............(i)",
    r"\(\lambda \in \left(-\frac{3}{2}, \frac{3}{2}\right) - \{0\}\)"))

q(14, "Principle of Mathematical Induction",
  p(r"Consider the statement: \"For an integer n, if \(n^3 - 1\) is even, then n is odd\". The contrapositive statement of this statement is:"),
  opts(r"For an integer n, if n is even, then \(n^3 - 1\) is odd.",
       r"For an integer n, if n is even, then \(n^3 - 1\) is even.",
       r"For an integer n, if \(n^3 - 1\) is not even, then n is not odd.",
       r"For an integer n, if n is odd, then \(n^3 - 1\) is even."),
  ["A"],
  p(r"P : \(n^3 - 1\) is even, q : n is odd",
    r"contrapositive of \(p \rightarrow q = \sim q \rightarrow \sim p\)",
    r"\(\Rightarrow\) \" If n is not odd then \(n^3 - 1\) is not even\"",
    r"\(\Rightarrow\) For an integer n, if n is even, then \(n^3 - 1\) is odd."))

at(8)

q(15, "Conic Sections",
  p(r"The centre of the circle passing through the point \((0, 1)\) and touching the parabola \(y = x^2\) at the point \((2, 4)\) is:"),
  opts(r"\(\left(\frac{3}{10}, \frac{16}{5}\right)\)", r"\(\left(\frac{-53}{10}, \frac{16}{5}\right)\)",
       r"\(\left(\frac{-16}{5}, \frac{53}{10}\right)\)", r"\(\left(\frac{6}{5}, \frac{53}{10}\right)\)"),
  ["C"],
  p(r"\(y = x^2\), \((2, 4)\)",
    "tangent at (2,4) is",
    r"\(\frac{1}{2}(y + 4) = 2x\)",
    r"\(y + 4 = 4x \Rightarrow 4x - y - 4 = 0\)",
    r"Equation of circle \((x - 2)^2 + (y - 4)^2 + \lambda(4x - y - 4) = 0\)",
    r"it passes through \((0, 1)\)",
    r"\(\therefore 4 + 9 + \lambda(0 - 1 - 4) = 0\)",
    r"\(13 = 5\lambda \Rightarrow \lambda = \frac{13}{5}\)",
    r"\(\therefore\) circle is \(x^2 - 4x + 4 + y^2 - 8y + 16 + \frac{13}{5}(4x - y - 4) = 0\)",
    r"\(\Rightarrow x^2 + y^2 + \left(\frac{52}{5} - 4\right)x - \left(8 + \frac{13}{5}\right)y + 20 - \frac{52}{5} = 0\)",
    r"\(\Rightarrow x^2 + y^2 + \frac{32}{5}x - \frac{53}{5}y + \frac{48}{5} = 0\)",
    r"\(\because\) centre is \(\left(-\frac{16}{5}, \frac{53}{10}\right)\)"))

q(16, "Differential Equations",
  p(r"If \(y = \left(\frac{2}{\pi}x - 1\right)\mathrm{cosec}\,x\) is the solution of the differential equation, \(\frac{dy}{dx} + p(x)y = \frac{2}{\pi}\mathrm{cosec}\,x\), \(0 \lt x \lt \frac{\pi}{2}\), then the function p(x) is equal to:"),
  opts(r"\(\tan x\)", r"\(\mathrm{cosec}\,x\)", r"\(\cot x\)", r"\(\sec x\)"),
  ["C"],
  p(r"\(y = \left(\frac{2}{\pi}x - 1\right)\mathrm{cosec}\,x\)",
    r"\(\Rightarrow \frac{dy}{dx} = \frac{2}{\pi}\mathrm{cosec}\,x - \left(\frac{2x}{\pi} - 1\right)\mathrm{cosec}\,x\cot x\)",
    r"\(\Rightarrow \frac{dy}{dx} + \left(\frac{2x}{\pi} - 1\right)\mathrm{cosec}\,x\cot x = \frac{2}{\pi}\mathrm{cosec}\,x\)",
    r"\(\Rightarrow \frac{dy}{dx} + y\cot x = \frac{2}{\pi}\mathrm{cosec}\,x\)",
    r"\(\Rightarrow P(x) = \cot x\)"))

at(9)

q(17, "Complex Numbers and Quadratic Equations",
  p(r"Let \(z = x + iy\) be a non-zero complex number such that \(z^2 = i|z|^2\), where \(i = \sqrt{-1}\), then z lies on the:"),
  opts("real axis", r"line, \(y = x\)", r"line, \(y = -x\)", "imaginary axis"),
  ["B"],
  p(r"\((x + iy)^2 = i\left(x^2 + y^2\right)\)",
    r"\(\Rightarrow x^2 - y^2 + 2ixy = i(x^2 + y^2)\)",
    "compare real and imaginary parts",
    r"\(\Rightarrow x = y\)"))

q(18, "Three Dimensional Geometry",
  p(r"A plane P meets the coordinate axes at A, B and C respectively. The centroid of \(\triangle ABC\) is given to be \((1, 1, 2)\). Then the equation of the line through this centroid and perpendicular to the plane P is:"),
  opts(r"\(\frac{x - 1}{2} = \frac{y - 1}{1} = \frac{z - 2}{1}\)", r"\(\frac{x - 1}{1} = \frac{y - 1}{2} = \frac{z - 2}{2}\)",
       r"\(\frac{x - 1}{1} = \frac{y - 1}{1} = \frac{z - 2}{2}\)", r"\(\frac{x - 1}{2} = \frac{y - 1}{2} = \frac{z - 2}{1}\)"),
  ["D"],
  p(r"Let \(A(\alpha, 0, 0)\), \(B(0, \beta, 0)\), \(C(0, 0, \gamma)\) then \(G\left(\frac{\alpha}{3}, \frac{\beta}{3}, \frac{\gamma}{3}\right) \equiv (1, 1, 2)\)",
    img(18, 9, (320, 620, 700, 935), "Sketch of triangle ABC with vertices A(alpha, 0, 0), B(0, beta, 0) and C(0, 0, gamma) on the three coordinate axes, and its centroid G(1, 1, 2)"),
    r"\(\alpha = 3,\ \beta = 3,\ \gamma = 6\)",
    r"\(\therefore\) equation of plane is \(\frac{x}{\alpha} + \frac{y}{\beta} + \frac{z}{\gamma} = 1\)",
    r"\(\Rightarrow \frac{x}{3} + \frac{y}{3} + \frac{z}{6} = 1\)",
    r"\(\Rightarrow 2x + 2y + z = 6\)",
    r"\(\therefore\) required line \(\frac{x - 1}{2} = \frac{y - 1}{2} = \frac{z - 2}{1}\)"))

q(19, "Trigonometric Functions",
  p(r"The angle of elevation of the summit of a mountain from a point on the ground is \(45^\circ\). After climbing up one km towards the summit at an inclination of \(30^\circ\) from the ground, the angle of elevation of the summit is found to be \(60^\circ\). Then the height (in km) of the summit from the ground is:"),
  opts(r"\(\frac{\sqrt{3} + 1}{\sqrt{3} - 1}\)", r"\(\frac{1}{\sqrt{3} + 1}\)", r"\(\frac{1}{\sqrt{3} - 1}\)", r"\(\frac{\sqrt{3} - 1}{\sqrt{3} + 1}\)"),
  ["C"],
  p(img(19, 10, (170, 165, 570, 470), "Right triangle with C and A on the ground and the summit B above A at height h; D is one km from C along a 30 degree slope, F and E are the feet of perpendiculars from D to the ground and to AB, with DF = z, CF = y, FA = x; angle BCA = 45 degrees and angle BDE = 60 degrees"),
    r"In \(\triangle CDF\)",
    r"\(\sin 30^\circ = \frac{z}{1}\) [CD = 1 km (given)]",
    r"\(z = \frac{1}{2}\) .............(1)",
    r"\(\cos 30^\circ = \frac{y}{1} \Rightarrow y = \frac{\sqrt{3}}{2}\)",
    r"now in \(\triangle ABC\)",
    r"\(\tan 45^\circ = \frac{h}{x + y}\)",
    r"\(\Rightarrow h = x + y\)",
    r"\(\Rightarrow x = h - \frac{\sqrt{3}}{2}\) .............(2)",
    "now",
    r"In \(\triangle BDE\),",
    r"\(\tan 60^\circ = \frac{h - z}{x}\)",
    r"\(\sqrt{3}x = h - \frac{1}{2} \Rightarrow \sqrt{3}\left(h - \frac{\sqrt{3}}{2}\right) = h - \frac{1}{2} \Rightarrow (\sqrt{3} - 1)h = 1\)",
    r"\(h = \frac{1}{\sqrt{3} - 1}\) km"))

q(20, "Application of Derivatives",
  p(r"For all twice differentiable functions \(f: \mathbf{R} \rightarrow \mathbf{R}\), with \(f(0) = f(1) = f'(0) = 0\),"),
  opts(r"\(f''(x) = 0\), for some \(x \in (0, 1)\)", r"\(f''(x) = 0\), at every \(x \in (0, 1)\)",
       r"\(f''(0) = 0\)", r"\(f''(x) \ne 0\), at every \(x \in (0, 1)\)"),
  ["A"],
  p(r"Applying Rolle's theorem in [0,1] for function f(x)",
    r"\(f'(c) = 0,\ c \in (0, 1)\)",
    r"again applying Rolle's theorem in [0,c] for function f'(x)s",
    r"\(f''(c_1) = 0,\ c_1 \in (0, c)\)",
    "option (1) is correct"))

at(11)

q(21, "Permutations and Combinations",
  p(r"The number of words (with or without meaning) that can be formed from all the letters of the word \"LETTER\" in which vowels never come together is......."),
  [], {"value": 120, "tolerance": 0},
  p("Consonants are L, T, T, R",
    "Vowels are E,E,",
    r"Total number of words (with or without meaning) from letters of word 'LETTER' \(= \frac{6!}{2!2!} = 180\)",
    r"Total number of words (with or without meaning) from letters of word 'LETTER' if vowels are together \(= \frac{5!}{2!} = 60\)",
    r"\(\therefore\) Required \(= 180 - 60 = 120\)"))

q(22, "Statistics",
  p(r"Consider the data on x taking the values \(0, 2, 4, 8, \ldots, 2^n\) with frequencies \({}^nC_0, {}^nC_1, {}^nC_2, \ldots, {}^nC_n\) respectively. If the mean of this data is \(\frac{728}{2^n}\), then n is equal to......."),
  [], {"value": 6, "tolerance": 0},
  p(r"\(\begin{array}{|c|c|c|c|c|} \hline x_i\ \text{(observation)} & 0 & 2 & 2^2 & \ldots & 2^n \\ \hline f_i\ \text{(frequency)} & {}^nC_0 & {}^nC_1 & {}^nC_2 & \ldots & {}^nC_n \\ \hline \end{array}\)",
    r"\(\bar{x} = \frac{\Sigma f_i x_i}{\Sigma f_i}\)",
    r"\(\frac{0 \times {}^nC_0 + 2 \times {}^nC_1 + 2^2 \times {}^nC_2 \cdots 2^n \times {}^nC_n}{{}^nC_0 + {}^nC_1 + {}^nC_2 \cdots + {}^nC_n} = \frac{3^n - 1}{2^n} = \frac{728}{2^n}\)",
    r"\(\Rightarrow 3^n = 3^6\)",
    r"\(\Rightarrow n = 6\)"))

q(23, "Relations and Functions",
  p(r"Suppose that a function \(f: \mathbf{R} \rightarrow \mathbf{R}\) satisfies \(f(x + y) = f(x)f(y)\) for all \(x, y \in \mathbf{R}\) and \(f(1) = 3\). If \(\sum_{i=1}^{n} f(i) = 363\), then n is equal to......."),
  [], {"value": 5, "tolerance": 0},
  p(r"\(f(x) = a^x\)",
    r"\(\Rightarrow f(1) = a = 3\)",
    r"so \(f(x) = 3^x\)",
    r"\(\sum_{i=1}^{n} f(i) = 363\)",
    r"\(\Rightarrow 3 + 3^2 + \ldots + 3^n = 363\)",
    r"\(\frac{3(3^n - 1)}{2} = 363\)",
    r"\(3^n = 243 \Rightarrow n = 5\)"))

at(12)

q(24, "Vector Algebra",
  p(r"If \(\vec{x}\) and \(\vec{y}\) be two non-zero vectors such that \(|\vec{x} + \vec{y}| = |\vec{x}|\) and \(2\vec{x} + \lambda\vec{y}\) is perpendicular to \(\vec{y}\), then the value of \(\lambda\) is......."),
  [], {"value": 1, "tolerance": 0},
  p(r"\(|\vec{x} + \vec{y}|^2 = |\vec{x}|^2\)",
    r"\(\Rightarrow |\vec{y}|^2 + 2\vec{x}\cdot\vec{y} = 0\) ...........(1)",
    r"and \((2\vec{x} + \lambda\vec{y})\cdot\vec{y} = 0\)",
    r"\(\Rightarrow \lambda|\vec{y}|^2 + 2\vec{x}\cdot\vec{y} = 0\) ..............(2)",
    r"by (1) and (2) \(\lambda = 1\)"))

q(25, "Determinants",
  p(r"The sum of distinct values of \(\lambda\) for which the system of equations:",
    r"\((\lambda - 1)x + (3\lambda + 1)y + 2\lambda z = 0\)",
    r"\((\lambda - 1)x + (4\lambda - 2)y + (\lambda + 3)z = 0\)",
    r"\(2x + (3\lambda + 1)y + 3(\lambda - 1)z = 0\),",
    "Has non-zero solutions, is.........."),
  [], {"value": 3, "tolerance": 0},
  p(r"\(\begin{vmatrix}\lambda - 1 & 3\lambda + 1 & 2\lambda \\ \lambda - 1 & 4\lambda - 2 & \lambda + 3 \\ 2 & 3\lambda + 1 & 3(\lambda - 1)\end{vmatrix} = 0\)",
    r"\(R_2 \rightarrow R_2 - R_1\)",
    r"\(R_3 \rightarrow R_3 - R_1\)",
    r"\(\begin{vmatrix}\lambda - 1 & 3\lambda + 1 & 2\lambda \\ 0 & \lambda - 3 & -\lambda + 3 \\ 3 - \lambda & 0 & \lambda - 3\end{vmatrix} = 0\)",
    r"\(C_1 \rightarrow C_1 + C_3\)",
    r"\(\begin{vmatrix}3\lambda - 1 & 3\lambda + 1 & 2\lambda \\ 3 - \lambda & \lambda - 3 & 3 - \lambda \\ 0 & 0 & \lambda - 3\end{vmatrix} = 0\)",
    r"\(\Rightarrow (\lambda - 3)^2\,[6\lambda] = 0 \Rightarrow \lambda = 0, 3\)",
    r"sum of values of \(\lambda = 3\)"))

paper.save()
