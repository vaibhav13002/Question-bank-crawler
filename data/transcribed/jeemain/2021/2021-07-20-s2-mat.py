"""20 Jul 2021 Shift 2, Maths (Q1-Q30), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2021-07-20-s2-mat")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(1, "Differential Equations",
  p(r"Let \(y = y(x)\) satisfies the equation \(\frac{dy}{dx} - |A| = 0\), for all \(x \gt 0\), where \(A = \begin{bmatrix} y & \sin x & 1 \\ 0 & -1 & 1 \\ 2 & 0 & \frac{1}{x} \end{bmatrix}\).",
    r"If \(y(\pi) = \pi + 2\), then the value of \(y\left(\frac{\pi}{2}\right)\) is :"),
  opts(r"\(\frac{\pi}{2} - \frac{4}{\pi}\)", r"\(\frac{3\pi}{2} - \frac{1}{\pi}\)", r"\(\frac{\pi}{2} - \frac{1}{\pi}\)", r"\(\frac{\pi}{2} + \frac{4}{\pi}\)"),
  ["D"],
  p(r"\(|A| = y\left(-\frac{1}{x}\right) - \sin x(-2) + 1(+2)\)",
    r"\(|A| = -\frac{y}{x} + 2\sin x + 2\)",
    r"\(\Rightarrow \frac{dy}{dx} - \left(-\frac{y}{x} + 2\sin x + 2\right) = 0\)",
    r"\(\Rightarrow \frac{dy}{dx} + \frac{y}{x} - 2(\sin x + 1) = 0\)",
    r"I.F. \(= e^{\int \frac{1}{x}dx} = x\)",
    r"\(yx = \int 2(\sin x + 1)x\,dx\)",
    r"\(\Rightarrow yx = 2\left[\int x\,dx + \int x\sin x\,dx\right]\)",
    r"\(\Rightarrow yx = 2\left[\frac{x^2}{2} + (-x\cos x + \sin x)\right] + c\)",
    r"\(\Rightarrow yx = x^2 - 2x\cos x + 2\sin x + c\)",
    r"At \(x = \pi,\ y = \pi + 2\)",
    r"\(\Rightarrow (\pi + 2)\pi = \pi^2 + 2\pi + c\)",
    r"\(\Rightarrow \pi^2 + 2\pi = \pi^2 + 2\pi + c\)",
    r"\(\Rightarrow c = 0\)",
    r"At \(x = \frac{\pi}{2}\)",
    r"\(\Rightarrow y \cdot \frac{\pi}{2} = \left(\frac{\pi}{2}\right)^2 - 0 + 2 + 0 \Rightarrow y \cdot \frac{\pi}{2} = \left(\frac{\pi}{2}\right)^2 + 2\)",
    r"\(\Rightarrow y = \frac{\pi}{2} + \frac{4}{\pi}\)"))

q(2, "Integrals",
  p(r"If \([x]\) denotes the greatest integer less than or equal to \(x\), then the value of the integral \(\int_{-\pi/2}^{\pi/2}\left[[x] - \sin x\right]dx\) is equal to :"),
  opts(r"\(-\pi\)", "1", r"\(\pi\)", "0"),
  ["A"],
  p(r"\(\int_{-\pi/2}^{\pi/2}\left[[x] - \sin x\right]dx\)",
    r"\(= \int_{-\frac{\pi}{2}}^{\frac{\pi}{2}}\left([-\sin x] + [x]\right)dx \quad (\because [x + I] = [x] + I)\)",
    r"Use property \(\int_{-a}^{a} f(x)dx = \int_0^a (f(x) + f(-x))dx\)",
    r"\(= \int_0^{\frac{\pi}{2}}\left([-\sin x] + [x] + [\sin x] + [-x]\right)dx\)",
    r"\(= \int_0^{\frac{\pi}{2}}(-1 - 1)dx \qquad \{\because [x] + [-x] = -1,\ x \notin I\}\)",
    r"\(= -2(x)_0^{\frac{\pi}{2}}\)",
    r"\(= -\pi\)"))

at(4)

q(3, "Three Dimensional Geometry",
  p(r"The lines \(x = ay - 1 = z - 2\) and \(x = 3y - 2 = bz - 2\), \((ab \ne 0)\) are coplanar if :"),
  opts(r"\(a = 1,\ b \in R - \{0\}\)", r"\(a = 2,\ b = 3\)", r"\(b = 1,\ a \in R - \{0\}\)", r"\(a = 2,\ b = 2\)"),
  ["C"],
  p(r"\(\frac{x - 0}{1} = \frac{y - \frac{1}{a}}{\frac{1}{a}} = \frac{z - 2}{1}\) .......(1)",
    r"\(\frac{x - 0}{1} = \frac{y - \frac{2}{3}}{\frac{1}{3}} = \frac{z - \frac{2}{b}}{\frac{1}{b}}\) ........(2)",
    "For coplanar :",
    r"\(\begin{vmatrix} a_2 - a_1 & b_2 - b_1 & c_2 - c_1 \\ \ell_1 & m_1 & n_1 \\ \ell_2 & m_2 & n_2 \end{vmatrix} = 0\)",
    r"\(\begin{vmatrix} 0 & \frac{2}{3} - \frac{1}{a} & \frac{2}{b} - 2 \\ 1 & \frac{1}{a} & 1 \\ 1 & \frac{1}{3} & \frac{1}{b} \end{vmatrix} = 0\)",
    r"\(\Rightarrow -\left(\frac{2}{3} - \frac{1}{a}\right)\left\{\frac{1}{b} - 1\right\} + \left(\frac{2}{b} - 2\right)\left\{\frac{1}{3} - \frac{1}{a}\right\} = 0\)",
    r"\(\Rightarrow \left(\frac{1}{a} - \frac{2}{3}\right)\left(\frac{1}{b} - 1\right) + \left(\frac{2}{b} - 2\right)\left(\frac{1}{3} - \frac{1}{a}\right) = 0\)",
    r"\(\Rightarrow (3 - 2a)(1 - b) + (2 - 2b)(a - 3) = 0\)",
    r"\(\Rightarrow 3 - 3b - 2a + 2ab + 2a - 6 - 2ab + 6b = 0\)",
    r"\(\Rightarrow 3b - 3 = 0\)",
    r"\(\Rightarrow b = 1,\ a \in R - \{0\}\)"))

q(4, "Trigonometric Functions",
  p(r"Let in a right angled triangle, the smallest angle be \(\theta\). If a triangle formed by taking the reciprocal of its sides is also a right angled triangle, then \(\sin\theta\) is equal to :"),
  opts(r"\(\frac{\sqrt{5} - 1}{4}\)", r"\(\frac{\sqrt{5} + 1}{4}\)", r"\(\frac{\sqrt{5} - 1}{2}\)", r"\(\frac{\sqrt{2} - 1}{2}\)"),
  ["C"],
  p(r"Let \(a \gt b \gt c\)",
    img(4, 5, (170, 150, 375, 375), "Right-angled triangle with hypotenuse a, vertical side b and horizontal base b as drawn; the smallest angle theta is at the lower left vertex."),
    r"\(\sin\theta = \frac{c}{a}\)",
    r"\(\frac{1}{a} \lt \frac{1}{b} \lt \frac{1}{c}\)",
    r"\(\frac{1}{c^2} = \frac{1}{a^2} + \frac{1}{b^2}\)",
    r"\(1 = \frac{c^2}{a^2} + \frac{c^2}{b^2}\)",
    r"\(1 = \frac{c^2}{a^2} + \frac{c^2}{a^2 - c^2}\) [As \(a^2 = b^2 + c^2\)]",
    r"\(1 = \sin^2\theta + \frac{1}{\frac{a^2}{c^2} - 1} = \sin^2\theta + \frac{1}{\mathrm{cosec}^2\theta - 1}\)",
    r"\(1 = \frac{1 - \sin^2\theta + 1}{\mathrm{cosec}^2\theta - 1} \Rightarrow \sin^2\theta + \mathrm{cosec}^2\theta = 3\)",
    r"Let \(\sin^2\theta = t\)",
    r"\(t + \frac{1}{t} = 3\)",
    "solving above equation we get",
    r"\(t = \frac{3 - \sqrt{5}}{2},\ \frac{3 + \sqrt{5}}{2}\) (rejected)",
    r"so, \(\sin\theta = \sqrt{\frac{3 - \sqrt{5}}{2}} \Rightarrow \sin\theta = \frac{\sqrt{5} - 1}{2}\)"))

at(6)

q(5, "Integrals",
  p(r"Let \(g(t) = \int_{-\pi/2}^{\pi/2} \cos\left(\frac{\pi}{4}t + f(x)\right)dx\), where \(f(x) = \log_e\left(x + \sqrt{x^2 + 1}\right)\), \(x \in R\). Then which one of the following is correct ?"),
  opts(r"\(\sqrt{2}g(1) = g(0)\)", r"\(g(1) + g(0) = 0\)", r"\(g(1) = \sqrt{2}\,g(0)\)", r"\(g(1) = g(0)\)"),
  ["A"],
  p(r"\(g(t) = \int_{-\frac{\pi}{2}}^{\frac{\pi}{2}} \cos\left(\frac{\pi}{4}t + f(x)\right)dx,\ f(x) = \log_e\left(x + \sqrt{x^2 + 1}\right)\)",
    r"Put \(t = 1\) in \(g(t)\), we get",
    r"\(g(1) = \int_{-\frac{\pi}{2}}^{\frac{\pi}{2}} \cos\left[\frac{\pi}{4} + \log_e\left(x + \sqrt{x^2 + 1}\right)\right]dx\)",
    r"Put \(t = 0\) in \(g(t)\), we get",
    r"\(g(0) = \int_{-\frac{\pi}{2}}^{\frac{\pi}{2}} \cos\left[\log_e\left(x + \sqrt{x^2 + 1}\right)\right]dx\)",
    r"\(g(1) = \int_{-\frac{\pi}{2}}^{\frac{\pi}{2}} \left[\frac{1}{\sqrt{2}}\cos\left(\log_e\left(x + \sqrt{x^2 + 1}\right)\right) - \frac{1}{\sqrt{2}}\sin\left(\log_e\left(x + \sqrt{x^2 + 1}\right)\right)\right]dx\)",
    r"since, \(\sin\left(\log_e\left(x + \sqrt{x^2 + 1}\right)\right)\) is odd function",
    r"So \(g(1) = \frac{1}{\sqrt{2}}\int_{-\frac{\pi}{2}}^{\frac{\pi}{2}} \cos\left(\log_e\left(x + \sqrt{x^2 + 1}\right)\right)dx\)",
    r"\(\sqrt{2}\,g(1) = g(0)\)"))

q(6, "Conic Sections",
  p(r"Let P be a variable point on the parabola \(y = 4x^2 + 1\). Then, the locus of the mid-point of the point P and the foot of the perpendicular drawn from the point P to the line \(y = x\) is :"),
  opts(r"\(2(3x - y)^2 + (x - 3y) + 2 = 0\)", r"\(2(x - 3y)^2 + (3x - y) + 2 = 0\)", r"\((3x - y)^2 + (x - 3y) + 2 = 0\)", r"\((3x - y)^2 + 2(x - 3y) + 2 = 0\)"),
  ["A"],
  p(img(6, 7, (170, 125, 420, 320), "Parabola y = 4x^2 + 1 with the point P(t, 4t^2 + 1), the line y = x, and the foot of the perpendicular from P to the line marked Q."),
    r"Let \(P(t, 4t^2 + 1)\)",
    r"foot of perpendiculars from P to \(y = x\) is",
    r"\(Q\left(\frac{4t^2 + t + 1}{2}, \frac{4t^2 + t + 1}{2}\right)\)",
    r"\(\Rightarrow\) mid point of P and Q is",
    r"\(M\left(\frac{4t^2 + 3t + 1}{4}, \frac{12t^2 + t + 3}{4}\right)\)",
    r"Locus of M is \(2(3x - y)^2 + (x - 3y) + 2 = 0\)"))

at(7)

q(7, "Inverse Trigonometric Functions",
  p(r"The value of \(\tan\left(2\tan^{-1}\left(\frac{3}{5}\right) + \sin^{-1}\left(\frac{5}{13}\right)\right)\) is equal to :"),
  opts(r"\(\frac{-181}{69}\)", r"\(\frac{220}{21}\)", r"\(\frac{151}{63}\)", r"\(\frac{-291}{76}\)"),
  ["B"],
  p(r"\(\tan\left(\tan^{-1}\frac{\frac{6}{5}}{1 - \frac{9}{25}} + \tan^{-1}\frac{5}{12}\right)\)",
    r"\(\tan\left(\tan^{-1}\left(\frac{15}{8}\right) + \tan^{-1}\left(\frac{5}{12}\right)\right) = \frac{\frac{15}{8} + \frac{5}{12}}{1 - \frac{15}{8}\cdot\frac{5}{12}} = \frac{220}{21}\)"))

q(8, "Integrals",
  p(r"If \(f : R \to R\) is given by \(f(x) = x + 1\), then the value of",
    r"\(\lim_{n \to \infty}\left[f(0) + f\left(\frac{5}{n}\right) + f\left(\frac{10}{n}\right) + \ldots\ldots + f\left(\frac{5(n - 1)}{n}\right)\right]\) is :"),
  opts(r"\(\frac{3}{2}\)", r"\(\frac{7}{2}\)", r"\(\frac{5}{2}\)", r"\(\frac{1}{2}\)"),
  ["B"],
  p(r"\(= \lim_{n \to \infty}\frac{1}{n}\sum_{r=0}^{n-1} f\left(\frac{5r}{n}\right) = \int_0^1 f(5x)dx = \int_0^1 (5x + 1)dx\)",
    r"\(= \left(\frac{5x^2}{2} + x\right)_0^1 = \frac{5}{2} + 1 = \frac{7}{2}\)"))

at(8)

q(9, "Probability",
  p(r"Let A, B and C be three events such that the probability that exactly one of A and B occurs is \((1 - k)\), the probability that exactly one of B and C occurs is \((1 - 2k)\), the probability that exactly one of C and A occurs is \((1 - k)\) and the probability of all A, B and C occur simultaneously is \(k^2\), where \(0 \lt k \lt 1\). Then the probability that at least one of A, B and C occur is:"),
  opts(r"greater than \(\frac{1}{2}\)", r"exactly equal to \(\frac{1}{2}\)", r"greater than \(\frac{1}{4}\) but less than \(\frac{1}{2}\)", r"greater than \(\frac{1}{8}\) but less than \(\frac{1}{4}\)"),
  ["A"],
  p(r"\(P(A) + P(B) - 2P(A \cap B) = 1 - k\)",
    r"\(P(A) + P(C) - 2P(A \cap C) = 1 - 2k\)",
    r"\(P(B) + P(C) - 2P(B \cap C) = 1 - k\)",
    r"\(P(A \cup B \cup C) = P(A) + P(B) + P(C) - P(A \cap B) - P(B \cap C) - P(A \cap C) + P(A \cap B \cap C)\)",
    r"\(= \frac{3 - 4k}{2} + k^2 = \frac{2k^2 - 4k + 3}{2}\)",
    r"\(\because\) The value of \(2k^2 - 4k + 3\) is greater than 1",
    r"\(\therefore P(A \cup B \cup C) \gt \frac{1}{2}\)"))

at(9)

q(10, "Conic Sections",
  p(r"Let \(r_1\) and \(r_2\) be the radii of the largest and smallest circles, respectively, which pass through the point \((-4, 1)\) and having their centres on the circumference of the circle \(x^2 + y^2 + 2x + 4y - 4 = 0\). If \(\frac{r_1}{r_2} = a + b\sqrt{2}\), then \(a + b\) is equal to :"),
  opts("7", "11", "5", "3"),
  ["C"],
  p(r"\(x^2 + y^2 + 2x + 4y - 4 = 0\)",
    r"\((x + 1)^2 + (y + 2)^2 = 3^2\)",
    r"General point on circumference \((3\cos\theta - 1,\ 3\sin\theta - 2)\)",
    r"As centre of circle is \((-1, -2)\)",
    r"So, \(r = \sqrt{(3\cos\theta + 3)^2 + (3\sin\theta - 3)^2}\)",
    r"\(= 3\sqrt{\cos^2\theta + 1 + 2\cos\theta + \sin^2\theta + 1 - 2\sin\theta}\)",
    r"\(= 3\sqrt{3 + 2(\cos\theta - \sin\theta)}\)",
    r"\(r_1 = 3\sqrt{3 + 2\sqrt{2}}\)",
    r"\(r_2 = 3\sqrt{3 - 2\sqrt{2}}\)",
    r"\(\frac{r_1}{r_2} = \frac{3\sqrt{3 + 2\sqrt{2}}}{3\sqrt{3 - 2\sqrt{2}}} = 3 + 2\sqrt{2}\)",
    r"On comparing with \(\frac{r_1}{r_2} = a + b\sqrt{2}\)",
    r"\(a + b = 5\)"))

q(11, "Relations and Functions",
  p(r"Let \(f : R - \left\{\frac{\alpha}{6}\right\} \to R\) be defined by \(f(x) = \frac{5x + 3}{6x - \alpha}\). Then the value of \(\alpha\) for which \((f \circ f)(x) = x\), for all \(x \in R - \left\{\frac{\alpha}{6}\right\}\), is :"),
  opts(r"No such \(\alpha\) exists", "6", "8", "5"),
  ["D"],
  p(r"\(f(x) = \frac{5x + 3}{6x - \alpha}\)",
    r"\(f(f(x)) = \frac{5\left(\frac{5x + 3}{6x - \alpha}\right) + 3}{6\left(\frac{5x + 3}{6x - \alpha}\right) - \alpha} = x\)",
    r"\(= \frac{25x + 15 + 18x - 3\alpha}{30x + 18 - 6x\alpha + \alpha^2} = x\)",
    r"\(\Rightarrow 25x + 15 + 18x - 3\alpha = 30x^2 + 18x - 6\alpha x^2 + \alpha^2 x\)",
    r"\(\Rightarrow 25x + 15 - 3\alpha = 30x^2 - 6\alpha x^2 + \alpha^2 x\)",
    r"\(\Rightarrow (30 - 6\alpha)x^2 + (\alpha^2 - 25)x + 3\alpha - 15 = 0\)",
    r"\(\Rightarrow 6(5 - \alpha)x^2 + (\alpha - 5)(\alpha + 5)x + 3(\alpha - 5) = 0\)",
    r"\(\Rightarrow \alpha = 5\)"))

at(10)

q(12, "Application of Derivatives",
  p(r"The sum of all the local minimum values of the twice differentiable function \(f : R \to R\) defined by \(f(x) = x^3 - 3x^2 - \frac{3f''(2)}{2}x + f''(1)\) is :"),
  opts("-27", "-22", "5", "0"),
  ["A"],
  p(r"\(f'(x) = 3x^2 - 6x - \frac{3}{2}f''(2)\)",
    r"\(f''(x) = 6x - 6\)",
    r"\(f''(1) = 0\) &amp; \(f''(2) = 6\)",
    r"Then the local minimum value \(f'(x) = 0\)",
    r"\(\Rightarrow 3(x^2 - 2x - 3) = 0\)",
    r"\(x = -1\) and \(x = 3\)",
    r"Sign of \(f'(x)\): \(+\) for \(x \lt -1\), \(-\) for \(-1 \lt x \lt 3\), \(+\) for \(x \gt 3\)",
    r"Local minimum at \(x = 3\)",
    r"So local minimum value \(y(3) = f(3)\)",
    r"\(= 3^3 - 3^3 - 3 \times \frac{6}{2} \times 3 + 0 = -27\)"))

at(11)

q(13, "Statistics",
  p(r"If the mean and variance of six observations 7, 10, 11, 15, a, b are 10 and \(\frac{20}{3}\), respectively, then the value of \(|a - b|\) is equal to :"),
  opts("9", "7", "11", "1"),
  ["D"],
  p("Mean = 10",
    r"\(\frac{7 + 10 + 11 + 15 + a + b}{6} = 10\)",
    r"\(a + b = 17\) ..............(1)",
    r"Variance \(= \frac{20}{3}\)",
    r"\(\frac{49 + 100 + 121 + 225 + a^2 + b^2}{6} - 100 = \frac{20}{3}\)",
    r"\(a^2 + b^2 = 145\) ..............(2)",
    r"\((a + b)^2 = 289\)",
    r"\(ab = 72\)",
    r"\((a - b)^2 = (a + b)^2 - 4ab\)",
    r"\((a - b)^2 = 289 - 288 = 1\)",
    r"\(|a - b| = 1\)"))

q(14, "Vector Algebra",
  p(r"In a triangle ABC, if \(|\overrightarrow{BC}| = 3,\ |\overrightarrow{CA}| = 5\) and \(|\overrightarrow{BA}| = 7\), then the projection of the vector \(\overrightarrow{BA}\) on \(\overrightarrow{BC}\) is equal to :"),
  opts(r"\(\frac{11}{2}\)", r"\(\frac{13}{2}\)", r"\(\frac{15}{2}\)", r"\(\frac{19}{2}\)"),
  ["A"],
  p(img(14, 11, (165, 1055, 400, 1245), "Triangle ABC with AB = 7, AC = 5, BC = 3 and angle theta at B."),
    r"Projection of \(\overrightarrow{BA}\) on \(\overrightarrow{BC} = 7\cos\theta\)",
    r"\(= 7\left[\frac{7^2 + 3^2 - 5^2}{2 \times 7 \times 3}\right] = \frac{11}{2}\)"))

at(12)

q(15, "Integrals",
  p(r"If the real part of the complex number \((1 - \cos\theta + i2\sin\theta)^{-1}\) is \(\frac{1}{5}\) for \(\theta \in (0, \pi)\), then the value of the integral \(\int_0^\theta \sin x\,dx\) is equal to :"),
  opts("0", "1", "-1", "2"),
  ["B"],
  p(r"\(z = (1 - \cos\theta + 2i\sin\theta)^{-1}\)",
    r"\(z = \frac{1}{1 - \cos\theta + i2\sin\theta} \times \frac{1 - \cos\theta - i2\sin\theta}{1 - \cos\theta - i2\sin\theta}\)",
    r"\(z = \frac{1 - \cos\theta - i2\sin\theta}{(1 - \cos\theta)^2 + 4\sin^2\theta}\)",
    r"\(\mathrm{Re}(z) = \frac{1 - \cos\theta}{(1 - \cos\theta)^2 + 4\sin^2\theta} = \frac{1}{5}\)",
    r"\(\Rightarrow \theta = 0, \frac{\pi}{2}\)",
    r"But \(\theta \in (0, \pi)\)",
    r"So, \(\theta = \frac{\pi}{2}\)",
    r"Now, \(\int_0^{\frac{\pi}{2}} \sin x\,dx = 1\)."))

q(16, "Determinants",
  p(r"The value of \(k \in R\), for which the following system of linear equations",
    r"\(3x - y + 4z = 3\),",
    r"\(x + 2y - 3z = -2\),",
    r"\(6x + 5y + kz = -3\),",
    "has infinitely many solutions, is :"),
  opts("3", "-5", "5", "-3"),
  ["B"],
  p(r"\(\Delta = \begin{vmatrix} 3 & -1 & 4 \\ 1 & 2 & -3 \\ 6 & 5 & k \end{vmatrix}\)",
    r"\(\Delta = 3(2k + 15) + 1(k + 18) + 4(5 - 12) = 0\)",
    r"\(\Rightarrow 7k + 35 = 0\)",
    r"\(\Rightarrow k = -5\)"))

at(13)

q(17, "Sequences and Series",
  p(r"If sum of the first 21 terms of the series \(\log_{9^{1/2}} x + \log_{9^{1/3}} x + \log_{9^{1/4}} x + \ldots\ldots\), where \(x \gt 0\) is 504, then \(x\) is equal to :"),
  opts("243", "7", "81", "9"),
  ["C"],
  p(r"\(2\log_9 x + 3\log_9 x + 4\log_9 x + \ldots\ldots\) 21 terms",
    r"\(= (2 + 3 + 4 + 5 + \ldots\ldots + 22)\log_9 x = \frac{21}{2}(2 + 22)\log_9 x\)",
    r"\(= 21 \times 12\log_9 x\)",
    r"\(= 252\log_9 x = 504\)",
    r"\(\log_9 x = 2 \Rightarrow x = 81\)"))

q(18, "Binomial Theorem",
  p(r"For the natural numbers m, n, if \((1 - y)^m (1 + y)^n = 1 + a_1 y + a_2 y^2 + \ldots\ldots + a_{m+n}y^{m+n}\) and \(a_1 = a_2 = 10\), then the value of \((m + n)\) is equal to :"),
  opts("100", "64", "88", "80"),
  ["D"],
  p(r"\((1 - y)^m(1 + y)^n = 1 + a_1 y + a_2 y^2 + \ldots\ldots\)",
    r"\(a_1\) is coefficient of \(y = 1 \cdot {}^nC_1 - {}^mC_1 \cdot 1 = 10\)",
    r"\(\Rightarrow n - m = 10\) .........(1)",
    r"\(a_2\) is coefficient of \(y^2 = {}^mC_2 + {}^nC_2 - {}^mC_1\,{}^nC_1 = 10\)",
    r"\(\Rightarrow m(m - 1) + n(n - 1) - 2mn = 20\) .........(2)",
    r"\(m^2 + n^2 - 2mn - (m + n) = 20\)",
    r"\((m - n)^2 - (m + n) = 20\)",
    r"\((10)^2 - (m + n) = 20\)",
    r"\((m + n) = 80\)"))

q(19, "Three Dimensional Geometry",
  p(r"Consider the line L given by the equation \(\frac{x - 3}{2} = \frac{y - 1}{1} = \frac{z - 2}{1}\). Let Q be the mirror image of the point \((2, 3, -1)\) with respect to L. Let a plane P be such that it passes through Q, and the line L is perpendicular to P. Then which of the following points is on the plane P ?"),
  opts(r"\((1, 1, 1)\)", r"\((-1, 1, 2)\)", r"\((1, 2, 2)\)", r"\((1, 1, 2)\)"),
  ["C"],
  p(r"Let A \((2, 3, -1)\)",
    r"Let image of A \((2, 3, -1)\) in the line mirror \(\frac{x - 3}{2} = \frac{y - 1}{1} = \frac{z - 2}{1}\) is \(Q(\alpha, \beta, \gamma)\)",
    r"\(\Rightarrow \left(\frac{\alpha + 2}{2}, \frac{\beta + 3}{2}, \frac{\gamma - 1}{2}\right)\) lies on \(\frac{x - 3}{2} = \frac{y - 1}{1} = \frac{z - 2}{1}\)",
    r"\(\Rightarrow \frac{\alpha - 4}{4} = \frac{\beta + 1}{2} = \frac{\gamma - 5}{2}\) .........(1)",
    r"Also \(AQ \perp\) to given line (L)",
    r"\(\Rightarrow 2(\alpha - 2) + (\beta - 3) + (\gamma + 1) = 0\)",
    r"\(\Rightarrow 2\alpha + \beta + \gamma - 6 = 0\) .........(2)",
    r"by solving (1) and (2) we get \(\alpha = 2,\ \beta = -2,\ \gamma = 4\)",
    r"\(\Rightarrow Q(2, -2, 4)\)",
    r"Now equation of plane P which passes through \(Q(1, -1, 5)\) and perpendicular to the line L is",
    r"\(2(x - 2) + 1(y + 2) + 1(z - 4) = 0\)",
    r"\(2x + y + z = 6\)",
    r"Hence point \((1, 2, 2)\) lies in it"),
  note=r"The printed working says the plane passes through \(Q(1, -1, 5)\), but it has just found \(Q(2, -2, 4)\) and uses it in the next line. It is a typo; the answer is not affected.")

at(14)

q(20, "Sets",
  p("Consider the following three statements :",
    "(A) If \\(3 + 3 = 7\\) then \\(4 + 3 = 8\\).",
    "(B) If \\(5 + 3 = 8\\) then earth is flat.",
    "(C) If both (A) and (B) are true then \\(5 + 6 = 17\\).",
    "Then which of the following statements is correct ?"),
  opts(r"(A) and (C) are true while (B) is false", r"(A) and (B) are false while (C) is true", r"(A) is false, but (B) and (C) is true", r"(A) is true while (B) and (C) are false"),
  ["A"],
  p(r"Truth table \(p \to q\)",
    "<table><tr><th>\\(p\\)</th><th>\\(q\\)</th><th>\\(p \\to q\\)</th></tr>"
    "<tr><td>T</td><td>T</td><td>T</td></tr>"
    "<tr><td>T</td><td>F</td><td>F</td></tr>"
    "<tr><td>F</td><td>T</td><td>T</td></tr>"
    "<tr><td>F</td><td>F</td><td>T</td></tr></table>",
    "A is true, B is false, C is true."),
  note="The Hindi version of statement (C) in the PDF omits \"(B)\"; the English text is used.")

at(15)

q(21, "Differential Equations",
  p(r"Let a curve \(y = y(x)\) be given by the solution of the differential equation \(\cos\left(\frac{1}{2}\cos^{-1}(e^{-x})\right)dx = \sqrt{e^{2x} - 1}\,dy\)",
    r"If it intersects y-axis at \(y = -1\), and the intersection point of the curve with x-axis is \((\alpha, 0)\), then \(e^\alpha\) is equal to ________."),
  [], {"value": 2, "tolerance": 0},
  p(r"\(\cos\left(\frac{1}{2}\cos^{-1}(e^{-x})\right)dx = \sqrt{e^{2x} - 1}\,dy\)",
    r"\(\int \frac{\cos\left(\frac{1}{2}\cos^{-1}(e^{-x})\right)dx}{\sqrt{e^{2x} - 1}} = \int dy\)",
    r"Put \(\cos^{-1}(e^{-x}) = t\)",
    r"\(\frac{e^{-x}}{\sqrt{1 - e^{-2x}}}dx = dt\)",
    r"\(\frac{dx}{\sqrt{e^{2x} - 1}} = dt\)",
    r"\(\int \cos\left(\frac{t}{2}\right)dt = y + c\)",
    r"\(2\sin\left(\frac{1}{2}\cos^{-1}(e^{-x})\right) = y + c\)",
    r"At \(x = 0 \Rightarrow y = -1\)",
    r"\(c = 1\)",
    r"\(y = 2\sin\left(\frac{1}{2}\cos^{-1}(e^{-x})\right)\)",
    r"\(y = 0\) then \(x = \alpha\)",
    r"\(2\sin\left(\frac{1}{2}\cos^{-1}(e^{-x})\right) = 1\)",
    r"\(e^{-x} = \frac{1}{2} \Rightarrow x = \ln 2 = \alpha\)",
    r"So, the value of \(e^\alpha = 2\)"))

at(16)

q(22, "Matrices",
  p(r"Let \(A = \{a_{ij}\}\) be a \(3 \times 3\) matrix, where",
    r"\(a_{ij} = \begin{cases} (-1)^{j-i} & \text{if } i \lt j, \\ 2 & \text{if } i = j, \\ (-1)^{i+j} & \text{if } i \gt j, \end{cases}\)",
    r"then \(\det(3\,\mathrm{Adj}(2A^{-1}))\) is equal to ________."),
  [], {"value": 108, "tolerance": 0},
  p(r"\(A = \begin{bmatrix} 2 & -1 & 1 \\ -1 & 2 & -1 \\ 1 & -1 & 2 \end{bmatrix}\)",
    r"So, \(|A| = \begin{vmatrix} 2 & -1 & 1 \\ -1 & 2 & -1 \\ 1 & -1 & 2 \end{vmatrix}\)",
    r"\(= 2(4 - 1) + 1(-2 + 1) + 1(1 - 2)\)",
    r"\(= 2(3) + 1(-1) + 1(-1)\)",
    r"\(= 4\)",
    r"\(|3\,\mathrm{Adj}(2A^{-1})| = 3^3\,|\mathrm{Adj}(2A^{-1})| = 3^3 \times |2A^{-1}|^2\)",
    r"\(= 3^3 \times 2^6 \times |A^{-1}|^2 = 3^3 \times 2^6 \times \frac{1}{|A|^2} = 108\)"))

q(23, "Relations and Functions",
  p(r"The number of solutions of the equation \(\log_{(x+1)}(2x^2 + 7x + 5) + \log_{(2x+5)}(x + 1)^2 - 4 = 0\), \(x \gt 0\), is ______."),
  [], {"value": 1, "tolerance": 0},
  p(r"\(\log_{(x+1)}((2x + 5)(x + 1)) + \log_{(2x+5)}(x + 1)^2 = 4\)",
    r"\(1 + \log_{(x+1)}(2x + 5) + 2\log_{(2x+5)}(x + 1) = 4\)",
    r"Put \(\log_{(x+1)}(2x + 5) = t\)",
    r"\(\therefore 1 + t + \frac{2}{t} = 4\)",
    r"\(t^2 + t + 2 = 4t \Rightarrow t^2 - 3t + 2 = 0\)",
    r"\(t = 1,\ t = 2\)",
    r"For \(t = 1\): \(2x + 5 = x + 1 \Rightarrow x = -4\) (rejected)",
    r"For \(t = 2\): \(2x + 5 = (x + 1)^2\), \(x = 2,\ x = -2\) (rejected)"))

at(17)

q(24, "Vector Algebra",
  p(r"For \(p \gt 0\), a vector \(\vec{V}_2 = 2\hat{i} + (p + 1)\hat{j}\) is obtained by rotating the vector \(\vec{V}_1 = \sqrt{3}p\hat{i} + \hat{j}\) by an angle \(\theta\) about origin in counter clockwise direction. If \(\tan\theta = \frac{\alpha\sqrt{3} - 2}{4\sqrt{3} + 3}\), then the value of \(\alpha\) is equal to ______."),
  [], {"value": 6, "tolerance": 0},
  p(img(24, 17, (170, 465, 430, 625), "Vector V1 (root 3 p, 1) in the first quadrant and vector V2 (2, p + 1) obtained by rotating V1 counter clockwise about the origin."),
    r"\(|\vec{v}_1| = |\vec{v}_2|\)",
    r"\(\Rightarrow 3p^2 + 1 = 4 + (p + 1)^2\)",
    r"\(\Rightarrow 2p^2 - 2p - 4 = 0\)",
    r"\(\Rightarrow p^2 - p - 2 = 0\)",
    r"\(\Rightarrow (p - 2)(p + 1) = 0\)",
    r"\(\Rightarrow p = -1, 2\)",
    r"\(\Rightarrow p = 2\ (p \gt 0)\)",
    r"If angle between \(\vec{v}_1\) &amp; \(\vec{v}_2\) is \(\theta\)",
    r"\(\Rightarrow \cos\theta = \frac{\vec{v}_1 \cdot \vec{v}_2}{|\vec{v}_1||\vec{v}_2|} = \frac{(2\sqrt{3}\hat{i} + \hat{j})(2\hat{i} + 3\hat{j})}{\sqrt{13}\sqrt{13}}\)",
    r"\(\Rightarrow \cos\theta = \frac{4\sqrt{3} + 3}{13}\)",
    r"\(\Rightarrow \tan\theta = \frac{\sqrt{112 - 24\sqrt{3}}}{4\sqrt{3} + 3}\)",
    r"\(\Rightarrow \tan\theta = \frac{2\sqrt{28 - 6\sqrt{3}}}{4\sqrt{3} + 3} = \frac{2(3\sqrt{3} - 1)}{4\sqrt{3} + 3}\)",
    r"\(= \frac{6\sqrt{3} - 2}{4\sqrt{3} + 3} \Rightarrow \alpha = 6\)"))

q(25, "Conic Sections",
  p(r"If the point on the curve \(y^2 = 6x\), nearest to the point \(\left(3, \frac{3}{2}\right)\) is \((\alpha, \beta)\), then \(2(\alpha + \beta)\) is equal to ______."),
  [], {"value": 9, "tolerance": 0},
  p(img(25, 18, (120, 150, 530, 380), "Parabola y^2 = 6x with the point (3, 3/2) outside it, the nearest point P(alpha, beta) on the curve, the tangent at P and the line from (3, 3/2) perpendicular to the tangent."),
    r"\(y^2 = 6x\)",
    r"\(2yy' = 6\)",
    r"\(\frac{dy}{dx} = \frac{3}{\beta}\)",
    r"\(-\frac{\beta}{3} = \frac{\beta - 3/2}{\alpha - 3}\)",
    r"\(-\frac{\beta}{3} = \frac{2\beta - 3}{2\alpha - 6}\)",
    r"\(-\beta(2\alpha - 6) = 6\beta - 9\)",
    r"\(6\beta - 2\alpha\beta = 6\beta - 9\)",
    r"\(\alpha\beta = \frac{9}{2} \Rightarrow \beta = \frac{9}{2\alpha}\)",
    r"\(\therefore \beta^2 = 6\alpha\)",
    r"\(\frac{81}{4\alpha^2} = 6\alpha\)",
    r"\(\alpha^3 = \frac{27}{8}\), \(\alpha = \frac{3}{2}\), \(\beta^2 = 9 \Rightarrow \beta = \pm 3\)",
    r"\(\alpha = \frac{3}{2},\ \beta = 3\)",
    r"\(2(\alpha + \beta) = 9\)"))

at(18)

q(26, "Sequences and Series",
  p(r"Let \(\{a_n\}_{n=1}^\infty\) be a sequence such that \(a_1 = 1,\ a_2 = 1\) and \(a_{n+2} = 2a_{n+1} + a_n\) for all \(n \ge 1\). Then the value of \(47\sum_{n=1}^\infty \frac{a_n}{2^{3n}}\) is equal to ______."),
  [], {"value": 7, "tolerance": 0},
  p(r"Let \(s = \sum_{n=1}^\infty \frac{a_n}{2^{3n}} = \sum_{n=1}^\infty \frac{a_n}{8^n} = \frac{a_1}{8^1} + \frac{a_2}{8^2} + \frac{a_3}{8^3} + \ldots\) ..(i)",
    r"and \(a_{n+2} = 2a_{n+1} + a_n\)",
    r"\(s = \sum_{n=1}^\infty \left(\frac{a_{n+2} - 2a_{n+1}}{8^n}\right)\)",
    r"\(= \sum_{n=1}^\infty \left(\frac{a_{n+2}}{8^n} - \frac{2a_{n+1}}{8^n}\right)\)",
    r"\(= \sum_{n=1}^\infty \left(\frac{8^2 a_{n+2}}{8^{n+2}} - \frac{2 \times 8 \times a_{n+1}}{8^{n+1}}\right)\)",
    r"\(s = 64\sum_{n=1}^\infty \frac{a_{n+2}}{8^{n+2}} - 16\sum_{n=1}^\infty \frac{a_{n+1}}{8^{n+1}}\)",
    r"\(s = 64\left(\frac{a_3}{8^3} + \frac{a_4}{8^4} + \ldots\infty\right) - 16\left(\frac{a_2}{8^2} + \frac{a_3}{8^3} + \ldots\infty\right)\)",
    r"\(\therefore s = 64\left(s - \frac{a_1}{8} + \frac{a_2}{64}\right) - 16\left(s - \frac{a_1}{8}\right)\), from (i)",
    r"\(\because a_1 = a_2 = 1\)",
    r"\(\Rightarrow (47)s = 7\)"),
  note=r"In the printed working the first bracket is written \(s - \frac{a_1}{8} + \frac{a_2}{64}\); it should be \(s - \frac{a_1}{8} - \frac{a_2}{64}\), which is what gives \(47s = 7\). The answer is not affected.")

at(19)

q(27, "Binomial Theorem",
  p(r"For \(k \in N\), let \(\frac{1}{\alpha(\alpha + 1)(\alpha + 2)\ldots(\alpha + 20)} = \sum_{k=0}^{20} \frac{A_k}{\alpha + k}\), where \(\alpha \gt 0\). Then the value of \(100\left(\frac{A_{14} + A_{15}}{A_{13}}\right)^2\) is equal to ________."),
  [], {"value": 9, "tolerance": 0},
  p(r"\(\frac{1}{\alpha(\alpha + 1)(\alpha + 2)\ldots(\alpha + 20)} = \sum_{k=0}^{20} \frac{A_k}{\alpha + k}\)",
    r"\(\Rightarrow \frac{1}{\alpha(\alpha + 1)(\alpha + 2)\ldots(\alpha + 20)} = \frac{A_0}{\alpha} + \frac{A_1}{\alpha + 1} + \frac{A_2}{\alpha + 2} + \frac{A_3}{\alpha + 3} + \ldots + \frac{A_{20}}{\alpha + 20}\)",
    r"\(\Rightarrow 1 = A_0(\alpha + 1)(\alpha + 2)\ldots(\alpha + 20) + A_1(\alpha)(\alpha + 2)(\alpha + 3)\ldots(\alpha + 20) + \ldots + A_{20}\alpha(\alpha + 1)(\alpha + 2)(\alpha + 2)\ldots(\alpha + 19)\)",
    r"\(\Rightarrow\) Put \(\alpha = -14 \Rightarrow A_{14} = \frac{1}{(-14)(-13)(-12)\ldots(-1)(1)(2)\ldots(6)}\)",
    r"\(A_{15} = \frac{1}{(-15)(-14)(-13)\ldots(-1)(1)(2)\ldots(5)}\)",
    r"\(A_{13} = \frac{1}{(-13)(-12)\ldots(-1)(1)(2)\ldots(7)}\)",
    r"\(\Rightarrow \left(\frac{A_{15} + A_{14}}{A_{13}}\right)^2 = \left(\frac{A_{15}}{A_{13}} + \frac{A_{14}}{A_{13}}\right)^2\)",
    r"\(= \left(\frac{6 \cdot 7}{15 \cdot 14} - \frac{7}{14}\right)^2\)",
    r"\(= \left(\frac{1}{5} - \frac{1}{2}\right)^2 = \frac{9}{100}\)",
    r"\(\Rightarrow 100\left(\frac{A_{15} + A_{14}}{A_{13}}\right)^2 = 9\)"))

at(20)

q(28, "Straight Lines",
  p(r"Consider a triangle having vertices A \((-2, 3)\), B \((1, 9)\) and C \((3, 8)\). If a line L passing through the circumcenter of triangle ABC, bisects line BC, and intersects y-axis at point \(\left(0, \frac{\alpha}{2}\right)\), then the value of real number \(\alpha\) is ______."),
  [], {"value": 9, "tolerance": 0},
  p(r"Mid point of BC is \(\left(2, \frac{17}{2}\right)\) and slope of BC is \(\left(-\frac{1}{2}\right)\).",
    r"Since a line passes through circumcentre of \(\triangle ABC\) and bisects the side BC is perpendicular bisector of side BC.",
    "Equation of required line is",
    r"\(y - \frac{17}{2} = 2(x - 2)\)",
    r"\(2x - y = 4 - \frac{17}{2}\)",
    r"\(4x - 2y + 9 = 0\)",
    r"It intersects the y-axis at \(\left(0, \frac{\alpha}{2}\right)\)",
    r"\(\Rightarrow -\alpha + 9 = 0\)",
    r"\(\Rightarrow \alpha = 9\)"))

at(21)

q(29, "Continuity and Differentiability",
  p(r"Let a function \(g : [0, 4] \to R\) be defined as \(g(x) = \begin{cases} \max\{t^3 - 6t^2 + 9t - 3\},\ 0 \le t \le x & 0 \le x \le 3 \\ 4 - x, & 3 \lt x \le 4 \end{cases}\) then the number of points in the interval \((0, 4)\) where \(g(x)\) is NOT differentiable, is ______."),
  [], {"value": 1, "tolerance": 0},
  p(r"\(f(t) = t^3 - 6t^2 + 9t - 3\)",
    r"\(f'(t) = 3t^2 - 12t + 9 = 0\)",
    r"\(= t^2 - 4t + 3 = 0\)",
    r"\(t = 1, 3\)",
    r"Sign of \(f'(t)\): \(+\) for \(t \lt 1\), \(-\) for \(1 \lt t \lt 3\), \(+\) for \(t \gt 3\)",
    r"\(f(1) = 1\)",
    r"\(f(3) = -3\)",
    r"\(g(x) = \begin{cases} x^3 - 6x^2 + 9x - 3 & 0 \le x \le 1 \\ 1 & 1 \le x \le 3 \\ 4 - x & 3 \lt x \le 4 \end{cases}\)",
    img(29, 21, (190, 715, 410, 846), "Graph of g(x): rises to a flat top between x = 1 and x = 3, then falls along the line 4 - x to x = 4."),
    r"Function is non differentiable at \(x = 3\)"))

q(30, "Limits and Derivatives",
  p(r"If \(\lim_{x \to 0}\frac{\alpha x e^x - \beta\log_e(1 + x) + \gamma x^2 e^{-x}}{x\sin^2 x} = 10\), \(\alpha, \beta, \gamma \in R\), then value of \(\alpha + \beta + \gamma\) is ______."),
  [], {"value": 3, "tolerance": 0},
  p(r"\(\lim_{x \to 0}\frac{\alpha x\left(1 + x + \frac{x^2}{2!} + \frac{x^3}{3!} + \ldots\right) - \beta\left(x - \frac{x^2}{2} + \frac{x^3}{3} + \ldots\right) + \gamma x^2\left(1 - x + \frac{x^2}{2!} - \frac{x^3}{3!} + \ldots\right)}{x^3} = 10\)",
    r"\(\Rightarrow \alpha - \beta = 0 \Rightarrow \alpha = \beta\)",
    r"\(\Rightarrow \alpha + \frac{\beta}{2} + \gamma = 0 \Rightarrow \gamma = -\frac{3\beta}{2}\)",
    r"\(\Rightarrow \frac{\alpha}{2} - \frac{\beta}{3} - \gamma = 10 \Rightarrow \frac{\beta}{2} - \frac{\beta}{3} + \frac{3\beta}{2} = 10 \Rightarrow \frac{3\beta - 2\beta + 9\beta}{6} = 10\)",
    r"\(\because \beta = 6,\ \alpha = 6,\ \gamma = -9\)",
    r"So, the value of \(\alpha + \beta + \gamma = 3\)"))

paper.save()
