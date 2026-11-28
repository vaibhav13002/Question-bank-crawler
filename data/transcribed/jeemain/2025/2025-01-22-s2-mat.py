"""22 Jan 2025 Shift 2, Maths (Q1-Q25), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2025-01-22-s2-mat")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(1, "Determinants",
  p("If the system of linear equations:",
    r"\(x + y + 2z = 6,\)", r"\(2x + 3y + az = a + 1,\)", r"\(-x - 3y + bz = 2b,\)",
    r"where \(a, b \in \mathbb{R}\), has infinitely many solutions, then \(7a + 3b\) is equal to:"),
  opts("16", "12", "22", "9"),
  ["A"],
  p(r"For infinite solution, \(\alpha P_1 + \beta P_2 = P_3\)",
    r"\(\alpha(x + y + 2z - 6) + \beta(2x + 3y + az - a - 1) = -x - 3y + bz - 2b\)",
    r"\((\alpha + 2\beta)x + (\alpha + 3\beta)y + (2\alpha + a\beta)z - 6\alpha - (a + 1)\beta = -x - 3y + bz - 2b\)",
    "Comparing coefficient of x, y, z and constant",
    r"\(\alpha + 2\beta = -1\) ...(i), \(\alpha + 3\beta = -3\) ...(ii) \(\Rightarrow \beta = -2\) then \(\alpha = 3\)",
    r"\(2\alpha + a\beta = b\) ...(iii)",
    r"\(-6\alpha - (a + 1)\beta = -2b\) ...(iv)",
    r"Put \(\alpha, \beta\) in equation (iii) and (iv)",
    r"\(2(3) - 2a = b \Rightarrow 6 = b + 2a\) ...(v)",
    r"\(-6(3) - (a + 1)(-2) = -2b \Rightarrow -18 + 2a + 2 = -2b \Rightarrow 2a + 2b = 16 \Rightarrow a + b = 8\) ...(vi)",
    r"By solving (v) and (vi): \(a = -2\) and \(b = 10\)",
    r"Then \(7(-2) + 3(10) = 16\)."))

q(2, "Complex Numbers and Quadratic Equations",
  p(r"Let the curve \(z(1 + i) + \bar{z}(1 - i) = 4\), \(z \in \mathbb{C}\), divide the region \(|z - 3| \le 1\) into two parts of areas \(\alpha\) and \(\beta\). Then \(|\alpha - \beta|\) equals:"),
  opts(r"\(1 + \frac{\pi}{6}\)", r"\(1 + \frac{\pi}{3}\)", r"\(1 + \frac{\pi}{4}\)", r"\(1 + \frac{\pi}{2}\)"),
  ["D"],
  p(img(2, 3, (170, 140, 435, 320), "circle centred at O(3, 0) of radius 1 cut by the line through A(2, 0) and B(3, 1)"),
    r"Line \(z(1 + i) + \bar{z}(1 - i) = 4\)",
    r"\((x + iy)(1 + i) + (x - iy)(1 - i) = 4\)",
    r"\(x - y = 2\) ....(i)",
    r"circle: \((x - 3)^2 + y^2 \le 1\) ....(ii)",
    r"point of intersection \(x = 2, 3\)",
    r"\(\alpha =\) area of sector AB \(-\) area of \(\Delta AOB = \frac{1}{2} \cdot 1^2 \cdot \frac{\pi}{2} - \frac{1}{2} \cdot 1 \cdot 1 = \frac{\pi}{4} - \frac{1}{2}\)",
    r"\(\beta = \pi(1)^2 - \left(\frac{\pi}{4} - \frac{1}{2}\right) = \frac{3\pi}{4} + \frac{1}{2}\)",
    r"\(|\alpha - \beta| = \left|\frac{\pi}{2} + 1\right| = \frac{\pi}{2} + 1\)"))

at(3)

q(3, "Trigonometric Functions",
  p(r"The sum of all values of \(\theta \in [0, 2\pi]\) satisfying \(2\sin^2\theta = \cos 2\theta\) and \(2\cos^2\theta = 3\sin\theta\) is:"),
  opts(r"\(\frac{5\pi}{6}\)", r"\(\pi\)", r"\(\frac{\pi}{2}\)", r"\(4\pi\)"),
  ["B"],
  p(r"\(2\sin^2\theta = \cos 2\theta\) ...(i) \(\Rightarrow 2\sin^2\theta = 1 - 2\sin^2\theta \Rightarrow 4\sin^2\theta = 1 \Rightarrow \sin\theta = \pm\frac{1}{2}\)",
    r"and \(2\cos^2\theta = 3\sin\theta\) ...(ii) \(\Rightarrow 2(1 - \sin^2\theta) = 3\sin\theta \Rightarrow 2\sin^2\theta + 3\sin\theta - 2 = 0\)",
    r"\(\sin\theta = \frac{1}{2} \Rightarrow \theta \in \left\{\frac{\pi}{6}, \frac{5\pi}{6}\right\}\); \(\sin\theta = -2 \Rightarrow\) Not possible",
    r"From above, \(\theta = \frac{\pi}{6}, \frac{5\pi}{6}\)"))

q(4, "Relations and Functions",
  p(r"Let \(A = \{1, 2, 3, 4\}\) and \(B = \{1, 4, 9, 16\}\). Then the number of many-one functions \(f : A \rightarrow B\) such that \(1 \in f(A)\) is equal to:"),
  opts("151", "139", "163", "127"),
  ["A"],
  p(img(4, 4, (185, 112, 445, 420), "arrow diagram of f from A = {1, 2, 3, 4} to B = {1, 4, 9, 16}"),
    r"Total number of functions from \(A \rightarrow B = 4 \cdot 4 \cdot 4 \cdot 4 = (4)^4 = 256\)",
    r"Total number of one-one function \(A \rightarrow B = 4!\)",
    r"Therefore total number of many one function \(A \rightarrow B\) will be \((4)^4 - 4! = 232\)",
    r"Many one in which \(1 \notin f(A) = 3 \cdot 3 \cdot 3 \cdot 3 = 81\)",
    r"\(\therefore\) required many one \(= 232 - 81 = 151\)."))

at(4)

q(5, "Binomial Theorem",
  p(r"Let \(\alpha, \beta, \gamma\) and \(\delta\) be the coefficients of \(x^7, x^5, x^3\) and \(x\) respectively in the expansion of \(\left(x + \sqrt{x^3 - 1}\right)^5 + \left(x - \sqrt{x^3 - 1}\right)^5\), \(x > 1\). If u and v satisfy the equations",
    r"\(\alpha u + \beta v = 18,\)", r"\(\gamma u + \delta v = 20,\)",
    "then u + v equals:"),
  opts("4", "8", "5", "3"),
  ["C"],
  p(r"\(\left(x + \sqrt{x^3 - 1}\right)^5 + \left(x - \sqrt{x^3 - 1}\right)^5\)",
    r"\(= \left\lbrace x^5 + {}^5C_1x^4\sqrt{x^3 - 1} + {}^5C_2x^3(x^3 - 1) + {}^5C_3x^2\left(\sqrt{x^3 - 1}\right)^3 + {}^5C_4x\left(\sqrt{x^3 - 1}\right)^4 + {}^5C_5\left(\sqrt{x^3 - 1}\right)^5\right\rbrace\)",
    r"\(+ \left\lbrace x^5 - {}^5C_1x^4\sqrt{x^3 - 1} + {}^5C_2x^3(x^3 - 1) - {}^5C_3x^2\left(\sqrt{x^3 - 1}\right)^3 + {}^5C_4x\left(\sqrt{x^3 - 1}\right)^4 - {}^5C_5\left(\sqrt{x^3 - 1}\right)^5\right\rbrace\)",
    r"\(= 2\left(x^5 + 10x^3(x^3 - 1) + 5x(x^3 - 1)^2\right)\)",
    r"\(= 2(x^5 + 10x^6 - 10x^3 + 5x^7 - 10x^4 + 5x)\)",
    r"\(= 10x^7 + 20x^6 + 2x^5 - 20x^4 - 20x^3 + 10x\)",
    r"Now, \(\alpha = 10, \beta = 2, \gamma = -20, \delta = 10\)",
    r"\(\alpha u + \beta v = 18 \Rightarrow 10u + 2v = 18 \Rightarrow 5u + v = 9\) ...(1)",
    r"and \(\gamma u + \delta v = 20 \Rightarrow -20u + 10v = 20 \Rightarrow -2u + v = 2\) ...(2)",
    r"Equation (1) \(-\) (2) \(\Rightarrow 7u = 7 \Rightarrow u = 1, v = 4\)",
    r"\(\therefore u + v = 5\)."))

at(5)

q(6, "Sequences and Series",
  p(r"Suppose that the number of terms in an A.P. is 2k, \(k \in \mathbb{N}\). If the sum of all odd terms of the A.P. is 40, the sum of all even terms is 55 and the last term of the A.P. exceeds the first term by 27, then k is equal to:"),
  opts("6", "4", "8", "5"),
  ["D"],
  p(r"\(a_2 + a_4 + \ldots + a_{2k} = 55\) ...(1)",
    r"\(a_1 + a_3 + a_5 + \ldots + a_{2k-1} = 40\) ...(2)",
    r"equation (1) \(-\) (2): \(d + d + \ldots + d = 15 \Rightarrow kd = 15\)",
    r"and \(t_{2k} = 27 + a \Rightarrow a + (2k - 1)d = 27 + a \Rightarrow 2kd - d = 27\)",
    r"\(30 - d = 27 \Rightarrow d = 3\) and \(k = 5\)"))

q(7, "Conic Sections",
  p(r"Let \(E : \frac{x^2}{a^2} + \frac{y^2}{b^2} = 1\), \(a > b\) and \(H : \frac{x^2}{A^2} - \frac{y^2}{B^2} = 1\). Let the distance between the foci of E and the foci of H be \(2\sqrt{3}\). If \(a - A = 2\), and the ratio of eccentricities of E and H is \(\frac{1}{3}\), then the sum of the lengths of their latus rectums is equal to:"),
  opts("10", "8", "9", "7"),
  ["B"],
  p(r"\(E : \frac{x^2}{a^2} + \frac{y^2}{b^2} = 1\), foci \((ae, 0), (-ae, 0) \rightarrow 2ae = 2\sqrt{3}\), so \(ae = \sqrt{3}\) ...(1)",
    r"\(H : \frac{x^2}{A^2} - \frac{y^2}{B^2} = 1\), foci \((AE, 0), (-AE, 0) \rightarrow 2AE = 2\sqrt{3}\), so \(AE = \sqrt{3}\) ...(2)",
    r"also \(a - A = 2\) ...(3), \(\frac{e}{E} = \frac{1}{3} \Rightarrow 3e = E\) ...(4)",
    r"\(\Rightarrow 3 \times \frac{\sqrt{3}}{a} = \frac{\sqrt{3}}{A} \Rightarrow 3A = a\) ...(5)",
    r"(3) and (5): \(3A - A = 2 \Rightarrow A = 1, a = 3\)",
    r"eq. (1): \(a^2 - b^2 = 3 \Rightarrow b^2 = 6\)",
    r"eq. (2): \(A^2 + B^2 = 3 \Rightarrow B^2 = 2\)",
    r"Now sum of length of L.R. \(= \frac{2b^2}{a} + \frac{2B^2}{A} = \frac{12}{3} + \frac{4}{1} = 8\)"))

at(6)

q(8, "Application of Derivatives",
  p(r"Let \(f(x) = \int_0^{x^2} \frac{t^2 - 8t + 15}{e^t}\,dt\), \(x \in \mathbb{R}\). Then the numbers of local maximum and local minimum points of f, respectively, are:"),
  opts("2 and 2", "2 and 3", "1 and 3", "3 and 2"),
  ["B"],
  p(r"\(f'(x) = \frac{x^4 - 8x^2 + 15}{e^{x^2}}(2x) - 0\)",
    r"\(f'(x) = \frac{2x(x^2 - 5)(x^2 - 3)}{e^{x^2}}\)",
    r"\(f'(x) = \frac{2x(x - \sqrt{3})(x - \sqrt{5})(x + \sqrt{3})(x + \sqrt{5})}{e^{x^2}}\)",
    img(8, 6, (205, 1250, 465, 1318), "sign scheme of f'(x) with minima at −√5, 0, √5 and maxima at −√3, √3"),
    "Number of points of minima = 3.",
    "Number of points of maxima = 2."))

at(7)

q(9, "Permutations and Combinations",
  p(r"In a group of 3 girls and 4 boys, there are two boys \(B_1\) and \(B_2\). The number of ways, in which these girls and boys can stand in a queue such that all the girls stand together, all the boys stand together, but \(B_1\) and \(B_2\) are not adjacent to each other, is:"),
  opts("96", "144", "72", "120"),
  ["B"],
  p(r"\((G_1G_2G_3)\) \((\_B_3\_B_4\_)\)",
    r"\(2!\left(3!\right)\left({}^3C_2 \cdot 2! \cdot 2!\right) = 144\)"))

q(10, "Probability",
  p(r"If A and B are two events such that \(P(A \cap B) = 0.1\), and \(P(A|B)\) and \(P(B|A)\) are the roots of the equation \(12x^2 - 7x + 1 = 0\), then the value of \(\frac{P(\bar{A} \cup \bar{B})}{P(\bar{A} \cap \bar{B})}\) is:"),
  opts(r"\(\frac{5}{3}\)", r"\(\frac{7}{4}\)", r"\(\frac{4}{3}\)", r"\(\frac{9}{4}\)"),
  ["D"],
  p(r"\(P\left(\frac{A}{B}\right) \cdot P\left(\frac{B}{A}\right) = \frac{1}{12}\) ...(i)",
    r"\(\Rightarrow \frac{P(A \cap B)}{P(B)} \cdot \frac{P(A \cap B)}{P(A)} = \frac{1}{12} \Rightarrow P(A) \cdot P(B) = \frac{12}{100}\) ...(ii)",
    r"\(P\left(\frac{A}{B}\right) + P\left(\frac{B}{A}\right) = \frac{7}{12}\) ...(iii)",
    r"Now, \(\frac{P(A \cap B)}{P(B)} + \frac{P(A \cap B)}{P(A)} = \frac{7}{12}\)",
    r"\(P(A \cap B)\left(\frac{1}{P(B)} + \frac{1}{P(A)}\right) = \frac{7}{12}\) (from ii) \(\Rightarrow P(A) + P(B) = \frac{7}{10}\)",
    r"Now, \(P(A \cup B) = P(A) + P(B) - P(A \cap B) = \frac{7}{10} - \frac{1}{10} = \frac{6}{10}\)",
    r"Now, \(\frac{P(\bar{A} \cup \bar{B})}{P(\bar{A} \cap \bar{B})} = \frac{P(\overline{A \cap B})}{P(\overline{A \cup B})} = \frac{1 - P(A \cap B)}{1 - P(A \cup B)} = \frac{1 - \frac{1}{10}}{1 - \frac{6}{10}} = \frac{9}{4}\)"))

at(8)

q(11, "Limits and Derivatives",
  p(r"If \(\lim_{x \to \infty} \left(\left(\frac{e}{1 - e}\right)\left(\frac{1}{e} - \frac{x}{1 + x}\right)\right)^x = \alpha\), then the value of \(\frac{\log_e \alpha}{1 + \log_e \alpha}\) equals:"),
  opts(r"\(e^2\)", r"\(e^{-2}\)", r"\(e^{-1}\)", r"\(e\)"),
  ["D"],
  p(r"\(\alpha = \lim_{x \to \infty} \left(\left(\frac{e}{1 - e}\right)\left(\frac{1}{e} - \frac{x}{1 + x}\right)\right)^x\) \((1^\infty\) form\()\)",
    r"\(\alpha = e^{\lim_{x \to \infty} \left(\left(\frac{e}{1 - e}\right)\left(\frac{1}{e} - \frac{x}{1 + x}\right) - 1\right)x}\)",
    r"\(\ln \alpha = \lim_{x \to \infty} \left(\frac{1}{1 - e} - \frac{xe}{(1 - e)(1 + x)} - 1\right)x\)",
    r"\(= \lim_{x \to \infty} \left(\frac{1 + x - xe - 1 - x + e + xe}{(1 - e)(1 + x)}\right)x = \lim_{x \to \infty} \frac{e}{(1 - e)\left(\frac{1}{x} + 1\right)} = \frac{e}{1 - e}\)",
    r"Now, \(\frac{\log_e \alpha}{1 + \log_e \alpha} = \frac{\frac{e}{1 - e}}{1 + \frac{e}{1 - e}} = e\)"))

q(12, "Three Dimensional Geometry",
  p(r"Let a line pass through two distinct points \(P(-2, -1, 3)\) and Q, and be parallel to the vector \(3\hat{i} + 2\hat{j} + 2\hat{k}\). If the distance of the point Q from the point \(R(1, 3, 3)\) is 5, then the square of the area of \(\Delta PQR\) is equal to:"),
  opts("144", "136", "148", "140"),
  ["B"],
  p(r"Equation of PQ: \(\frac{x + 2}{3} = \frac{y + 1}{2} = \frac{z - 3}{2}\)",
    r"\(Q(3\lambda - 2, 2\lambda - 1, 2\lambda + 3)\)",
    r"\(\because RQ = 5 \Rightarrow (3\lambda - 2 - 1)^2 + (2\lambda - 1 - 3)^2 + (2\lambda + 3 - 3)^2 = 25\)",
    r"\(9\lambda^2 - 18\lambda + 9 + 4\lambda^2 - 16\lambda + 16 + 4\lambda^2 = 25\)",
    r"\(17\lambda^2 - 34\lambda = 0\), \(\lambda = 0, 2\) \((\lambda \ne 0)\)",
    r"\(Q(4, 3, 7)\)",
    r"\[\Delta PQR = \frac{1}{2}\left|\begin{vmatrix} \hat{i} & \hat{j} & \hat{k} \\ 6 & 4 & 4 \\ 3 & 4 & 0 \end{vmatrix}\right| \Rightarrow \left|-8\hat{i} + 6\hat{j} + 6\hat{k}\right|\]",
    r"\(\Delta = \sqrt{136}\)",
    r"\(\Delta^2 = 136\)"))

at(9)

q(13, "Vector Algebra",
  p(r"Let \(\vec{a}\) and \(\vec{b}\) be two unit vectors such that the angle between them is \(\frac{\pi}{3}\). If \(\lambda\vec{a} + 2\vec{b}\) and \(3\vec{a} - \lambda\vec{b}\) are perpendicular to each other, then the number of values of \(\lambda\) in \([-1, 3]\) is:"),
  opts("2", "3", "0", "1"),
  ["C"],
  p(r"given \(|\vec{a}| = 1\), \(|\vec{b}| = 1\), angle between \(\vec{a}\) and \(\vec{b}\) \(= \frac{\pi}{3}\)",
    r"\(\cos\theta = \frac{\vec{a} \cdot \vec{b}}{|\vec{a}||\vec{b}|} \Rightarrow \frac{1}{2} = \vec{a} \cdot \vec{b}\)",
    r"\((\lambda\vec{a} + 2\vec{b}) \cdot (3\vec{a} - \lambda\vec{b}) = 0\)",
    r"on solving, \(\lambda^2 - 2\lambda - 6 = 0\)",
    r"\(\lambda = 1 \pm \sqrt{7}\)",
    r"Number of values of \(\lambda\) in \([-1, 3]\) is equal to zero."))

q(14, "Integrals",
  p(r"If \(\int e^x\left(\frac{x\sin^{-1}x}{\sqrt{1 - x^2}} + \frac{\sin^{-1}x}{(1 - x^2)^{3/2}} + \frac{x}{1 - x^2}\right)dx = g(x) + C\), where C is the constant of integration, then \(g\left(\frac{1}{2}\right)\) equals:"),
  opts(r"\(\frac{\pi}{4}\sqrt{\frac{e}{3}}\)", r"\(\frac{\pi}{6}\sqrt{\frac{e}{2}}\)", r"\(\frac{\pi}{6}\sqrt{\frac{e}{3}}\)", r"\(\frac{\pi}{4}\sqrt{\frac{e}{2}}\)"),
  ["C"],
  p(r"Let: \(f(x) = \frac{x}{\sqrt{1 - x^2}}\sin^{-1}x\)",
    r"\(f'(x) = \sin^{-1}x\left(\frac{\sqrt{1 - x^2} - \frac{x(-2x)}{2\sqrt{1 - x^2}}}{1 - x^2}\right) + \frac{x}{\sqrt{1 - x^2}} \times \frac{1}{\sqrt{1 - x^2}}\)",
    r"\(f'(x) = \sin^{-1}x\left(\frac{1 - x^2 + x^2}{(1 - x^2)^{3/2}}\right) + \frac{x}{1 - x^2} \Rightarrow f'(x) = \sin^{-1}x\left(\frac{1}{(1 - x^2)^{3/2}}\right) + \frac{x}{1 - x^2}\)",
    r"\(\therefore\) given integration is \(\int e^x(f(x) + f'(x))\,dx = f(x)e^x + C\)",
    r"Hence, \(g(x) = e^x \cdot \frac{x\sin^{-1}x}{\sqrt{1 - x^2}}\)",
    r"\(g\left(\frac{1}{2}\right) = \frac{\sqrt{e} \times \frac{1}{2} \times \frac{\pi}{6}}{\frac{\sqrt{3}}{2}} = \frac{\pi}{6}\sqrt{\frac{e}{3}}\)"))

at(10)

q(15, "Determinants",
  p(r"For a \(3 \times 3\) matrix M, let trace (M) denote the sum of all the diagonal elements of M. Let A be a \(3 \times 3\) matrix such that \(|A| = \frac{1}{2}\) and trace (A) = 3. If \(B = \text{adj}(\text{adj}(2A))\), then the value of \(|B| + \text{trace}(B)\) equals:"),
  opts("280", "132", "56", "174"),
  ["A"],
  p(r"\(\text{adj}(\text{adj}A) = |A|^{n-2} \cdot A\)",
    r"\(B = \text{adj}(\text{adj}\,2A) = |2A|^{(3-2)} \cdot 2A = (2^3|A|)(2A) = \left(2^3 \times \frac{1}{2}\right)(2A) = 8A\)",
    r"\(|B| = 8^3 \cdot |A| = 256\)",
    r"\(\text{tr}(B) = 8\,\text{tr}(A) = 8 \times 3 = 24\)",
    r"\(|B| + \text{tr}(B) = 280\)"))

q(16, "Complex Numbers and Quadratic Equations",
  p(r"Let \(\alpha_\theta\) and \(\beta_\theta\) be the distinct roots of \(2x^2 + (\cos\theta)x - 1 = 0\), \(\theta \in (0, 2\pi)\). If m and M are the minimum and the maximum values of \(\alpha_\theta^4 + \beta_\theta^4\), then \(16(M + m)\) equals:"),
  opts("17", "27", "24", "25"),
  ["D"],
  p(r"\(2x^2 + (\cos\theta)x - 1 = 0\)",
    r"\(\alpha + \beta = \frac{-\cos\theta}{2}\), \(\alpha\beta = -\frac{1}{2}\)",
    r"\(\alpha^2 + \beta^2 = (\alpha + \beta)^2 - 2\alpha\beta = \frac{\cos^2\theta}{4} + 1\)",
    r"\(\alpha^4 + \beta^4 = (\alpha^2 + \beta^2)^2 - 2\alpha^2\beta^2 = \left(\frac{\cos^2\theta}{4} + 1\right)^2 - \frac{2}{4}\)",
    r"\(\alpha^4 + \beta^4 = \left(\frac{\cos^2\theta}{4} + 1\right)^2 - \frac{1}{2}\)",
    r"Maximum when \(\cos\theta = 1\): \(M = \left(\frac{1}{4} + 1\right)^2 - \frac{1}{2} = \frac{17}{16}\)",
    r"Minimum when \(\cos\theta = 0\): \(m = 1 - \frac{1}{2} = \frac{1}{2}\)",
    r"\(\therefore 16(M + m) = 16\left(\frac{17}{16} + \frac{1}{2}\right) = 25\)."))

at(11)

q(17, "Conic Sections",
  p(r"Let \(P(4, 4\sqrt{3})\) be a point on the parabola \(y^2 = 4ax\) and PQ be a focal chord of the parabola. If M and N are the foot of the perpendiculars drawn from P and Q respectively on the directrix of the parabola, then the area of quadrilateral PQMN is equal to:"),
  opts(r"\(\frac{263\sqrt{3}}{8}\)", r"\(\frac{34\sqrt{3}}{3}\)", r"\(17\sqrt{3}\)", r"\(\frac{343\sqrt{3}}{8}\)"),
  ["D"],
  p(img(17, 11, (170, 392, 470, 602), "parabola with focus S(3, 0), directrix x + 3 = 0, focal chord PQ with P(4, 4√3) and feet M(−3, 4√3), N(−3, −3√3)"),
    r"\(y^2 = 4ax \rightarrow 48 = 4a \cdot 4 \Rightarrow a = 3\)",
    r"\(P(3t^2, 6t) = (4, 4\sqrt{3}) \Rightarrow t = \frac{2}{\sqrt{3}}\)",
    r"\(Q\left(\frac{3}{t^2}, -\frac{6}{t}\right) = \left(\frac{9}{4}, -3\sqrt{3}\right)\)",
    r"\(PQ = 3\left(t + \frac{1}{t}\right)^2 = \frac{49}{4}\)",
    "Area of quadrilateral PQMN = area of trapezium PQMN",
    r"\(= \frac{1}{2}(PM + NQ)MN = \frac{1}{2}(PS + QS) \cdot 7\sqrt{3} = \frac{7\sqrt{3}}{2} \cdot PQ = \frac{7\sqrt{3}}{2} \cdot \frac{49}{4} = \frac{343\sqrt{3}}{8}\)"))

q(18, "Differential Equations",
  p(r"If \(x = f(y)\) is the solution of the differential equation \((1 + y^2) + \left(x - 2e^{\tan^{-1}y}\right)\frac{dy}{dx} = 0\), \(y \in \left(-\frac{\pi}{2}, \frac{\pi}{2}\right)\) with \(f(0) = 1\), then \(f\left(\frac{1}{\sqrt{3}}\right)\) is equal to:"),
  opts(r"\(e^{\pi/6}\)", r"\(e^{\pi/6}\)", r"\(e^{\pi/12}\)", r"\(e^{\pi/4}\)"),
  ["A"],
  p(r"\(\frac{dx}{dy} + \frac{x}{1 + y^2} = \frac{2e^{\tan^{-1}y}}{1 + y^2}\)",
    r"I.F. \(= e^{\int \frac{1}{1 + y^2}dy} = e^{\tan^{-1}y}\)",
    r"\(x \cdot \left(e^{\tan^{-1}y}\right) = \int \frac{2e^{\tan^{-1}y}}{1 + y^2} \cdot e^{\tan^{-1}y}\,dy\)",
    r"\(x \cdot e^{\tan^{-1}y} = \int 2t\,dt\) \(\left(\text{Let } e^{\tan^{-1}y} = t\right)\)",
    r"\(x \cdot e^{\tan^{-1}y} = 2 \cdot \frac{\left(e^{\tan^{-1}y}\right)^2}{2} + C\)",
    r"\(x = e^{\tan^{-1}y} + \frac{C}{e^{\tan^{-1}y}}\)",
    r"at \(y = 0, x = 1 \rightarrow 1 = 1 + C \Rightarrow C = 0\)",
    r"\(x = e^{\tan^{-1}y} = f(y)\)",
    r"\(f\left(\frac{1}{\sqrt{3}}\right) = e^{\tan^{-1}(1/\sqrt{3})} = e^{\pi/6}\)"),
  status="NEEDS_REVIEW",
  note="Options 1 and 2 are printed identically as e^(π/6) in the source; one of them is probably misprinted (e.g. e^(−π/6)). The working gives e^(π/6), option 1 in the key.")

at(12)

q(19, "Three Dimensional Geometry",
  p(r"The perpendicular distance, of the line \(\frac{x - 1}{2} = \frac{y + 2}{-1} = \frac{z + 3}{2}\) from the point \(P(2, -10, 1)\), is:"),
  opts(r"\(4\sqrt{3}\)", "6", r"\(5\sqrt{2}\)", r"\(3\sqrt{5}\)"),
  ["D"],
  p(img(19, 12, (170, 925, 525, 1125), "perpendicular from P(2, −10, 1) to the line with direction 2i − j + 2k, foot M(2λ + 1, −λ − 2, 2λ − 3)"),
    r"\(\overrightarrow{PM} \cdot \vec{B} = 0\)",
    r"\(2(2\lambda - 1) - 1(-\lambda + 8) + 2(2\lambda - 4) = 0\)",
    r"\(\lambda = 2\)",
    r"\(M(5, -4, 1)\)",
    r"\(PM = \sqrt{(5 - 2)^2 + (-4 + 10)^2 + (1 - 1)^2}\)",
    r"\(PM = 3\sqrt{5}\)."))

at(13)

q(20, "Application of Integrals",
  p(r"The area of the region enclosed by the curves \(y = x^2 - 4x + 4\) and \(y^2 = 16 - 8x\) is:"),
  opts("5", r"\(\frac{4}{3}\)", r"\(\frac{8}{3}\)", "8"),
  ["C"],
  p("Point of Intersection",
    r"\(y^2 = 16 - 8x \Rightarrow \left((x - 2)^2\right)^2 = 16 - 8x\)",
    r"\((x - 2)^4 = -8(x - 2)\)",
    r"\(x = 2\); \(x - 2 = -2 \Rightarrow x = 0\)",
    img(20, 13, (175, 515, 520, 752), "region between y = (x − 2)² and the upper half of y² = 16 − 8x from x = 0 to x = 2"),
    r"\[\text{Area} = \int_0^2 \left(\sqrt{16 - 8x} - (x - 2)^2\right)dx = \left(\frac{(16 - 8x)^{3/2}}{\frac{3}{2}(-8)} - \frac{(x - 2)^3}{3}\right)_0^2 = (0 - 0) - \left(\frac{16^{3/2}}{-12} + \frac{8}{3}\right) = \frac{16}{3} - \frac{8}{3} = \frac{8}{3}\]"))

q(21, "Relations and Functions",
  p(r"Let \(A = \{1, 2, 3\}\). The number of relations on A, containing (1, 2) and (2, 3), which are reflexive and transitive but not symmetric, is ______."),
  [], {"value": 3, "tolerance": 0},
  p(r"R is reflexive \(\Rightarrow\) R have (1, 1), (2, 2), (3, 3)",
    r"R is transitive: \(\because (1, 2), (2, 3) \in R \therefore (1, 3) \in R\)",
    r"\(\therefore R_1 = \{(1, 1), (2, 2), (3, 3), (1, 2), (2, 3), (1, 3)\}\)",
    r"Clearly \(R_1\) is reflexive and transitive but not symmetric",
    r"Similarly \(R_2 = \{(1, 1), (2, 2), (3, 3), (1, 2), (2, 3), (1, 3), (3, 2)\}\)",
    r"\(R_3 = \{(1, 1), (2, 2), (3, 3), (1, 2), (2, 3), (1, 3), (2, 1)\}\)",
    "So three relations."))

at(14)

q(22, "Straight Lines",
  p(r"Let \(A(6, 8)\), \(B(10\cos\alpha, -10\sin\alpha)\) and \(C(-10\sin\alpha, 10\cos\alpha)\), be the vertices of a triangle. If \(L(a, 9)\) and \(G(h, k)\) be its orthocentre and centroid respectively, then \((5a - 3h + 6k + 100\sin 2\alpha)\) is equal to ______."),
  [], {"value": 145, "tolerance": 0},
  p(img(22, 14, (170, 320, 400, 492), "triangle ABC inscribed in a circle centred at O(0, 0)"),
    r"\(OA = OB = OC = 10\), so the circumcentre is \((0, 0)\).",
    r"We know that the centroid G divides the line from the orthocentre \((a, 9)\) to the circumcentre \((0, 0)\) in the ratio 2 : 1.",
    r"\(G(h, k) = \left(\frac{0 + a}{3}, \frac{9 + 0}{3}\right) = \left(\frac{6 + 10\cos\alpha - 10\sin\alpha}{3}, \frac{8 - 10\sin\alpha + 10\cos\alpha}{3}\right)\)",
    r"\(3h = a\), \(k = 3\), \(10(\sin\alpha - \cos\alpha) = -1\), \(a = 6 + 10(\cos\alpha - \sin\alpha) = 7\)",
    r"Now, \(5a - 3h + 6k + 100\sin 2\alpha = 4a + 6k + 100\sin 2\alpha = 28 + 18 + 99 = 145\)."),
  note="The source's ratio figure labels the orthocentre as O(a, 9); written out as text with the orthocentre named.")

q(23, "Differential Equations",
  p(r"Let \(y = f(x)\) be the solution of the differential equation \(\frac{dy}{dx} + \frac{xy}{x^2 - 1} = \frac{x^6 + 4x}{\sqrt{1 - x^2}}\), \(-1 \lt x \lt 1\) such that \(f(0) = 0\). If \(6\int_{-1/2}^{1/2} f(x)\,dx = 2\pi - \alpha\) then \(\alpha^2\) is equal to ______."),
  [], {"value": 27, "tolerance": 0},
  p(r"I.F. \(= e^{\int \frac{x}{x^2 - 1}dx} = e^{\int \frac{-x}{1 - x^2}dx} = e^{\frac{1}{2}\ln(1 - x^2)} = \sqrt{1 - x^2}\)",
    r"\(y\sqrt{1 - x^2} = \int \frac{x^6 + 4x}{\sqrt{1 - x^2}} \cdot \sqrt{1 - x^2}\,dx\)",
    r"\(y\sqrt{1 - x^2} = \frac{x^7}{7} + 2x^2 + C\) \((\because f(0) = 0 \therefore C = 0)\)",
    r"\(y = \frac{x^7}{7\sqrt{1 - x^2}} + \frac{2x^2}{\sqrt{1 - x^2}}\)",
    r"Now, \(6\int_{-1/2}^{1/2} f(x)\,dx = 6\int_{-1/2}^{1/2}\left(\frac{x^7}{7\sqrt{1 - x^2}} + \frac{2x^2}{\sqrt{1 - x^2}}\right)dx = 24\int_0^{1/2}\left(\frac{x^2}{\sqrt{1 - x^2}}\right)dx\)",
    r"\(6\int_{-1/2}^{1/2} f(x)\,dx = 24\int_0^{\pi/6}\left(\frac{\sin^2\theta}{\cos\theta}\right)\cos\theta\,d\theta\) (Put \(x = \sin\theta\))",
    r"\(= 24\int_0^{\pi/6}\frac{1 - \cos 2\theta}{2}d\theta = 12\left(\theta - \frac{\sin 2\theta}{2}\right)_0^{\pi/6}\)",
    r"\(= 12\left(\frac{\pi}{6} - \frac{\sqrt{3}}{4}\right) = 2\pi - 3\sqrt{3}\)",
    r"\(\therefore \alpha = 3\sqrt{3} \Rightarrow \alpha^2 = 27\)"))

at(15)

q(24, "Straight Lines",
  p("Let the distance between two parallel lines be 5 units and a point P lie between the lines at a unit distance from one of them. An equilateral triangle PQR is formed such that Q lies on one of the parallel lines, while R lies on the other. Then \\((QR)^2\\) is equal to ______."),
  [], {"value": 28, "tolerance": 0},
  p(img(24, 15, (170, 800, 520, 1012), "equilateral triangle PQR of side x with Q on L2 and R on L1; P is 4 from L2 and 1 from L1, with angles θ and 120° − θ to the perpendicular AB"),
    r"In \(\Delta ABP\): \(\cos\theta = \frac{1}{x}\)",
    r"In \(\Delta ACQ\): \(\cos(120^\circ - \theta) = \frac{4}{x}\)",
    r"\(\left(-\frac{1}{2}\cos\theta + \frac{\sqrt{3}}{2}\sin\theta\right) = \frac{4}{x}\)",
    r"\(\left(-\frac{1}{2} \cdot \frac{1}{x} + \frac{\sqrt{3}}{2}\sqrt{1 - \frac{1}{x^2}}\right) = \frac{4}{x}\)",
    r"\(\Rightarrow x^2 = 28\)"))

at(16)

q(25, "Binomial Theorem",
  p(r"If \(\sum_{r=1}^{30} \frac{r^2\left({}^{30}C_r\right)^2}{{}^{30}C_{r-1}} = \alpha \times 2^{29}\), then \(\alpha\) is equal to ______."),
  [], {"value": 465, "tolerance": 0},
  p(r"\(\sum_{r=1}^{30} \frac{r^2\left({}^{30}C_r\right)^2}{{}^{30}C_{r-1}} = \sum_{r=1}^{30} r \cdot r\left(\frac{30}{r}\right)\frac{{}^{29}C_{r-1} \cdot {}^{30}C_r}{{}^{30}C_{r-1}}\)",
    r"\(= 30\sum_{r=1}^{30} {}^{29}C_{r-1} \cdot r \cdot \left(\frac{{}^{30}C_r}{{}^{30}C_{r-1}}\right)\)",
    r"\(= 30\sum_{r=1}^{30} {}^{29}C_{r-1} \cdot ((30 + 1) - r)\)",
    r"\(= 30\sum_{r=1}^{30} {}^{29}C_{r-1} \cdot (30 - (r - 1))\)",
    r"\(= (30)^2\sum_{r=1}^{30} {}^{29}C_{r-1} - (30)\sum_{r=1}^{30} (r - 1) \cdot {}^{29}C_{r-1}\)",
    r"\(= (30)^2 \cdot 2^{29} - 30(29) \cdot 2^{29-1}\)",
    r"\(= \left((30)^2 - 15 \cdot 29\right)2^{29} = (900 - 435)2^{29} = 465 \cdot 2^{29}\)",
    r"\(\therefore \alpha = 465\)"))


paper.save()
