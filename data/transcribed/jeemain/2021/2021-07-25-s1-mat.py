"""25 Jul 2021 Shift 1, Maths (Q1-Q30), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2021-07-25-s1-mat")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(1, "Application of Integrals",
  p(r"The area (in sq. units) of the region, given by the set \(\{(x, y) \in R \times R \mid x \ge 0,\ 2x^2 \le y \le 4 - 2x\}\) is:"),
  opts(r"\(\frac{7}{3}\)", r"\(\frac{17}{3}\)", r"\(\frac{8}{3}\)", r"\(\frac{13}{3}\)"),
  ["A"],
  p(img(1, 2, (170, 365, 640, 735), "Parabola y = 2x^2 and the line y = 4 - 2x meeting at (-2, 8) and (1, 2); the shaded region lies in the first quadrant between the y-axis, the parabola and the line, with the points (0, 4), (1, 2), (-2, 0), O and (1, 0) marked"),
    r"\(2x^2 = 4 - 2x\)",
    r"\(x^2 + x - 2 = 0\)",
    r"\((x + 2)(x - 1) = 0\)",
    r"\(x = -2,\ x = 1\)",
    r"Required area \(= \frac{1}{2}(2 + 4) \times 1 - \int_0^1 2x^2\,dx = 3 - \frac{2}{3} = \frac{7}{3}\) square units"))

q(2, "Conic Sections",
  p(r"The locus of the centroid of the triangle formed by any point P on the hyperbola \(16x^2 - 9y^2 + 32x + 36y - 164 = 0\) and its foci is:"),
  opts(r"\(16x^2 - 9y^2 + 32x + 36y - 36 = 0\)",
       r"\(9x^2 - 16y^2 + 36x + 32y - 36 = 0\)",
       r"\(16x^2 - 9y^2 + 32x + 36y - 144 = 0\)",
       r"\(9x^2 - 16y^2 + 36x + 32y - 144 = 0\)"),
  ["A"],
  p(r"Given \(\frac{(x + 1)^2}{9} - \frac{(y - 2)^2}{16} = 1\)",
    r"Let \(x + 1 = X\), \(y - 2 = Y\)",
    r"\(\frac{X^2}{9} - \frac{Y^2}{16} = 1\)",
    r"\(a = 3,\ b = 4\)",
    r"\(b^2 = a^2(e^2 - 1) \Rightarrow e = \frac{5}{3}\)",
    r"Focus \((\pm ae, 0) \Rightarrow X = \pm ae,\ Y = 0\)",
    r"\(x + 1 = \pm 5,\ y - 2 = 0\)",
    r"\(x = -6, 4,\ y = 2\)",
    r"Hence focus \(S(-6, 2),\ S'(4, 2)\)",
    r"Let any point on the hyperbola \(x + 1 = 3\sec\theta,\ y - 2 = 4\tan\theta \Rightarrow P(-1 + 3\sec\theta,\ 2 + 4\tan\theta)\)",
    img(2, 3, (670, 480, 960, 665), "Hyperbola with two branches on either side of the vertical line x = -1, centre C(-1, 2) on the horizontal dashed line y = 2"),
    r"Hence centroid is \(\equiv \left(\frac{-6 + 4 - 1 + 3\sec\theta}{3},\ \frac{2 + 2 + 2 + 4\tan\theta}{3}\right)\)",
    r"\(h = \frac{-3 + 3\sec\theta}{3} \Rightarrow \sec\theta = \frac{3h + 3}{3}\)",
    r"\(\Rightarrow \tan\theta = \frac{3k - 6}{4}\)",
    r"\(\sec^2\theta - \tan^2\theta = 1\)",
    r"\(\left(\frac{3h + 3}{3}\right)^2 - \frac{(3k - 6)^2}{16} = 1\)",
    r"Locus is \(\frac{9(x + 1)^2}{9} - \frac{9(y - 2)^2}{16} = 1\)",
    r"\(\Rightarrow 16x^2 - 9y^2 + 32x + 36y - 36 = 0\)"))

at(3)

q(3, "Sequences and Series",
  p(r"Let \(S_n\) be the sum of the first n terms of an arithmetic progression. If \(S_{3n} = 3S_{2n}\), then the value of \(\frac{S_{4n}}{S_{2n}}\) is:"),
  opts("6", "8", "4", "2"),
  ["A"],
  p(r"\(\frac{S_{3n}}{S_{2n}} = \frac{\frac{3n}{2}[2a + (3n - 1)d]}{\frac{2n}{2}[2a + (2n - 1)d]} = 3\)",
    r"\(\Rightarrow 2a + (3n - 1)d = 2[2a + (2n - 1)d]\)",
    r"\(\Rightarrow 2a + (n - 1)d = 0\) ......(1)",
    r"Now \(\frac{S_{4n}}{S_{2n}} = \frac{\frac{4n}{2}[2a + (4n - 1)d]}{\frac{2n}{2}[2a + (2n - 1)d]}\)",
    r"\(= \frac{2[2a + (4n - 1)d]}{[2a + (2n - 1)d]}\)",
    r"Put \(2a = -(n - 1)d\), we have \(\frac{S_{4n}}{S_{2n}} = \frac{2[3nd]}{nd} = 6\)"))

at(4)

q(4, "Probability",
  p(r"Let 9 distinct balls distributed among 4 boxes, \(B_1, B_2, B_3\) and \(B_4\). If the probability that \(B_3\) contains exactly 3 balls is \(k\left(\frac{3}{4}\right)^9\) then k lies in the set:"),
  opts(r"\(\{x \in R : |x - 1| \lt 1\}\)", r"\(\{x \in R : |x - 2| \le 1\}\)",
       r"\(\{x \in R : |x - 3| \lt 1\}\)", r"\(\{x \in R : |x - 5| \le 1\}\)"),
  ["C"],
  p(r"The number of ways of distributing 9 distinct balls in 4 boxes \(B_1, B_2, B_3\) and \(B_4\) is \(= 4^9\)",
    r"When box \(B_3\) contains exactly 3 balls then the number of ways \(= {}^9C_3 \times (3)^6\)",
    r"Probability \(= {}^9C_3 \times \frac{3^6}{4^9} = \frac{28}{9}\left(\frac{3}{4}\right)^9\)",
    r"Hence \(k = \frac{28}{9} = 3\frac{1}{9}\)",
    r"Clearly \(2 \lt k \lt 4 \Rightarrow k \in \{x \in R : |x - 3| \lt 1\}\)"))

q(5, "Trigonometric Functions",
  p(r"A spherical gas balloon of radius 16 meter subtends an angle \(60^\circ\) at the eye of the observer A while the angle of elevation of its center from the eyes of A is \(75^\circ\). Then the height (in meter) of the top most point of the balloon from the level of the observer's eye is:"),
  opts(r"\(8(\sqrt{2} + 2 + \sqrt{3})\)", r"\(8(\sqrt{6} + \sqrt{2} + 2)\)",
       r"\(8(2 + 2\sqrt{3} + \sqrt{2})\)", r"\(8(\sqrt{6} - \sqrt{2} + 2)\)"),
  ["B"],
  p(r"In triangle EOD",
    img(5, 5, (510, 119, 960, 440), "A circle of radius 16 with centre O seen from point D on the ground; the two tangent lines from D make an angle of 60 degrees (30 degrees each side of DO), the line DF to the point of tangency F makes 45 degrees with the ground; lengths 16, 16 root 3 and 8 root 6 are marked, with feet of perpendiculars C and C'"),
    r"\(ED = \frac{16}{\tan 30^\circ} = 16\sqrt{3}\)",
    r"\(DF = 16\sqrt{3}\)",
    r"Now in \(\triangle DFC'\)",
    r"\(C'F = 16\sqrt{3}\sin 45^\circ = 16\sqrt{3} \cdot \frac{1}{\sqrt{2}} = 8\sqrt{6}\)",
    r"\(CB = 8\sqrt{6}\)",
    r"In \(\Delta^{le}\) OBF",
    r"\(OB = 16\cos 45^\circ = \frac{16}{\sqrt{2}} = 8\sqrt{2}\)",
    r"Height of top most point \(= 8\sqrt{6} + 8\sqrt{2} + 16 = 8(\sqrt{6} + \sqrt{2} + 2)\)"))

at(5)

q(6, "Determinants",
  p(r"The values of a and b, for which the system of equations",
    r"\(2x + 3y + 6z = 8\)",
    r"\(x + 2y + az = 5\)",
    r"\(3x + 5y + 9z = b\)",
    r"has no solution, are:"),
  opts(r"\(a = 3,\ b = 13\)", r"\(a = 3,\ b \ne 13\)", r"\(a \ne 3,\ b = 3\)", r"\(a \ne 3,\ b \ne 13\)"),
  ["B"],
  p(r"\(\Delta = 0\) and any one of \(\Delta_1, \Delta_2\) and \(\Delta_3\) should not be equal to zero",
    r"\(\Delta = \begin{vmatrix} 2 & 3 & 6 \\ 1 & 2 & a \\ 3 & 5 & 9 \end{vmatrix} = 0\)",
    r"\(\Delta = 2[18 - 5a] - 3[9 - 3a] + 6[5 - 6]\)",
    r"\(\Delta = 3 - a = 0\)",
    r"\(a = 3\)",
    r"\(\Delta_1 = \begin{vmatrix} 8 & 3 & 6 \\ 5 & 2 & 3 \\ b & 5 & 9 \end{vmatrix} = 8[18 - 15] - 3[45 - 3b] + 6[25 - 2b] = 3(13 - b)\)",
    r"\(\Delta_2 = \begin{vmatrix} 2 & 8 & 6 \\ 1 & 5 & 3 \\ 3 & b & 9 \end{vmatrix} = 3\begin{vmatrix} 2 & 8 & 2 \\ 1 & 5 & 1 \\ 3 & b & 3 \end{vmatrix} = 0\)",
    r"\(\Delta_3 = \begin{vmatrix} 2 & 3 & 8 \\ 1 & 2 & 5 \\ 3 & 5 & b \end{vmatrix} = 2[2b - 25] - 3[b - 15] + 8[5 - 6] = b - 13\)",
    r"If \(b = 13\), then \(\Delta_1, \Delta_2\), and \(\Delta_3\) all will be zero.",
    r"\(\therefore b \ne 13\)"))

at(6)

q(7, "Continuity and Differentiability",
  p(r"Let \(f : R \to R\) be defined as",
    r"\(f(x) = \begin{cases} \dfrac{\lambda|x^2 - 5x + 6|}{\mu(5x - x^2 - 6)} & , \ x \lt 2 \\ e^{\frac{\tan(x - 2)}{x - [x]}} & , \ x \gt 2 \\ \mu & , \ x = 2 \end{cases}\)",
    r"where [x] is the greatest integer less than or equal to x. If f is continuous at \(x = 2\), then \(\lambda + \mu\) is equal to :"),
  opts(r"\(e(e - 2)\)", r"\(2e - 1\)", "1", r"\(e(-e + 1)\)"),
  ["D"],
  p(r"RHL \(= \lim_{x \to 2^+} e^{\frac{\tan(x - 2)}{x - [x]}} = \lim_{x \to 2^+} e^{\frac{\tan(x - 2)}{(x - 2)}} = e\)",
    r"LHL \(= \lim_{x \to 2^-} \frac{\lambda}{\mu}\frac{|x^2 - 5x + 6|}{5x - 6 - x^2}\)",
    r"For \(x \lt 2,\ |x^2 - 5x + 6| = x^2 - 5x + 6\)",
    r"\(\therefore\) LHL \(= \lim_{x \to 2^-} \frac{\lambda}{\mu}\frac{|x^2 - 5x + 6|}{(5x - 6 - x^2)} = \frac{-\lambda}{\mu}\)",
    r"Also, \(f(2) = \mu\)",
    r"For \(f(x)\) to be continuous at \(x = 2\),",
    r"RHL = LHL = \(f(2)\)",
    r"\(\therefore e = \frac{-\lambda}{\mu} = \mu\)",
    r"\(\Rightarrow \mu = e\) and \(\lambda = -e^2\)",
    r"\(\therefore \lambda + \mu = e - e^2\)"))

at(7)

q(8, "Conic Sections",
  p(r"Let a parabola P be such that its vertex and focus lie on the positive x-axis at a distance 2 and 4 units from the origin, respectively. If tangents are drawn from O(0,0) to the parabola P which meet P at S and R, then the area (in sq. units) of \(\Delta SOR\) is equal to:"),
  opts(r"\(8\sqrt{2}\)", "32", "16", r"\(16\sqrt{2}\)"),
  ["C"],
  p(img(8, 7, (180, 840, 590, 1068), "Parabola opening to the right with vertex (2, 0) and focus Q(4, 0) on the x-axis; tangents from the origin O touch it at S above and R below the axis, SR is the vertical chord through Q, the angle at O is marked pi/2, and the line x = 0 is the y-axis"),
    "Equation of parabola",
    r"\((y - 0)^2 = 4(2)(x - 2)\)",
    r"origin lies on the directrix \(x = 0\)",
    r"so \(\Delta SOR\) is a right angle triangle.",
    "Equation of chord of contact SR is",
    r"\(T = 0\)",
    r"\(x = 4\)",
    "It is latus rectum of parabola",
    r"so area of SOR \(= \frac{1}{2} \times 4 \times 8 = 16\) square units"))

at(8)

q(9, "Trigonometric Functions",
  p(r"The sum of all values of x in \([0, 2\pi]\), for which \(\sin x + \sin 2x + \sin 3x + \sin 4x = 0\), is equal to :"),
  opts(r"\(12\pi\)", r"\(8\pi\)", r"\(11\pi\)", r"\(9\pi\)"),
  ["D"],
  p(r"\((\sin x + \sin 4x) + (\sin 2x + \sin 3x) = 0\)",
    r"\(\Rightarrow 2\sin\frac{5x}{2}\cos\frac{3x}{2} + 2\sin\frac{5x}{2}\cos\frac{x}{2} = 0\)",
    r"\(\Rightarrow 2\sin\frac{5x}{2}\left(\cos\frac{3x}{2} + \cos\frac{x}{2}\right) = 0\)",
    r"\(\Rightarrow 4\sin\frac{5x}{2}\cos x\cos\frac{x}{2} = 0\)",
    r"\(\Rightarrow \sin\frac{5x}{2} = 0\) or \(\cos x = 0\) or \(\cos\frac{x}{2} = 0\)",
    r"\(\Rightarrow \frac{5x}{2} = 0, \pi, 2\pi, 3\pi, 4\pi, 5\pi\) or \(x = \frac{\pi}{2}, \frac{3\pi}{2}\) or \(\frac{x}{2} = \frac{\pi}{2}\)",
    r"\(\Rightarrow x = 0, \frac{2\pi}{5}, \frac{4\pi}{5}, \frac{6\pi}{5}, \frac{8\pi}{5}, \frac{10\pi}{5}\) or \(x = \frac{\pi}{2}, \frac{3\pi}{2}\) or \(x = \pi\)",
    r"\(\Rightarrow x = 0, \frac{2\pi}{5}, \frac{4\pi}{5}, \frac{6\pi}{5}, \frac{8\pi}{5}, 2\pi, \frac{\pi}{2}, \frac{3\pi}{2}, \pi\)",
    r"Hence sum of all solutions \(= 9\pi\)"))

q(10, "Integrals",
  p(r"The value of the definite integral \(\int_{\pi/24}^{5\pi/24} \frac{dx}{1 + \sqrt[3]{\tan 2x}}\) is :"),
  opts(r"\(\frac{\pi}{12}\)", r"\(\frac{\pi}{6}\)", r"\(\frac{\pi}{3}\)", r"\(\frac{\pi}{18}\)"),
  ["A"],
  p(r"\(\int_a^b f(x)dx = \int_a^b f(a + b - x)dx\)",
    r"\(I = \int_{\pi/24}^{5\pi/24} \frac{dx}{1 + \sqrt[3]{\tan 2x}}\) ......(1)",
    "By property",
    r"\(I = \int_{\pi/24}^{5\pi/24} \frac{dx}{1 + \sqrt[3]{\cot 2x}}\)",
    r"\(I = \int_{\pi/24}^{5\pi/24} \frac{\sqrt[3]{\tan 2x}\,dx}{1 + \sqrt[3]{\tan 2x}}\) ......(2)",
    "By adding (1) & (2)",
    r"\(2I = \int_{\pi/24}^{5\pi/24} \frac{(1 + \sqrt[3]{\tan 2x})\,dx}{1 + \sqrt[3]{\tan 2x}}\)",
    r"\(2I = \int_{\pi/24}^{5\pi/24} dx = \frac{\pi}{6}\)",
    r"\(\therefore I = \frac{\pi}{12}\)"))

at(9)

q(11, "Vector Algebra",
  p(r"Let the vectors \((2 + a + b)\hat{i} + (a + 2b + c)\hat{j} - (b + c)\hat{k}\), \((1 + b)\hat{i} + 2b\hat{j} - b\hat{k}\) and \((2 + b)\hat{i} + 2b\hat{j} + (1 - b)\hat{k}\), \(a, b, c \in R\) be co-planar, Then which of the following is true ?"),
  opts(r"\(3c = a + b\)", r"\(2b = a + c\)", r"\(a = b + 2c\)", r"\(2a = b + c\)"),
  ["B"],
  p("Three vectors are coplanar",
    r"\(\Rightarrow \begin{vmatrix} 2 + a + b & a + 2b + c & -(b + c) \\ 1 + b & 2b & -b \\ 2 + b & 2b & 1 - b \end{vmatrix} = 0\)",
    r"Apply \(C_2 \to C_2 + C_3\)",
    r"\(\Rightarrow \begin{vmatrix} 2 + a + b & a + b & -(b + c) \\ 1 + b & b & -b \\ 2 + b & 1 + b & 1 - b \end{vmatrix} = 0\)",
    r"Apply \(C_1 \to C_1 - C_2\)",
    r"\(\Rightarrow \begin{vmatrix} 2 & a + b & -(b + c) \\ 1 & b & -b \\ 1 & 1 + b & 1 - b \end{vmatrix} = 0\)",
    r"\(\Rightarrow 2[b - b^2 + b + b^2] - (a + b)(1 - b + b) - (b + c)(1 + b - b) = 0\)",
    r"\(\Rightarrow 2b = a + c\) Ans."))

at(10)

q(12, "Relations and Functions",
  p(r"Let \(g : N \to N\) defined as",
    r"\(g(3n + 1) = 3n + 2,\)",
    r"\(g(3n + 2) = 3n + 3,\)",
    r"\(g(3n + 3) = 3n + 1\), for all \(n \ge 0\).",
    "Then which of the following statements is ture ?"),
  opts(r"\(gogog = g\)",
       r"There exists a function \(f : N \to N\) such that \(gof = f\)",
       r"There exists a one-one function \(f : N \to N\) such that \(fog = f\)",
       r"There exists an onto function \(f : N \to N\) such that \(fog = f\)"),
  ["D"],
  p(r"\(g(3n + 1) = 3n + 2\)",
    r"\(g(3n + 2) = 3n + 3\)",
    r"\(g(3n + 3) = 3n + 1,\ n \ge 0\)",
    r"For \(x = 3n + 1\)",
    r"(1) \(gogog(3n + 1) = gog(3n + 2) = g(3n + 3) = 3n + 1\)",
    "Similarly",
    r"\(gogog(3n + 2) = 3n + 2\)",
    r"\(gogog(3n + 3) = 3n + 3\)",
    r"So \(gogog(x) = x\) \(\forall\ x \in N\)",
    r"(2) As \(f : N \to N,\ f = 3n + 1\)",
    r"\(= 3n + 2\)",
    r"\(= 3n + 3\)",
    r"So, \(g(3n + 1) = 3n + 2,\ g(3n + 2) = 3n + 3,\ g(3n + 3) = 3n + 1\)",
    r"So \(g(f(x)) \ne f(x)\)",
    r"(3) If \(f : N \to N\) and f is a one-one function such that \(f(g(x)) = f(x)\) then \(g(x) = x\)",
    r"but \(g(x) \ne x\)",
    r"(4) If \(f : N \to N\) and f is an onto function such that \(f(g(x)) = f(x)\) then",
    "One of its possibilities is by taking f(x) as onto function",
    r"\(f(x) = \begin{cases} a & x = 3n + 1 \\ a & x = 3n + 2,\ \ a \in N \\ a & x = 3n + 3 \end{cases}\)",
    r"\(\Rightarrow f(g(x)) = f(x)\ \ \forall\ x \in N\)"))

at(11)

q(13, "Conic Sections",
  p(r"Let ellipse \(E : \frac{x^2}{a^2} + \frac{y^2}{b^2} = 1,\ a^2 \gt b^2\) passes through \(\left(\sqrt{\frac{3}{2}}, 1\right)\) and the has eccentricity \(\frac{1}{\sqrt{3}}\). If a circle, centered at focus \(F(\alpha, 0),\ \alpha \gt 0\) of E and radius \(\frac{2}{\sqrt{3}}\), intersects E at two points P and Q, then \(PQ^2\) is equal to :"),
  opts("3", r"\(\frac{16}{3}\)", r"\(\frac{8}{3}\)", r"\(\frac{4}{3}\)"),
  ["B"],
  p(r"Let equation of ellipse is \(\frac{x^2}{a^2} + \frac{y^2}{b^2} = 1\ (a \gt b)\)",
    r"it passes through \(\left(\sqrt{\frac{3}{2}}, 1\right) \Rightarrow \frac{3}{2a^2} + \frac{1}{b^2} = 1\) ....(1)",
    r"Given \(e = \frac{1}{\sqrt{3}} \Rightarrow b^2 = a^2(1 - e^2) = \frac{2}{3}a^2\) .......(2)",
    r"Solve (1) & (2) we get \(a^2 = 3,\ b^2 = 2\)",
    r"\(\therefore\) Ellipse is \(\frac{x^2}{3} + \frac{y^2}{2} = 1\) ....... (3)",
    r"Focus \((\pm ae, 0) \equiv \left(\pm\sqrt{3}\cdot\frac{1}{\sqrt{3}}, 0\right) \equiv (\pm 1, 0)\)",
    r"Hence circle is \((x - 1)^2 + y^2 = \left(\frac{2}{\sqrt{3}}\right)^2 = \frac{4}{3}\) .......(4)",
    "Solve (3) & (4)",
    r"\(2x^2 + 3\left(\frac{4}{3} - (x - 1)^2\right) = 6\)",
    r"\(2x^2 + 4 - 3(x^2 + 1 - 2x) = 6\)",
    r"\(-x^2 + 6x - 5 = 0\)",
    r"\(x = 1, 5\)",
    r"When \(x = 1 \Rightarrow \frac{1}{3} + \frac{y^2}{2} = 1 \Rightarrow y^2 = \frac{4}{3} \Rightarrow y = \pm\frac{2}{\sqrt{3}}\)",
    r"Hence \(P\left(1, \frac{2}{\sqrt{3}}\right),\ Q\left(1, -\frac{2}{\sqrt{3}}\right) \Rightarrow PQ^2 = \frac{16}{3}\)",
    r"When \(x = 5 \Rightarrow \frac{y^2}{2} = 1 - \frac{25}{3} = -\frac{22}{3} \Rightarrow\) not possible",
    r"\(PQ^2 = \frac{16}{3}\)"))

at(12)

q(14, "Continuity and Differentiability",
  p(r"Let \(f : [0, \infty) \to [0, \infty)\) be defined as",
    r"\(f(x) = \int_0^x [y]\,dy\)",
    r"where [x] is the greatest integer less than or equal to x. which of the following is true ?"),
  opts(r"f is continuous at every point in \([0, \infty)\) and differentiable except at the integer points",
       r"f is differentiable at every point in \([0, \infty)\).",
       r"f is continuous everywhere except at the integer points in \([0, \infty)\)",
       r"f is both continuous and differentiable except at the integer points in \([0, \infty)\)."),
  ["A"],
  p(r"\(f(x) = \int_0^x [y]\,dy\)",
    r"Let \(n \le x \lt n + 1,\ n \in I\)",
    r"\(= \int_0^1 (0)\,dy + \int_1^2 (1)\,dy + \int_2^3 (2)\,dy + \ldots + \int_{n-1}^n (n - 1)\,dy + \int_n^x (n)\,dy\)",
    r"\(= 0 + 1 + 2 + 3 + \ldots + (n - 1) + n(x - n)\)",
    r"\(= \frac{n(n - 1)}{2} - n^2 + nx\)",
    r"\(\Rightarrow f(x) = \frac{-n - n^2}{2} + nx = nx - \frac{n(n + 1)}{2} \Rightarrow f(x) = n\left(x - \frac{n + 1}{2}\right)\)",
    r"\(\Rightarrow f(x) = \begin{cases} x\left(\dfrac{x - 1}{2}\right) & ;\ x = n\ \text{(Integer)} \\ [x]\left(\dfrac{2x - [x] - 1}{2}\right) & ;\ x \notin \text{Integer} \end{cases}\)",
    r"Since \(\lim_{x \to n} f(x) = \frac{n(n - 1)}{2} = f(n)\)",
    "Hence f(x) is continuous at all integers.",
    r"But \(f'(x) = [x]\) is discontinuous at integers.",
    r"So, f(x) is non derivable at \(x \in\) integers."))

at(13)

q(15, "Application of Derivatives",
  p(r"Let \(f(x) = 3\sin^4 x + 10\sin^3 x + 6\sin^2 x - 3,\ x \in \left[-\frac{\pi}{6}, \frac{\pi}{2}\right]\). Then, f is :"),
  opts(r"increasing in \(\left(-\frac{\pi}{6}, \frac{\pi}{2}\right)\)", r"decreasing in \(\left(-\frac{\pi}{6}, 0\right)\)",
       r"increasing in \(\left(-\frac{\pi}{6}, 0\right)\)", r"decreasing in \(\left(0, \frac{\pi}{6}\right)\)"),
  ["B"],
  p(r"\(f(x) = 3\sin^4 x + 10\sin^3 x + 6\sin^2 x - 3\)",
    r"\(f'(x) = 12\sin^3 x\cos x + 30\sin^2 x\cos x + 12\sin x\cos x\)",
    r"\(f'(x) = 0\)",
    r"\(\Rightarrow 6\sin x\cos x(2\sin^2 x + 5\sin x + 2) = 0\)",
    r"\(\sin 2x = 0\) or \(2\sin^2 x + 5\sin x + 2 = 0\)",
    r"\(x = 0\) \(\qquad (2\sin x + 1)(\sin x + 2) = 0\) [\(\sin x + 2 = 0\) is not possible]",
    r"\(\sin x = \frac{-1}{2}\)",
    r"\(x = \frac{-\pi}{6}\) \(\qquad x \in \left(\frac{-\pi}{6}, \frac{\pi}{2}\right)\)",
    r"Sign of \(f'(x)\): \(+\) before \(-\frac{\pi}{6}\), \(-\) between \(-\frac{\pi}{6}\) and \(0\), \(+\) after \(0\)",
    r"Decreasing in \(x \in \left(\frac{-\pi}{6}, 0\right)\)"))

q(16, "Complex Numbers and Quadratic Equations",
  p(r"The number of real roots of the equation \(e^{6x} - e^{4x} - 2e^{3x} - 12e^{2x} + e^x + 1 = 0\) is"),
  opts("2", "1", "6", "4"),
  ["A"],
  p(r"\(e^{6x} - e^{4x} - 2e^{3x} - 12e^{2x} + e^x + 1 = 0\)",
    r"\(\Rightarrow (e^{3x} - 1)^2 - e^x(e^{3x} - 1) - 12e^{2x} = 0\)",
    r"\(\Rightarrow m^2 - mn - 12n^2 = 0\) where \(m = e^{3x} - 1,\ n = e^x\)",
    r"\(\Rightarrow (m - 4n)(m + 3n) = 0\)",
    r"\(\Rightarrow m = 4n\) or \(m + 3n = 0\)",
    r"\(\Rightarrow e^{3x} - 1 = 4e^x\) or \((e^{3x} - 1) \cdot e^x = 0\)",
    r"Case-I \(e^{3x} - 1 = 4e^x\)",
    img(16, 14, (170, 240, 560, 495), "Graphs of y = e^(3x) - 1 and y = 4e^x on x and y axes; the steeper curve y = e^(3x) - 1 passes through the origin and crosses y = 4e^x once, to the right of the y-axis; the points (0, 4) and (0, 0) are marked"),
    "One solution",
    r"Case-II \((e^{3x} - 1)e^x = 0\)",
    r"\(\Rightarrow e^{3x} = 1\)",
    r"\(\Rightarrow x = 0\) (one solution)",
    r"\(\therefore\) Total 2 roots"))

at(14)

q(17, "Differential Equations",
  p(r"Let \(y = y(x)\) be the solution of the differential equation \(\frac{dy}{dx} = 1 + xe^{y - x},\ -\sqrt{2} \lt x \lt \sqrt{2},\ y(0) = 0\) then, the minimum value of \(y(x),\ x \in (-\sqrt{2}, \sqrt{2})\) is equal to"),
  opts(r"\((2 - \sqrt{3}) - \log_e 2\)", r"\((1 - \sqrt{3}) - \log_e(\sqrt{3} - 1)\)",
       r"\((1 + \sqrt{3}) - \log_e(\sqrt{3} - 1)\)", r"\((2 + \sqrt{3}) + \log_e 2\)"),
  ["B"],
  p(r"\(\frac{dy}{dx} = 1 + xe^{y - x}\) .........(1)",
    r"\(e^{-y}\frac{dy}{dx} = e^{-y} + xe^{-x}\)",
    r"Put \(e^{-y} = t \Rightarrow e^{-y}\frac{dy}{dx} = -\frac{dt}{dx}\)",
    r"\(-\frac{dt}{dx} = t + xe^{-x}\)",
    r"\(\frac{dt}{dx} + t = -xe^{-x}\) ........(2)",
    r"I.F. \(= e^{\int 1.dx} = e^x\)",
    "Solution of equation (2) is",
    r"\(te^x = \int(-xe^{-x}) \cdot e^x\,dx + c\)",
    r"\(te^x = -\frac{x^2}{2} + c\)",
    r"\(e^{x - y} = -\frac{x^2}{2} + c\) ..........(3)",
    r"\(\therefore y(0) = 0 \Rightarrow 1 = c \Rightarrow e^{x - y} = \left(\frac{2 - x^2}{2}\right)\)",
    r"\(x - y = \ell n\left(\frac{2 - x^2}{2}\right)\)",
    r"\(y = x - \ell n\left(\frac{2 - x^2}{2}\right)\)",
    r"Now, \(\frac{dy}{dx} = 1 + x\left(\frac{2}{2 - x^2}\right)\)",
    r"\(\Rightarrow \left(\frac{2 - x^2 + 2x}{2 - x^2}\right) = 0\)",
    r"\(\Rightarrow -\left(\frac{x^2 - 2x - 2}{2 - x^2}\right) = 0\)",
    r"\(x = 1 \pm \sqrt{3}\)",
    r"Sign of \(\frac{dy}{dx}\): \(-\) before \(1 - \sqrt{3}\), \(+\) between \(1 - \sqrt{3}\) and \(1 + \sqrt{3}\), \(-\) after \(1 + \sqrt{3}\)",
    r"\(\Rightarrow y_{min}\) at \(x = 1 - \sqrt{3}\ \Rightarrow y_{min} = (1 - \sqrt{3}) - \ell n(\sqrt{3} - 1)\)"))

at(15)

q(18, "Binomial Theorem",
  p(r"If b is very small as compared to the value of a, so that the cube and other higher powers of \(\frac{b}{a}\) can be neglected in the identity",
    r"\(\frac{1}{a - b} + \frac{1}{a - 2b} + \frac{1}{a - 3b} + \ldots\ldots + \frac{1}{a - nb} = \alpha n + \beta n^2 + \gamma n^3\)",
    r"then the value of \(\gamma\) is :"),
  opts(r"\(\frac{a + b}{3a^2}\)", r"\(\frac{a^2 + b}{3a^3}\)", r"\(\frac{b^2}{3a^3}\)", r"\(\frac{a + b^2}{3a^3}\)"),
  ["C"],
  p(r"\(\frac{1}{a - b} + \frac{1}{a - 2b} + \frac{1}{a - 3b} + \ldots\ldots + \frac{1}{a - nb}\)",
    r"\(= \frac{1}{a}\left[\left(1 - \frac{b}{a}\right)^{-1} + \left(1 - \frac{2b}{a}\right)^{-1} + \left(1 - \frac{3b}{a}\right)^{-1} + \ldots\ldots + \left(1 - \frac{nb}{a}\right)^{-1}\right]\)",
    r"\(= \frac{1}{a}\left[\left\{1 + \left(\frac{b}{a}\right) + \left(\frac{b}{a}\right)^2 + \ldots\ldots\right\} + \left\{1 + \left(\frac{2b}{a}\right) + \left(\frac{2b}{a}\right)^2 + \ldots\ldots\right\} + \ldots + \left\{1 + \left(\frac{nb}{a}\right) + \left(\frac{nb}{a}\right)^2 + \ldots\ldots\right\}\right]\)",
    r"\(= \frac{1}{a}\left[n + \frac{b}{a}(1 + 2 + \ldots\ldots + n) + \frac{b^2}{a^2}(1^2 + 2^2 + \ldots\ldots n^2)\right]\)",
    r"\(= \frac{1}{a}\left[n + \frac{n(n + 1)}{2}\frac{b}{a} + \frac{n(n + 1)(2n + 1)}{6}\frac{b^2}{a^2}\right]\)",
    r"\(= \frac{1}{a}\left[n + \frac{n^2}{2}\frac{b}{a} + \frac{n}{2}\frac{b}{a} + \frac{2n^3 + 3n^2 + n}{6}\left(\frac{b^2}{a^2}\right)\right]\)",
    r"\(= n\left(\frac{1}{a} + \frac{b}{2a^2} + \frac{b^2}{6a^3}\right) + \left(\frac{b}{2a^2} + \frac{b^2}{2a^3}\right)n^2 + \frac{b^2}{3a^3}n^3\)",
    r"by comparing this result to \(\alpha n + \beta n^2 + \gamma n^3\)",
    r"we get \(\gamma = \frac{b^2}{3a^3}\)"))

q(19, "Sets",
  p(r"The Boolean expression \((p \Rightarrow q) \wedge (q \Rightarrow \sim p)\) is equivalent to :"),
  opts(r"\(\sim p\)", r"\(p\)", r"\(\sim q\)", r"\(q\)"),
  ["A"],
  p(r"\(= (p \to q) \wedge (p \to \sim q)\)",
    r"\(= (\sim p \vee q) \wedge (\sim p \vee \sim q)\)",
    r"\(= \sim p \vee (q \wedge \sim q)\)",
    r"\(= \sim p \vee f\)",
    r"\(= \sim p\)"))

q(20, "Three Dimensional Geometry",
  p(r"Let the foot of perpendicular from a point \(P(1, 2, -1)\) to the straight line \(L : \frac{x}{1} = \frac{y}{0} = \frac{z}{-1}\) be N. Let a line be drawn from P parallel to the plane \(x + y + 2z = 0\) which meets L at point Q. If \(\alpha\) is the acute angle between the lines PN and PQ, then \(\cos\alpha\) is equal to ________"),
  opts(r"\(\frac{\sqrt{3}}{2}\)", r"\(\frac{1}{\sqrt{3}}\)", r"\(\frac{1}{2\sqrt{3}}\)", r"\(\frac{1}{\sqrt{5}}\)"),
  ["B"],
  p(r"Let foot of \(\perp\) from \(P(1, 2, -1)\) on line \(\frac{x}{1} = \frac{y}{0} = \frac{z}{-1}\) is \(N(\lambda, 0, -\lambda)\)",
    r"\(\Rightarrow 1(\lambda - 1) + 0(0 - 2) - 1(-\lambda + 1) = 0\)",
    r"\(\Rightarrow \lambda = 1\)",
    r"\(\Rightarrow N(1, 0, -1)\)",
    r"Now equation of line passes through \(P(1, 2, -1)\) is",
    r"\(\frac{x - 1}{a} = \frac{y - 2}{b} = \frac{z + 1}{c}\) ...... (1)",
    r"This line is parallel to plane \(x + y + 2z = 0\)",
    r"\(\Rightarrow a + b + 2c = 0\) ...... (2)",
    r"Any point on the line \(L : \frac{x}{1} = \frac{y}{0} = \frac{z}{-1}\) is \(Q(r, 0, -r)\) lies on line (1)",
    r"\(\Rightarrow \frac{r - 1}{a} = \frac{0 - 2}{b} = \frac{1 - r}{c}\)",
    r"\(\Rightarrow c = -a\)",
    r"By (2) we have \(b = a\)",
    r"Hence \(a : b : c = a : a : -a\)",
    r"So, line PQ is \(\frac{x - 1}{a} = \frac{y - 2}{a} = \frac{z + 1}{-a}\)",
    r"And directions line PN is \((0, 2, 0)\)",
    r"Acute angle between PQ and PN is '\(\alpha\)' then",
    r"\(\cos\alpha = \left|\frac{0 + 2a + 0}{\sqrt{3}a \cdot 2}\right| = \frac{1}{\sqrt{3}}\)"))

at(16)

q(21, "Sequences and Series",
  p(r"If the value \(\left(1 + \frac{2}{3} + \frac{6}{3^2} + \frac{10}{3^3} + \ldots\ldots \text{upto}\infty\right)^{\log_{(0.25)}\left(\frac{1}{3} + \frac{1}{3^2} + \frac{1}{3^3} + \ldots\ldots\ \text{upto}\ \infty\right)}\) is \(\ell\), then \(\ell^2\) is equal to ________"),
  [],
  {"value": 3, "tolerance": 0},
  p(r"\(\left(1 + \frac{2}{3} + \frac{6}{3^2} + \frac{10}{3^3} + \ldots\right)^{\log_{0.25}\left(\frac{\frac{1}{3}}{1 - \frac{1}{3}}\right)} = \ell\)",
    r"\(\left(1 + \frac{2}{3} + \frac{6}{3^2} + \frac{10}{3^3} + \ldots\right)^{\log_{\frac{1}{4}}\frac{1}{2}} = \ell\)",
    r"Let \(1 + \frac{2}{3} + \frac{6}{3^2} + \frac{10}{3^3} + \ldots = x\)",
    r"\((x - 1) = \frac{2}{3} + \frac{6}{3^2} + \frac{10}{3^3} + \ldots\) .... (1)",
    r"\(\frac{1}{3}(x - 1) = \frac{2}{3^2} + \frac{6}{3^3} + \ldots\) .... (2)",
    "From (1) - (2), we get",
    r"\(\frac{2}{3}(x - 1) = \frac{2}{3} + \frac{4}{3^2} + \frac{4}{3^3} + \ldots\)",
    r"\(\frac{2}{3}(x - 1) = \frac{2}{3} + \frac{4}{3^2}\left(\frac{1}{1 - \frac{1}{3}}\right)\)",
    r"\(\frac{2}{3}(x - 1) = \frac{2}{3} + \frac{4}{3^2}\cdot\frac{3}{2}\)",
    r"\(\frac{2}{3}(x - 1) = \frac{2}{3} + \frac{2}{3}\)",
    r"\(x - 1 = 2\) & \(x = 3\)",
    r"So, \(3^{\log_{\frac{1}{4}}\frac{1}{2}} = \ell\)",
    r"\(3^{\frac{1}{2}} = \ell\)",
    r"\(\ell^2 = 3\)"))

at(17)

q(22, "Permutations and Combinations",
  p(r"There are 5 students in class 10, 6 students in class 11 and 8 students in class 12. If the number of ways, in which 10 students can be selected from them so as to include at least 2 students from each class and at most 5 students from the total 11 students of class 10 and 11 is 100 k, then k is equal to ________"),
  [],
  {"value": 238, "tolerance": 0},
  p(r"Total students \(\quad (5)\ \text{Class } 10^{th},\ (6)\ \text{Class } 11^{th},\ (8)\ \text{Class } 12^{th}\)",
    r"\(2,\ 2,\ 6 \to {}^5C_2 \times {}^6C_2 \times {}^8C_6\)",
    r"\(2,\ 3,\ 5 \to {}^5C_2 \times {}^6C_3 \times {}^8C_5\)",
    r"\(3,\ 2,\ 5 \to {}^5C_3 \times {}^6C_2 \times {}^8C_5\)",
    r"Total number of ways \(= {}^5C_2 \times {}^8C_3({}^6C_3 + {}^6C_2) + {}^5C_2 \times {}^6C_2 \times {}^8C_6\)",
    r"\(= 23800\)"))

q(23, "Complex Numbers and Quadratic Equations",
  p(r"If \(\alpha, \beta\) are roots of the equation \(x^2 + 5\sqrt{2}x + 10 = 0\), \(\alpha \gt \beta\) and \(P_n = \alpha^n - \beta^n\) for each positive integer n, then the value of \(\left(\frac{P_{17}P_{20} + 5\sqrt{2}P_{17}P_{19}}{P_{18}P_{19} + 5\sqrt{2}P_{18}^2}\right)\) is equal to ______"),
  [],
  {"value": 1, "tolerance": 0},
  p(r"\(x^2 + 5\sqrt{2}x + 10 = 0\) ; \(\alpha \gt \beta\)",
    r"\(P_n = \alpha^n - \beta^n\)",
    r"\(P_{17} = \alpha^{17} - \beta^{17},\ P_{18} = \alpha^{18} - \beta^{18}\)",
    r"\(\alpha^2 + 10 = -5\sqrt{2}\alpha\) ... (1)",
    r"\(\beta^2 + 10 = -5\sqrt{2}\beta\) ... (2)",
    r"\(\Rightarrow \frac{P_{17}\left((\alpha^{20} - \beta^{20}) + 5\sqrt{2}(\alpha^{19} - \beta^{19})\right)}{P_{18}\left((\alpha^{19} - \beta^{19}) + 5\sqrt{2}(\alpha^{18} - \beta^{18})\right)} = \frac{P_{17}\left(\alpha^{18}(\alpha^2 + 5\sqrt{2}\alpha) - \beta^{18}(\beta^2 + 5\sqrt{2}\beta)\right)}{P_{18}\left(\alpha^{17}(\alpha^2 + 5\sqrt{2}\alpha) - \beta^{17}(\beta^2 + 5\sqrt{2}\beta)\right)}\)",
    r"using eq (1) & (2) \(= \frac{P_{17} \cdot P_{18}(-10)}{P_{18} \cdot P_{17}(-10)} = 1\)"))

at(18)

q(24, "Differential Equations",
  p(r"Let \(y = y(x)\) be solution of the following differential equation \(e^y\frac{dy}{dx} - 2e^y\sin x + \sin x\cos^2 x = 0,\ y\left(\frac{\pi}{2}\right) = 0\). If \(y(0) = \log_e(\alpha + \beta e^{-2})\), then \(4(\alpha + \beta)\) is equal to ______"),
  [],
  {"value": 4, "tolerance": 0},
  p(r"\(e^y\frac{dy}{dx} - 2e^y\sin x = -\sin x\cos^2 x\)",
    r"Put \(e^y = t\)",
    r"\(e^y\frac{dy}{dx} = \frac{dt}{dx}\)",
    r"\(\frac{dt}{dx} - 2t\sin x = -\sin x\cos^2 x\)",
    r"I.F. \(= e^{-\int 2\sin x\,dx} = e^{2\cos x}\)",
    r"\(e^y \cdot e^{2\cos x} = \int e^{2\cos x}(-\sin x\cos^2 x)\,dx\)",
    r"\(\cos x = z\)",
    r"\(= \int e^{2z}z^2\,dz\)",
    r"\(\frac{e^{2z}}{2}z^2 - \int e^{2z}z\,dz\)",
    r"\(= \frac{e^{2z}}{2}z^2 - \left[\frac{e^{2z}}{2}z - \frac{e^{2z}}{4}\right] + c\)",
    r"\(\Rightarrow e^y e^{2\cos x} = \frac{e^{2z}}{4}(2z^2 - 2z + 1) + c\)",
    r"\(\Rightarrow e^y e^{2\cos x} = \frac{e^{2\cos x}}{4}(2\cos^2 x - 2\cos x + 1) + c\)",
    r"\(\Rightarrow e^y = \frac{1}{4}(2\cos^2 x - 2\cos x + 1) + c\ (e^{-2\cos x})\)",
    r"At \(x = \frac{\pi}{2}\), \(y = 0\),",
    r"\(\Rightarrow 1 = \frac{1}{4} + c \Rightarrow c = \frac{3}{4}\)",
    r"\(\Rightarrow e^y = \frac{1}{4}(2\cos^2 x - 2\cos x + 1) + \frac{3}{4}e^{-2\cos x}\)",
    r"\(\Rightarrow y(0) = \ell n\left(\frac{1}{4} + \frac{3}{4}e^{-2}\right)\)",
    r"\(\Rightarrow y(0) = \ell n(\alpha + \beta e^{-2})\)",
    r"\(\Rightarrow \alpha = \frac{1}{4},\ \beta = \frac{3}{4}\)",
    r"\(\Rightarrow 4(\alpha + \beta) = 4\)"))

at(19)

q(25, "Vector Algebra",
  p(r"Let \(\vec{p} = 2\hat{i} + 3\hat{j} + \hat{k}\) and \(\vec{q} = \hat{i} + 2\hat{j} + \hat{k}\) be two vectors. If a vector \(\vec{r} = (\alpha\hat{i} + \beta\hat{j} + \gamma\hat{k})\) is perpendicular to each of the vectors \((\vec{p} + \vec{q})\) and \((\vec{p} - \vec{q})\), and \(|\vec{r}| = \sqrt{3}\), then \(|\alpha| + |\beta| + |\gamma|\) is equal to_______"),
  [],
  {"value": 3, "tolerance": 0},
  p(r"\((\vec{p} + \vec{q}) \times (\vec{p} - \vec{q}) = \begin{vmatrix} \hat{i} & \hat{j} & \hat{k} \\ 3 & 5 & 2 \\ 1 & 1 & 0 \end{vmatrix} = -2\hat{i} + 2\hat{j} - 2\hat{k}\)",
    r"\(\vec{r} = \pm\sqrt{3}\,\frac{(\vec{p} + \vec{q}) \times (\vec{p} - \vec{q})}{|(\vec{p} + \vec{q}) \times (\vec{p} - \vec{q})|}\)",
    r"\(= \pm\left(-\hat{i} + \hat{j} - \hat{k}\right)\)",
    r"so \(|\alpha| = 1,\ |\beta| = 1,\ |\gamma| = 1\)",
    r"\(|\alpha| + |\beta| + |\gamma| = 3\)"))

q(26, "Matrices",
  p(r"Let \(S = \{n \in N \mid \begin{pmatrix} 0 & i \\ 1 & 0 \end{pmatrix}^n \begin{pmatrix} a & b \\ c & d \end{pmatrix} = \begin{pmatrix} a & b \\ c & d \end{pmatrix}\ \forall\ a, b, c, d \in R\}\), where \(i = \sqrt{-1}\). then the numbers of 2-digit number in the set S is ________"),
  [],
  {"value": 11, "tolerance": 0},
  p(r"Let \(A = \begin{bmatrix} 0 & i \\ 1 & 0 \end{bmatrix}^n\) and \(B = \begin{bmatrix} a & b \\ c & d \end{bmatrix}\)",
    r"\(AB = IB\)",
    r"\((A - I)B = 0\)",
    r"\(A = I\)",
    r"\(\begin{bmatrix} 0 & i \\ 1 & 0 \end{bmatrix}^n = I\)",
    r"\(A^8 = \begin{bmatrix} 1 & 0 \\ 0 & 1 \end{bmatrix}\)",
    r"\(n\) = multiple of 8",
    r"Number of two digit numbers is \(S = 11\) \(\quad (16, 24, \ldots\ldots, 96)\)"))

at(20)

q(27, "Binomial Theorem",
  p(r"The ratio of the coefficient of the middle term in the expansion of \((1 + x)^{20}\) and the sum of the coefficients of two middle terms in expansion of \((1 + x)^{19}\) is ______________"),
  [],
  {"value": 1, "tolerance": 0},
  p(r"\(\frac{{}^{20}C_{10}}{{}^{19}C_9 + {}^{19}C_{10}} = \frac{{}^{20}C_{10}}{{}^{20}C_{10}} = 1\)"))

q(28, "Binomial Theorem",
  p(r"The term independent of 'x' in the expansion of \(\left(\frac{x + 1}{x^{2/3} - x^{1/3} + 1} - \frac{x - 1}{x - x^{1/2}}\right)^{10}\), where \(x \ne 0, 1\) is equal to ______"),
  [],
  {"value": 210, "tolerance": 0},
  p(r"\(\left((x^{1/3} + 1) - \left(\frac{\sqrt{x} + 1}{\sqrt{x}}\right)\right)^{10}\)",
    r"\((x^{1/3} - x^{-1/2})^{10}\)",
    r"\(T_{r+1} = {}^{10}C_r\,(x^{1/3})^{10 - r}(-x^{-1/2})^r\)",
    r"\(\frac{10 - r}{3} - \frac{r}{2} = 0 \Rightarrow 20 - 2r - 3r = 0\)",
    r"\(\Rightarrow r = 4\)",
    r"\(T_5 = {}^{10}C_4 = \frac{10 \times 9 \times 8 \times 7}{4 \times 3 \times 2 \times 1} = 210\)"))

q(29, "Determinants",
  p(r"Let \(M = \{A = \begin{pmatrix} a & b \\ c & d \end{pmatrix} : a, b, c, d \in \{\pm 3, \pm 2, \pm 1, 0\}\}\). Define \(f : M \to Z\), as \(f(A) = \det(A)\), for all \(A \in M\), where Z is set of all integers. Then the number of \(A \in M\) such that \(f(A) = 15\) is equal to ________"),
  [],
  {"value": 16, "tolerance": 0},
  p(r"\(|A| = (ad - bc) = 15\)",
    r"where \(a, b, c, d \in \{\pm 1, \pm 2, \pm 3\}\)",
    r"Case - I \(\quad ad = 9\) & \(bc = -6\)",
    r"\(ad \equiv (3, 3)\) or \((-3, -3)\) \(\quad bc \equiv (2, -3),\ (-2, 3),\ (-3, 2),\ (3, -2)\)",
    r"Total \(= 2 \times 4 = 8\) matrix",
    r"Case - II \(\quad ad = 6\) and \(bc = -9\)",
    r"Similarly, Total \(= 4 \times 2 = 8\) matrix",
    r"Total such matrix \(= 8 + 8 = 16\) matrix"))

at(21)

q(30, "Statistics",
  "<p>Consider the following frequency distribution</p>"
  "<table><tr><td>Class :</td><td>10-20</td><td>20-30</td><td>30-40</td><td>40-50</td><td>50-60</td></tr>"
  r"<tr><td>Frequency</td><td>\(\alpha\)</td><td>110</td><td>54</td><td>30</td><td>\(\beta\)</td></tr></table>"
  + p(r"If the sum of all frequencies is 584 and median is 45, then \(|\alpha - \beta|\) is equal to ________"),
  [],
  {"value": 164, "tolerance": 0},
  "<table><tr><th>Class</th><th>Frequency</th><th>C.F</th></tr>"
  r"<tr><td>10-20</td><td>\(\alpha\)</td><td>\(\alpha\)</td></tr>"
  r"<tr><td>20-30</td><td>110</td><td>\(\alpha + 110\)</td></tr>"
  r"<tr><td>30-40</td><td>54</td><td>\(\alpha + 164\)</td></tr>"
  r"<tr><td>40-50</td><td>30</td><td>\(\alpha + 194\)</td></tr>"
  r"<tr><td>50-60</td><td>\(\beta\)</td><td>\(\alpha + \beta + 194 = 584\)</td></tr></table>"
  + p(r"\(N = \sum f = 584\)",
      r"\(\alpha + \beta = 390\)",
      r"Median \((m) = \ell + \left[\frac{\frac{N}{2} - c}{f}\right] \times h\)",
      r"\(\frac{N}{2} = \frac{584}{2} = 292\)",
      r"\(m = 45 = 40 + \left[\frac{292 - (\alpha + 164)}{30}\right] \times 10\)",
      r"\(45 = 40 + \left(\frac{128 - \alpha}{3}\right)\)",
      r"\(5 = \frac{128 - \alpha}{3}\)",
      r"\(15 = 128 - \alpha\)",
      r"\(\alpha = 113\)",
      r"\(\beta = 277\)",
      r"\(|\alpha - \beta| = |113 - 277| = 164\)"))

paper.save()
