"""JEE Advanced 2016 Paper 2, Maths (Q37 - Q54 as printed), from the official question paper (answers printed under each page)."""
from transcribe.kit import Paper, opts, p

paper = Paper("2016-p2-mat")
q, img, at = paper.q, paper.img, paper.at

at(22)

q(37, "Matrices",
  p(r"Let \(P = \begin{bmatrix} 1 & 0 & 0 \\ 4 & 1 & 0 \\ 16 & 4 & 1 \end{bmatrix}\) and \(I\) be the identity matrix of order 3. If \(Q = [q_{ij}]\) is a matrix such that \(P^{50} - Q = I\), then \(\frac{q_{31} + q_{32}}{q_{21}}\) equals"),
  opts("52", "103", "201", "205"),
  ["B"], None)

q(38, "Sequences and Series",
  p(r"Let \(b_i > 1\) for \(i = 1, 2, \ldots, 101\). Suppose \(\log_e b_1, \log_e b_2, \ldots, \log_e b_{101}\) are in Arithmetic Progression (A.P.) with the common difference \(\log_e 2\). Suppose \(a_1, a_2, \ldots, a_{101}\) are in A.P. such that \(a_1 = b_1\) and \(a_{51} = b_{51}\). If \(t = b_1 + b_2 + \cdots + b_{51}\) and \(s = a_1 + a_2 + \cdots + a_{51}\), then"),
  opts(r"\(s \gt t\) and \(a_{101} \gt b_{101}\)", r"\(s \gt t\) and \(a_{101} \lt b_{101}\)",
       r"\(s \lt t\) and \(a_{101} \gt b_{101}\)", r"\(s \lt t\) and \(a_{101} \lt b_{101}\)"),
  ["B"], None)

q(39, "Trigonometric Functions",
  p(r"The value of \(\displaystyle\sum_{k=1}^{13} \frac{1}{\sin\left(\frac{\pi}{4} + \frac{(k-1)\pi}{6}\right)\sin\left(\frac{\pi}{4} + \frac{k\pi}{6}\right)}\) is equal to"),
  opts(r"\(3 - \sqrt{3}\)", r"\(2(3 - \sqrt{3})\)", r"\(2(\sqrt{3} - 1)\)", r"\(2(2 + \sqrt{3})\)"),
  ["C"], None)

at(23)

q(40, "Integrals",
  p(r"The value of \(\displaystyle\int_{-\pi/2}^{\pi/2} \frac{x^2 \cos x}{1 + e^x}\,dx\) is equal to"),
  opts(r"\(\frac{\pi^2}{4} - 2\)", r"\(\frac{\pi^2}{4} + 2\)", r"\(\pi^2 - e^{\pi/2}\)", r"\(\pi^2 + e^{\pi/2}\)"),
  ["A"], None)

q(41, "Application of Integrals",
  p(r"Area of the region \(\left\{(x, y) \in \mathbb{R}^2 : y \ge \sqrt{|x + 3|},\ 5y \le x + 9 \le 15\right\}\) is equal to"),
  opts(r"\(\frac{1}{6}\)", r"\(\frac{4}{3}\)", r"\(\frac{3}{2}\)", r"\(\frac{5}{3}\)"),
  ["C"], None)

q(42, "Three Dimensional Geometry",
  p(r"Let \(P\) be the image of the point \((3, 1, 7)\) with respect to the plane \(x - y + z = 3\). Then the equation of the plane passing through \(P\) and containing the straight line \(\frac{x}{1} = \frac{y}{2} = \frac{z}{1}\) is"),
  opts(r"\(x + y - 3z = 0\)", r"\(3x + z = 0\)", r"\(x - 4y + 7z = 0\)", r"\(2x - y = 0\)"),
  ["C"], None)

at(24)

q(43, "Limits and Derivatives",
  p(r"Let \(f(x) = \lim_{n \to \infty}\left(\frac{n^n (x + n)\left(x + \frac{n}{2}\right) \cdots \left(x + \frac{n}{n}\right)}{n!\,(x^2 + n^2)\left(x^2 + \frac{n^2}{4}\right) \cdots \left(x^2 + \frac{n^2}{n^2}\right)}\right)^{x/n}\), for all \(x \gt 0\). Then"),
  opts(r"\(f\left(\frac{1}{2}\right) \ge f(1)\)", r"\(f\left(\frac{1}{3}\right) \le f\left(\frac{2}{3}\right)\)",
       r"\(f'(2) \le 0\)", r"\(\frac{f'(3)}{f(3)} \ge \frac{f'(2)}{f(2)}\)"),
  ["B", "C"], None, multi=True)

q(44, "Continuity and Differentiability",
  p(r"Let \(a, b \in \mathbb{R}\) and \(f: \mathbb{R} \to \mathbb{R}\) be defined by \(f(x) = a\cos(|x^3 - x|) + b|x|\sin(|x^3 + x|)\). Then \(f\) is"),
  opts(r"differentiable at \(x = 0\) if \(a = 0\) and \(b = 1\)", r"differentiable at \(x = 1\) if \(a = 1\) and \(b = 0\)",
       r"<b>NOT</b> differentiable at \(x = 0\) if \(a = 1\) and \(b = 0\)", r"<b>NOT</b> differentiable at \(x = 1\) if \(a = 1\) and \(b = 1\)"),
  ["A", "B"], None, multi=True)

at(25)

q(45, "Application of Derivatives",
  p(r"Let \(f: \mathbb{R} \to (0, \infty)\) and \(g: \mathbb{R} \to \mathbb{R}\) be twice differentiable functions such that \(f''\) and \(g''\) are continuous functions on \(\mathbb{R}\). Suppose \(f'(2) = g(2) = 0\), \(f''(2) \ne 0\) and \(g'(2) \ne 0\). If \(\lim_{x \to 2} \frac{f(x)g(x)}{f'(x)g'(x)} = 1\), then"),
  opts(r"\(f\) has a local minimum at \(x = 2\)", r"\(f\) has a local maximum at \(x = 2\)",
       r"\(f''(2) \gt f(2)\)", r"\(f(x) - f''(x) = 0\) for at least one \(x \in \mathbb{R}\)"),
  ["A", "D"], None, multi=True)

q(46, "Continuity and Differentiability",
  p(r"Let \(f: \left[-\frac{1}{2}, 2\right] \to \mathbb{R}\) and \(g: \left[-\frac{1}{2}, 2\right] \to \mathbb{R}\) be functions defined by \(f(x) = [x^2 - 3]\) and \(g(x) = |x|f(x) + |4x - 7|f(x)\), where \([y]\) denotes the greatest integer less than or equal to \(y\) for \(y \in \mathbb{R}\). Then"),
  opts(r"\(f\) is discontinuous exactly at three points in \(\left[-\frac{1}{2}, 2\right]\)",
       r"\(f\) is discontinuous exactly at four points in \(\left[-\frac{1}{2}, 2\right]\)",
       r"\(g\) is <b>NOT</b> differentiable exactly at four points in \(\left(-\frac{1}{2}, 2\right)\)",
       r"\(g\) is <b>NOT</b> differentiable exactly at five points in \(\left(-\frac{1}{2}, 2\right)\)"),
  ["B", "C"], None, multi=True)

at(26)

q(47, "Complex Numbers and Quadratic Equations",
  p(r"Let \(a, b \in \mathbb{R}\) and \(a^2 + b^2 \ne 0\). Suppose \(S = \bigl\{z \in \mathbb{C} : z = \frac{1}{a + ibt},\ t \in \mathbb{R},\ t \ne 0\bigr\}\), where \(i = \sqrt{-1}\). If \(z = x + iy\) and \(z \in S\), then \((x, y)\) lies on"),
  opts(r"the circle with radius \(\frac{1}{2a}\) and centre \(\left(\frac{1}{2a}, 0\right)\) for \(a \gt 0, b \ne 0\)",
       r"the circle with radius \(-\frac{1}{2a}\) and centre \(\left(-\frac{1}{2a}, 0\right)\) for \(a \lt 0, b \ne 0\)",
       r"the \(x\)-axis for \(a \ne 0, b = 0\)", r"the \(y\)-axis for \(a = 0, b \ne 0\)"),
  ["A", "C", "D"], None, multi=True)

q(48, "Conic Sections",
  p(r"Let \(P\) be the point on the parabola \(y^2 = 4x\) which is at the shortest distance from the center \(S\) of the circle \(x^2 + y^2 - 4x - 16y + 64 = 0\). Let \(Q\) be the point on the circle dividing the line segment \(SP\) internally. Then"),
  opts(r"\(SP = 2\sqrt{5}\)", r"\(SQ : QP = (\sqrt{5} + 1) : 2\)",
       r"the \(x\)-intercept of the normal to the parabola at \(P\) is 6", r"the slope of the tangent to the circle at \(Q\) is \(\frac{1}{2}\)"),
  ["A", "C", "D"], None, multi=True)

at(27)

q(49, "Determinants",
  p(r"Let \(a, \lambda, \mu \in \mathbb{R}\). Consider the system of linear equations",
    r"\[ax + 2y = \lambda\]\[3x - 2y = \mu\]",
    "Which of the following statement(s) is(are) correct?"),
  opts(r"If \(a = -3\), then the system has infinitely many solutions for all values of \(\lambda\) and \(\mu\)",
       r"If \(a \ne -3\), then the system has a unique solution for all values of \(\lambda\) and \(\mu\)",
       r"If \(\lambda + \mu = 0\), then the system has infinitely many solutions for \(a = -3\)",
       r"If \(\lambda + \mu \ne 0\), then the system has no solution for \(a = -3\)"),
  ["B", "C", "D"], None, multi=True)

q(50, "Vector Algebra",
  p(r"Let \(\hat{u} = u_1\hat{i} + u_2\hat{j} + u_3\hat{k}\) be a unit vector in \(\mathbb{R}^3\) and \(\hat{w} = \frac{1}{\sqrt{6}}(\hat{i} + \hat{j} + 2\hat{k})\). Given that there exists a vector \(\vec{v}\) in \(\mathbb{R}^3\) such that \(|\hat{u} \times \vec{v}| = 1\) and \(\hat{w} \cdot (\hat{u} \times \vec{v}) = 1\). Which of the following statement(s) is(are) correct?"),
  opts(r"There is exactly one choice for such \(\vec{v}\)", r"There are infinitely many choices for such \(\vec{v}\)",
       r"If \(\hat{u}\) lies in the \(xy\)-plane then \(|u_1| = |u_2|\)", r"If \(\hat{u}\) lies in the \(xz\)-plane then \(2|u_1| = |u_3|\)"),
  ["B", "C"], None, multi=True)

at(28)

para1 = p(r"Football teams \(T_1\) and \(T_2\) have to play two games against each other. It is assumed that the outcomes of the two games are independent. The probabilities of \(T_1\) winning, drawing and losing a game against \(T_2\) are \(\frac{1}{2}, \frac{1}{6}\) and \(\frac{1}{3}\), respectively. Each team gets 3 points for a win, 1 point for a draw and 0 point for a loss in a game. Let \(X\) and \(Y\) denote the total points scored by teams \(T_1\) and \(T_2\), respectively, after two games.")

q(51, "Probability",
  p(para1, r"\(P(X \gt Y)\) is"),
  opts(r"\(\frac{1}{4}\)", r"\(\frac{5}{12}\)", r"\(\frac{1}{2}\)", r"\(\frac{7}{12}\)"),
  ["B"], None)

q(52, "Probability",
  p(para1, r"\(P(X = Y)\) is"),
  opts(r"\(\frac{11}{36}\)", r"\(\frac{1}{3}\)", r"\(\frac{13}{36}\)", r"\(\frac{1}{2}\)"),
  ["C"], None)

at(29)

para2 = p(r"Let \(F_1(x_1, 0)\) and \(F_2(x_2, 0)\), for \(x_1 \lt 0\) and \(x_2 \gt 0\), be the foci of the ellipse \(\frac{x^2}{9} + \frac{y^2}{8} = 1\). Suppose a parabola having vertex at the origin and focus at \(F_2\) intersects the ellipse at point \(M\) in the first quadrant and at point \(N\) in the fourth quadrant.")

q(53, "Conic Sections",
  p(para2, r"The orthocentre of the triangle \(F_1MN\) is"),
  opts(r"\(\left(-\frac{9}{10}, 0\right)\)", r"\(\left(\frac{2}{3}, 0\right)\)", r"\(\left(\frac{9}{10}, 0\right)\)", r"\(\left(\frac{2}{3}, \sqrt{6}\right)\)"),
  ["A"], None)

q(54, "Conic Sections",
  p(para2, r"If the tangents to the ellipse at \(M\) and \(N\) meet at \(R\) and the normal to the parabola at \(M\) meets the \(x\)-axis at \(Q\), then the ratio of area of the triangle \(MQR\) to area of the quadrilateral \(MF_1NF_2\) is"),
  opts(r"\(3 : 4\)", r"\(4 : 5\)", r"\(5 : 8\)", r"\(2 : 3\)"),
  ["C"], None)

paper.save()
