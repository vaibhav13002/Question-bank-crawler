"""23 Jan 2026 Shift 1, Maths (Q1-Q25), from Career Point's whole-paper PDF (Maths on pages 1-15)."""
from transcribe.kit import Paper, opts, p

paper = Paper("2026-01-23-s1-mat")
q, img, at = paper.q, paper.img, paper.at

at(1)

q(1, "Conic Sections",
  p(r"Let the domain of the function \(f(x) = \log_3\log_5\log_7(9x - x^2 - 13)\) be the interval (m, n). Let the hyperbola \(\frac{x^2}{a^2} - \frac{y^2}{b^2} = 1\) have eccentricity \(\frac{n}{3}\) and the length of the latus rectum \(\frac{8m}{3}\). Then \(b^2 - a^2\) is equal to :"),
  opts("5", "11", "9", "7"),
  ["D"],
  p(r"\(\log_5\left(\log_7\left(9x - x^2 - 13\right)\right) \gt 0\)",
    r"\(\Rightarrow 9x - x^2 - 13 \gt 7\)",
    r"\(x^3 - 9x + 20 \lt 0 \Rightarrow 4 \lt x \lt 5\)",
    "m = 4, n = 5",
    r"\(\Rightarrow e = \sqrt{1 + \frac{b^2}{a^2}} = \frac{5}{3} \Rightarrow \frac{b^2}{a^2} = \frac{25}{9} - 1 = \frac{16}{9}\)",
    r"\(\frac{b}{a} = \frac{4}{3}\)",
    r"\(\Rightarrow \frac{2b^2}{a} = \frac{8m}{3} \Rightarrow \frac{2b^2}{a} = \frac{32}{3}\)",
    r"\(\Rightarrow 2b^2 = \frac{32}{3} \times \frac{3b}{4} \Rightarrow b = 4, a = 3\)",
    r"\(b^2 - a^2 = 16 - 9 = 7\)"),
  note="Solution typo: x^3 - 9x + 20 < 0 should read x^2 - 9x + 20 < 0; the answer is unaffected.")

q(2, "Integrals",
  p(r"Let \(f(x) = \int \frac{\left(2 - x^2\right) \cdot e^x}{\left(\sqrt{1 + x}\right)(1 - x)^{3/2}}dx\). If \(f(0) = 0\), then \(f\left(\frac{1}{2}\right)\) is equal to :"),
  opts(r"\(\sqrt{3e} - 1\)", r"\(\sqrt{2e} + 1\)", r"\(\sqrt{2e} - 1\)", r"\(\sqrt{3e} + 1\)"),
  ["A"],
  p(r"\(\int e^x\left(\frac{\left(1 - x^2\right) + 1}{\sqrt{1 + x} \cdot (1 - x)^{3/2}}\right)dx\)",
    r"\(\int e^x\left(\frac{\left(1 - x^2\right)}{\sqrt{1 + x} \cdot (1 - x)^{3/2}} + \frac{1}{\sqrt{1 + x} \cdot (1 - x)^{3/2}}\right)dx\)",
    r"\(\int e^x\left(\sqrt{\frac{1 + x}{1 - x}} + \frac{1}{\sqrt{1 + x} \cdot (1 - x)^{3/2}}\right)dx\)",
    r"\(= e^x\sqrt{\frac{1 + x}{1 - x}} + C\)",
    r"\(f(x) = e^x\sqrt{\frac{1 + x}{1 - x}} - 1\)",
    r"\(f\left(\frac{1}{2}\right) = \sqrt{3e} - 1\)"))

at(2)

q(3, "Vector Algebra",
  p(r"Let \(\vec{a} = -\hat{i} + \hat{j} + 2\hat{k}\), \(\vec{b} = \hat{i} - \hat{j} - 3\hat{k}\), \(\vec{c} = \vec{a} \times \vec{b}\) and \(\vec{d} = \vec{c} \times \vec{a}\). Then \(\left(\vec{a} - \vec{b}\right) \cdot \vec{d}\) is equal to :"),
  opts("4", "-4", "-2", "2"),
  ["C"],
  p(r"\(\vec{d} = \left(\vec{a} \times \vec{b}\right) \times \vec{a}\)",
    r"\(\vec{d} = \left(a^2\right)\vec{b} - \left(\vec{a} \cdot \vec{b}\right)\vec{a}\)",
    r"\(\vec{d} = 6\vec{b} + 8\vec{a}\)",
    r"\(\left(\vec{a} - \vec{b}\right) \cdot \vec{d} = \left(\vec{a} - \vec{b}\right) \cdot \left(6\vec{b} + 8\vec{a}\right)\)",
    r"\(= 8a^2 - 6b^2 - 2\vec{a} \cdot \vec{b}\)",
    r"\(= 48 - 66 + 16 = -2\)"))

q(4, "Straight Lines",
  p(r"A rectangle is formed by the lines \(x = 0, y = 0\), \(x = 3\) and \(y = 4\). Let the line L be perpendicular to \(3x + y + 6 = 0\) and divide the area of the rectangle into two equal parts. Then the distance of the point \(\left(\frac{1}{2}, -5\right)\) from the line L is equal to :"),
  opts(r"\(2\sqrt{5}\)", r"\(3\sqrt{10}\)", r"\(\sqrt{10}\)", r"\(2\sqrt{10}\)"),
  ["D"],
  p(img(4, 2, (195, 830, 455, 1010), "rectangle bounded by the axes, x = 3 and y = 4"),
    r"Line is \(y = \frac{x}{3} + C\)",
    r"Line passes through \(\left(\frac{3}{2}, 2\right)\)",
    r"\(2 = \frac{1}{2} + C \Rightarrow C = \frac{3}{2}\)",
    r"\(y = \frac{x}{3} + \frac{3}{2}\)",
    r"\(\Rightarrow 6y = 2x + 9\)",
    r"Line is \(2x - 6y + 9 = 0\) &amp;",
    r"Dist \(= \left|\frac{1 + 30 + 9}{\sqrt{40}}\right| = \sqrt{40} = 2\sqrt{10}\)"))

at(3)

q(5, "Conic Sections",
  p(r"Let the line \(y - x = 1\) intersect the ellipse \(\frac{x^2}{2} + \frac{y^2}{1} = 1\) at the points A and B. Then the angle made by the line segment AB at the center of the ellipse is :"),
  opts(r"\(\pi - \tan^{-1}\left(\frac{1}{4}\right)\)", r"\(\frac{\pi}{2} + \tan^{-1}\left(\frac{1}{4}\right)\)",
       r"\(\frac{\pi}{2} + 2\tan^{-1}\left(\frac{1}{4}\right)\)", r"\(\frac{\pi}{2} - \tan^{-1}\left(\frac{1}{4}\right)\)"),
  ["B"],
  p(img(5, 3, (180, 318, 470, 540), "ellipse with the line through A(0, 1) and B, angle AOB at the centre O"),
    r"By solving line &amp; equation of ellipse we get \(x = 0\) &amp; \(x = -\frac{4}{3}\)",
    r"\(\therefore B\left(-\frac{4}{3}, -\frac{1}{3}\right)\)",
    r"\(m_{OB} = \tan\theta = \frac{1}{4}\)",
    r"\(\because \angle AOB = \frac{\pi}{2} + \theta = \frac{\pi}{2} + \tan^{-1}\frac{1}{4}\)"))

q(6, "Relations and Functions",
  p(r"Let \(A = \lbrace -2, -1, 0, 1, 2, 3, 4\rbrace\). Let R be a relation on A defined by xRy if and only if \(2x + y \le 2\). Let \(\ell\) be the number of elements in R. Let m and n be the minimum number of elements required to be added in R to make it reflexive and symmetric relations respectively. Then \(\ell + m + n\) is equal to :"),
  opts("32", "34", "33", "35"),
  ["C"],
  p(r"\(R = \lbrace (-2, a), (-1, b), (0, c), (1, d), (2, e)\rbrace\)",
    r"\(a = \lbrace -2, -1, 0, 1, 2, 3, 4\rbrace\); \(b = \lbrace -2, -1, 0, 1, 2, 3, 4\rbrace\)",
    r"\(c = \lbrace -2, -1, 0, 1, 2\rbrace\); \(d = \lbrace -2, -1, 0\rbrace\)",
    r"\(e = \lbrace -2\rbrace\)",
    r"\(\therefore\) No. of elements in R \(= 7 + 7 + 5 + 3 + 1 = 23 = \ell\)",
    r"Minimum number of element to be added to make it reflexive \(= m = 4 \Rightarrow \lbrace (1, 1), (2, 2), (3, 3), (4, 4)\rbrace\)",
    r"minimum number of element to be added to make it symmetric \(= n = 6\)",
    "for 'n'",
    r"\(\Rightarrow R = \lbrace (3, -2), (4, -2), (2, -1), (2, 0), (3, -1), (4, -1)\rbrace\)",
    r"\(\therefore \ell + m + n = 23 + 4 + 6 = 33\)"))

at(4)

q(7, "Differential Equations",
  p(r"Let \(y = y(x)\) be the solution of the differential equation \(x^4dy + \left(4x^3y + 2\sin x\right)dx = 0, x \gt 0, y\left(\frac{\pi}{2}\right) = 0\). Then \(\pi^4y\left(\frac{\pi}{3}\right)\) is equal to :"),
  opts("81", "92", "64", "72"),
  ["A"],
  p(r"\(\left(x^4dy + 4x^3ydx\right) = -2\sin x\,dx\)",
    r"\(\Rightarrow \int d\left(x^4y\right) = \int -2\sin x\,dx\)",
    r"\(\Rightarrow x^4y = 2\cos x + c\)",
    r"\(\Rightarrow x^4f(x) = 2\cos x + c\)",
    r"As \(f\left(\frac{\pi}{2}\right) = 0\)",
    r"So, \(c = 0\)",
    r"\(\left(\frac{\pi}{3}\right)^4f\left(\frac{\pi}{3}\right) = 2\cos\frac{\pi}{3}\)",
    r"\(\pi^4f\left(\frac{\pi}{3}\right) = 81\)"))

q(8, "Complex Numbers and Quadratic Equations",
  p(r"If \(\alpha\) and \(\beta(\alpha \lt \beta)\) are the roots of the equation \(\left(-2 + \sqrt{3}\right)\left(\left|\sqrt{x} - 3\right|\right) + \left(x - 6\sqrt{x}\right) + \left(9 - 2\sqrt{3}\right) = 0\), \(x \ge 0\), then \(\sqrt{\frac{\beta}{\alpha}} + \sqrt{\alpha\beta}\) is equal to :"),
  opts("8", "9", "10", "11"),
  ["C"],
  p(r"\(\left(x - 6\sqrt{x} + 9\right) - \left(2 - \sqrt{3}\right)\left|\sqrt{x} - 3\right| - 2\sqrt{3} = 0\)",
    r"\(\Rightarrow \left|\sqrt{x} - 3\right|^2 - \left(2 - \sqrt{3}\right)\left|\sqrt{x} - 3\right| - 2\sqrt{3} = 0\)",
    r"\(\Rightarrow \left|\sqrt{x} - 3\right| = 2\) or \(\left|\sqrt{x} - 3\right| = -\sqrt{3}\) (not possible)",
    r"\(\Rightarrow \sqrt{x} = 1\) or 5",
    r"\(\Rightarrow x = 1\) or 25",
    r"\(\Rightarrow \alpha = 1\) and \(\beta = 25\)",
    "<b>Aliter:</b>",
    r"Let .., let \(\sqrt{x} = t \Rightarrow t \ge 3\)",
    r"\(\left(\sqrt{3} - 2\right)(t - 3) + (t - 3)^2 - 2\sqrt{3} = 0\)",
    r"Let \(t - 3 = u\)",
    r"\(u^2 + \left(\sqrt{3} - 2\right)u - 2\sqrt{3} = 0\)",
    r"\(u = 2\), or \(u = -\sqrt{3}\)",
    r"\(\Rightarrow t - 3 = 2\) or \(t - 3 = -\sqrt{3}\)",
    r"\(\Rightarrow t = 5\) or \(t = 3 - \sqrt{3}\) (rejected)",
    r"\(\Rightarrow x = 25\)",
    r"Now let \(0 \lt x \lt 9\),",
    r"\(-\left(\sqrt{3} - 2\right)(t - 3) + (t - 3)^2 - 2\sqrt{3} = 0\)",
    r"let \(t - 3 = u\)",
    r"\(u^2 - \left(\sqrt{3} - 2\right)u - 2\sqrt{3} = 0\)",
    r"\(\Rightarrow u = \sqrt{3}\) or \(u = -2\)",
    r"\(\Rightarrow t = 3 + \sqrt{3}\) (rejected) or \(t - 3 = -2\)",
    r"\(t = 1 \Rightarrow x = 1\)",
    r"\(\alpha = 1, \beta = 25\)",
    r"Now \(\sqrt{\frac{\beta}{\alpha}} + \sqrt{\alpha\beta} = \sqrt{25} + \sqrt{25} = 10\)"))

at(5)

q(9, "Continuity and Differentiability",
  p(r"Let \(f(x) = \begin{cases} \frac{ax^2 + 2ax + 3}{4x^2 + 4x - 3}, & x \ne -\frac{3}{2}, \frac{1}{2} \\ b & x = -\frac{3}{2}, \frac{1}{2} \end{cases}\) be continuous at \(x = -\frac{3}{2}\). If \(f \circ f(x) = \frac{7}{5}\), then x is equal to :"),
  opts("2", "1", "0", "1.4"),
  ["B"],
  p(r"\(f(x) = \begin{cases} \frac{ax^2 + 2ax + 3}{(2x - 1)(2x + 3)} & ; x \ne \frac{-3}{2}, \frac{1}{2} \\ b & ; x = \frac{-3}{2}, \frac{1}{2} \end{cases}\)",
    r"for continuous at \(x = \frac{-3}{2}\)",
    r"LHL = RHL = \(f\left(\frac{-3}{2}\right)\)",
    r"\(\Rightarrow \lim_{x \to \frac{-3}{2}} \frac{\left(ax^2 + 2ax + 3\right)}{(2x - 1)(2x + 3)}\)",
    r"at \(x = \frac{-3}{2} \Rightarrow\) Numerator = 0",
    r"\(a\left(\frac{-3}{2}\right)^2 + 2a\left(\frac{-3}{2}\right) + 3 = 0\)",
    r"\(\frac{9}{4}a - 3a + 3 = 0\)",
    r"\(\frac{3a}{4} = 3 \Rightarrow a = 4\)",
    r"\(\therefore f(x) = \begin{cases} \frac{4x^2 + 8x + 3}{(2x - 1)(2x + 3)} & ; x \ne \frac{-3}{2}, \frac{1}{2} \\ b & ; x = \frac{-3}{2}, \frac{1}{2} \end{cases}\)",
    r"\(f(x) = \begin{cases} \frac{(2x + 1)(2x + 3)}{(2x - 1)(2x + 3)} & ; x \ne \frac{-3}{2}, \frac{1}{2} \\ b & ; x = \frac{-3}{2}, \frac{1}{2} \end{cases}\)",
    r"\(f \circ f(x) = f\left(\frac{2x + 1}{2x - 1}\right) = \frac{2\left(\frac{2x + 1}{2x - 1}\right) + 1}{2\left(\frac{2x + 1}{2x - 1}\right) - 1}\)",
    r"\(= \frac{6x + 1}{2x + 3} = \frac{7}{5}\)",
    r"So \(x = 1\) Ans."))

at(6)

q(10, "Integrals",
  p(r"The value of the integral \(\int_{\frac{\pi}{24}}^{\frac{5\pi}{24}} \frac{dx}{1 + \sqrt[3]{\tan 2x}}\) is :"),
  opts(r"\(\frac{\pi}{12}\)", r"\(\frac{\pi}{18}\)", r"\(\frac{\pi}{6}\)", r"\(\frac{\pi}{3}\)"),
  ["A"],
  p(r"\(I = \int_{\frac{\pi}{24}}^{\frac{5\pi}{24}} \frac{dx}{1 + \sqrt[3]{\tan 2x}}\) ....(1)",
    "Apply king",
    r"\(I = \int_{\frac{\pi}{24}}^{\frac{5\pi}{24}} \frac{dx}{1 + \sqrt[3]{\tan 2\left(\frac{\pi}{4} - x\right)}}\)",
    r"\(= \int_{\frac{\pi}{24}}^{\frac{5\pi}{24}} \frac{dx}{1 + \sqrt[3]{\cot 2x}}\) ....(2)",
    r"Add (1) + (2) \(\Rightarrow 2I = \int_{\frac{\pi}{24}}^{\frac{5\pi}{24}} (1)dx\)",
    r"\(I = \frac{1}{2}\left(\frac{\pi}{6}\right) = \frac{\pi}{12}\)"))

at(7)

q(11, "Determinants",
  p("Among the statements :",
    r"I : If \(\begin{vmatrix} 1 & \cos\alpha & \cos\beta \\ \cos\alpha & 1 & \cos\gamma \\ \cos\beta & \cos\gamma & 1 \end{vmatrix} = \begin{vmatrix} 0 & \cos\alpha & \cos\beta \\ \cos\alpha & 0 & \cos\gamma \\ \cos\beta & \cos\gamma & 0 \end{vmatrix}\), then \(\cos^2\alpha + \cos^2\beta + \cos^2\gamma = \frac{3}{2}\), and",
    r"II : If \(\begin{vmatrix} x^2 + x & x + 1 & x - 2 \\ 2x^2 + 3x - 1 & 3x & 3x - 3 \\ x^2 + 2x + 3 & 2x - 1 & 2x - 1 \end{vmatrix} = px + q\), then \(p^2 = 196q^2\),"),
  opts("both are false", "only II is true", "both are true", "only I is true"),
  ["A"],
  p(r"Let \(\cos\alpha = x\), \(\cos\beta = y\), \(\cos\gamma = z\)",
    r"\(\begin{vmatrix} 0 & x & y \\ x & 0 & z \\ y & z & 0 \end{vmatrix} = \begin{vmatrix} 1 & x & y \\ x & 1 & z \\ y & z & 1 \end{vmatrix}\)",
    "Expanding both sides, we get",
    r"\(x^2 + y^2 + z^2 = 1\)",
    r"i.e. \(\cos^2\alpha + \cos^2\beta + \cos^2\gamma = 1\)",
    "Statement 1 is false",
    "Now,",
    r"\(\begin{vmatrix} x^2 + x & 1 + x & x - 2 \\ 2x^2 + 3x - 1 & 3x & 3x - 3 \\ x^2 + 2x + 3 & 2x - 1 & 2x - 1 \end{vmatrix} = px + q\)",
    r"Put \(x = 0\) both sides",
    r"\(q = \begin{vmatrix} 0 & 1 & -2 \\ -1 & 0 & -3 \\ 3 & -1 & -1 \end{vmatrix}\)",
    r"\(\Rightarrow q = -12\)",
    r"Now put \(x = 1\) both sides",
    r"\(p + q = \begin{vmatrix} 2 & 2 & -1 \\ 4 & 3 & 0 \\ 6 & 1 & 1 \end{vmatrix} = 12\)",
    r"\(\Rightarrow p = 24\)",
    r"Now \(\frac{p^2}{q^2} = \left(\frac{24}{12}\right)^2 = 4 \Rightarrow p^2 = 4q^2\)",
    r"\(\Rightarrow p^2 \ne 196q^2\)",
    "Statement (2) is false",
    "Correct option (1)"))

at(8)

q(12, "Binomial Theorem",
  p(r"The value of \(\frac{{}^{100}C_{50}}{51} + \frac{{}^{100}C_{51}}{52} + \ldots + \frac{{}^{100}C_{100}}{101}\) is :"),
  opts(r"\(\frac{2^{101}}{100}\)", r"\(\frac{2^{100}}{100}\)", r"\(\frac{2^{101}}{101}\)", r"\(\frac{2^{100}}{101}\)"),
  ["D"],
  p(r"\(S = \sum_{r=50}^{100} \frac{{}^{100}C_r}{r + 1} = \sum_{r=50}^{100} \frac{1}{r + 1} \cdot \frac{r + 1}{101} \cdot {}^{101}C_{r+1}\)",
    r"\(S = \frac{1}{101}\sum_{r=50}^{100} {}^{101}C_{r+1}\)",
    r"\(= \frac{1}{101} \times \frac{2^{101}}{2} = \frac{2^{100}}{101}\)",
    "Option (4)"))

q(13, "Statistics",
  p(r"Let the mean and variance of 8 numbers \(-10, -7, -1, x, y, 9, 2, 16\) be \(\frac{7}{2}\) and \(\frac{293}{4}\), respectively. Then the mean of 4 numbers \(x, y, x + y + 1, |x - y|\) is:"),
  opts("11", "9", "10", "12"),
  ["A"],
  p(r"Mean \(= \frac{-18 + x + y + 2 + 9 + 16}{8} = \frac{7}{2}\)",
    r"\(= \frac{x + y + 9}{8} = \frac{7}{2} \Rightarrow x + y + 9 = 28\) ....(1)",
    r"Variance \(= \frac{\sum z_i^2}{8} - (\mu)^2 = \frac{293}{4}\)",
    r"\(\Rightarrow \frac{10^2 + 7^2 + 1^2 + x^2 + y^2 + 2^2 + 9^2 + 16^2}{8} - \left(\frac{7}{2}\right)^2 = \frac{293}{4}\) ....(2)",
    r"Solving (1) &amp; (2) \(\Rightarrow x = 12, y = 7\)",
    r"Mean of \((1 + x + y), x, y, |y - x|\) is",
    r"\(\Rightarrow \frac{20 + 12 + 7 + 5}{4} = \frac{44}{4} = 11\)",
    "Option (1)"))

q(14, "Binomial Theorem",
  p(r"The sum of all possible values of \(n \in \mathbb{N}\), so that the coefficients of \(x, x^2\) and \(x^3\) in the expansion of \(\left(1 + x^2\right)^2(1 + x)^n\), are in arithmetic progression is :"),
  opts("3", "7", "12", "9"),
  ["D"],
  p(r"\(\left(x^4 + 2x^2 + 1\right)\left({}^nC_0x^0 + {}^nC_1x^1 + {}^nC_2x^2 + {}^nC_3x^3 + \ldots\right)\)",
    r"Coefficient \(x \Rightarrow {}^nC_1\),",
    r"coeff. of \(x^2 \Rightarrow 2 + {}^nC_2\)",
    r"\(2 + \frac{n(n - 1)}{2}\)",
    r"Coeff. of \(x^3 = 2 \cdot {}^nC_1 + {}^nC_3\)",
    r"\(= 2n + \frac{n(n - 1)(n - 2)}{6}\) (if \(n \ge 3\))",
    "Now according to question",
    r"\(n + 2n + \frac{n(n - 1)(n - 2)}{6} = 2\left[2 + \frac{n(n - 1)}{2}\right]\)",
    r"\(3n + \frac{n(n - 1)(n - 2)}{6} = 4 + n(n - 1)\)",
    r"\(\Rightarrow n^3 - 9n^2 + 26n - 24 = 0\)",
    r"\(\Rightarrow n = 2, 3, 4 \Rightarrow n = 3, 4\)",
    r"Now checking for \(n = 2\)",
    r"Coeff. of x = 2, Coeff. of \(x^2 = 3\), Coeff. of \(x^3 = 4\) \(\Rightarrow\) are in A.P.",
    r"\(\Rightarrow n = 2\) is also the correct choice",
    "Required sum of values of 'n'",
    r"\(= 2 + 3 + 4 = 9\)",
    "Option (4)"))

at(9)

q(15, "Three Dimensional Geometry",
  p(r"The vertices B and C of a triangle ABC lie on the line \(\frac{x}{1} = \frac{1 - y}{-2} = \frac{z - 2}{3}\). The coordinates of A and B are \((1, 6, 3)\) and \((4, 9, \alpha)\) respectively and C is at a distance of 10 units from B. The area (in sq. units) of \(\Delta ABC\) is:"),
  opts(r"\(5\sqrt{13}\)", r"\(15\sqrt{13}\)", r"\(20\sqrt{13}\)", r"\(10\sqrt{13}\)"),
  ["A"],
  p(r"\(\frac{4}{1} = \frac{9 - 1}{2} = \frac{\alpha - 2}{3} \Rightarrow \alpha = 14\)",
    img(15, 9, (190, 870, 528, 1095), "triangle A(1, 6, 3), B(4, 9, 14), C with foot of perpendicular D(λ, 2λ + 1, 3λ + 2) on BC"),
    r"\(\overrightarrow{AD} \cdot \left(\hat{i} + 2\hat{j} + 3\hat{k}\right) = 0\)",
    r"\((\lambda - 1)\hat{i} + (2\lambda - 5)\hat{j} + (3\lambda - 1)\hat{k} = \overrightarrow{AD}\)",
    r"\(\Rightarrow \lambda - 1 + 4\lambda - 10 + 9\lambda - 3 = 0\)",
    r"\(\Rightarrow 14\lambda = 14 \Rightarrow \lambda = 1\)",
    r"\(D = (1, 3, 5)\)",
    r"\(AD = \sqrt{3^2 + 2^2} = \sqrt{13}\)",
    r"\(Ar(\Delta ABC) = \frac{1}{2} \times \sqrt{13} \times 10 = 5\sqrt{13}\)",
    "Option (1)"))

at(10)

q(16, "Trigonometric Functions",
  p(r"Number of solutions of \(\sqrt{3}\cos 2\theta + 8\cos\theta + 3\sqrt{3} = 0, \theta \in [-3\pi, 2\pi]\) is:"),
  opts("0", "5", "3", "4"),
  ["B"],
  p(r"\(\sqrt{3}\left(2\cos^2\theta - 1\right) + 8\cos\theta + 3\sqrt{3} = 0\)",
    r"\(2\sqrt{3}\cos^2\theta + 8\cos\theta + 2\sqrt{3} = 0\)",
    r"\(\left(\sqrt{3}\cos\theta + 1\right)\left(\cos\theta + \sqrt{3}\right) = 0\)",
    r"\(\cos\theta = -\frac{1}{\sqrt{3}}\)",
    r"as \(-\sqrt{3}\) (reject)",
    r"\(\therefore \theta\) will have 5 value in \([-3\pi, 2\pi]\)",
    r"Ans. \(= 5 \Rightarrow\) option (2)"))

q(17, "Complex Numbers and Quadratic Equations",
  p(r"Let \(S = \lbrace z : 3 \le |2z - 3(1 + i)| \le 7\rbrace\) be a set of complex numbers. Then \(\min_{z \in S}\left|\left(z + \frac{1}{2}(5 + 3i)\right)\right|\) is equal to :"),
  opts(r"\(\frac{1}{2}\)", r"\(\frac{3}{2}\)", "2", r"\(\frac{5}{2}\)"),
  ["B"],
  p(r"\(\frac{3}{2} \le \left|z - \frac{3}{2}(1 + i)\right| \le \frac{7}{2}\)",
    img(17, 10, (185, 835, 560, 1160), "annulus centred at C(3/2, 3/2) with outer radius 7/2; P(-5/2, -3/2) joined to C, B where PC meets the outer circle"),
    r"\(\min_{z \in S}\left|z - \left(\frac{-5}{2} - \frac{3}{2}i\right)\right| = PB\)",
    r"\(PB = PC - \frac{7}{2} \Rightarrow 5 - \frac{7}{2} \Rightarrow \frac{3}{2}\)",
    "Option (2)"))

at(11)

q(18, "Trigonometric Functions",
  p(r"Let \(\alpha\) and \(\beta\) respectively be the maximum and the minimum values of the function \(f(\theta) = 4\left(\sin^4\left(\frac{7\pi}{2} - \theta\right) + \sin^4(11\pi + \theta)\right) - 2\left(\sin^6\left(\frac{3\pi}{2} - \theta\right) + \sin^6(9\pi - \theta)\right), \theta \in \mathbb{R}\). Then \(\alpha + 2\beta\) is equal to :"),
  opts("4", "5", "3", "6"),
  ["B"],
  p(r"\(f(\theta) = 4\left(\sin^4\left(\frac{7\pi}{2} - \theta\right) + \sin^4(11\pi + \theta)\right) - 2\left(\sin^6\left(\frac{3\pi}{2} - \theta\right) + \sin^6(9\pi - \theta)\right)\)",
    r"\(f(\theta) = 4\left(\cos^4(\theta) + \sin^4(\theta)\right) - 2\left(\cos^6\theta + \sin^6\theta\right)\)",
    r"\(f(\theta) = 4\left(1 - 2\sin^2\theta\cos^2\theta\right) - 2\left(1 - 3\sin^2\theta\cos^2\theta\right)\)",
    r"\(f(\theta) = 2 - 2\sin^2\theta\cos^2\theta\)",
    r"\(f(\theta) = 2 - \frac{\sin^2(2\theta)}{2}\)",
    r"\(\alpha = f(\theta)_{max} = 2\)",
    r"\(\beta = f(\theta)_{min} = \frac{3}{2}\)",
    r"\(\Rightarrow \alpha + 2\beta = 5\)",
    "Ans. = 5 option (2)"))

q(19, "Complex Numbers and Quadratic Equations",
  p("A building construction work can be completed by two masons A and B together in 22.5 days. Mason A alone can complete the construction work in 24 days less than mason B alone. Then mason A alone will complete the construction work in:"),
  opts("24 days", "42 days", "30 days", "36 days"),
  ["D"],
  p("Let time taken by mason A alone to complete the work in x days so, mason B along take x + 24 days",
    r"work done by A in 1 day \(= \frac{1}{x}\)",
    r"work done by B in 1 day \(= \frac{1}{x + 24}\)",
    r"so work done by A + B in 1 day \(= \frac{1}{22.5}\)",
    r"So, \(\frac{1}{x} + \frac{1}{x + 24} = \frac{2}{45}\)",
    r"\(x^2 - 21x - 540 = 0\)",
    r"\(x = 36\) &amp; \(x = -15\) (rejected)",
    "Ans. = 36 option (4)"))

at(12)

q(20, "Three Dimensional Geometry",
  p(r"Let the direction cosines of two lines satisfy the equations: \(4\ell + m - n = 0\) and \(2mn + 10n\ell + 3\ell m = 0\). Then the cosine of the acute angle between these lines is :"),
  opts(r"\(\frac{10}{\sqrt{38}}\)", r"\(\frac{20}{3\sqrt{38}}\)", r"\(\frac{10}{7\sqrt{38}}\)", r"\(\frac{10}{3\sqrt{38}}\)"),
  ["D"],
  p("Direction cosines of two lines satisfy the equation",
    r"\(\Rightarrow 4\ell + m - n = 0\) ....(1)",
    r"\(2mn + 10n\ell + 3\ell m = 0\) ....(2)",
    "&amp; we know",
    r"\(\Rightarrow \ell^2 + m^2 + n^2 = 1\) ....(3)",
    r"\(\Rightarrow n = 4\ell + m\) putting in eqn. (2)",
    r"\(\Rightarrow n(2m + 10\ell) + 3\ell m = 0\)",
    r"\(\Rightarrow (4\ell + m)(2m + 10\ell) + 3\ell m = 0\)",
    r"\(\Rightarrow 8\ell m + 40\ell^2 + 2m^2 + 10\ell m + 3\ell m = 0\)",
    r"\(\Rightarrow 40\ell^2 + 21\ell m + 2m^2 = 0\)",
    r"\(\Rightarrow (8\ell + m)(5\ell + 2m) = 0\)",
    r"<b>Case 1:</b> \(8\ell + m = 0 \Rightarrow m = -8\ell\)",
    r"<b>Case 2:</b> \(5\ell + 2m = 0 \Rightarrow m = \frac{-5}{2}\ell\)",
    r"So direction ratio of \(L_1\) is \(\ell, -8\ell, -4\ell\)",
    r"&amp; direction ratio of \(L_2\) is \(\ell, \frac{-5\ell}{2}, \frac{3\ell}{2}\)",
    r"\(\cos\theta = \left|\frac{\ell^2 + 20\ell^2 - 6\ell^2}{\sqrt{\ell^2 + 64\ell^2 + 16\ell^2}\sqrt{\ell^2 + \frac{25\ell^2}{4} + \frac{9\ell^2}{4}}}\right|\)",
    r"\(= \frac{15\ell^2}{(9\ell)\frac{\sqrt{38}\ell}{2}} = \frac{10}{3\sqrt{38}}\)",
    r"Ans. \(= \frac{10}{3\sqrt{38}}\)"))

q(21, "Determinants",
  p(r"Let \(|A| = 6\), where A is a \(3 \times 3\) matrix. If \(\left|\text{adj}\left(3\,\text{adj}\left(A^2 \cdot \text{adj}(2A)\right)\right)\right| = 2^m \cdot 3^n, m, n \in \mathbb{N}\), then \(m + n\) is equal to ____ ."),
  [],
  {"value": 62, "tolerance": 0},
  p(r"\(\text{adj}\,2A = 2^2\,\text{adj}\,A \because \text{adj}\,kA = k^{n-1}(\text{adj}\,A)\)",
    r"\(= 4\,\text{adj}\,A\)",
    r"Now \(A^2(\text{adj}\,2A) = 4A^2(\text{adj}\,A) = 4A \cdot (A \cdot \text{adj}\,A)\)",
    r"\(= 4A|A|I_3\)",
    r"\(= 24A\)",
    r"Now 3 adj \(\left(A^2(\text{adj}\,2A)\right) = 3\,\text{adj}(24A)\)",
    r"\(= 3 \cdot (24)^2\,\text{adj}\,A\)",
    r"Now \(\left|\text{adj}\left(3\,\text{adj}\left(A^2(\text{adj}\,2A)\right)\right)\right|\)",
    r"\(= \left|\text{adj}\left(3 \cdot (24)^2\,\text{adj}\,A\right)\right|\)",
    r"\(= \left|3 \cdot (24)^2\,\text{adj}\,A\right|^2\)",
    r"\(= \left(\left(3 \cdot (24)^2\right)^3 \cdot |\text{adj}\,A|\right)^2\)",
    r"\(= \left(3 \cdot (24)^2\right)^6 \cdot \left(|A|^2\right)^2\)",
    r"\(= 3^6 \cdot \left(3 \cdot 2^3\right)^{12} \cdot 6^4\)",
    r"\(= 3^{22} \cdot 2^{40}\)",
    r"\(\Rightarrow m = 40, n = 22\)",
    r"\(m + n = 62\)"))

at(13)

q(22, "Application of Integrals",
  p(r"Let the area of the region bounded by the curve \(y = \max\lbrace\sin x, \cos x\rbrace\), lines \(x = 0, x = \frac{3\pi}{2}\), and the x-axis be A. Then, \(A + A^2\) is equal to"),
  [],
  {"value": 12, "tolerance": 0},
  p(img(22, 13, (185, 900, 495, 1048), "y = max{sin x, cos x} from 0 to 3π/2, shaded, crossing points π/4 and 5π/4"),
    r"\(A = \int_0^{\pi/4} \cos x\,dx + \int_{\pi/4}^{\pi} \sin x\,dx + \int_{\pi}^{5\pi/4} -\sin x\,dx + \int_{5\pi/4}^{3\pi/2} -\cos x\,dx\)",
    r"\(A = (\sin x)_0^{\pi/4} + (\cos x)_{\pi}^{\pi/4} + (\cos x)_{\pi}^{5\pi/4} + (\sin x)_{3\pi/2}^{5\pi/4}\)",
    r"\(A = \frac{1}{\sqrt{2}} + \frac{1}{\sqrt{2}} + 1 + 1 - \frac{1}{\sqrt{2}} + 1 - \frac{1}{\sqrt{2}} = 3\)",
    r"\(A^2 + A = 12\)"))

q(23, "Differential Equations",
  p(r"Let f be a twice differentiable non-negative function such that \((f(x))^2 = 25 + \int_0^x \left((f(t))^2 + (f'(t))^2\right)dt\). Then the mean of \(f(\log_e(1)), f(\log_e(2)), \ldots, f(\log_e(625))\) is equal to ____ ."),
  [],
  {"value": 1565, "tolerance": 0},
  p(r"\(2f(x)f'(x) = f^2(x) + (f'(x))^2\)",
    r"\(\Rightarrow (f(x) - f'(x))^2 = 0\)",
    r"\(\Rightarrow f(x) = f'(x)\)",
    r"\(\Rightarrow \ln(f(x)) = x + c \Rightarrow f(x) = c'e^x\)",
    r"\(f(0) = 5 \Rightarrow f(x) = 5e^x\)",
    r"Mean \(= \frac{f(\ln 1) + f(\ln 2) + \ldots + f(\ln 625)}{625}\)",
    r"\(= \frac{5[1 + 2 + \ldots + 625]}{625} = 1565\)"))

at(14)

q(24, "Probability",
  p(r"From the first 100 natural numbers, two numbers first a and then b are selected randomly without replacement. If the probability that \(a - b \ge 10\) is \(\frac{m}{n}\), \(\gcd(m, n) = 1\), then \(m + n\) is equal to ____ ."),
  [],
  {"value": 311, "tolerance": 0},
  p(r"\(a - b \ge 10\)",
    r"Total cases \(= 100 \times 99\)",
    r"Fav. Cases \(= 1 + 2 + 3 + \ldots 90\)",
    r"Req. Prob \(= \frac{1 + 2 + \ldots + 90}{100 \times 99}\)",
    r"\(\frac{m}{n} = \frac{90\left(\frac{91}{2}\right)}{100(99)} = \frac{91}{220}\)",
    r"\(m + n = 311\)"))

q(25, "Permutations and Combinations",
  p("The number of 4-letter words, with or without meaning, which can be formed using the letters PQRPQRSTUVP, is ____ ."),
  [],
  {"value": 1422, "tolerance": 0},
  p(r"\(P \rightarrow 3, Q \rightarrow 2, R \rightarrow 2\), S, T, U, V",
    "<b>Case I</b> 3 alike, 1 different",
    r"\({}^1C_1 \times {}^6C_1 \times \frac{4!}{3!} = 24\)",
    "<b>Case II</b> 2 alike, 2 alike",
    r"\({}^3C_2 \times \frac{4!}{2!2!} = 18\)",
    "<b>Case III</b> 2 alike, 2 different",
    r"\({}^3C_1 \times {}^6C_2 \times \frac{4!}{2!} = 540\)",
    "<b>Case IV</b> All 4 different",
    r"\({}^7C_4 \times 4! = 840\)",
    "Total words = 1422"))

paper.save()
