"""28 Jan 2026 Shift 1, Maths (Q1-Q25), from Career Point's whole-paper PDF (Maths on pages 1-15)."""
from transcribe.kit import Paper, opts, p

paper = Paper("2026-01-28-s1-mat")
q, img, at = paper.q, paper.img, paper.at

at(1)

q(1, "Relations and Functions",
  p(r"If \(g(x) = 3x^2 + 2x - 3\), \(f(0) = -3\) and \(4g(f(x)) = 3x^2 - 32x + 72\), then \(f(g(2))\) is equal to:"),
  opts(r"\(\frac{25}{6}\)", r"\(-\frac{25}{6}\)", r"\(\frac{7}{2}\)", r"\(-\frac{7}{2}\)"),
  ["C"],
  p(r"\(g(2) = 13\)",
    r"\(f(g(2)) = f(13)\)",
    r"Now \(4g(f(x)) = 3x^2 - 32x + 72\)",
    r"\(4\left[3f^2(x) + 2f(x) - 3\right] = 3x^2 - 32x + 72\)",
    r"Let \(f(x) = t\)",
    r"\(12t^2 + 8t - \left(3x^2 - 32x + 84\right) = 0\)",
    r"\(f(x) = \frac{-8 \pm \sqrt{64 + 48\left(3x^2 - 32x + 84\right)}}{24}\)",
    r"\(f(x) = \frac{-8 \pm 4(3x - 16)}{24}\)",
    r"\(\because f(0) = -3 \therefore\) we take +ve sign",
    r"\(\therefore f(x) = \frac{-8 + 4(3x - 16)}{24}\)",
    r"\(\therefore f(13) = \frac{-8 + 4 \times 23}{24} = \frac{84}{24} = \frac{7}{2}\)"))

q(2, "Sequences and Series",
  p(r"The value of \(\sum_{k=1}^{\infty}(-1)^{k+1}\left(\frac{k(k+1)}{k!}\right)\) is :"),
  opts(r"\(2/e\)", r"\(1/e\)", r"\(\sqrt{e}\)", r"\(e/2\)"),
  ["B"],
  p(r"\(T_k = (-1)^{k+1} \cdot \frac{k(k+1)}{k!} = (-1)^{k+1}\left(\frac{k(k-1) + 2k}{k!}\right)\)",
    r"\(\therefore\) sum \(= \sum_{k=2}^{\infty}\frac{(-1)^{k+1}}{(k-2)!} + \sum_{k=1}^{\infty}\frac{2(-1)^{k+1}}{(k-1)!}\)",
    r"\(= \left(-\frac{1}{0!} + \frac{1}{1!} - \frac{1}{2!} + \frac{1}{3!} \ldots\right) + \left(\frac{2}{0!} - \frac{2}{1!} + \frac{2}{2!} - \frac{2}{3!} \ldots\right) = \frac{1}{e}\)"))

at(2)

q(3, "Conic Sections",
  p(r"Let \(y = x\) be the equation of a chord of the circle \(C_1\) (in the closed half-plane \(x \geq 0\) ) of diameter 10 passing through the origin. Let \(C_2\) be another circle described on the given chord as its diameter. If the equation of the chord of the circle \(C_2\), which passes through the point (2,3) and is farthest from the center of \(C_2\), is \(x + ay + b = 0\), then \(a - b\) is equal to :"),
  opts("10", "−6", "−2", "6"),
  ["C"],
  p(r"Equation of circle \(C_1\) is",
    r"\(\Rightarrow (x - 5)^2 + y^2 = 5^2\)",
    r"\(\Rightarrow x^2 + y^2 - 10x = 0\)",
    r"Equation of circle \(C_2\) is",
    r"\(\Rightarrow x^2 + y^2 - 5x - 5y = 0\)",
    r"its centre is \(\left(\frac{5}{2}, \frac{5}{2}\right)\)",
    img(3, 2, (185, 550, 452, 748), "circle C1 through the origin and (10,0); the chord y = x meets it at (5,5); the dashed circle C2 has this chord as diameter"),
    img(3, 2, (185, 760, 682, 918), "circle C2 with centre A(5/2, 5/2) on the line y = x; the required chord through B(2,3) is parallel to y = x"),
    r"\(m_{AB} = -1\)",
    r"\(\therefore\) Slope of required chord = 1",
    r"\(\therefore\) equation of required chord is \(x - y + 1 = 0\)",
    r"\(\therefore a = -1,\ b = 1\)",
    r"\(\therefore a - b = -2\)"))

q(4, "Trigonometric Functions",
  p(r"If \(\frac{\tan(A - B)}{\tan A} + \frac{\sin^2 C}{\sin^2 A} = 1\), A, B, C \(\in \left(0, \frac{\pi}{2}\right)\), then"),
  opts("tanA, tanC, tanB are in G.P.", "tanA, tanB, tanC are in G.P.",
       "tanA, tanC, tanB are in A.P.", "tanA, tanB, tanC are in A.P."),
  ["A"],
  p(r"\(\frac{\tan A - \tan B}{(1 + \tan A\tan B)\tan A} + \frac{1 + \cot^2 A}{1 + \cot^2 C} = 1\)",
    r"Put \(\tan A = x, \tan B = y, \tan C = z\)",
    r"\(\therefore \frac{x - y}{(1 + xy)x} + \frac{\left(x^2 + 1\right)z^2}{x^2\left(z^2 + 1\right)} = 1\)",
    r"\(\therefore x(x - y)\left(z^2 + 1\right) + z^2\left(1 + x^2\right)(1 + xy)\)",
    r"\(= (1 + xy)x^2\left(1 + z^2\right)\)",
    "after solving we get",
    r"\(z^2 = xy \quad \because 1 + x^2 \neq 0\)",
    r"\(\therefore \tan^2 C = \tan A \cdot \tan B\)",
    "tanA, tanC, tanB are in G.P."))

at(3)

q(5, "Complex Numbers and Quadratic Equations",
  p(r"Let z be a complex number such that \(|z - 6| = 5\) and \(|z + 2 - 6i| = 5\). Then the value of \(z^3 + 3z^2 - 15z + 141\) is equal to"),
  opts("42", "37", "50", "61"),
  ["C"],
  p(r"Center of first circle \(C_1(6, 0), r_1 = 5\)",
    r"Center of second circle \(C_2(-2, 6), r_2 = 5\)",
    r"\(\because C_1C_2 = r_1 + r_2\)",
    r"\(\therefore\) common point Z is mid point of \(C_1\) &amp; \(C_2\)",
    img(5, 3, (185, 698, 412, 842), "two circles centred at (6,0) and (−2,6) touching at the point z on the line joining the centres"),
    r"\(\therefore z = 2 + 3i\)",
    r"\(\therefore z^2 = 4z - 13\)",
    r"\(\therefore z^3 = 3z - 52\)",
    r"\(\therefore z^3 + 3z^2 - 15z + 141 = 50\)"))

q(6, "Straight Lines",
  p(r"Let ABC be an equilateral triangle with orthocenter at the origin and the side BC on the line \(x + 2\sqrt{2}y = 4\). If the co-ordinates of the vertex A are ( \(\alpha, \beta\) ), then the greatest integer less than or equal to \(\left|\alpha + \sqrt{2}\beta\right|\) is"),
  opts("2", "3", "5", "4"),
  ["D"],
  p(img(6, 3, (185, 1158, 418, 1332), "equilateral triangle ABC with A(α, β) at the top, altitude AD to BC, orthocentre O(0,0) dividing AD in the ratio 2 : 1"),
    r"\(\because m_{BC} \cdot m_{AD} = -1\)",
    r"\(\Rightarrow \left(-\frac{1}{2\sqrt{2}}\right)\left(\frac{\beta}{\alpha}\right) = -1\)",
    r"\(\Rightarrow \beta = 2\sqrt{2}\alpha\) ....(1)",
    r"\(\because OD = \left|\frac{-4}{\sqrt{1 + 8}}\right| = \frac{4}{3} \Rightarrow AO = \frac{8}{3}\)",
    r"So \(AD = \frac{8}{3} + \frac{4}{3} = 4\)",
    r"\(\Rightarrow \frac{\left|\alpha + 2\sqrt{2}\beta - 4\right|}{3} = 4 \Rightarrow \alpha = \frac{16}{9}\) or \(-\frac{8}{9}\)",
    r"{\(\because A(\alpha, \beta)\) &amp; (0,0) lies on same side of given line}",
    r"\(\therefore (\alpha, \beta) = \left(\frac{16}{9}, \frac{32\sqrt{2}}{9}\right)\); (Rejected )",
    r"so \((\alpha, \beta) = \left(-\frac{8}{9}, \frac{-16\sqrt{2}}{9}\right)\)",
    r"\(= \left[\left|\alpha + \sqrt{2}\beta\right|\right] = \left[\left|\frac{-8 - 32}{9}\right|\right] = 4\)"))

at(4)

q(7, "Permutations and Combinations",
  p(r"Let \(S = \{1, 2, 3, 4, 5, 6, 7, 8, 9\}\). Let x be the number of 9-digit numbers formed using the digits of the set S such that only one digit is repeated and it is repeated exactly twice. Let y be the number of 9-digit numbers formed using the digits of the set S such that only two digits are repeated and each of these is repeated exactly twice. Then,"),
  opts("29x = 5y", "45x = 7y", "21x = 4y", "56x = 9y"),
  ["C"],
  p(r"\(S = \{1, 2, 3, \ldots, 9\}\)",
    r"\(x = {}^{9}C_1 \cdot {}^{8}C_7 \times \frac{9!}{2} = \frac{9 \times 8 \times 9!}{2}\)",
    r"\(y = {}^{9}C_2 \cdot {}^{7}C_5 \times \frac{9!}{2! \times 2!} = \frac{9 \times 8}{2} \times \frac{7 \times 6}{2} \times \frac{9!}{2! \times 2!}\)",
    r"\(\Rightarrow \frac{x}{y} = \frac{4}{21}\)",
    r"\(21x = 4y\)"))

q(8, "Complex Numbers and Quadratic Equations",
  p(r"Let \(S = \{x^3 + ax^2 + bx + c : a, b, c \in \mathbb{N} \text{ and } a, b, c \leq 20\}\) be a set of polynomials. Then the number of polynomials in S , which are divisible by \(x^2 + 2\), is"),
  opts("20", "6", "120", "10"),
  ["D"],
  p(r"\(x^3 + ax^2 + bx + c = \left(x^2 + 2\right)\left(x + \frac{c}{2}\right)\)",
    r"\(x^2 : a = \frac{c}{2}\)",
    r"\(x : b = 2\)",
    r"\(b = 2, a = \frac{c}{2}\), \(c \in \{2, 4, \ldots, 20\}\)",
    "Number of polynomials in ' S ' will be 10 ."))

at(5)

q(9, "Probability",
  p(r"A bag contains 10 balls out of which k are red and \((10 - k)\) are black, where \(0 \leq k \leq 10\). If three balls are drawn at random without replacement and all of them are found to be black, then the probability that the bag contains 1 red and 9 black balls is :"),
  opts(r"\(\frac{7}{11}\)", r"\(\frac{7}{55}\)", r"\(\frac{7}{110}\)", r"\(\frac{14}{55}\)"),
  ["D"],
  p(r"Probability \(= \frac{{}^{1}C_0 \cdot {}^{9}C_3}{\sum_{k=0}^{10}{}^{k}C_0 \cdot {}^{10-k}C_3}\)",
    r"\(\Rightarrow \frac{\frac{1}{11} \times \frac{{}^{9}C_3}{{}^{10}C_3}}{\frac{1}{11} \times \frac{{}^{10}C_3}{{}^{10}C_3} + \frac{1}{11} \times \frac{{}^{9}C_3}{{}^{10}C_3} + \ldots + \frac{1}{11} \times \frac{{}^{3}C_3}{{}^{10}C_3}}\)",
    r"\(= \frac{{}^{9}C_3}{\sum_{k=0}^{10}{}^{10-k}C_3} = \frac{{}^{9}C_3}{{}^{10}C_3 + \ldots + {}^{4}C_3 + {}^{4}C_4}\)",
    r"\(= \frac{{}^{9}C_3}{{}^{11}C_4} = \frac{14}{55} \quad \because \left({}^{3}C_3 = {}^{4}C_4\right)\)"))

q(10, "Complex Numbers and Quadratic Equations",
  p(r"If \(\alpha, \beta\), where \(\alpha \lt \beta\), are the roots of the equation \(\lambda x^2 - (\lambda + 3)x + 3 = 0\) such that \(\frac{1}{\alpha} - \frac{1}{\beta} = \frac{1}{3}\), then the sum of all possible values of \(\lambda\) is :"),
  opts("6", "2", "4", "8"),
  ["A"],
  p(r"\(\frac{\beta - \alpha}{\alpha\beta} = \frac{1}{3}\), \(\alpha + \beta = \frac{\lambda + 3}{\lambda}\), \(\alpha\beta = \frac{3}{\lambda}\)",
    r"\(\beta - \alpha = \frac{\alpha\beta}{3} = \frac{1}{\lambda}\)",
    "on squaring",
    r"\(\alpha^2 + \beta^2 - 2\alpha\beta = \frac{1}{\lambda^2}\) ....(1)",
    r"\(\alpha^2 + \beta^2 + 2\alpha\beta = \frac{(\lambda + 3)^2}{\lambda^2}\) ....(2)",
    "(2) − (1)",
    r"\(4\alpha\beta = \frac{(\lambda + 3)^2 - 1}{\lambda^2}\)",
    r"\(\frac{12}{\lambda} = \frac{\lambda^2 + 6\lambda + 8}{\lambda^2}\)",
    r"\(\Rightarrow \lambda^2 - 6\lambda + 8 = 0 \quad \because (\lambda \neq 0)\)",
    r"\(\Rightarrow \lambda = 4, 2\)",
    r"Sum of possible values of \(\lambda\) is = 6"))

at(6)

q(11, "Integrals",
  p(r"If \(\int\left(\frac{1 - 5\cos^2 x}{\sin^5 x\cos^2 x}\right)dx = f(x) + C\) where C is the constant of integration, then \(f\left(\frac{\pi}{6}\right) - f\left(\frac{\pi}{4}\right)\) is equal to"),
  opts(r"\(\frac{1}{\sqrt{3}}\left(26 + \sqrt{3}\right)\)", r"\(\frac{4}{\sqrt{3}}\left(8 - \sqrt{6}\right)\)",
       r"\(\frac{1}{\sqrt{3}}\left(26 - \sqrt{3}\right)\)", r"\(\frac{2}{\sqrt{3}}\left(4 + \sqrt{6}\right)\)"),
  ["B"],
  p(r"\(\int\frac{dx}{\sin^5 x\cos^2 x} - 5\int\frac{dx}{\sin^5 x}\)",
    r"\(\int\frac{\sec^2 x\,dx}{\sin^5 x} - 5\int\frac{dx}{\sin^5 x}\)",
    "By IBP",
    r"\(= \frac{\tan x}{\sin^5 x} - \int -\frac{5}{\sin^6 x} \cdot \cos x \cdot \tan x\,dx - 5\int\frac{dx}{\sin^5 x}\)",
    r"\(= \frac{\tan x}{\sin^5 x} + c\)",
    r"\(f(x) = \frac{\tan x}{\sin^5 x}\)",
    r"\(f\left(\frac{\pi}{6}\right) - f\left(\frac{\pi}{4}\right) = \frac{2^5}{\sqrt{3}} - (\sqrt{2})^5 = \frac{32}{\sqrt{3}} - 4\sqrt{2}\)",
    r"\(= \frac{4}{\sqrt{3}}\left(8 - \sqrt{6}\right)\)"))

q(12, "Integrals",
  p(r"Let f be a polynomial function such that \(f\left(x^2 + 1\right) = x^4 + 5x^2 + 2\), for all \(x \in \mathbb{R}\). Then \(\int_0^3 f(x)\,dx\) is equal to"),
  opts(r"\(\frac{41}{3}\)", r"\(\frac{33}{2}\)", r"\(\frac{27}{2}\)", r"\(\frac{5}{3}\)"),
  ["B"],
  p(r"\(\because f\left(x^2 + 1\right) = x^4 + 5x^2 + 2\)",
    r"{put \(x^2 + 1 = t\) }",
    r"\(\Rightarrow f(t) = (t - 1)^2 + 5(t - 1) + 2\)",
    r"\(\Rightarrow f(t) = t^2 + 3t - 2\)",
    r"Now, \(\int_0^3 f(x)dx = \int_0^3 f(t)dt = \int_0^3\left(t^2 + 3t - 2\right)dt\)",
    r"\(\left[\frac{t^3}{3} + \frac{3t^2}{2} - 2t\right]_0^3\)",
    r"\(\left[\frac{27}{3} + \frac{27}{2} - 6\right]\)",
    r"\(= \frac{33}{2}\)"))

at(7)

q(13, "Application of Integrals",
  p(r"The area of the region \(R = \left\{(x, y) : xy \leq 8, 1 \leq y \leq x^2, x \geq 0\right\}\) is"),
  opts(r"\(\frac{1}{3}\left(49\log_e(2) - 15\right)\)", r"\(\frac{2}{3}\left(20\log_e(2) + 9\right)\)",
       r"\(\frac{2}{3}\left(24\log_e(2) - 7\right)\)", r"\(\frac{1}{3}\left(40\log_e(2) + 27\right)\)"),
  ["C"],
  p(img(13, 7, (185, 578, 478, 788), "y = x² and xy = 8 meeting at (2,4); the region above y = 1 between them is shaded, x from 1 to 8"),
    r"\(A = \int_1^2\left(x^2 - 1\right)dx + \int_2^8\left(\frac{8}{x} - 1\right)dx\)",
    r"\(A = 8\log_e 4 - \frac{14}{3} = 16\log_e 2 - \frac{14}{3}\)",
    r"\(= \frac{2}{3}\left(24\log_e 2 - 7\right)\)"))

q(14, "Limits and Derivatives",
  p(r"The value of \(\lim_{x \to 0}\frac{\log_e\left(\sec(ex) \cdot \sec\left(e^2x\right) \cdot \ldots \cdot \sec\left(e^{10}x\right)\right)}{e^2 - e^{2\cos x}}\) is equal to"),
  opts(r"\(\frac{\left(e^{10} - 1\right)}{2e^2\left(e^2 - 1\right)}\)", r"\(\frac{\left(e^{20} - 1\right)}{2e^2\left(e^2 - 1\right)}\)",
       r"\(\frac{\left(e^{20} - 1\right)}{2\left(e^2 - 1\right)}\)", r"\(\frac{\left(e^{10} - 1\right)}{2\left(e^2 - 1\right)}\)"),
  ["C"],
  p(r"\(\Rightarrow \lim_{x \to 0}\frac{\ln(\sec(ex)) + \ln\left(\sec\left(e^2x\right)\right) + \ldots \ln\left(\sec\left(e^{10}x\right)\right)}{e^{2\cos x}\left(\frac{e^{2 - 2\cos x} - 1}{2 - 2\cos x}\right) \times \frac{2 - 2\cos x}{x^2} \times x^2}\)",
    r"\(\Rightarrow \lim_{x \to 0}\frac{\ln(\sec(ex)) + \ln\left(\sec\left(e^2x\right)\right) + \ldots \ln\left(\sec\left(e^{10}x\right)\right)}{e^2x^2}\)",
    "Using L'H rule",
    r"\(\Rightarrow \lim_{x \to 0}\frac{e\tan ex + e^2\tan\left(e^2x\right) + \ldots + e^{10}\tan\left(e^{10}x\right)}{2e^2x}\)",
    r"\(\Rightarrow \frac{1}{2e^2}\left[e^2 + e^4 + e^6 + \ldots + e^{20}\right]\)",
    r"\(\Rightarrow \frac{1}{2}\frac{e^2\left(\left(e^2\right)^{10} - 1\right)}{e^2\left(e^2 - 1\right)}\)",
    r"\(\Rightarrow \frac{1}{2}\frac{\left(e^{20} - 1\right)}{\left(e^2 - 1\right)}\)"))

at(8)

q(15, "Statistics",
  p("The mean and variance of 10 observations are 9 and 34.2, respectively. If 8 of these observations are 2, 3, 5, 10, 11, 13, 15, 21 , then the mean deviation about the median of all the 10 observations is"),
  opts("5", "4", "6", "7"),
  ["A"],
  p(r"\(\frac{2 + 3 + 5 + 10 + 11 + 13 + 15 + 21 + a + b}{10} = 9\)",
    r"\(\frac{80 + a + b}{10} = 9 \Rightarrow a + b = 10\) ....(1)",
    r"\(\frac{\sum x_i^2}{10} - \left(\frac{\sum x_i}{10}\right)^2 = 34.2\)",
    r"\(\frac{2^2 + 3^2 + 5^2 + 10^2 + 11^2 + 13^2 + 15^2 + 21^2 + a^2 + b^2}{10} - (9)^2 = 34.2\)",
    r"\(1094 + a^2 + b^2 - 810 = 342\)",
    r"\(a^2 + b^2 = 58\) ....(2)",
    "a = 7, b = 3",
    "or a = 3, b = 7",
    r"Number \(\rightarrow\) 2, 3, 3, 5, 7, 10, 11, 13, 15, 21",
    r"Median \(= \frac{7 + 10}{2} = 8.5\)",
    r"M.D. \(= \frac{6.5 + 5.5 + 5.5 + 3.5 + 1.5 + 1.5 + 2.5 + 4.5 + 6.5 + 12.5}{10}\)",
    r"\(= \frac{50}{10}\)",
    "= 5"))

at(9)

q(16, "Matrices",
  p(r"Let A, B and C be three \(2 \times 2\) matrices with real entries such that \(B = (I + A)^{-1}\) and \(A + C = I\). If \(BC = \begin{bmatrix} 1 & -5 \\ -1 & 2 \end{bmatrix}\) and \(CB\begin{bmatrix} x_1 \\ x_2 \end{bmatrix} = \begin{bmatrix} 12 \\ -6 \end{bmatrix}\), then \(x_1 + x_2\) is"),
  opts("2", "0", "−2", "4"),
  ["B"],
  p(r"\(B = (I + A)^{-1}, A + C = I\)",
    r"\(\Rightarrow B(I + A) = (I + A)B = I\)",
    r"\(\Rightarrow B + BA = B + AB\)",
    r"\(\Rightarrow B + B(I - C) = B + (I - C)B\)",
    r"\(\Rightarrow 2B - BC = 2B - CB\)",
    r"\(\Rightarrow BC = CB\)",
    r"\(\therefore CB\begin{bmatrix} x_1 \\ x_2 \end{bmatrix} = \begin{bmatrix} 1 & -5 \\ -1 & 2 \end{bmatrix}\begin{bmatrix} x_1 \\ x_2 \end{bmatrix} = \begin{bmatrix} 12 \\ -6 \end{bmatrix}\)",
    r"\(\Rightarrow \begin{bmatrix} x_1 \\ x_2 \end{bmatrix} = \begin{bmatrix} 1 & -5 \\ -1 & 2 \end{bmatrix}^{-1}\begin{bmatrix} 12 \\ -6 \end{bmatrix} = -\frac{1}{3}\begin{bmatrix} 2 & 5 \\ 1 & 1 \end{bmatrix}\begin{bmatrix} 12 \\ -6 \end{bmatrix}\)",
    r"\(\Rightarrow \begin{bmatrix} x_1 \\ x_2 \end{bmatrix} = \begin{bmatrix} 2 \\ -2 \end{bmatrix} \therefore x_1 + x_2 = 0\)"))

q(17, "Sequences and Series",
  p(r"The common difference of the A.P.: \(a_1, a_2, \ldots, a_m\) is 13 more than the common difference of the A.P.: \(b_1, b_2, \ldots, b_n\). If \(b_{31} = -277\), \(b_{43} = -385\) and \(a_{78} = 327\), then \(a_1\) is equal to"),
  opts("21", "24", "19", "16"),
  ["C"],
  p(r"Let common difference of A.P.'s are \(d_1\) &amp; \(d_2\)",
    r"\(\therefore d_1 = 13 + d_2\)",
    r"\(b_1 + 30d_2 = -277\) ....(1)",
    r"\(b_1 + 42d_2 = -385\) ....(2)",
    "By (2) − (1)",
    r"\(12d_2 = -108\)",
    r"\(d_2 = -9\)",
    r"\(\therefore d_1 = 4\)",
    r"Now \(a_{78} = 327\)",
    r"\(\Rightarrow a_1 + 77d_1 = 327\)",
    r"\(\Rightarrow a_1 + 308 = 327\)",
    r"\(a_1 = 19\)"))

q(18, "Three Dimensional Geometry",
  p(r"If the distances of the point (1, 2, a) from the line \(\frac{x - 1}{1} = \frac{y}{2} = \frac{z - 1}{1}\) along the lines \(L_1 : \frac{x - 1}{3} = \frac{y - 2}{4} = \frac{z - a}{b}\) and \(L_2 : \frac{x - 1}{1} = \frac{y - 2}{4} = \frac{z - a}{c}\) are equal, then \(a + b + c\) is equal to"),
  opts("7", "5", "6", "4"),
  ["A"],
  p(img(18, 10, (185, 138, 458, 328), "P(1,2,a) joined along L1 to A and along L2 to B on the line L, with PA = PB and D the foot of the perpendicular from P"),
    r"\(L : \frac{x - 1}{1} = \frac{y}{2} = \frac{z - 1}{1}\)",
    r"\(L_1 : \frac{x - 1}{3} = \frac{y - 2}{4} = \frac{z - a}{b} = \lambda\)",
    r"\(L_2 : \frac{x - 1}{1} = \frac{y - 2}{4} = \frac{z - a}{c} = \mu\)",
    r"Let \(A(3\lambda + 1, 4\lambda + 2, b\lambda + a)\)",
    "It lies on L",
    r"\(\therefore \frac{3\lambda}{1} = \frac{4\lambda + 2}{2} = \frac{b\lambda + a - 1}{1}\)",
    r"\(\Rightarrow \lambda = 1\) and \(a + b - 1 = 3\)",
    r"\(\Rightarrow A(4, 6, 4), a + b = 4\) ....(1)",
    r"Let \(B(\mu + 1, 4\mu + 2, c\mu + a)\)",
    "It also lies on L",
    r"\(\frac{\mu}{1} = \frac{4\mu + 2}{2} = \frac{c\mu + a - 1}{1}\)",
    r"\(\Rightarrow 2\mu = 4\mu + 2\)",
    r"\(\Rightarrow \mu = -1\)",
    r"\(a - c - 1 = -1\)",
    r"\(\Rightarrow a = c\) ...(2) &amp; \(B(0, -2, 0)\)",
    r"also \(PA = PB, P(1, 2, a), A(4, 6, 4)\)",
    r"\(\Rightarrow 9 + 16 + (a - 4)^2 = 1 + 16 + a^2\)",
    r"\(\Rightarrow 16 + 8 = 8a\)",
    r"\(a = 3 \quad \therefore c = 3, b = 1\)",
    r"\(\therefore a + b + c = 7\)"))

at(10)

q(19, "Vector Algebra",
  p(r"For three unit vectors \(\vec{a}, \vec{b}, \vec{c}\) satisfying \(\left|\vec{a} - \vec{b}\right|^2 + \left|\vec{b} - \vec{c}\right|^2 + \left|\vec{c} - \vec{a}\right|^2 = 9\) and \(\left|2\vec{a} + k\vec{b} + k\vec{c}\right| = 3\), the positive value of k is :"),
  opts("3", "6", "4", "5"),
  ["D"],
  p(r"\(\left|\vec{a} - \vec{b}\right|^2 + \left|\vec{b} - \vec{c}\right|^2 + \left|\vec{c} - \vec{a}\right|^2 = 9\)",
    r"\(\Rightarrow \vec{a} \cdot \vec{b} + \vec{b} \cdot \vec{c} + \vec{c} \cdot \vec{a} = -\frac{3}{2}\)",
    r"\(\Rightarrow \vec{a} + \vec{b} + \vec{c} = 0 \Rightarrow \vec{b} + \vec{c} = -\vec{a}\)",
    r"\(\because \left|\vec{a} + \vec{b} + \vec{c}\right|^2 = \left|\vec{a}\right|^2 + \left|\vec{b}\right|^2 + \left|\vec{c}\right|^2 + 2\left(\vec{a} \cdot \vec{b} + \vec{b} \cdot \vec{c} + \vec{c} \cdot \vec{a}\right)\)",
    r"\(\Rightarrow \left|\vec{a} + \vec{b} + \vec{c}\right|^2 = 3 + 2(-3/2) = 0\)",
    r"\(\Rightarrow \left|\vec{a} + \vec{b} + \vec{c}\right| = 0\)",
    r"\(\left|2\vec{a} + k\left(\vec{b} + \vec{c}\right)\right| = 3\)",
    r"\(\left|\vec{a}(2 - k)\right| = 3\)",
    r"K = 5 or −1",
    "Positive value of k is 5"))

at(11)

q(20, "Differential Equations",
  p(r"Let \(y = y(x)\) be the solution of the differential equation \(x\frac{dy}{dx} - \sin 2y = x^3\left(2 - x^3\right)\cos^2 y, x \neq 0\). If \(y(2) = 0\), then \(\tan(y(1))\) is equal to"),
  opts(r"\(\frac{3}{4}\)", r"\(\frac{7}{4}\)", r"\(-\frac{7}{4}\)", r"\(-\frac{3}{4}\)"),
  ["B"],
  p(r"\(x\frac{dy}{dx} - \sin 2y = x^3\left(2 - x^3\right)\cos^2 y\)",
    r"\(\sec^2 y\frac{dy}{dx} - 2\tan y \cdot \frac{1}{x} = x^2\left(2 - x^3\right)\)",
    r"\(\tan y = t \Rightarrow \sec^2 y\frac{dy}{dx} = \frac{dt}{dx}\)",
    r"\(\frac{dt}{dx} - \frac{2t}{x} = x^2\left(2 - x^3\right)\) (LDE)",
    r"I.F. \(= e^{\int -\frac{2}{x}dx} = e^{-2\ln x} = \frac{1}{x^2}\)",
    r"\(\therefore \frac{t}{x^2} = \int\frac{1}{x^2}x^2\left(2 - x^3\right)dx + C\)",
    r"\(\frac{\tan y}{x^2} = 2x - \frac{x^4}{4} + C\)",
    r"\(y(2) = 0 \Rightarrow 0 = 4 - 4 + C \Rightarrow C = 0\)",
    r"\(\tan y = 2x^3 - \frac{1}{4}x^6\)",
    r"\(x = 1 \Rightarrow \tan y = 2 - \frac{1}{4} = \frac{7}{4} \Rightarrow (2)\)"))

at(12)

q(21, "Sequences and Series",
  p(r"In a G.P., if the product of the first three terms is 27 and the set of all possible values for the sum of its first three terms is <b>R</b> − (a, b), then \(a^2 + b^2\) is equal to ____ ."),
  [],
  {"value": 90, "tolerance": 0},
  p(r"Let first three terms of G.P. are \(\frac{A}{r}\), A, Ar",
    r"\(\frac{A}{r} \cdot A \cdot Ar = 27\)",
    "A = 3",
    r"\(3\left(\frac{1}{r} + 1 + r\right) = 3 + 3\left(r + \frac{1}{r}\right)\)",
    r"We know, \(r + \frac{1}{r} \geq 2\) or \(r + \frac{1}{r} \leq -2\)",
    r"\(S \in R - (-3, 9)\)",
    r"\(a^2 + b^2 = 9 + 81 = 90\)"))

q(22, "Conic Sections",
  p(r"For some \(\theta \in \left(0, \frac{\pi}{2}\right)\), let the eccentricity and the length of the latus rectum of the hyperbola \(x^2 - y^2\sec^2\theta = 8\) be \(e_1\) and \(\ell_1\), respectively, and let the eccentricity and the length of the latus rectum of the ellipse \(x^2\sec^2\theta + y^2 = 6\) be \(e_2\) and \(\ell_2\), respectively. If \(e_1^2 = e_2^2\left(\sec^2\theta + 1\right)\), then \(\left(\frac{\ell_1\ell_2}{e_1e_2}\right)\tan^2\theta\) is equal to ____ ."),
  [],
  {"value": 8, "tolerance": 0},
  p(r"\(\frac{x^2}{8} - \frac{y^2}{8\cos^2\theta} = 1, e_1 = \sqrt{1 + \frac{8\cos^2\theta}{8}}\)",
    r"\(\ell_1 = \frac{2b^2}{a} = \frac{2.(8\cos^2\theta)}{2\sqrt{2}}\)",
    r"\(\frac{x^2}{6\cos^2\theta} + \frac{y^2}{6} = 1; e_2 = \sqrt{1 - \frac{6\cos^2\theta}{6}} = \sin\theta\)",
    r"\(\ell_2 = \frac{2a^2}{b} = \frac{2.6\cos^2\theta}{\sqrt{6}}\)",
    r"\(e_1^2 = e_2^2\left(1 + \sec^2\theta\right)\)",
    r"\(1 + \cos^2\theta = \sin^2\theta\left(1 + \frac{1}{\cos^2\theta}\right)\)",
    r"\(1 + \cos^2\theta = \sin^2\theta + \tan^2\theta\)",
    r"Solving we get \(\theta = \frac{\pi}{4}\)",
    r"\(\ell_1 = 2\sqrt{2} \quad e_1 = \sqrt{\frac{3}{2}}\)",
    r"\(\ell_2 = \sqrt{6} \quad e_2 = \frac{1}{\sqrt{2}}\)",
    r"\(\left(\frac{\ell_1\ell_2}{e_1e_2}\right)\tan^2\theta = 8\) (By putting values)"))

at(13)

q(23, "Inverse Trigonometric Functions",
  p(r"If \(k = \tan\left(\frac{\pi}{4} + \frac{1}{2}\cos^{-1}\left(\frac{2}{3}\right)\right) + \tan\left(\frac{1}{2}\sin^{-1}\left(\frac{2}{3}\right)\right)\) then the number of solutions of the equation \(\sin^{-1}(kx - 1) = \sin^{-1}x - \cos^{-1}x\) is ____ ."),
  [],
  {"value": 1, "tolerance": 0},
  p(r"Let \(\theta = \frac{1}{2}\sin^{-1}\frac{2}{3}\), then \(\frac{1}{2}\cos^{-1}\frac{2}{3} = \left(\frac{\pi}{4} - \theta\right)\)",
    r"\(k = \tan\theta + \cot\theta = \frac{1}{\sin\theta\cos\theta} = \frac{2}{\sin 2\theta}\)",
    r"\(k = \frac{2}{\frac{2}{3}} = 3\)",
    r"\(\sin^{-1}(3x - 1) = \sin^{-1}x - \cos^{-1}x\)",
    r"\(\sin^{-1}(3x - 1) = \frac{\pi}{2} - 2\cos^{-1}x\)",
    r"\(3x - 1 = \sin\left(\frac{\pi}{2} - 2\cos^{-1}x\right)\)",
    r"\(3x - 1 = 2x^2 - 1 \Rightarrow x = 0, \frac{3}{2}\) (rejected)",
    "No. of solution = 1"))

q(24, "Integrals",
  p(r"The value of \(\sum_{r=1}^{20}\left(\left|\sqrt{\pi\left(\int_0^r x\left|\sin\pi x\right|dx\right)}\right|\right)\) is ____ ."),
  [],
  {"value": 210, "tolerance": 0},
  p(r"Let \(I_r = \int_0^r x\left|\sin\pi x\right|dx\) ....(1)",
    "Apply King Property",
    r"\(= \int_0^r (r - x)\left|\sin\pi(r - x)\right|dx\)",
    r"\(\Rightarrow \int_0^r (r - x)\left|\pm\sin\pi x\right|dx\)",
    r"\(\Rightarrow \int_0^r (r - x)\left|\sin\pi x\right|dx\) .....(2)",
    "By (1) + (2)",
    r"\(2I_r = \int_0^r r\left|\sin\pi x\right|dx \Rightarrow I_r = \frac{r}{2}\int_0^r\left|\sin\pi x\right|dx\)",
    r"\(I_1 = \frac{1}{2}\int_0^1\left|\sin\pi x\right|dx = \frac{1}{2\pi}\int_0^\pi\left|\sin t\right|dt = \frac{1}{2\pi}(2)\)",
    r"\(I_2 = \frac{2}{2}\int_0^2\left|\sin\pi x\right|dx = \frac{2}{2\pi}\int_0^{2\pi}\left|\sin t\right|dt = \frac{2}{2\pi}(4)\)",
    r"\(S = \sqrt{\pi \cdot \frac{1}{2\pi} \cdot 2} + \sqrt{\pi \cdot \frac{2}{2\pi} \cdot 4} + \sqrt{\pi \cdot \frac{3}{2\pi} \cdot 6} + \ldots + \sqrt{\pi \cdot \frac{20}{2\pi}(2 \cdot 20)}\)",
    r"\(= 1 + 2 + 3 + \ldots + 20 = \frac{20 \times 21}{2} = 210\)"))

at(14)

q(25, "Vector Algebra",
  p(r"Let PQR be a triangle such that \(\overrightarrow{PQ} = -2\hat{i} - \hat{j} + 2\hat{k}\) and \(\overrightarrow{PR} = a\hat{i} + b\hat{j} - 4\hat{k}\), a, b \(\in\) Z . Let S be the point on QR, which is equidistant from the lines PQ and PR. If \(\left|\overrightarrow{PR}\right| = 9\) and \(\overrightarrow{PS} = \hat{i} - 7\hat{j} + 2\hat{k}\), then the value of \(3a - 4b\) is ____ ."),
  [],
  {"value": 37, "tolerance": 0},
  p(r"\(\overrightarrow{PQ} = -2\hat{i} - \hat{j} + 2\hat{k}\)",
    r"\(\overrightarrow{PR} = a\hat{i} + b\hat{j} - 4\hat{k}, a, b \in Z\)",
    r"\(\overrightarrow{PS} = \hat{i} - 7\hat{j} + 2\hat{k}\)",
    img(25, 14, (185, 348, 448, 578), "triangle PQR with PQ = 3, PR = 9 and PS = 3√6 bisecting the angle at P into two angles θ; S on QR is equidistant from PQ and PR"),
    r"\(\left|\overrightarrow{PR}\right| = 9\)",
    r"\(a^2 + b^2 + 16 = 81\)",
    r"\(a^2 + b^2 = 65\) ....(1)",
    r"\(\cos\theta = \frac{\overrightarrow{PQ} \cdot \overrightarrow{PS}}{\left|\overrightarrow{PQ}\right|\left|\overrightarrow{PS}\right|}\)",
    r"\(= \frac{-2 + 7 + 4}{3.3\sqrt{6}} = \frac{9}{3.3\sqrt{6}} = \frac{1}{\sqrt{6}}\)",
    r"\(\frac{1}{\sqrt{6}} = \frac{\overrightarrow{PS} \cdot \overrightarrow{PR}}{\left|\overrightarrow{PS}\right|\left|\overrightarrow{PR}\right|} = \frac{a - 7b - 8}{3\sqrt{6} \cdot 9}\)",
    r"\(a - 7b = 35\) ....(2)",
    "From (1) &amp; (2)",
    r"\(\Rightarrow a = 7, b = -4\)",
    r"\(\therefore 3a - 4b = 21 + 16 = 37\)",
    r"But here PS is internal Angle bisector of \(\angle QPR\) hence",
    r"\(PS = \frac{2PQ.PR}{PQ + PR}\cos\theta\)",
    r"\(\Rightarrow 3\sqrt{6} = \frac{2 \times 3 \times 9}{3 + 9}\cos\theta\)",
    r"\(\Rightarrow \cos\theta = \frac{2\sqrt{6}}{3} = \frac{2\sqrt{2}}{\sqrt{3}} > 1\) (Not possible)",
    "Hence No such triangle is possible",
    "Another way to check",
    r"For evaluated value of a &amp; b [a = 7, b = −4]",
    r"\(\overrightarrow{PR} = 7\hat{i} - 4\hat{j} - 4\hat{k}\)",
    r"\(\overrightarrow{PQ} = -2\hat{i} - \hat{j} + 2\hat{k}\)",
    r"\(\overrightarrow{PS} = \hat{i} - 7\hat{j} + 2\hat{k}\)",
    r"\(\therefore \overrightarrow{QS} = \overrightarrow{PS} - \overrightarrow{PQ}\)",
    r"\(= 3\hat{i} - 6\hat{j}\)",
    r"\(\overrightarrow{SR} = \overrightarrow{PR} - \overrightarrow{PS}\)",
    r"\(= 6\hat{i} + 3\hat{j} - 6\hat{k}\)",
    r"\(\therefore \overrightarrow{QS}\) is not parallel to \(\overrightarrow{SR}\)",
    r"\(\therefore\) Q, S, R are not colinear."),
  status="DROPPED",
  note="Dropped by JEE: no such triangle exists (the angle bisector length would need cos θ > 1, and with a = 7, b = −4 the points Q, S, R are not collinear). The answer 37 recorded here is the working's value from the given data, not a valid key.")

paper.save()
