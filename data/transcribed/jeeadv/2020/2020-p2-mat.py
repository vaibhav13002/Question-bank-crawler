"""JEE Advanced 2020 Paper 2, Maths (Q1 - Q18 as printed), from Resonance's questions-and-solutions PDF; answers from Resonance's answer key."""
from transcribe.kit import Paper, opts, p

paper = Paper("2020-p2-mat")
q, img, at = paper.q, paper.img, paper.at

at(3)

q(1, "Complex Numbers and Quadratic Equations",
  p(r"For a complex number \(z\), let \(\mathrm{Re}(z)\) denote the real part of \(z\). Let \(S\) be the set of all complex numbers \(z\) satisfying \(z^4 - |z|^4 = 4iz^2\), where \(i = \sqrt{-1}\). Then the minimum possible value of \(|z_1 - z_2|^2\), where \(z_1, z_2 \in S\) with \(\mathrm{Re}(z_1) \gt 0\) and \(\mathrm{Re}(z_2) \lt 0\), is ...."),
  [], {"value": 8, "tolerance": 0},
  p(r"\(z^4 - |z|^4 = 4iz^2 \Rightarrow z^4 - z^2\bar{z}^2 = 4iz^2\)",
    r"\(\Rightarrow z^2(z^2 - \bar{z}^2) = 4iz^2 \Rightarrow z^2 - \bar{z}^2 = 4i\)",
    r"\(\Rightarrow (z + \bar{z})(z - \bar{z}) = 4i\)",
    r"\(\Rightarrow \left(\frac{z + \bar{z}}{2}\right)\left(\frac{z - \bar{z}}{2i}\right) = 1 \Rightarrow xy = 1\)",
    r"For \(z_1\) and \(z_2\): \(x_1 y_1 = 1\) and \(x_2 y_2 = 1\).",
    r"\(x_1\) and \(x_2\) are of opposite sign; similarly \(y_1\) and \(y_2\) are of opposite sign",
    r"\(\Rightarrow x_1 \gt 0,\ y_1 \gt 0,\ x_2 \lt 0,\ y_2 \lt 0\)",
    r"Now \(|z_1 - z_2|^2 = (x_1 - x_2)^2 + (y_1 - y_2)^2\)",
    r"\(= x_1^2 + x_2^2 + y_1^2 + y_2^2 - 2x_1x_2 - 2y_1y_2\)",
    r"\(= x_1^2 + x_2^2 + y_1^2 + y_2^2 + 2x_1(-x_2) + 2y_1(-y_2)\)",
    r"\(\ge 8\left(x_1^2 \cdot x_2^2 \cdot y_1^2 \cdot y_2^2 \cdot 2x_1(-x_2) \cdot 2y_1(-y_2)\right)^{1/8}\)",
    r"\(\ge 8\left((x_1y_1)^3(x_2y_2)^3\right)^{1/8}\)",
    r"\(\ge 8\)"))

at(4)

q(2, "Probability",
  p(r"The probability that a missile hits a target successfully is 0.75. In order to destroy the target completely, at least three successful hits are required. Then the minimum number of missiles that have to be fired so that the probability of completely destroying the target is NOT less than 0.95, is ....."),
  [], {"value": 6, "tolerance": 0},
  p(r"P(of destroying the target) \(\ge 0.95\)",
    r"\({}^nC_3\left(\frac{3}{4}\right)^3\left(\frac{1}{4}\right)^{n-3} + {}^nC_4\left(\frac{3}{4}\right)^4\left(\frac{1}{4}\right)^{n-4} + \ldots + {}^nC_r\left(\frac{3}{4}\right)^n \ge 0.95\)",
    r"\(1 - \left\{{}^nC_0\left(\frac{3}{4}\right)^0\left(\frac{1}{4}\right)^n + {}^nC_1\left(\frac{3}{4}\right)^1\left(\frac{1}{4}\right)^{n-1} + {}^nC_2\left(\frac{3}{4}\right)^2\left(\frac{1}{4}\right)^{n-2}\right\} \ge 0.95\)",
    r"\(1 - \frac{95}{100} \ge \frac{1}{4^n} + \frac{3n}{4^n} + \frac{n(n-1)}{2}\cdot\frac{9}{4^n}\)",
    r"\(\frac{4^n}{20} \ge \frac{2 + 6n + 9n^2 - 9n}{2}\)",
    r"\(\frac{2^{2n-1}}{5} \ge 9n^2 - 3n + 2\)",
    r"\(2^{2n-1} \ge 5(9n^2 - 3n + 2)\)",
    r"\(n = 3 \Rightarrow 32 \ge 5 \times 74\)",
    r"\(n = 4 \Rightarrow 128 \ge 5 \times 132\)",
    r"\(n = 5 \Rightarrow 512 \ge 5 \times 212\)",
    r"\(n = 6 \Rightarrow 2048 \ge 5 \times 308\)"))

q(3, "Straight Lines",
  p(r"Let \(O\) be the centre of the circle \(x^2 + y^2 = r^2\), where \(r \gt \frac{\sqrt{5}}{2}\). Suppose \(PQ\) is a chord of this circle and the equation of the line passing through \(P\) and \(Q\) is \(2x + 4y = 5\). If the centre of the circumcircle of the triangle \(OPQ\) lies on the line \(x + 2y = 4\), then the value of \(r\) is ....."),
  [], {"value": 2, "tolerance": 0},
  p(img(3, 4, (170, 1100, 485, 1365), "the circle x squared + y squared = r squared with centre O (0, 0), the chord PQ on the line 2x + 4y = 5 meeting OC at M, and the circumcircle of triangle OPQ with centre C"),
    r"Circumcentre \(C\) of \(\triangle OPQ\) lies on \(x + 2y = 4\).",
    r"Let \(C \equiv (4 - 2\alpha, \alpha)\)",
    r"\(\because OC \perp PQ \Rightarrow M_{OC} \cdot M_{PQ} = -1\)",
    r"\(\Rightarrow \left(\frac{\alpha}{4 - 2\alpha}\right)\left(-\frac{2}{4}\right) = -1 \Rightarrow \alpha = \frac{8}{5} \Rightarrow C\left(\frac{4}{5}, \frac{8}{5}\right)\)",
    r"\(OM = \frac{|0 + 0 - 5|}{\sqrt{2^2 + 4^2}} = \frac{\sqrt{5}}{2}\)",
    r"\(CM = \frac{\left|2\left(\frac{4}{5}\right) + 4\left(\frac{8}{5}\right) - 5\right|}{\sqrt{2^2 + 4^2}} = \frac{3}{2\sqrt{5}}\)",
    r"\(OC = PC = \sqrt{\left(\frac{4}{5}\right)^2 + \left(\frac{8}{5}\right)^2} = \frac{4}{\sqrt{5}}\)",
    r"Now \(PM^2 = OP^2 - OM^2 = PC^2 - CM^2 \Rightarrow r^2 - \frac{5}{4} = \frac{16}{5} - \frac{9}{20} \Rightarrow r = 2\)"))

at(5)

q(4, "Matrices",
  p(r"The trace of a square matrix is defined to be the sum of its diagonal entries. If \(A\) is a \(2 \times 2\) matrix such that the trace of \(A\) is 3 and the trace of \(A^3\) is \(-18\), then the value of the determinant of \(A\) is ...."),
  [], {"value": 5, "tolerance": 0},
  p(r"\(A = \begin{bmatrix} a & b \\ c & 3-a \end{bmatrix}\), \(|A| = 3a - a^2 - bc = 5\)",
    r"\(A^3 = \begin{bmatrix} a & b \\ c & 3-a \end{bmatrix}\begin{bmatrix} a & b \\ c & 3-a \end{bmatrix}\begin{bmatrix} a & b \\ c & 3-a \end{bmatrix}\)",
    r"\(= \begin{bmatrix} a^2 + bc & ab + 3b - ab \\ ac + 3c - ac & cb + (3-a)^2 \end{bmatrix}\begin{bmatrix} a & b \\ c & 3-a \end{bmatrix}\)",
    r"\(= \begin{bmatrix} a^2 + bc & 3b \\ 3c & cb + (3-a)^2 \end{bmatrix}\begin{bmatrix} a & b \\ c & 3-a \end{bmatrix}\)",
    r"\(\mathrm{tr}(A^3) = a^3 + abc + 3bc + 3bc + 3bc - abc + (3-a)^3 = -18\)",
    r"\(a^3 + 9bc + (3-a)^3 = -18\)",
    r"\(9bc + 27 - 3 \cdot 3a(3-a) = -18\)",
    r"\(bc + 3 - 3a + a^2 = -2\)",
    r"\(3a - a^2 - bc = 5 \Rightarrow |A| = 5\)"))

at(6)

q(5, "Continuity and Differentiability",
  p(r"Let the functions \(f : (-1, 1) \to \mathbb{R}\) and \(g : (-1, 1) \to (-1, 1)\) be defined by",
    r"\(f(x) = |2x - 1| + |2x + 1|\) and \(g(x) = x - [x]\),",
    r"where \([x]\) denotes the greatest integer less than or equal to \(x\). Let \(f \circ g : (-1, 1) \to \mathbb{R}\) be the composite function defined by \((f \circ g)(x) = f(g(x))\). Suppose \(c\) is the number of points in the interval \((-1, 1)\) at which \(f \circ g\) is NOT continuous, and suppose \(d\) is the number of points in the interval \((-1, 1)\) at which \(f \circ g\) is NOT differentiable. Then the value of \(c + d\) is _____"),
  [], {"value": 4, "tolerance": 0},
  p(r"\(f(x) = |2x - 1| + |2x + 1| = \begin{cases} -4x, & x \lt -\frac{1}{2} \\ 2, & -\frac{1}{2} \le x \le \frac{1}{2} \\ 4x, & x \gt \frac{1}{2} \end{cases}\)",
    r"\(g(x) = \{x\}\)",
    r"\(f(g(x)) = \begin{cases} -4g(x), & g(x) \lt -\frac{1}{2} \\ 2, & -\frac{1}{2} \le g(x) \le \frac{1}{2} \\ 4g(x), & g(x) \gt \frac{1}{2} \end{cases}\)",
    "graph of \\(g(x)\\)",
    img(5, 6, (190, 795, 510, 910), "graph of g(x): the line g(x) = x + 1 on (-1, 0) and g(x) = x on [0, 1), with open circles at the ends"),
    r"\(f(g(x)) = \begin{cases} 2, & x \in \left(-1, -\frac{1}{2}\right) \cup \left(0, \frac{1}{2}\right) \\ 4(x + 1), & x \in \left(-\frac{1}{2}, 0\right) \\ 4x, & x \in \left(\frac{1}{2}, 1\right) \end{cases}\)",
    img(5, 6, (190, 1160, 510, 1310), "graph of f(g(x)): the value 2 on (-1, -1/2], rising along 4(x + 1) up to 4 at x = 0 (open circle), the value 2 on [0, 1/2], then rising along 4x towards 4 at x = 1"),
    r"\(c = 1,\ d = 3\)",
    r"\(\therefore c + d = 4\)"))

at(7)

q(6, "Limits and Derivatives",
  p(r"The value of the limit",
    r"\[\lim_{x \to \frac{\pi}{2}} \frac{4\sqrt{2}(\sin 3x + \sin x)}{\left(2\sin 2x \sin\frac{3x}{2} + \cos\frac{5x}{2}\right) - \left(\sqrt{2} + \sqrt{2}\cos 2x + \cos\frac{3x}{2}\right)}\]",
    r"is _____"),
  [], {"value": 8, "tolerance": 0},
  p(r"\(\lim_{x \to \frac{\pi}{2}} \frac{8\sqrt{2}\sin 2x \cos x}{\cos\frac{x}{2} - \cos\frac{7x}{2} + \cos\frac{5x}{2} - \left(\sqrt{2} \cdot 2\cos^2 x + \cos\frac{3x}{2}\right)}\)",
    r"\(= \lim_{x \to \frac{\pi}{2}} \frac{4\sqrt{2} \cdot 2 \sin x \cos x \cdot \cos x}{2\sin x \sin\frac{x}{2} + 2\sin 3x \sin\frac{x}{2} - 2\sqrt{2}\cos^2 x}\)",
    r"\(= \lim_{x \to \frac{\pi}{2}} \frac{16\sqrt{2}\sin x \cos^2 x}{2\sin\frac{x}{2}(2\sin 2x \cos x) - 2\sqrt{2}\cos^2 x}\)",
    r"\(= \lim_{x \to \frac{\pi}{2}} \frac{16\sqrt{2}\sin x}{2\sin\frac{x}{2} \cdot 4\sin x - 2\sqrt{2}}\)",
    r"\(= \frac{16\sqrt{2}}{4\sqrt{2} - 2\sqrt{2}} = \frac{16\sqrt{2}}{2\sqrt{2}} = 8\)"))

at(8)

q(7, "Differential Equations",
  p(r"Let \(b\) be a nonzero real number. Suppose \(f : \mathbb{R} \to \mathbb{R}\) is a differentiable function such that \(f(0) = 1\). If the derivative \(f'\) of \(f\) satisfies the equation",
    r"\[f'(x) = \frac{f(x)}{b^2 + x^2}\]",
    r"for all \(x \in \mathbb{R}\), then which of the following statements is/are TRUE?"),
  opts(r"If \(b \gt 0\), then \(f\) is an increasing function",
       r"If \(b \lt 0\), then \(f\) is a decreasing function",
       r"\(f(x)f(-x) = 1\) for all \(x \in \mathbb{R}\)",
       r"\(f(x) - f(-x) = 0\) for all \(x \in \mathbb{R}\)"),
  ["A", "C"],
  p(r"\(f'(x) = \frac{f(x)}{b^2 + x^2} \Rightarrow \frac{f'(x)}{f(x)} = \frac{1}{b^2 + x^2}\)",
    r"\(\Rightarrow \ln f(x) = \frac{1}{b}\tan^{-1}\frac{x}{b} + C\)",
    r"\(\because f(0) = 1 \therefore 0 = C \Rightarrow C = 0\)",
    r"\(\therefore \ln f(x) = \frac{1}{b}\tan^{-1}\frac{x}{b}\)",
    r"\(\Rightarrow f(x) = e^{\frac{1}{b}\tan^{-1}\frac{x}{b}}\)",
    r"\(\therefore f'(x) = e^{\frac{1}{b}\tan^{-1}\frac{x}{b}} \cdot \frac{1}{b^2 + x^2} \gt 0\) for \(x \in \mathbb{R}\)",
    r"\(\Rightarrow f(x)\) is increasing: option (A)",
    r"\(f(x) \cdot f(-x) = e^{\frac{1}{b}\tan^{-1}\frac{x}{b}} \cdot e^{-\frac{1}{b}\tan^{-1}\frac{x}{b}} = 1\)"))

q(8, "Conic Sections",
  p(r"Let \(a\) and \(b\) be positive real numbers such that \(a \gt 1\) and \(b \lt a\). Let \(P\) be a point in the first quadrant that lies on the hyperbola \(\frac{x^2}{a^2} - \frac{y^2}{b^2} = 1\). Suppose the tangent to the hyperbola at \(P\) passes through the point \((1, 0)\), and suppose the normal to the hyperbola at \(P\) cuts off equal intercepts on the coordinate axes. Let \(\Delta\) denote the area of the triangle formed by the tangent at \(P\), the normal at \(P\) and the x-axis. If \(e\) denotes the eccentricity of the hyperbola, then which of the following statements is/are TRUE?"),
  opts(r"\(1 \lt e \lt \sqrt{2}\)", r"\(\sqrt{2} \lt e \lt 2\)", r"\(\Delta = a^4\)", r"\(\Delta = b^4\)"),
  ["A", "D"],
  p(img(8, 9, (180, 165, 510, 310), "the hyperbola with the point P (a sec theta, b tan theta) in the first quadrant, the tangent at P through A (1, 0) and the normal at P meeting the x-axis at B with an angle of 135 degrees"),
    "Tangent at \\(P\\)",
    r"\(\frac{x\sec\theta}{a} - \frac{y\tan\theta}{b} = 1\), passes through \((1, 0)\)",
    r"\(\sec\theta = a\)",
    r"Now slope of \(AP = 1\)",
    r"\(\frac{b\sec\theta}{a\tan\theta} = 1 \Rightarrow b = \tan\theta\)",
    r"Now \(b^2 = a^2(e^2 - 1)\)",
    r"\(\tan^2\theta = \sec^2\theta(e^2 - 1) \Rightarrow e^2 - 1 = \sin^2\theta\)",
    r"\(e^2 - 1 \in [0, 1]\ \because \theta \in \left(0, \frac{\pi}{2}\right)\)",
    r"\(e^2 \in [1, 2] \Rightarrow 1 \lt e \lt \sqrt{2}\)",
    r"Now \(A(1, 0)\) and \(P(a\sec\theta, b\tan\theta) = (\sec^2\theta, \tan^2\theta)\)",
    r"\(AP = \sqrt{\tan^2\theta + \tan^2\theta} \Rightarrow AP = \sqrt{2}\tan\theta\) (\(\because \triangle APB\) is isosceles)",
    r"area \(= \frac{1}{2}(AP)^2 = \frac{1}{2} \times 2\tan^4\theta = b^4\)"),
  multi=True)

at(9)

q(9, "Continuity and Differentiability",
  p(r"Let \(f : \mathbb{R} \to \mathbb{R}\) and \(g : \mathbb{R} \to \mathbb{R}\) be functions satisfying",
    r"\(f(x + y) = f(x) + f(y) + f(x)f(y)\) and \(f(x) = xg(x)\)",
    r"for all \(x, y \in \mathbb{R}\). If \(\lim_{x \to 0} g(x) = 1\), then which of the following statements is/are TRUE?"),
  opts(r"\(f\) is differentiable at every \(x \in \mathbb{R}\)",
       r"If \(g(0) = 1\), then \(g\) is differentiable at every \(x \in \mathbb{R}\)",
       r"The derivative \(f'(1)\) is equal to 1",
       r"The derivative \(f'(0)\) is equal to 1"),
  ["A", "B", "D"],
  p(r"\(\because\) Put \(x = y = 0\) in the given relation.",
    r"\(\Rightarrow f(0) = f(0) + f(0) + f^2(0)\)",
    r"\(\Rightarrow f(0) = 0\) or \(-1\)",
    r"\(\because f(x + y) = f(x) + f(y) + f(x)f(y)\)",
    r"\(\Rightarrow \frac{f(x + y) - f(x)}{y} = \frac{f(y)(1 + f(x))}{y}\)",
    r"\(\Rightarrow \lim_{y \to 0}\left(\frac{f(x + y) - f(x)}{y}\right) = \lim_{y \to 0}(1 + f(x)) \cdot \frac{f(y)}{y}\)",
    r"\(\Rightarrow f'(x) = 1 + f(x)\)",
    r"\(\Rightarrow f'(0) = 1 + f(0)\)",
    r"\(\Rightarrow f'(0) = 1 + 0\)",
    r"\(\Rightarrow f'(0) = 1\)",
    r"\(\because \lim_{x \to 0} g(x) = \lim_{x \to 0}\frac{f(x)}{x} = 1\)",
    r"Again \(\frac{f'(x)}{1 + f(x)} = 1 \Rightarrow \int\frac{f'(x)\,dx}{1 + f(x)} = \int dx\)",
    r"\(\Rightarrow \ln(1 + f(x)) = x + C\)",
    r"\(\Rightarrow \ln[1 + f(x)] = x\)",
    r"\(\Rightarrow 1 + f(x) = e^x\)",
    r"\(\Rightarrow f(x) = e^x - 1 \Rightarrow f'(x) = e^x\)",
    r"\(\Rightarrow f'(1) = e\)",
    r"\(g(x) = \frac{f(x)}{x} = \frac{e^x - 1}{x}\), \(g'(0^+) = \lim_{h \to 0}\frac{g(0 + h) - g(0)}{h}\)",
    r"If \(g(0) = 1\) then",
    r"\(g'(0^+) = \lim_{h \to 0}\frac{\frac{e^h - 1}{h} - 1}{h} = \lim_{h \to 0}\frac{e^h - 1 - h}{h^2} = \frac{1}{2}\)",
    r"\(g'(0^-) = \lim_{h \to 0}\frac{g(0 - h) - g(0)}{-h} = \lim_{h \to 0}\frac{\frac{e^{-h} - 1}{-h} - 1}{-h}\)",
    r"\(\lim_{h \to 0}\frac{e^{-h} - 1 + h}{h^2} = \frac{1}{2}\)",
    r"\(g(x)\) is differentiable"),
  multi=True)

at(11)

q(10, "Three Dimensional Geometry",
  p(r"Let \(\alpha, \beta, \gamma, \delta\) be real numbers such that \(\alpha^2 + \beta^2 + \gamma^2 \ne 0\) and \(\alpha + \gamma = 1\). Suppose the point \((3, 2, -1)\) is the mirror image of the point \((1, 0, -1)\) with respect to the plane \(\alpha x + \beta y + \gamma z = \delta\). Then which of the following statements is/are TRUE?"),
  opts(r"\(\alpha + \beta = 2\)", r"\(\delta - \gamma = 3\)", r"\(\delta + \beta = 4\)", r"\(\alpha + \beta + \gamma = \delta\)"),
  ["A", "B", "C"],
  p(img(10, 11, (170, 365, 365, 495), "the point A (1, 0, -1) and its mirror image A' (3, 2, -1) on either side of the plane alpha x + beta y + gamma z = delta, with the midpoint B on the plane"),
    r"Find the point at \(AA' = B(2, 1, -1)\)",
    r"\(2\alpha + \beta - \gamma = \delta\) ...(1)",
    r"\(\alpha + \gamma = 1\) ....(2)",
    r"d.r.'s of \(AA'\): \((2, 2, 0)\)",
    r"\(\frac{\alpha}{2} = \frac{\beta}{2} = \frac{\gamma}{0} = \lambda\)",
    r"\(\therefore 2\lambda + 0 = 1,\ \alpha = 2\lambda,\ \beta = 2\lambda,\ \gamma = 0\)",
    r"\(\lambda = \frac{1}{2}\)",
    r"\(\therefore \alpha = 1,\ \beta = 1,\ \gamma = 0,\ \delta = 3\)",
    r"Now (A) \(\alpha + \beta = 1 + 1 = 2\)",
    r"(B) \(\delta - \gamma = 3 - 0 = 3\)",
    r"(C) \(\delta + \beta = 3 + 1 = 4\)",
    r"(D) \(\alpha + \beta + \gamma = 1 + 1 + 0 = 2 \ne \delta\)"),
  multi=True)

q(11, "Vector Algebra",
  p(r"Let \(a\) and \(b\) be positive real numbers. Suppose \(\overrightarrow{PQ} = a\hat{i} + b\hat{j}\) and \(\overrightarrow{PS} = a\hat{i} - b\hat{j}\) are adjacent sides of a parallelogram \(PQRS\). Let \(\vec{u}\) and \(\vec{v}\) be the projection vectors of \(\vec{w} = \hat{i} + \hat{j}\) along \(\overrightarrow{PQ}\) and \(\overrightarrow{PS}\), respectively. If \(|\vec{u}| + |\vec{v}| = |\vec{w}|\) and if the area of the parallelogram \(PQRS\) is 8, then which of the following statements is/are TRUE?"),
  opts(r"\(a + b = 4\)", r"\(a - b = 2\)", r"The length of the diagonal \(PR\) of the parallelogram \(PQRS\) is 4", r"\(\vec{w}\) is an angle bisector of the vectors \(\overrightarrow{PQ}\) and \(\overrightarrow{PS}\)"),
  ["A", "C"],
  p(img(11, 12, (285, 255, 700, 470), "the parallelogram PQRS with P at the bottom left, Q at the bottom right, R at the top right and S at the top left; PQ is marked ai - bj and PS is marked ai + bj"),
    r"\(\vec{x} = \left\{(\hat{i} + \hat{j}) \cdot \frac{a\hat{i} + b\hat{j}}{\sqrt{a^2 + b^2}}\right\}\frac{a\hat{i} + b\hat{j}}{\sqrt{a^2 + b^2}} = \frac{(a + b)}{\sqrt{a^2 + b^2}} \cdot \frac{a\hat{i} + b\hat{j}}{\sqrt{a^2 + b^2}}\)",
    r"\(\vec{v} = \left\{(\hat{i} + \hat{j}) \cdot \frac{a\hat{i} - b\hat{j}}{\sqrt{a^2 + b^2}}\right\}\frac{a\hat{i} - b\hat{j}}{\sqrt{a^2 + b^2}} = \frac{a - b}{\sqrt{a^2 + b^2}} \times \frac{a\hat{i} - b\hat{j}}{\sqrt{a^2 + b^2}}\)",
    r"given \(\left|\begin{matrix} \hat{i} & \hat{j} & \hat{k} \\ a & b & 0 \\ a & -b & 0 \end{matrix}\right| = 8\)",
    r"\(|\hat{k}(-ab - ab)| = 8\)",
    r"\(ab = 4\)",
    r"Given \(|\vec{x}| + |\vec{v}| = |\vec{w}|\)",
    r"\(\frac{a + b}{\sqrt{a^2 + b^2}} + \frac{|a - b|}{\sqrt{a^2 + b^2}} = \sqrt{2}\)",
    r"If \(a \gt b\): \(2a = \sqrt{2}\sqrt{a^2 + b^2} \Rightarrow 2a^2 = a^2 + b^2\)",
    r"If \(a \lt b\): \(2b = \sqrt{2}\sqrt{a^2 + b^2} \Rightarrow a^2 = b^2 \Rightarrow a = b = 2\)",
    r"\(a + b = 4\)",
    r"\(a - b = 0\), diagonal \(= \overrightarrow{PS} + \overrightarrow{PQ} = 2a\hat{i}\)",
    r"length \(= 2a = 4\)"),
  multi=True)

at(13)

q(12, "Binomial Theorem",
  p(r"For nonnegative integers \(s\) and \(r\), let",
    r"\[\binom{s}{r} = \begin{cases} \frac{s!}{r!(s-r)!} & \text{if } r \le s \\ 0 & \text{if } r \gt s \end{cases}\]",
    r"For positive integers \(m\) and \(n\), let",
    r"\[g(m, n) = \sum_{p=0}^{m+n}\frac{f(m, n, p)}{\binom{n+p}{p}}\]",
    r"where for any nonnegative integer \(p\),",
    r"\[f(m, n, p) = \sum_{i=0}^{p}\binom{m}{i}\binom{n+i}{p}\binom{p+n}{p-i}\]",
    r"Then which of the following statements is/are TRUE?"),
  opts(r"\(g(m, n) = g(n, m)\) for all positive integers \(m, n\)",
       r"\(g(m, n + 1) = g(m + 1, n)\) for all positive integers \(m, n\)",
       r"\(g(2m, 2n) = 2g(m, n)\) for all positive integers \(m, n\)",
       r"\(g(2m, 2n) = (g(m, n))^2\) for all positive integers \(m, n\)"),
  ["A", "B", "D"],
  p(r"\(\frac{f(m, n, p)}{\binom{n+p}{p}} = {}^{p+n}C_p \cdot \frac{1}{{}^{n+p}C_p}\sum_{i=0}^{p}{}^mC_i \cdot {}^nC_{p-i}\)",
    r"\(= {}^mC_0 \cdot {}^nC_p + {}^mC_1 \cdot {}^nC_{p-1} + {}^mC_2 \cdot {}^nC_{p-2} + \ldots + {}^mC_p \cdot {}^nC_0\)",
    r"\((1 + x)^m \cdot (1 + x)^n = \left({}^mC_0 + {}^mC_1 x + {}^mC_2 x^2 + \ldots\right)\left({}^nC_0 + {}^nC_1 x + \ldots + {}^nC_p x^p + \ldots\right)\)",
    r"\(g(m, n) = \sum_{p=0}^{m+n}{}^{m+n}C_p = 2^{m+n}\)",
    r"\(g(2m, 2n) = 2^{2m+2n}\), \(2g(m, n) = 2 \cdot 2^{m+n}\)",
    r"\(g(m, n + 1) = 2^{m+n+1} = g(m + 1, n)\)",
    r"\(g(2m, 2n) = 2^{2m+2n} = (2^{m+n})^2 = (g(m, n))^2\)",
    r"\(g(m, n) = g(n, m)\)"),
  multi=True)

at(14)

q(13, "Permutations and Combinations",
  p(r"An engineer is required to visit a factory for exactly four days during the first 15 days of every month and it is mandatory that <b>no</b> two visits take place on consecutive days. Then the number of all possible ways in which such visits to the factory can be made by the engineer during 1-15 June 2021 is _____"),
  [], {"value": 495, "tolerance": 0},
  p(r"\({}^{15-4+1}C_4 = {}^{12}C_4 = \frac{12 \cdot 11 \cdot 10 \cdot 9}{4 \cdot 3 \cdot 2 \cdot 1} = 495\)"))

q(14, "Permutations and Combinations",
  p(r"In a hotel, four rooms are available. Six persons are to be accommodated in these four rooms in such a way that each of these rooms contains at least one person and at most two persons. Then the number of all possible ways in which this can be done is _____"),
  [], {"value": 1080, "tolerance": 0},
  p(r"\(6 \to 1, 1, 2, 2\)",
    r"\(\frac{6!}{(1!\,1!\,2!\,2!)(2!\,2!)} \times 4!\)",
    r"\(= \frac{180 \times 24}{4} = 1080\)"))

at(14)

q(15, "Probability",
  p(r"Two fair dice, each with faces numbered 1, 2, 3, 4, 5 and 6, are rolled together and the sum of the numbers on the faces is observed. This process is repeated till the sum is either a prime number or a perfect square. Suppose the sum turns out to be a perfect square before it turns out to be a prime number. If \(p\) is the probability that this perfect square is an odd number, then the value of \(14p\) is _____"),
  [], {"value": 8, "tolerance": 0},
  p(r"Square \(\to\) 4 or 9 \(\to\) (1,3), (3,1), (2,2), (6,3), (3,6), (5,4), (4,5)",
    r"Prime \(\to\) 2 or 3 or 5 or 7 or 11",
    r"\(\to\) (1,1), (1,2), (2,1), (1,4), (4,1), (2,3), (3,2), (1,6), (6,1), (5,2), (2,5), (3,4), (4,3), (6,5), (5,6)",
    r"P(square or prime) \(= \frac{22}{36}\)",
    r"P(perfect square is odd | perfect square before prime) \(= \dfrac{\frac{4}{36} + \frac{14}{36}\cdot\frac{4}{36} + \frac{14}{36}\cdot\frac{14}{36}\cdot\frac{4}{36} + \ldots}{\frac{7}{36} + \frac{14}{36}\cdot\frac{7}{36} + \frac{14}{36}\cdot\frac{14}{36}\cdot\frac{7}{36} + \ldots}\)",
    r"\(= \dfrac{\frac{\frac{4}{36}}{1 - \frac{14}{36}}}{\frac{\frac{7}{36}}{1 - \frac{14}{36}}} = \frac{4}{7} = p\)",
    r"\(\Rightarrow 14p = 8\)"))

at(15)

q(16, "Relations and Functions",
  p(r"Let the function \(f : [0, 1] \to \mathbb{R}\) be defined by",
    r"\[f(x) = \frac{4^x}{4^x + 2}\]",
    r"Then the value of",
    r"\[f\left(\frac{1}{40}\right) + f\left(\frac{2}{40}\right) + f\left(\frac{3}{40}\right) + \ldots + f\left(\frac{39}{40}\right) - f\left(\frac{1}{2}\right)\]",
    r"is _____"),
  [], {"value": 19, "tolerance": 0},
  p(r"\(f(x) = \frac{4^x}{4^x + 2}\), \(f(1 - x) = \frac{4^{1-x}}{4^{1-x} + 2} = \frac{2}{4^x + 2}\)",
    r"\(\Rightarrow f(x) + f(1 - x) = 1\)",
    r"\(f\left(\frac{1}{40}\right) + f\left(\frac{2}{40}\right) + \ldots + f\left(\frac{39}{40}\right) - f\left(\frac{1}{2}\right)\)",
    r"\(= \left(f\left(\frac{1}{40}\right) + f\left(\frac{39}{40}\right)\right) + \left(f\left(\frac{2}{40}\right) + f\left(\frac{38}{40}\right)\right) + \ldots + \left(f\left(\frac{19}{40}\right) + f\left(\frac{21}{40}\right)\right) + f\left(\frac{20}{40}\right) - f\left(\frac{1}{2}\right)\)",
    r"\(\Rightarrow \underbrace{1 + 1 + \ldots + 1}_{19\text{ times}} + f\left(\frac{1}{2}\right) - f\left(\frac{1}{2}\right) = 19\)"))

at(16)

q(17, "Integrals",
  p(r"Let \(f : \mathbb{R} \to \mathbb{R}\) be a differentiable function such that its derivative \(f'\) is continuous and \(f(\pi) = -6\). If \(F : [0, \pi] \to \mathbb{R}\) is defined by \(F(x) = \int_0^x f(t)\,dt\), and if",
    r"\[\int_0^{\pi}\left(f'(x) + F(x)\right)\cos x\,dx = 2\]",
    r"then the value of \(f(0)\) is _____"),
  [], {"value": 4, "tolerance": 0},
  p(r"\(I = \int_0^{\pi}\left(f'(x)\cos x + F(x)\cos x\right)dx = 2\)",
    r"\(= \int_0^{\pi} f'(x)\cos x\,dx + \int_0^{\pi} F(x)\cos x\,dx = 2\)",
    r"\(= \left(\cos x\,f(x)\right)_0^{\pi} - \int_0^{\pi}(-\sin x)f(x)\,dx + \int_0^{\pi} F(x)\cos x\,dx = 2\)",
    r"\(\Rightarrow \left(\cos\pi\,f(\pi) - \cos 0\,f(0)\right) + \int_0^{\pi}\sin x\,f(x)\,dx + \int_0^{\pi} F(x)\cos x\,dx = 2\)",
    r"\(\Rightarrow (-1)(-6) - f(0) + \left(\sin x\,F(x)\right)_0^{\pi} - \int_0^{\pi}\cos x\,F(x)\,dx + \int_0^{\pi} F(x)\cos x\,dx = 2\)",
    r"\(\Rightarrow 6 - f(0) + \left(\sin\pi\,F(\pi) - \sin 0\,F(0)\right) = 2\)",
    r"\(\Rightarrow f(0) = 4\)"))

q(18, "Application of Derivatives",
  p(r"Let the function \(f : (0, \pi) \to \mathbb{R}\) be defined by \(f(\theta) = (\sin\theta + \cos\theta)^2 + (\sin\theta - \cos\theta)^4\). Suppose the function \(f\) has a local minimum at \(\theta\) precisely when \(\theta \in \{\lambda_1\pi, \ldots, \lambda_r\pi\}\), where \(0 \lt \lambda_1 \lt \cdots \lt \lambda_r \lt 1\). Then the value of \(\lambda_1 + \cdots + \lambda_r\) is _____"),
  [], {"value": 0.5, "tolerance": 0.01},
  p(r"\(f(\theta) = 1 + \sin 2\theta + (1 - \sin 2\theta)^2\)",
    r"\(= \sin^2 2\theta - \sin 2\theta + 2\)",
    r"\(= \left(\sin 2\theta - \frac{1}{2}\right)^2 + \frac{7}{4}\)",
    r"minima when \(\sin 2\theta = \frac{1}{2} = \sin\frac{\pi}{6}\)",
    r"\(\theta \in (0, \pi)\)",
    r"\(2\theta = \frac{\pi}{6}, \frac{5\pi}{6}\)",
    r"\(\theta = \frac{\pi}{12}, \frac{5\pi}{12}\)",
    r"\(\lambda_1 = \frac{1}{12},\ \lambda_2 = \frac{5}{12}\)",
    r"sum \(= \frac{1}{2}\)"))

paper.save()
