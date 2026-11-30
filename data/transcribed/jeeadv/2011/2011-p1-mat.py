"""JEE Advanced 2011 Paper 1, Maths (Q47 - Q69 as printed), from the archived official paper with answers."""
from transcribe.kit import Paper, opts, p

paper = Paper("2011-p1-mat")
q, img, at = paper.q, paper.img, paper.at

at(22)

q(47, "Relations and Functions",
  p(r"Let \((x_0, y_0)\) be the solution of the following equations",
    r"\[(2x)^{\ln 2} = (3y)^{\ln 3}\]",
    r"\[3^{\ln x} = 2^{\ln y}.\]",
    r"Then \(x_0\) is"),
  opts(r"\(\frac{1}{6}\)", r"\(\frac{1}{3}\)", r"\(\frac{1}{2}\)", "6"),
  ["C"], None)

q(48, "Integrals",
  p(r"The value of \(\displaystyle\int_{\sqrt{\ln 2}}^{\sqrt{\ln 3}} \frac{x \sin x^2}{\sin x^2 + \sin(\ln 6 - x^2)}\,dx\) is"),
  opts(r"\(\frac{1}{4}\ln\frac{3}{2}\)", r"\(\frac{1}{2}\ln\frac{3}{2}\)", r"\(\ln\frac{3}{2}\)", r"\(\frac{1}{6}\ln\frac{3}{2}\)"),
  ["A"], None)

at(23)

q(49, "Vector Algebra",
  p(r"Let \(\vec{a} = \hat{i} + \hat{j} + \hat{k}\), \(\vec{b} = \hat{i} - \hat{j} + \hat{k}\) and \(\vec{c} = \hat{i} - \hat{j} - \hat{k}\) be three vectors. A vector \(\vec{v}\) in the plane of \(\vec{a}\) and \(\vec{b}\), whose projection on \(\vec{c}\) is \(\frac{1}{\sqrt{3}}\), is given by"),
  opts(r"\(\hat{i} - 3\hat{j} + 3\hat{k}\)", r"\(-3\hat{i} - 3\hat{j} - \hat{k}\)", r"\(3\hat{i} - \hat{j} + 3\hat{k}\)", r"\(\hat{i} + 3\hat{j} - 3\hat{k}\)"),
  ["C"], None)

q(50, "Trigonometric Functions",
  p(r"Let \(P = \{\theta : \sin\theta - \cos\theta = \sqrt{2}\cos\theta\}\) and \(Q = \{\theta : \sin\theta + \cos\theta = \sqrt{2}\sin\theta\}\) be two sets. Then"),
  opts(r"\(P \subset Q\) and \(Q - P \ne \emptyset\)", r"\(Q \not\subset P\)", r"\(P \not\subset Q\)", r"\(P = Q\)"),
  ["D"], None)

q(51, "Application of Integrals",
  p(r"Let the straight line \(x = b\) divide the area enclosed by \(y = (1-x)^2\), \(y = 0\), and \(x = 0\) into two parts \(R_1\) \((0 \le x \le b)\) and \(R_2\) \((b \le x \le 1)\) such that \(R_1 - R_2 = \frac{1}{4}\). Then \(b\) equals"),
  opts(r"\(\frac{3}{4}\)", r"\(\frac{1}{2}\)", r"\(\frac{1}{3}\)", r"\(\frac{1}{4}\)"),
  ["B"], None)

at(24)

q(52, "Complex Numbers and Quadratic Equations",
  p(r"Let \(\alpha\) and \(\beta\) be the roots of \(x^2 - 6x - 2 = 0\), with \(\alpha > \beta\). If \(a_n = \alpha^n - \beta^n\) for \(n \ge 1\), then the value of \(\frac{a_{10} - 2a_8}{2a_9}\) is"),
  opts("1", "2", "3", "4"),
  ["C"], None)

q(53, "Straight Lines",
  p(r"A straight line \(L\) through the point \((3, -2)\) is inclined at an angle \(60^\circ\) to the line \(\sqrt{3}x + y = 1\). If \(L\) also intersects the \(x\)-axis, then the equation of \(L\) is"),
  opts(r"\(y + \sqrt{3}x + 2 - 3\sqrt{3} = 0\)", r"\(y - \sqrt{3}x + 2 + 3\sqrt{3} = 0\)",
       r"\(\sqrt{3}y - x + 3 + 2\sqrt{3} = 0\)", r"\(\sqrt{3}y + x - 3 + 2\sqrt{3} = 0\)"),
  ["B"], None)

at(25)

q(54, "Vector Algebra",
  p(r"The vector(s) which is/are coplanar with vectors \(\hat{i} + \hat{j} + 2\hat{k}\) and \(\hat{i} + 2\hat{j} + \hat{k}\), and perpendicular to the vector \(\hat{i} + \hat{j} + \hat{k}\) is/are"),
  opts(r"\(\hat{j} - \hat{k}\)", r"\(-\hat{i} + \hat{j}\)", r"\(\hat{i} - \hat{j}\)", r"\(-\hat{j} + \hat{k}\)"),
  ["A", "D"], None, multi=True)

q(55, "Matrices",
  p(r"Let \(M\) and \(N\) be two \(3 \times 3\) non-singular skew-symmetric matrices such that \(MN = NM\). If \(P^T\) denotes the transpose of \(P\), then \(M^2N^2(M^TN)^{-1}(MN^{-1})^T\) is equal to"),
  opts(r"\(M^2\)", r"\(-N^2\)", r"\(-M^2\)", r"\(MN\)"),
  ["A", "B", "C", "D"], None, multi=True, status="BONUS",
  note="Official answer: marks to all (a 3x3 skew-symmetric matrix is always singular, so the data is inconsistent).")

q(56, "Conic Sections",
  p(r"Let the eccentricity of the hyperbola \(\frac{x^2}{a^2} - \frac{y^2}{b^2} = 1\) be reciprocal to that of the ellipse \(x^2 + 4y^2 = 4\). If the hyperbola passes through a focus of the ellipse, then"),
  opts(r"the equation of the hyperbola is \(\frac{x^2}{3} - \frac{y^2}{2} = 1\)",
       r"a focus of the hyperbola is \((2, 0)\)",
       r"the eccentricity of the hyperbola is \(\sqrt{\frac{5}{3}}\)",
       r"the equation of the hyperbola is \(x^2 - 3y^2 = 3\)"),
  ["B", "D"], None, multi=True)

at(26)

q(57, "Continuity and Differentiability",
  p(r"Let \(f : \mathbb{R} \to \mathbb{R}\) be a function such that",
    r"\[f(x + y) = f(x) + f(y),\quad \forall x, y \in \mathbb{R}.\]",
    r"If \(f(x)\) is differentiable at \(x = 0\), then"),
  opts(r"\(f(x)\) is differentiable only in a finite interval containing zero",
       r"\(f(x)\) is continuous \(\forall x \in \mathbb{R}\)",
       r"\(f'(x)\) is constant \(\forall x \in \mathbb{R}\)",
       r"\(f(x)\) is differentiable except at finitely many points"),
  ["B", "C", "D"], None, multi=True, status="NEEDS_REVIEW",
  note="The printed answer gives two alternatives, BC and BCD; the fuller set BCD is stored. Decide which is to be accepted.")

at(27)

PARA1 = (r"Let \(a\), \(b\) and \(c\) be three real numbers satisfying",
         r"\[[a\ \ b\ \ c]\begin{bmatrix} 1 & 9 & 7 \\ 8 & 2 & 7 \\ 7 & 3 & 7 \end{bmatrix} = [0\ \ 0\ \ 0] \qquad \ldots\ldots\text{(E)}\]")

q(58, "Matrices",
  p(*PARA1, r"If the point \(P(a, b, c)\), with reference to (E), lies on the plane \(2x + y + z = 1\), then the value of \(7a + b + c\) is"),
  opts("0", "12", "7", "6"),
  ["D"], None)

q(59, "Complex Numbers and Quadratic Equations",
  p(*PARA1, r"Let \(\omega\) be a solution of \(x^3 - 1 = 0\) with \(\mathrm{Im}(\omega) \gt 0\). If \(a = 2\) with \(b\) and \(c\) satisfying (E), then the value of",
    r"\[\frac{3}{\omega^a} + \frac{1}{\omega^b} + \frac{3}{\omega^c}\]",
    "is equal to"),
  opts("-2", "2", "3", "-3"),
  ["A"], None)

q(60, "Sequences and Series",
  p(*PARA1, r"Let \(b = 6\), with \(a\) and \(c\) satisfying (E). If \(\alpha\) and \(\beta\) are the roots of the quadratic equation \(ax^2 + bx + c = 0\), then",
    r"\[\sum_{n=0}^{\infty}\left(\frac{1}{\alpha} + \frac{1}{\beta}\right)^n\]",
    "is"),
  opts("6", "7", r"\(\frac{6}{7}\)", r"\(\infty\)"),
  ["B"], None)

at(28)

PARA2 = (r"Let \(U_1\) and \(U_2\) be two urns such that \(U_1\) contains 3 white and 2 red balls, and \(U_2\) contains only 1 white ball. A fair coin is tossed. If head appears then 1 ball is drawn at random from \(U_1\) and put into \(U_2\). However, if tail appears then 2 balls are drawn at random from \(U_1\) and put into \(U_2\). Now 1 ball is drawn at random from \(U_2\).",)

q(61, "Probability",
  p(*PARA2, r"The probability of the drawn ball from \(U_2\) being white is"),
  opts(r"\(\frac{13}{30}\)", r"\(\frac{23}{30}\)", r"\(\frac{19}{30}\)", r"\(\frac{11}{30}\)"),
  ["B"], None)

q(62, "Probability",
  p(*PARA2, r"Given that the drawn ball from \(U_2\) is white, the probability that head appeared on the coin is"),
  opts(r"\(\frac{17}{23}\)", r"\(\frac{11}{23}\)", r"\(\frac{15}{23}\)", r"\(\frac{12}{23}\)"),
  ["D"], None)

at(29)

q(63, "Conic Sections",
  p(r"Consider the parabola \(y^2 = 8x\). Let \(\Delta_1\) be the area of the triangle formed by the end points of its latus rectum and the point \(P\left(\frac{1}{2}, 2\right)\) on the parabola, and \(\Delta_2\) be the area of the triangle formed by drawing tangents at \(P\) and at the end points of the latus rectum. Then \(\frac{\Delta_1}{\Delta_2}\) is"),
  [], {"value": 2, "tolerance": 0}, None)

q(64, "Sequences and Series",
  p(r"Let \(a_1, a_2, a_3, \ldots, a_{100}\) be an arithmetic progression with \(a_1 = 3\) and \(S_p = \sum_{i=1}^{p} a_i\), \(1 \le p \le 100\). For any integer \(n\) with \(1 \le n \le 20\), let \(m = 5n\). If \(\frac{S_m}{S_n}\) does not depend on \(n\), then \(a_2\) is"),
  [], {"value": 3, "tolerance": 0}, None, status="NEEDS_REVIEW",
  note="The printed answer reads '3, 9, 3 & 9 both': both 3 and 9 are accepted (a_2 = 3 for common difference 0, 9 for common difference 6). 3 is stored; accept 9 as well.")

q(65, "Trigonometric Functions",
  p(r"The positive integer value of \(n \gt 3\) satisfying the equation",
    r"\[\frac{1}{\sin\left(\frac{\pi}{n}\right)} = \frac{1}{\sin\left(\frac{2\pi}{n}\right)} + \frac{1}{\sin\left(\frac{3\pi}{n}\right)}\]",
    "is"),
  [], {"value": 7, "tolerance": 0}, None)

at(30)

q(66, "Integrals",
  p(r"Let \(f : [1, \infty) \to [2, \infty)\) be a differentiable function such that \(f(1) = 2\). If",
    r"\[6\int_1^x f(t)\,dt = 3x\,f(x) - x^3\]",
    r"for all \(x \ge 1\), then the value of \(f(2)\) is"),
  [], {"value": 6, "tolerance": 0}, None, status="BONUS",
  note="Official answer: marks to all (the condition at x = 1 is inconsistent with f(1) = 2). Differentiating gives f(x) = x^2 + x, so f(2) = 6.")

q(67, "Complex Numbers and Quadratic Equations",
  p(r"If \(z\) is any complex number satisfying \(|z - 3 - 2i| \le 2\), then the minimum value of \(|2z - 6 + 5i|\) is"),
  [], {"value": 5, "tolerance": 0}, None)

q(68, "Application of Derivatives",
  p(r"The minimum value of the sum of real numbers \(a^{-5}\), \(a^{-4}\), \(3a^{-3}\), \(1\), \(a^8\) and \(a^{10}\) with \(a \gt 0\) is"),
  [], {"value": 8, "tolerance": 0}, None)

q(69, "Inverse Trigonometric Functions",
  p(r"Let \(f(\theta) = \sin\left(\tan^{-1}\left(\frac{\sin\theta}{\sqrt{\cos 2\theta}}\right)\right)\), where \(-\frac{\pi}{4} \lt \theta \lt \frac{\pi}{4}\). Then the value of",
    r"\[\frac{d}{d(\tan\theta)}\big(f(\theta)\big)\]",
    "is"),
  [], {"value": 1, "tolerance": 0}, None)

paper.save()
