"""JEE Advanced 2012 Paper 2, Maths (Q41 - Q60 as printed), from the archived official paper with answers."""
from transcribe.kit import Paper, opts, p

paper = Paper("2012-p2-mat")
q, img, at = paper.q, paper.img, paper.at

at(24)

q(41, "Three Dimensional Geometry",
  p(r"The equation of a plane passing through the line of intersection of the planes \(x + 2y + 3z = 2\) and \(x - y + z = 3\) and at a distance \(\dfrac{2}{\sqrt{3}}\) from the point \((3, 1, -1)\) is"),
  opts(r"\(5x - 11y + z = 17\)", r"\(\sqrt{2}x + y = 3\sqrt{2} - 1\)", r"\(x + y + z = \sqrt{3}\)", r"\(x - \sqrt{2}y = 1 - \sqrt{2}\)"),
  ["A"], None)

q(42, "Trigonometric Functions",
  p(r"Let \(PQR\) be a triangle of area \(\Delta\) with \(a = 2\), \(b = \dfrac{7}{2}\) and \(c = \dfrac{5}{2}\), where \(a\), \(b\) and \(c\) are the lengths of the sides of the triangle opposite to the angles at \(P\), \(Q\) and \(R\) respectively. Then \(\dfrac{2\sin P - \sin 2P}{2\sin P + \sin 2P}\) equals"),
  opts(r"\(\dfrac{3}{4\Delta}\)", r"\(\dfrac{45}{4\Delta}\)", r"\(\left(\dfrac{3}{4\Delta}\right)^2\)", r"\(\left(\dfrac{45}{4\Delta}\right)^2\)"),
  ["C"], None)

q(43, "Vector Algebra",
  p(r"If \(\vec{a}\) and \(\vec{b}\) are vectors such that \(|\vec{a} + \vec{b}| = \sqrt{29}\) and \(\vec{a} \times (2\hat{i} + 3\hat{j} + 4\hat{k}) = (2\hat{i} + 3\hat{j} + 4\hat{k}) \times \vec{b}\), then a possible value of \((\vec{a} + \vec{b}) \cdot (-7\hat{i} + 2\hat{j} + 3\hat{k})\) is"),
  opts("0", "3", "4", "8"),
  ["C"], None)

at(25)

q(44, "Matrices",
  p(r"If \(P\) is a \(3 \times 3\) matrix such that \(P^T = 2P + I\), where \(P^T\) is the transpose of \(P\) and \(I\) is the \(3 \times 3\) identity matrix, then there exists a column matrix \(X = \begin{bmatrix} x \\ y \\ z \end{bmatrix} \ne \begin{bmatrix} 0 \\ 0 \\ 0 \end{bmatrix}\) such that"),
  opts(r"\(PX = \begin{bmatrix} 0 \\ 0 \\ 0 \end{bmatrix}\)", r"\(PX = X\)", r"\(PX = 2X\)", r"\(PX = -X\)"),
  ["D"], None)

q(45, "Limits and Derivatives",
  p(r"Let \(\alpha(a)\) and \(\beta(a)\) be the roots of the equation \(\left(\sqrt[3]{1 + a} - 1\right)x^2 + \left(\sqrt{1 + a} - 1\right)x + \left(\sqrt[6]{1 + a} - 1\right) = 0\) where \(a \gt -1\). Then \(\displaystyle\lim_{a \to 0^+} \alpha(a)\) and \(\displaystyle\lim_{a \to 0^+} \beta(a)\) are"),
  opts(r"\(-\dfrac{5}{2}\) and \(1\)", r"\(-\dfrac{1}{2}\) and \(-1\)", r"\(-\dfrac{7}{2}\) and \(2\)", r"\(-\dfrac{9}{2}\) and \(3\)"),
  ["B"], None)

q(46, "Probability",
  p(r"Four fair dice \(D_1, D_2, D_3\) and \(D_4\), each having six faces numbered 1, 2, 3, 4, 5 and 6, are rolled simultaneously. The probability that \(D_4\) shows a number appearing on one of \(D_1, D_2\) and \(D_3\) is"),
  opts(r"\(\dfrac{91}{216}\)", r"\(\dfrac{108}{216}\)", r"\(\dfrac{125}{216}\)", r"\(\dfrac{127}{216}\)"),
  ["A"], None)

q(47, "Integrals",
  p(r"The value of the integral \[\int_{-\pi/2}^{\pi/2} \left(x^2 + \ln\frac{\pi + x}{\pi - x}\right)\cos x \, dx\] is"),
  opts("0", r"\(\dfrac{\pi^2}{2} - 4\)", r"\(\dfrac{\pi^2}{2} + 4\)", r"\(\dfrac{\pi^2}{2}\)"),
  ["B"], None)

q(48, "Sequences and Series",
  p(r"Let \(a_1, a_2, a_3, \ldots\) be in harmonic progression with \(a_1 = 5\) and \(a_{20} = 25\). The least positive integer \(n\) for which \(a_n \lt 0\) is"),
  opts("22", "23", "24", "25"),
  ["D"], None)

at(26)

PARA_49 = r"Let \(a_n\) denote the number of all \(n\)-digit positive integers formed by the digits 0, 1 or both such that no consecutive digits in them are 0. Let \(b_n\) = the number of such \(n\)-digit integers ending with digit 1 and \(c_n\) = the number of such \(n\)-digit integers ending with digit 0."

q(49, "Permutations and Combinations",
  p(PARA_49, r"The value of \(b_6\) is"),
  opts("7", "8", "9", "11"),
  ["B"], None)

q(50, "Permutations and Combinations",
  p(PARA_49, r"Which of the following is correct?"),
  opts(r"\(a_{17} = a_{16} + a_{15}\)", r"\(c_{17} \ne c_{16} + c_{15}\)", r"\(b_{17} \ne b_{16} + c_{16}\)", r"\(a_{17} = c_{17} + b_{16}\)"),
  ["A"], None)

at(27)

PARA_51 = r"Let \(f(x) = (1 - x)^2 \sin^2 x + x^2\) for all \(x \in \mathbb{R}\), and let \(g(x) = \displaystyle\int_1^x \left(\frac{2(t - 1)}{t + 1} - \ln t\right) f(t) \, dt\) for all \(x \in (1, \infty)\)."

q(51, "Application of Derivatives",
  p(PARA_51, r"Which of the following is true?"),
  opts(r"\(g\) is increasing on \((1, \infty)\)", r"\(g\) is decreasing on \((1, \infty)\)",
       r"\(g\) is increasing on \((1, 2)\) and decreasing on \((2, \infty)\)",
       r"\(g\) is decreasing on \((1, 2)\) and increasing on \((2, \infty)\)"),
  ["B"], None)

q(52, "Trigonometric Functions",
  p(PARA_51, r"Consider the statements:",
    r"\(\mathbf{P}\): There exists some \(x \in \mathbb{R}\) such that \(f(x) + 2x = 2(1 + x^2)\)",
    r"\(\mathbf{Q}\): There exists some \(x \in \mathbb{R}\) such that \(2f(x) + 1 = 2x(1 + x)\)",
    "Then"),
  opts(r"both \(\mathbf{P}\) and \(\mathbf{Q}\) are true", r"\(\mathbf{P}\) is true and \(\mathbf{Q}\) is false",
       r"\(\mathbf{P}\) is false and \(\mathbf{Q}\) is true", r"both \(\mathbf{P}\) and \(\mathbf{Q}\) are false"),
  ["C"], None)

at(28)

PARA_53 = r"A tangent \(PT\) is drawn to the circle \(x^2 + y^2 = 4\) at the point \(P(\sqrt{3}, 1)\). A straight line \(L\), perpendicular to \(PT\) is a tangent to the circle \((x - 3)^2 + y^2 = 1\)."

q(53, "Conic Sections",
  p(PARA_53, r"A possible equation of \(L\) is"),
  opts(r"\(x - \sqrt{3}y = 1\)", r"\(x + \sqrt{3}y = 1\)", r"\(x - \sqrt{3}y = -1\)", r"\(x + \sqrt{3}y = 5\)"),
  ["A"], None)

q(54, "Conic Sections",
  p(PARA_53, r"A common tangent of the two circles is"),
  opts(r"\(x = 4\)", r"\(y = 2\)", r"\(x + \sqrt{3}y = 4\)", r"\(x + 2\sqrt{2}y = 6\)"),
  ["D"], None)

at(29)

q(55, "Continuity and Differentiability",
  p(r"For every integer \(n\), let \(a_n\) and \(b_n\) be real numbers. Let function \(f: \mathbb{R} \to \mathbb{R}\) be given by \[f(x) = \begin{cases} a_n + \sin \pi x, & \text{for } x \in [2n, 2n + 1] \\ b_n + \cos \pi x, & \text{for } x \in (2n - 1, 2n) \end{cases}\] for all integers \(n\).",
    r"If \(f\) is continuous, then which of the following hold(s) for all \(n\)?"),
  opts(r"\(a_{n-1} - b_{n-1} = 0\)", r"\(a_n - b_n = 1\)", r"\(a_n - b_{n+1} = 1\)", r"\(a_{n-1} - b_n = -1\)"),
  ["B", "D"], None, multi=True)

q(56, "Application of Derivatives",
  p(r"If \(f(x) = \displaystyle\int_0^x e^{t^2}(t - 2)(t - 3) \, dt\) for all \(x \in (0, \infty)\), then"),
  opts(r"\(f\) has a local maximum at \(x = 2\)", r"\(f\) is decreasing on \((2, 3)\)",
       r"there exists some \(c \in (0, \infty)\) such that \(f''(c) = 0\)", r"\(f\) has a local minimum at \(x = 3\)"),
  ["A", "B", "C", "D"], None, multi=True)

at(30)

q(57, "Three Dimensional Geometry",
  p(r"If the straight lines \(\dfrac{x - 1}{2} = \dfrac{y + 1}{k} = \dfrac{z}{2}\) and \(\dfrac{x + 1}{5} = \dfrac{y + 1}{2} = \dfrac{z}{k}\) are coplanar, then the plane(s) containing these two lines is(are)"),
  opts(r"\(y + 2z = -1\)", r"\(y + z = -1\)", r"\(y - z = -1\)", r"\(y - 2z = -1\)"),
  ["B", "C"], None, multi=True)

q(58, "Probability",
  p(r"Let \(X\) and \(Y\) be two events such that \(P(X \mid Y) = \dfrac{1}{2}\), \(P(Y \mid X) = \dfrac{1}{3}\) and \(P(X \cap Y) = \dfrac{1}{6}\). Which of the following is (are) correct?"),
  opts(r"\(P(X \cup Y) = \dfrac{2}{3}\)", r"\(X\) and \(Y\) are independent", r"\(X\) and \(Y\) are not independent", r"\(P(X^c \cap Y) = \dfrac{1}{3}\)"),
  ["A", "B"], None, multi=True)

at(31)

q(59, "Determinants",
  p(r"If the adjoint of a \(3 \times 3\) matrix \(P\) is \(\begin{bmatrix} 1 & 4 & 4 \\ 2 & 1 & 7 \\ 1 & 1 & 3 \end{bmatrix}\), then the possible value(s) of the determinant of \(P\) is (are)"),
  opts("-2", "-1", "1", "2"),
  ["A", "D"], None, multi=True)

q(60, "Trigonometric Functions",
  p(r"Let \(f: (-1, 1) \to \mathbb{R}\) be such that \(f(\cos 4\theta) = \dfrac{2}{2 - \sec^2\theta}\) for \(\theta \in \left(0, \dfrac{\pi}{4}\right) \cup \left(\dfrac{\pi}{4}, \dfrac{\pi}{2}\right)\). Then the value(s) of \(f\left(\dfrac{1}{3}\right)\) is (are)"),
  opts(r"\(1 - \sqrt{\dfrac{3}{2}}\)", r"\(1 + \sqrt{\dfrac{3}{2}}\)", r"\(1 - \sqrt{\dfrac{2}{3}}\)", r"\(1 + \sqrt{\dfrac{2}{3}}\)"),
  ["A", "B", "C", "D"], None, multi=True, status="DROPPED",
  note="The paper's key says \"Zero Marks to all\" for this question.")

paper.save()
