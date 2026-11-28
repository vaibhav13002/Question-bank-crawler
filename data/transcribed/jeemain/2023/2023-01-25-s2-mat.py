"""25 Jan 2023 Shift 2, Maths (Q61-Q90), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2023-01-25-s2-mat")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(61, "Integrals",
  p(r"The integral \(16\int_1^2 \frac{dx}{x^3(x^2 + 2)^2}\) is equal to"),
  opts(r"\(\frac{11}{6} - \log_e 4\)", r"\(\frac{11}{12} + \log_e 4\)", r"\(\frac{11}{6} + \log_e 4\)", r"\(\frac{11}{12} - \log_e 4\)"),
  ["A"],
  p(r"\(\int_1^2 \frac{dx}{x^3 x^4\left(1 + \frac{2}{x^2}\right)^2}\)",
    r"Let \(1 + \frac{2}{x^2} = t \Rightarrow \frac{-4}{x^3}dx = dt\)",
    r"\(I = \frac{-1}{4}\int_3^{3/2} \left(\frac{t - 1}{2}\right)^2 \frac{dt}{t^2} = -\frac{1}{16}\int_3^{3/2} \frac{t^2 - 2t + 1}{t^2}dt\)",
    r"\(= \frac{-1}{16}\int_3^{3/2} \left(1 - \frac{2}{t} + \frac{1}{t^2}\right)dt\)",
    r"\(= \frac{-1}{16}\left(t - 2\ln|t| - \frac{1}{t}\right)_3^{3/2}\)",
    r"\(= \frac{-1}{16}\left(\frac{3}{2} - 2\ln\frac{3}{2} - \frac{2}{3}\right) - \left(3 - 2\ln 2 - \frac{1}{3}\right)\)",
    r"\(= \frac{-1}{16}\left(2\left(\ln 2 - \ln\frac{3}{2}\right) - \frac{3}{2} - \frac{1}{3}\right)\)",
    r"\(= \frac{-1}{16}\left(2\ln 3 - \frac{11}{6}\right) = \frac{-1}{16}\left(\ln 4 - \frac{11}{6}\right) = \frac{11 - 6\ln 4}{16 \times 6}\)",
    r"\(\frac{11 - 6\ln 4}{96}\)"))

q(62, "Binomial Theorem",
  p(r"\(\sum_{k=0}^{6} {}^{51-k}C_3\) is equal to"),
  opts(r"\({}^{51}C_3 - {}^{45}C_3\)", r"\({}^{52}C_4 - {}^{45}C_4\)", r"\({}^{52}C_3 - {}^{45}C_3\)", r"\({}^{51}C_4 - {}^{45}C_4\)"),
  ["B"],
  p(r"\({}^{51}C_3 + {}^{50}C_3 + \cdots + {}^{45}C_3\)",
    r"\(\Rightarrow {}^{45}C_4 + {}^{45}C_3 + {}^{46}C_3 + \cdots + {}^{51}C_3 - {}^{45}C_4\)",
    r"\(\Rightarrow {}^{46}C_4 + {}^{46}C_3 + \cdots\)",
    r"\(= {}^{51}C_4 + {}^{51}C_3 - {}^{45}C_4 = {}^{52}C_4 - {}^{45}C_4\)"))

at(3)

q(63, "Matrices",
  p(r"Let A, B, C be \(3 \times 3\) matrices such that A is symmetric and B and C are skew-symmetric.",
    r"Consider the statements",
    r"\((S_1)\) \(A^{13}B^{26} - B^{26}A^{13}\) is symmetric",
    r"\((S_2)\) \(A^{26}C^{13} - C^{13}A^{26}\) is symmetric",
    r"Then,"),
  opts(r"Only \(S_1\) is true", r"Both \(S_1\) and \(S_2\) are false", r"Both \(S_1\) and \(S_2\) are true", r"Only \(S_2\) is true"),
  ["D"],
  p(r"\(S_1 : (A^{13}B^{26} - B^{26}A^{13})^T = (A^{13}B^{26})^T - (B^{26}A^{13})^T\)",
    r"\(\Rightarrow (B^{26})^T(A^{13})^T - (A^{13})^T(B^{26})^T\)",
    r"\(\Rightarrow (B^T)^{26}(A^T)^{13} - (A^T)^{13}(B^T)^{26}\)",
    r"\(\Rightarrow (-B)^{26}A^{13} - A^{13}(-B)^{26}\)",
    r"\(\Rightarrow -(A^{13}B^{26} - B^{26}A^{13})\) so skew symmetric",
    r"\(S_2 : (A^{26}C^{13} - C^{13}A^{26})^T\)",
    r"\(= (C^T)^{13}(A^T)^{26} - (A^T)^{26}(C^T)^{13}\)",
    r"\(= -C^{13}A^{26} + A^{26} \cdot C^{13}\)",
    r"So, symmetric matrix",
    r"Hence \(S_2\) is true and \(S_1\) is false"))

q(64, "Relations and Functions",
  p(r"The number of functions \(f : \lbrace 1, 2, 3, 4\rbrace \rightarrow \lbrace a \in \mathbb{Z} : |a| \le 8\rbrace\) satisfying \(f(n) + \frac{1}{n}f(n + 1) = 1\), \(\forall n \in \lbrace 1, 2, 3\rbrace\) is"),
  opts("2", "1", "4", "3"),
  ["A"],
  p(r"\(nf(n) + f(n + 1) = n\)",
    r"\(f(1) + f(2) = 1\)",
    r"\(2f(2) + f(3) = 2\)",
    r"\(3f(3) + f(4) = 3\)",
    r"\(2(1 - f(1)) + f(3) = 2\)",
    r"\(f(3) = 2f(1)\)",
    r"\(3 \cdot 2f(1) + f(4) = 3\)",
    r"\(f(4) = 3 - 6f(1)\)",
    r"\(-8 \le f(4) \le 8\)",
    r"\(-8 \le 3 - 6f(1) \le 8\)",
    r"\(-11 \le -6f(1) \le 5\)",
    r"\(-\frac{5}{6} \le f(1) \le \frac{11}{6}\)",
    r"\(f(1) = 0, 1\)",
    r"C-I : \(f(1) = 0 \Rightarrow f(2) = 1\)",
    r"\(f(3) = 0\), \(f(4) = 3\)",
    r"C-II : \(f(1) = 1 \Rightarrow f(2) = 0\)",
    r"\(\Rightarrow f(3) = 2\), \(f(4) = -3\)",
    r"so '2' such functions."))

at(4)

q(65, "Vector Algebra",
  p(r"If the four points, whose position vectors are \(3\hat{i} - 4\hat{j} + 2\hat{k}\), \(\hat{i} + 2\hat{j} - \hat{k}\), \(-2\hat{i} - \hat{j} + 3\hat{k}\) and \(5\hat{i} - 2\alpha\hat{j} + 4\hat{k}\) are coplanar, then \(\alpha\) is equal to"),
  opts(r"\(\frac{107}{17}\)", r"\(\frac{73}{17}\)", r"\(-\frac{73}{17}\)", r"\(-\frac{107}{17}\)"),
  ["B"],
  p(r"\(\begin{vmatrix} 3 - 5 & -4 + 2\alpha & 2 - 4 \\ 3 - 1 & -4 - 2 & 2 + 1 \\ 3 + 2 & -4 + 1 & 2 - 3 \end{vmatrix} = \begin{vmatrix} -2 & 2\alpha - 4 & -2 \\ 2 & -6 & 3 \\ 5 & -3 & -1 \end{vmatrix} = 0\)",
    r"\(\begin{vmatrix} 0 & 2\alpha - 4 & -2 \\ -1 & -6 & 3 \\ 6 & -3 & -1 \end{vmatrix} = 0 \Rightarrow -(2\alpha - 4)(1 - 18) - 2(3 + 36) = 0\)",
    r"\((\alpha - 2)(-17) + 39 = 0\)",
    r"\(\alpha - 2 = \frac{39}{17} \Rightarrow \alpha = 2 + \frac{39}{17} = \frac{34 + 39}{17}\)",
    r"\(\alpha = \frac{73}{17}\)"))

q(66, "Sequences and Series",
  p(r"Let \(f(x) = 2x^n + \lambda\), \(\lambda \in \mathbb{R}\), \(n \in \mathbb{N}\) and \(f(4) = 133\), \(f(5) = 255\). Then the sum of all the positive integer divisors of \((f(3) - f(2))\) is"),
  opts("59", "60", "61", "58"),
  ["B"],
  p(r"\(f(4) = 2(4^n) + \lambda = 133\); \(f(5) = 2(5^n) + \lambda = 255\)",
    r"\(f(5) - f(4) = 2(5^n - 4^n) = 122\)",
    r"\(\Rightarrow 5^n - 4^n = 61\)",
    r"\(\Rightarrow n = 3\)",
    r"\(\Rightarrow \lambda = 5\)",
    r"\(\Rightarrow f(3) - f(2) = 2(3^3 - 2^3) = 2(27 - 8)\)",
    r"\(= 2(19) = 38 = 2^1 \cdot 19^1\)",
    r"Hence sum of all positive integer divisors of 38 is \((2^0 + 2^1)(19^0 + 19^1) = 60\)"))

q(67, "Sets",
  p(r"Let \(\Delta, \nabla \in \lbrace\wedge, \vee\rbrace\) be such that \((p \rightarrow q)\ \Delta\ (p\ \nabla\ q)\) is a tautology. Then"),
  opts(r"\(\Delta = \wedge, \nabla = \wedge\)", r"\(\Delta = \vee, \nabla = \vee\)", r"\(\Delta = \vee, \nabla = \wedge\)", r"\(\Delta = \wedge, \nabla = \vee\)"),
  ["B"],
  p(r"If \(\Delta = \nabla = \vee\)",
    r"\(\Rightarrow (p \rightarrow q) \vee (p \vee q)\)",
    r"\(\Rightarrow ((\sim p \vee q) \vee p) \vee q\)",
    r"\(\Rightarrow ((\sim p \vee p) \vee q) \vee q\)",
    r"\(\Rightarrow (t \vee q) \vee q = t \vee q = t\)"))

at(5)

q(68, "Conic Sections",
  p(r"The equations of two sides of a variable triangle are \(x = 0\) and \(y = 3\), and its third side is a tangent to the parabola \(y^2 = 6x\). The locus of its circumcentre is:"),
  opts(r"\(4y^2 - 18y + 3x + 18 = 0\)", r"\(4y^2 - 18y - 3x + 18 = 0\)", r"\(4y^2 + 18y + 3x + 18 = 0\)", r"\(4y^2 - 18y - 3x - 18 = 0\)"),
  ["A"],
  p(r"AC \(\rightarrow\) \(T = 0 \Rightarrow yt = x + \frac{3}{2}t^2\)",
    r"\(A \rightarrow \left(0, \frac{3}{2}t\right)\), \(C \rightarrow \left(3t - \frac{3}{2}t^2, 3\right)\)",
    r"Circum-centre of \(\triangle ABC\) is mid point of AC so \(2h = 3t - \frac{3}{2}t^2\), \(2k = \frac{3}{2}t + 3\)",
    r"eliminating t \(\Rightarrow 4y^2 - 18y + 3x + 18 = 0\)",
    img(68, 5, (205, 510, 700, 810), "Parabola y^2 = 6x with a tangent meeting x = 0 at A and y = 3 at C, B = (0, 3), the tangent touching the parabola at (3t^2/2, 3t)")))

q(69, "Application of Integrals",
  p(r"Let T and C respectively be the transverse and conjugate axes of the hyperbola \(16x^2 - y^2 + 64x + 4y + 44 = 0\). Then the area of the region above the parabola \(x^2 = y + 4\), below the transverse axis T and on the right of the conjugate axis C is:"),
  opts(r"\(4\sqrt{6} + \frac{44}{3}\)", r"\(4\sqrt{6} - \frac{28}{3}\)", r"\(4\sqrt{6} + \frac{28}{3}\)", r"\(4\sqrt{6} - \frac{44}{3}\)"),
  ["C"],
  p(r"\(16(x^2 + 4x) - (y^2 - 4y) + 44 = 0\)",
    r"\(16(x + 2)^2 - 64 - (y - 2)^2 + 4 + 44 = 0\)",
    r"\(16(x + 2)^2 - (y - 2)^2 = 16\)",
    r"\(\int_{-2}^{\sqrt{6}} \left\lbrace 2 - (x^2 - 4)\right\rbrace dx = \int_{-2}^{\sqrt{6}} (6 - x^2)dx\)",
    r"\(6(\sqrt{6} + 2) - \frac{1}{3}\left\lbrace 6\sqrt{6} + 8\right\rbrace = 4\sqrt{6} + \frac{28}{3}\)",
    img(69, 5, (570, 1050, 950, 1320), "Parabola x^2 = y + 4 with the lines y = 2 and x = -2, meeting the parabola at (sqrt 6, 2)")))

at(6)

q(70, "Permutations and Combinations",
  p(r"The number of numbers, strictly between 5000 and 10000 can be formed using the digits 1, 3, 5, 7, 9 without repetition, is"),
  opts("72", "120", "6", "12"),
  ["A"],
  p(r"Digit in thousand place must be 5, 7 or 9.",
    r"= 3 ways",
    r"Now Total numbers between 5000 to 10000 are \(= 3 \times 4 \times 3 \times 2 = 72\)"))

q(71, "Three Dimensional Geometry",
  p(r"The shortest distance between the lines \(x + 1 = 2y = -12z\) and \(x = y + 2 = 6z - 6\) is"),
  opts(r"\(\frac{3}{2}\)", "3", "2", r"\(\frac{5}{2}\)"),
  ["C"],
  p(r"\(\frac{x + 1}{12} = \frac{y}{6} = \frac{z}{-1}\) &amp; \(\frac{x}{6} = \frac{y + 2}{6} = \frac{z - 1}{1}\)",
    r"\(\vec{n} = \begin{vmatrix} \hat{i} & \hat{j} & \hat{k} \\ 12 & 6 & -1 \\ 6 & 6 & 1 \end{vmatrix} = \hat{i}(12) - \hat{j}(12 + 6) + \hat{k}(12 \times 6 - 6 \times 6)\)",
    r"\(= 2\hat{i} - 3\hat{j} + 6\hat{k}\)",
    r"\(S.D = \left|(\hat{i} - 2\hat{j} + \hat{k}) \cdot \frac{(2\hat{i} - 3\hat{j} + 6\hat{k})}{\sqrt{4 + 9 + 36}}\right| = \frac{2 + 6 + 6}{7} = 2\)"))

q(72, "Complex Numbers and Quadratic Equations",
  p(r"Let z be a complex number such that \(\left|\frac{z - 2i}{z + i}\right| = 2\), \(z \ne -i\). Then z lies on the circle of radius 2 and centre"),
  opts(r"\((2, 0)\)", r"\((0, 2)\)", r"\((0, 0)\)", r"\((0, -2)\)"),
  ["D"],
  p(r"\(\left|\frac{x + iy - 2i}{x + iy + i}\right| = 2 \Rightarrow \frac{x^2 + (y - 2)^2}{x^2 + (y + 1)^2} = 4\)",
    r"\(\Rightarrow x^2 + y^2 - 4y + 4 = 4x^2 + 4y^2 + 8y + 4\)",
    r"\(\Rightarrow 3x^2 + 3y^2 + 12y = 0\)",
    r"\(x^2 + y^2 + 4y = 0\)",
    r"Centre \(= (0, -2)\)"))

at(7)

q(73, "Continuity and Differentiability",
  p(r"If the function \(f(x) = \begin{cases} (1 + |\cos x|)\dfrac{\lambda}{|\cos x|}, & 0 \lt x \lt \dfrac{\pi}{2}  \mu, & x = \dfrac{\pi}{2}  \dfrac{\cot 6x}{e^{\cot 4x}}, & \dfrac{\pi}{2} \lt x \lt \pi \end{cases}\)",
    r"is continuous at \(x = \frac{\pi}{2}\), then \(9\lambda + 6\log_e \mu + \mu^6 - e^{6\lambda}\) is equal to"),
  opts(r"\(2e^4 + 8\)", "11", "8", "10"),
  ["A", "B", "C", "D"],
  p(r"Bonus. Since the function must be",
    r"\(f(x) = \begin{cases} (1 + |\cos x|)^{\frac{\lambda}{|\cos x|}}, & 0 \lt x \lt \dfrac{\pi}{2}  \mu, & x = \dfrac{\pi}{2}  \dfrac{\cot 6x}{e^{\cot 4x}}, & \dfrac{\pi}{2} \lt x \lt \pi \end{cases}\)",
    r"\(f\left(\frac{\pi}{2}^+\right) = \lim_{x \to \frac{\pi}{2}^+} e^{\frac{\cot 6x}{\cot 4x}} = \lim_{x \to \frac{\pi}{2}^+} e^{\frac{\sin 4x}{\sin 6x} \cdot \frac{\cos 6x}{\cos 4x}}\)",
    r"\(= \lim_{x \to \frac{\pi}{2}^+} e^{-\frac{4\cos 4x}{6\cos 6x}} = e^{\frac{2}{3}}\)",
    r"LHL \(f\left(\frac{\pi}{2}^-\right) = \lim_{x \to \frac{\pi}{2}^-} (1 + |\cos x|)^{\frac{\lambda}{|\cos x|}} = e^{\lambda} \Rightarrow \lambda = \frac{2}{3}\), \(\mu = e^{\frac{2}{3}}\)",
    r"So, \(9\lambda + 6\ln\mu + \mu^6 - e^{6\lambda}\)",
    r"\(= 9\left(\frac{2}{3}\right) + 6\left(\frac{2}{3}\right) + e^4 - e^4 = 6 + 4 = 10\)"),
  status="BONUS",
  key="Resonance: answer (4), but the question is flawed and marked Bonus",
  note="The printed question is garbled: in the first branch the exponent \\(\\lambda/|\\cos x|\\) is typeset as a fraction beside (1 + |cos x|) instead of as a power, and the third branch \\(\\cot 6x / e^{\\cot 4x}\\) is worked in the solution as \\(e^{\\cot 6x/\\cot 4x}\\). Resonance marks it Bonus (while giving option 4, value 10). Printed as is.")

q(74, "Matrices",
  p(r"Let \(A = \begin{bmatrix} \frac{1}{\sqrt{10}} & \frac{3}{\sqrt{10}} \\ \frac{-3}{\sqrt{10}} & \frac{1}{\sqrt{10}} \end{bmatrix}\) and \(B = \begin{bmatrix} 1 & -i \\ 0 & 1 \end{bmatrix}\), where \(i = \sqrt{-1}\).",
    r"If \(M = A^T B A\), then the inverse of the matrix \(AM^{2023}A^T\) is"),
  opts(r"\(\begin{bmatrix} 1 & -2023i \\ 0 & 1 \end{bmatrix}\)", r"\(\begin{bmatrix} 1 & 0 \\ 2023i & 1 \end{bmatrix}\)", r"\(\begin{bmatrix} 1 & 2023i \\ 0 & 1 \end{bmatrix}\)", r"\(\begin{bmatrix} 1 & 0 \\ 2023i & 1 \end{bmatrix}\)"),
  ["C"],
  p(r"\(AA^T = \begin{bmatrix} \frac{1}{\sqrt{10}} & \frac{3}{\sqrt{10}} \\ \frac{-3}{\sqrt{10}} & \frac{1}{\sqrt{10}} \end{bmatrix}\begin{bmatrix} \frac{1}{\sqrt{10}} & \frac{-3}{\sqrt{10}} \\ \frac{3}{\sqrt{10}} & \frac{1}{\sqrt{10}} \end{bmatrix} = \begin{bmatrix} 1 & 0 \\ 0 & 1 \end{bmatrix}\)",
    r"\(M^2 = (A^TBA)(A^TBA)\)",
    r"\(= A^TB(AA^T)BA\)",
    r"\(= A^TBIBA = A^TB^2A\)",
    r"Similarly \(M^{2023} = A^TB^{2023}A\)",
    r"\(\because B^2 = \begin{bmatrix} 1 & -i \\ 0 & 1 \end{bmatrix}\begin{bmatrix} 1 & -i \\ 0 & 1 \end{bmatrix} = \begin{bmatrix} 1 & -2i \\ 0 & 1 \end{bmatrix}\)",
    r"\(B^3 = \begin{bmatrix} 1 & -2i \\ 0 & 1 \end{bmatrix}\begin{bmatrix} 1 & -i \\ 0 & 1 \end{bmatrix} = \begin{bmatrix} 1 & -3i \\ 0 & 1 \end{bmatrix} \Rightarrow B^{2023} = \begin{bmatrix} 1 & -2023i \\ 0 & 1 \end{bmatrix}\)",
    r"\(\because M^{2023} = A^TB^{2023}A\)",
    r"\(AM^{2023}A^T = A(A^TB^{2023}A)A^T\)",
    r"\(= B^{2023} = \begin{bmatrix} 1 & -2023i \\ 0 & 1 \end{bmatrix}\)",
    r"hence \((B^{2023})^{-1} = \begin{bmatrix} 1 & 2023i \\ 0 & 1 \end{bmatrix}\)"))

at(8)

q(75, "Three Dimensional Geometry",
  p(r"The foot of perpendicular of the point \((2, 0, 5)\) on the line \(\frac{x + 1}{2} = \frac{y - 1}{5} = \frac{z + 1}{-1}\) is \((\alpha, \beta, \gamma)\). Then which of the following is NOT correct ?"),
  opts(r"\(\frac{\gamma}{\alpha} = \frac{5}{8}\)", r"\(\frac{\beta}{\gamma} = -5\)", r"\(\frac{\alpha\beta}{\gamma} = \frac{4}{15}\)", r"\(\frac{\alpha}{\beta} = -8\)"),
  ["B"],
  p(r"\(\overrightarrow{PF} \cdot \vec{a} = 0 \Rightarrow (\alpha - 2)2 + \beta \cdot 5 + (\gamma - 5)(-1) = 0\)",
    r"\(2\alpha + 5\beta - \gamma + 1 = 0\)",
    r"\(2(2t - 1) + 5(5t + 1) - (-t - 1) + 1 = 0\)",
    r"\(30t = -5 \Rightarrow t = -\frac{1}{6}\)",
    r"\(\frac{\alpha + 1}{2} = \frac{\beta - 1}{5} = \frac{\gamma + 1}{-1} = t\)",
    r"\(\alpha = -1 - \frac{1}{3} = -\frac{4}{3}\)",
    r"\(\beta = 1 - \frac{5}{6} = \frac{1}{6}\)",
    r"\(\gamma = -1 + \frac{1}{6} = \frac{-5}{6}\)",
    r"\(\frac{\beta}{\gamma} = -\frac{1}{5}\), \(\frac{\gamma}{\alpha} = \frac{5}{6} \times \frac{3}{4} = \frac{5}{8}\)",
    r"\(\frac{\alpha\beta}{\gamma} = -\frac{4}{3} \times -\frac{1}{5} = \frac{4}{15}\), \(\frac{\alpha}{\beta} = -\frac{4}{3} \times 6 = -8\)",
    img(75, 8, (690, 720, 990, 900), "The point P(2, 0, 5), the line with direction a = 2i + 5j - k through (-1, 1, -1), and the foot of the perpendicular F(alpha, beta, gamma)")))

at(9)

q(76, "Inverse Trigonometric Functions",
  p(r"Let \(f : \mathbb{R} \rightarrow \mathbb{R}\) be a function defined by \(f(x) = \log_{\sqrt{m}}\left\lbrace\sqrt{2}(\sin x - \cos x) + m - 2\right\rbrace\), for some m, such that the range of f is [0, 2]. Then the value of m is ________ ."),
  opts("3", "5", "4", "2"),
  ["B"],
  p(r"\(\log_{\sqrt{5}}\left(\sqrt{2}(\sin x - \cos x) + m - 2\right) \in [0, 2] \in [\log_{\sqrt{5}} 1, \log_{\sqrt{5}} 5]\)",
    r"\(\Rightarrow \sqrt{2}(\sin x - \cos x) + m - 2 \in [1, m]\) ........(i)",
    r"Range of \((\sin x - \cos x)\) is \([-\sqrt{2}, \sqrt{2}]\)",
    r"So, from (i)",
    r"\([-4 + m, m] \rightarrow [1, m] \Rightarrow -4 + m = 1 \Rightarrow m = 5\)"))

q(77, "Application of Derivatives",
  p(r"Let the function \(f(x) = 2x^3 + (2p - 7)x^2 + 3(2p - 9)x - 6\) have a maxima for some value of \(x \lt 0\) and a minima for some value of \(x \gt 0\). Then, the set of all values of p is"),
  opts(r"\(\left(\frac{9}{2}, \infty\right)\)", r"\(\left(0, \frac{9}{2}\right)\)", r"\(\left(-\frac{9}{2}, \frac{9}{2}\right)\)", r"\(\left(-\infty, \frac{9}{2}\right)\)"),
  ["D"],
  p(r"\(f'(x) = 6x^2 + 2(2p - 7)x + 3(2p - 9)\)",
    r"\(f'(0) \lt 0\)",
    r"\(3(2p - 9) \lt 0\)",
    r"\(2p - 9 \lt 0\)",
    r"\(p - \frac{9}{2} \lt 0 \Rightarrow p \in \left(-\infty, \frac{9}{2}\right)\)"))

q(78, "Vector Algebra",
  p(r"Let \(\vec{a} = -\hat{i} - \hat{j} + \hat{k}\), \(\vec{a} \cdot \vec{b} = 1\) and \(\vec{a} \times \vec{b} = \hat{i} - \hat{j}\). Then \(\vec{a} - 6\vec{b}\) is equal to"),
  opts(r"\(3(\hat{i} - \hat{j} - \hat{k})\)", r"\(3(\hat{i} - \hat{j} + \hat{k})\)", r"\(3(\hat{i} + \hat{j} - \hat{k})\)", r"\(3(\hat{i} + \hat{j} + \hat{k})\)"),
  ["D"],
  p(r"\(\vec{a} \times \vec{b} = \begin{vmatrix} i & j & k \\ -1 & -1 & 1 \\ x & y & z \end{vmatrix}\)",
    r"\(= (-z - y)i - j(-z - x) + k(-y + x) = i - j\)",
    r"\(-z - y = 1\), \(z + x = -1\), \(x = y\)",
    r"also \((\vec{a} \cdot \vec{b}) = 1\)",
    r"\(-x - y + z = 1\)",
    r"\(-2x + z = 1\)",
    r"\(x + z = -1\)",
    r"\(-3x = 2\)",
    r"\(x = -\frac{2}{3}\)",
    r"\(y = -\frac{2}{3}\), \(z = -1 + \frac{2}{3} = -\frac{1}{3}\)",
    r"now \(\vec{a} - 6\vec{b} = (-\hat{i} - \hat{j} + \hat{k}) - 6\left(\frac{-2\hat{i}}{3} - \frac{2\hat{j}}{3} - \frac{\hat{k}}{3}\right)\)",
    r"\(= 3i + 3j + 3k\)"))

at(10)

q(79, "Differential Equations",
  p(r"Let \(y = y(t)\) be a solution of the differential equation \(\frac{dy}{dt} + \alpha y = \gamma e^{-\beta t}\) where, \(\alpha \gt 0\), \(\beta \gt 0\) and \(\gamma \gt 0\). Then \(\lim_{t \to \infty} y(t)\)"),
  opts(r"is \(-1\)", "is 0", "is 1", "does not exist"),
  ["B"],
  p(r"I.F. \(= e^{\int \alpha dt} = e^{\alpha t}\)",
    r"Solution \(y \cdot e^{\alpha t} = \int e^{\alpha t} \cdot \gamma \cdot e^{-\beta t}dt + c\)",
    r"\(\Rightarrow ye^{\alpha t} = \gamma\int e^{(\alpha - \beta)t}dt + c\)",
    r"\(\Rightarrow y(t) \cdot e^{\alpha t} = \gamma\frac{e^{(\alpha - \beta)t}}{(\alpha - \beta)} + c\)",
    r"\(\Rightarrow y(t) = \gamma\frac{e^{-\beta t}}{(\alpha - \beta)} + ce^{-\alpha t}\)",
    r"\(\lim_{t \to \infty} y(t) = \lim_{t \to \infty}\left(\frac{\gamma \cdot e^{-\beta t}}{(\alpha - \beta)} + c \cdot e^{-\alpha t}\right)\)",
    r"\(= 0 - 0 = 0\)"))

q(80, "Probability",
  p(r"Let N be the sum of the numbers appeared when two fair dice are rolled and let the probability that \(N - 2\), \(\sqrt{3N}\), \(N + 2\) are in geometric progression be \(\frac{k}{48}\). Then the value of k is."),
  opts("16", "2", "8", "4"),
  ["D"],
  p(r"\(n - 2\), \(\sqrt{3n}\), \(n + 2\) \(\rightarrow\) G.P.",
    r"\((\sqrt{3n})^2 = (n - 2)(n + 2)\)",
    r"\(\Rightarrow 3n = n^2 - 4\)",
    r"\(\Rightarrow n^2 - 3n - 4 = 0\)",
    r"\(\Rightarrow (n - 4)(n + 1) = 0\)",
    r"\(\Rightarrow n = 4, n = -1\)",
    r"\(\Rightarrow n = 4\)",
    r"\(P(S = 4) = \frac{3}{36} = \frac{1}{12} = \frac{4}{48}\)",
    r"\(\Rightarrow k = 4\)"))

at(11)

q(81, "Straight Lines",
  p(r"A triangle is formed by X-axis, Y-axis and the line \(3x + 4y = 60\). Then the number of points P(a, b) which lie strictly inside the triangle, where a is an integer and b is a multiple of a, is ________."),
  [],
  {"value": 31, "tolerance": 0},
  p(r"\(y = \frac{60 - 3x}{4}\)",
    r"\((1, 1), (1, 2), \ldots\ldots\ldots\ldots(1, 14) \rightarrow 14\)",
    r"\((2, 2), (2, 4), \ldots\ldots\ldots\ldots(2, 12) \rightarrow 6\)",
    r"\((3, 3), (3, 6), \ldots\ldots\ldots\ldots(3, 12) \rightarrow 4\)",
    r"\((4, 4), (4, 8), \ldots\ldots\ldots\ldots \rightarrow 2\)",
    r"\((5, 5), (5, 10), \ldots\ldots\ldots\ldots \rightarrow 2\)",
    r"\((6, 6), (7, 7), (8, 8) \ldots\ldots\ldots\ldots \rightarrow 3\)",
    r"Total number of points lying inside the triangle = 31",
    img(81, 11, (600, 225, 920, 392), "Triangle with vertices O, A(20, 0) and B(0, 15)")))

q(82, "Integrals",
  p(r"If \(\int_{1/3}^{3} |\log_e x|\,dx = \frac{m}{n}\log_e\left(\frac{n^2}{e}\right)\), where m and n are co-prime natural numbers, then \(m^2 + n^2 - 5\) is equal to ______ ."),
  [],
  {"value": 20, "tolerance": 0},
  p(r"\(\int_{1/3}^{1} -\ell nx\,dx + \int_1^3 \ell nx\,dx\)",
    r"\(-(x\ell nx - x)_{1/3}^{1} + (x\ell nx - x)_1^3\)",
    r"\(-\left[(0 - 1) - \left(\frac{1}{3}\ell n\frac{1}{3} - \frac{1}{3}\right)\right] + [(3\ell n3 - 3) - (0 - 1)]\)",
    r"\(2 - \frac{1}{3} + 3\ell n3 - \frac{1}{3}\ell n3 - 3\)",
    r"\(-\frac{4}{3} + \frac{8}{3}\ell n3 = (2\ell n3 - 1)\frac{4}{3}\)",
    r"\(\frac{4}{3}(\ell n9 - \ell ne) = \frac{4}{3}\ell n\frac{9}{e}\)",
    r"\(m = 4, n = 3\)",
    r"\(m^2 + n^2 - 5 = 4^2 + 3^2 - 5 = 20\)"))

q(83, "Permutations and Combinations",
  p(r"Suppose Anil's mother wants to give 5 whole fruits to Anil from a basket of 7 red apples, 5 white apples and 8 oranges. If in the selected 5 fruits, at least 2 orange, at least one red apple and at least one white apple must be given, then the number of ways, Anil's mother can offer 5 fruits to Anil is ______ ."),
  [],
  {"value": 6860, "tolerance": 0},
  p(r"7 Red Apple, 5 white Apple, 8 oranges",
    r"\(x + y + z = 5\) with \(x \ge 1\), \(y \ge 1\), \(z \ge 2\)",
    r"C-I : \(x = 2, y = 1, z = 2\)",
    r"C-II : \(x = 1, y = 2, z = 2\)",
    r"C-III : \(x = 1, y = 1, z = 3\)",
    r"\({}^7C_2 \cdot {}^5C_1 \cdot {}^8C_2 + {}^7C_1 \cdot {}^5C_2 \cdot {}^8C_2 + {}^7C_1 \cdot {}^5C_1 \cdot {}^8C_3\)",
    r"\(= 2940 + 1960 + 1960 = 6860\)"))

at(12)

q(84, "Straight Lines",
  p(r"Point \(P(-3, 2)\), \(Q(9, 10)\) and \(R(\alpha, 4)\) lie on a circle C with PR as its diameter. The tangents to C at the points Q and R intersect at the point S. If S lies on the line \(2x - ky = 1\), then k is equal to _____ ."),
  [],
  {"value": 3, "tolerance": 0},
  p(img(84, 12, (160, 215, 520, 395), "Circle through P(-3, 2), Q(9, 10) and R(alpha, 4), with tangents at Q and R meeting at S(x1, y1)"),
    r"\(\frac{4 - 10}{\alpha - 9} \times \frac{8}{12} = -1 \Rightarrow \alpha - 9 = 6 \times \frac{2}{3} = 4 \Rightarrow \alpha = 13\)",
    r"\((x + 3)(x - 13) + (y - 2)(y - 4) = 0 \Rightarrow x^2 + y^2 - 10x - 6y - 31 = 0\)",
    r"equation of line QR is",
    r"\(y - 4 = \frac{-6}{4}(x - 13)\)",
    r"\(\Rightarrow 2y - 8 = -3x + 39\)",
    r"\(3x + 2y - 47 = 0\) .......(i)",
    r"\(T = 0 \Rightarrow xx_1 + yy_1 - 5(x + x_1) - 3(y + y_1) - 31 = 0\)",
    r"\(x(x_1 - 5) + y(y_1 - 3) - 5x_1 - 3y_1 - 31 = 0\) .......(ii)",
    r"(i) and (ii) are coincident",
    r"\(\frac{x_1 - 5}{3} = \frac{y_1 - 3}{2} = \frac{5x_1 + 3y_1 + 31}{47} = t\)",
    r"\(5(5 + 3t) + 3(3 + 2t) + 31 = 47t\)",
    r"\(\Rightarrow t = \frac{5}{2}\)",
    r"\(\Rightarrow S(x_1, y_1) = \left(\frac{25}{2}, 8\right)\)",
    r"\(2x - ky = 1 \Rightarrow k = \frac{2x - 1}{y} = \frac{25 - 1}{8} = 3\)"))

q(85, "Trigonometric Functions",
  p(r"If m and n respectively are the numbers of positive and negative values of \(\theta\) in the interval \([-\pi, \pi]\) that satisfy the equation \(\cos 2\theta \cos\frac{\theta}{2} = \cos 3\theta \cos\frac{9\theta}{2}\), then mn is equal to ______ ."),
  [],
  {"value": 25, "tolerance": 0},
  p(r"\(\cos\frac{5\theta}{2} + \cos\frac{3\theta}{2} = \cos\frac{15\theta}{2} + \cos\frac{3\theta}{2} \Rightarrow \frac{15\theta}{2} = 2n\pi \pm \frac{5\theta}{2}\)",
    r"\(5\theta = 2n\pi \Rightarrow \theta = \frac{2n\pi}{5}\); \(10\theta = 2n\pi \Rightarrow \theta = \frac{n\pi}{5}\); so \(\theta = \frac{n\pi}{5}\)",
    r"\(-\pi \le \frac{p\pi}{5} \le \pi\)",
    r"\(-5 \le p \le 5\)",
    r"\(m = 5\)",
    r"\(n = 5\)",
    r"\(mn = 25\)"))

at(13)

q(86, "Binomial Theorem",
  p(r"The remainder when \((2023)^{2023}\) is divided by 35 is ______ ."),
  [],
  {"value": 7, "tolerance": 0},
  p(r"\(-7^{2023} = -7 \times 7^{2022}\)",
    r"\(= \frac{-7^{2022}}{5}\)",
    r"\(= \frac{-[50 - 1]^{1011}}{5} = \frac{[5\lambda - 1]}{5}\)",
    r"remainder \(= +1\)",
    r"when divided by 5 now remainder is 7 when divided 35"))

q(87, "Probability",
  p(r"25% of the population are smokers. A smoker has 27 times more chances to develop lung cancer than a non smoker. A person is diagnosed with lung cancer and the probability that this person is a smoker is \(\frac{k}{10}\). Then the value of k is ______ ."),
  [],
  {"value": 9, "tolerance": 0},
  p(r"\(P(S) = \frac{1}{4}\), \(P(N) = \frac{3}{4}\)",
    r"\(P\left(\frac{C}{S}\right) = 27P\left(\frac{C}{N}\right)\); \(P\left(\frac{S}{C}\right) = \frac{P(S) \cdot P\left(\frac{C}{S}\right)}{P(S) \cdot P\left(\frac{C}{S}\right) + P(N) \cdot P\left(\frac{C}{N}\right)}\)",
    r"\(= \frac{\frac{1}{4} \times 27 \times P\left(\frac{C}{N}\right)}{\frac{1}{4} \times 27 \times P\left(\frac{C}{N}\right) + \frac{3}{4} \times P\left(\frac{C}{N}\right)} = \frac{27}{27 + 3} = \frac{27}{30} = \frac{9}{10} = \frac{k}{10} \Rightarrow k = 9\)"))

q(88, "Three Dimensional Geometry",
  p(r"If the shortest distance between the line joining the points \((1, 2, 3)\) and \((2, 3, 4)\) and the line \(\frac{x - 1}{2} = \frac{y + 1}{-1} = \frac{z - 2}{0}\) is \(\alpha\), then \(28\alpha^2\) is equal to ______ ."),
  [],
  {"value": 18, "tolerance": 0},
  p(r"\(\frac{x - 1}{1} = \frac{y - 2}{1} = \frac{z - 3}{1}\)",
    r"\(\begin{vmatrix} \hat{i} & \hat{j} & \hat{k} \\ 2 & -1 & 0 \\ 1 & 1 & 1 \end{vmatrix} = \hat{i}(-1) - \hat{j} \cdot 2 + \hat{k} \cdot 3\); \(S.D = \left|\frac{(\hat{i}(0) + 3\hat{j} + \hat{k}) \cdot \left\lbrace-\hat{i} - 2\hat{j} + 3\hat{k}\right\rbrace}{\sqrt{1 + 4 + 9}}\right| = \alpha\)",
    r"\(\alpha = \left|\frac{-6 + 3}{\sqrt{14}}\right| \Rightarrow 14\alpha^2 = 9 \Rightarrow 28\alpha^2 = 18\)"))

at(14)

q(89, "Complex Numbers and Quadratic Equations",
  p(r"Let \(\alpha \in \mathbb{R}\) and let \(\alpha, \beta\) be the roots of the equation \(x^2 + 60^{1/4}x + \alpha = 0\)",
    r"If \(\alpha^4 + \beta^4 = -30\), then the product of all possible values of \(\alpha\) is ______ ."),
  [],
  {"value": 45, "tolerance": 0},
  p(r"Since, \(\alpha^4 + \beta^4 = -30\)",
    r"\(\Rightarrow [(\alpha + \beta)^2 - 2\alpha\beta]^2 - 2\alpha^2\beta^2 = -30\)",
    r"\(\Rightarrow [(-60^{1/4})^2 - 2a]^2 - 2a^2 = -30\)",
    r"\(\Rightarrow \left(\sqrt{60} - 2a\right)^2 = 2a^2 - 30\)",
    r"\(\Rightarrow 60 + 4a^2 - 4a\sqrt{60} = 2a^2 - 30\)",
    r"\(\Rightarrow 2a^2 - 4a\left(\sqrt{60}\right) + 90 = 0\)",
    r"\(\Rightarrow a^2 - 2a\left(\sqrt{60}\right) + 45 = 0\)",
    r"So, product of value of a = 45"))

q(90, "Sequences and Series",
  p(r"For the two positive numbers a, b, if a, b and \(\frac{1}{18}\) are in a geometric progression, while \(\frac{1}{a}\), 10 and \(\frac{1}{b}\) are in an arithmetic progression, then \(16a + 12b\) is equal to ______ ."),
  [],
  {"value": 3, "tolerance": 0},
  p(r"\(b^2 = \frac{a}{18}\)",
    r"\(20 = \frac{1}{a} + \frac{1}{b}\)",
    r"\(20 = \frac{1}{18b^2} + \frac{1}{b}\)",
    r"\(360b^2 = 1 + 18b\)",
    r"\(360b^2 - 18b - 1 = 0\)",
    r"\(b = \frac{18 + 42}{360 \times 2} = \frac{1}{12}\)",
    r"and \(a = 18b^2 = \frac{18}{144} = \frac{1}{8}\)",
    r"So, \(12b + 16a = 1 + 2 = 3\)"))

paper.save()
