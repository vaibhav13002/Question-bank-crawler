"""JEE Advanced 2010 Paper 1, Maths (Q29 - Q56 as printed), from the archived official paper with answers."""
from transcribe.kit import Paper, opts, p

paper = Paper("2010-p1-mat")
q, img, at = paper.q, paper.img, paper.at

at(9)

q(29, "Trigonometric Functions",
  p(r"If the angles A, B and C of a triangle are in an arithmetic progression and if a, b and c denote the lengths of the sides opposite to A, B and C respectively, then the value of the expression \(\frac{a}{c}\sin 2C + \frac{c}{a}\sin 2A\) is"),
  opts(r"\(\frac{1}{2}\)", r"\(\frac{\sqrt{3}}{2}\)", r"1", r"\(\sqrt{3}\)"),
  ["D"], None)

q(30, "Three Dimensional Geometry",
  p(r"Equation of the plane containing the straight line \(\frac{x}{2}=\frac{y}{3}=\frac{z}{4}\) and perpendicular to the plane containing the straight lines \(\frac{x}{3}=\frac{y}{4}=\frac{z}{2}\) and \(\frac{x}{4}=\frac{y}{2}=\frac{z}{3}\) is"),
  opts(r"\(x + 2y - 2z = 0\)", r"\(3x + 2y - 2z = 0\)", r"\(x - 2y + z = 0\)", r"\(5x + 2y - 4z = 0\)"),
  ["C"], None)

q(31, "Probability",
  p(r"Let \(\omega\) be a complex cube root of unity with \(\omega \neq 1\). A fair die is thrown three times. If \(r_1\), \(r_2\) and \(r_3\) are the numbers obtained on the die, then the probability that \(\omega^{r_1} + \omega^{r_2} + \omega^{r_3} = 0\) is"),
  opts(r"\(\frac{1}{18}\)", r"\(\frac{1}{9}\)", r"\(\frac{2}{9}\)", r"\(\frac{1}{36}\)"),
  ["C"], None)

q(32, "Vector Algebra",
  p(r"Let P, Q, R and S be the points on the plane with position vectors \(-2\hat{i} - \hat{j}\), \(4\hat{i}\), \(3\hat{i} + 3\hat{j}\) and \(-3\hat{i} + 2\hat{j}\) respectively. The quadrilateral PQRS must be a"),
  opts("parallelogram, which is neither a rhombus nor a rectangle", "square", "rectangle, but not a square", "rhombus, but not a square"),
  ["A"], None)

at(10)

q(33, "Matrices",
  p(r"The number of \(3 \times 3\) matrices A whose entries are either 0 or 1 and for which the system \(A\begin{bmatrix} x \\ y \\ z \end{bmatrix} = \begin{bmatrix} 1 \\ 0 \\ 0 \end{bmatrix}\) has exactly two distinct solutions, is"),
  opts("0", r"\(2^9 - 1\)", "168", "2"),
  ["A"], None)

q(34, "Integrals",
  p(r"The value of \(\displaystyle\lim_{x \to 0} \frac{1}{x^3}\int_0^x \frac{t \ln(1+t)}{t^4+4}\,dt\) is"),
  opts("0", r"\(\frac{1}{12}\)", r"\(\frac{1}{24}\)", r"\(\frac{1}{64}\)"),
  ["B"], None)

q(35, "Complex Numbers and Quadratic Equations",
  p(r"Let p and q be real numbers such that \(p \neq 0\), \(p^3 \neq q\) and \(p^3 \neq -q\). If \(\alpha\) and \(\beta\) are nonzero complex numbers satisfying \(\alpha + \beta = -p\) and \(\alpha^3 + \beta^3 = q\), then a quadratic equation having \(\frac{\alpha}{\beta}\) and \(\frac{\beta}{\alpha}\) as its roots is"),
  opts(r"\((p^3 + q)x^2 - (p^3 + 2q)x + (p^3 + q) = 0\)",
       r"\((p^3 + q)x^2 - (p^3 - 2q)x + (p^3 + q) = 0\)",
       r"\((p^3 - q)x^2 - (5p^3 - 2q)x + (p^3 - q) = 0\)",
       r"\((p^3 - q)x^2 - (5p^3 + 2q)x + (p^3 - q) = 0\)"),
  ["B"], None)

q(36, "Application of Derivatives",
  p(r"Let f, g and h be real-valued functions defined on the interval [0, 1] by \(f(x) = e^{x^2} + e^{-x^2}\), \(g(x) = x e^{x^2} + e^{-x^2}\) and \(h(x) = x^2 e^{x^2} + e^{-x^2}\). If a, b and c denote, respectively, the absolute maximum of f, g and h on [0, 1], then"),
  opts(r"\(a = b\) and \(c \neq b\)", r"\(a = c\) and \(a \neq b\)", r"\(a \neq b\) and \(c \neq b\)", r"\(a = b = c\)"),
  ["D"], None)

at(11)

q(37, "Conic Sections",
  p(r"Let A and B be two distinct points on the parabola \(y^2 = 4x\). If the axis of the parabola touches a circle of radius r having AB as its diameter, then the slope of the line joining A and B can be"),
  opts(r"\(-\frac{1}{r}\)", r"\(\frac{1}{r}\)", r"\(\frac{2}{r}\)", r"\(-\frac{2}{r}\)"),
  ["C", "D"], None, multi=True)

q(38, "Trigonometric Functions",
  p(r"Let ABC be a triangle such that \(\angle ACB = \frac{\pi}{6}\) and let a, b and c denote the lengths of the sides opposite to A, B and C respectively. The value(s) of x for which \(a = x^2 + x + 1\), \(b = x^2 - 1\) and \(c = 2x + 1\) is (are)"),
  opts(r"\(-(2 + \sqrt{3})\)", r"\(1 + \sqrt{3}\)", r"\(2 + \sqrt{3}\)", r"\(4\sqrt{3}\)"),
  ["B"], None, multi=True)

q(39, "Complex Numbers and Quadratic Equations",
  p(r"Let \(z_1\) and \(z_2\) be two distinct complex numbers and let \(z = (1 - t)z_1 + t z_2\) for some real number t with \(0 \lt t \lt 1\). If Arg(w) denotes the principal argument of a nonzero complex number w, then"),
  opts(r"\(|z - z_1| + |z - z_2| = |z_1 - z_2|\)",
       r"\(\text{Arg}(z - z_1) = \text{Arg}(z - z_2)\)",
       r"\(\begin{vmatrix} z - z_1 & \bar{z} - \bar{z_1} \\ z_2 - z_1 & \bar{z_2} - \bar{z_1} \end{vmatrix} = 0\)",
       r"\(\text{Arg}(z - z_1) = \text{Arg}(z_2 - z_1)\)"),
  ["A", "C", "D"], None, multi=True)

at(12)

q(40, "Integrals",
  p(r"Let f be a real-valued function defined on the interval \((0, \infty)\) by \(f(x) = \ln x + \int_0^x \sqrt{1 + \sin t}\,dt\). Then which of the following statement(s) is (are) true?"),
  opts(r"\(f''(x)\) exists for all \(x \in (0, \infty)\)",
       r"\(f'(x)\) exists for all \(x \in (0, \infty)\) and \(f'\) is continuous on \((0, \infty)\), but not differentiable on \((0, \infty)\)",
       r"there exists \(\alpha \gt 1\) such that \(|f'(x)| \lt |f(x)|\) for all \(x \in (\alpha, \infty)\)",
       r"there exists \(\beta \gt 0\) such that \(|f(x)| + |f'(x)| \le \beta\) for all \(x \in (0, \infty)\)"),
  ["B", "C"], None, multi=True)

q(41, "Integrals",
  p(r"The value(s) of \(\displaystyle\int_0^1 \frac{x^4(1-x)^4}{1+x^2}\,dx\) is (are)"),
  opts(r"\(\frac{22}{7} - \pi\)", r"\(\frac{2}{105}\)", "0", r"\(\frac{71}{15} - \frac{3\pi}{2}\)"),
  ["A"], None, multi=True)

PARA_T = (r"Let p be an odd prime number and \(T_p\) be the following set of \(2 \times 2\) matrices: "
          r"\[T_p = \left\{ A = \begin{bmatrix} a & b \\ c & a \end{bmatrix} : a, b, c \in \{0, 1, 2, \ldots, p-1\} \right\}\]")

q(42, "Matrices",
  p(PARA_T, r"The number of A in \(T_p\) such that A is either symmetric or skew-symmetric or both, and det(A) divisible by p is"),
  opts(r"\((p-1)^2\)", r"\(2(p-1)\)", r"\((p-1)^2 + 1\)", r"\(2p - 1\)"),
  ["D"], None)

q(43, "Matrices",
  p(PARA_T, r"The number of A in \(T_p\) such that the trace of A is not divisible by p but det(A) is divisible by p is",
    r"[Note: The trace of a matrix is the sum of its diagonal entries.]"),
  opts(r"\((p-1)(p^2 - p + 1)\)", r"\(p^3 - (p-1)^2\)", r"\((p-1)^2\)", r"\((p-1)(p^2 - 2)\)"),
  ["C"], None)

at(13)

q(44, "Matrices",
  p(PARA_T, r"The number of A in \(T_p\) such that det(A) is not divisible by p is"),
  opts(r"\(2p^2\)", r"\(p^3 - 5p\)", r"\(p^3 - 3p\)", r"\(p^3 - p^2\)"),
  ["D"], None)

PARA_C = r"The circle \(x^2 + y^2 - 8x = 0\) and hyperbola \(\frac{x^2}{9} - \frac{y^2}{4} = 1\) intersect at the points A and B."

q(45, "Conic Sections",
  p(PARA_C, "Equation of a common tangent with positive slope to the circle as well as to the hyperbola is"),
  opts(r"\(2x - \sqrt{5}y - 20 = 0\)", r"\(2x - \sqrt{5}y + 4 = 0\)", r"\(3x - 4y + 8 = 0\)", r"\(4x - 3y + 4 = 0\)"),
  ["B"], None)

q(46, "Conic Sections",
  p(PARA_C, "Equation of the circle with AB as its diameter is"),
  opts(r"\(x^2 + y^2 - 12x + 24 = 0\)", r"\(x^2 + y^2 + 12x + 24 = 0\)",
       r"\(x^2 + y^2 + 24x - 12 = 0\)", r"\(x^2 + y^2 - 24x - 12 = 0\)"),
  ["A"], None)

q(47, "Trigonometric Functions",
  p(r"The number of values of \(\theta\) in the interval \(\left(-\frac{\pi}{2}, \frac{\pi}{2}\right)\) such that \(\theta \neq \frac{n\pi}{5}\) for \(n = 0, \pm 1, \pm 2\) and \(\tan\theta = \cot 5\theta\) as well as \(\sin 2\theta = \cos 4\theta\) is"),
  [], {"value": 3, "tolerance": 0}, None)

at(14)

q(48, "Trigonometric Functions",
  p(r"The maximum value of the expression \(\frac{1}{\sin^2\theta + 3\sin\theta\cos\theta + 5\cos^2\theta}\) is"),
  [], {"value": 2, "tolerance": 0}, None)

q(49, "Vector Algebra",
  p(r"If \(\vec{a}\) and \(\vec{b}\) are vectors in space given by \(\vec{a} = \frac{\hat{i} - 2\hat{j}}{\sqrt{5}}\) and \(\vec{b} = \frac{2\hat{i} + \hat{j} + 3\hat{k}}{\sqrt{14}}\), then the value of \((2\vec{a} + \vec{b}) \cdot \left[(\vec{a} \times \vec{b}) \times (\vec{a} - 2\vec{b})\right]\) is"),
  [], {"value": 5, "tolerance": 0}, None)

q(50, "Conic Sections",
  p(r"The line \(2x + y = 1\) is tangent to the hyperbola \(\frac{x^2}{a^2} - \frac{y^2}{b^2} = 1\). If this line passes through the point of intersection of the nearest directrix and the x-axis, then the eccentricity of the hyperbola is"),
  [], {"value": 2, "tolerance": 0}, None)

q(51, "Three Dimensional Geometry",
  p(r"If the distance between the plane \(Ax - 2y + z = d\) and the plane containing the lines \(\frac{x-1}{2} = \frac{y-2}{3} = \frac{z-3}{4}\) and \(\frac{x-2}{3} = \frac{y-3}{4} = \frac{z-4}{5}\) is \(\sqrt{6}\), then \(|d|\) is"),
  [], {"value": 6, "tolerance": 0}, None)

q(52, "Integrals",
  p(r"For any real number x, let [x] denote the largest integer less than or equal to x. Let f be a real valued function defined on the interval [-10, 10] by "
    r"\[f(x) = \begin{cases} x - [x] & \text{if } [x] \text{ is odd,} \\ 1 + [x] - x & \text{if } [x] \text{ is even.} \end{cases}\]"
    r"Then the value of \(\frac{\pi^2}{10}\int_{-10}^{10} f(x)\cos\pi x\,dx\) is"),
  [], {"value": 4, "tolerance": 0}, None)

q(53, "Determinants",
  p(r"Let \(\omega\) be the complex number \(\cos\frac{2\pi}{3} + i\sin\frac{2\pi}{3}\). Then the number of distinct complex numbers z satisfying \(\begin{vmatrix} z+1 & \omega & \omega^2 \\ \omega & z+\omega^2 & 1 \\ \omega^2 & 1 & z+\omega \end{vmatrix} = 0\) is equal to"),
  [], {"value": 1, "tolerance": 0}, None)

at(15)

q(54, "Sequences and Series",
  p(r"Let \(S_k\), \(k = 1, 2, \ldots, 100\), denote the sum of the infinite geometric series whose first term is \(\frac{k-1}{k!}\) and the common ratio is \(\frac{1}{k}\). Then the value of \(\frac{100^2}{100!} + \sum_{k=1}^{100} \left|(k^2 - 3k + 1)S_k\right|\) is"),
  [], {"value": 3, "tolerance": 0}, None)

q(55, "Trigonometric Functions",
  p(r"The number of all possible values of \(\theta\), where \(0 \lt \theta \lt \pi\), for which the system of equations "
    r"\[(y + z)\cos 3\theta = (xyz)\sin 3\theta\]\[x\sin 3\theta = \frac{2\cos 3\theta}{y} + \frac{2\sin 3\theta}{z}\]\[(xyz)\sin 3\theta = (y + 2z)\cos 3\theta + y\sin 3\theta\]"
    r"have a solution \((x_0, y_0, z_0)\) with \(y_0 z_0 \neq 0\), is"),
  [], {"value": 3, "tolerance": 0}, None)

q(56, "Differential Equations",
  p(r"Let f be a real-valued differentiable function on \(\mathbb{R}\) (the set of all real numbers) such that \(f(1) = 1\). If the y-intercept of the tangent at any point P(x, y) on the curve \(y = f(x)\) is equal to the cube of the abscissa of P, then the value of \(f(-3)\) is equal to"),
  [], {"value": 9, "tolerance": 0}, None)

paper.save()
