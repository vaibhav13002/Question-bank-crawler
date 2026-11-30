"""JEE Advanced 2014 Paper 1, Maths (Q41 - Q60 as printed), from the official paper with answers printed under each question."""
from transcribe.kit import Paper, opts, p

paper = Paper("2014-p1-mat")
q, img, at = paper.q, paper.img, paper.at

at(19)

q(41, "Matrices",
  p(r"Let \(M\) and \(N\) be two \(3 \times 3\) matrices such that \(MN = NM\). Further, if \(M \neq N^2\) and \(M^2 = N^4\), then"),
  opts(r"determinant of \((M^2 + MN^2)\) is 0",
       r"there is a \(3 \times 3\) non-zero matrix \(U\) such that \((M^2 + MN^2)U\) is the zero matrix",
       r"determinant of \((M^2 + MN^2) \geq 1\)",
       r"for a \(3 \times 3\) matrix \(U\), if \((M^2 + MN^2)U\) equals the zero matrix then \(U\) is the zero matrix"),
  ["A", "B"], None, multi=True)

q(42, "Relations and Functions",
  p(r"For every pair of continuous functions \(f, g: [0,1] \rightarrow \mathbb{R}\) such that",
    r"\[\max\{f(x): x \in [0,1]\} = \max\{g(x): x \in [0,1]\},\]",
    "the correct statement(s) is(are) :"),
  opts(r"\((f(c))^2 + 3f(c) = (g(c))^2 + 3g(c)\) for some \(c \in [0,1]\)",
       r"\((f(c))^2 + f(c) = (g(c))^2 + 3g(c)\) for some \(c \in [0,1]\)",
       r"\((f(c))^2 + 3f(c) = (g(c))^2 + g(c)\) for some \(c \in [0,1]\)",
       r"\((f(c))^2 = (g(c))^2\) for some \(c \in [0,1]\)"),
  ["A", "D"], None, multi=True)

q(43, "Integrals",
  p(r"Let \(f: (0,\infty) \rightarrow \mathbb{R}\) be given by",
    r"\[f(x) = \int_{1/x}^{x} e^{-\left(t + \frac{1}{t}\right)} \frac{dt}{t}.\]",
    "Then"),
  opts(r"\(f(x)\) is monotonically increasing on \([1,\infty)\)",
       r"\(f(x)\) is monotonically decreasing on \((0,1)\)",
       r"\(f(x) + f\left(\frac{1}{x}\right) = 0\), for all \(x \in (0,\infty)\)",
       r"\(f(2^x)\) is an odd function of \(x\) on \(\mathbb{R}\)"),
  ["A", "C", "D"], None, multi=True)

q(44, "Application of Derivatives",
  p(r"Let \(a \in \mathbb{R}\) and let \(f: \mathbb{R} \rightarrow \mathbb{R}\) be given by",
    r"\[f(x) = x^5 - 5x + a.\]",
    "Then"),
  opts(r"\(f(x)\) has three real roots if \(a \gt 4\)",
       r"\(f(x)\) has only one real root if \(a \gt 4\)",
       r"\(f(x)\) has three real roots if \(a \lt -4\)",
       r"\(f(x)\) has three real roots if \(-4 \lt a \lt 4\)"),
  ["B", "D"], None, multi=True)

q(45, "Continuity and Differentiability",
  p(r"Let \(f: [a,b] \rightarrow [1,\infty)\) be a continuous function and let \(g: \mathbb{R} \rightarrow \mathbb{R}\) be defined as",
    r"\[g(x) = \begin{cases} 0 & \text{if } x \lt a, \\ \int_a^x f(t)\,dt & \text{if } a \leq x \leq b, \\ \int_a^b f(t)\,dt & \text{if } x \gt b. \end{cases}\]",
    "Then"),
  opts(r"\(g(x)\) is continuous but not differentiable at \(a\)",
       r"\(g(x)\) is differentiable on \(\mathbb{R}\)",
       r"\(g(x)\) is continuous but not differentiable at \(b\)",
       r"\(g(x)\) is continuous and differentiable at either \(a\) or \(b\) but not both"),
  ["A", "C"], None, multi=True)

q(46, "Relations and Functions",
  p(r"Let \(f: \left(-\frac{\pi}{2}, \frac{\pi}{2}\right) \rightarrow \mathbb{R}\) be given by",
    r"\[f(x) = (\log(\sec x + \tan x))^3.\]",
    "Then"),
  opts(r"\(f(x)\) is an odd function",
       r"\(f(x)\) is a one-one function",
       r"\(f(x)\) is an onto function",
       r"\(f(x)\) is an even function"),
  ["A", "B", "C"], None, multi=True)

q(47, "Three Dimensional Geometry",
  p(r"From a point \(P(\lambda, \lambda, \lambda)\), perpendiculars \(PQ\) and \(PR\) are drawn respectively on the lines \(y = x,\ z = 1\) and \(y = -x,\ z = -1\). If \(P\) is such that \(\angle QPR\) is a right angle, then the possible value(s) of \(\lambda\) is(are)"),
  opts(r"\(\sqrt{2}\)", r"\(1\)", r"\(-1\)", r"\(-\sqrt{2}\)"),
  ["C"], None, multi=True)

q(48, "Vector Algebra",
  p(r"Let \(\vec{x}, \vec{y}\) and \(\vec{z}\) be three vectors each of magnitude \(\sqrt{2}\) and the angle between each pair of them is \(\frac{\pi}{3}\). If \(\vec{a}\) is a nonzero vector perpendicular to \(\vec{x}\) and \(\vec{y} \times \vec{z}\) and \(\vec{b}\) is a nonzero vector perpendicular to \(\vec{y}\) and \(\vec{z} \times \vec{x}\), then"),
  opts(r"\(\vec{b} = (\vec{b} \cdot \vec{z})(\vec{z} - \vec{x})\)",
       r"\(\vec{a} = (\vec{a} \cdot \vec{y})(\vec{y} - \vec{z})\)",
       r"\(\vec{a} \cdot \vec{b} = -(\vec{a} \cdot \vec{y})(\vec{b} \cdot \vec{z})\)",
       r"\(\vec{a} = (\vec{a} \cdot \vec{y})(\vec{z} - \vec{y})\)"),
  ["A", "B", "C"], None, multi=True)

q(49, "Conic Sections",
  p(r"A circle \(S\) passes through the point \((0,1)\) and is orthogonal to the circles \((x-1)^2 + y^2 = 16\) and \(x^2 + y^2 = 1\). Then"),
  opts(r"radius of \(S\) is 8", r"radius of \(S\) is 7", r"centre of \(S\) is \((-7, 1)\)", r"centre of \(S\) is \((-8, 1)\)"),
  ["B", "C"], None, multi=True)

q(50, "Matrices",
  p(r"Let \(M\) be a \(2 \times 2\) symmetric matrix with integer entries. Then \(M\) is invertible if"),
  opts(r"the first column of \(M\) is the transpose of the second row of \(M\)",
       r"the second row of \(M\) is the transpose of the first column of \(M\)",
       r"\(M\) is a diagonal matrix with nonzero entries in the main diagonal",
       r"the product of entries in the main diagonal of \(M\) is not the square of an integer"),
  ["C", "D"], None, multi=True)

at(23)

q(51, "Sequences and Series",
  p(r"Let \(a, b, c\) be positive integers such that \(\frac{b}{a}\) is an integer. If \(a, b, c\) are in geometric progression and the arithmetic mean of \(a, b, c\) is \(b + 2\), then the value of",
    r"\[\frac{a^2 + a - 14}{a + 1}\]",
    "is"),
  [], {"value": 4, "tolerance": 0}, None)

q(52, "Permutations and Combinations",
  p(r"Let \(n \geq 2\) be an integer. Take \(n\) distinct points on a circle and join each pair of points by a line segment. Colour the line segment joining every pair of adjacent points by blue and the rest by red. If the number of red and blue line segments are equal, then the value of \(n\) is"),
  [], {"value": 5, "tolerance": 0}, None)

q(53, "Permutations and Combinations",
  p(r"Let \(n_1 \lt n_2 \lt n_3 \lt n_4 \lt n_5\) be positive integers such that \(n_1 + n_2 + n_3 + n_4 + n_5 = 20\). Then the number of such distinct arrangements \((n_1, n_2, n_3, n_4, n_5)\) is"),
  [], {"value": 7, "tolerance": 0}, None)

at(24)

q(54, "Continuity and Differentiability",
  p(r"Let \(f: \mathbb{R} \rightarrow \mathbb{R}\) and \(g: \mathbb{R} \rightarrow \mathbb{R}\) be respectively given by \(f(x) = |x| + 1\) and \(g(x) = x^2 + 1\). Define \(h: \mathbb{R} \rightarrow \mathbb{R}\) by",
    r"\[h(x) = \begin{cases} \max\{f(x), g(x)\} & \text{if } x \leq 0, \\ \min\{f(x), g(x)\} & \text{if } x \gt 0. \end{cases}\]",
    r"The number of points at which \(h(x)\) is not differentiable is"),
  [], {"value": 3, "tolerance": 0}, None)

q(55, "Integrals",
  p("The value of",
    r"\[\int_0^1 4x^3 \left\{\frac{d^2}{dx^2}(1 - x^2)^5\right\} dx\]",
    "is"),
  [], {"value": 2, "tolerance": 0}, None)

q(56, "Application of Derivatives",
  p(r"The slope of the tangent to the curve \((y - x^5)^2 = x(1 + x^2)^2\) at the point \((1, 3)\) is"),
  [], {"value": 8, "tolerance": 0}, None)

q(57, "Limits and Derivatives",
  p(r"The largest value of the nonnegative integer \(a\) for which",
    r"\[\lim_{x \to 1} \left\{\frac{-ax + \sin(x - 1) + a}{x + \sin(x - 1) - 1}\right\}^{\frac{1 - x}{1 - \sqrt{x}}} = \frac{1}{4}\]",
    "is"),
  [], {"value": 0, "tolerance": 0}, None)

at(25)

q(58, "Inverse Trigonometric Functions",
  p(r"Let \(f: [0, 4\pi] \rightarrow [0, \pi]\) be defined by \(f(x) = \cos^{-1}(\cos x)\). The number of points \(x \in [0, 4\pi]\) satisfying the equation",
    r"\[f(x) = \frac{10 - x}{10}\]",
    "is"),
  [], {"value": 3, "tolerance": 0}, None)

q(59, "Application of Integrals",
  p(r"For a point \(P\) in the plane, let \(d_1(P)\) and \(d_2(P)\) be the distances of the point \(P\) from the lines \(x - y = 0\) and \(x + y = 0\) respectively. The area of the region \(R\) consisting of all points \(P\) lying in the first quadrant of the plane and satisfying \(2 \leq d_1(P) + d_2(P) \leq 4\), is"),
  [], {"value": 6, "tolerance": 0}, None)

q(60, "Vector Algebra",
  p(r"Let \(\vec{a}, \vec{b}\) and \(\vec{c}\) be three non-coplanar unit vectors such that the angle between every pair of them is \(\frac{\pi}{3}\). If \(\vec{a} \times \vec{b} + \vec{b} \times \vec{c} = p\vec{a} + q\vec{b} + r\vec{c}\), where \(p, q\) and \(r\) are scalars, then the value of \(\frac{p^2 + 2q^2 + r^2}{q^2}\) is"),
  [], {"value": 4, "tolerance": 0}, None)

paper.save()
