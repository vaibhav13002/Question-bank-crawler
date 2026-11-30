"""JEE Advanced 2022 Paper 2, Maths (Q1 - Q18 as printed), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2022-p2-mat")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(1, "Trigonometric Functions",
  p(r"Let \(\alpha\) and \(\beta\) be real numbers such that \(-\frac{\pi}{4} \lt \beta \lt 0 \lt \alpha \lt \frac{\pi}{4}\). If \(\sin(\alpha+\beta) = \frac{1}{3}\) and \(\cos(\alpha-\beta) = \frac{2}{3}\), then the greatest integer less than or equal to \(\left(\frac{\sin\alpha}{\cos\beta} + \frac{\cos\beta}{\sin\alpha} + \frac{\cos\alpha}{\sin\beta} + \frac{\sin\beta}{\cos\alpha}\right)^2\) is _____."),
  [], {"value": 1, "tolerance": 0},
  p(r"\(\left(\frac{\sin\alpha}{\cos\beta} + \frac{\cos\beta}{\sin\alpha} + \frac{\cos\alpha}{\sin\beta} + \frac{\sin\beta}{\cos\alpha}\right)^2 = \left(\frac{\cos\beta}{\sin\alpha} + \frac{\cos\alpha}{\sin\beta} + \frac{\sin\alpha}{\cos\beta} + \frac{\sin\beta}{\cos\alpha}\right)^2\)",
    r"\(= \left(\frac{\cos\alpha\cos\beta + \sin\alpha\sin\beta}{\sin\beta\cos\beta} + \frac{\cos\alpha\cos\beta + \sin\alpha\sin\beta}{\sin\alpha\cos\alpha}\right)^2 = \left(\frac{2\cos(\alpha-\beta)}{\sin 2\beta} + \frac{2\cos(\alpha-\beta)}{\sin 2\alpha}\right)^2\)",
    r"\(= \frac{16}{9}\left(\frac{1}{\sin 2\beta} + \frac{1}{\sin 2\alpha}\right)^2 \quad \ldots\text{(i)}\)",
    r"\(= \frac{16}{9}\left(4\,\frac{\sin(\alpha+\beta)\cdot\cos(\alpha-\beta)}{2\sin 2\alpha\cdot\sin 2\beta}\right)^2\)",
    r"\(= \frac{16}{9}\left(\frac{8}{9}\,\frac{1}{\cos(2(\alpha-\beta)) - \cos(2(\alpha+\beta))}\right)^2\)",
    r"\(= \frac{16}{9}\left(\frac{8}{9}\,\frac{1}{(2\cos^2(\alpha-\beta)-1) - (1-2\sin^2(\alpha+\beta))}\right)^2\)",
    r"\(= \frac{16}{9}(1)\)",
    r"So, \(\left[\frac{16}{9}\right] = 1\)"))

at(3)

q(2, "Differential Equations",
  p(r"If \(y(x)\) is the solution of the differential equation \(x\,dy - (y^2 - 4y)\,dx = 0\) for \(x \gt 0\), \(y(1) = 2\), and the slope of the curve \(y = y(x)\) is never zero, then the value of \(10y(\sqrt{2})\) is _____."),
  [], {"value": 8, "tolerance": 0},
  p(r"\(x\,dy - (y^2 - 4y)\,dx = 0\)",
    r"\(\Rightarrow \int \frac{dy}{y^2 - 4y} = \int \frac{1}{x}dx \Rightarrow \frac{1}{4}\int \frac{y - (y-4)}{y(y-4)}dy = \int \frac{1}{x}dx\)",
    r"\(\Rightarrow \frac{1}{4}\int\left(\frac{1}{y-4} - \frac{1}{y}\right)dy = \int \frac{1}{x}dx \Rightarrow \frac{1}{4}\left\{\ln\left|\frac{y-4}{y}\right|\right\} = \ln x + \frac{1}{4}\ln C\)",
    r"\(\ln\left|\frac{y-4}{y}\right| = \ln Cx^4 \Rightarrow \frac{y-4}{y} = \lambda x^4\)",
    r"\(y(1) = 2 \Rightarrow -1 = \lambda\). So \(\frac{y-4}{y} = -x^4\)",
    r"Since we have to find \(10y(\sqrt{2})\), put \(x = \sqrt{2}\):",
    r"we get \(\frac{y-4}{y} = -4\), \(y - 4 = -4y\)",
    r"\(5y = 4\)",
    r"So \(10y(\sqrt{2}) = 10 \times \frac{4}{5} = 8\)"))

q(3, "Integrals",
  p(r"The greatest integer less than or equal to \(\int_1^2 \log_2(x^3 + 1)\,dx + \int_1^{\log_2 9} (2^x - 1)^{\frac{1}{3}}\,dx\) is _____."),
  [], {"value": 5, "tolerance": 0},
  p(r"\(y = \int_1^2 \log_2(x^3+1)\,dx + \int_1^{2\log_2 3} (2^x - 1)^{\frac{1}{3}}\,dx\)",
    r"\(= 4\log_2 3 - 1\)",
    r"we know \(\int_a^b f(x)\,dx + \int_{f(a)}^{f(b)} \left(f^{-1}(x)\right)dx = b\,f(b) - a\,f(a)\)",
    r"so, \([y] = 5\)"))

q(4, "Complex Numbers and Quadratic Equations",
  p(r"The product of all positive real values of \(x\) satisfying the equation \(x^{\left(16(\log_5 x)^3 - 68\log_5 x\right)} = 5^{-16}\) is _____."),
  [], {"value": 1, "tolerance": 0},
  p(r"\(\log_5 x\left(16(\log_5 x)^3 - 68\log_5 x\right) = -16\)",
    r"Let \(\log_5 x = t\)",
    r"\(16t^4 - 68t^2 + 16 = 0\)",
    r"\((2t)^4 - 17(2t)^2 + 16 = 0\)",
    r"\(((2t)^2 - 16)((2t)^2 - 1) = 0\)",
    r"\(2t = \pm 4,\ 2t = \pm 1\)",
    r"\(t = \pm 2,\ t = \pm\frac{1}{2}\)",
    r"\(\log_5 x = \pm 2,\ \log_5 x = \pm\frac{1}{2}\)",
    r"\(x = 5^{\pm 2},\ x = 5^{\pm\frac{1}{2}}\)",
    "Product = 1"))

at(4)

q(5, "Limits and Derivatives",
  p(r"If \(\beta = \lim_{x\to 0} \frac{e^{x^3} - (1-x^3)^{\frac{1}{3}} + \left((1-x^2)^{\frac{1}{2}} - 1\right)\sin x}{x\sin^2 x}\), then the value of \(6\beta\) is _____."),
  [], {"value": 5, "tolerance": 0},
  p(r"\(\beta = \lim_{x\to 0} \frac{e^{x^3} - (1-x^3)^{\frac{1}{3}} + \left((1-x^2)^{\frac{1}{2}} - 1\right)\sin x}{x\sin^2 x}\)",
    r"\(\lim_{x\to 0} \frac{1 + x^3 + \ldots - \left(1 - \frac{1}{3}x^3\right) + \left(-\frac{1}{2}x^2 + \ldots\right)\sin x}{x^3}\)",
    r"\(1 + \frac{1}{3} - \frac{1}{2} \Rightarrow \frac{6+2-3}{6} = \frac{5}{6}\)",
    r"\(6\beta = 5\)"))

q(6, "Matrices",
  p(r"Let \(\beta\) be a real number. Consider the matrix \(A = \begin{pmatrix} \beta & 0 & 1 \\ 2 & 1 & -2 \\ 3 & 1 & -2 \end{pmatrix}\). If \(A^7 - (\beta-1)A^6 - \beta A^5\) is a singular matrix, then the value of \(9\beta\) is _____."),
  [], {"value": 3, "tolerance": 0},
  p(r"\(A^7 - (\beta-1)A^6 - \beta A^5\) is a singular matrix, so",
    r"\(|A^7 - (\beta-1)A^6 - \beta A^5| = 0\)",
    r"\(|A|^5\,|A^2 - (\beta-1)A - \beta I| = 0\)",
    r"\(|A|^5\,|A^2 - \beta A + A - \beta I| = 0\)",
    r"\(|A|^5\,|(A+I)(A-\beta I)| = 0\)",
    r"here \(|A| = -1\)",
    r"\(|A+I| = \begin{vmatrix} \beta+1 & 0 & 1 \\ 2 & 2 & -2 \\ 3 & 1 & -1 \end{vmatrix} = 0 + 1(2-6) = -4\)",
    r"so \(|A-\beta I| = \begin{vmatrix} 0 & 0 & 1 \\ 2 & 1-\beta & -2 \\ 3 & 1 & -2-\beta \end{vmatrix}\)",
    r"\(\Rightarrow 2 - 3 + 3\beta = 0\)",
    r"\(\Rightarrow 3\beta = 1\)",
    r"so \(9\beta = 3\)"))

at(5)

q(7, "Conic Sections",
  p(r"Consider the hyperbola \(\frac{x^2}{100} - \frac{y^2}{64} = 1\) with foci at \(S\) and \(S_1\), where \(S\) lies on the positive \(x\)-axis. Let \(P\) be a point on the hyperbola, in the first quadrant. Let \(\angle SPS_1 = \alpha\), with \(\alpha \lt \frac{\pi}{2}\). The straight line passing through the point \(S\) and having the same slope as that of the tangent at \(P\) to the hyperbola, intersects the straight line \(S_1P\) at \(P_1\). Let \(\delta\) be the distance of \(P\) from the straight line \(SP_1\), and \(\beta = S_1P\). Then the greatest integer less than or equal to \(\frac{\beta\delta}{9}\sin\frac{\alpha}{2}\) is _____."),
  [], {"value": 7, "tolerance": 0},
  p(r"Let \(S_1D = a\) in \(\Delta S_1PD\): \(\sin\left(\frac{\alpha}{2}\right) = \frac{a}{\beta}\)",
    r"Now \(\frac{1}{9}\beta\delta\sin\left(\frac{\alpha}{2}\right) = \frac{1}{9}\beta\delta\cdot\frac{a}{\beta} = \frac{a\delta}{9} = \frac{b^2}{9} = \frac{64}{9}\)",
    r"we know product of perpendiculars from foci upon any tangent to hyperbola \(= b^2\), \((a\delta = b^2)\)",
    r"Hence \(\left[\frac{64}{9}\right] = 7\)",
    img(7, 5, (170, 680, 830, 1050), "the hyperbola with foci S1 and S, the point P on the right branch, the tangent at P, the line through S parallel to it meeting S1P at P1, E the foot of the perpendicular from P (length delta) to SP1, and D the foot of the perpendicular from S1 (length a) to the tangent")))

at(6)

q(8, "Application of Integrals",
  p(r"Consider the functions \(f, g: \mathbb{R} \to \mathbb{R}\) defined by \(f(x) = x^2 + \frac{5}{12}\) and \(g(x) = \begin{cases} 2\left(1 - \frac{4|x|}{3}\right), & |x| \le \frac{3}{4} \\ 0, & |x| \gt \frac{3}{4} \end{cases}\). If \(\alpha\) is the area of the region \(\left\{(x,y) \in \mathbb{R}\times\mathbb{R} : |x| \le \frac{3}{4},\ 0 \le y \le \min\{f(x), g(x)\}\right\}\), then the value of \(9\alpha\) is _____."),
  [], {"value": 6, "tolerance": 0},
  p(r"\(f(x) = x^2 + \frac{5}{12}\)",
    r"\(g(x) = 2\left(1 - \frac{4}{3}|x|\right)\)",
    r"\(|x| \le \frac{3}{4}\) and \(0 \le y \le \min(f(x), g(x))\)",
    r"for \(x \ge 0\): \(x^2 + \frac{5}{12} = 2 - \frac{8}{3}x \Rightarrow 12x^2 + 32x - 19 = 0\)",
    r"\(12x^2 + 38x - 6x - 19 = 0 \Rightarrow x = \frac{1}{2}\)",
    r"Required area \(= 2\left(\int_0^{1/2}\left(x^2 + \frac{5}{12}\right)dx + \frac{1}{2}\times\frac{1}{4}\times\left(2 - \frac{4}{3}\right)\right)\)",
    r"\(\Rightarrow \alpha = 2\left(\frac{1}{24} + \frac{5}{24} + \frac{2}{24}\right) = \frac{2}{3}\) sq. units \(\Rightarrow 9\alpha = 9\times\frac{2}{3} = 6\)",
    img(8, 6, (680, 330, 1095, 580), "the parabola y = x^2 + 5/12 and the tent g(x) = 2(1 - 4|x|/3) with the region under the lower of the two shaded, meeting at (1/2, 2/3), x from -3/4 to 3/4")))

at(7)

q(9, "Trigonometric Functions",
  p(r"Let \(PQRS\) be a quadrilateral in a plane, where \(QR = 1\), \(\angle PQR = \angle QRS = 70^\circ\), \(\angle PQS = 15^\circ\) and \(\angle PRS = 40^\circ\). If \(\angle RPS = \theta^\circ\), \(PQ = \alpha\) and \(PS = \beta\), then the interval(s) that contain(s) the value of \(4\alpha\beta\sin\theta^\circ\) is/are"),
  opts(r"\((0, \sqrt{2})\)", r"\((1, 2)\)", r"\((\sqrt{2}, 3)\)", r"\((2\sqrt{2}, 3\sqrt{2})\)"),
  ["A", "B"],
  p(img(9, 7, (170, 365, 425, 530), "quadrilateral PQRS with diagonals PR and QS, angles 70 degrees at Q and R, 15 and 55 degrees at Q, 40 and 30 degrees at R, 80 degrees and theta at P, sides alpha = PQ, beta = PS and QR = 1"),
    r"\(\Delta PRS \Rightarrow \frac{\sin\theta^\circ}{1} = \frac{\sin 40^\circ}{\beta} \Rightarrow \beta\sin\theta^\circ = \sin 40^\circ\) (\(\because QR = SR = 1\))",
    r"\(\Delta PRQ:\ \frac{\sin 30^\circ}{\alpha} = \frac{\sin 80^\circ}{1} \Rightarrow \alpha = \frac{1}{2\sin 80^\circ}\)",
    r"So \(4\alpha\beta\sin\theta^\circ = 4\alpha\sin 40^\circ \times \frac{1}{2\sin 80^\circ} = \frac{2\sin 40^\circ}{2\sin 40^\circ\cos 40^\circ} = \frac{1}{\cos 40^\circ} = \sec 40^\circ\)",
    r"\(\cos 45^\circ \lt \cos 40^\circ \lt \cos 30^\circ\)",
    r"\(\frac{1}{\sqrt{2}} \lt \cos 40^\circ \lt \frac{\sqrt{3}}{2} \Rightarrow \frac{2}{\sqrt{3}} \lt \sec 40^\circ \lt \sqrt{2}\), so \(\frac{2}{\sqrt{3}} \lt 4\alpha\beta\sin\theta^\circ \lt \sqrt{2}\)",
    "hence A and B are correct options"),
  multi=True)

q(10, "Application of Derivatives",
  p(r"Let \(\alpha = \sum_{k=1}^{\infty} \sin^{2k}\left(\frac{\pi}{6}\right)\).",
    r"Let \(g: [0,1] \to \mathbb{R}\) be the function defined by \(g(x) = 2^{\alpha x} + 2^{\alpha(1-x)}\).",
    "Then, which of the following statement(s) is/are TRUE ?"),
  opts(r"The minimum value of \(g(x)\) is \(2^{\frac{7}{6}}\)",
       r"The maximum value of \(g(x)\) is \(1 + 2^{\frac{1}{3}}\)",
       r"The function \(g(x)\) attains its maximum at more than one point",
       r"The function \(g(x)\) attains its minimum at more than one point"),
  ["A", "B", "C"],
  p(r"\(\alpha = \sum_{k=1}^{\infty}\sin^{2k}\frac{\pi}{6} = \sin^2\frac{\pi}{6} + \sin^4\frac{\pi}{6} + \ldots\)",
    r"\(= \frac{\sin^2\frac{\pi}{6}}{1 - \sin^2\frac{\pi}{6}} = \frac{1}{3}\)",
    r"\(g(x) = 2^{\frac{x}{3}} + 2^{\frac{1}{3}(1-x)}\)",
    r"\(g'(x) = 2^{\frac{x}{3}}(\ln 2)\frac{1}{3} + 2^{\frac{1}{3}(1-x)}(\ln 2)\left(-\frac{1}{3}\right) = 0 \Rightarrow 2^{\frac{x}{3}} = 2^{\frac{1-x}{3}} \Rightarrow \frac{x}{3} = \frac{1-x}{3}\)",
    r"\(x = \frac{1}{2}\)",
    r"\(g\left(\frac{1}{2}\right) = 2^{\frac{1}{6}} + 2^{\frac{1}{6}} = 2^{\frac{7}{6}}\)",
    r"\(g'(x)\) is negative for \(x \lt \frac{1}{2}\) and positive for \(x \gt \frac{1}{2}\): \(\frac{1}{2}\) is the minimum value point",
    r"\(g(0) = 1 + 2^{\frac{1}{3}} = g(1)\). ABC"),
  multi=True)

at(8)

q(11, "Complex Numbers and Quadratic Equations",
  p(r"Let \(\bar{z}\) denote the complex conjugate of a complex number \(z\). If \(z\) is a non-zero complex number for which both real and imaginary parts of",
    r"\[(\bar{z})^2 + \frac{1}{z^2}\]",
    r"are integers, then which of the following is/are possible value(s) of \(|z|\) ?"),
  opts(r"\(\left(\frac{43 + 3\sqrt{205}}{2}\right)^{\frac{1}{4}}\)", r"\(\left(\frac{7 + \sqrt{33}}{4}\right)^{\frac{1}{4}}\)",
       r"\(\left(\frac{9 + \sqrt{65}}{4}\right)^{\frac{1}{4}}\)", r"\(\left(\frac{7 + \sqrt{13}}{6}\right)^{\frac{1}{4}}\)"),
  ["A"],
  p(r"Let \(z = r(\cos\theta + i\sin\theta)\)",
    r"\(\bar{z}^2 + \frac{1}{z^2} = r^2(\cos 2\theta - i\sin 2\theta) + \frac{1}{r^2}(\cos 2\theta - i\sin 2\theta) = \left(r^2 + \frac{1}{r^2}\right)(\cos 2\theta - i\sin 2\theta)\)",
    r"Now \(\left(r^2 + \frac{1}{r^2}\right)\cos 2\theta = \lambda \Rightarrow \left(r^4 + \frac{1}{r^4} + 2\right)\cos^2 2\theta = \lambda^2\) and \(\left(r^2 + \frac{1}{r^2}\right)\sin 2\theta = \mu \Rightarrow \left(r^4 + \frac{1}{r^4} + 2\right)\sin^2 2\theta = \mu^2\)",
    r"\(\Rightarrow r^4 + \frac{1}{r^4} + 2 = \lambda^2 + \mu^2\)",
    r"So \(r^4 + \frac{1}{r^4} \in I\)",
    r"(A) \(r^4 = \frac{43 + 3\sqrt{205}}{2} \Rightarrow \frac{1}{r^4} = \frac{2(43 - 3\sqrt{205})}{1849 - 1845} = \frac{43 - 3\sqrt{205}}{2} \Rightarrow r^4 + \frac{1}{r^4} = 43 \in I\)",
    r"(B) \(r^4 = \frac{7 + \sqrt{33}}{4} \Rightarrow \frac{1}{r^4} = \frac{4(7 - \sqrt{33})}{49 - 33} = \frac{7 - \sqrt{33}}{4} \Rightarrow r^4 + \frac{1}{r^4} \notin I\)",
    r"(C) \(r^4 = \frac{9 + \sqrt{65}}{4} \Rightarrow \frac{1}{r^4} = \frac{4(9 - \sqrt{65})}{81 - 65} = \frac{9 - \sqrt{65}}{4} \Rightarrow r^4 + \frac{1}{r^4} \notin I\)",
    r"(D) \(r^4 = \frac{7 + \sqrt{13}}{6} \Rightarrow \frac{1}{r^4} = \frac{6(7 - \sqrt{13})}{49 - 13} = \frac{6(7 - \sqrt{13})}{36} = \frac{7 - \sqrt{13}}{6} \Rightarrow r^4 + \frac{1}{r^4} \notin I\)"),
  multi=True)

at(9)

q(12, "Trigonometric Functions",
  p(r"Let \(G\) be a circle of radius \(R \gt 0\). Let \(G_1, G_2, \ldots, G_n\) be \(n\) circles of equal radius \(r \gt 0\). Suppose each of the \(n\) circles \(G_1, G_2, \ldots, G_n\) touches the circle \(G\) externally. Also, for \(i = 1, 2, \ldots, n-1\), the circle \(G_i\) touches \(G_{i+1}\) externally, and \(G_n\) touches \(G_1\) externally. Then, which of the following statements is/are TRUE?"),
  opts(r"If \(n = 4\), then \((\sqrt{2} - 1)r \lt R\)", r"If \(n = 5\), then \(r \lt R\)",
       r"If \(n = 8\), then \((\sqrt{2} - 1)r \lt R\)", r"If \(n = 12\), then \(\sqrt{2}(\sqrt{3} + 1)r \gt R\)"),
  ["C", "D"],
  p(r"(A) \(n = 4 \Rightarrow R = r\left(\operatorname{cosec}\frac{\pi}{4} - 1\right) \Rightarrow R = r(\sqrt{2} - 1)\)",
    r"(B) \(n = 5 \Rightarrow R = r(\operatorname{cosec} 36^\circ - 1)\)",
    r"\(\operatorname{cosec} 45^\circ \lt \operatorname{cosec} 36^\circ \lt \operatorname{cosec} 30^\circ \Rightarrow \sqrt{2} - 1 \gt (\operatorname{cosec} 36^\circ - 1) \lt 1 \Rightarrow (\sqrt{2} - 1)r \lt R \lt r\)",
    r"(C) \(n = 8 \Rightarrow R = r\left(\operatorname{cosec}\,22\tfrac{1}{2}^\circ - 1\right)\)",
    r"\(\operatorname{cosec}\,22\tfrac{1}{2}^\circ \gt \operatorname{cosec} 45^\circ \Rightarrow \left(\operatorname{cosec}\,22\tfrac{1}{2}^\circ\right)r \gt (\sqrt{2} - 1)r \Rightarrow R \gt (\sqrt{2} - 1)r\)",
    r"(D) \(n = 12 \Rightarrow R = r(\operatorname{cosec} 15^\circ - 1)\)",
    r"\(\sin 15^\circ = \frac{\sqrt{3} - 1}{2\sqrt{2}} \Rightarrow \operatorname{cosec} 15^\circ = (\sqrt{3} + 1)\sqrt{2}\)",
    r"\(R = r\left((\sqrt{3} + 1)\sqrt{2}\right)\)",
    img(12, 9, (460, 795, 765, 1095), "a large circle of radius R with smaller circles of radius r touching it and each other; radii R and r drawn to the centres of two neighbouring small circles with the angle theta at the centre of G")),
  multi=True)

at(10)

q(13, "Vector Algebra",
  p(r"Let \(\hat{i}, \hat{j}\) and \(\hat{k}\) be the unit vectors along the three positive coordinate axes. Let",
    r"\[\vec{a} = 3\hat{i} + \hat{j} - \hat{k}\]",
    r"\[\vec{b} = \hat{i} + b_2\hat{j} + b_3\hat{k},\quad b_2, b_3 \in \mathbb{R}\]",
    r"\[\vec{c} = c_1\hat{i} + c_2\hat{j} + c_3\hat{k},\quad c_1, c_2, c_3 \in \mathbb{R}\]",
    r"be three vectors such that \(b_2 b_3 \gt 0\), \(\vec{a}\cdot\vec{b} = 0\) and",
    r"\[\begin{pmatrix} 0 & -c_3 & c_2 \\ c_3 & 0 & -c_1 \\ -c_2 & c_1 & 0 \end{pmatrix}\begin{pmatrix} 1 \\ b_2 \\ b_3 \end{pmatrix} = \begin{pmatrix} 3 - c_1 \\ 1 - c_2 \\ -1 - c_3 \end{pmatrix}\]",
    "Then, which of the following is/are TRUE ?"),
  opts(r"\(\vec{a}\cdot\vec{c} = 0\)", r"\(\vec{b}\cdot\vec{c} = 0\)", r"\(|\vec{b}| \gt \sqrt{10}\)", r"\(|\vec{c}| \le \sqrt{11}\)"),
  ["B", "C", "D"],
  p(r"\(-b_2c_3 + b_3c_2 = 3 - c_1\), \(c_3 - c_1b_3 = 1 - c_2\), \(-c_2 + c_1b_2 = -1 - c_3\)",
    r"\(\Rightarrow \vec{c}\times\vec{b} = \vec{a} - \vec{c}\)",
    r"\(\Rightarrow \vec{b}\cdot(\vec{c}\times\vec{b}) = \vec{b}\cdot\vec{a} - \vec{b}\cdot\vec{c} \Rightarrow \vec{a}\cdot\vec{b} = \vec{b}\cdot\vec{c} \Rightarrow \vec{b}\cdot\vec{c} = 0\)",
    r"again \(\vec{c}\cdot(\vec{c}\times\vec{b}) = \vec{c}\cdot\vec{a} - |\vec{c}|^2 \Rightarrow |\vec{c}|^2 = \vec{a}\cdot\vec{c} \Rightarrow |\vec{c}| = \sqrt{11}\cos\theta \Rightarrow |\vec{c}| \le \sqrt{11}\)",
    r"\(\vec{a}\cdot\vec{b} = 3 + b_2 - b_3 = 0\) \(\because b_2b_3 \gt 0\)",
    r"\(b_3 = 3 + b_2,\ b_2(3 + b_2) \gt 0\)",
    r"\(|\vec{b}|^2 = 1 + b_2^2 + b_3^2 = 1 + b_2^2 + (3 + b_2)^2 = 10 + 2b_2^2 + 6b_2 = 10 + 2b_2(b_2 + 3) \gt 10 \Rightarrow |\vec{b}| \gt \sqrt{10}\)"),
  multi=True)

at(10)

q(14, "Differential Equations",
  p(r"For \(x \in \mathbb{R}\), let the function \(y(x)\) be the solution of the differential equation \(\frac{dy}{dx} + 12y = \cos\left(\frac{\pi}{12}x\right)\), \(y(0) = 0\). Then, which of the following statements is/are TRUE?"),
  opts(r"\(y(x)\) is an increasing function", r"\(y(x)\) is a decreasing function",
       r"There exists a real number \(\beta\) such that the line \(y = \beta\) intersects the curve \(y = y(x)\) at infinitely many points",
       r"\(y(x)\) is a periodic function"),
  ["C"],
  p(r"\(\frac{dy}{dx} + 12y = \cos\left(\frac{\pi}{12}x\right)\)",
    r"I.F. \(= e^{\int 12\,dx} = e^{12x}\)",
    r"Final solution is, \(y\cdot e^{12x} = \int e^{12x}\cos\frac{\pi}{12}x\,dx\)",
    r"\(y\,e^{12x} = \frac{e^{12x}}{144 + \left(\frac{\pi}{12}\right)^2}\left\{12\cos\frac{\pi}{12}x + \frac{\pi}{12}\sin\frac{\pi}{12}x\right\} + k\)",
    r"\(k = -\frac{12^3}{(12)^4 + \pi^2}\)",
    r"\(y\,e^{12x} = \frac{e^{12x}(12)^2}{(12)^4 + \pi^2}\left(12\cos\frac{\pi}{12}x + \frac{\pi}{12}\sin\frac{\pi}{12}x\right) - \frac{(12)^3}{\pi^2 + 12^4}\)",
    r"\(f(x) = y = \frac{(12)^2}{(12)^4 + \pi^2}\left\{12\cos\frac{\pi}{12}x + \frac{\pi}{12}\sin\frac{\pi}{12}x\right\} - \frac{(12)^3 e^{-12x}}{\pi^2 + (12)^4}\)",
    r"First part appears periodic but \(e^{-12x}\) is a dominant function. So 1st part will be wrapped on 2nd. So there will be infinite many solutions",
    r"for example for \(\beta = 0 \Rightarrow \frac{(12)^2}{(12)^4 + \pi^2}\left\{12\cos\frac{\pi}{12}x + \frac{\pi}{12}\sin\frac{\pi}{12}x\right\} = \frac{(12)^3 e^{-12x}}{\pi^2 + (12)^4}\)",
    img(14, 11, (255, 845, 430, 1015), "a decaying exponential curve crossing an oscillating cosine-sine curve infinitely many times")))

at(12)

q(15, "Permutations and Combinations",
  p("Consider 4 boxes, where each box contains 3 red balls and 2 blue balls. Assume that all 20 balls are distinct. In how many different ways can 10 balls be chosen from these 4 boxes so that from each box at least one red ball and one blue ball are chosen ?"),
  opts("21816", "85536", "12096", "156816"),
  ["A"],
  p(r"Each box has 3 red (R) and 2 blue (B) balls. The possible selections of (blue, red) counts from the four boxes, with 10 balls in all:",
    r"\([2B, 2B, 1B, 1B;\ 1R, 1R, 1R, 1R] \times 6\)",
    r"\([3B, 1B, 1B, 1B;\ 1R, 1R, 1R, 1R] \times 4\)",
    r"\([1B, 1B, 1B, 1B;\ 2R, 2R, 1R, 1R] \times 6\)",
    r"\([2B, 1B, 1B, 1B;\ 2R, 1R, 1R, 1R] \times 16\)",
    r"Now \(\left({}^3C_2 \times {}^2C_1 \times {}^3C_2 \times {}^2C_1 \times {}^3C_1 \times {}^2C_1 \times {}^3C_1 \times {}^2C_1\right)\times 6 + \left({}^3C_3 \times {}^2C_1 \times {}^3C_1 \times {}^2C_1 \times {}^3C_1 \times {}^2C_1 \times {}^3C_1 \times {}^2C_1\right)\times 4\)",
    r"\(+ \left({}^3C_1 \times {}^2C_2 \times {}^3C_1 \times {}^2C_2 \times {}^3C_1 \times {}^2C_1 \times {}^3C_1 \times {}^2C_1\right)\times 6 + \left({}^3C_2 \times {}^2C_2 \times {}^3C_1 \times {}^2C_1 \times {}^3C_1 \times {}^2C_1 \times {}^3C_1 \times {}^2C_1\right)\times 16\)",
    r"\(= 6^3[36 + 8 + 9 + 48] = 216 \times (53 + 48) = 216 \times 101 = 21816\)",
    r"Alternative:",
    r"We need to find the coefficient of \(x^4y^6, x^5y^5\) and \(x^6y^4\) in \(\left({}^3C_1x + {}^3C_2x^2 + {}^3C_3x^3\right)^4\left({}^2C_1y + {}^2C_2y^2\right)^4\)",
    r"which is equivalent to the coefficient of \(y^2, xy, x^2\) in \((3 + 3x + x^2)^4(2 + y)^4\)",
    r"\(= {}^4C_2 \times 2^2 \times 3^4 + {}^4C_2 \times 3^4 \times {}^4C_1 \times 2^3 + {}^4C_2 \times 3^4 \times 2^4 + {}^4C_1 \times 3^3 \times 2^4\)",
    r"\(= 3^4\left(2^4 + 128 + 96 + \frac{64}{3}\right)\)",
    r"\(= 21816\)"))

at(13)

q(16, "Matrices",
  p(r"If \(M = \begin{pmatrix} \frac{5}{2} & \frac{3}{2} \\ -\frac{3}{2} & -\frac{1}{2} \end{pmatrix}\), then which of the following matrices is equal to \(M^{2022}\) ?"),
  opts(r"\(\begin{pmatrix} 3034 & 3033 \\ -3033 & -3032 \end{pmatrix}\)", r"\(\begin{pmatrix} 3034 & -3033 \\ 3033 & -3032 \end{pmatrix}\)",
       r"\(\begin{pmatrix} 3033 & 3032 \\ -3032 & -3031 \end{pmatrix}\)", r"\(\begin{pmatrix} 3032 & 3031 \\ -3031 & -3030 \end{pmatrix}\)"),
  ["A"],
  p(r"Let \(M = B + I\)",
    r"\(B = \begin{bmatrix} \frac{3}{2} & \frac{3}{2} \\ -\frac{3}{2} & -\frac{3}{2} \end{bmatrix}\), \(B^2 = 0\) and hence \(B^3, B^4, \ldots = 0\)",
    r"\(M^{2022} = (B + I)^{2022} = I + 2022B = \begin{bmatrix} 3034 & 3033 \\ -3033 & -3032 \end{bmatrix}\)"))

q(17, "Probability",
  p("Suppose that",
    "Box-I contains 8 red, 3 blue and 5 green balls,",
    "Box-II contains 24 red, 9 blue and 15 green balls,",
    "Box-III contains 1 blue, 12 green and 3 yellow balls,",
    "Box-IV contains 10 green, 16 orange and 6 white balls,",
    "A ball is chosen randomly from Box-I; call this ball b. If b is red then a ball is chosen randomly from Box-II, if b is blue then a ball is chosen randomly from Box-III, and if b is green then a ball is chosen randomly from Box-IV. The conditional probability of the event 'one of the chosen balls is white' given that the event 'at least one of the chosen balls is green' has happened, is equal to"),
  opts(r"\(\frac{15}{256}\)", r"\(\frac{3}{16}\)", r"\(\frac{5}{52}\)", r"\(\frac{1}{8}\)"),
  ["C"],
  p(r"\(P\left(\frac{\text{at least one white}}{\text{at least one green}}\right) = \frac{P(\text{box I} \cap G)\,P(\text{box IV} \cap W)}{P(\text{box I} \cap R)\,P(\text{box II} \cap G) + P(\text{box I} \cap \text{blue})\,P(\text{box III} \cap G) + P(\text{box I} \cap G)\,P(\text{box IV} \cap \text{any ball})}\)",
    r"\(= \frac{\frac{5}{16}\times\frac{6}{32}}{\frac{8}{16}\times\frac{15}{48} + \frac{3}{16}\times\frac{12}{16} + \frac{5}{16}\times 1} = \frac{15}{40 + 36 + 80} = \frac{15}{156} = \frac{5}{52}\)"))

at(14)

q(18, "Integrals",
  p(r"For positive integer \(n\), define",
    r"\[f(n) = n + \frac{16 + 5n - 3n^2}{4n + 3n^2} + \frac{32 + n - 3n^2}{8n + 3n^2} + \frac{48 - 3n - 3n^2}{12n + 3n^2} + \ldots + \frac{25n - 7n^2}{7n^2}\]",
    r"Then, the value of \(\lim_{n\to\infty} f(n)\) is equal to"),
  opts(r"\(3 + \frac{4}{3}\log_e 7\)", r"\(4 - \frac{3}{4}\log_e\left(\frac{7}{3}\right)\)", r"\(4 - \frac{4}{3}\log_e\left(\frac{7}{3}\right)\)", r"\(3 + \frac{3}{4}\log_e 7\)"),
  ["B"],
  p(r"\(f(n) = n + \sum_{r=1}^{n}\frac{16r + (9 - 4r)n - 3n^2}{4rn + 3n^2}\)",
    r"\(= n + \sum_{r=1}^{n}\frac{16r + 9n - 3n^2 - 4rn}{4rn + 3n^2}\)",
    r"\(= n + \sum_{r=1}^{n}\left(\frac{16r + 9n}{4rn + 3n^2} - 1\right)\)",
    r"\(= n + \sum_{r=1}^{n}\frac{16r + 9n}{4rn + 3n^2} - n\)",
    r"Now \(\lim_{n\to\infty} f(n) = \lim_{n\to\infty}\sum_{r=1}^{n}\frac{16r + 9n}{4rn + 3n^2} = \lim_{n\to\infty}\sum_{r=1}^{n}\frac{\left(16\frac{r}{n} + 9\right)\frac{1}{n}}{4\frac{r}{n} + 3}\)",
    r"\(= \int_0^1\frac{16x + 9}{4x + 3}\,dx = \int_0^1\left[\frac{4(4x + 3)}{4x + 3} - \frac{3}{4x + 3}\right]dx\)",
    r"\(= \int_0^1 4\,dx - \int_0^1\frac{3}{4x + 3}\,dx\)",
    r"\(= 4(x)\Big|_0^1 - \frac{3}{4}\left(\ln|4x + 3|\right)\Big|_0^1 = 4 - \frac{3}{4}\ln\left(\frac{7}{3}\right)\)"))

paper.save()
