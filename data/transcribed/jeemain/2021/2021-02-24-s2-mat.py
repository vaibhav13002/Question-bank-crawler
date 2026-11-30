"""24 Feb 2021 Shift 2, Maths (Q1-Q30), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2021-02-24-s2-mat")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(1, "Matrices",
  p(r"Let A and B be \(3 \times 3\) real matrices such that A is symmetric matrix and B is skew-symmetric matrix. Then the system of linear equations \((A^2B^2 - B^2A^2)X = O\), where X is a \(3 \times 1\) column matrix of unknown variables and O is a \(3 \times 1\) null matrix, has :"),
  opts("a unique solution", "exactly two solution", "no solution", "infinitely many solutions"),
  ["D"],
  p(r"\(A^T = A,\ B^T = -B\)",
    r"Let \(A^2B^2 - B^2A^2 = P\)",
    r"\(P^T = (A^2B^2 - B^2A^2)^T = (A^2B^2)^T - (B^2A^2)^T\)",
    r"\(= (B^2)^T(A^2)^T - (A^2)^T(B^2)^T\)",
    r"\(= B^2A^2 - A^2B^2\)",
    r"\(\Rightarrow\) P is skew symmetric matrix",
    r"\(\Rightarrow |P| = 0\)",
    r"Hence \(PX = 0\) have infinite solution"))

q(2, "Three Dimensional Geometry",
  p(r"The vector equation of the plane passing through the intersection of the planes \(\vec{r}\cdot(\hat{i} + \hat{j} + \hat{k}) = 1\) and \(\vec{r}\cdot(\hat{i} - 2\hat{j}) = -2\), and the point \((1, 0, 2)\) is"),
  opts(r"\(\vec{r}\cdot(3\hat{i} + 7\hat{j} + 3\hat{k}) = 7\)", r"\(\vec{r}\cdot(\hat{i} + 7\hat{j} + 3\hat{k}) = 7\)",
       r"\(\vec{r}\cdot(\hat{i} - 7\hat{j} + 3\hat{k}) = \frac{7}{3}\)", r"\(\vec{r}\cdot(\hat{i} + 7\hat{j} + 3\hat{k}) = \frac{7}{3}\)"),
  ["B"],
  p("Plane passing through intersection of plane is",
    r"\(\{\vec{r}\cdot(\hat{i} + \hat{j} + \hat{k}) - 1\} + \lambda\{\vec{r}\cdot(\hat{i} - 2\hat{j}) + 2\} = 0\)",
    r"passes through \(\hat{i} + 2\hat{k}\), we get",
    r"\((3 - 1) + \lambda(1 + 2) = 0 \Rightarrow \lambda = -\frac{2}{3}\)",
    r"Hence, equation of plane is \(3\{\vec{r}\cdot(\hat{i} + \hat{j} + \hat{k}) - 1\} - 2\{\vec{r}\cdot(\hat{i} - 2\hat{j}) + 2\} = 0 \Rightarrow \vec{r}\cdot(\hat{i} + 7\hat{j} + 3\hat{k}) = 7\)"))

q(3, "Trigonometric Functions",
  p(r"The angle of elevation of a jet plane from a point A on the ground is \(60^\circ\). After a flight of 20 seconds at the speed of 432 km/hour, the angle of elevation changes to \(30^\circ\). If the jet plane is flying at a constant height, then its height is :"),
  opts(r"\(1200\sqrt{3}\) m", r"\(1800\sqrt{3}\) m", r"\(2400\sqrt{3}\) m", r"\(3600\sqrt{3}\) m"),
  ["A"],
  p(r"\(\tan 60^\circ = \frac{h}{a} \Rightarrow a = \frac{h}{\sqrt{3}}\), \(BE = 432 \times \frac{20}{3600} = \frac{12}{5}\)",
    img(3, 3, (165, 200, 600, 372), "A jet plane at C, directly above B at height h, then at D after flying to the right; E is the point below D on the ground level with B, so BE equals the distance flown. From the ground point A the angle of elevation of C is 60 degrees and of D is 30 degrees; a is the distance AB."),
    r"\(\tan 30^\circ = \frac{h}{\frac{h}{\sqrt{3}} + \frac{12}{5}} = \frac{1}{\sqrt{3}}\)",
    r"\(\Rightarrow \sqrt{3}\,h = \frac{h}{\sqrt{3}} + \frac{12}{5}\)",
    r"\(\Rightarrow 15h = 5h + 12\sqrt{3} \Rightarrow h = \frac{12\sqrt{3}}{10} = \frac{6\sqrt{3}}{5}\) km \(= 1200\sqrt{3}\) m"))

at(3)

q(4, "Permutations and Combinations",
  p(r"If \(n \ge 2\) is a positive integer, then the sum of the series \({}^{n+1}C_2 + 2({}^2C_2 + {}^3C_2 + {}^4C_2 + \ldots + {}^nC_2)\) is :"),
  opts(r"\(\frac{n(n + 1)(2n + 1)}{6}\)", r"\(\frac{n(n - 1)(2n + 1)}{6}\)", r"\(\frac{n(2n + 1)(3n + 1)}{6}\)", r"\(\frac{n(n + 1)^2(n + 1)}{6}\)"),
  ["A"],
  p(r"\(S = {}^{n+1}C_2 + 2({}^3C_3 + {}^3C_2 + {}^4C_2 + \ldots + {}^nC_2)\)",
    r"\(= {}^{n+1}C_2 + 2({}^4C_3 + {}^4C_2 + \ldots + {}^nC_2)\)",
    r"\(\ldots\ldots\ldots\)",
    r"\(= {}^{n+1}C_2 + 2({}^nC_3 + {}^nC_2)\)",
    r"\(= {}^{n+1}C_2 + 2({}^{n+1}C_3) = {}^{n+2}C_3 + {}^{n+1}C_3\)",
    r"\(= \frac{n(n + 1)(2n + 1)}{6}\)"))

q(5, "Determinants",
  p(r"For the system of linear equations: \(x - 2y = 1,\ x - y + kz = -2,\ ky + 4z = 6,\ k \in R\),",
    "Consider the following statements :",
    r"(A) The system has unique solution if \(k \ne 2,\ k \ne -2\)",
    r"(B) The system has unique solution if \(k = -2\)",
    r"(C) The system has unique solution if \(k = 2\).",
    r"(D) The system has no-solution if \(k = 2\)",
    r"(E) The system has infinite number of solution if \(k \ne -2\)",
    "Which of the following statements are correct?"),
  opts("(A) and (E) only", "(B) and (E) only", "(C) and (D) only", "(A) and (D) only"),
  ["D"],
  p(r"\(\Delta = \begin{vmatrix} 1 & -2 & 0 \\ 1 & -1 & k \\ 0 & k & 4 \end{vmatrix} = -4 - k^2 + 2(4) = -(k^2 - 4)\)",
    r"\(\Delta_1 = \begin{vmatrix} 1 & -2 & 0 \\ -2 & -1 & k \\ 6 & k & 4 \end{vmatrix} = -4 - k^2 + 2(-8 - 6k)\)",
    r"\(= -k^2 - 12k - 20 = -(k^2 + 12k + 20) = -(k + 2)(k + 10)\)",
    r"\(\Delta_2 = \begin{vmatrix} 1 & 1 & 0 \\ 1 & -2 & k \\ 0 & 6 & 4 \end{vmatrix}\)",
    r"\(= 1(-8 - 6k) - 1(4) + 0\)",
    r"\(= -6k - 8 - 4 = -6k - 12\)",
    r"\(\Delta_3 = \begin{vmatrix} 1 & -2 & 1 \\ 1 & -1 & -2 \\ 0 & k & 6 \end{vmatrix}\)",
    r"\(= -6 + 2k + 12 + k = 3k + 6\)",
    r"for unique solution \(\Delta \ne 0\), so \(k \ne \pm 2\)",
    r"infinite solution \(\Delta = 0\) and \(\Delta_1, \Delta_2, \Delta_3 = 0\) so \(k = -2\)",
    r"for no solution \(\Delta = 0\) and \(\Delta_1, \Delta_2\) and \(\Delta_3\) simultaneously is not equal to zero \(\Rightarrow k = 2\)"))

at(4)

q(6, "Sets",
  p(r"For the statements p and q, consider the following compound statements :",
    r"(a) \((\sim q \wedge (p \to q)) \to \sim p\)",
    r"(b) \(((p \vee q) \wedge \sim p) \to q\)",
    "Then which of the following statements is correct ?"),
  opts("(a) and (b) both are not tautologies.", "(a) is a tautology but not (b).", "(b) is tautology but not (a).", "(a) and (b) both are tautologies."),
  ["D"],
  p(r"(a) \((\sim q \wedge (p \to q)) \to \sim p\)",
    r"\((\sim q \wedge (\sim p \vee q)) \to \sim p\)",
    r"\(((\sim q \wedge \sim p) \vee (\sim q \wedge q)) \to \sim p\)",
    r"\(((\sim q \wedge \sim p) \vee f) \to \sim p\)",
    r"\((\sim q \wedge \sim p) \to \sim p \equiv (q \vee p) \vee \sim p \equiv t\)",
    r"(b) \(((p \vee q) \wedge \sim p) \to q\)",
    r"\(((p \wedge \sim p) \vee (q \wedge \sim p)) \to q\)",
    r"\((f \vee (q \wedge \sim p)) \to q\)",
    r"\(\sim(q \wedge \sim p) \vee q\)",
    r"\((\sim q \vee p) \vee q \equiv t\)"))

at(5)

q(7, "Integrals",
  p(r"Let \(f(x)\) be differentiable function defined on \([0, 2]\) such that \(f'(x) = f'(2 - x)\) for all \(x \in (0, 2)\), \(f(0) = 1\) and \(f(2) = e^2\). Then the value of \(\int_0^2 f(x)\,dx\) is :"),
  opts(r"\(2(1 + e^2)\)", r"\(1 + e^2\)", r"\(1 - e^2\)", r"\(2(1 - e^2)\)"),
  ["B"],
  p(r"\(\int f'(x)\,dx = \int f'(2 - x)\,dx\)",
    r"\(f(x) = -f(2 - x) + c\)",
    r"\(x = 0 \Rightarrow 1 = -e^2 + c \Rightarrow c = 1 + e^2\)",
    r"\(\because \int_0^2 f(x)\,dx = \int_0^2 f(2 - x)\,dx = \int_0^2 (c - f(x))\,dx \Rightarrow 2\int_0^2 f(x)\,dx = [cx]_0^2 \Rightarrow \int_0^2 f(x)\,dx = c = 1 + e^2\)"))

q(8, "Application of Derivatives",
  p(r"If P is point on the parabola \(y = x^2 + 4\) which is closest to the straight line \(y = 4x - 1\), then the co-ordinates of P are :"),
  opts(r"\((3, 13)\)", r"\((-2, 8)\)", r"\((1, 5)\)", r"\((2, 8)\)"),
  ["D"],
  p("Tangent at P is parallel to given line",
    r"slope of tangent \(= \left.\frac{dy}{dx}\right|_P = 4\)",
    r"\(\therefore 2x_1 = 4\)",
    img(8, 6, (165, 118, 420, 300), "The parabola y = x squared plus 4 opening upwards, with the point P on it and the straight line y = 4x - 1 sloping up to the right; a segment from P meets that line at a right angle, marked with a right-angle sign."),
    r"\(\Rightarrow x_1 = 2\)",
    r"\(\therefore\) Point will be \((2, 8)\)"))

at(6)

q(9, "Inverse Trigonometric Functions",
  p(r"A possible value of \(\tan\left(\frac{1}{4}\sin^{-1}\frac{\sqrt{63}}{8}\right)\) is :"),
  opts(r"\(\sqrt{7} - 1\)", r"\(\frac{1}{2\sqrt{2}}\)", r"\(2\sqrt{2} - 1\)", r"\(\frac{1}{\sqrt{7}}\)"),
  ["D"],
  p(r"\(\tan\left(\frac{1}{4}\sin^{-1}\frac{\sqrt{63}}{8}\right)\)",
    r"\(= \tan\left(\frac{1}{4}\tan^{-1}\sqrt{63}\right)\)",
    r"Let \(\tan^{-1}\sqrt{63} = \theta\)",
    r"\(\tan\theta = \sqrt{63} \Rightarrow \cos\theta = \frac{1}{8}\)",
    r"\(2\cos^2\frac{\theta}{2} = 1 + \frac{1}{8} = \frac{9}{8} \Rightarrow \cos\frac{\theta}{2} = \frac{3}{4}\)",
    r"\(2\cos^2\frac{\theta}{4} = \cos\frac{\theta}{2} + 1 = \frac{3}{4} + 1 = \frac{7}{4}\)",
    r"\(\cos\frac{\theta}{4} = \sqrt{\frac{7}{8}} = \frac{\sqrt{7}}{2\sqrt{2}} \Rightarrow \tan\frac{\theta}{4} = \frac{1}{\sqrt{7}}\)"))

q(10, "Differential Equations",
  p(r"Let f be a twice differentiable function defined on R such that \(f(0) = 1,\ f'(0) = 2\) and \(f'(x) \ne 0\) for all \(x \in R\). If \(\begin{vmatrix} f(x) & f'(x) \\ f'(x) & f''(x) \end{vmatrix} = 0\), for all \(x \in R\), then the value of \(f(1)\) lies in the interval :"),
  opts(r"\((6, 9)\)", r"\((9, 12)\)", r"\((0, 3)\)", r"\((3, 6)\)"),
  ["A"],
  p(r"\(\begin{vmatrix} f(x) & f'(x) \\ f'(x) & f''(x) \end{vmatrix} = 0 \Rightarrow f(x)\cdot f''(x) - (f'(x))^2 = 0\)",
    r"\(\Rightarrow \frac{d}{dx}\left(\frac{f'(x)}{f(x)}\right) = 0 \Rightarrow \frac{f'(x)}{f(x)} = \lambda\)",
    r"\(\Rightarrow \int_0^t \frac{f'(x)}{f(x)}\,dx = \int_0^t \lambda\,dx \Rightarrow \left(\ell n|f(x)|\right)_0^t = (\lambda x)_0^t\)",
    r"\(\Rightarrow \ell n|f(t)| - \ell n|f(0)| = \lambda t\)",
    r"\(\Rightarrow \ell n|f(t)| = \lambda t \Rightarrow f(t) = e^{\lambda t}\)",
    r"\(\Rightarrow f'(t) = \lambda e^{\lambda t} \Rightarrow \because f'(0) = 2 \Rightarrow \lambda = 2\)",
    r"\(\Rightarrow f(x) = e^{2x} \Rightarrow f(1) = e^2 \in (6, 9)\)"))

at(7)

q(11, "Three Dimensional Geometry",
  p(r"Let \(a, b \in R\). If the mirror image of the point \(P(a, 6, 9)\) with respect to the line \(\frac{x - 3}{7} = \frac{y - 2}{5} = \frac{z - 1}{-9}\) is \((20, b, -a - 9)\), then \(|a + b|\) is equal to :"),
  opts("88", "86", "90", "84"),
  ["A"],
  p(r"Mid point of P and its image will lie on \(\frac{x - 3}{7} = \frac{y - 2}{5} = \frac{z - 1}{-9}\)",
    r"\((x_1, y_1, z_1)\) lie on \(\frac{x - 3}{7} = \frac{y - 2}{5} = \frac{z - 1}{-9} = r\)",
    r"\(x_1 = \frac{a + 20}{2} = 7r + 3 \Rightarrow a + 20 = 14r + 6\) ......(1)",
    r"\(y_1 = \frac{6 + b}{2} = 5r + 2 \Rightarrow 10r - b = 2\) ......(2)",
    r"\(z_1 = \frac{-a}{2} = -9r + 1 \Rightarrow 18r - a = 2\) ......(3)",
    r"On solving (1), (2), (3)",
    r"\(r = -3;\ a = -56;\ b = -32\)",
    r"So, \(|a + b| = 88\)"))

q(12, "Application of Derivatives",
  p(r"Let \(f : R \to R\) be defined as",
    r"\(f(x) = \begin{cases} -55x, & \text{if } x \lt -5 \\ 2x^3 - 3x^2 - 120x, & \text{if } -5 \le x \le 4 \\ 2x^3 - 3x^2 - 36x - 336, & \text{if } x \gt 4 \end{cases}\)",
    r"Let \(A = \{x \in R : f \text{ is increasing}\}\). Then A is equal to :"),
  opts(r"\((-5, -4) \cup (4, \infty)\)", r"\((-\infty, -5) \cup (-4, \infty)\)", r"\((-\infty, -5) \cup (4, \infty)\)", r"\((-5, \infty)\)"),
  ["A"],
  p(r"\(f'(x) = \begin{cases} -55 & ; x \lt -5 \\ 6(x^2 - x - 20) & ; -5 \lt x \lt 4 \\ 6(x^2 - x - 6) & ; x \gt 4 \end{cases}\)",
    r"\(f'(x) = \begin{cases} -55 & ; x \lt -5 \\ 6(x - 5)(x + 4) & ; -5 \lt x \lt 4 \\ 6(x - 3)(x + 2) & ; x \gt 4 \end{cases}\)",
    r"Hence, \(f(x)\) is monotonicity increasing is \((-5, -4) \cup (4, \infty)\)"))

at(8)

q(13, "Differential Equations",
  p(r"If a curve \(y = f(x)\) passes through the point \((1, 2)\) and satisfies \(x\frac{dy}{dx} + y = bx^4\), then for what value of b, \(\int_1^2 f(x)\,dx = \frac{62}{5}\) ?"),
  opts(r"\(\frac{62}{5}\)", r"\(\frac{31}{5}\)", "5", "10"),
  ["D"],
  p(r"\(\frac{dy}{dx} + \frac{y}{x} = bx^3\)",
    r"I.F. \(= e^{\int \frac{dx}{x}} = x\)",
    "solution of D.E.",
    r"\(\therefore yx = \int bx^4\,dx = \frac{bx^5}{5} + C\)",
    "Passing through (1, 2), we get",
    r"\(2 = \frac{b}{5} + C\) ..............(1)",
    r"Also, \(\int_1^2 \left(\frac{bx^4}{5} + \frac{C}{x}\right)dx = \frac{62}{5} \Rightarrow \frac{31b}{25} + C\ell n2 = \frac{62}{5} \Rightarrow\) on solving, \(C = 0\) and \(b = 10\)"))

q(14, "Probability",
  p(r"The probability that two randomly selected subsets of the set \(\{1, 2, 3, 4, 5\}\) have exactly two elements in their intersection, is :"),
  opts(r"\(\frac{65}{2^8}\)", r"\(\frac{65}{2^7}\)", r"\(\frac{35}{2^7}\)", r"\(\frac{135}{2^9}\)"),
  ["D"],
  p(r"Total pairs \((A, B) = 4^5\)",
    r"favourable \(= {}^5C_2 \times 3^3\)",
    r"required probability \(= \frac{{}^5C_2 \times 3^3}{4^5} = \frac{135}{2^9}\)"))

at(9)

q(15, "Conic Sections",
  p(r"For which of the following curves, the line \(x + \sqrt{3}y = 2\sqrt{3}\) is the tangent at the point \(\left(\frac{3\sqrt{3}}{2}, \frac{1}{2}\right)\) ?"),
  opts(r"\(2x^2 - 18y^2 = 9\)", r"\(x^2 + y^2 = 7\)", r"\(y^2 = \frac{1}{6\sqrt{3}}x\)", r"\(x^2 + 9y^2 = 9\)"),
  ["D"],
  p(r"Tangent to \(x^2 + 9y^2 = 9\) at point \(\left(\frac{3\sqrt{3}}{2}, \frac{1}{2}\right)\) is \(x\left(\frac{3\sqrt{3}}{2}\right) + 9y\left(\frac{1}{2}\right) = 9\)",
    r"\(\Rightarrow\) option (4) is true"))

q(16, "Application of Integrals",
  p(r"The area of region : \(R = \{(x, y) : 5x^2 \le y \le 2x^2 + 9\}\) is"),
  opts(r"\(12\sqrt{3}\) square units", r"\(11\sqrt{3}\) square units", r"\(9\sqrt{3}\) square units", r"\(6\sqrt{3}\) square units"),
  ["A"],
  p(img(16, 9, (165, 715, 500, 935), "Coordinate axes with the parabolas y = 5x squared and y = 2x squared plus 9. The region between them is shaded; the parabolas meet at the points with x equal to minus root 3 and root 3, marked (-root 3, 0) and (root 3, 0) on the x-axis."),
    r"Area \(= 2\int_0^{\sqrt{3}} (2x^2 + 9) - 5x^2\,dx\)",
    r"\(= 2\int_0^{\sqrt{3}} 9 - 3x^2\,dx\)",
    r"\(= 2\left[9x - x^3\right]_0^{\sqrt{3}}\)",
    r"\(= 2\left(9\sqrt{3} - 3\sqrt{3}\right)\)",
    r"\(= 2 \times 6\sqrt{3} = 12\sqrt{3}\) square units"))

at(10)

q(17, "Sequences and Series",
  p(r"Let a, b, c be in arithmetic progression. Let the centroid of the triangle with vertices \((a, c)\), \((2, b)\) and \((a, b)\) be \(\left(\frac{10}{3}, \frac{7}{3}\right)\). If \(\alpha, \beta\) are the roots of the equation \(ax^2 + bx + 1 = 0\), then the value of \(\alpha^2 + \beta^2 - \alpha\beta\) is :"),
  opts(r"\(\frac{69}{256}\)", r"\(-\frac{69}{256}\)", r"\(\frac{71}{256}\)", r"\(-\frac{71}{256}\)"),
  ["D"],
  p(r"\(2b = a + c\)",
    r"\(\frac{2a + 2}{3} = \frac{10}{3}\) and \(\frac{2b + c}{3} = \frac{7}{3}\)",
    r"\(\Rightarrow a = 4\), \(\left.\begin{matrix} 2b + c = 7 \\ 2b - c = 4 \end{matrix}\right\}\) solving",
    r"\(b = \frac{11}{4}\), \(c = \frac{3}{2}\)",
    r"Quadratic equation \(4x^2 + \frac{11}{4}x + 1 = 0\)",
    r"The value of \((\alpha + \beta)^2 - 3\alpha\beta = \frac{121}{256} - \frac{3}{4} = -\frac{71}{256}\)"))

q(18, "Application of Derivatives",
  p(r"If the curve \(y = ax^2 + bx + c,\ x \in R\), passes through the point \((1, 2)\) and the tangent line to this curve at origin is \(y = x\), then the possible values of a, b, c are :"),
  opts(r"\(a = 1, b = 1, c = 0\)", r"\(a = 1, b = 0, c = 1\)", r"\(a = -1, b = 1, c = 1\)", r"\(a = \frac{1}{2}, b = \frac{1}{2}, c = 1\)"),
  ["A"],
  p(r"\(2 = a + b + c\) ...............(i)",
    r"\(\frac{dy}{dx} = 2ax + b \Rightarrow \left.\frac{dy}{dx}\right|_{(0,0)} = 1 \Rightarrow b = 1 \Rightarrow a + c = 1\),",
    r"curve is passing through origin, so \(c = 0 \Rightarrow a = 1\)"))

q(19, "Sets",
  p(r"The negation of statement \(\sim p \wedge (p \vee q)\) is :"),
  opts(r"\(p \wedge \sim q\)", r"\(p \vee \sim q\)", r"\(\sim p \wedge q\)", r"\(\sim p \vee q\)"),
  ["B"],
  p(r"\(\sim(\sim p \wedge (p \vee q)) \equiv (p \vee (\sim p \wedge \sim q)) \equiv (p \vee \sim p) \wedge (p \vee \sim q)\)",
    r"\(\equiv t \wedge (p \vee \sim q) \equiv (p \vee \sim q)\)"))

at(11)

q(20, "Integrals",
  p(r"The value of the integral \(\int_1^3 [x^2 - 2x - 2]\,dx\), where \([x]\) denotes the greatest integer less than or equal to x, is :"),
  opts(r"\(-5\)", r"\(-\sqrt{2} - \sqrt{3} + 1\)", r"\(-4\)", r"\(-\sqrt{2} - \sqrt{3} - 1\)"),
  ["D"],
  p(r"\(I = \int_1^3 -3\,dx + \int_1^3 [(x - 1)^2]\,dx\), \(x - 1 = t;\ dx = dt\)",
    r"\(I = -6 + \int_0^1 0\,dt + \int_1^{\sqrt{2}} 1\,dt + \int_{\sqrt{2}}^{\sqrt{3}} 2\,dt + \int_{\sqrt{3}}^2 3\,dt\)",
    r"\(I = -6 + (\sqrt{2} - 1) + 2\sqrt{3} - 2\sqrt{2} + 6 - 3\sqrt{3} = -1 - \sqrt{2} - \sqrt{3}\)"))

q(21, "Complex Numbers and Quadratic Equations",
  p(r"The number of real roots of the equation \((x + 1)^2 + |x - 5| = \frac{27}{4}\) is ________."),
  [],
  {"value": 2, "tolerance": 0},
  p(r"For \(x \gt 5 \Rightarrow (x + 1)^2 + (x - 5) = \frac{27}{4}\)",
    r"\(x^2 + 3x - 4 = \frac{27}{4}\)",
    r"\(4x^2 + 12x - 43 = 0\)",
    r"\(x = \frac{-12 \pm \sqrt{832}}{8} \lt 5\) (rejected)",
    r"for \(x \le 5\)",
    r"\((x + 1)^2 - (x - 5) = \frac{27}{4}\)",
    r"\(x^2 + x + 6 = \frac{27}{4}\)",
    r"\(4x^2 + 4x - 3 = 0\)",
    r"\(x = \frac{1}{2}, -\frac{3}{2} \le 5\)",
    "so number of real solution = 2"))

at(12)

q(22, "Complex Numbers and Quadratic Equations",
  p(r"Let \(i = \sqrt{-1}\). If \(\frac{(-1 + i\sqrt{3})^{21}}{(1 - i)^{24}} + \frac{(1 + i\sqrt{3})^{21}}{(1 + i)^{24}} = k\), and \(n = [|k|]\) be the greatest integral part of \(|k|\). Then \(\sum_{j=0}^{n+5}(j + 5)^2 - \sum_{j=0}^{n+5}(j + 5)\) is equal to ________."),
  [],
  {"value": 310, "tolerance": 0},
  p(r"\(-1 + \sqrt{3}i = 2w\), \((1 + i)^2 = 2i\)",
    r"\(1 + \sqrt{3}i = -2w^2\), \((1 - i)^2 = -2i\)",
    r"so \(K = \frac{(2w)^{21}}{(-2i)^{12}} + \frac{(-2w^2)^{21}}{(2i)^{12}}\)",
    r"\(= \frac{2^{21}}{2^{12}} - \frac{2^{21}}{2^{12}} = 0\) so \(n = 0\)",
    r"\(\sum_{j=0}^{5}(j + 5)^2 - (j + 5)\)",
    r"\(\sum_{j=0}^{5} j^2 + 25 + 10j - j - 5\)",
    r"\(= \sum_{j=0}^{5} j^2 + 9j + 20 = 55 + 135 + 120 = 310\)"))

q(23, "Conic Sections",
  p(r"Let a point P be such that its distance from the point \((5, 0)\) is thrice the distance of P from the point \((-5, 0)\). If the locus of the point P is a circle of radius r, then \(4r^2\) is equal to ______."),
  [],
  {"value": 56.25, "tolerance": 0},
  p(r"\(P(x, y)\)",
    r"\(\Rightarrow PA = 3\cdot PB \Rightarrow (x - 5)^2 + y^2 = 9((x + 5)^2 + y^2)\)",
    r"\(\Rightarrow 8x^2 + 8y^2 + 100x + 200 = 0 \Rightarrow x^2 + y^2 + \frac{25}{2}x + 25 = 0\)",
    r"\(r^2 = \left(\frac{25}{4}\right)^2 - 25 = \frac{225}{16}\)",
    r"\(4r^2 = \frac{225}{4} = 56.25\)"),
  note="The printed answer (56) conflicts with its own working. The locus is x^2 + y^2 + (25/2)x + 25 = 0 with centre (-25/4, 0), so r^2 = 625/16 - 25 = 225/16 and 4r^2 = 56.25 exactly.",
  key="Verified on review (printed answer: 56; printed working: 56.25)")

at(13)

q(24, "Statistics",
  p(r"If the variance of 10 natural numbers \(1, 1, 1, \ldots, k\) is less than 10, the maximum possible value of k is ________."),
  [],
  {"value": 11, "tolerance": 0},
  p(r"\(\sigma^2 = \frac{1^2 + 1^2 + \ldots + k^2}{10} - \left(\frac{1 + 1 + \ldots + k}{10}\right)^2 \lt 10\)",
    r"\(\Rightarrow \frac{9 + k^2}{10} - \frac{(9 + k)^2}{100} \lt 10\)",
    r"\(\Rightarrow 9k^2 - 18k + 9 \lt 1000\)",
    r"\(\Rightarrow (k - 1)^2 \lt \frac{1000}{9} \Rightarrow k_{max} \lt 11.54\)",
    r"\(k_{max} = 11\)"))

q(25, "Conic Sections",
  p(r"If the area of the triangle formed by the x-axis, the normal and the tangent to the circle \((x - 2)^2 + (y - 3)^2 = 25\) at the point \((5, 7)\) is A, then 24A equal to ______."),
  [],
  {"value": 1225, "tolerance": 0},
  p(img(25, 13, (170, 650, 390, 820), "The circle with centre A(2, 3) and the point P(5, 7) on it, with a right-angle mark at P. The normal through A and P meets the x-axis at M, to the left of the origin; the tangent at P meets the x-axis at N, to the right."),
    "equation of normal at P",
    r"\((y - 7) = \left(\frac{7 - 3}{5 - 2}\right)(x - 5)\)",
    r"\(3y - 21 = 4x - 20\)",
    r"\(\Rightarrow 4x - 3y + 1 = 0\) ....(i)",
    r"\(\Rightarrow M\left(-\frac{1}{4}, 0\right)\)",
    "Equation of tangent at P",
    r"\((y - 7) = -\frac{3}{4}(x - 5)\)",
    r"\(4y - 28 = -3x + 15\)",
    r"\(\Rightarrow 3x + 4y = 43\) ....(ii)",
    r"\(\Rightarrow N\left(\frac{43}{3}, 0\right)\)",
    r"hence area \((\Delta PMN) = \frac{1}{2} \times MN \times 7\)",
    r"\(\Rightarrow 24A = 1225\)"),
  key="Verified on review (source: 1225 or Bonus)",
  note="The question printed 'positive x-axis', but the normal meets the x-axis at M(-1/4, 0), on the negative side; the word 'positive' is removed. The triangle with vertices M(-1/4, 0), N(43/3, 0) and P(5, 7) has area (1/2)(175/12)(7) = 1225/24, so 24A = 1225.")

at(14)

q(26, "Permutations and Combinations",
  p(r"For integers n and r, let \(\binom{n}{r} = \begin{cases} {}^nC_r, & \text{if } n \ge r \ge 0 \\ 0, & \text{otherwise} \end{cases}\)",
    r"The maximum value of k for which the sum \(\sum_{i=0}^{k}\binom{10}{i}\binom{15}{k - i} + \sum_{i=0}^{k+1}\binom{12}{i}\binom{13}{k + 1 - i}\) exists, is equal to ______."),
  [],
  {"value": 12, "tolerance": 0},
  p(r"\(A = \sum_{i=0}^{k}\binom{10}{i}\binom{15}{k - i}\)",
    r"\(B = \sum_{i=0}^{k+1}\binom{12}{i}\binom{13}{k + 1 - i}\)",
    r"for A to be define \(i \le k \le 10 \Rightarrow k \le 10\)",
    r"B to be define \(i \le k + 1 \le 12 \Rightarrow k \le 11\)",
    r"for \(A + B\) to exist \(k_{max} = 10\)",
    r"using property \({}^nC_r + {}^mC_{a-r} = {}^{m+n}C_a\);",
    r"\(A = {}^{25}C_k\) and \(B = {}^{25}C_{k+1}\)",
    r"\(A + B = {}^{26}C_{k+1}\)"),
  status="BONUS",
  key="Bonus on review (source: 12 or Bonus)",
  note="Ill-posed: with the stated convention every term is defined, so the sum (= 25Ck + 25C(k+1) = 26C(k+1)) exists for every k and there is no maximum k; the source's working even stops at k = 10. 12 (the k at which the sum 26C(k+1) is greatest) is kept as the printed answer and every answer is to be accepted.")

q(27, "Sequences and Series",
  p(r"The sum of first four terms of a geometric progression (G.P) is \(\frac{65}{12}\) and the sum of their respective reciprocals is \(\frac{65}{18}\). If the product of first three terms of the G.P. is 1, and the third term is \(\alpha\), then \(2\alpha\) is ________."),
  [],
  {"value": 3, "tolerance": 0},
  p(r"\(a, ar, ar^2, ar^3 \to\) G.P",
    r"\(a + ar + ar^2 + ar^3 = \frac{65}{12}\) .....(i)",
    r"\(\frac{1}{a} + \frac{1}{ar} + \frac{1}{ar^2} + \frac{1}{ar^3} = \frac{65}{18}\)",
    r"\(\frac{1}{a}\left(\frac{r^3 + r^2 + r + 1}{r^3}\right) = \frac{65}{18}\) .....(ii)",
    r"\(\frac{(i)}{(ii)} \Rightarrow a^2r^3 = \frac{18}{12} = \frac{3}{2}\)",
    r"\(a_1a_2a_3 = a^3r^3 = 1 \Rightarrow a\left(\frac{3}{2}\right) = 1 \Rightarrow a = \frac{2}{3}\)",
    r"\(\frac{4}{9}r^3 = \frac{3}{2} \Rightarrow r^3 = \frac{3^3}{2^3} \Rightarrow r = \frac{3}{2}\)",
    r"\(\alpha = ar^2 = \frac{2}{3}\cdot\left(\frac{3}{2}\right)^2 = \frac{3}{2}\)",
    r"\(2\alpha = 3\)"))

at(15)

q(28, "Permutations and Combinations",
  p(r"The students \(S_1, S_2, \ldots, S_{10}\) are to be divided into 3 group A, B and C such that each group has at least one student and the group C has at most 3 students. Then the total number of possibilities of forming such groups is ______."),
  [],
  {"value": 31650, "tolerance": 0},
  p(r"Numbers of students in groups A, B, C : \((1, 8, 1),\ (2, 7, 1),\ \ldots,\ (6, 1, 3)\)",
    r"Ways to distribute in groups \(= {}^{10}C_1({}^9C_1 + \ldots + {}^9C_8) + {}^{10}C_2({}^8C_1 + \ldots + {}^8C_7) + {}^{10}C_3({}^7C_1 + \ldots + {}^7C_6)\)",
    r"\(= 10(510) + 45(254) + 120(126)\)",
    r"\(= 31650\)"))

q(29, "Relations and Functions",
  p(r"If \(a + \alpha = 1,\ b + \beta = 2\) and \(af(x) + \alpha f\left(\frac{1}{x}\right) = bx + \left(\frac{\beta}{x}\right),\ x \ne 0\), then the value of the expression \(\frac{f(x) + f\left(\frac{1}{x}\right)}{x + \frac{1}{x}}\) is ______."),
  [],
  {"value": 2, "tolerance": 0},
  p(r"\(\alpha + a = 1\)",
    r"\(\beta + b = 2\)",
    r"\(a\cdot f(x) + \alpha f\left(\frac{1}{x}\right) = \beta\frac{1}{x} + bx\) ................(1)",
    r"\(x \to \frac{1}{x} \Rightarrow af\left(\frac{1}{x}\right) + \alpha f(x) = \frac{b}{x} + \beta x\) ................(2)",
    r"\((1) + (2) \Rightarrow a\left(f(x) + f\left(\frac{1}{x}\right)\right) + \alpha\left(f\left(\frac{1}{x}\right) + f(x)\right) = \beta\left(x + \frac{1}{x}\right) + b\left(\frac{1}{x} + x\right)\)",
    r"\(\frac{f(x) + f(1/x)}{x + \frac{1}{x}} = \frac{\beta + b}{\alpha + a} = 2\)"))

q(30, "Three Dimensional Geometry",
  p(r"Let \(\lambda\) be an integer. If the shortest distance between the lines \(x - \lambda = 2y - 1 = -2z\) and \(x = y + 2\lambda = z - \lambda\) is \(\frac{\sqrt{7}}{2\sqrt{2}}\), then the value of \(|\lambda|\) is ______."),
  [],
  {"value": 1, "tolerance": 0},
  p(r"\(L_1 = x - \lambda = 2y - 1 = -2z\)",
    r"\(L_2 = x = y + 2\lambda = z - \lambda\)",
    r"\(L_1\) and \(L_2\) are passing through \(\vec{a}\) and \(\vec{b}\) and are along \(\vec{p}\) and \(\vec{q}\) respectively",
    r"\(\vec{a} = \left(\lambda, \frac{1}{2}, 0\right),\ \vec{b} = (0, -2\lambda, \lambda),\ \vec{p} = \hat{i} + \frac{\hat{j}}{2} - \frac{\hat{k}}{2},\ \vec{q} = \hat{i} + \hat{j} + \hat{k}\)",
    r"Shortest distance \(= \left|\frac{(\vec{a} - \vec{b})\cdot(\vec{p} \times \vec{q})}{|\vec{p} \times \vec{q}|}\right| = \left|\frac{\left(\lambda\hat{i} + \left(2\lambda + \frac{1}{2}\right)\hat{j} - \lambda\hat{k}\right)\cdot\left(\hat{i} - \frac{3}{2}\hat{j} + \frac{1}{2}\hat{k}\right)}{\left|\hat{i} - \frac{3}{2}\hat{j} + \frac{1}{2}\hat{k}\right|}\right|\)",
    r"\(\frac{\sqrt{7}}{2\sqrt{2}} = \frac{\sqrt{2}}{\sqrt{7}}\left(-\frac{5}{2}\lambda - \frac{3}{4}\right) \Rightarrow \lambda = -1\)",
    r"\(\Rightarrow\) So, \(|\lambda| = 1\)"))

paper.save()
