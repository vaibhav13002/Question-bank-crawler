"""5 Sep 2020 Shift 2, Maths (Q1-Q25), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2020-09-05-s2-mat")
q, img, at = paper.q, paper.img, paper.at

at(3)

q(1, "Complex Numbers and Quadratic Equations",
  p(r"If \(\alpha\) and \(\beta\) are the roots of the equation \(7x^2 - 3x - 2 = 0\), then the value of \(\frac{\alpha}{1 - \alpha^2} + \frac{\beta}{1 - \beta^2}\) is equal to :"),
  opts(r"\(\frac{1}{24}\)", r"\(\frac{27}{32}\)", r"\(\frac{27}{16}\)", r"\(\frac{3}{8}\)"),
  ["C"],
  p(r"\(\alpha + \beta = \frac{3}{7},\ \alpha\beta = -\frac{2}{7}\)",
    r"\(\frac{\alpha}{1 - \alpha^2} + \frac{\beta}{1 - \beta^2} = \frac{(\alpha + \beta) - \alpha\beta(\alpha + \beta)}{(1 - \alpha^2)(1 - \beta^2)} = \frac{(\alpha + \beta) - \alpha\beta(\alpha + \beta)}{1 + (\alpha\beta)^2 - (\alpha^2 + \beta^2)}\)",
    r"\(\Rightarrow \frac{(\alpha + \beta) - \alpha\beta(\alpha + \beta)}{1 + (\alpha\beta)^2 - (\alpha + \beta)^2 + 2\alpha\beta} = \frac{\frac{3}{7} + \frac{2}{7}\left(\frac{3}{7}\right)}{1 + \left(\frac{2}{7}\right)^2 - \left(\frac{3}{7}\right)^2 - 2\left(\frac{2}{7}\right)} = \frac{27}{16}\)"))

q(2, "Sets",
  p("The statement",
    r"\((p \to (q \to p)) \to (p \to (p \vee q))\) is :"),
  opts(r"equivalent to \((p \vee q) \wedge (\sim p)\)", "a contradiction", "a tautology", r"equivalent to \((p \wedge q) \vee (\sim q)\)"),
  ["C"],
  p(r"<table><tr><th>p</th><th>q</th><th>\(q \to p\)</th><th>\(p \vee q\)</th><th>\(r : p \to (q \to p)\)</th><th>\(s : p \to (p \vee q)\)</th><th>\(r \to s\)</th></tr>"
    r"<tr><td>T</td><td>T</td><td>T</td><td>T</td><td>T</td><td>T</td><td>T</td></tr>"
    r"<tr><td>T</td><td>F</td><td>T</td><td>T</td><td>T</td><td>T</td><td>T</td></tr>"
    r"<tr><td>F</td><td>T</td><td>F</td><td>T</td><td>T</td><td>T</td><td>T</td></tr>"
    r"<tr><td>F</td><td>F</td><td>T</td><td>F</td><td>T</td><td>T</td><td>T</td></tr></table>"))

q(3, "Conic Sections",
  p(r"If the line \(y = mx + c\) is a common tangent to the hyperbola \(\frac{x^2}{100} - \frac{y^2}{64} = 1\) and the circle \(x^2 + y^2 = 36\), then which one of the following is true ?"),
  opts(r"\(4c^2 = 369\)", r"\(5m = 4\)", r"\(c^2 = 369\)", r"\(8m + 5 = 0\)"),
  ["A"],
  p(r"\(c^2 = 36(1 + m^2)\) ...(1)",
    r"\(c^2 = 100m^2 - 64\) ...(2)",
    r"\(100m^2 - 64 = 36 + 36m^2\)",
    r"\(64m^2 = 100\)",
    r"\(m^2 = \frac{100}{64}\)",
    r"\(\Rightarrow c^2 = 36\left(1 + \frac{100}{64}\right) = \frac{369}{4}\)"))

at(4)

q(4, "Conic Sections",
  p(r"If the length of the chord of the circle \(x^2 + y^2 = r^2\ (r \gt 0)\) along the line \(y - 2x = 3\) is r, then \(r^2\) is equal to :"),
  opts(r"\(\frac{9}{5}\)", "12", r"\(\frac{12}{5}\)", r"\(\frac{24}{5}\)"),
  ["C"],
  p(r"\(AB = r,\ AD = \frac{r}{2}\)",
    img(4, 4, (205, 462, 480, 612), "A circle with centre C(0,0) and radius r. The line through the circle meets it at A and B, so the chord AB has length r, with D the midpoint of AB. CA and CB are joined, and the angle at B between BC and the chord is 60 degrees."),
    r"\(CD = r\sin 60^\circ = \frac{\sqrt{3}r}{2}\)",
    r"\(\Rightarrow \frac{|0 + 0 - 3|}{\sqrt{1^2 + 2^2}} = \frac{\sqrt{3}r}{2} \Rightarrow r = 2\sqrt{\frac{3}{5}} \Rightarrow r^2 = \frac{12}{5}\)"))

q(5, "Application of Derivatives",
  p(r"If \(x = 1\) is a critical point of the function \(f(x) = (3x^2 + ax - 2 - a)e^x\), then :"),
  opts(r"\(x = 1\) and \(x = -\frac{2}{3}\) are local minima of f.",
       r"\(x = 1\) is a local maxima and \(x = -\frac{2}{3}\) is a local minima of f.",
       r"\(x = 1\) is a local minima and \(x = -\frac{2}{3}\) is a local maxima of f.",
       r"\(x = 1\) and \(x = -\frac{2}{3}\) are local maxima of f."),
  ["C"],
  p(r"\(f(x) = (3x^2 + ax - 2 - a)e^x\)",
    r"\(f'(x) = (3x^2 + ax - 2 - a)e^x + e^x(6x + a) = e^x(3x^2 + (a + 6)x - 2)\)",
    r"\(\because x = 1\) is a critical point \(\therefore f'(1) = 0\)",
    r"\(\therefore 3 + a + 6 - 2 = 0\)",
    r"\(a = -7\)",
    r"\(\therefore f'(x) = e^x(3x^2 - x - 2) = e^x(3x^2 - 3x + 2x - 2) = e^x(3x + 2)(x - 1)\)",
    r"The sign of \(f'(x)\) is \(+\) for \(x \lt -\frac{2}{3}\), \(-\) for \(-\frac{2}{3} \lt x \lt 1\) and \(+\) for \(x \gt 1\).",
    r"\(\therefore\) maxima at \(x = -\frac{2}{3}\), \(\therefore\) minima at \(x = 1\)"))

at(5)

q(6, "Continuity and Differentiability",
  p(r"The derivative of \(\tan^{-1}\left(\frac{\sqrt{1 + x^2} - 1}{x}\right)\) with respect to \(\tan^{-1}\left(\frac{2x\sqrt{1 - x^2}}{1 - 2x^2}\right)\) at \(x = \frac{1}{2}\) is :"),
  opts(r"\(\frac{\sqrt{3}}{10}\)", r"\(\frac{\sqrt{3}}{12}\)", r"\(\frac{2\sqrt{3}}{5}\)", r"\(\frac{2\sqrt{3}}{3}\)"),
  ["A"],
  p(r"Let \(x = \tan\theta\)",
    r"\(y_1 = \tan^{-1}\left(\frac{\sec\theta - 1}{\tan\theta}\right) = \tan^{-1}\left(\tan\frac{\theta}{2}\right) = \frac{\theta}{2} = \frac{1}{2}\tan^{-1}x\)",
    r"\(x = \sin\phi,\ y_2 = \tan^{-1}\left(\frac{2\sin\phi\cos\phi}{\cos 2\phi}\right) = \tan^{-1}(\tan 2\phi) = 2\phi = 2\sin^{-1}x\)",
    r"\(\frac{dy_1}{dy_2} = \frac{dy_1/dx}{dy_2/dx} = \frac{\frac{1}{(1 + x^2)} \cdot \frac{1}{2}}{2 \cdot \frac{1}{\sqrt{1 - x^2}}}\)",
    r"\(= \frac{\sqrt{1 - x^2}}{4(1 + x^2)} = \frac{\sqrt{1 - \frac{1}{4}}}{4\left(1 + \frac{1}{4}\right)} = \frac{\sqrt{3}}{10}\)"))

q(7, "Sequences and Series",
  p(r"If the sum of the second, third and fourth terms of a positive term G.P. is 3 and the sum of its sixth, seventh and eighth terms is 243, then the sum of the first 50 terms of this G.P. is :"),
  opts(r"\(\frac{2}{13}(3^{50} - 1)\)", r"\(\frac{1}{26}(3^{49} - 1)\)", r"\(\frac{1}{13}(3^{50} - 1)\)", r"\(\frac{1}{26}(3^{50} - 1)\)"),
  ["D"],
  p(r"Let \(a, ar, ar^2, \ldots\) G.P.",
    r"\(T_2 + T_3 + T_4 = 3 \Rightarrow ar(1 + r + r^2) = 3\) .....(i)",
    r"\(T_6 + T_7 + T_8 = 243 \Rightarrow ar^5(1 + r + r^2) = 243\) .....(ii)",
    "by (i) and (ii)",
    r"\(r^4 = 81 \Rightarrow r = 3\)",
    r"\(\therefore a = \frac{1}{13}\)",
    r"\(S_{50} = \frac{a(r^{50} - 1)}{r - 1} = \frac{3^{50} - 1}{26}\)"))

at(6)

q(8, "Statistics",
  p(r"If the mean and the standard deviation of the data 3, 5, 7, a, b are 5 and 2 respectively, then a and b are the roots of the equation :"),
  opts(r"\(x^2 - 20x + 18 = 0\)", r"\(2x^2 - 20x + 19 = 0\)", r"\(x^2 - 10x + 19 = 0\)", r"\(x^2 - 10x + 18 = 0\)"),
  ["C"],
  p(r"\(5 + 3 + 7 + a + b = 25 \Rightarrow a + b = 10\)",
    r"S.D. \(= \sqrt{\frac{5^2 + 3^2 + 7^2 + a^2 + b^2}{5} - 5^2} = 2\)",
    r"\(= \frac{a^2 + b^2 + 83}{5} - 25 = 4 \Rightarrow a^2 + b^2 = 62\)",
    r"\(\Rightarrow (a + b)^2 - 2ab = 62 \Rightarrow ab = 19\)",
    r"so equation whose roots are a and b is \(x^2 - 10x + 19 = 0\)"))

q(9, "Integrals",
  p(r"If \(\int \frac{\cos\theta}{5 + 7\sin\theta - 2\cos^2\theta}d\theta = A\log_e|B(\theta)| + C\), where C is a constant of integration, then \(\frac{B(\theta)}{A}\) can be:"),
  opts(r"\(\frac{2\sin\theta + 1}{5(\sin\theta + 3)}\)", r"\(\frac{5(2\sin\theta + 1)}{\sin\theta + 3}\)", r"\(\frac{2\sin\theta + 1}{\sin\theta + 3}\)", r"\(\frac{5(\sin\theta + 3)}{2\sin\theta + 1}\)"),
  ["B"],
  p(r"\(I = \int \frac{\cos\theta}{2\sin^2\theta + 7\sin\theta + 3}d\theta\)",
    r"\(\sin\theta = t \Rightarrow \cos\theta\,d\theta = dt\)",
    r"\(= \frac{1}{2}\int \frac{1}{t^2 + \frac{7}{2}t + \frac{3}{2}}dt = \frac{1}{2}\int \frac{1}{\left(t + \frac{7}{4}\right)^2 - \left(\frac{5}{4}\right)^2}dt = \frac{1}{5}\ln\left|\frac{2t + 1}{t + 3}\right| + c = \frac{1}{5}\ln\left|\frac{2\sin\theta + 1}{\sin\theta + 3}\right| + c\)",
    r"so \(A = \frac{1}{5}\)",
    r"\(B(\theta) = \frac{5(2\sin\theta + 1)}{\sin\theta + 3}\)"))

q(10, "Complex Numbers and Quadratic Equations",
  p(r"The value of \(\left(\frac{-1 + i\sqrt{3}}{1 - i}\right)^{30}\) is :"),
  opts(r"\(6^5\)", r"\(2^{15}i\)", r"\(-2^{15}\)", r"\(-2^{15}i\)"),
  ["D"],
  p(r"\(\left(\frac{-1 + \sqrt{3}i}{1 - i}\right)^{30} = \left(\frac{2\left(\cos\left(\frac{2\pi}{3}\right) + i\sin\left(\frac{2\pi}{3}\right)\right)}{\sqrt{2}\left(\cos\frac{\pi}{4} - i\sin\frac{\pi}{4}\right)}\right)^{30}\)",
    r"\(= \frac{2^{30}(\cos 20\pi + i\sin 20\pi)}{2^{15}\left(\cos\frac{15\pi}{2} - i\sin\frac{15\pi}{2}\right)}\)",
    r"\(= \frac{2^{15}(1 + 0i)}{(0 + i)} = -2^{15}i\)"))

at(7)

q(11, "Limits and Derivatives",
  p(r"\(\lim_{x \to 0} \frac{x\left(e^{(\sqrt{1 + x^2 + x^4} - 1)/x} - 1\right)}{\sqrt{1 + x^2 + x^4} - 1}\)"),
  opts("does not exist", "is equal to 1", r"is equal to \(\sqrt{e}\)", "is equal to 0"),
  ["B"],
  p(r"\(\lim_{x \to 0} \frac{\left(e^{\frac{\sqrt{1 + x^2 + x^4} - 1}{x}} - 1\right)}{\left(\frac{\sqrt{1 + x^2 + x^4} - 1}{x}\right)}\)",
    r"put \(\frac{\sqrt{1 + x^2 + x^4} - 1}{x} = t\)",
    r"clearly \(x \to 0 \Rightarrow t \to 0\)",
    r"\(\therefore\) given limit \(= \lim_{t \to 0} \frac{e^t - 1}{t} = 1\)"))

q(12, "Application of Integrals",
  p(r"The area (in sq. units) of the region \(A = \{(x, y) : (x - 1)[x] \le y \le 2\sqrt{x},\ 0 \le x \le 2\}\), where \([t]\) denotes the greatest integer function, is :"),
  opts(r"\(\frac{4}{3}\sqrt{2} - \frac{1}{2}\)", r"\(\frac{8}{3}\sqrt{2} - 1\)", r"\(\frac{4}{3}\sqrt{2} + 1\)", r"\(\frac{8}{3}\sqrt{2} - \frac{1}{2}\)"),
  ["D"],
  p(r"\(y = [x](x - 1) = \begin{cases} 0 & 0 \le x \lt 1 \\ x - 1 & 1 \le x \lt 2 \end{cases}\)",
    img(12, 8, (180, 222, 610, 462), "Graph of the curve y = 2 square root of x from the origin to x = 2, with the region under it and above the x-axis shaded from x = 0 to x = 2, apart from the small triangle below the line y = x - 1 between x = 1 and x = 2. The points 0, 1 and 2 are marked on the x-axis and the height 1 is marked at x = 2."),
    r"Area \(= \int_0^2 2\sqrt{x}\,dx - \frac{1}{2}(1)(1) = \left(\frac{4x^{3/2}}{3}\right)_0^2 - \frac{1}{2} = \frac{8\sqrt{2}}{3} - \frac{1}{2}\)"))

at(8)

q(13, "Determinants",
  p("If the system of linear equations",
    r"\(x + y + 3z = 0\)",
    r"\(x + 3y + k^2z = 0\)",
    r"\(3x + y + 3z = 0\)",
    r"has a non-zero solution \((x, y, z)\) for some \(k \in R\), then \(x + \left(\frac{y}{z}\right)\) is equal to :"),
  opts("-9", "-3", "9", "3"),
  ["B"],
  p(r"So \(D = 0 \rightarrow \begin{vmatrix} 1 & 1 & 3 \\ 1 & 3 & k^2 \\ 3 & 1 & 3 \end{vmatrix} = 0 \Rightarrow k^2 = 9\)",
    r"\(x + y + 3z = 0\) .....(1)",
    r"\(x + 3y + 9z = 0\) .....(2)",
    r"\(3x + y + 3z = 0\) .....(3)",
    r"(1) \(-\) (3)",
    r"\(x = 0 \Rightarrow y + 3z = 0\)",
    r"\(\frac{y}{z} = -3\)",
    r"so \(x + \left(\frac{y}{z}\right) = -3\)"))

at(9)

q(14, "Trigonometric Functions",
  p(r"If \(L = \sin^2\left(\frac{\pi}{16}\right) - \sin^2\left(\frac{\pi}{8}\right)\) and",
    r"\(M = \cos^2\left(\frac{\pi}{16}\right) - \sin^2\left(\frac{\pi}{8}\right)\)"),
  opts(r"\(M = \frac{1}{4\sqrt{2}} + \frac{1}{4}\cos\frac{\pi}{8}\)", r"\(M = \frac{1}{2\sqrt{2}} + \frac{1}{2}\cos\frac{\pi}{8}\)",
       r"\(L = -\frac{1}{2\sqrt{2}} + \frac{1}{2}\cos\frac{\pi}{8}\)", r"\(L = \frac{1}{4\sqrt{2}} - \frac{1}{4}\cos\frac{\pi}{8}\)"),
  ["B"],
  p(r"\(L = \sin\left(\frac{\pi}{16} + \frac{\pi}{8}\right)\sin\left(\frac{\pi}{16} - \frac{\pi}{8}\right)\)",
    r"\(\sin\frac{3\pi}{16} \cdot \sin\left(-\frac{\pi}{16}\right)\)",
    r"\(= \frac{1}{2}\left(\cos\left(\frac{3\pi}{16} + \frac{\pi}{16}\right) - \cos\left(\frac{3\pi}{16} - \frac{\pi}{16}\right)\right) = \frac{1}{2}\left(\frac{1}{\sqrt{2}} - \cos\frac{\pi}{8}\right)\)",
    r"\(M = \cos\left(\frac{\pi}{16} + \frac{\pi}{8}\right)\cos\left(\frac{\pi}{16} - \frac{\pi}{8}\right)\)",
    r"\(\cos\frac{3\pi}{16} \cdot \cos\left(-\frac{\pi}{16}\right)\)",
    r"\(= \frac{1}{2}\left(\cos\left(\frac{3\pi}{16} + \frac{\pi}{16}\right) + \cos\left(\frac{3\pi}{16} - \frac{\pi}{16}\right)\right) = \frac{1}{2}\left(\frac{1}{\sqrt{2}} + \cos\frac{\pi}{8}\right)\)"))

q(15, "Three Dimensional Geometry",
  p(r"If for some \(\alpha \in R\), the lines",
    r"\(L_1 : \frac{x + 1}{2} = \frac{y - 2}{-1} = \frac{z - 1}{1}\) and",
    r"\(L_2 : \frac{x + 2}{\alpha} = \frac{y + 1}{5 - \alpha} = \frac{z + 1}{1}\) are coplanar, then the line \(L_2\) passes through the point :"),
  opts("(2, -10, -2)", "(10, 2, 2)", "(-2, 10, 2)", "(10, -2, -2)"),
  ["A"],
  p("Lines are coplanar",
    r"so \(\begin{vmatrix} \alpha & 5 - \alpha & 1 \\ 2 & -1 & 1 \\ +1 & +3 & 2 \end{vmatrix} = 0\)",
    r"\(-5\alpha + (\alpha - 5)3 + 7 = 0\)",
    r"\(-2\alpha = 8 \Rightarrow \alpha = -4\)",
    r"\(\Rightarrow L_2 : \frac{x + 2}{-4} = \frac{y + 1}{9} = \frac{z + 1}{1}\)",
    "Now by cross checking option (1) is correct."))

at(10)

q(16, "Determinants",
  p(r"If \(a + x = b + y = c + z + 1\), where a, b, c, x, y, z are non-zero distinct real numbers,",
    r"then \(\begin{vmatrix} x & a + y & x + a \\ y & b + y & y + b \\ z & c + y & z + c \end{vmatrix}\) is equal to :"),
  opts(r"\(y(a - b)\)", "0", r"\(y(b - a)\)", r"\(y(a - c)\)"),
  ["A"],
  p(r"Given \(x + a = y + b + 1 = z + c\)",
    r"Now \(\begin{vmatrix} x & a + y & a + x \\ y & b + y & b + y \\ z & c + y & c + z \end{vmatrix} = \begin{vmatrix} x & a + y & a \\ y & b + y & b \\ z & c + y & c \end{vmatrix}\) \((C_3 \to C_3 - C_1)\)",
    r"\(= \begin{vmatrix} x & y & a \\ y & y & b \\ z & y & c \end{vmatrix}\) \((C_2 \to C_2 - C_3)\)",
    r"\(= y\begin{vmatrix} x & 1 & a \\ y & 1 & b \\ z & 1 & c \end{vmatrix}\)",
    r"\(R_2 \to R_2 - R_1\) and \(R_3 \to R_3 - R_1\)",
    r"\(y \cdot \begin{vmatrix} x & 1 & a \\ y - x & 0 & b - a \\ z - x & 0 & c - a \end{vmatrix} = y\begin{vmatrix} x & 1 & a \\ a - b & 0 & -(a - b) \\ z - x & 0 & c - a \end{vmatrix} = y(a - b)\begin{vmatrix} x & 1 & a \\ 1 & 0 & -1 \\ z - x & 0 & c - a \end{vmatrix} = -y(a - b)(c - a + z - x) = y(a - b)\)"))

at(11)

q(17, "Differential Equations",
  p(r"Let \(y = y(x)\) be the solution of the differential equation",
    r"\(\cos x\frac{dy}{dx} + 2y\sin x = \sin 2x,\ x \in \left(0, \frac{\pi}{2}\right)\)",
    r"If \(y(\pi/3) = 0\), then \(y(\pi/4)\) is equal to :"),
  opts(r"\(\frac{1}{\sqrt{2}} - 1\)", r"\(2 - \sqrt{2}\)", r"\(\sqrt{2} - 2\)", r"\(2 + \sqrt{2}\)"),
  ["C"],
  p(r"\(\frac{dy}{dx} + 2\tan x \cdot y = 2\sin x\)",
    r"I.F. \(= e^{\int 2\tan x\,dx} = \sec^2 x\)",
    "solution is",
    r"\(y \cdot \sec^2 x = \int 2\sin x \cdot \sec^2 x\,dx + C\)",
    r"\(y\sec^2 x = 2\sec x + C\)",
    r"\(0 = 2 \cdot 2 + c \Rightarrow c = -4\)",
    r"\(y\sec^2 x = 2\sec x - 4\)",
    r"\(y\left(\frac{\pi}{4}\right) = \sqrt{2} - 2\)"))

q(18, "Permutations and Combinations",
  p("There are 3 sections in a question paper and each section contains 5 questions. A candidate has to answer a total of 5 questions, choosing at least one question from each section. Then the number of ways, in which the candidate can choose the questions, is :"),
  opts("3000", "2250", "2255", "1500"),
  ["B"],
  p(r"\(A \to 5Q\), \(B \to 5Q\), \(C \to 5Q\)",
    r"\(A_1, A_2, A_3, A_4, A_5\), \(B_1, B_2, B_3, B_4, B_5\), \(C_1, C_2, C_3, C_4, C_5\)",
    r"\(A_1A_2A_3B_1C_1 \Rightarrow {}^3C_1 \times {}^5C_3 \times {}^5C_1 \times {}^5C_1 = 750\)",
    r"\(A_1A_2B_1B_2C_1 \Rightarrow {}^3C_2 \times {}^5C_2 \times {}^5C_2 \times {}^5C_1 = 1500\)",
    r"\(\therefore\) total \(= 2250\)"))

at(12)

q(19, "Sequences and Series",
  p(r"If the sum of the first 20 terms of the series \(\log_{(7^{1/2})}x + \log_{(7^{1/3})}x + \log_{(7^{1/4})}x + \ldots\) is 460, then x is equal to :"),
  opts(r"\(e^2\)", r"\(7^{46/21}\)", r"\(7^2\)", r"\(7^{1/2}\)"),
  ["C"],
  p(r"Given \(\log_{7^{1/2}}x + \log_{7^{1/3}}x + \log_{7^{1/4}}x + \ldots\) 20 times \(= 460\)",
    r"\(\Rightarrow (2 + 3 + 4 + \ldots + 21)\log_7 x = 460\)",
    r"\(\Rightarrow \frac{20}{2}(2 + 21)\log_7 x = 460\)",
    r"\(\Rightarrow \log_7 x = 2\)",
    r"\(\Rightarrow x = 49\)"))

q(20, "Application of Derivatives",
  p(r"Which of the following points lies on the tangent to the curve \(x^4e^y + 2\sqrt{y + 1} = 3\) at the point (1, 0) ?"),
  opts("(-2, 4)", "(2, 2)", "(-2, 6)", "(2, 6)"),
  ["C"],
  p(r"\(e^yy'x^4 + 4x^3e^y + 2y'\frac{1}{2\sqrt{y + 1}} = 0\)",
    "at (1, 0)",
    r"\(y' + 4 + y' = 0 \Rightarrow y' = -2\)",
    r"equation of tangent at (1, 0) is \(2x + y - 2 = 0\)",
    "so option (3) is correct"))

q(21, "Probability",
  p(r"In a bombing attack, there is 50% chance that a bomb will hit the target. At least two independent hits are required to destroy the target completely. then the minimum number of bombs, that must be dropped to ensure that there is at least 99% chance of completely destroying the target, is ....."),
  [],
  {"value": 11, "tolerance": 0},
  p(r"let probability of hitting the target \(= p \Rightarrow p = \frac{1}{2}\)",
    "Let n be the minimum number of bombs",
    "According to given condition",
    r"\(1 - ({}^nC_0\,P^0(1 - P)^n + {}^nC_1\,P^1(1 - P)^{n-1}) \ge \frac{99}{100}\)",
    r"\(\Rightarrow 2^n \ge (n + 1)100\)",
    r"\(n = 10 \Rightarrow 2^{10} \ge 1100\) Reject",
    r"\(n = 11 \Rightarrow 2^{11} \ge 1200\) Select"))

at(13)

q(22, "Vector Algebra",
  p(r"Let the vectors \(\vec{a}, \vec{b}, \vec{c}\) be such that \(|\vec{a}| = 2\), \(|\vec{b}| = 4\) and \(|\vec{c}| = 4\). If the projection of \(\vec{b}\) on \(\vec{a}\) is equal to the projection of \(\vec{c}\) on \(\vec{a}\) and \(\vec{b}\) is perpendicular to \(\vec{c}\), then the value of \(|\vec{a} + \vec{b} - \vec{c}|\) is ......."),
  [],
  {"value": 6, "tolerance": 0},
  p(r"\(\vec{b} \cdot \vec{a} = \vec{c} \cdot \vec{a}\)",
    r"\(|\vec{a} + \vec{b} - \vec{c}|^2 = |\vec{a}|^2 + |\vec{b}|^2 + |\vec{c}|^2 + 2(\vec{a} \cdot \vec{b} - \vec{b} \cdot \vec{c} - \vec{a} \cdot \vec{c})\)",
    r"\(= 4 + 16 + 16 + 2(\vec{a} \cdot \vec{b} - 0 - \vec{a} \cdot \vec{b}) = 36\)",
    r"\(\Rightarrow |\vec{a} + \vec{b} - \vec{c}| = 6\)"))

q(23, "Relations and Functions",
  p(r"Let \(A = \{a, b, c\}\) and \(B = \{1, 2, 3, 4\}\). Then the number of elements in the set \(C = \{f : A \to B \mid 2 \in f(A)\) and f is not one-one\(\}\) is ...."),
  [],
  {"value": 19, "tolerance": 0},
  p(r"only '2' in range \(\to\) 1 function",
    img(23, 13, (375, 910, 560, 1075), "A mapping diagram from the set A = {a, b, c} to the set B = {1, 2, 3, 4}, with arrows from each of a, b and c to the element 2."),
    "one element out of 1, 3, 4, is in range with '2'",
    r"number of ways \(= {}^3C_1 \cdot \frac{3!}{2!\,1!} \cdot 2! = 18\)",
    "(Select one from 1, 3, 4 and distribute among a, b, c)",
    "Total function = 1 + 18 = 19"))

q(24, "Application of Derivatives",
  p(r"If the lines \(x + y = a\) and \(x - y = b\) touch the curve \(y = x^2 - 3x + 2\) at the points where the curve intersects the x-axis, then \(\frac{a}{b}\) is equal to ...."),
  [],
  {"value": 0.5, "tolerance": 0},
  p(r"\(y = x^2 - 3x + 2\), \(x + y = a,\ x - y = b\)",
    r"\(2x_1 - 3 = 1\) and \(2x_2 - 3 = -1\)",
    r"\(x_1 = 2\), \(x_2 = 1\)",
    r"\(y_1 = 4 - 6 + 2 = 0\), \(y_2 = 1 - 3 + 2 = 0\)",
    "(2, 0) and (1, 0)",
    r"\(b = 2,\ a = 1\)",
    r"\(\therefore \frac{a}{b} = \frac{1}{2} = 0.5\)"))

at(14)

q(25, "Binomial Theorem",
  p(r"The coefficient of \(x^4\) in the expansion of \((1 + x + x^2 + x^3)^6\) in powers of x, is ....."),
  [],
  {"value": 120, "tolerance": 0},
  p(r"\((1 + x + x^2 + x^3)^6 = \left(\frac{1 - x^4}{1 - x}\right)^6 = (1 - x^4)^6(1 - x)^{-6}\)",
    r"Coefficient of \(x^4\) = (coefficient of \(x^4\) in \((1 - x)^{-6}\)) \(- 6 \times\) (coefficient of \(x^0\) in \((1 - x)^{-6}\))",
    r"\(= {}^{9}C_{5} - 6 = 126 - 6 = 120\)"),
  key="Verified on review (printed key: 49)",
  note="The printed answer 49 and its working belong to another question (a log sum equal to 460). The coefficient of x^4 in (1 - x^4)^6 (1 - x)^-6 is C(9,5) - 6 = 120 (also checked by direct count), so the answer is 120 and the solution is replaced with this working.")

paper.save()
