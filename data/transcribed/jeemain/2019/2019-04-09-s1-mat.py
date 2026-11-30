"""9 Apr 2019 Shift 1, Maths (Q1-Q30), from Career Point's whole-paper questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2019-04-09-s1-mat")
q, img, at = paper.q, paper.img, paper.at

at(21)

q(1, "Vector Algebra",
  p(r"Let \(\vec{\alpha} = 3\hat{i} + \hat{j}\) and \(\vec{\beta} = 2\hat{i} - \hat{j} + 3\hat{k}\). If \(\vec{\beta} = \vec{\beta}_1 - \vec{\beta}_2\), where \(\vec{\beta}_1\) is parallel to \(\vec{\alpha}\) and \(\vec{\beta}_2\) is perpendicular to \(\vec{\alpha}\), then \(\vec{\beta}_1 \times \vec{\beta}_2\) is equal to :"),
  opts(r"\(-3\hat{i} + 9\hat{j} + 5\hat{k}\)", r"\(\frac{1}{2}(-3\hat{i} + 9\hat{j} + 5\hat{k})\)",
       r"\(3\hat{i} - 9\hat{j} - 5\hat{k}\)", r"\(\frac{1}{2}(3\hat{i} - 9\hat{j} + 5\hat{k})\)"),
  ["B"],
  p(r"\(\vec{\beta}_1\) is parallel to \(\vec{\alpha}\)",
    r"\(\therefore \vec{\beta}_1 = \lambda\vec{\alpha}\)",
    r"\(\Rightarrow \vec{\beta}_1 = \lambda(3\hat{i} + \hat{j})\)",
    r"Given that \(\vec{\beta} = \vec{\beta}_1 - \vec{\beta}_2\)",
    r"\(\Rightarrow \vec{\beta}_2 = \vec{\beta}_1 - \vec{\beta}\)",
    r"\(\Rightarrow \vec{\beta}_2 = \lambda(3\hat{i} + \hat{j}) - (2\hat{i} - \hat{j} + 3\hat{k})\)",
    r"\(\Rightarrow \vec{\beta}_2 = \hat{i}(3\lambda - 2) + \hat{j}(\lambda + 1) - 3\hat{k}\)",
    r"Also given that \(\vec{\beta}_2\) is perpendicular to \(\vec{\alpha}\)",
    r"\(\therefore \vec{\beta}_2 \cdot \vec{\alpha} = 0\)",
    r"\(\Rightarrow 3(3\lambda - 2) + (\lambda + 1) = 0\)",
    r"\(\Rightarrow \lambda = \frac{1}{2}\)",
    r"So, \(\vec{\beta}_1 = \frac{3}{2}\hat{i} + \frac{1}{2}\hat{j}\) and \(\vec{\beta}_2 = \frac{-1}{2}\hat{i} + \frac{3}{2}\hat{j} - 3\hat{k}\)",
    r"\(\vec{\beta}_1 \times \vec{\beta}_2 = \begin{vmatrix} \hat{i} & \hat{j} & \hat{k} \\ 3/2 & 1/2 & 0 \\ 1/2 & 3/2 & -3 \end{vmatrix} = \frac{1}{2}(-3\hat{i} + 9\hat{j} + 5\hat{k})\)"))

q(2, "Application of Derivatives",
  p(r"Let S be the set of all values of x for which the tangent to the curve \(y = f(x) = x^3 - x^2 - 2x\) at \((x, y)\) is parallel to the line segment joining the points \((1, f(1))\) and \((-1, f(-1))\), then S is equal to :"),
  opts(r"\(\left\{\frac{1}{3}, 1\right\}\)", r"\(\left\{\frac{1}{3}, -1\right\}\)",
       r"\(\left\{-\frac{1}{3}, -1\right\}\)", r"\(\left\{-\frac{1}{3}, 1\right\}\)"),
  ["D"],
  p(r"\(y = f(x) = x^3 - x^2 - 2x\)",
    r"slope of tangent \(\frac{dy}{dx} = f'(x) = 3x^2 - 2x - 2\)",
    r"This tangent is parallel to line segment joining points \((1, f(1))\) and \((-1, f(-1))\)",
    r"\(\therefore m_1 = m_2\)",
    r"\(\Rightarrow 3x^2 - 2x - 2 = \frac{f(-1) - f(1)}{-1 - 1}\)",
    r"\(\Rightarrow 3x^2 - 2x - 2 = \frac{(-1 - 1 + 2) - (1 - 1 - 2)}{-2}\)",
    r"\(\Rightarrow 3x^2 - 2x - 2 = -1\)",
    r"\(\Rightarrow 3x^2 - 2x - 1 = 0\)",
    r"\(\Rightarrow (3x + 1)(x - 1) = 0\)",
    r"\(\Rightarrow x = -\frac{1}{3}, 1\)"))

at(22)

q(3, "Trigonometric Functions",
  p(r"Let \(S = \{\theta \in [-2\pi, 2\pi] : 2\cos^2\theta + 3\sin\theta = 0\}\). Then the sum of the elements of S is :"),
  opts(r"\(\pi\)", r"\(\frac{13\pi}{6}\)", r"\(2\pi\)", r"\(\frac{5\pi}{3}\)"),
  ["C"],
  p(r"\(2\cos^2\theta + 3\sin\theta = 0\)",
    r"\(\Rightarrow 2(1 - \sin^2\theta) + 3\sin\theta = 0\)",
    r"\(\Rightarrow 2\sin^2\theta - 3\sin\theta - 2 = 0\)",
    r"\(\Rightarrow (2\sin\theta + 1)(\sin\theta - 2) = 0\)",
    r"\(\Rightarrow \sin\theta = -\frac{1}{2}\)",
    img(3, 22, (185, 790, 580, 1050), "graph of y equals sine theta with the axes Y and X; it cuts the line sine theta equals minus one half at theta equal to minus 5 pi over 6, minus pi over 6, 7 pi over 6 and 11 pi over 6, marked by dotted lines from the troughs to the axis"),
    r"in \(\theta \in [-2\pi, 2\pi]\)",
    r"\(\Rightarrow \theta = -\frac{5\pi}{6}, \frac{-\pi}{6}, \frac{7\pi}{6}, \frac{11\pi}{6}\)",
    r"Sum of all roots \(= \frac{-5\pi - \pi + 7\pi + 11\pi}{6} = 2\pi\)"))

q(4, "Sets",
  p(r"For any two statements p and q, the negation of the expression \(p \vee (\sim p \wedge q)\) is :"),
  opts(r"\(\sim p \vee \sim q\)", r"\(p \leftrightarrow q\)", r"\(p \wedge q\)", r"\(\sim p \wedge \sim q\)"),
  ["D"],
  p(r"\(\sim (p \vee (\sim p \wedge q))\)",
    r"\(= \sim p \wedge (p \vee \sim q)\)",
    r"\(= (\sim p \wedge p) \vee (\sim p \wedge \sim q)\)",
    r"\(= c \vee (\sim p \wedge \sim q)\)",
    r"\(= \sim p \wedge \sim q\)"),
  note="The question is on mathematical logic (statements, negation); the taxonomy has no separate chapter for it, so it is filed under Sets.")

at(23)

q(5, "Differential Equations",
  p(r"The solution of the differential equation \(x\frac{dy}{dx} + 2y = x^2\) \((x \neq 0)\) with \(y(1) = 1\), is :"),
  opts(r"\(y = \frac{x^3}{5} + \frac{1}{5x^2}\)", r"\(y = \frac{4}{5}x^3 + \frac{1}{5x^2}\)",
       r"\(y = \frac{3}{4}x^2 + \frac{1}{4x^2}\)", r"\(y = \frac{x^2}{4} + \frac{3}{4x^2}\)"),
  ["D"],
  p(r"\(x\frac{dy}{dx} + 2y = x^2\) \((x \neq 0)\)",
    r"\(\Rightarrow \frac{dy}{dx} + \frac{2y}{x} = x\)",
    r"I.F. \(= e^{\int \frac{2}{x}dx} = e^{\log_e x^2} = x^2\)",
    r"\(\therefore\) Solution is",
    r"\(\Rightarrow yx^2 = \int x^2 \cdot x\,dx\)",
    r"\(\Rightarrow yx^2 = \frac{x^4}{4} + C\)",
    r"at \(y(1) = 1 \Rightarrow 1 = \frac{1}{4} + C\)",
    r"\(\Rightarrow C = \frac{3}{4}\)",
    r"\(\Rightarrow yx^2 = \frac{x^4}{4} + \frac{3}{4}\)",
    r"\(\Rightarrow y = \frac{x^2}{4} + \frac{3}{4x^2}\)"))

q(6, "Conic Sections",
  p(r"If a tangent to the circle \(x^2 + y^2 = 1\) intersects the coordinate axes at distinct points P and Q, then the locus of the mid-point of PQ is :"),
  opts(r"\(x^2 + y^2 - 2x^2y^2 = 0\)", r"\(x^2 + y^2 - 4x^2y^2 = 0\)",
       r"\(x^2 + y^2 - 16x^2y^2 = 0\)", r"\(x^2 + y^2 - 2xy = 0\)"),
  ["B"],
  p(r"Let the equation of tangent is \(x\cos\theta + y\sin\theta = 1\)",
    r"co-ordinates of P and Q are",
    r"\(P\left(\frac{1}{\cos\theta}, 0\right)\) and \(Q\left(0, \frac{1}{\sin\theta}\right)\)",
    img(6, 23, (185, 1035, 540, 1280), "unit circle centred at the origin with the tangent at the point (cos theta, sin theta) cutting the y-axis at Q and the x-axis at P"),
    r"Let mid point of P and Q is \((h, k)\)",
    r"so, \(h = \frac{\frac{1}{\cos\theta} + 0}{2}\) and \(k = \frac{0 + \frac{1}{\sin\theta}}{2}\)",
    r"\(\Rightarrow \cos\theta = \frac{1}{2h}\) and \(\sin\theta = \frac{1}{2k}\)",
    r"squaring and adding we get",
    r"\(\frac{1}{4h^2} + \frac{1}{4k^2} = 1\)",
    r"\(\therefore\) locus \(\frac{1}{4x^2} + \frac{1}{4y^2} = 1\)",
    r"\(\Rightarrow x^2 + y^2 - 4x^2y^2 = 0\)"))

at(24)

q(7, "Straight Lines",
  p(r"Slope of a line passing through \(P(2, 3)\) and intersecting the line, \(x + y = 7\) at a distance of 4 units from P, is :"),
  opts(r"\(\frac{\sqrt{5} - 1}{\sqrt{5} + 1}\)", r"\(\frac{\sqrt{7} - 1}{\sqrt{7} + 1}\)",
       r"\(\frac{1 - \sqrt{7}}{1 + \sqrt{7}}\)", r"\(\frac{1 - \sqrt{5}}{1 + \sqrt{5}}\)"),
  ["C"],
  p(r"Let any point on the line is \(P(2 \pm 4\cos\theta, 3 \pm 4\sin\theta)\)",
    r"it also lie on line \(x + y = 7\)",
    img(7, 24, (190, 615, 650, 1015), "the line x plus y equals 7 and a second line through P(2, 3) at angle theta to the x-axis; the second line meets x plus y equals 7 at the point (2 plus 4 cos theta, 3 plus 4 sin theta), at distance 4 from P"),
    r"\(\therefore (2 \pm 4\cos\theta) + (3 \pm 4\sin\theta) = 7\)",
    r"\(\Rightarrow (\sin\theta + \cos\theta) = \pm\frac{1}{2}\)",
    r"\(\Rightarrow (\sin\theta + \cos\theta)^2 = \frac{1}{4}\)",
    r"\(\Rightarrow 1 + \sin 2\theta = \frac{1}{4}\)",
    r"\(\Rightarrow \sin 2\theta = -\frac{3}{4}\)",
    r"\(\Rightarrow \frac{2\tan\theta}{1 + \tan^2\theta} = -\frac{3}{4}\)",
    r"\(\Rightarrow 3\tan^2\theta + 8\tan\theta + 3 = 0\)",
    r"\(\Rightarrow \tan\theta = \frac{-8 \pm 2\sqrt{7}}{6} = \frac{8 - 2\sqrt{7}}{6} = \frac{(1 - \sqrt{7})^2}{1 - 7} = \frac{1 - \sqrt{7}}{1 + \sqrt{7}}\)"))

at(25)

q(8, "Application of Derivatives",
  p(r"If \(f(x)\) is a non-zero polynomial of degree four, having local extreme points at \(x = -1, 0, 1\); then the set \(S = \{x \in R : f(x) = f(0)\}\) contains exactly :"),
  opts(r"four rational numbers.", r"two irrational and two rational numbers.",
       r"two irrational and one rational number.", r"four irrational numbers."),
  ["C"],
  p(r"Four degree polynomial function \(f(x)\) have local extreme points at \(x = -1, 0, 1\)",
    r"\(\therefore f'(x) = \lambda(x + 1)(x - 0)(x - 1) = \lambda(x^3 - x)\)",
    r"\(\Rightarrow f(x) = \lambda\left(\frac{x^4}{4} - \frac{x^2}{2}\right) + K\)",
    r"Now, \(f(x) = f(0)\)",
    r"\(\Rightarrow \lambda\left(\frac{x^4}{4} - \frac{x^2}{2}\right) + K = K\)",
    r"\(\Rightarrow \frac{x^4}{4} - \frac{x^2}{2} = 0\)",
    r"\(\Rightarrow x = 0, \pm\sqrt{2}\)",
    r"Two irrational and one rational number."))

q(9, "Permutations and Combinations",
  p(r"A committee of 11 members is to be formed from 8 males and 5 females. If m is the number of ways the committee is formed with at least 6 males and n is the number of ways the committee is formed with at least 3 females, then :"),
  opts(r"\(m + n = 68\)", r"\(m = n = 78\)", r"\(m = n = 68\)", r"\(n = m - 8\)"),
  ["B"],
  p(r"Given : (8 males, 5 females)",
    r"Committee to be selected = 11 members",
    r"m = no. of ways the committee is formed with at least 6 males.",
    r"\(\Rightarrow (6M, 5F)\) or \((7M, 4F)\) or \((8M, 3F)\)",
    r"\(= {}^8C_6 \times {}^5C_5 + {}^8C_7 \times {}^5C_4 + {}^8C_8 \times {}^5C_3 = 78\)",
    r"n = no. of ways the committee is formed with atleast 3 female",
    r"\(\Rightarrow (8M, 3F)\) or \((7M, 4F)\) or \((6M, 5F)\)",
    r"\(= {}^8C_8 \times {}^5C_3 + {}^8C_7 \times {}^5C_4 + {}^8C_6 \times {}^5C_5\)",
    r"\(= 10 + 40 + 28 = 78\)",
    r"\(\Rightarrow m = n = 78\)"))

q(10, "Integrals",
  p(r"The integral \(\int \sec^{2/3}x\,\mathrm{cosec}^{4/3}x\,dx\) is equal to : (Here C is a constant of integration)"),
  opts(r"\(-3\tan^{-1/3}x + C\)", r"\(-\frac{3}{4}\tan^{-4/3}x + C\)",
       r"\(3\tan^{-1/3}x + C\)", r"\(-3\cot^{-1/3}x + C\)"),
  ["A"],
  p(r"\(I = \int \sec^{2/3}x\,\mathrm{cosec}^{4/3}x\,dx\)",
    r"\(I = \int \frac{dx}{(\sin x)^{4/3}(\cos x)^{2/3}}dx\)",
    r"\(I = \int \frac{dx}{\left(\frac{\sin x}{\cos x}\right)^{4/3} \cdot \cos^2 x}\)",
    r"\(I = \int \frac{\sec^2 x\,dx}{(\tan x)^{4/3}}\)",
    r"put \(\tan x = t \Rightarrow \sec^2 x\,dx = dt\)",
    r"\(I = \int \frac{dt}{t^{4/3}} = \frac{t^{-1/3}}{(-1/3)} + C\)",
    r"\(I = \frac{-3}{(\tan x)^{1/3}} + C\)"))

at(26)

q(11, "Complex Numbers and Quadratic Equations",
  p(r"Let \(p, q \in R\). If \(2 - \sqrt{3}\) is a root of the quadratic equation, \(x^2 + px + q = 0\), then :"),
  opts(r"\(p^2 - 4q + 12 = 0\)", r"\(q^2 - 4p - 16 = 0\)", r"\(q^2 + 4p + 14 = 0\)", r"\(p^2 - 4q - 12 = 0\)"),
  ["D"],
  p(r"If one root of equation \(x^2 + px + q = 0\) is \(2 - \sqrt{3}\)",
    r"then other root will be \(2 + \sqrt{3}\)",
    r"\(\therefore\) equation \(x^2 - 4x + 1 = 0\)",
    r"\(\Rightarrow p = -4\) and \(q = 1\)",
    r"\(\Rightarrow p^2 - 4q - 12 = 0\)"))

q(12, "Continuity and Differentiability",
  p(r"Let \(f(x) = 15 - |x - 10|\); \(x \in R\). Then the set of all values of x, at which the function, \(g(x) = f(f(x))\) is not differentiable, is :"),
  opts(r"\(\{10, 15\}\)", r"\(\{5, 10, 15\}\)", r"\(\{10\}\)", r"\(\{5, 10, 15, 20\}\)"),
  ["B"],
  p(r"\(f(x) = 15 - |x - 10|\)",
    r"\(g(x) = f[f(x)] = 15 - |f(x) - 10|\)",
    r"\(= 15 - |15 - |x - 10| - 10|\)",
    r"\(= 15 - |5 - |x - 10||\)",
    img(12, 26, (185, 825, 700, 1075), "graph of g(x): a W-shaped broken line with peaks at (5, 15) and (15, 15), a valley at (10, 10), and the x-axis crossings at (5, 0) and (15, 0)"),
    r"\(\therefore g(x)\) is not differentiable at \(x = 5, 10, 15\)"))

q(13, "Relations and Functions",
  p(r"Let \(\sum_{k=1}^{10} f(a + k) = 16(2^{10} - 1)\), where the function f satisfies \(f(x + y) = f(x)f(y)\) for all natural numbers x, y and \(f(1) = 2\). Then the natural number 'a' is :"),
  opts(r"2", r"3", r"16", r"4"),
  ["B"],
  p(r"Given \(f(1) = 2\) and \(f(x + y) = f(x) \cdot f(y)\)",
    r"at \(x = 1, y = 1 \Rightarrow f(2) = f(1) \cdot f(1) = 2^2\)",
    r"\(x = 2, y = 1 \Rightarrow f(3) = f(2) \cdot f(1) = 2^3\)",
    r"\(\ldots\)",
    r"\(\ldots\)",
    r"\(f(n) = 2^n\)",
    r"Now \(\sum_{k=1}^{10} f(a + k) = 16(2^{10} - 1)\)",
    r"\(\Rightarrow f(a + 1) + f(a + 2) + \ldots + f(a + 10) = 16(2^{10} - 1)\)",
    r"\(\Rightarrow 2^{a+1} + 2^{a+2} + \ldots + 2^{a+10} = 16(2^{10} - 1)\)",
    r"\(\Rightarrow 2^a[2^1 + 2^2 + \ldots + 2^{10}] = 16(2^{10} - 1)\)",
    r"\(\Rightarrow 2^a\left[\frac{2(2^{10} - 1)}{2 - 1}\right] = 16(2^{10} - 1)\)",
    r"\(\Rightarrow 2^{a+1} = 16\)",
    r"\(\Rightarrow a = 3\)"))

at(27)

q(14, "Statistics",
  p(r"If the standard deviation of the numbers \(-1, 0, 1, k\) is \(\sqrt{5}\) where \(k \gt 0\), then k is equal to :"),
  opts(r"\(\sqrt{6}\)", r"\(2\sqrt{\frac{10}{3}}\)", r"\(4\sqrt{\frac{5}{3}}\)", r"\(2\sqrt{6}\)"),
  ["D"],
  p(r"\(S.D. = \sqrt{\frac{1}{n}\sum x_i^2 - (\bar{x})^2}\)",
    r"Now mean \(\bar{x} = \frac{-1 + 0 + 1 + k}{4} = \frac{k}{4}\)",
    r"Given that \(S.D. = \sqrt{5}\)",
    r"\(\Rightarrow \sqrt{5} = \sqrt{\frac{1}{4}(1 + 0 + 1 + k^2) - \frac{k^2}{16}}\)",
    r"\(\Rightarrow 5 = \frac{2 + k^2}{4} - \frac{k^2}{16}\)",
    r"\(\Rightarrow 80 = 8 + 4k^2 - k^2\)",
    r"\(\Rightarrow 3k^2 = 72 \Rightarrow k^2 = 24\)",
    r"\(\Rightarrow k = \pm 2\sqrt{6}\)",
    r"\(k = 2\sqrt{6}\) (\(\because k \gt 0\))"))

q(15, "Conic Sections",
  p(r"If the line \(y = mx + 7\sqrt{3}\) is normal to the hyperbola \(\frac{x^2}{24} - \frac{y^2}{18} = 1\), then a value of m is :"),
  opts(r"\(\frac{3}{\sqrt{5}}\)", r"\(\frac{2}{\sqrt{5}}\)", r"\(\frac{\sqrt{5}}{2}\)", r"\(\frac{\sqrt{15}}{2}\)"),
  ["B"],
  p(r"Equation of normal of hyperbola in slope form is \(y = mx \pm \frac{m(a^2 + b^2)}{\sqrt{a^2 - b^2m^2}}\)",
    r"\(\therefore 7\sqrt{3} = \frac{42m}{\sqrt{24 - 18m^2}}\)",
    r"\(\Rightarrow 72 - 54m^2 = 36m^2\)",
    r"\(\Rightarrow 72 = 90m^2\)",
    r"\(\Rightarrow m^2 = \frac{72}{90} = \frac{4}{5}\)",
    r"\(\Rightarrow m = \pm\frac{2}{\sqrt{5}}\)",
    r"\(m = \frac{2}{\sqrt{5}}\)"))

at(28)

q(16, "Matrices",
  p(r"If \(\begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix}\begin{bmatrix} 1 & 2 \\ 0 & 1 \end{bmatrix}\begin{bmatrix} 1 & 3 \\ 0 & 1 \end{bmatrix} \cdots \begin{bmatrix} 1 & n-1 \\ 0 & 1 \end{bmatrix} = \begin{bmatrix} 1 & 78 \\ 0 & 1 \end{bmatrix}\), then the inverse of \(\begin{bmatrix} 1 & n \\ 0 & 1 \end{bmatrix}\) is :"),
  opts(r"\(\begin{bmatrix} 1 & 0 \\ 12 & 1 \end{bmatrix}\)", r"\(\begin{bmatrix} 1 & 2 \\ 13 & 1 \end{bmatrix}\)",
       r"\(\begin{bmatrix} 1 & -12 \\ 0 & 1 \end{bmatrix}\)", r"\(\begin{bmatrix} 1 & -13 \\ 0 & 1 \end{bmatrix}\)"),
  ["D"],
  p(r"\(\begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix}\begin{bmatrix} 1 & 2 \\ 0 & 1 \end{bmatrix}\begin{bmatrix} 1 & 3 \\ 0 & 1 \end{bmatrix} \cdots \begin{bmatrix} 1 & n-1 \\ 0 & 1 \end{bmatrix} = \begin{bmatrix} 1 & 78 \\ 0 & 1 \end{bmatrix}\)",
    r"\(\Rightarrow \begin{bmatrix} 1 & 1 + 2 + 3 + \ldots + n - 1 \\ 0 & 1 \end{bmatrix} = \begin{bmatrix} 1 & 78 \\ 0 & 1 \end{bmatrix}\)",
    r"\(\Rightarrow 1 + 2 + 3 + \ldots + (n - 1) = 78\)",
    r"\(\Rightarrow \frac{n(n - 1)}{2} = 78\)",
    r"\(\Rightarrow n = 13\)",
    r"Now inverse of \(\begin{bmatrix} 1 & n \\ 0 & 1 \end{bmatrix}\) i.e. \(\begin{bmatrix} 1 & 13 \\ 0 & 1 \end{bmatrix}\) is \(\begin{bmatrix} 1 & -13 \\ 0 & 1 \end{bmatrix}\)"))

q(17, "Continuity and Differentiability",
  p(r"If the function f defined on \(\left(\frac{\pi}{6}, \frac{\pi}{3}\right)\) by \(f(x) = \begin{cases} \frac{\sqrt{2}\cos x - 1}{\cot x - 1}, & x \neq \frac{\pi}{4} \\ k, & x = \frac{\pi}{4} \end{cases}\) is continuous, then k is equal to :"),
  opts(r"\(\frac{1}{\sqrt{2}}\)", r"1", r"\(\frac{1}{2}\)", r"2"),
  ["C"],
  p(r"\(\lim_{x \to \frac{\pi}{4}}\left(\frac{\sqrt{2}\cos x - 1}{\cot x - 1}\right) = f\left(\frac{\pi}{4}\right)\)",
    r"\(\Rightarrow \lim_{x \to \frac{\pi}{4}} \frac{\sqrt{2}\cos x - 1}{\cot x - 1} = k\)",
    r"using L-Hospital Rule",
    r"\(\Rightarrow \lim_{x \to \frac{\pi}{4}} \frac{\sqrt{2}(-\sin x)}{-\mathrm{cosec}^2 x} = k\)",
    r"\(\Rightarrow \sqrt{2}\left(\frac{1}{\sqrt{2}}\right)^3 = k\)",
    r"\(\Rightarrow k = \frac{1}{2}\)"))

at(29)

q(18, "Probability",
  p(r"Four persons can hit a target correctly with probabilities \(\frac{1}{2}, \frac{1}{3}, \frac{1}{4}\) and \(\frac{1}{8}\) respectively. If all hit at the target independently, then the probability that the target would be hit, is :"),
  opts(r"\(\frac{25}{192}\)", r"\(\frac{25}{32}\)", r"\(\frac{7}{32}\)", r"\(\frac{1}{192}\)"),
  ["B"],
  p(r"Let four persons are A, B, C, D.",
    r"Probability of Hitting target = 1 \(-\) (None of four person Hit the target)",
    r"\(= 1 - P(\overline{A}) \cdot P(\overline{B}) \cdot P(\overline{C}) \cdot P(\overline{D})\)",
    r"\(= 1 - \frac{1}{2} \cdot \frac{2}{3} \cdot \frac{3}{4} \cdot \frac{7}{8}\)",
    r"\(= \frac{25}{32}\)"))

q(19, "Conic Sections",
  p(r"If one end of a focal chord of the parabola, \(y^2 = 16x\) is at \((1, 4)\), then the length of this focal chord is :"),
  opts(r"24", r"20", r"25", r"22"),
  ["C"],
  p(r"Parabola \(y^2 = 16x\)",
    r"\(\{4a = 16 \Rightarrow a = 4\}\)",
    img(19, 29, (455, 650, 780, 885), "the parabola y squared equals 16x opening to the right, with the focal chord from P(1, 4) equal to (a t squared, 2 a t) through the focus S(4, 0) to the other end below the x-axis"),
    r"One end \((at^2, 2at) = (1, 4)\)",
    r"\(\Rightarrow 2at = 4\)",
    r"\(\Rightarrow 2(4)t = 4\)",
    r"\(\Rightarrow t = 1/2\)",
    r"Length of focal chord \(= a\left(t + \frac{1}{t}\right)^2 = 4\left(\frac{1}{2} + 2\right)^2 = 25\)"))

q(20, "Determinants",
  p(r"Let \(\alpha\) and \(\beta\) be the roots of the equation \(x^2 + x + 1 = 0\). Then for \(y \neq 0\) in R, \(\begin{vmatrix} y + 1 & \alpha & \beta \\ \alpha & y + \beta & 1 \\ \beta & 1 & y + \alpha \end{vmatrix}\) is equal to :"),
  opts(r"\(y(y^2 - 3)\)", r"\(y^3\)", r"\(y(y^2 - 1)\)", r"\(y^3 - 1\)"),
  ["B"],
  p(r"Roots of eq<sup>n</sup>. \(x^2 + x + 1 = 0\) are \(\alpha\) and \(\beta\)",
    r"\(\alpha, \beta = \frac{-1 \pm \sqrt{1 - 4}}{2} = \frac{-1 \pm i\sqrt{3}}{2}\)",
    r"\(\Rightarrow \alpha = \omega, \beta = \omega^2\) (complex cube root of unity)",
    r"\(\Delta = \begin{vmatrix} y + 1 & \omega & \omega^2 \\ \omega & y + \omega^2 & 1 \\ \omega^2 & 1 & y + \omega \end{vmatrix}\)",
    r"\(R_1 \to R_1 + R_2 + R_3\)",
    r"\(\Rightarrow \Delta = \begin{vmatrix} y & y & y \\ \omega & y + \omega^2 & 1 \\ \omega^2 & 1 & y + \omega \end{vmatrix}\) (\(\because 1 + \omega + \omega^2 = 0\))",
    r"\(\Rightarrow \Delta = y\begin{vmatrix} 1 & 1 & 1 \\ \omega & y + \omega^2 & 1 \\ \omega^2 & 1 & y + \omega \end{vmatrix}\)",
    r"\(\Delta = y(y^2)\)",
    r"\(\Delta = y^3\)"))

at(30)

q(21, "Complex Numbers and Quadratic Equations",
  p(r"All the points in the set \(S = \left\{\frac{\alpha + i}{\alpha - i} : \alpha \in R\right\}\) (\(i = \sqrt{-1}\)) lie on a :"),
  opts(r"circle whose radius is 1.", r"straight line whose slope is 1.",
       r"straight line whose slope is \(-1\).", r"circle whose radius is \(\sqrt{2}\)."),
  ["A"],
  p(r"Let \(\frac{\alpha + i}{\alpha - i} = z\)",
    r"\(\Rightarrow \left|\frac{\alpha + i}{\alpha - i}\right| = |z|\)",
    r"\(\Rightarrow |z| = 1\)",
    r"\(\Rightarrow\) Circle of radius = 1"))

q(22, "Integrals",
  p(r"The value of \(\int_0^{\pi/2} \frac{\sin^3 x}{\sin x + \cos x}dx\) is :"),
  opts(r"\(\frac{\pi - 2}{8}\)", r"\(\frac{\pi - 1}{2}\)", r"\(\frac{\pi - 1}{4}\)", r"\(\frac{\pi - 2}{4}\)"),
  ["C"],
  p(r"\(I = \int_0^{\pi/2} \frac{\sin^3 x}{\sin x + \cos x}dx\) \(\ldots(1)\)",
    r"\(I = \int_0^{\pi/2} \frac{\sin^3\left(\frac{\pi}{2} - x\right)}{\sin\left(\frac{\pi}{2} - x\right) + \cos\left(\frac{\pi}{2} - x\right)}dx\)",
    r"\(I = \int_0^{\pi/2} \frac{\cos^3 x}{\cos x + \sin x}dx\) \(\ldots(2)\)",
    r"Adding (1) &amp; (2) we get",
    r"\(\Rightarrow 2I = \int_0^{\pi/2}\left(\frac{\sin^3 x + \cos^3 x}{\sin x + \cos x}\right)dx\)",
    r"\(\Rightarrow 2I = \int_0^{\pi/2} \frac{(\sin x + \cos x)(\sin^2 x + \cos^2 x - \sin x\cos x)}{(\sin x + \cos x)}dx\)",
    r"\(\Rightarrow 2I = \int_0^{\pi/2}(1 - \sin x\cos x)dx\)",
    r"\(\Rightarrow 2I = \int_0^{\pi/2}\left(1 - \frac{1}{2}\sin 2x\right)dx\)",
    r"\(\Rightarrow 2I = \left(x + \frac{\cos 2x}{4}\right)_0^{\pi/2}\)",
    r"\(\Rightarrow 2I = \left(\frac{\pi}{2} - \frac{1}{4}\right) - \left(\frac{1}{4}\right) = \frac{\pi}{2} - \frac{1}{2}\)",
    r"\(\Rightarrow I = \left(\frac{\pi - 1}{4}\right)\)"))

at(31)

q(23, "Trigonometric Functions",
  p(r"The value of \(\cos^2 10^\circ - \cos 10^\circ \cos 50^\circ + \cos^2 50^\circ\) is :"),
  opts(r"\(\frac{3}{2}(1 + \cos 20^\circ)\)", r"\(3/2\)", r"\(3/4\)", r"\(\frac{3}{4} + \cos 20^\circ\)"),
  ["C"],
  p(r"\(\cos^2 10^\circ - \cos 10^\circ \cos 50^\circ + \cos^2 50^\circ\)",
    r"\(= \frac{1}{2}[2\cos^2 10^\circ - 2\cos 10^\circ \cos 50^\circ + 2\cos^2 50^\circ]\)",
    r"\(= \frac{1}{2}[(1 + \cos 20^\circ) - (\cos 60^\circ + \cos 40^\circ) + (1 + \cos 100^\circ)]\)",
    r"\(= \frac{1}{2}[2 - \cos 60^\circ + \cos 20^\circ + (\cos 100^\circ - \cos 40^\circ)]\)",
    r"\(= \frac{1}{2}\left[2 - \frac{1}{2} + \cos 20^\circ + 2\sin 70^\circ \sin(-30^\circ)\right]\)",
    r"\(= \frac{1}{2}\left[\frac{3}{2} + \cos 20^\circ - \sin 70^\circ\right]\)",
    r"\(= \frac{1}{2}\left[\frac{3}{2} + \cos 20^\circ - \sin(90^\circ - 20^\circ)\right]\)",
    r"\(= \frac{3}{4}\)"))

q(24, "Sequences and Series",
  p(r"Let the sum of the first n terms of a non-constant A.P., \(a_1, a_2, a_3, \ldots\) be \(50n + \frac{n(n - 7)}{2}A\), where A is a constant. If d is the common difference of this A.P., then the ordered pair \((d, a_{50})\) is equal to :"),
  opts(r"\((50, 50 + 46A)\)", r"\((50, 50 + 45A)\)", r"\((A, 50 + 45A)\)", r"\((A, 50 + 46A)\)"),
  ["D"],
  p(r"\(S_n = 50n + \frac{n(n - 7)}{2}A\)",
    r"\(T_n = S_n - S_{n-1}\)",
    r"\(T_n = 50n + \left(\frac{n(n - 7)}{2}\right)A - 50(n - 1) - \left(\frac{(n - 1)(n - 8)}{2}\right)A\)",
    r"\(= 50 + \frac{A}{2}[n^2 - 7n - n^2 + 9n - 8]\)",
    r"\(= 50 + A(n - 4)\)",
    r"Now, \(d = T_n - T_{n-1}\)",
    r"\(= 50 + A(n - 4) - 50 - A(n - 5)\)",
    r"\(= A\)",
    r"and \(T_{50} = 50 + 46A\)",
    r"\((d, A_{50}) = (A, 50 + 46A)\)"))

at(32)

q(25, "Three Dimensional Geometry",
  p(r"If the line, \(\frac{x - 1}{2} = \frac{y + 1}{3} = \frac{z - 2}{4}\) meets the plane, \(x + 2y + 3z = 15\) at a point P, then the distance of P from the origin is :"),
  opts(r"\(\sqrt{5}/2\)", r"\(7/2\)", r"\(2\sqrt{5}\)", r"\(9/2\)"),
  ["D"],
  p(r"Line \(\frac{x - 1}{2} = \frac{y + 1}{3} = \frac{z - 2}{4} = k\) (say)",
    r"any point on this line \(P(2k + 1, 3k - 1, 4k + 2)\)",
    r"This point P lies on plane \(x + 2y + 3z = 15\)",
    r"\(\therefore (2k + 1) + 2(3k - 1) + 3(4k + 2) = 15\)",
    r"\(\Rightarrow 20k + 5 = 15\)",
    r"\(\Rightarrow 20k = 10\)",
    r"\(\Rightarrow k = 1/2\) \(\therefore P\left(2, \frac{1}{2}, 4\right)\)",
    r"Distance of P from origin is",
    r"\(= \sqrt{4 + \frac{1}{4} + 16} = \frac{9}{2}\)"))

q(26, "Three Dimensional Geometry",
  p(r"A plane passing through the points \((0, -1, 0)\) and \((0, 0, 1)\) and making an angle \(\frac{\pi}{4}\) with the plane \(y - z + 5 = 0\), also passes through the point :"),
  opts(r"\((\sqrt{2}, -1, 4)\)", r"\((-\sqrt{2}, 1, -4)\)", r"\((-\sqrt{2}, -1, -4)\)", r"\((\sqrt{2}, 1, 4)\)"),
  ["D"],
  p(r"Let \(ax + by + cz = 1\) be the eq<sup>n</sup>. of plane",
    r"it passed through \((0, -1, 0)\) and \((0, 0, 1)\)",
    r"\(\Rightarrow b = -1\) and \(c = 1\)",
    r"other plane is \(y - z + 5 = 0\)",
    r"Given that angle b/w them is \(\frac{\pi}{4}\)",
    r"\(\cos\theta = \left|\frac{\vec{a} \cdot \vec{b}}{|\vec{a}||\vec{b}|}\right|\)",
    r"\(\Rightarrow \frac{1}{\sqrt{2}} = \frac{|0 - 1 - 1|}{\sqrt{a^2 + 1 + 1}\sqrt{0 + 1 + 1}}\)",
    r"\(\Rightarrow a^2 + 2 = 4\)",
    r"\(\Rightarrow a = \pm\sqrt{2}\)",
    r"\(\therefore\) eq<sup>n</sup>. of plane \(\pm\sqrt{2}x - y + z = 1\)",
    r"Now for \(-\)ve sign",
    r"\(-\sqrt{2}(\sqrt{2}) - 1 + 4 = 1\)",
    r"\(\therefore (\sqrt{2}, 1, 4)\) satisfy the eq<sup>n</sup>. of plane."))

at(33)

q(27, "Application of Derivatives",
  p(r"If the tangent to the curve, \(y = x^3 + ax - b\) at the point \((1, -5)\) is perpendicular to the line, \(-x + y + 4 = 0\), then which one of the following points lies on the curve?"),
  opts(r"\((2, -2)\)", r"\((-2, 2)\)", r"\((-2, 1)\)", r"\((2, -1)\)"),
  ["A"],
  p(r"\(y = x^3 + ax - b\)",
    r"\((1, -5)\) lies on curve",
    r"\(\therefore -5 = 1 + a - b\)",
    r"\(\Rightarrow a - b = -6\) \(\ldots(1)\)",
    r"\(\frac{dy}{dx} = 3x^2 + a\)",
    r"Slope of tangent at \((1, -5)\)",
    r"\(\Rightarrow \frac{dy}{dx} = 3 + a\)",
    r"This tangent is perpendicular to \(-x + y + 4 = 0\)",
    r"\(\therefore (3 + a)(1) = -1\)",
    r"\(\Rightarrow a = -4\) \(\ldots(2)\)",
    r"By (1) &amp; (2) \(a = -4, b = 2\)",
    r"So, eq<sup>n</sup>. of curve \(y = x^3 - 4x - 2\)",
    r"\((2, -2)\) lies on this curve"))

q(28, "Binomial Theorem",
  p(r"If the fourth term in the Binomial expansion of \(\left(\frac{2}{x} + x^{\log_8 x}\right)^6\) \((x \gt 0)\) is \(20 \times 8^7\), then a value of x is :"),
  opts(r"\(8^2\)", r"\(8^3\)", r"8", r"\(8^{-2}\)"),
  ["A"],
  p(r"\(\left(\frac{2}{x} + x^{\log_8 x}\right)^6\) \((x \gt 0)\)",
    r"\(\Rightarrow T_4 = 20 \times 8^7\)",
    r"\(\Rightarrow {}^6C_3\left(\frac{2}{x}\right)^3\left(x^{\log_8 x}\right)^3 = 20 \times 8^7\)",
    r"\(\Rightarrow \frac{160}{x^3}x^{3\log_8 x} = 20 \times 8^7\)",
    r"\(\Rightarrow x^{3\log_8 x - 3} = 8^6\)",
    r"\(\Rightarrow x^{\log_2 x - 3} = 8^6 = 2^{18}\)",
    r"\(\Rightarrow \log_2\left(x^{\log_2 x - 3}\right) = \log_2 2^{18}\)",
    r"\(\Rightarrow (\log_2 x - 3)(\log_2 x) = 18\)",
    r"Let \(\log_2 x = t\)",
    r"\(\Rightarrow t^2 - 3t - 18 = 0\)",
    r"\(\Rightarrow t = 6, -3\)",
    r"\(\Rightarrow \log_2 x = 6\) \(\Rightarrow x = 2^6 = 8^2\)",
    r"\(\Rightarrow \log_2 x = -3\) \(\Rightarrow x = 2^{-3} = 1/8\)"))

q(29, "Application of Integrals",
  p(r"The area (in sq. units) of the region \(A = \{(x, y) : x^2 \leq y \leq x + 2\}\) is :"),
  opts(r"\(\frac{9}{2}\)", r"\(\frac{31}{6}\)", r"\(\frac{10}{3}\)", r"\(\frac{13}{6}\)"),
  ["A"],
  p(img(29, 34, (185, 110, 560, 390), "the parabola y equals x squared and the line y equals x plus 2 meeting at x equal to minus 1 and x equal to 2; the region between the parabola and the line is shaded"),
    r"\(x^2 \leq y \leq x + 2\)",
    r"\(x^2 = y;\ y = x + 2\)",
    r"\(\Rightarrow x^2 = x + 2\)",
    r"\(\Rightarrow x = 2, -1\)",
    r"So, area \(= \int_{-1}^{2}\{(x + 2) - x^2\}dx = \frac{9}{2}\)"))

at(34)

q(30, "Relations and Functions",
  p(r"If the function \(f : R - \{1, -1\} \to A\) defined by \(f(x) = \frac{x^2}{1 - x^2}\), is surjective, then A is equal to :"),
  opts(r"\(R - \{-1\}\)", r"\(R - [-1, 0)\)", r"\(R - (-1, 0)\)", r"\([0, \infty)\)"),
  ["B"],
  p(r"\(y = \frac{x^2}{1 - x^2}\)",
    r"\(\Rightarrow y - x^2y = x^2\)",
    r"\(\Rightarrow x^2 = \frac{y}{1 + y}\)",
    r"\(\Rightarrow x = \sqrt{\frac{y}{1 + y}}\) \(\Rightarrow \frac{y}{1 + y} \geq 0\)",
    r"\(\Rightarrow\) the sign scheme of \(\frac{y}{1 + y}\) is \(+\) for \(y \lt -1\), \(-\) for \(-1 \lt y \lt 0\) and \(+\) for \(y \gt 0\)",
    r"Range of y is \(R - [-1, 0)\)",
    r"For surjective function codomain = Range",
    r"\(\therefore\) A is \(R - [-1, 0)\)"))

paper.save()
