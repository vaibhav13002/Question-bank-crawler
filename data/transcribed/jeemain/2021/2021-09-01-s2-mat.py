"""1 Sep 2021 Shift 2, Maths (Q1-Q30), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2021-09-01-s2-mat")
q, img, at = paper.q, paper.img, paper.at

NUM = ("The printed paper numbers its Numerical Value Type section 1-10 again; it is numbered {n} here "
       "(printed {m}) so that numbers stay unique.")

at(2)

q(1, "Relations and Functions",
  p(r"The range of the function \(f(x) = \log_{\sqrt{5}}\left(3 + \cos\left(\frac{3\pi}{4} + x\right) + \cos\left(\frac{\pi}{4} + x\right) + \cos\left(\frac{\pi}{4} - x\right) - \cos\left(\frac{3\pi}{4} - x\right)\right)\) is"),
  opts(r"\(\left[\frac{1}{\sqrt{5}}, \sqrt{5}\right]\)", r"\((0, \sqrt{5})\)", r"\([0, 2]\)", r"\([-2, 2]\)"),
  ["C"],
  p(r"\(f(x) = \log_{\sqrt{5}}\left(3 - \sqrt{2}\sin x + \sqrt{2}\cos x\right)\)",
    r"\(-2 \le \left(-\sqrt{2}\sin x + \sqrt{2}\cos x\right) \le 2\)",
    r"\(\Rightarrow 1 \le \left(3 - \sqrt{2}\sin x + \sqrt{2}\cos x\right) \le 5\)",
    r"\(\Rightarrow \log_{\sqrt{5}} 1 \le f(x) \le \log_{\sqrt{5}} 5\)",
    r"\(\Rightarrow 0 \le f(x) \le 2\)"))

q(2, "Application of Derivatives",
  p(r"The function \(f(x) = x^3 - 6x^2 + ax + b\) is such that \(f(2) = f(4) = 0\). Consider two statements.",
    r"\((S_1)\) : there exists \(x_1, x_2 \in (2, 4)\), \(x_1 \lt x_2\), such that \(f'(x_1) = -1\) and \(f'(x_2) = 0\).",
    r"\((S_2)\) : there exists \(x_3, x_4 \in (2, 4)\), \(x_3 \lt x_4\), such that \(f\) is decreasing in \((2, x_4)\), increasing in \((x_4, 4)\) and \(2f'(x_3) = \sqrt{3}f(x_4)\) then"),
  opts(r"\((S_1)\) is true and \((S_2)\) is false", r"both \((S_1)\) and \((S_2)\) are false",
       r"both \((S_1)\) and \((S_2)\) are true", r"\((S_1)\) is false and \((S_2)\) is true"),
  ["C"],
  p(r"\(f(2) = 0 \Rightarrow 2a + b = 16\)",
    r"\(f(4) = 0 \Rightarrow 4a + b = 32\)",
    r"\(\Rightarrow a = 8,\ b = 0\)",
    r"\(f(x) = x^3 - 6x^2 + 8x = x(x - 2)(x - 4)\)",
    img(2, 3, (170, 121, 600, 340), "Graph of y = f(x), a cubic crossing the x-axis at 0, 2 and 4, with a local maximum between 0 and 2 and a local minimum at x = 2 + 2/sqrt(3)"),
    r"\(f'(x) = 3x^2 - 12x + 8\)",
    r"\(f'(x) = 0 \Rightarrow x = 2 \pm \frac{2}{\sqrt{3}}\)",
    r"\(\Rightarrow x_2 = 2 + \frac{2}{\sqrt{3}} \in (2, 4)\)",
    r"Now \(f'(x_1) = -1 \Rightarrow 3x_1^2 - 12x_1 + 9 = 0 \Rightarrow x_1 = 1, 3\) but \(x_1 \in (2, 4) \Rightarrow x = 3\) (\(S_1\) is true)",
    r"Also \(f(x)\) is decreasing in \((2, x_4)\) and increasing in \((x_4, 4)\)",
    r"\(\Rightarrow f'(x_4) = 0\)",
    r"\(\Rightarrow x_4 = 2 + \frac{2}{\sqrt{3}}\) and \(2f'(x_3) = \sqrt{3}f(x_4)\)",
    r"So, \(2(3x_3^2 - 12x_3 + 8) = \sqrt{3}\left(2 + \frac{2}{\sqrt{3}}\right)\left(\frac{2}{\sqrt{3}}\right)\left(\frac{2}{\sqrt{3}} - 2\right)\)",
    r"\(x_3 = \frac{8}{3}, \frac{4}{3}\) (\(S_2\) is true)",
    r"But \(2 \lt x_3 \lt x_4\) so \(x_3 = \frac{8}{3}\)"))

at(3)

q(3, "Three Dimensional Geometry",
  p(r"The distance of line \(3y - 2z - 1 = 0 = 3x - z + 4\) from the point \((2, -1, 6)\) is :"),
  opts(r"\(2\sqrt{5}\)", r"\(2\sqrt{6}\)", r"\(4\sqrt{2}\)", r"\(\sqrt{26}\)"),
  ["B"],
  p("Equation of the line",
    r"\(\frac{3y - 1}{2} = \frac{z - 0}{1} = \frac{3x + 4}{1} \Rightarrow \frac{x + \frac{4}{3}}{\frac{1}{3}} = \frac{y - \frac{1}{3}}{\frac{2}{3}} = \frac{z - 0}{1}\)",
    img(3, 3, (170, 1130, 610, 1360), "Line PL through P(-4/3, 1/3, 0) and the point (i/3 + 2j/3 + k) with the point Q(2, -1, 6) off the line, and R the foot of the perpendicular from Q to the line"),
    r"\(PR = \left|\frac{\frac{1}{3}\left(2 + \frac{4}{3}\right) + \frac{2}{3}\left(-1 - \frac{1}{3}\right) + 1(6 - 0)}{\sqrt{\frac{1}{9} + \frac{4}{9} + 1}}\right|\)",
    r"\(PR = 4\sqrt{\frac{14}{9}}\)",
    r"\(QR^2 = PQ^2 - PR^2\)",
    r"\(= \frac{100}{9} + \frac{16}{9} + 36 - \frac{224}{9}\)",
    r"\(QR = \sqrt{24} = 2\sqrt{6}\)"))

at(4)

q(4, "Permutations and Combinations",
  p(r"Let \(P_1, P_2, \ldots, P_{15}\) be 15 points on a circle. The number of distinct triangles formed by points \(P_i, P_j, P_k\) such that \(i + j + k \ne 15\), is :"),
  opts("455", "443", "12", "419"),
  ["B"],
  p(r"\(i + j + k = 15\)",
    r"when \(i = 1,\ j + k = 14 \Rightarrow (2, 12)\ (3, 11)\ (4, 10)\ (5, 9)\ (6, 8) = 5\)",
    r"\(i = 2,\ j + k = 13 \Rightarrow (3, 10) \ldots\ (6, 7) = 4\)",
    r"\(i = 3,\ j + k = 12 \Rightarrow (4, 8)\ (5, 7) = 2\)",
    r"\(i = 4,\ j + k = 11 \Rightarrow (5, 6) = 1\)",
    r"\(\Rightarrow 12\) ways",
    r"\(\therefore\) The number of possible triangles using the vertices \(P_i, P_j, P_k\) such that \(i + j + k \ne 15\) is equal to \({}^{15}C_3 - 12 = 455 - 12 = 443\)"))

q(5, "Complex Numbers and Quadratic Equations",
  p(r"The number of pairs \((a, b)\) of real numbers, such that whenever \(\alpha\) is a root of the equation \(x^2 + ax + b = 0\), \(\alpha^2 - 2\) is also a root of this equation, is"),
  opts("4", "6", "8", "2"),
  ["B"],
  p(r"Consider the equation \(x^2 + ax + b\)",
    r"It has two roots (not necessarily real \(\alpha\) and \(\beta\))",
    r"Either \(\alpha = \beta\) or \(\alpha \ne \beta\)",
    r"Case-I If \(\alpha = \beta\), So \(\alpha = \alpha^2 - 2 \Rightarrow \alpha = -1, 2\)",
    r"When \(\alpha = -1\) then \((a, b) = (2, 1)\)",
    r"\(\alpha = 2\) then \((a, b) = (-4, 4)\)",
    r"Case-II If \(\alpha \ne \beta\) then",
    r"(1) \(\alpha = \alpha^2 - 2\) and \(\beta = \beta^2 - 2\)",
    r"Here \((\alpha, \beta) = (2, -1)\) or \((-1, 2)\)",
    r"Hence \((a, b) = (-(\alpha + \beta), \alpha\beta) = (-1, -2)\)",
    r"(2) \(\alpha = \beta^2 - 2\) and \(\beta = \alpha^2 - 2\)",
    r"then \(\alpha - \beta = \beta^2 - \alpha^2 = (\beta - \alpha)(\beta + \alpha)\)",
    r"Since \(\alpha \ne \beta\), \(\alpha + \beta + 1 = 0\)",
    r"Also we get \(\alpha + \beta = \beta^2 + \alpha^2 - 4\)",
    r"\(\alpha + \beta = (\beta + \alpha)^2 - 2\alpha\beta - 4\)",
    r"Thus \(-1 = 1 - 2\alpha\beta - 4\) which implies",
    r"\(\alpha\beta = -1\) Therefore \((a, b) = (-(\alpha + \beta), \alpha\beta) = (1, -1)\)",
    r"(3) \(\alpha = \alpha^2 - 2 = \beta^2 - 2\) and \(\alpha \ne \beta\)",
    r"\(\Rightarrow \alpha = -\beta\)",
    r"Thus \(\alpha = 2, \beta = -2\)",
    r"Or \(\alpha = -1, \beta = 1\)",
    r"There \((a, b) = (0, -4)\) and \((0, -1)\)",
    r"(4) \(\beta = \alpha^2 - 2 = \beta^2 - 2\) and \(\alpha \ne \beta\) not same as (3)",
    "Therefore we get 6 pairs of (a, b)",
    r"Which are \((2, 1), (-4, 4), (-1, -2), (1, -1), (0, -4), (0, -1)\)"))

at(5)

q(6, "Trigonometric Functions",
  p(r"If n is the number of solutions of the equation \(2\cos x\left(4\sin\left(\frac{\pi}{4} + x\right)\sin\left(\frac{\pi}{4} - x\right) - 1\right) = 1\), \(x \in [0, \pi]\) and S is the sum of all these solutions, then the ordered pair \((n, S)\) is :"),
  opts(r"\(\left(3, \frac{13\pi}{9}\right)\)", r"\(\left(3, \frac{5\pi}{3}\right)\)", r"\(\left(2, \frac{8\pi}{9}\right)\)", r"\(\left(2, \frac{2\pi}{3}\right)\)"),
  ["A"],
  p(r"\(2\cos x\left(4\sin\left(\frac{\pi}{4} + x\right)\sin\left(\frac{\pi}{4} - x\right) - 1\right) = 1\)",
    r"\(\Rightarrow 2\cos x\,(2\cos(2x) - 2\cos(\pi/2) - 1) = 1\)",
    r"\(\Rightarrow 2\cos x\,(4\cos^2 x - 3) = 1 \Rightarrow \cos 3x = \frac{1}{2}\)",
    r"\(\Rightarrow 3x = \frac{\pi}{3}, \frac{5\pi}{3}, \frac{7\pi}{3} \Rightarrow x = \frac{\pi}{9}, \frac{5\pi}{9}, \frac{7\pi}{9}\)",
    r"No. of solutions \(= n = 3\)",
    r"Sum of solutions \(= S = \frac{13\pi}{9}\)"))

at(6)

q(7, "Application of Integrals",
  p(r"The area, enclosed by the curves \(y = \sin x + \cos x\) and \(y = |\cos x - \sin x|\) and the lines \(x = 0\), \(x = \frac{\pi}{2}\), is :"),
  opts(r"\(2(\sqrt{2} + 1)\)", r"\(2\sqrt{2}(\sqrt{2} + 1)\)", r"\(2\sqrt{2}(\sqrt{2} - 1)\)", r"\(4(\sqrt{2} - 1)\)"),
  ["C"],
  p(r"\(A = \int_0^{\pi/2}\left((\cos x + \sin x) - |\cos x - \sin x|\right)dx\)",
    r"\(A = \int_0^{\pi/4}\left((\cos x + \sin x) - (\cos x - \sin x)\right)dx + \int_{\pi/4}^{\pi/2}\left((\cos x + \sin x) - (\sin x - \cos x)\right)dx\)",
    r"\(A = 2\int_0^{\pi/4}\sin x\,dx + 2\int_{\pi/4}^{\pi/2}\cos x\,dx\)",
    r"\(= 2\left(-\frac{1}{\sqrt{2}} + 1\right) + 2\left(1 - \frac{1}{\sqrt{2}}\right) = 4 - 2\sqrt{2} = 2\sqrt{2}(\sqrt{2} - 1)\)"))

q(8, "Sets",
  p(r"Which of the following is equivalent to the Boolean expression \(p \wedge \sim q\) ?"),
  opts(r"\(\sim p \to \sim q\)", r"\(\sim(q \to p)\)", r"\(\sim(p \to \sim q)\)", r"\(\sim(p \to q)\)"),
  ["D"],
  p(r"\(\sim(p \to q)\)",
    r"\(\equiv \sim(\sim p \vee q)\)",
    r"\(\equiv (p \wedge \sim q)\)"))

q(9, "Inverse Trigonometric Functions",
  p(r"\(\cos^{-1}(\cos(-5)) + \sin^{-1}(\sin(6)) - \tan^{-1}(\tan(12))\) is equal to :",
    "(The inverse trigonometric functions take the principal values)"),
  opts(r"\(4\pi - 9\)", r"\(3\pi + 1\)", r"\(3\pi - 11\)", r"\(4\pi - 11\)"),
  ["D"],
  p(r"\(\cos^{-1}(\cos(-5)) + \sin^{-1}(\sin 6) - \tan^{-1}(\tan(12))\)",
    r"\(= 2\pi - 5 + (-2\pi + 6) - (12 - 4\pi)\)",
    r"\(= 4\pi - 11\)"))

at(7)

q(10, "Limits and Derivatives",
  p(r"Let \(f : R \to R\) be a continuous function. Then \(\displaystyle\lim_{x \to \pi/4}\frac{\frac{\pi}{4}\int_2^{\sec^2 x} f(x)\,dx}{x^2 - \frac{\pi^2}{16}}\) is equal to :"),
  opts(r"\(2f(\sqrt{2})\)", r"\(4f(2)\)", r"\(f(2)\)", r"\(2f(2)\)"),
  ["D"],
  p(r"Using L-Hospital's rule, \(\displaystyle\lim_{x \to \frac{\pi}{4}}\frac{\frac{\pi}{4}\cdot 2\cdot\sec x\cdot\sec x\tan x\cdot f(\sec^2 x) - 0}{2x}\)",
    r"\(= \frac{\frac{\pi}{4}\cdot 2(\sqrt{2})^2\cdot(1)\cdot f(2)}{2\cdot\frac{\pi}{4}} = 2f(2)\)"))

q(11, "Conic Sections",
  p(r"Consider the parabola with vertex \(\left(\frac{1}{2}, \frac{3}{4}\right)\) and the directrix \(y = \frac{1}{2}\). Let P be the point where the parabola meets the line \(x = -\frac{1}{2}\). If the normal to the parabola at P intersects the parabola again at the point Q, then \((PQ)^2\) is equal to"),
  opts(r"\(\frac{15}{2}\)", r"\(\frac{125}{16}\)", r"\(\frac{25}{2}\)", r"\(\frac{75}{8}\)"),
  ["B"],
  p(r"Equation of the parabola is \(\left(x - \frac{1}{2}\right)^2 = \left(y - \frac{3}{4}\right)\)",
    r"Point \(P\left(\frac{-1}{2}, \frac{7}{4}\right)\)",
    r"equation of normal at \(P\left(\frac{-1}{2}, \frac{7}{4}\right)\) is \(x = 2y - 4\)",
    r"Point \(Q(2, 3)\)",
    r"\((PQ)^2 = \left(2 + \frac{1}{2}\right)^2 + \left(3 - \frac{7}{4}\right)^2\)",
    r"\(= \frac{25}{4} + \frac{25}{16} = \frac{125}{16}\)"))

at(8)

q(12, "Sequences and Series",
  p(r"Let \(S_n = 1\cdot(n - 1) + 2\cdot(n - 2) + 3\cdot(n - 3) + \ldots + (n - 1)\cdot 1\), \(n \ge 4\).",
    r"The sum \(\displaystyle\sum_{n=4}^{\infty}\left(\frac{2S_n}{n!} - \frac{1}{(n - 2)!}\right)\) is equal to :"),
  opts(r"\(\frac{e}{3}\)", r"\(\frac{e}{6}\)", r"\(\frac{e - 2}{6}\)", r"\(\frac{e - 1}{3}\)"),
  ["D"],
  p(r"\(S_n = \sum_{r=1}^{n-1} r(n - r) = \frac{n(n^2 - 1)}{6}\)",
    r"\(\frac{2S_n}{n!} = \frac{(n + 1)}{3(n - 2)!}\)",
    r"\(\Rightarrow \sum_{n=4}^{\infty}\left(\frac{2S_n}{n!} - \frac{1}{(n - 2)!}\right) = \sum_{n=4}^{\infty}\frac{(n - 2)}{3(n - 2)!} = \frac{1}{3}\sum_{n=4}^{\infty}\frac{1}{(n - 3)!}\)",
    r"\(= \frac{1}{3}\left(\frac{1}{1!} + \frac{1}{2!} + \frac{1}{3!} + \ldots\right) = \frac{e - 1}{3}\)"))

q(13, "Probability",
  p("Two square are chosen at random on a chessboard (see figure). The probability that they have a side in common is :",
    img(13, 8, (170, 815, 555, 1020), "An 8 by 8 chessboard grid, labelled 64 squares")),
  opts(r"\(\frac{1}{18}\)", r"\(\frac{2}{7}\)", r"\(\frac{1}{7}\)", r"\(\frac{1}{9}\)"),
  ["A"],
  p(r"Total ways \(= {}^{64}C_2 = 32 \times 63\)",
    r"Fav. ways = a rectangle is chosen of size \(2 \times 1\) or \(1 \times 2 = 2(7 \times 8)\)",
    r"Probability \(= \frac{2 \times 7 \times 8}{32 \times 63} = \frac{1}{18}\)"))

at(9)

q(14, "Matrices",
  p(r"Let \(J_{n,m} = \int_0^{1/2}\frac{x^n}{x^m - 1}dx,\ \forall n \gt m\) and \(n, m \in N\), consider a matrix \(A = [a_{ij}]_{3 \times 3}\) where",
    r"\(a_{ij} = \begin{cases} J_{6+i,3} - J_{i+3,3}, & i \le j \\ 0, & i \gt j \end{cases}\). Then \(|\operatorname{adj} A^{-1}|\) is :"),
  opts(r"\((105)^2 \times 2^{38}\)", r"\((15)^2 \times 2^{42}\)", r"\((105)^2 \times 2^{36}\)", r"\((15)^2 \times 2^{34}\)"),
  ["A"],
  p(r"\(\because A = \begin{bmatrix} a_{11} & a_{12} & a_{13} \\ 0 & a_{22} & a_{23} \\ 0 & 0 & a_{33} \end{bmatrix} \Rightarrow |A| = a_{11}a_{22}a_{33}\)",
    r"\(\Rightarrow |A| = (J_{7,3} - J_{4,3})\cdot(J_{8,3} - J_{5,3})\cdot(J_{9,3} - J_{6,3})\)",
    r"\(= \int_0^{1/2}\left(\frac{x^7 - x^4}{x^3 - 1}\right)dx\cdot\int_0^{1/2}\left(\frac{x^8 - x^5}{x^3 - 1}\right)dx\cdot\int_0^{1/2}\left(\frac{x^9 - x^6}{x^3 - 1}\right)dx\)",
    r"\(= \int_0^{1/2}x^4\,dx\cdot\int_0^{1/2}x^5\,dx\cdot\int_0^{1/2}x^6\,dx\)",
    r"\(= \left.\frac{x^5}{5}\right|_0^{1/2}\left.\frac{x^6}{6}\right|_0^{1/2}\left.\frac{x^7}{7}\right|_0^{1/2} = \frac{1}{(210)\cdot(2)^{18}}\)",
    r"Now \(|\operatorname{adj}A^{-1}| = |A^{-1}|^2 = \frac{1}{|A|^2} = ((210)\cdot(2^{18}))^2 = (105)^2\cdot(2)^{38}\)"))

q(15, "Three Dimensional Geometry",
  p(r"Let the acute angle bisector of the two planes \(x - 2y - 2z + 1 = 0\) and \(2x - 3y - 6z + 1 = 0\) be the plane P. Then which of the following points lies on P ?"),
  opts(r"\(\left(-2, 0, -\frac{1}{2}\right)\)", r"\(\left(3, 1, -\frac{1}{2}\right)\)", r"\((4, 0, -2)\)", r"\((0, 2, -4)\)"),
  ["A"],
  p("Angle bisectors",
    r"\(\frac{x - 2y - 2z + 1}{\sqrt{1 + 4 + 4}} = \pm\frac{2x - 3y - 6z + 1}{\sqrt{4 + 9 + 36}}\)",
    r"\(\Rightarrow x - 5y + 4z + 4 = 0\) and \(13x - 23y - 32z + 10 = 0\)",
    r"Let \(\theta\) be the angle between the planes \(x - 5y + 4z + 4 = 0\) and \(x - 2y - 2z + 1 = 0\), we have",
    r"\(\cos\theta = \frac{1 + 10 - 8}{\sqrt{1 + 4 + 4}\cdot\sqrt{1 + 25 + 16}} = \frac{1}{\sqrt{42}} \Rightarrow \tan\theta = \sqrt{41} \gt 1\)",
    r"\(\Rightarrow \theta \gt 45^\circ\)",
    r"Then acute angle bisector is plane \(P : 13x - 23y - 32z + 10 = 0\)",
    r"Point \(\left(-2, 0, -\frac{1}{2}\right)\) lies on the plane P"))

at(10)

q(16, "Determinants",
  p("Consider the system of linear equations",
    r"\(-x + y + 2z = 0\)",
    r"\(3x - ay + 5z = 1\)",
    r"\(2x - 2y - az = 7\)",
    r"Let \(S_1\) be the set of all \(a \in R\) for which the system is inconsistent and \(S_2\) be the set of all \(a \in R\) for which the system has infinitely many solutions. If \(n(S_1)\) and \(n(S_2)\) denote the number of elements in \(S_1\) and \(S_2\) respectively, then"),
  opts(r"\(n(S_1) = 2,\ n(S_2) = 2\)", r"\(n(S_1) = 2,\ n(S_2) = 0\)", r"\(n(S_1) = 0,\ n(S_2) = 2\)", r"\(n(S_1) = 1,\ n(S_2) = 0\)"),
  ["B"],
  p(r"For system inconsistent \(D = \begin{vmatrix} -1 & 1 & 2 \\ 3 & -a & 5 \\ 2 & -2 & -a \end{vmatrix} = 0\)",
    r"\(\Rightarrow a^2 - 7a + 12 = 0 \Rightarrow a = 3, 4\)",
    r"\(D_x = \begin{vmatrix} 0 & 1 & 2 \\ 1 & -a & 5 \\ 7 & -2 & -a \end{vmatrix} = 15a + 31\)",
    r"\(D_x \ne 0\) for \(a = 3, 4 \Rightarrow n(S_1) = 2\)",
    "Now for infinitely many solutions",
    r"\(D = 0\) also \(D_x = D_y = D_z = 0\) which is not possible value of any real of \(a \Rightarrow n(S_2) = 0\)"))

q(17, "Integrals",
  p(r"The function \(f(x)\), that satisfies the condition \(f(x) = x + \int_0^{\pi/2}\sin x\cdot\cos y\,f(y)\,dy\), is"),
  opts(r"\(x + \frac{\pi}{2}\sin x\)", r"\(x + (\pi + 2)\sin x\)", r"\(x + \frac{2}{3}(\pi - 2)\sin x\)", r"\(x + (\pi - 2)\sin x\)"),
  ["D"],
  p(r"\(f(x) = x + \int_0^{\pi/2}\sin x\cdot\cos y\,f(y)\,dy\)",
    r"\(f(x) = x + k\sin x\), where \(k = \int_0^{\pi/2}\cos y\cdot f(y)\,dy\) .....(1)",
    r"\(\Rightarrow f(x) = x + \int_0^{\pi/2}\sin x\cos y\,(y + k\sin y)\,dy\)",
    r"\(f(x) = x + \sin x\int_0^{\pi/2}y\cos y\,dy + \frac{k}{2}\sin x\int_0^{\pi/2}\sin 2y\,dy\)",
    r"\(f(x) = x + \frac{(\pi - 2)\sin x}{2} + \frac{k\sin x}{2}\) ......(2)",
    "from (1) & (2)",
    r"\(k = \frac{\pi}{2} - 1 + \frac{k}{2} \Rightarrow k = \pi - 2\)",
    r"So \(f(x) = x + (\pi - 2)\sin x\)"))

at(11)

q(18, "Sequences and Series",
  p(r"Let \(a_1, a_2, \ldots, a_{21}\) be an AP such that \(\displaystyle\sum_{n=1}^{20}\frac{1}{a_n a_{n+1}} = \frac{4}{9}\). If the sum of this AP is 189, then \(a_6 a_{16}\) is equal to"),
  opts("57", "48", "72", "36"),
  ["C"],
  p(r"\(\sum_{n=1}^{20}\frac{1}{a_n a_{n+1}} = \frac{4}{9}\) [let common difference of AP is \(d = a_{n+1} - a_n\)]",
    r"\(= \frac{1}{d}\sum_{n=1}^{20}\left(\frac{1}{a_n} - \frac{1}{a_{n+1}}\right) \Rightarrow \frac{1}{d}\left[\left(\frac{1}{a_1} - \frac{1}{a_2}\right) + \left(\frac{1}{a_2} - \frac{1}{a_3}\right) + \ldots + \left(\frac{1}{a_{20}} - \frac{1}{a_{21}}\right)\right] = \frac{4}{9}\)",
    r"\(\Rightarrow \frac{1}{d}\left(\frac{1}{a_1} - \frac{1}{a_{21}}\right) = \frac{4}{9}\)",
    r"\(\Rightarrow \frac{1}{d}\left(\frac{a_{21} - a_1}{a_1 a_{21}}\right) = \frac{4}{9} \Rightarrow \frac{20d}{d(a_1 a_{21})} = \frac{4}{9} \Rightarrow a_1 a_{21} = 45\)",
    r"\(a_1(a_1 + 20d) = 45\) .........(1)",
    r"Now sum of first 21 terms \(= \frac{21}{2}(2a_1 + 20d) = 189 \Rightarrow a_1 + 10d = 9\) ........(2)",
    r"by using equation (1) and (2) we get \(a_1 = 3,\ d = \frac{3}{5}\) otherwise \(a_1 = 15,\ d = -\frac{3}{5}\)",
    "So,",
    r"\(a_6 a_{16} = (a_1 + 5d)(a_1 + 15d) = 72\)"))

at(12)

q(19, "Differential Equations",
  p(r"If \(y = y(x)\) is the solution curve of the differential equation \(x^2\,dy + \left(y - \frac{1}{x}\right)dx = 0\); \(x \gt 0\), and \(y(1) = 1\), then \(y\left(\frac{1}{2}\right)\) is equal to"),
  opts(r"\(\frac{3}{2} - \frac{1}{\sqrt{e}}\)", r"\(3 + e\)", r"\(3 + \frac{1}{\sqrt{e}}\)", r"\(3 - e\)"),
  ["D"],
  p(r"\(x^2\,dy + y\,dx = \frac{dx}{x}\)",
    r"\(\Rightarrow \frac{dy}{dx} + \frac{y}{x^2} = \frac{1}{x^3}\)",
    r"I.F. \(= e^{\int\frac{1}{x^2}dx} = e^{-\frac{1}{x}}\)",
    r"\(\Rightarrow y\cdot e^{-\frac{1}{x}} = \int e^{-\frac{1}{x}}\cdot\frac{1}{x^3}\,dx + C\)",
    r"Let \(\frac{-1}{x} = t \Rightarrow \frac{1}{x^2}dx = dt\)",
    r"\(\Rightarrow y\cdot e^{-\frac{1}{x}} = \int -te^t\,dt + C\)",
    r"\(= -[te^t - e^t] + C\)",
    r"\(\Rightarrow y\cdot e^{-\frac{1}{x}} = \frac{1}{x}e^{-\frac{1}{x}} + e^{-\frac{1}{x}} + C\)",
    r"Put \(x = 1\)",
    r"\(\Rightarrow (1)\cdot e^{-1} = \frac{e^{-1}}{1} + e^{-1} + C\)",
    r"\(\Rightarrow C = -e^{-1}\)",
    r"Equation is \(y\cdot e^{-\frac{1}{x}} = \frac{1}{x}e^{-\frac{1}{x}} + e^{-\frac{1}{x}} - e^{-1}\)",
    r"\(\Rightarrow y = \frac{1}{x} + 1 - \frac{e^{\frac{1}{x}}}{e}\)",
    r"At \(x = \frac{1}{2} \Rightarrow y\left(\frac{1}{2}\right) = 2 + 1 - \frac{e^2}{e} \Rightarrow y = 3 - e\)"))

at(13)

q(20, "Conic Sections",
  p(r"Let \(\theta\) be the acute angle between the tangents to the ellipse \(\frac{x^2}{9} + \frac{y^2}{1} = 1\) and the circle \(x^2 + y^2 = 3\) at their point of intersection in the first quadrant. Then \(\tan\theta\) is equal to :"),
  opts(r"\(\frac{5}{2\sqrt{3}}\)", r"\(\frac{4}{\sqrt{3}}\)", r"\(\frac{2}{\sqrt{3}}\)", "2"),
  ["C"],
  p(r"The point of intersection of the curves \(\frac{x^2}{9} + \frac{y^2}{1} = 1\) and \(x^2 + y^2 = 3\) in the first quadrant is \(\left(\frac{3}{2}, \frac{\sqrt{3}}{2}\right)\)",
    r"Now slope of tangent to the ellipse \(\frac{x^2}{9} + \frac{y^2}{1} = 1\) at \(\left(\frac{3}{2}, \frac{\sqrt{3}}{2}\right)\) is \(m_1 = -\frac{1}{3\sqrt{3}}\)",
    r"and slope of tangent to the circle \(x^2 + y^2 = 3\) at \(\left(\frac{3}{2}, \frac{\sqrt{3}}{2}\right)\) is \(m_2 = -\sqrt{3}\)",
    r"So, if acute angle between both curves is \(\theta\) then \(\tan\theta = \left|\frac{m_1 - m_2}{1 + m_1 m_2}\right| = \left|\frac{-\frac{1}{3\sqrt{3}} + \sqrt{3}}{1 + \left(-\frac{1}{3\sqrt{3}}\right)\left(-\sqrt{3}\right)}\right| = \left(\frac{2}{\sqrt{3}}\right)\)"))

q(21, "Complex Numbers and Quadratic Equations",
  p(r"Let \(f(x)\) be a polynomial of degree 3 such that \(f(k) = -\frac{2}{k}\) for \(k = 2, 3, 4, 5\). Then the value of \(52 - 10f(10)\) is equal to :"),
  [],
  {"value": 26, "tolerance": 0},
  p(r"Let \(kf(k) + 2 = a(k - 2)(k - 3)(k - 4)(k - 5)\) ....(i)",
    r"Put \(k = 0\)",
    r"\(2 = a(-2)(-3)(-4)(-5)\)",
    r"\(a = \frac{1}{60}\)",
    r"Put \(a = \frac{1}{60}\) in (i), we get",
    r"\(kf(k) + 2 = \frac{1}{60}(k - 2)(k - 3)(k - 4)(k - 5)\)",
    r"Now, put \(k = 10\)",
    r"\(10f(10) + 2 = \frac{1}{60} \times 8 \times 7 \times 6 \times 5\)",
    r"\(10f(10) = 26\)",
    r"So, \(52 - 10f(10) = 26\)"),
  note=NUM.format(n=21, m=1))

at(14)

q(22, "Probability",
  p(r"Let X be a random variable with distribution :",
    "<table><tr><th>\\(x\\)</th><td>\\(-2\\)</td><td>\\(-1\\)</td><td>\\(3\\)</td><td>\\(4\\)</td><td>\\(6\\)</td></tr>"
    "<tr><th>\\(P(X = x)\\)</th><td>\\(\\frac{1}{5}\\)</td><td>\\(a\\)</td><td>\\(\\frac{1}{3}\\)</td><td>\\(\\frac{1}{5}\\)</td><td>\\(b\\)</td></tr></table>",
    r"If the mean of x is 2.3 and variance of X is \(\sigma^2\) then \(100\sigma^2\) is equal to"),
  [],
  {"value": 781, "tolerance": 0},
  p(r"Given mean is \(\mu = \sum p_i x_i = 2.3\)",
    r"\(\Rightarrow \frac{-2}{5} - a + 1 + \frac{4}{5} + 6b = 2.3\)",
    r"\(\Rightarrow 6b - a = 0.9\) .....(1)",
    r"Also \(\sum p_i = 1\)",
    r"\(\Rightarrow \frac{1}{5} + a + \frac{1}{3} + \frac{1}{5} + b = 1 \Rightarrow a + b = \frac{4}{15}\) .....(2)",
    r"Solving, we get \(a = \frac{1}{10};\ b = \frac{1}{6}\)",
    r"Variance is \(\sigma^2 = \sum p_i x_i^2 - \mu^2\)",
    r"\(\Rightarrow \sigma^2 = \frac{1}{5}(4) + \frac{1}{10}(1) + \frac{1}{3}(9) + \frac{1}{5}(16) + \frac{1}{6}(36) - 5.29\)",
    r"\(\Rightarrow \sigma^2 = 7.81\)",
    r"\(\Rightarrow 100\sigma^2 = 781\)"),
  note=NUM.format(n=22, m=2))

q(23, "Binomial Theorem",
  p(r"If the sum of the coefficients in the expansion of \((x + y)^n\) is 4096, then the greatest coefficient in the expansion is :"),
  [],
  {"value": 924, "tolerance": 0},
  p(r"Sum of coefficients of the expression \((x + y)^n\) is \(2^n = 4096 = 2^{12} \Rightarrow n = 12\)",
    r"now greatest binomial coefficient of the expression \((x + y)^n\) is \({}^nC_6 = {}^{12}C_6 = 924\)"),
  note=NUM.format(n=23, m=3))

q(24, "Permutations and Combinations",
  p("All the arrangements, with or without meaning, of the word FARMER are written excluding any word that has two R appearing together. The arrangements are listed serially in the alphabetic order as in the English dictionary. Then the serial number of the word FARMER in this list is :"),
  [],
  {"value": 77, "tolerance": 0},
  p(r"Number of such words start with A \(\to \frac{5!}{2!} - 4! = 36\)",
    r"Number of such words start with E \(\to \frac{5!}{2!} - 4! = 36\)",
    r"Number of such words start with FAE \(\to \frac{3!}{2!} - 2 = 1\)",
    r"Number of such words start with FAM \(\to \frac{3!}{2!} - 2 = 1\)",
    r"Number of such words start with FARE \(\to 2! = 2\)",
    r"Number of such words start with FARMER \(\to 1\)",
    "Total = 77"),
  note=NUM.format(n=24, m=4))

at(15)

q(25, "Continuity and Differentiability",
  p(r"Let \([t]\) denote the greatest integer \(\le t\). The number of points where the function \(f(x) = [x]\,|x^2 - 1| + \sin\left(\frac{\pi}{[x] + 3}\right) - [x + 1]\), \(x \in (-2, 2)\) is not continuous is :"),
  [],
  {"value": 2, "tolerance": 0},
  p(r"As \([\cdot]\) is discontinuous at integers so check at \(x = -1, 0, 1\) only",
    r"at \(x = -1\) we have LHL \(= (-2)\cdot(0) + \sin(\pi) + 1 = 1\)",
    r"RHL \(= (-1)\cdot(0) + \sin\left(\frac{\pi}{2}\right) - 0 = 1\)",
    r"\(f(-1) = 1 \Rightarrow\) continuous",
    r"again at \(x = 0\)",
    r"LHL \(= (-1)\cdot(1) + \sin\left(\frac{\pi}{2}\right) - 0 = 0\)",
    r"RHL \(= 0 + \sin\left(\frac{\pi}{3}\right) - 1 \ne\) LHL Hence discontinuous",
    r"at \(x = 1\) we have",
    r"LHL \(= 0 + \sin\left(\frac{\pi}{3}\right) - 1\)",
    r"RHL \(= 0 + \sin\left(\frac{\pi}{4}\right) - 2 \ne\) LHL Hence discontinuous",
    "Hence discontinuous at exactly 2 points"),
  note=NUM.format(n=25, m=5))

q(26, "Straight Lines",
  p(r"Let the points of intersections of the lines \(x - y + 1 = 0\), \(x - 2y + 3 = 0\) and \(2x - 5y + 11 = 0\) are the mid points of the sides of a triangle ABC. Then the area of the triangle ABC is"),
  [],
  {"value": 6, "tolerance": 0},
  p(r"If P, Q, R are mid points of sides of \(\triangle ABC\) then",
    r"\(4\cdot\)Area\((\triangle PQR)\) = area\((\triangle ABC)\)",
    r"Area of \((\triangle ABC) = \left|\frac{4}{2C_1C_2C_3}\begin{vmatrix} a_1 & b_1 & c_1 \\ a_2 & b_2 & c_2 \\ a_3 & b_3 & c_3 \end{vmatrix}^2\right|\) where \(C_1, C_2, C_3\) are co-factors of \(c_1, c_2, c_3\)",
    r"\(\left|\frac{2}{(-1)(3)(-1)}\begin{vmatrix} 1 & -1 & 1 \\ 1 & -2 & 3 \\ 2 & -5 & 11 \end{vmatrix}^2\right| = 6\)"),
  note=NUM.format(n=26, m=6))

at(16)

q(27, "Limits and Derivatives",
  p(r"Let \(f(x) = x^6 + 2x^4 + x^3 + 2x + 3\), \(x \in R\). Then the natural number n for which \(\displaystyle\lim_{x \to 1}\frac{x^n f(1) - f(x)}{x - 1} = 44\) is"),
  [],
  {"value": 7, "tolerance": 0},
  p(r"Given \(\displaystyle\lim_{x \to 1}\frac{9x^n - x^6 - 2x^4 - x^3 - 2x - 3}{x - 1} = 44\)",
    r"\(\Rightarrow \displaystyle\lim_{x \to 1} 9\left(\frac{x^n - 1}{x - 1}\right) - \left(\frac{x^6 - 1}{x - 1}\right) - 2\left(\frac{x^4 - 1}{x - 1}\right) - \left(\frac{x^3 - 1}{x - 1}\right) - 2\left(\frac{x - 1}{x - 1}\right) = 44\)",
    r"\(\Rightarrow 9n - 6 - 8 - 3 - 2 = 44\)",
    r"\(\Rightarrow n = 7\)"),
  note=NUM.format(n=27, m=7))

q(28, "Straight Lines",
  p(r"A man starts walking from the point \(P(-3, 4)\), touches the x-axis at R, and then turns to reach at the point \(Q(0, 2)\). The man is walking at a constant speed. If the man reaches the point Q in the minimum time, then \(50((PR)^2 + (RQ)^2)\) is equal to :"),
  [],
  {"value": 1250, "tolerance": 0},
  p(img(28, 16, (170, 1060, 440, 1250), "Path from P(-3, 4) down to a point R on the x-axis and then up to Q(0, 2)"),
    r"For minimum value of \(PR + RQ\)",
    r"R lies on \(PQ'\) (where \(Q'\) is image of Q in x-axis)",
    r"\(\Rightarrow\) Equation of \(PQ'\) is \(2x + y + 2 = 0 \Rightarrow R(-1, 0) \Rightarrow 50((PR)^2 + (RQ)^2) = 50(20 + 5) = 1250\)"),
  note=NUM.format(n=28, m=8))

at(17)

q(29, "Vector Algebra",
  p(r"Let \(\vec{a} = 2\hat{i} - \hat{j} + 2\hat{k}\) and \(\vec{b} = \hat{i} + 2\hat{j} - \hat{k}\). Let a vector \(\vec{v}\) be in the plane containing \(\vec{a}\) and \(\vec{b}\). If \(\vec{v}\) is perpendicular to the vector \(3\hat{i} + 2\hat{j} - \hat{k}\) and its projection on \(\vec{a}\) is 19 units, then \(|2\vec{v}|^2\) is equal to :"),
  [],
  {"value": 1494, "tolerance": 0},
  p(r"\(\vec{v} = \lambda\vec{a} + \mu\vec{b}\)",
    r"\(\vec{v} = (2\lambda + \mu)\hat{i} + (2\mu - \lambda)\hat{j} + (2\lambda - \mu)\hat{k}\)",
    r"given \(\vec{v}\cdot(3\hat{i} + 2\hat{j} - \hat{k}) = 0\)",
    r"\(\Rightarrow \lambda = -4\mu\) .......(1)",
    r"and also \(\vec{v}\cdot\hat{a} = 19 \Rightarrow 9\lambda - 2\mu = 57\) ......(2)",
    r"solving (1) and (2) we get",
    r"\(\lambda = 6,\ \mu = -\frac{3}{2}\)",
    r"\(\Rightarrow 2\vec{v} = 21\hat{i} - 18\hat{j} + 27\hat{k}\)",
    r"\(\Rightarrow |2\vec{v}|^2 = 441 + 324 + 729\)",
    r"\(= 1494\)"),
  note=NUM.format(n=29, m=9))

q(30, "Complex Numbers and Quadratic Equations",
  p(r"If for the complex number z satisfying \(|z - 2 - 2i| \le 1\), the maximum value of \(|3iz + 6|\) is attained at \(a + ib\), then \(a + b\) is equal to :"),
  [],
  {"value": 5, "tolerance": 0},
  p(r"\(|3iz + 6| = 3|z - 2i|\) is maximum at \(z = 3 + 2i\)",
    img(30, 17, (200, 1030, 445, 1230), "Argand diagram of the circle with centre (2, 2) and radius 1, with the points (0, 2) and (3, 2) marked and 1, 2, 3 marked on the x-axis"),
    r"\(\Rightarrow a + b = 5\)"),
  note=NUM.format(n=30, m=10))

paper.save()
