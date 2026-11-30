"""JEE Advanced 2016 Paper 1, Maths (Q.37 - Q.54 as printed), from the official paper with answers."""
from transcribe.kit import Paper, opts, p

paper = Paper("2016-p1-mat")
q, img, at = paper.q, paper.img, paper.at

at(22)

q(37, "Trigonometric Functions",
  p(r"Let \(-\frac{\pi}{6} \lt \theta \lt -\frac{\pi}{12}\). Suppose \(\alpha_1\) and \(\beta_1\) are the roots of the equation \(x^2 - 2x\sec\theta + 1 = 0\) and \(\alpha_2\) and \(\beta_2\) are the roots of the equation \(x^2 + 2x\tan\theta - 1 = 0\). If \(\alpha_1 \gt \beta_1\) and \(\alpha_2 \gt \beta_2\), then \(\alpha_1 + \beta_2\) equals"),
  opts(r"\(2(\sec\theta - \tan\theta)\)", r"\(2\sec\theta\)", r"\(-2\tan\theta\)", r"0"),
  ["C"], None)

q(38, "Permutations and Combinations",
  p(r"A debate club consists of 6 girls and 4 boys. A team of 4 members is to be selected from this club including the selection of a captain (from among these 4 members) for the team. If the team has to include at most one boy, then the number of ways of selecting the team is"),
  opts("380", "320", "260", "95"),
  ["A"], None)

q(39, "Trigonometric Functions",
  p(r"Let \(S = \left\lbrace x \in (-\pi, \pi) : x \neq 0, \pm\frac{\pi}{2} \right\rbrace\). The sum of all distinct solutions of the equation \(\sqrt{3}\sec x + \operatorname{cosec} x + 2(\tan x - \cot x) = 0\) in the set \(S\) is equal to"),
  opts(r"\(-\frac{7\pi}{9}\)", r"\(-\frac{2\pi}{9}\)", "0", r"\(\frac{5\pi}{9}\)"),
  ["C"], None)

at(23)

q(40, "Probability",
  p(r"A computer producing factory has only two plants \(T_1\) and \(T_2\). Plant \(T_1\) produces 20% and plant \(T_2\) produces 80% of the total computers produced. 7% of computers produced in the factory turn out to be defective. It is known that",
    r"\(P\)(computer turns out to be defective given that it is produced in plant \(T_1\)) \(= 10\,P\)(computer turns out to be defective given that it is produced in plant \(T_2\)),",
    r"where \(P(E)\) denotes the probability of an event \(E\). A computer produced in the factory is randomly selected and it does not turn out to be defective. Then the probability that it is produced in plant \(T_2\) is"),
  opts(r"\(\frac{36}{73}\)", r"\(\frac{47}{79}\)", r"\(\frac{78}{93}\)", r"\(\frac{75}{83}\)"),
  ["C"], None)

q(41, "Application of Derivatives",
  p(r"The least value of \(\alpha \in \mathbb{R}\) for which \(4\alpha x^2 + \frac{1}{x} \geq 1\), for all \(x \gt 0\), is"),
  opts(r"\(\frac{1}{64}\)", r"\(\frac{1}{32}\)", r"\(\frac{1}{27}\)", r"\(\frac{1}{25}\)"),
  ["C"], None)

at(24)

q(42, "Three Dimensional Geometry",
  p(r"Consider a pyramid \(OPQRS\) located in the first octant (\(x \geq 0, y \geq 0, z \geq 0\)) with \(O\) as origin, and \(OP\) and \(OR\) along the \(x\)-axis and the \(y\)-axis, respectively. The base \(OPQR\) of the pyramid is a square with \(OP = 3\). The point \(S\) is directly above the mid-point \(T\) of diagonal \(OQ\) such that \(TS = 3\). Then"),
  opts(r"the acute angle between \(OQ\) and \(OS\) is \(\frac{\pi}{3}\)",
       r"the equation of the plane containing the triangle \(OQS\) is \(x - y = 0\)",
       r"the length of the perpendicular from \(P\) to the plane containing the triangle \(OQS\) is \(\frac{3}{\sqrt{2}}\)",
       r"the perpendicular distance from \(O\) to the straight line containing \(RS\) is \(\sqrt{\frac{15}{2}}\)"),
  ["B", "C", "D"], None, multi=True)

at(25)

q(43, "Differential Equations",
  p(r"Let \(f : (0, \infty) \to \mathbb{R}\) be a differentiable function such that \(f'(x) = 2 - \frac{f(x)}{x}\) for all \(x \in (0, \infty)\) and \(f(1) \neq 1\). Then"),
  opts(r"\(\lim_{x \to 0+} f'\left(\frac{1}{x}\right) = 1\)",
       r"\(\lim_{x \to 0+} x f\left(\frac{1}{x}\right) = 2\)",
       r"\(\lim_{x \to 0+} x^2 f'(x) = 0\)",
       r"\(|f(x)| \leq 2\) for all \(x \in (0, 2)\)"),
  ["A"], None, multi=True)

q(44, "Matrices",
  p(r"Let \(P = \begin{bmatrix} 3 & -1 & -2 \\ 2 & 0 & \alpha \\ 3 & -5 & 0 \end{bmatrix}\), where \(\alpha \in \mathbb{R}\). Suppose \(Q = [q_{ij}]\) is a matrix such that \(PQ = kI\), where \(k \in \mathbb{R}\), \(k \neq 0\) and \(I\) is the identity matrix of order 3. If \(q_{23} = -\frac{k}{8}\) and \(\det(Q) = \frac{k^2}{2}\), then"),
  opts(r"\(\alpha = 0, k = 8\)", r"\(4\alpha - k + 8 = 0\)", r"\(\det(P\,\mathrm{adj}(Q)) = 2^9\)", r"\(\det(Q\,\mathrm{adj}(P)) = 2^{13}\)"),
  ["B", "C"], None, multi=True)

at(26)

q(45, "Trigonometric Functions",
  p(r"In a triangle \(XYZ\), let \(x, y, z\) be the lengths of sides opposite to the angles \(X, Y, Z\), respectively, and \(2s = x + y + z\). If \(\frac{s-x}{4} = \frac{s-y}{3} = \frac{s-z}{2}\) and area of incircle of the triangle \(XYZ\) is \(\frac{8\pi}{3}\), then"),
  opts(r"area of the triangle \(XYZ\) is \(6\sqrt{6}\)",
       r"the radius of circumcircle of the triangle \(XYZ\) is \(\frac{35}{6}\sqrt{6}\)",
       r"\(\sin\frac{X}{2}\sin\frac{Y}{2}\sin\frac{Z}{2} = \frac{4}{35}\)",
       r"\(\sin^2\left(\frac{X+Y}{2}\right) = \frac{3}{5}\)"),
  ["A", "C", "D"], None, multi=True)

q(46, "Differential Equations",
  p(r"A solution curve of the differential equation \((x^2 + xy + 4x + 2y + 4)\frac{dy}{dx} - y^2 = 0\), \(x \gt 0\), passes through the point \((1, 3)\). Then the solution curve"),
  opts(r"intersects \(y = x + 2\) exactly at one point",
       r"intersects \(y = x + 2\) exactly at two points",
       r"intersects \(y = (x+2)^2\)",
       r"does NOT intersect \(y = (x+3)^2\)"),
  ["A", "D"], None, multi=True)

at(27)

q(47, "Application of Derivatives",
  p(r"Let \(f : \mathbb{R} \to \mathbb{R}\), \(g : \mathbb{R} \to \mathbb{R}\) and \(h : \mathbb{R} \to \mathbb{R}\) be differentiable functions such that \(f(x) = x^3 + 3x + 2\), \(g(f(x)) = x\) and \(h(g(g(x))) = x\) for all \(x \in \mathbb{R}\). Then"),
  opts(r"\(g'(2) = \frac{1}{15}\)", r"\(h'(1) = 666\)", r"\(h(0) = 16\)", r"\(h(g(3)) = 36\)"),
  ["B", "C"], None, multi=True)

q(48, "Conic Sections",
  p(r"The circle \(C_1 : x^2 + y^2 = 3\), with centre at \(O\), intersects the parabola \(x^2 = 2y\) at the point \(P\) in the first quadrant. Let the tangent to the circle \(C_1\) at \(P\) touches other two circles \(C_2\) and \(C_3\) at \(R_2\) and \(R_3\), respectively. Suppose \(C_2\) and \(C_3\) have equal radii \(2\sqrt{3}\) and centres \(Q_2\) and \(Q_3\), respectively. If \(Q_2\) and \(Q_3\) lie on the \(y\)-axis, then"),
  opts(r"\(Q_2Q_3 = 12\)", r"\(R_2R_3 = 4\sqrt{6}\)", r"area of the triangle \(OR_2R_3\) is \(6\sqrt{2}\)", r"area of the triangle \(PQ_2Q_3\) is \(4\sqrt{2}\)"),
  ["A", "B", "C"], None, multi=True)

q(49, "Conic Sections",
  p(r"Let \(RS\) be the diameter of the circle \(x^2 + y^2 = 1\), where \(S\) is the point \((1, 0)\). Let \(P\) be a variable point (other than \(R\) and \(S\)) on the circle and tangents to the circle at \(S\) and \(P\) meet at the point \(Q\). The normal to the circle at \(P\) intersects a line drawn through \(Q\) parallel to \(RS\) at point \(E\). Then the locus of \(E\) passes through the point(s)"),
  opts(r"\(\left(\frac{1}{3}, \frac{1}{\sqrt{3}}\right)\)", r"\(\left(\frac{1}{4}, \frac{1}{2}\right)\)", r"\(\left(\frac{1}{3}, -\frac{1}{\sqrt{3}}\right)\)", r"\(\left(\frac{1}{4}, -\frac{1}{2}\right)\)"),
  ["A", "C"], None, multi=True)

at(28)

q(50, "Determinants",
  p(r"The total number of distinct \(x \in \mathbb{R}\) for which \(\begin{vmatrix} x & x^2 & 1+x^3 \\ 2x & 4x^2 & 1+8x^3 \\ 3x & 9x^2 & 1+27x^3 \end{vmatrix} = 10\) is"),
  [], {"value": 2, "tolerance": 0}, None)

q(51, "Binomial Theorem",
  p(r"Let \(m\) be the smallest positive integer such that the coefficient of \(x^2\) in the expansion of \((1+x)^2 + (1+x)^3 + \cdots + (1+x)^{49} + (1+mx)^{50}\) is \((3n+1)\,{}^{51}C_3\) for some positive integer \(n\). Then the value of \(n\) is"),
  [], {"value": 5, "tolerance": 0}, None)

at(29)

q(52, "Integrals",
  p(r"The total number of distinct \(x \in [0, 1]\) for which \(\int_0^x \frac{t^2}{1+t^4}\,dt = 2x - 1\) is"),
  [], {"value": 1, "tolerance": 0}, None)

q(53, "Limits and Derivatives",
  p(r"Let \(\alpha, \beta \in \mathbb{R}\) be such that \(\lim_{x \to 0} \frac{x^2\sin(\beta x)}{\alpha x - \sin x} = 1\). Then \(6(\alpha + \beta)\) equals"),
  [], {"value": 7, "tolerance": 0}, None)

q(54, "Matrices",
  p(r"Let \(z = \frac{-1 + \sqrt{3}\,i}{2}\), where \(i = \sqrt{-1}\), and \(r, s \in \{1, 2, 3\}\). Let \(P = \begin{bmatrix} (-z)^r & z^{2s} \\ z^{2s} & z^r \end{bmatrix}\) and \(I\) be the identity matrix of order 2. Then the total number of ordered pairs \((r, s)\) for which \(P^2 = -I\) is"),
  [], {"value": 1, "tolerance": 0}, None)

paper.save()
