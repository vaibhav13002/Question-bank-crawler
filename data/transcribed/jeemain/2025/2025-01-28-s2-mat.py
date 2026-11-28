"""28 Jan 2025 Shift 2, Maths (Q1-Q25), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2025-01-28-s2-mat")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(1, "Three Dimensional Geometry",
  p(r"The square of the distance of the point \(\left(\frac{15}{7}, \frac{32}{7}, 7\right)\) from the line, \(\frac{x+1}{3} = \frac{y+3}{5} = \frac{z+5}{7}\) in the direction of the vector, \(\hat{i} + 4\hat{j} + 7\hat{k}\) is:"),
  opts("66", "54", "41", "44"),
  ["A"],
  p(r"Point on line (given) is, \(Q(3\lambda - 1, 5\lambda - 3, 7\lambda - 5)\)",
    r"Now, d.r. of PQ where, \(P\left(\frac{15}{7}, \frac{32}{7}, 7\right)\)",
    r"\(\Rightarrow 3\lambda - 1 - \frac{15}{7},\ 5\lambda - 3 - \frac{32}{7},\ 7\lambda - 5 - 7\)",
    r"\(\Rightarrow \frac{3\lambda - \frac{22}{7}}{1} = \frac{5\lambda - \frac{53}{7}}{4} = \frac{7\lambda - 12}{7}\)",
    r"\(\Rightarrow 12\lambda - \frac{88}{7} = 5\lambda - \frac{53}{7}\) and \(35\lambda - 53 = 28\lambda - 48\)",
    r"\(\Rightarrow 7\lambda = \frac{35}{7}\) and \(7\lambda = 5\)",
    r"\(\Rightarrow \lambda = \frac{5}{7}\) and \(\lambda = \frac{5}{7}\)",
    r"So, \(Q\left(\frac{8}{7}, \frac{4}{7}, 0\right)\)",
    r"So, \(PQ^2 = \left(\frac{7}{7}\right)^2 + \left(\frac{28}{7}\right)^2 + (7)^2\)",
    r"\(= 1 + 16 + 49 = 66\)"))

q(2, "Conic Sections",
  p(r"If A and B are the points of intersection of the circle, \(x^2 + y^2 - 8x = 0\) and the hyperbola \(\frac{x^2}{9} - \frac{y^2}{4} = 1\) and a point P moves on the line, \(2x - 3y + 4 = 0\), then the centroid of the \(\Delta PAB\) lies on the line:"),
  opts(r"\(6x - 9y = 20\)", r"\(4x - 9y = 12\)", r"\(9x - 9y = 32\)", r"\(x + 9y = 36\)"),
  ["A"],
  p(r"Hyperbola, \(\frac{x^2}{9} - \frac{y^2}{4} = 1\) .......(1)",
    r"Circle, \(x^2 + y^2 - 8x = 0\) .......(2)",
    r"Put, \(y^2 = 8x - x^2\) in (1)",
    r"\(\frac{x^2}{9} - \frac{8x - x^2}{4} = 1\)",
    r"\(4x^2 - 72x + 9x^2 - 36 = 0\)",
    r"\(\Rightarrow 13x^2 - 72x - 36 = 0\)",
    r"\(\Rightarrow (13x + 6)(x - 6) = 0\)",
    r"\(\Rightarrow x = -\frac{6}{13},\ x = 6\)",
    r"\(x = -\frac{6}{13}\) is rejected.",
    r"Put, \(x = 6\) in (1)",
    r"\(\frac{36}{9} - \frac{y^2}{4} = 1\)",
    r"\(y = \pm 2\sqrt{3}\)",
    r"Let, \(P(\alpha, \beta)\)",
    r"\(2\alpha - 3\beta + 4 = 0\)",
    r"Now, Centroid (h, k)",
    r"\(h = \frac{6 + 6 + \alpha}{3}\)",
    r"\(k = \frac{2\sqrt{3} - 2\sqrt{3} + \beta}{3}\)",
    r"\(\alpha = 3h - 12,\ \beta = 3k\)",
    r"Locus, \(6x - 24 - 9y + 4 = 0\)",
    r"So, \(6x - 9y - 20 = 0\)"))

at(3)

q(3, "Binomial Theorem",
  p(r"Let the coefficients of three consecutive terms \(T_r\), \(T_{r+1}\) and \(T_{r+2}\) in the binomial expansion of \((a + b)^{12}\) be in the G.P. and let p be the number of all possible values of r. Let q be the sum of all rational terms in the binomial expansion of \(\left(\sqrt[4]{3} + \sqrt[3]{4}\right)^{12}\). Then, p + q is equal to:"),
  opts("299", "283", "287", "295"),
  ["B"],
  p(r"\({}^nC_{r-1}, {}^nC_r, {}^nC_{r+1} \rightarrow\) G.P.",
    r"n = 12",
    r"\(\frac{{}^{12}C_{r-1}}{{}^{12}C_r} = \frac{{}^{12}C_r}{{}^{12}C_{r+1}}\)",
    r"\(\frac{r}{13 - r} = \frac{r + 1}{12 - r} \Rightarrow 12r - r^2 = 13r + 13 - r^2 - r\)",
    r"\(-r = 13 - r \Rightarrow 13 = 0\) (not possible)",
    r"p = 0",
    r"Now \(\left(3^{\frac{1}{4}} + 4^{\frac{1}{3}}\right)^{12} = {}^{12}C_0\left(3^{\frac{1}{4}}\right)^{12}\left(4^{\frac{1}{3}}\right)^{0} + {}^{12}C_{12}\left(3^{\frac{1}{4}}\right)^{0}\left(4^{\frac{1}{3}}\right)^{12}\)",
    r"\(= 3^3 + 4^4 = 27 + 256\)",
    r"\(= 283 = q\)",
    r"\(p + q = 283\)"))

q(4, "Integrals",
  p(r"If, \(f(x) = \int \frac{1}{x^{1/4}(1 + x^{1/4})}dx\), \(f(0) = -6\), then, f(1) is equal to:"),
  opts(r"\(4(\log_e 2 - 2)\)", r"\(4(\log_e 2 + 2)\)", r"\(\log_e 2 + 2\)", r"\(2 - \log_e 2\)"),
  ["A"],
  p(r"let \(x^{1/4} = t\)",
    r"\(x = t^4\)",
    r"\(dx = 4t^3\,dt\)",
    r"\(4\int\frac{t^3\,dt}{t(t + 1)}\)",
    r"\(= 4\int\frac{t^2\,dt}{(t + 1)}\)",
    r"\(= 4\int\left(\frac{t^2 - 1}{t + 1} + \frac{1}{t + 1}\right)dt\)",
    r"\(= 4\left(\int(t - 1)dt + \int\frac{1}{t + 1}dt\right)\)",
    r"\(f(t) = 4\left(\frac{t^2}{2} - t + \log(t + 1)\right) + C\)",
    r"\(f(x) = 2x^{1/2} - 4x^{1/4} + 4\log(x^{1/4} + 1) + C\)",
    r"\(f(0) = -6\)",
    r"\(C = -6\)",
    r"\(f(1) = 2 - 4 + 4\log 2 - 6 = 4\log 2 - 8\)",
    r"\(= 4(\log 2 - 2)\)"))

at(4)

q(5, "Integrals",
  p(r"Let 'f' be a real valued continuous function defined on the positive real axis such that \(g(x) = \int_0^x t\,f(t)\,dt\). If \(g(x^3) = x^6 + x^7\), then value of \(\sum_{r=1}^{15} f(r^3)\) is:"),
  opts("310", "340", "320", "270"),
  ["A"],
  p(r"\(g(x) = \int_0^x t\,f(t)\,dt\)",
    r"\(g'(x) = x\,f(x)\)",
    r"\(f(x) = \frac{g'(x)}{x}\)",
    r"Now, \(g(x^3) = x^6 + x^7\)",
    r"\(g(x) = x^2 + x^{7/3}\)",
    r"\(g'(x) = 2x + \frac{7}{3}x^{4/3}\)",
    r"Now, \(f(x) = 2 + \frac{7}{3}x^{1/3}\)",
    r"Now, \(\sum_{r=1}^{15} f(r^3) = \sum_{r=1}^{15}\left(2 + \frac{7}{3}r\right)\)",
    r"\(= 2 \times 15 + \frac{7}{3} \times \frac{15 \times 16}{2}\)",
    r"\(= 30 + 280 = 310\)"))

at(5)

q(6, "Probability",
  p(r"Bag \(B_1\) contains 6 white and 4 blue balls, Bag \(B_2\) contains 4 white and 6 blue balls and Bag \(B_3\) contains 5 white and 5 blue balls. One of the bags is selected at random and a ball is drawn from it. If the ball is white, then the probability, that the ball is drawn from the Bag \(B_2\) is:"),
  opts(r"\(\frac{4}{15}\)", r"\(\frac{2}{5}\)", r"\(\frac{2}{3}\)", r"\(\frac{1}{3}\)"),
  ["A"],
  p(img(6, 5, (185, 340, 440, 432), "bags B1 (6 W, 4 B), B2 (4 W, 6 B) and B3 (5 W, 5 B)"),
    "Probability:- First select bag and then select Ball",
    r"\(\frac{\frac{1}{3} \times \frac{4}{10}}{\frac{1}{3} \times \frac{4}{10} + \frac{1}{3} \times \frac{6}{10} + \frac{1}{3} \times \frac{5}{10}}\) \(\left(\frac{\text{favourable event}}{\text{total event}}\right)\)",
    r"\(= \frac{4}{4 + 6 + 5} = \frac{4}{15}\)"))

q(7, "Application of Integrals",
  p(r"The area of the region bounded by the curves, \(x(1 + y^2) = 1\) and \(y^2 = 2x\) is:"),
  opts(r"\(\frac{\pi}{2} - \frac{1}{3}\)", r"\(2\left(\frac{\pi}{2} - \frac{1}{3}\right)\)", r"\(\frac{1}{2}\left(\frac{\pi}{2} - \frac{1}{3}\right)\)", r"\(\frac{\pi}{4} - \frac{1}{3}\)"),
  ["A"],
  p(r"\(x(1 + y^2) = 1\) & \(y^2 = 2x\)",
    "for point of intersection",
    r"\(x(1 + 2x) = 1\)",
    r"\(2x^2 + x - 1 = 0\)",
    r"\(2x^2 + 2x - x - 1 = 0\)",
    r"\((2x - 1)(x + 1) = 0\)",
    r"\(x = \frac{1}{2}, -1\)",
    img(7, 5, (420, 795, 760, 1125), "curves x(1 + y²) = 1 and y² = 2x meeting at y = ±1 (x = 1/2); the curve x(1 + y²) = 1 crosses the x-axis at (1, 0)"),
    r"\(A = 2\int_0^1\left(\frac{1}{1 + y^2} - \frac{y^2}{2}\right)dy\)",
    r"\(= 2\left[\tan^{-1}y - \frac{y^3}{6}\right]_0^1\)",
    r"\(= 2\left[\frac{\pi}{4} - \frac{1}{6} - 0 + 0\right] = \frac{\pi}{2} - \frac{1}{3}\)"))

q(8, "Conic Sections",
  p(r"If the midpoint of a chord of the ellipse, \(\frac{x^2}{9} + \frac{y^2}{4} = 1\) is \(\left(\sqrt{2}, \frac{4}{3}\right)\) and the length of the chord is, \(\frac{2\sqrt{\alpha}}{3}\) then \(\alpha\) is:"),
  opts("22", "26", "20", "18"),
  ["A"],
  p(img(8, 6, (185, 140, 485, 352), "ellipse through (3, 0) and (0, 2) with a chord from (x1, y1) to (x2, y2)"),
    r"\(\frac{x^2}{9} + \frac{y^2}{4} = 1\) ............(1)",
    r"\(T = S_1\)",
    r"\(\frac{xx_1}{9} + \frac{yy_1}{4} = \frac{2}{9} + \frac{4}{9}\)",
    r"\(\frac{x\sqrt{2}}{9} + \frac{y}{3} = \frac{2}{3}\)",
    r"\(x\sqrt{2} + 3y = 6\) ............(2)",
    r"\((x_1, y_1)\) and \((x_2, y_2)\) both satisfy the equation",
    r"\(x_1\sqrt{2} + 3y_1 = 6\)",
    r"\(x_2\sqrt{2} + 3y_2 = 6\)",
    "Subtracting both equations",
    r"\(\sqrt{2}(x_1 - x_2) + 3(y_1 - y_2) = 0\)",
    r"\((x_1 - x_2) = \frac{-3}{\sqrt{2}}(y_1 - y_2)\) ............(3)",
    "Value of x from (2) in (1) in terms of y",
    r"\(\frac{\left(\frac{6 - 3y}{\sqrt{2}}\right)^2}{9} + \frac{y^2}{4} = 1\)",
    r"\(2(y - 2)^2 + y^2 = 4\)",
    r"\(3y^2 - 8y + 4 = 0\)",
    r"\((y - 2)(3y - 2) = 0\)",
    r"\(y = 2, \frac{2}{3}\)",
    r"\(|y_1 - y_2| = \left|2 - \frac{2}{3}\right| = \frac{4}{3}\)",
    "Length of the chord is distance between both points.",
    "Distance formula",
    r"\(\sqrt{(x_2 - x_1)^2 + (y_2 - y_1)^2}\)",
    r"put the value of \(x_2 - x_1\) from equation (3)",
    r"Length of chord \(= |y_2 - y_1|\sqrt{\frac{11}{2}} = \frac{4}{3}\sqrt{\frac{11}{2}} = \frac{2\sqrt{22}}{3}\)",
    r"\(\alpha = 22\)"))

at(7)

q(9, "Inverse Trigonometric Functions",
  p(r"Let [x] denote the greatest integer less than or equal to 'x'. Then the domain of, \(f(x) = \sec^{-1}(2[x] + 1)\) is:"),
  opts(r"\((-\infty, \infty) - \left\lbrace 0 \right\rbrace\)", r"\((-\infty, \infty)\)", r"\((-\infty, -1] \cup [0, \infty)\)", r"\((-\infty, -1] \cup [1, \infty)\)"),
  ["B"],
  p(r"\(\sec^{-1}(2[x] + 1)\)",
    r"\(2[x] + 1 \ge 1\) or \(2[x] + 1 \le -1\)",
    r"\(2[x] \ge 0\) or \(2[x] \le -2\)",
    r"\(x \in [0, \infty)\) or \(x \in (-\infty, 0)\)",
    r"\(x \in (-\infty, \infty)\)",
    r"\(D_f \in \mathbb{R}\)"))

q(10, "Vector Algebra",
  p(r"If the components of \(\vec{a} = \alpha\hat{i} + \beta\hat{j} + \gamma\hat{k}\) along and perpendicular to \(\vec{b} = 3\hat{i} + \hat{j} - \hat{k}\) respectively are, \(\frac{16}{11}(3\hat{i} + \hat{j} - \hat{k})\) and \(\frac{1}{11}(-4\hat{i} - 5\hat{j} - 17\hat{k})\), then \(\alpha^2 + \beta^2 + \gamma^2\) is equal to:"),
  opts("23", "16", "18", "26"),
  ["D"],
  p(r"\(\vec{a} = \frac{16}{11}(3\hat{i} + \hat{j} - \hat{k}) + \frac{1}{11}(-4\hat{i} - 5\hat{j} - 17\hat{k})\)",
    r"\(= \frac{44\hat{i}}{11} + \hat{j} - \frac{33\hat{k}}{11}\)",
    r"\(\alpha^2 + \beta^2 + \gamma^2 = \frac{1936 + 121 + 1089}{121} = \frac{3146}{121} = 26\)"))

q(11, "Matrices",
  p(r"Let \(A = \begin{bmatrix} \frac{1}{\sqrt{2}} & -2 \\ 0 & 1 \end{bmatrix}\) and \(P = \begin{bmatrix} \cos\theta & -\sin\theta \\ \sin\theta & \cos\theta \end{bmatrix}\), \(\theta > 0\). If \(B = PAP^T\), \(C = P^TB^{10}P\) and the sum of the diagonal elements of C is \(\frac{m}{n}\), where gcd(m, n) = 1, then m + n is:"),
  opts("127", "65", "2049", "258"),
  ["B"],
  p(r"\(P = \begin{bmatrix} \cos\theta & -\sin\theta \\ \sin\theta & \cos\theta \end{bmatrix}\), \(P^T = \begin{bmatrix} \cos\theta & \sin\theta \\ -\sin\theta & \cos\theta \end{bmatrix}\)",
    r"\(PP^T = \begin{bmatrix} 1 & 0 \\ 0 & 1 \end{bmatrix} = I = P^TP\)",
    r"\(C = (P^TBP)^{10}\)",
    r"\(= (P^TPAP^TP)^{10}\)",
    r"\(= (IAI)^{10}\)",
    r"\(C = A^{10}\)",
    r"\(A^2 = \begin{bmatrix} \frac{1}{\sqrt{2}} & -2 \\ 0 & 1 \end{bmatrix}\begin{bmatrix} \frac{1}{\sqrt{2}} & -2 \\ 0 & 1 \end{bmatrix} = \begin{bmatrix} \left(\frac{1}{\sqrt{2}}\right)^2 & -\sqrt{2} - 2 \\ 0 & 1 \end{bmatrix}\)",
    r"\(A^3 = \begin{bmatrix} \left(\frac{1}{\sqrt{2}}\right)^3 & \cdots \\ 0 & 1 \end{bmatrix}\)",
    r"from pattern \(\text{tr}(A^n) = \left(\frac{1}{\sqrt{2}}\right)^n + 1\)",
    r"\(\text{tr}(A^{10}) = \left(\frac{1}{\sqrt{2}}\right)^{10} + 1\)",
    r"\(\text{tr}(C) = \text{tr}(A^{10}) = \frac{1}{32} + 1\)",
    r"\(\frac{m}{n} = \frac{33}{32}\)",
    r"\(m + n = 65\)"))

at(8)

q(12, "Trigonometric Functions",
  p(r"If \(\sum_{r=1}^{13}\left\lbrace\frac{1}{\sin\left(\frac{\pi}{4} + (r - 1)\frac{\pi}{6}\right)\sin\left(\frac{\pi}{4} + \frac{r\pi}{6}\right)}\right\rbrace = a\sqrt{3} + b\), \(a, b \in \mathbb{Z}\), then \(a^2 + b^2\) is equal to:"),
  opts("10", "2", "8", "4"),
  ["C"],
  p(r"\(\sum_{k=1}^{13}\frac{\sin\left[\left(\frac{\pi}{4} + \frac{k\pi}{6}\right) - \left(\frac{\pi}{4} + (k - 1)\frac{\pi}{6}\right)\right]}{\sin\frac{\pi}{6}\left(\sin\left(\frac{\pi}{4} + \frac{k\pi}{6}\right)\sin\left(\frac{\pi}{4} + (k - 1)\frac{\pi}{6}\right)\right)} = 2\sum_{k=1}^{13}\left(\cot\left(\frac{\pi}{4} + (k - 1)\frac{\pi}{6}\right) - \cot\left(\frac{\pi}{4} + \frac{k\pi}{6}\right)\right)\)",
    r"\(= 2\left(\cot\frac{\pi}{4} - \cot\left(\frac{\pi}{4} + \frac{13\pi}{6}\right)\right) = 2\left(1 - \cot\left(\frac{29\pi}{12}\right)\right) = 2\left(1 - \cot\left(\frac{5\pi}{12}\right)\right) = 2(1 - (2 - \sqrt{3})) = 2(-1 + \sqrt{3})\)",
    r"\(= 2(\sqrt{3} - 1)\)",
    r"\(= 2\sqrt{3} - 2 = a\sqrt{3} - b\)",
    r"a = 2, b = 2",
    r"\(a^2 + b^2 = 4 + 4 = 8\)"))

q(13, "Integrals",
  p(r"Let, \(f : \mathbb{R} \rightarrow \mathbb{R}\) be a twice differentiable function such that, f(2) = 1. If F(x) = x f(x) for all \(x \in \mathbb{R}\), \(\int_0^2 xF'(x)\,dx = 6\) and \(\int_0^2 x^2F''(x)\,dx = 40\), then \(F'(2) + \int_0^2 F(x)\,dx\) is equal to:"),
  opts("13", "15", "9", "11"),
  ["D"],
  p(r"\(\int_0^2 xF'(x)\,dx = 6\)",
    r"\(\left(xF(x)\right)_0^2 - \int_0^2 F(x)\,dx = 6\)",
    r"\(2F(2) - 0 - \int_0^2 F(x)\,dx = 6\)",
    r"\(2 \times 1 - \int_0^2 F(x)\,dx = 6\)",
    r"\(\int_0^2 F(x)\,dx = -2\) ...... (i)",
    r"and \(\int_0^2 x^2F''(x)\,dx = 40\)",
    r"\(\left(x^2F'(x)\right)_0^2 - \int_0^2 2xF'(x)\,dx = 40\)",
    r"\(4F'(2) - 0 - 2 \times 6 = 40\)",
    r"\(\Rightarrow F'(2) = 13\)",
    r"Hence, \(F'(2) + \int_0^2 F(x)\,dx\)",
    r"\(= 13 - (2) = 11\)"),
  note="The source's working writes 2 × 1 for 2F(2), which would give −4; since F(2) = 2f(2) = 2, it should be 2 × 2, giving the −2 the source then uses. The answer 11 is right.")

at(9)

q(14, "Straight Lines",
  p(r"Let A, B, C be three points in xy-plane, whose position vector are given by \(\sqrt{3}\hat{i} + \hat{j}\), \(\hat{i} + \sqrt{3}\hat{j}\) and \(a\hat{i} + (1 - a)\hat{j}\) respectively w.r.t. the origin O. If the distance of the point C from the line bisecting the angle between the vectors, \(\overrightarrow{OA}\) and \(\overrightarrow{OB}\) is \(\frac{9}{\sqrt{2}}\), then the sum of all the possible values of 'a' is:"),
  opts("2", "0", "1", r"\(\frac{9}{2}\)"),
  ["C"],
  p(img(14, 9, (175, 780, 535, 1028), "O with A(1, √3, 0) at 60° and B(√3, 1, 0) at 30° to the x-axis, bisector y = x at 15° from each"),
    r"A \((1, \sqrt{3}, 0)\)  B – \((\sqrt{3}, 1, 0)\)",
    r"Angle bisector \(\equiv y = x\)",
    r"\(\Rightarrow y - x = 0\)",
    r"distance of point C(a, 1 – a, 0) from line y – x = 0 is \(\frac{9}{\sqrt{2}}\)",
    r"\(\left|\frac{1 - a - a}{\sqrt{2}}\right| = \frac{9}{\sqrt{2}}\)",
    r"\(|1 - 2a| = 9\)",
    r"\(1 - 2a = \pm 9 \Rightarrow a = 5\) & \(a = -4\)",
    "sum = 1"))

at(10)

q(15, "Relations and Functions",
  p(r"Let, \(f : \mathbb{R} - \left\lbrace 0 \right\rbrace \rightarrow (-\infty, 1)\) be a polynomial of degree 2, satisfying, \(f(x)f\left(\frac{1}{x}\right) = f(x) + f\left(\frac{1}{x}\right)\). If f(K) = –2K, then the sum of squares of all possible values of K is:"),
  opts("9", "1", "7", "6"),
  ["D"],
  p(r"Here, \(f(x) = 1 \pm x^2\)",
    r"But, \(1 + x^2\) is rejected, as co-domain is \((-\infty, 1)\)",
    r"Now, \(f(K) = 1 - K^2\)",
    r"\(f(K) = -2K\)",
    r"\(1 - K^2 = -2K\)",
    r"\(K^2 - 2K - 1 = 0\)",
    r"\(\alpha^2 + \beta^2 = 4 - 2 \times (-1) = 6\)"))

q(16, "Complex Numbers and Quadratic Equations",
  p(r"If, \(\alpha + i\beta\) and \(\gamma + i\delta\) are the roots of, \(x^2 - (3 - 2i)x - (2i - 2) = 0\), \(i = \sqrt{-1}\) then, \(\alpha\gamma + \beta\delta\) is equal to:"),
  opts("2", "–2", "–6", "6"),
  ["A"],
  p(r"\(x^2 - (3 - 2i)x - (2i - 2) = 0\)",
    r"\(x = \frac{(3 - 2i) \pm \sqrt{(3 - 2i)^2 + 4 \times 1(2i - 2)}}{2}\)",
    r"\(= \frac{(3 - 2i) \pm \sqrt{9 + 4i^2 - 12i + 8i - 8}}{2}\)",
    r"\(= \frac{(3 - 2i) \pm \sqrt{-3 - 4i}}{2}\)",
    r"\(= \frac{(3 - 2i) \pm \sqrt{(1 - 2i)^2}}{2}\)",
    r"\(= \frac{3 - 2i + 1 - 2i}{2}, \frac{3 - 2i - 1 + 2i}{2} = \frac{4 - 4i}{2}, \frac{2}{2}\)",
    r"\(\alpha + i\beta = 2 - 2i\), \(\gamma + i\delta = 1\)",
    "by comparing",
    r"\(\alpha = 2\), \(\gamma = 1\)",
    r"\(\beta = -2\), \(\delta = 0\)",
    r"\(\alpha\gamma + \beta\delta\)",
    r"\(2 \times 1 + 0 = 2\)"))

q(17, "Straight Lines",
  p("Two equal sides of an isosceles triangle are along, –x + 2y = 4 and x + y = 4. If 'm' is the slope of its third side, then the sum of all possible distinct values of 'm' is:"),
  opts("–6", r"\(-2\sqrt{10}\)", "12", "6"),
  ["D"],
  p("Slope of third side is angle bisectors.",
    "So angle bisector parallel to lines (–x + 2y)(x + y) is",
    r"\(\frac{x^2 - y^2}{-1 - 2} = \frac{xy}{\frac{1}{2}}\)",
    r"\(x^2 - y^2 + 6xy = 0\)",
    r"\(m_1 + m_2 = \frac{-2h}{b} = 6\)"))

at(11)

q(18, "Sequences and Series",
  p(r"For positive integers 'n', if, \(4a_n = (n^2 + 5n + 6)\) and \(S_n = \sum_{k=1}^{n}\left(\frac{1}{a_k}\right)\) then the value of \(507\,S_{2025}\) is:"),
  opts("675", "540", "1350", "135"),
  ["A"],
  p(r"\(\frac{1}{a_k} = \frac{4}{k^2 + 5k + 6} = \frac{4}{(k + 2)(k + 3)}\)",
    r"\(\frac{1}{a_k} = \frac{4}{(k + 2)} - \frac{4}{(k + 3)}\)",
    r"\(S_n = \frac{1}{a_1} + \frac{1}{a_2} + \frac{1}{a_3} + \ldots + \frac{1}{a_n}\)",
    r"\(S_n = 4\left(\left(\frac{1}{3} - \frac{1}{4}\right) + \left(\frac{1}{4} - \frac{1}{5}\right) + \ldots + \left(\frac{1}{n + 2} - \frac{1}{n + 3}\right)\right)\)",
    r"\(S_n = 4\left(\frac{1}{3} - \frac{1}{n + 3}\right) = 4\left(\frac{n + 3 - 3}{3(n + 3)}\right)\)",
    r"\(S_n = \frac{4n}{3(n + 3)}\)",
    r"\(S_{2025} = \frac{4 \times 2025}{3 \times 2028}\)",
    r"\(507 \times S_{2025} = 675\)"))

q(19, "Relations and Functions",
  p(r"Let, \(f : [0, 3] \rightarrow A\) be defined by, \(f(x) = 2x^3 - 15x^2 + 36x + 7\) and \(g : [0, \infty) \rightarrow B\) be defined by, \(g(x) = \frac{x^{2025}}{x^{2025} + 1}\). If both the functions are onto and \(S = \left\lbrace x \in \mathbb{Z} : x \in A \text{ or } x \in B \right\rbrace\) then n(S) is equal to:"),
  opts("30", "31", "29", "36"),
  ["A"],
  p(r"\(f'(x) = 6x^2 - 30x + 36\)",
    r"\(f'(x) = 6(x - 2)(x - 3)\)",
    r"\(f(2) = 35,\ f(3) = 34,\ f(0) = 7\)",
    r"\(A \in [7, 35]\)",
    "Total number of integers in A = 29.",
    r"\(g(x) = 1 - \frac{1}{x^{2025} + 1}\)",
    r"\(B \in [0, 1)\)",
    "Number of integers in B = 1.",
    r"So, total number of integers in the range of \((A \cup B) = 30\).",
    "Because no elements are common in A and B."))

q(20, "Probability",
  p("Let S be the set of all the words that can be formed by arranging all the letters of the word GARDEN. From the set S, one word is selected at random. The probability that the selected word will NOT have vowels in alphabetical order is:"),
  opts(r"\(\frac{1}{3}\)", r"\(\frac{1}{2}\)", r"\(\frac{2}{3}\)", r"\(\frac{1}{4}\)"),
  ["B"],
  p(r"P = 1 – (Vowels in alphabetical order)",
    r"\(= 1 - \frac{\frac{6!}{2!}}{6!} = 1 - \frac{1}{2} = \frac{1}{2}\)"))

at(12)

q(21, "Conic Sections",
  p(r"Let A and B be the two points of intersection of the line, y + 5 = 0 and the mirror image of the parabola, \(y^2 = 4x\) with respect to the line, x + y + 4 = 0. If 'd' denotes the distance between A and B, and 'a' denotes the area of \(\Delta SAB\), where S is the focus of the parabola, \(y^2 = 4x\), then the value of (a + d) is ______."),
  [], {"value": 14, "tolerance": 0},
  p(r"\(P : y^2 = 4x\)",
    r"S(1, 0)",
    r"\(L_1 = x + y + 4 = 0\)",
    r"Image of \((t^2, 2t)\) in x + y + 4 = 0 is",
    r"\(\frac{x - t^2}{1} = \frac{y - 2t}{1} = \frac{-2(t^2 + 2t + 4)}{2}\)",
    r"\(x = -2t - 4,\ y = -t^2 - 4\)",
    r"\(\therefore\) Image of P is \((x + 4)^2 = -4(y + 4)\)",
    r"at \(L_2\): \((x + 4)^2 = -4(-5 + 4)\)",
    r"\((x + 4)^2 = 4 \quad \therefore x + 4 = \pm 2\)",
    r"\(x = -2, -6\)",
    r"\(\therefore A(-2, -5), B(-6, -5)\)",
    r"\(\therefore AB = 4 = m\)",
    r"area \(\Delta SAB = \frac{1}{2}\begin{vmatrix} 1 & 0 & 1 \\ -2 & -5 & 1 \\ -6 & -5 & 1 \end{vmatrix}\) \((R_3 \rightarrow R_3 - R_2)\)",
    r"\(= \frac{1}{2}\begin{vmatrix} 1 & 0 & 1 \\ -2 & -5 & 1 \\ -4 & 0 & 0 \end{vmatrix} = \frac{1}{2}(-4)(0 + 5) = 10 = n\)",
    r"\(\therefore m + n = 4 + 10 = 14\)"))

q(22, "Differential Equations",
  p(r"If, y = y(x) is the solution of the differential equation, \(\sqrt{4 - x^2}\frac{dy}{dx} = \left(\left(\sin^{-1}\left(\frac{x}{2}\right)\right)^2 - y\right)\sin^{-1}\left(\frac{x}{2}\right)\), \(-2 \le x \le 2\), \(y(2) = \frac{\pi^2 - 8}{4}\), then \(y^2(0)\) is equal to ______."),
  [], {"value": 4, "tolerance": 0},
  p(r"Given \(\Rightarrow \frac{dy}{dx} + \frac{\left(\sin^{-1}\frac{x}{2}\right)y}{\sqrt{4 - x^2}} = \frac{\left(\sin^{-1}\frac{x}{2}\right)^3}{\sqrt{4 - x^2}}\)",
    r"I.F. \(= e^{\int\frac{\sin^{-1}\frac{x}{2}\,dx}{\sqrt{4 - x^2}}} = e^{\frac{\left(\sin^{-1}\frac{x}{2}\right)^2}{2}}\)",
    "Solution is",
    r"\(y \cdot e^{\frac{\left(\sin^{-1}\frac{x}{2}\right)^2}{2}} = \int\frac{\left(\sin^{-1}\frac{x}{2}\right)^3}{\sqrt{4 - x^2}}e^{\frac{\left(\sin^{-1}\frac{x}{2}\right)^2}{2}}dx + C\)",
    r"\(y(2) = \frac{\pi^2 - 8}{4}\)",
    r"\(\left(\frac{\pi^2 - 8}{4}\right)e^{\frac{\pi^2}{8}} = \left(\frac{\pi^2 - 8}{4}\right)e^{\frac{\pi^2}{8}} + C \Rightarrow C = 0\)",
    "Now put x = 0",
    r"Hence \(y^2(0) = 4\)"))

at(13)

q(23, "Limits and Derivatives",
  p(r"Let, \(f(x) = \lim_{n \to \infty}\sum_{r=0}^{n}\left(\frac{\tan(x/2^{r+1}) + \tan^3(x/2^{r+1})}{1 - \tan^2(x/2^{r+1})}\right)\). Then \(\lim_{x \to 0}\frac{e^x - e^{f(x)}}{(x - f(x))}\) is equal to ______."),
  [], {"value": 1, "tolerance": 0},
  p(r"\(\because \frac{\tan\theta + \tan^3\theta}{1 - \tan^2\theta} = \frac{\tan\theta}{\cos 2\theta} = \tan 2\theta - \tan\theta\)",
    r"\(\therefore f(x) = \sum_{r=0}^{\infty}\tan\left(\frac{x}{2^r}\right) - \tan\left(\frac{x}{2^{r+1}}\right)\)",
    r"\(\lim_{n \to \infty}\left((\tan x - \tan(x/2)) + (\tan(x/2) - \tan(x/2^2)) + (\tan(x/2^2) - \tan(x/2^3)) + \ldots + (\tan(x/2^n) - \tan(x/2^{n+1}))\right)\)",
    r"\(= \tan x - \tan 0 = \tan x\)",
    r"\(\lim_{x \to 0}\frac{e^x - e^{\tan x}}{x - \tan x}\) \(\left(\frac{0}{0}\text{ form}\right)\)",
    r"\(\lim_{x \to 0}e^{\tan x}\left(\frac{e^{x - \tan x} - 1}{x - \tan x}\right) = e^0 \cdot 1 = 1\)"))

q(24, "Permutations and Combinations",
  p("The number of natural numbers, between 212 and 999, such that the sum of their digits is 15, is ______."),
  [], {"value": 64, "tolerance": 0},
  p(r"Coefficients of \(x^{15}\) in \((1 + x + x^2 + x^3 + \ldots + x^9)^3\)",
    r"Coefficients of \(x^{15}\) in \(\left(\frac{1 - x^{10}}{1 - x}\right)^3\)",
    r"Coefficients of \(x^{15}\) in \((1 - x^{10})^3(1 - x)^{-3}\)",
    r"Coefficients of \(x^{15}\) in \((1 - 3x^{10} + {}^3C_2x^{20} + \ldots)(1 - x)^{-3}\)",
    r"= (Coefficients of \(x^{15}\) in \((1 - x)^{-3}\)) – 3(Coefficients of \(x^5\) in \((1 - x)^{-3}\))",
    r"\(= {}^{3+15-1}C_{15} - 3 \cdot {}^{3+5-1}C_5\)",
    r"\(= {}^{17}C_{15} - 3 \cdot {}^7C_5 = \frac{17 \times 16}{2} - \frac{3 \times 7 \times 6}{2} = 17 \times 8 - 9 \times 7 = 73\).",
    "Number less than 212 whose sum of digits is (078, 087, 069, 096, 195, 159, 186, 177, 168).",
    "Required number = 73 – 9 = 64."))

at(14)

q(25, "Sequences and Series",
  p(r"The interior angles of a polygon with 'n' sides, in an A.P. with common difference 6°. If the largest angle of the polygon is 219°, then 'n' is equal to ______."),
  [], {"value": 20, "tolerance": 0},
  p(r"\(a + (n - 1)6 = 219\) ...(i)",
    r"\(\frac{n}{2}[2a + (n - 1)6] = (n - 2)180^\circ\) ...(ii)",
    r"\(\frac{n}{2}[a + 219] = (n - 2) \times 180^\circ\)",
    r"\(\frac{n}{2}[219 + 219 - (n - 1)6] = (n - 2) \times 180^\circ\)",
    r"\(\frac{n}{2}[2 \times 219 - (n - 1)6] = (n - 2) \times 180^\circ\)",
    r"\(n[219 - (n - 1)3] = (n - 2) \times 180^\circ\)",
    r"\(n[222 - 3n] = (n - 2) \times 180^\circ\)",
    r"\(222n - 3n^2 = 180n - 360^\circ\)",
    r"\(3n^2 - 222n + 180n - 360 = 0\)",
    r"\(3n^2 - 42n - 360 = 0\)",
    r"\(n^2 - 14n - 120 = 0\)",
    r"\(n = 20\)."))

paper.save()
