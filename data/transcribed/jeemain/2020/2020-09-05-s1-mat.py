"""5 Sep 2020 Shift 1, Maths (Q1-Q25), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2020-09-05-s1-mat")
q, img, at = paper.q, paper.img, paper.at

at(3)

q(1, "Sets",
  p(r"A survey shows that 73% of the persons working in an office like coffee, whereas 65% like tea. If x denotes the percentage of them, who like both coffee and tea, then x cannot be :"),
  opts("36", "63", "38", "54"),
  ["A"],
  p(r"\(n(C) = 73,\ n(T) = 65,\ n(C \cap T) = x\)",
    r"\(n(C \cup T) \le 100\)",
    r"\(\Rightarrow n(C) + n(T) - n(C \cap T) \le 100\)",
    r"\(\Rightarrow x \ge 38\)",
    r"\(n(C \cap T) \le \min(n(C), n(T)) \Rightarrow x \le 65\)",
    r"\(\Rightarrow 38 \le x \le 65\)"))

q(2, "Continuity and Differentiability",
  p(r"If the function \(f(x) = \begin{cases} k_1(x - \pi)^2 - 1, & x \le \pi \\ k_2 \cos x, & x \gt \pi \end{cases}\) is twice differentiable, then the ordered pair \((k_1, k_2)\) is equal to :"),
  opts(r"\(\left(\frac{1}{2}, -1\right)\)", r"\(\left(\frac{1}{2}, 1\right)\)", r"\((1, 0)\)", r"\((1, 1)\)"),
  ["B"],
  p(r"\(f(x)\) is differentiable, so it is also continuous",
    r"then \(f(\pi) = -1,\ f(\pi^+) = -k_2\)",
    r"\(k_2 = 1\)",
    r"Now \(f'(x) = \begin{cases} 2k_1(x - \pi), & x \le \pi \\ -k_2 \sin x, & x \gt \pi \end{cases}\)",
    r"then \(f'(\pi^-) = f'(\pi^+) = 0\)",
    r"\(f''(x) = \begin{cases} 2k_1, & x \le \pi \\ -k_2 \cos x, & x \gt \pi \end{cases}\)",
    r"then \(2k_1 = k_2\)",
    r"\(k_1 = \frac{1}{2}\)"))

q(3, "Sequences and Series",
  p(r"If \(3^{2\sin 2\alpha - 1}\), 14 and \(3^{4 - 2\sin 2\alpha}\) are the first three terms of an A.P. for some \(\alpha\), then the sixth term of this A.P. is"),
  opts("81", "65", "66", "78"),
  ["C"],
  p(r"a, b, c are in AP then",
    r"\(2b = a + c\)",
    r"\(28 = 3^{2\sin 2\theta - 1} + 3^{4 - 2\sin 2\theta}\)",
    r"Put \(3^{2\sin 2\theta} = x\)",
    r"\(28 = \frac{x}{3} + \frac{81}{x} \Rightarrow x^2 - 84x + 243 = 0\)",
    r"\((x - 3)(x - 81) = 0\)",
    r"\(3^{2\sin 2\theta} = 3\) or \(3^4\)",
    r"\(2\sin 2\theta = 1\) or 4",
    r"\(\sin 2\theta = \frac{1}{2}\)",
    r"terms are 1, 14, 27, ..... then \(T_6 = 1 + 5(13)\)",
    r"\(= 66\)"))

at(4)

q(4, "Inverse Trigonometric Functions",
  p(r"If S is the sum of the first 10 terms of the series \(\tan^{-1}\left(\frac{1}{3}\right) + \tan^{-1}\left(\frac{1}{7}\right) + \tan^{-1}\left(\frac{1}{13}\right) + \tan^{-1}\left(\frac{1}{21}\right) + \ldots\), then \(\tan(S)\) is equal to :"),
  opts(r"\(-\frac{6}{5}\)", r"\(\frac{5}{11}\)", r"\(\frac{5}{6}\)", r"\(\frac{10}{11}\)"),
  ["C"],
  p(r"\(S = \tan^{-1}\frac{1}{3} + \tan^{-1}\frac{1}{7} + \tan^{-1}\frac{1}{13} + \ldots\) up to 10 terms",
    r"\(S = \tan^{-1}\left(\frac{2 - 1}{1 + 1 \cdot 2}\right) + \tan^{-1}\left(\frac{3 - 2}{1 + 2 \cdot 3}\right) + \tan^{-1}\left(\frac{4 - 3}{1 + 3 \cdot 4}\right) + \ldots + \tan^{-1}\left(\frac{11 - 10}{1 + 11 \cdot 10}\right)\)",
    r"\(S = (\tan^{-1}2 - \tan^{-1}1) + (\tan^{-1}3 - \tan^{-1}2) + \ldots + (\tan^{-1}11 - \tan^{-1}10)\)",
    r"\(S = \tan^{-1}11 - \tan^{-1}1\)",
    r"\(S = \tan^{-1}(11) - \frac{\pi}{4}\)",
    r"\(\tan(S) = \frac{5}{6}\)"))

q(5, "Binomial Theorem",
  p(r"If \(2^{10} + 2^9 \cdot 3^1 + 2^8 \cdot 3^2 + \ldots + 2 \cdot 3^9 + 3^{10} = S - 2^{11}\) then S is equal to"),
  opts(r"\(3^{11}\)", r"\(2 \cdot 3^{11}\)", r"\(\frac{3^{11}}{2} + 2^{10}\)", r"\(3^{11} - 2^{12}\)"),
  ["A"],
  p(r"\(S' = 2^{10} + 2^9 \cdot 3 + 2^8 \cdot 3^2 + \ldots + 2 \cdot 3^9 + 3^{10}\)",
    r"G.P. \(\rightarrow a = 2^{10},\ r = \frac{3}{2},\ n = 11\)",
    r"\(S' = 2^{10} \cdot \frac{\left(\frac{3}{2}\right)^{11} - 1}{\frac{3}{2} - 1} = 2^{11}\left(\frac{3^{11}}{2^{11}} - 1\right)\)",
    r"\(= 3^{11} - 2^{11}\)"))

q(6, "Conic Sections",
  p(r"If the common tangent to the parabolas, \(y^2 = 4x\) and \(x^2 = 4y\) also touches the circle, \(x^2 + y^2 = c^2\), then c is equal to :"),
  opts(r"\(\frac{1}{\sqrt{2}}\)", r"\(\frac{1}{2\sqrt{2}}\)", r"\(\frac{1}{2}\)", r"\(\frac{1}{4}\)"),
  ["A"],
  p(r"\(y^2 = 4x\) & \(x^2 = 4y\)",
    r"any tangent of \(y^2 = 4x\) is \(y = mx + \frac{1}{m}\)",
    r"it also tangent for \(x^2 = 4y\)",
    r"\(\therefore \frac{1}{m} = -m^2 \Rightarrow m = -1\)",
    r"\(\therefore\) common tangent is \(y = -x - 1\), it also touches \(x^2 + y^2 = c^2\)",
    r"\(\therefore 1 = c^2 \cdot (1 + 1) \Rightarrow c^2 = \frac{1}{2}\)"),
  note="The printed working ends with c^2 = 1/2 (so c = 1/sqrt 2), which matches the answer option 1.")

at(5)

q(7, "Differential Equations",
  p(r"If \(y = y(x)\) is the solution of the differential equation \(\frac{5 + e^x}{2 + y}\frac{dy}{dx} + e^x = 0\) satisfying \(y(0) = 1\), then a value of \(y(\log_e 13)\) is :"),
  opts("-1", "0", "2", "1"),
  ["A"],
  p(r"Given \(\frac{dy}{2 + y} = \frac{-e^x dx}{5 + e^x}\)",
    r"\(\ell n(2 + y) = -\ell n(5 + e^x) + \ell nC\)",
    r"\(y = \frac{C}{5 + e^x} - 2\)",
    r"\(y(0) = 1\ \therefore C = 18\)",
    r"\(y = \frac{18}{5 + e^x} - 2\)",
    r"\(\therefore y(\log_e 13) = -1\)"))

q(8, "Integrals",
  p(r"If \(\int (e^{2x} + 2e^x - e^{-x} - 1)e^{(e^x + e^{-x})}dx = g(x)e^{(e^x + e^{-x})} + c\), where c is a constant of integration, then g(0) is equal to :"),
  opts("1", "e", r"\(e^2\)", "2"),
  ["D"],
  p(r"\(I = \int (e^{2x} + 2e^x - e^{-x} - 1)e^{(e^x + e^{-x})}dx\)",
    r"\(I = \int (e^{2x} + e^x - 1)e^{(e^x + e^{-x})}dx + \int (e^x - e^{-x})e^{e^x + e^{-x}}dx\)",
    r"\(I = \int (e^x + 1 - e^{-x})e^{e^x + e^{-x} + x}dx + e^{e^x + e^{-x}}\)",
    r"\(e^x + e^{-x} + x = u\)",
    r"\((e^x - e^{-x} + 1)dx = du\)",
    r"\(I = e^{e^x + e^{-x} + x} + e^{e^x + e^{-x}} = e^{e^x + e^{-x}}(e^x + 1)\)",
    r"then \(g(x) = e^x + 1\)",
    r"\(g(0) = 2\)"))

q(9, "Limits and Derivatives",
  p(r"If \(\alpha\) is the positive root of the equation, \(p(x) = x^2 - x - 2 = 0\), then \(\lim_{x \to \alpha^+} \frac{\sqrt{1 - \cos(p(x))}}{x + \alpha - 4}\) is equal to :"),
  opts(r"\(\frac{3}{2}\)", r"\(\frac{3}{\sqrt{2}}\)", r"\(\frac{1}{\sqrt{2}}\)", r"\(\frac{1}{2}\)"),
  ["B"],
  p(r"\(P(x) = 0\)",
    r"\(x^2 - x - 2 = 0\)",
    r"\((x - 2)(x + 1) = 0\)",
    r"\(x = 2, -1\ \therefore \alpha = 2\)",
    r"Now \(\lim_{x \to 2^+} \frac{\sqrt{1 - \cos(x^2 - x - 2)}}{x - 2} \Rightarrow \lim_{x \to 2^+} \frac{\sqrt{2\sin^2\left(\frac{x^2 - x - 2}{2}\right)}}{x - 2}\)",
    r"\(\Rightarrow \lim_{x \to 2^+} \frac{\sqrt{2}\left|\sin\left(\frac{x^2 - x - 2}{2}\right)\right|}{x - 2}\)",
    r"for \(x \to 2^+\), \(\frac{x^2 - x - 2}{2} \to 0^+\)",
    r"\(\lim_{x \to 2^+} \frac{\sqrt{2}\sin\left(\frac{x^2 - x - 2}{2}\right)}{\left(\frac{x^2 - x - 2}{2}\right)} \cdot \frac{\frac{x^2 - x - 2}{2}}{(x - 2)} \Rightarrow \lim_{x \to 2^+} \frac{1}{\sqrt{2}} \cdot \frac{(x - 2)(x + 1)}{(x - 2)} = \frac{3}{\sqrt{2}}\)"))

at(6)

q(10, "Conic Sections",
  p(r"If the co-ordinates of two points A and B are \((\sqrt{7}, 0)\) and \((-\sqrt{7}, 0)\) respectively and P is any point on the conic, \(9x^2 + 16y^2 = 144\), then PA + PB is equal to :"),
  opts("8", "16", "9", "6"),
  ["A"],
  p(r"For ellipse \(\frac{x^2}{16} + \frac{y^2}{9} = 1\), \(a = 4,\ b = 3,\ e = \sqrt{1 - \frac{9}{16}} = \frac{\sqrt{7}}{4}\)",
    "A and B are foci",
    r"then \(PA + PB = 2a = 2(4) = 8\)"))

q(11, "Complex Numbers and Quadratic Equations",
  p(r"The product of the roots of the equation \(9x^2 - 18|x| + 5 = 0\) is :"),
  opts(r"\(\frac{25}{81}\)", r"\(\frac{5}{27}\)", r"\(\frac{25}{9}\)", r"\(\frac{5}{9}\)"),
  ["A"],
  p(r"\(\therefore x^2 = |x|^2 = t\) let",
    r"\(9t^2 - 18t + 5 = 0\)",
    r"\((3t - 1)(3t - 5) = 0\)",
    r"\(|x| = \frac{1}{3}, \frac{5}{3}\)",
    r"product of roots \(= \frac{1}{3}\left(-\frac{1}{3}\right)\left(\frac{5}{3}\right)\left(\frac{-5}{3}\right) = \frac{25}{81}\)"))

q(12, "Vector Algebra",
  p(r"If the volume of a parallelopiped, whose conterminous edges are given by the vectors \(\vec{a} = \hat{i} + \hat{j} + n\hat{k}\), \(\vec{b} = 2\hat{i} + 4\hat{j} - n\hat{k}\) and \(\vec{c} = \hat{i} + n\hat{j} + 3\hat{k}\) \((n \ge 0)\), is 158 cu-units, then :"),
  opts(r"\(n = 7\)", r"\(n = 9\)", r"\(\vec{b} \cdot \vec{c} = 10\)", r"\(\vec{a} \cdot \vec{c} = 17\)"),
  ["C"],
  p(r"Volume of parallelepiped \(v = |[\vec{a}\ \vec{b}\ \vec{c}]|\)",
    r"\(v = \begin{vmatrix} 1 & 1 & n \\ 2 & 4 & -n \\ 1 & n & 3 \end{vmatrix} = \pm 158\)",
    r"\(1(12 + n^2) - 1(6 + n) + n(2n - 4) = \pm 158\)",
    r"\(3n^2 - 5n - 152 = 0\) or \(3n^2 - 5n + 164 = 0\) (\(D \lt 0\), no real roots)",
    r"\(n = 8, -\frac{19}{3} \Rightarrow n = 8\)",
    r"then \(\vec{b} \cdot \vec{c} = 2 + 4n - 3n = 10\)",
    r"\(\vec{a} \cdot \vec{c} = 1 + n + 3n = 33\)"))

at(7)

q(13, "Application of Derivatives",
  p(r"If the point P on the curve, \(4x^2 + 5y^2 = 20\) is farthest from the point Q(0, -4), then \(PQ^2\) is equal to :"),
  opts("29", "48", "21", "36"),
  ["D"],
  p(r"Equation \(\frac{x^2}{5} + \frac{y^2}{4} = 1\) then \(P(\sqrt{5}\cos\theta, 2\sin\theta)\)",
    r"\((PQ)^2 = 5\cos^2\theta + 4(\sin\theta + 2)^2 = \cos^2\theta + 16\sin\theta + 20 = -\sin^2\theta + 16\sin\theta + 21\)",
    r"\(= 85 - (\sin\theta - 8)^2\)",
    r"\(= (PQ)^2_{\max} = 85 - 49 = 36\), \(\because (\sin\theta - 8)^2 \in [49, 81]\)"))

q(14, "Three Dimensional Geometry",
  p(r"If (a, b, c) is the image of the point (1, 2, -3) in the line, \(\frac{x + 1}{2} = \frac{y - 3}{-2} = \frac{z}{-1}\), then a + b + c is equal to :"),
  opts("3", "-1", "2", "1"),
  ["C"],
  p(img(14, 7, (190, 620, 740, 870), "Point P(1, 2, -3) with the perpendicular from P meeting the line (x + 1)/2 = (y - 3)/(-2) = z/(-1) = r at the foot R, extended to the image point Q(a, b, c)"),
    r"\(R(-1 + 2r,\ 3 - 2r,\ -r)\)",
    r"dr's of PR are \((2 - 2r,\ -1 + 2r,\ -3 + r)\)",
    r"Then \(2(2 - 2r) + 2(1 - 2r) + 1(3 - r) = 0\)",
    r"\(9 - 9r = 0 \Rightarrow r = 1\)",
    r"\(R(1, 1, -1)\)",
    r"then \(a + 1 = 2,\ b + 2 = 2,\ c - 3 = -2\)",
    r"\(a = 1,\ b = 0,\ c = 1\)",
    r"\(\therefore a + b + c = 2\)"))

q(15, "Complex Numbers and Quadratic Equations",
  p(r"If the four complex numbers \(z, \bar{z}, \bar{z} - 2\mathrm{Re}(\bar{z})\) and \(z - 2\mathrm{Re}(z)\) represent the vertices of a square of side 4 units in the Argand plane, then \(|z|\) is equal to :"),
  opts("4", "2", r"\(4\sqrt{2}\)", r"\(2\sqrt{2}\)"),
  ["D"],
  p(img(15, 8, (160, 125, 600, 320), "Square ABCD in the Argand plane with A(z) bottom left, B(z conjugate) bottom right, C(z conjugate minus 2Re(z conjugate)) top right and D(z minus 2Re(z)) top left"),
    r"let \(z = x + iy\)",
    r"\(\therefore\) length of side = 4",
    r"then \(|z - \bar{z}| = 4\)",
    r"\(|2iy| = 4\)",
    r"\(|y| = 2\)",
    r"also \(|z - (z - 2\mathrm{Re}(z))| = 4\)",
    r"\(|2x| = 4 \Rightarrow |x| = 2\)",
    r"\(|z| = \sqrt{x^2 + y^2} = 2\sqrt{2}\)"))

at(8)

q(16, "Determinants",
  p(r"If the minimum and the maximum values of the function \(f : \left[\frac{\pi}{4}, \frac{\pi}{2}\right] \to \mathbb{R}\), defined by \(f(\theta) = \begin{vmatrix} -\sin^2\theta & -1 - \sin^2\theta & 1 \\ -\cos^2\theta & -1 - \cos^2\theta & 1 \\ 12 & 10 & -2 \end{vmatrix}\) are m and M respectively, then the ordered pair (m, M) is equal to :"),
  opts(r"\((-4, 4)\)", r"\((0, 2\sqrt{2})\)", r"\((-4, 0)\)", r"\((0, 4)\)"),
  ["C"],
  p(r"\(C_2 \to C_2 - C_1\)",
    r"\(f(\theta) = \begin{vmatrix} -\sin^2\theta & -1 & 1 \\ -\cos^2\theta & -1 & 1 \\ 12 & -2 & -2 \end{vmatrix} = 4(\cos^2\theta - \sin^2\theta) = 4\cos 2\theta,\ \theta \in \left[\frac{\pi}{4}, \frac{\pi}{2}\right]\)",
    r"\(f(\theta)_{\max} = M = 0\)",
    r"\(f(\theta)_{\min} = m = -4\)"))

q(17, "Sets",
  p(r"The negation of the Boolean expression \(x \leftrightarrow \sim y\) is equivalent to :"),
  opts(r"\((\sim x \wedge y) \vee (\sim x \wedge \sim y)\)", r"\((x \wedge y) \vee (\sim x \wedge \sim y)\)",
       r"\((x \wedge \sim y) \vee (\sim x \wedge y)\)", r"\((x \wedge y) \wedge (\sim x \vee \sim y)\)"),
  ["B"],
  p(r"Negation of \(x \leftrightarrow \sim y\)",
    r"\(\equiv \sim(x \leftrightarrow \sim y)\)",
    r"\(\equiv x \leftrightarrow \sim(\sim y)\)",
    r"\(\equiv x \leftrightarrow y\)",
    r"\(\equiv (x \wedge y) \vee (\sim x \wedge \sim y)\)"),
  note="Chapter 'Mathematical Reasoning' is not in the taxonomy; filed under Sets.")

at(9)

q(18, "Matrices",
  p(r"Let \(\lambda \in R\). The system of linear equations",
    r"\(2x_1 - 4x_2 + \lambda x_3 = 1\)",
    r"\(x_1 - 6x_2 + x_3 = 2\)",
    r"\(\lambda x_1 - 10x_2 + 4x_3 = 3\)",
    r"is inconsistent for :"),
  opts(r"every value of \(\lambda\)", r"exactly two values of \(\lambda\)", r"exactly one positive value of \(\lambda\)", r"exactly one negative value of \(\lambda\)"),
  ["D"],
  p(r"Here \(D = \begin{vmatrix} 2 & -4 & \lambda \\ 1 & -6 & 1 \\ \lambda & -10 & 4 \end{vmatrix} = (\lambda - 3)(3\lambda + 2)\)",
    r"\(D = 0 \Rightarrow \lambda = 3, -\frac{2}{3}\)",
    r"\(D_1 = \begin{vmatrix} 1 & -4 & \lambda \\ 2 & -6 & 1 \\ 3 & -10 & 4 \end{vmatrix} = 2(3 - \lambda)\)",
    r"For \(\lambda = -\frac{2}{3}\), \(D_1 \ne 0\)"))

q(19, "Statistics",
  p(r"The mean and variance of 7 observations are 8 and 16, respectively. If five observation are 2, 4, 10, 12, 14 then the absolute difference of the remaining two observations is :"),
  opts("1", "2", "3", "4"),
  ["B"],
  p(r"\(\bar{x} = \frac{2 + 4 + 10 + 12 + 14 + x + y}{7} = 8 \Rightarrow 42 + x + y = 56 \Rightarrow x + y = 14\)",
    r"\(\sigma^2 = \frac{\sum x_i^2}{n} - \left(\frac{\sum x_i}{n}\right)^2\)",
    r"\(16 = \frac{4 + 16 + 100 + 144 + 196 + x^2 + y^2}{7} - (8)^2\)",
    r"\(\Rightarrow 16 + 64 = \frac{460 + x^2 + y^2}{7}\)",
    r"\(\Rightarrow 560 = 460 + x^2 + y^2 \Rightarrow x^2 + y^2 = 100\) .....(2) \(\Rightarrow xy = 48\)",
    r"\((x - y)^2 = (x + y)^2 - 4xy = 4\)",
    r"\(|x - y| = 2\)"))

at(10)

q(20, "Integrals",
  p(r"The value of \(\int_{-\pi/2}^{\pi/2} \frac{1}{1 + e^{\sin x}}dx\) is :"),
  opts(r"\(\frac{\pi}{4}\)", r"\(\frac{\pi}{2}\)", r"\(\frac{3\pi}{2}\)", r"\(\pi\)"),
  ["B"],
  p(r"\(I = \int_{-\pi/2}^{\pi/2} \frac{1}{1 + e^{\sin x}}dx\)",
    r"\(I = \int_{-\pi/2}^{\pi/2} \frac{e^{\sin x}}{1 + e^{\sin x}}dx\)  (replace \(x \to (a + b - x)\), using \(\int_a^b f(x)dx = \int_a^b f(a + b - x)dx\))",
    r"\(2I = \int_{-\pi/2}^{\pi/2} 1\,dx \Rightarrow I = \frac{1}{2}\int_{-\pi/2}^{\pi/2} dx\)",
    r"\(I = \frac{1}{2}[x]_{-\pi/2}^{\pi/2} \Rightarrow I = \frac{\pi}{2}\)"),
  note="The printed working writes the replacement as x -> (a + b + x) and the limits of the property as a to c; both are typos for a + b - x and a to b.")

q(21, "Permutations and Combinations",
  p(r"The number of words, with or without meaning, that can be formed by taking 4 letters at a time from the letters of the word 'SYLLABUS' such that two letters are distinct and two letters are alike, is ________."),
  [],
  {"value": 240, "tolerance": 0},
  p("SYLLABUS",
    "S-2, L-2, A, B, Y, U",
    r"Required \(= {}^2C_1 \cdot {}^5C_2 \cdot \frac{4!}{2!} = 2 \cdot 10 \cdot \frac{24}{2} = 240\)"))

at(11)

q(22, "Binomial Theorem",
  p(r"The natural number m, for which the coefficient of x in the binomial expansion of \(\left(x^m + \frac{1}{x^2}\right)^{22}\) is 1540, is ________."),
  [],
  {"value": 13, "tolerance": 0},
  p(r"\(T_{r+1} = {}^{22}C_r (x^m)^{22 - r} x^{-2r}\)",
    r"\(T_{r+1} = {}^{22}C_r\, x^{m(22 - r) - 2r}\)",
    r"\(22m - mr - 2r = 1\)",
    r"\(22m - 1 = r(m + 2)\)",
    r"\(r = \frac{22m - 1}{m + 2}\)",
    r"\(r = \frac{22m + 44 - 45}{m + 2}\)",
    r"\(r = 22 - \frac{3 \cdot 3 \cdot 5}{m + 2}\)",
    "so possible value of m = 1, 3, 7, 13, 43",
    r"but \({}^{20}C_r = 1540\)",
    "only possible condition is m = 13"),
  note="The printed working says 20Cr = 1540; the coefficient is 22Cr (22C19 = 1540 for m = 13). The answer is unaffected.")

q(23, "Straight Lines",
  p(r"If the line, \(2x - y + 3 = 0\) is at a distance \(\frac{1}{\sqrt{5}}\) and \(\frac{2}{\sqrt{5}}\) from the lines \(4x - 2y + \alpha = 0\) and \(6x - 3y + \beta = 0\), respectively, then the sum of all possible values of \(\alpha\) and \(\beta\) is ________."),
  [],
  {"value": 30, "tolerance": 0},
  p(r"\(2x - y + 3 = 0\) .....(i)",
    r"\(4x - 2y + \alpha = 0 \Rightarrow 2x - y + \frac{\alpha}{2} = 0\) ...... (ii)",
    r"\(6x - 3y + \beta = 0 \Rightarrow 2x - y + \frac{\beta}{3} = 0\) ...... (iii)",
    r"\(d_1 = \frac{\left|\frac{\alpha}{2} - 3\right|}{\sqrt{2^2 + 1^2}} = \frac{1}{\sqrt{5}} \Rightarrow |\alpha - 6| = 2 \Rightarrow \alpha - 6 = 2, -2 \Rightarrow \alpha = 8, 4\)",
    r"\(d_2 = \frac{\left|\frac{\beta}{3} - 3\right|}{\sqrt{2^2 + 1^2}} = \frac{2}{\sqrt{5}} \Rightarrow |\beta - 9| = 6 \Rightarrow \beta - 9 = 6, -6 \Rightarrow \beta = 15, 3\)",
    r"Sum of all values of \(\alpha\) and \(\beta\) = 30."))

q(24, "Continuity and Differentiability",
  p(r"Let \(f(x) = x \cdot \left[\frac{x}{2}\right]\), for \(-10 \lt x \lt 10\), where [t] denotes the greatest integer function. Then the number of points of discontinuity of f is equal to ________."),
  [],
  {"value": 8, "tolerance": 0},
  p(r"\(-5 \lt \frac{x}{2} \lt 5\)",
    r"\(\Rightarrow \left[\frac{x}{2}\right] = -5, -4, -3, -2, -1, 0, 1, 2, 3, 4\)",
    r"Hence, function is discontinues at \(= -4, -3, -2, -1, 1, 2, 3, 4\)",
    "Number of values is 8."))

at(12)

q(25, "Probability",
  p(r"Four fair dice are thrown independently 27 times. Then the expected number of times, at least two dice show up a three or a five, is ________."),
  [],
  {"value": 11, "tolerance": 0},
  p(r"P(at least 2 show 3 or 5) \(= {}^4C_2 \left(\frac{2}{6}\right)^2\left(\frac{4}{6}\right)^2 + {}^4C_3\left(\frac{2}{6}\right)^3\left(\frac{4}{6}\right) + {}^4C_4\left(\frac{2}{6}\right)^4\)",
    r"\(= \frac{384 + 128 + 16}{6^4} = \frac{11}{27}\)",
    r"\(n = 27\)",
    r"\(\therefore\) expectation of number of times \(= np\)",
    r"\(= 27 \cdot \frac{11}{27} = 11\)"))

paper.save()
