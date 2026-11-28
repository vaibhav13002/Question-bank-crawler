"""02 Apr 2025 Shift 1, Maths (Q1-Q25), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2025-04-02-s1-mat")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(1, "Relations and Functions",
  p(r"Let A be the set of all functions \(f : \mathbb{Z} \rightarrow \mathbb{Z}\) and R be a relation on A such that \(R = \left\lbrace (f, g) : f(0) = g(1) \text{ and } f(1) = g(0) \right\rbrace\). Then R is :"),
  opts("Symmetric and transitive but not reflexive",
       "Transitive but neither reflexive nor symmetric",
       "Reflexive but neither symmetric nor transitive",
       "Symmetric but neither reflexive nor transitive"),
  ["D"],
  p(r"\((f, g) \in R \Rightarrow f(0) = g(1), f(1) = g(0)\)",
    r"\((g, f) \in R \Rightarrow g(0) = f(1), g(1) = f(0)\)",
    r"\(\therefore (f, g) \in R \Rightarrow (g, f) \in R\)",
    r"\(\therefore\) R is symmetric",
    r"\((f, f) \in R \Rightarrow f(0) = f(1)\) not true",
    r"\(\therefore\) not reflexive similarly not transitive."))

q(2, "Vector Algebra",
  p(r"If \(\vec{a}\) is a nonzero vector such that its projections on the vectors \(2\hat{i} - \hat{j} + 2\hat{k}\), \(\hat{i} + 2\hat{j} - 2\hat{k}\) and \(\hat{k}\) are equal, then a unit vector along \(\vec{a}\) is:"),
  opts(r"\(\frac{1}{\sqrt{155}}(-7\hat{i} + 9\hat{j} + 5\hat{k})\)",
       r"\(\frac{1}{\sqrt{155}}(7\hat{i} + 9\hat{j} + 5\hat{k})\)",
       r"\(\frac{1}{\sqrt{155}}(-7\hat{i} + 9\hat{j} - 5\hat{k})\)",
       r"\(\frac{1}{\sqrt{155}}(7\hat{i} + 9\hat{j} - 5\hat{k})\)"),
  ["B"],
  p(r"\(\vec{a} = a_1\hat{i} + a_2\hat{j} + a_3\hat{k}\)",
    r"\(\vec{a} \cdot \frac{(2\hat{i} - \hat{j} + 2\hat{k})}{3} = \vec{a} \cdot \frac{(\hat{i} + 2\hat{j} - 2\hat{k})}{3} = \vec{a} \cdot \hat{k}\)",
    r"\(\frac{2a_1 - a_2 + 2a_3}{3} = \frac{a_1 + 2a_2 - 2a_3}{3} = a_3\)",
    r"\(2a_1 - a_2 - a_3 = 0\)",
    r"\(a_1 + 2a_2 - 5a_3 = 0\)",
    r"\(\therefore \frac{a_1}{5 + 2} = \frac{a_2}{-1 + 10} = \frac{a_3}{4 + 1} = \lambda\)",
    r"\(a_1 = 7\lambda, a_2 = 9\lambda, a_3 = 5\lambda\)",
    r"\(\therefore \vec{a} = \lambda(7\hat{i} + 9\hat{j} + 5\hat{k})\)",
    r"\(\therefore \hat{a} = \frac{7\hat{i} + 9\hat{j} + 5\hat{k}}{\sqrt{155}}\)"))

at(3)

q(3, "Application of Derivatives",
  p(r"If the function \(f(x) = 2x^3 - 9ax^2 + 12a^2x + 1\), where \(a \gt 0\), attains its local maximum and local minimum values at p and q, respectively, such that \(p^2 = q\), then f(3) is equal to:"),
  opts("55", "23", "37", "10"),
  ["C"],
  p(r"\(f(x) = 2x^3 - 9ax^2 + 12a^2x + 1\)",
    r"\(f'(x) = 6x^2 - 18ax + 12a^2\)",
    r"\(f'(x) = 6(x^2 - 3ax + 2a^2) = 6(x - a)(x - 2a)\)",
    r"Sign of \(f'(x)\): + before a, − between a and 2a, + after 2a",
    r"\(\therefore x = p = a\) and \(x = q = 2a\)",
    r"Given \(p^2 = q\)",
    r"\(\therefore a^2 = 2a \Rightarrow a = 0\) or 2 \(\Rightarrow a = 2 \; (a \neq 0)\)",
    r"\(\therefore f(3) = 37\)"))

q(4, "Conic Sections",
  p(r"If S and S' are the foci of the ellipse \(\frac{x^2}{18} + \frac{y^2}{9} = 1\) and P be a point on the ellipse, then \(\min(SP \cdot S'P) + \max(SP \cdot S'P)\) is equal to:"),
  opts("9", "27", r"\(3(1 + \sqrt{2})\)", r"\(3(6 + \sqrt{2})\)"),
  ["B"],
  p(r"Let \(P(3\sqrt{2}\cos\theta, 3\sin\theta)\)",
    r"\((SP)(S'P) = (a - ex_1)(a + ex_1) = a^2 - e^2x_1^2\)",
    r"\(= 18 - \frac{1}{2} \times (18\cos^2\theta)\)",
    r"\(= 18 - 9\cos^2\theta\)",
    r"So maximum & minimum values are 18 & 9",
    r"sum = 18 + 9 = 27"))

q(5, "Continuity and Differentiability",
  p(r"Let \(f : \mathbb{R} \rightarrow \mathbb{R}\) be a twice differentiable function such that \((\sin x \cos y)(f(2x + 2y) - f(2x - 2y)) = (\cos x \sin y)(f(2x + 2y) + f(2x - 2y))\), for all \(x, y \in \mathbb{R}\). If \(f'(0) = \frac{1}{2}\), then the value of \(24f''\left(\frac{5\pi}{3}\right)\) is:"),
  opts("3", "2", "−3", "−2"),
  ["C"],
  p(r"\(\frac{\sin x \cos y}{\cos x \sin y} = \frac{f(2x + 2y) + f(2x - 2y)}{f(2x + 2y) - f(2x - 2y)}\)",
    r"\(\frac{\sin(x + y)}{\sin(x - y)} = \frac{f(2x + 2y)}{f(2x - 2y)}\) (by C − D rule)",
    r"\(\Rightarrow f(x) = \lambda \sin\frac{x}{2}\) \(\because f'(0) = \frac{1}{2}\)",
    r"\(f'(x) = \lambda \cos\frac{x}{2} \cdot \frac{1}{2}\)",
    r"\(\Rightarrow \lambda = 1 \quad \therefore f(x) = \sin\frac{x}{2}\)",
    r"\(\therefore f'(x) = \frac{1}{2}\cos\frac{x}{2} \quad \therefore f''(x) = -\frac{1}{4}\sin\left(\frac{x}{2}\right)\)",
    r"\(\therefore f''\left(\frac{5\pi}{3}\right) = -\frac{1}{4}\sin\left(\frac{5\pi}{6}\right) = -\frac{1}{4} \cdot \frac{1}{2} = -\frac{1}{8}\)",
    r"\(\therefore 24f''\left(\frac{5\pi}{3}\right) = -3\)"))

at(4)

q(6, "Determinants",
  p(r"If the system of linear equations",
    r"\(3x + y + \beta z = 3\)",
    r"\(2x + \alpha y - z = -3\)",
    r"\(x + 2y + z = 4\)",
    r"has infinitely many solutions, then the value of \(22\beta - 9\alpha\) is:"),
  opts("37", "31", "49", "43"),
  ["B"],
  p(r"For infinite solution \(D = D_1 = D_2 = D_3 = 0\)",
    r"\(D_2 = \begin{vmatrix} 3 & 3 & \beta \\ 2 & -3 & -1 \\ 1 & 4 & 1 \end{vmatrix} = 0\)",
    r"\(\Rightarrow 3(-3 + 4) - 3(2 + 1) + \beta(8 + 3) = 0\)",
    r"\(\Rightarrow 3 - 9 + 11\beta = 0 \Rightarrow \beta = \frac{6}{11}\)",
    r"\(D_3 = \begin{vmatrix} 3 & 1 & 3 \\ 2 & \alpha & -3 \\ 1 & 2 & 4 \end{vmatrix} = 0\)",
    r"\(\Rightarrow -2(4 - 6) + \alpha(12 - 3) + 3(6 - 1) = 0\)",
    r"\(\Rightarrow 4 + 9\alpha + 15 = 0\)",
    r"\(\Rightarrow \alpha = -\frac{19}{9}\)",
    r"\(\therefore 22\beta - 9\alpha = 12 + 19 = 31\)"))

at(5)

q(7, "Determinants",
  p(r"Let \(a \in \mathbb{R}\) and A be a matrix of order 3 × 3 such that \(\det(A) = -4\) and \(A + I = \begin{bmatrix} 1 & a & 1 \\ 2 & 1 & 0 \\ a & 1 & 2 \end{bmatrix}\), where I is the identity matrix of order 3 × 3. If \(\det((a + 1)\operatorname{adj}((a - 1)A))\) is \(2^m3^n\), \(m, n \in \left\lbrace 0, 1, 2, \ldots, 20 \right\rbrace\), then m + n is equal to:"),
  opts("16", "14", "15", "17"),
  ["A"],
  p(r"\(A = \begin{bmatrix} 0 & a & 1 \\ 2 & 0 & 0 \\ a & 1 & 1 \end{bmatrix}\)",
    r"\(\therefore |A| = -2(a - 1) = -4 \Rightarrow a - 1 = 2 \Rightarrow a = 3\)",
    r"\(\therefore |(a + 1)\operatorname{adj}((a - 1)A)|\)",
    r"\(= |4\operatorname{adj}(2A)|\)",
    r"\(= 4^3|\operatorname{adj}(2A)|\)",
    r"\(= 4^3|2A|^2\)",
    r"\(= 2^6 \cdot 2^6|A|^2 = 2^6 \cdot 2^6 \cdot 2^4 = 2^{16} \cdot 3^0\)",
    r"\(\therefore m + n = 16\)"))

q(8, "Three Dimensional Geometry",
  p(r"Let the vertices Q and R of the triangle PQR lie on the line \(\frac{x + 3}{5} = \frac{y - 1}{2} = \frac{z + 4}{3}\), QR = 5 and the coordinates of the point P be (0, 2, 3). If the area of the triangle PQR is \(\frac{m}{n}\), then:"),
  opts(r"\(m - 5\sqrt{21}n = 0\)", r"\(2m - 5\sqrt{21}n = 0\)",
       r"\(5m - 2\sqrt{21}n = 0\)", r"\(5m - 21\sqrt{2}n = 0\)"),
  ["B"],
  p(r"Let foot of \(\perp\) from P(0, 2, 3) on \(L : \frac{x + 3}{5} = \frac{y - 1}{2} = \frac{z + 4}{3}\) is \(A(-3 + 5\lambda, 1 + 2\lambda, -4 + 3\lambda)\)",
    r"\(\therefore\) dr's of AP : \(5\lambda - 3, 2\lambda - 1, 3\lambda - 7\)",
    r"\(AP \perp L \therefore 5(5\lambda - 3) + 2(2\lambda - 1) + 3(3\lambda - 7) = 0\)",
    r"\(\Rightarrow 38\lambda - 38 = 0 \therefore \lambda = 1\)",
    r"\(\therefore\) A is (2, 3, −1)",
    r"\(\therefore AP = \sqrt{(2 - 0)^2 + (3 - 2)^2 + (-1 - 3)^2} = \sqrt{21}\)",
    r"area of triangle PQR \(= \frac{1}{2} QR \cdot AP = \frac{1}{2} \cdot 5\sqrt{21} = \frac{5\sqrt{21}}{2} = \frac{m}{n}\)",
    r"\(m = 5\sqrt{21}, n = 2, 2m - 5\sqrt{21}n = 0\)"))

at(6)

q(9, "Permutations and Combinations",
  p(r"The number of sequences of ten terms, whose terms are either 0 or 1 or 2, that contain exactly five 1s and exactly three 2s, is equal to:"),
  opts("360", "45", "1820", "2520"),
  ["D"],
  p(r"1, 1, 1, 1, 1, 2, 2, 2, 0, 0",
    r"\(\frac{10!}{5!\,3!\,2!} = 2520\)"))

q(10, "Complex Numbers and Quadratic Equations",
  p(r"Let z be a complex number such that |z| = 1. If \(\frac{2 + k^2z}{k + \bar{z}} = kz\), \(k \in \mathbb{R}\), then the maximum distance of \(k + ik^2\) from the circle \(|z - (1 + 2i)| = 1\) is:"),
  opts("3", r"\(\sqrt{3} + 1\)", r"\(\sqrt{5} + 1\)", "2"),
  ["C"],
  p(r"\(2 + k^2z = k|z|^2 + k^2z\)",
    img(10, 6, (170, 603, 500, 878), "circle with centre C(1, 2) and radius 1, point P(2, 4) outside it"),
    r"k = 2",
    r"\(\therefore k + ik^2 = 2 + 4i\)",
    r"\(\therefore\) Maximum Distance = PC + r \(= \sqrt{1 + 4} + 1 = \sqrt{5} + 1\)"),
  note="Checked: source prints 'Ans. (4)' but marks option 3 and its solution gives √5 + 1; k = 2, distance of 2 + 4i from centre (1, 2) is √5, so √5 + 1.")

q(11, "Binomial Theorem",
  p(r"The term independent of x in the expansion of \(\left(\frac{(x + 1)}{(x^{2/3} + 1 - x^{1/3})} - \frac{(x - 1)}{(x - x^{1/2})}\right)^{10}\), \(x \gt 1\), is:"),
  opts("210", "150", "240", "120"),
  ["A"],
  p(r"\(\left((x^{1/3} + 1) - \left(\frac{\sqrt{x} + 1}{\sqrt{x}}\right)\right)^{10}\)",
    r"\(= \left(x^{1/3} - \frac{1}{x^{1/2}}\right)^{10}\)",
    r"\(T_{r+1} = {}^{10}C_r \cdot (x^{1/3})^{(10 - r)}\left(-\frac{1}{x^{1/2}}\right)^r\)",
    r"\(\frac{10 - r}{3} - \frac{r}{2} = 0 \Rightarrow r = 4\)",
    r"\(\therefore\) Term independent of x is \(= {}^{10}C_6 = {}^{10}C_4 = 210\)"))

at(7)

q(12, "Sequences and Series",
  p(r"Let \(a_1, a_2, a_3, \ldots\) be in an A.P. such that \(\sum_{k=1}^{12} a_{2k-1} = -\frac{72}{5}a_1\), \(a_1 \neq 0\). If \(\sum_{k=1}^{n} a_k = 0\), then n is:"),
  opts("10", "18", "17", "11"),
  ["D"],
  p(r"\(\sum_{k=1}^{12} a_{2k-1} = -\frac{72}{5}a_1\)",
    r"\(\frac{12}{2}[2a_1 + 11(2d)] = -\frac{72}{5}a_1\)",
    r"\(12a_1 + 132d = -\frac{72}{5}a_1\)",
    r"\(60a_1 + 660d = -72a_1\)",
    r"\(132a_1 + 660d = 0\)",
    r"\(2a_1 + 10d = 0 \Rightarrow a_1 + 5d = 0\)",
    r"\(\sum_{k=1}^{n} a_k = 0 \Rightarrow \frac{n}{2}[2a_1 + (n - 1)d] = 0\)",
    r"\(2a_1 + (n - 1)d = 0\)",
    r"\(-10d + (n - 1)d = 0\)",
    r"\(-10 + n - 1 = 0 \Rightarrow n = 11\)"))

q(13, "Permutations and Combinations",
  p(r"The largest \(n \in \mathbb{N}\) such that \(3^n\) divides 50! is:"),
  opts("23", "21", "20", "22"),
  ["D"],
  p(r"\(E(3) = \left[\frac{50}{3}\right] + \left[\frac{50}{3^2}\right] + \left[\frac{50}{3^3}\right] = 16 + 5 + 1 = 22\)",
    r"\(\therefore\) Exponent of 3 in 50! = 22.",
    r"\(\therefore 50! = 3^{22} \cdot \lambda \quad \therefore n = 22\)."))

at(8)

q(14, "Limits and Derivatives",
  p(r"For \(\alpha, \beta, \gamma \in \mathbb{R}\), if \(\lim_{x \rightarrow 0} \frac{x^2 \sin\alpha x + (\gamma - 1)e^{x^2}}{\sin 2x - \beta x} = 3\), then \(\beta + \gamma - \alpha\) is equal to:"),
  opts("4", "6", "7", "−1"),
  ["C"],
  p(r"\(\lim_{x \rightarrow 0} \frac{x^2\left(\alpha x - \frac{\alpha^3x^3}{3!} + \ldots\right) + (\gamma - 1)\left[1 + x^2 + \frac{x^4}{2!} + \ldots\right]}{2x - \frac{(2x)^3}{3!} + \ldots - \beta x}\)",
    r"\(\lim_{x \rightarrow 0} \frac{(\gamma - 1) + (\gamma - 1)x^2 + \alpha x^3 + \frac{(\gamma - 1)}{2!}x^4 + \ldots}{(2 - \beta)x - \frac{8}{6}x^3 + \ldots} = 3\)",
    r"\(\gamma = 1, \beta = 2, \frac{\alpha}{-4/3} = 3, \alpha = -4\)",
    r"\(\beta + \gamma - \alpha = 2 + 1 - (-4) = 7\)"))

q(15, "Vector Algebra",
  p(r"Let ABCD be a tetrahedron such that the edges AB, AC and AD are mutually perpendicular. Let the areas of the triangles ABC, ACD and ADB be 5, 6 and 7 square units respectively. Then the area (in square units) of the \(\Delta BCD\) is equal to:"),
  opts("12", r"\(\sqrt{110}\)", r"\(\sqrt{340}\)", r"\(7\sqrt{3}\)"),
  ["B"],
  p(r"Let Consider A at origin and B, C, D at x, y & z axes",
    img(15, 8, (170, 835, 505, 1095), "tetrahedron with A at origin, B(b i) on x-axis, C(c j) on y-axis, D(d k) on z-axis"),
    r"now area of \(\Delta ABC = \left|\frac{1}{2}bc\right| = 5\)",
    r"area of \(\Delta ABD = \left|\frac{1}{2}bd\right| = 7\)",
    r"area of \(\Delta ACD = \left|\frac{1}{2}cd\right| = 6\)",
    r"Now area of \(\Delta BCD = \frac{1}{2}|\overrightarrow{BC} \times \overrightarrow{BD}|\)",
    r"\(\because \overrightarrow{BC} \times \overrightarrow{BD} = (c\hat{j} - b\hat{i}) \times (d\hat{k} - b\hat{i}) = \begin{vmatrix} \hat{i} & \hat{j} & \hat{k} \\ -b & c & 0 \\ -b & 0 & d \end{vmatrix}\)",
    r"\(= \hat{i}(cd) - \hat{j}(-bd) + \hat{k}(bc)\)",
    r"\(\therefore\) Area of \(\Delta BCD = \frac{1}{2}|\overrightarrow{BC} \times \overrightarrow{BD}| = \frac{1}{2}\sqrt{(cd)^2 + (bd)^2 + (bc)^2}\)",
    r"\(= \frac{1}{2}\sqrt{100 + 196 + 144} = \frac{1}{2}\sqrt{440} = \sqrt{110}\)"))

at(9)

q(16, "Conic Sections",
  p(r"Let one focus of the hyperbola \(H : \frac{x^2}{a^2} - \frac{y^2}{b^2} = 1\) be at \((\sqrt{10}, 0)\) and the corresponding directrix be \(x = \frac{9}{\sqrt{10}}\). If e and \(\ell\) respectively are the eccentricity and the length of the latus rectum of H, then \(9(e^2 + \ell)\) is equal to:"),
  opts("16", "14", "12", "15"),
  ["A"],
  p(img(16, 9, (170, 720, 480, 915), "hyperbola with centre C, directrix Z and focus S on the x-axis"),
    r"\(ae = \sqrt{10}\) ...(i)",
    r"\(x = \frac{a}{e} = \frac{9}{\sqrt{10}}\) ...(ii)",
    r"by (i) and (ii)",
    r"\(\frac{ae}{a/e} = \frac{10}{9}\)",
    r"\(e^2 = \frac{10}{9}\) and a = 3",
    r"\(b^2 = a^2(e^2 - 1) = a^2 \cdot \frac{1}{9}\)",
    r"\(b^2 = 1\)",
    r"L.R. \(= \frac{2b^2}{a} = \frac{2}{3}\)",
    r"\(\therefore 9(e^2 + \ell) = 9\left(\frac{10}{9} + \frac{2}{3}\right) = 16\)."))

at(10)

q(17, "Complex Numbers and Quadratic Equations",
  p(r"Let \(P_n = \alpha^n + \beta^n\), \(n \in \mathbb{N}\). If \(P_{10} = 123\), \(P_9 = 76\), \(P_8 = 47\) and \(P_1 = 1\), then the quadratic equation having roots \(\frac{1}{\alpha}\) and \(\frac{1}{\beta}\) is:"),
  opts(r"\(x^2 - x - 1 = 0\)", r"\(x^2 - x + 1 = 0\)", r"\(x^2 + x - 1 = 0\)", r"\(x^2 + x + 1 = 0\)"),
  ["C"],
  p(r"\(P(x) = ax^2 + bx + c\), \(P_1 = 1 \Rightarrow \alpha + \beta = 1 \Rightarrow -\frac{b}{a} = 1 \Rightarrow a = -b\)",
    r"\(aP_{10} + bP_9 + cP_8 = 0\)",
    r"\(123a + 76b + 47c = 0\)",
    r"\(47a + 47c = 0\)",
    r"\(a = -c = -b\)",
    r"So, equation \(x^2 - x - 1 = 0\).",
    r"\(\alpha + \beta = 1, \alpha\beta = -1\)",
    r"Sum \(= \frac{1}{-1}\) and Product \(= \frac{1}{-1}\)",
    r"\(x^2 - (-1)x + (-1) = x^2 + x - 1 = 0\)."))

q(18, "Matrices",
  p(r"Let \(A = \begin{bmatrix} \alpha & -1 \\ 6 & \beta \end{bmatrix}\), \(\alpha \gt 0\), such that \(\det(A) = 0\) and \(\alpha + \beta = 1\). If I denotes 2 × 2 identity matrix, then the matrix \((I + A)^8\) is :"),
  opts(r"\(\begin{bmatrix} 257 & -64 \\ 514 & -127 \end{bmatrix}\)",
       r"\(\begin{bmatrix} 766 & -255 \\ 1530 & -509 \end{bmatrix}\)",
       r"\(\begin{bmatrix} 4 & -1 \\ 6 & -1 \end{bmatrix}\)",
       r"\(\begin{bmatrix} 1025 & -511 \\ 2024 & -1024 \end{bmatrix}\)"),
  ["B"],
  p(r"\(|A| = \alpha\beta + 6 = 0\)",
    r"\(\alpha\beta = -6, \alpha + \beta = 1\)",
    r"\(\therefore\) equation \(x^2 - x - 6 = 0\)",
    r"\((x - 3)(x + 2) = 0\)",
    r"\(\therefore \alpha = 3, \beta = -2\)",
    r"\(\therefore A = \begin{bmatrix} 3 & -1 \\ 6 & -2 \end{bmatrix} \quad \therefore A + I = \begin{bmatrix} 4 & -1 \\ 6 & -1 \end{bmatrix}\)",
    r"\(\therefore (A + I)^2 = \begin{bmatrix} 4 & -1 \\ 6 & -1 \end{bmatrix}\begin{bmatrix} 4 & -1 \\ 6 & -1 \end{bmatrix} = \begin{bmatrix} 10 & -3 \\ 18 & -5 \end{bmatrix}\)",
    r"\(\therefore (A + I)^4 = \begin{bmatrix} 10 & -3 \\ 18 & -5 \end{bmatrix}\begin{bmatrix} 10 & -3 \\ 18 & -5 \end{bmatrix} = \begin{bmatrix} 46 & -15 \\ 90 & -29 \end{bmatrix}\)",
    r"\(\therefore (A + I)^8 = \begin{bmatrix} 46 & -15 \\ 90 & -29 \end{bmatrix}\begin{bmatrix} 46 & -15 \\ 90 & -29 \end{bmatrix} = \begin{bmatrix} 766 & -255 \\ 1530 & -509 \end{bmatrix}\)"))

at(11)

q(19, "Conic Sections",
  p(r"Let the focal chord PQ of the parabola \(y^2 = 4x\) make an angle of 60° with the positive x-axis, where P lies in the first quadrant. If the circle, whose one diameter is PS, S being the focus of the parabola, touches the y-axis at the point \((0, \alpha)\), then \(5\alpha^2\) is equal to:"),
  opts("25", "30", "15", "20"),
  ["C"],
  p(img(19, 11, (170, 360, 545, 645), "parabola with focal chord PQ through S(1, 0) at 60°, circle on PS as diameter touching the y-axis at R(0, α)"),
    r"Let \(P(t^2, 2t)\)",
    r"\(m_{SP} = \frac{2t - 0}{t^2 - 1} = \tan 60^\circ\)",
    r"\(\Rightarrow \sqrt{3}t^2 - 2t - \sqrt{3} = 0\)",
    r"\(\Rightarrow (\sqrt{3}t + 1)(t - \sqrt{3}) = 0\)",
    r"\(\Rightarrow t = \sqrt{3}\)",
    r"\(\therefore\) Point P is \((3, 2\sqrt{3})\)",
    r"\(\therefore\) tangent at P is \(2\sqrt{3}y = 2(x + 3)\)",
    r"Put x = 0 to get R",
    r"\(\therefore \alpha = \sqrt{3}\)",
    r"\(\therefore \alpha^2 = 3\)",
    r"\(\therefore 5\alpha^2 = 15\)"))

q(20, "Trigonometric Functions",
  p(r"If \(\theta \in [-2\pi, 2\pi]\), then the number of solutions of \(2\sqrt{2}\cos^2\theta + (2 - \sqrt{6})\cos\theta - \sqrt{3} = 0\), is equal to:"),
  opts("8", "12", "10", "6"),
  ["A"],
  p(r"\(2\sqrt{2}\cos^2\theta + 2\cos\theta - \sqrt{6}\cos\theta - \sqrt{3} = 0\)",
    r"\(2\cos\theta(\sqrt{2}\cos\theta + 1) - \sqrt{3}(\sqrt{2}\cos\theta + 1) = 0\)",
    r"\((\sqrt{2}\cos\theta + 1)(2\cos\theta - \sqrt{3}) = 0\)",
    r"\(\cos\theta = -\frac{1}{\sqrt{2}}\) or \(\cos\theta = \frac{\sqrt{3}}{2}\)",
    img(20, 12, (165, 119, 760, 292), "graph of y = cos θ on [−2π, 2π] cut by the lines y = √3/2 and y = −1/√2 at 8 points"),
    r"\(\therefore\) Total 8 solutions."))

at(12)

q(21, "Integrals",
  p(r"Let [.] denote the greatest integer function. If \(\int_0^{e^3}\left[\frac{1}{e^{x-1}}\right]dx = \alpha - \log_e 2\), then \(\alpha^3\) is equal to______."),
  [],
  {"value": 8, "tolerance": 0},
  p(img(21, 12, (230, 520, 630, 800), "graph of y = e^(1−x) for x ≥ 0 with marks at 1 − ln2, 1 and e^3"),
    r"\(\int_0^{e^3}\left[\frac{1}{e^{x-1}}\right]dx = \int_0^{1-\ln 2}(2)dx + \int_{1-\ln 2}^{1}(1)dx + \int_1^{e^3}(0)dx\)",
    r"\(= (2x)_0^{1-\ln 2} + (x)_{1-\ln 2}^{1} + 0\)",
    r"\(= 2 - 2\ln 2 + 1 - (1 - \ln 2)\)",
    r"\(= 2 - \ln 2 = \alpha - \ln 2\)",
    r"So, \(\alpha = 2\)",
    r"\(\therefore \alpha^3 = 8\)"))

q(22, "Probability",
  p(r"Three distinct numbers are selected randomly from the set {1, 2, 3, …, 40}. If the probability, that the selected numbers are in an increasing G.P., is \(\frac{m}{n}\), \(\gcd(m, n) = 1\), then m + n is equal to_______."),
  [],
  {"value": 4949, "tolerance": 0},
  p(r"A = {1, 2, 3, 4, …, 40}",
    r"a, b, c in G.P. \(\therefore b^2 = ac \quad \therefore c = \frac{b^2}{a}\)",
    r"\(b^2\) = 1, 4, 9, 16, 25, 36, 49, 64, 81, 100, 121, 144, 169, 196, 225, 256, 289, 324, 361, 400, 441, 484, 529, 576, 625, 676, 729, 784, 841, 900",
    r"a = 1 then c = 4, 9, 16, 25, 36",
    r"a = 2 then c = 8, 18, 32",
    r"a = 3 then c = 12, 27",
    r"a = 4 then c = 9, 16, 25, 36",
    r"a = 5 then c = 20",
    r"a = 6 then c = 24",
    r"a = 7 then c = 28",
    r"a = 8 then c = 18, 32",
    r"a = 9 then c = 16, 25, 36",
    r"a = 10 then c = 40",
    r"a = 12 then c = 27",
    r"a = 16 then c = 25, 36",
    r"a = 18 then c = 32",
    r"a = 25 then c = 36",
    r"\(\therefore\) total n(A) = 28",
    r"\(n(S) = {}^{40}C_3 = \frac{40 \times 39 \times 38}{3 \times 2 \times 1} = 9880\)",
    r"\(\therefore P(A) = \frac{n(A)}{n(S)} = \frac{28}{9880} = \frac{7}{2470}\)",
    r"\(\therefore m + n = 7 + 2470 = 2477\)"),
  status="NEEDS_REVIEW", key="NTA answer as quoted by Resonance (Resonance's own answer: 2477)",
  note="Own working gives 2477: increasing G.P. triples (kp², kpq, kq²) with kq² ≤ 40 number 10 + 4 + 4 + 2 + 2 + 4 + 2 = 28; 28/C(40,3) = 28/9880 = 7/2470, so m + n = 2477, not NTA's 4949.")

at(13)

q(23, "Differential Equations",
  p(r"Let \(f : \mathbb{R} \rightarrow \mathbb{R}\) be a thrice differentiable odd function satisfying \(f'(x) \geq 0\), \(f''(x) = f(x)\), \(f(0) = 0\), \(f'(0) = 3\). Then \(9f(\log_e 3)\) is equal to__________."),
  [],
  {"value": 36, "tolerance": 0},
  p(r"\(\frac{d^2y}{dx^2} = y\)",
    r"\(y = c_1e^x + c_2e^{-x}\)",
    r"\(y(0) = 0 \therefore c_1 + c_2 = 0\)",
    r"\(f'(0) = 3 \therefore 3 = c_1 - c_2\)",
    r"\(2c_1 = 3 \therefore c_1 = \frac{3}{2}, c_2 = -\frac{3}{2}\)",
    r"\(\therefore f(x) = \frac{3}{2}e^x - \frac{3}{2}e^{-x}\)",
    r"\(\therefore f(\ln 3) = \frac{3}{2}e^{\ln 3} - \frac{3}{2}e^{-\ln 3} = \frac{9}{2} - \frac{1}{2} = 4\)",
    r"\(\therefore 9f(\ln 3) = 36\)"))

q(24, "Conic Sections",
  p(r"The absolute difference between the squares of the radii of the two circles passing through the point (−9, 4) and touching the lines x + y = 3 and x − y = 3, is equal to________."),
  [],
  {"value": 768, "tolerance": 0},
  p(img(24, 14, (170, 150, 635, 375), "circle through (−9, 4) with centre C(−α, 0) touching the lines x − y − 3 = 0 and x + y − 3 = 0"),
    r"Both circle touches lines x + y = 3 and x − y = 3",
    r"so centre lies on x-axis. Let centre be \((-\alpha, 0)\) and radius = r",
    r"\((x + \alpha)^2 + y^2 = r^2\)",
    r"it passes through (−9, 4)",
    r"\((\alpha - 9)^2 + 16 = r^2\) ...(1)",
    r"also it touches x + y = 3",
    r"so \(\left|\frac{-\alpha + 0 - 3}{\sqrt{2}}\right| = r\)",
    r"\(\alpha + 3 = \sqrt{2}r\)",
    r"\(\alpha = \sqrt{2}r - 3\)",
    r"put in (1)",
    r"\((\sqrt{2}r - 3 - 9)^2 + 16 = r^2\)",
    r"\(r^2 - 24\sqrt{2}r + 160 = 0\) (roots \(r_1, r_2\)) \(\Rightarrow r_1 + r_2 = 24\sqrt{2}\) and \(r_1 \times r_2 = 160\)",
    r"\(\therefore |r_1^2 - r_2^2| = (r_1 + r_2)\sqrt{(r_1 + r_2)^2 - 4r_1r_2} = 24\sqrt{2}\sqrt{1152 - 640} = 24\sqrt{2} \cdot 16\sqrt{2} = 768\)"))

q(25, "Application of Integrals",
  p(r"If the area of the region \(\left\lbrace (x, y) : |4 - x^2| \leq y \leq x^2, y \leq 4, x \geq 0 \right\rbrace\) is \(\left(\frac{80\sqrt{2}}{\alpha} - \beta\right)\), \(\alpha, \beta \in \mathbb{N}\), then \(\alpha + \beta\) is equal to________."),
  [],
  {"value": 22, "tolerance": 0},
  p(r"Solving \(4 - x^2 = x^2\)",
    r"\(x = \pm\sqrt{2}\)",
    r"Required region is as \(x \geq 0\)",
    r"\(= \int_{\sqrt{2}}^{2}(x^2 - (4 - x^2))dx + \int_2^{2\sqrt{2}}(4 - (x^2 - 4))dx\)",
    r"\(= \int_{\sqrt{2}}^{2}(2x^2 - 4)dx + \int_2^{2\sqrt{2}}(8 - x^2)dx\)",
    r"\(= \left[\frac{2x^3}{3} - 4x\right]_{\sqrt{2}}^{2} + \left[8x - \frac{x^3}{3}\right]_2^{2\sqrt{2}}\)",
    r"\(= \left[\left(\frac{16}{3} - 8\right) - \left(\frac{4\sqrt{2}}{3} - 4\sqrt{2}\right)\right] + \left[\left(16\sqrt{2} - \frac{16\sqrt{2}}{3}\right) - \left(16 - \frac{8}{3}\right)\right]\)",
    r"\(= \left[-\frac{8}{3} + \frac{8}{3}\sqrt{2}\right] + \left[\frac{32\sqrt{2}}{3} - \frac{40}{3}\right]\)",
    r"\(= \frac{1}{3}\left[8\sqrt{2} - 8 + 32\sqrt{2} - 40\right]\)",
    r"\(= \frac{1}{3}\left[40\sqrt{2} - 48\right] = \frac{40\sqrt{2}}{3} - 16 = \frac{80\sqrt{2}}{6} - 16 \Rightarrow \alpha = 6, \beta = 16 \Rightarrow \alpha + \beta = 22\)",
    img(25, 15, (190, 465, 705, 692), "curves y = x², y = |4 − x²| and line y = 4 with the region between x = √2 and 2√2 shaded")))

paper.save()
