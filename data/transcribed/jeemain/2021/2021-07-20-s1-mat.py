"""20 Jul 2021 Shift 1, Maths (Q1-Q30), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2021-07-20-s1-mat")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(1, "Integrals",
  p(r"The value of the integral \(\int_{-1}^{1}\log_e\left(\sqrt{1-x}+\sqrt{1+x}\right)dx\) is equal to :"),
  opts(r"\(\log_e 2 + \frac{\pi}{2} - 1\)", r"\(2\log_e 2 + \frac{\pi}{4} - 1\)", r"\(2\log_e 2 + \frac{\pi}{2} - \frac{1}{2}\)", r"\(\frac{1}{2}\log_e 2 + \frac{\pi}{4} - \frac{3}{2}\)"),
  ["A"],
  p(r"\(f(x) = \ell n\left(\sqrt{1-x}+\sqrt{1+x}\right)\), \(x \in [-1, 1]\) is an even function",
    r"\(\Rightarrow I = 2\int_0^1 \ell n\left(\sqrt{1-x}+\sqrt{1+x}\right)dx\)",
    r"Put \(x = \cos 2\theta \Rightarrow dx = -2\sin 2\theta\, d\theta\)",
    r"\(\therefore \cos 2\theta = 2\cos^2\theta - 1 = 1 - 2\sin^2\theta\)",
    r"\(\Rightarrow I = -4\int_{\pi/4}^{0}\left[\ell n\left\{(\sin\theta + \cos\theta)\sqrt{2}\right\}\right]\sin 2\theta\, d\theta\)",
    r"\(= 4\int_0^{\pi/4}\left[\ell n\left\{(\sin\theta + \cos\theta)\sqrt{2}\right\}\right]\sin 2\theta\, d\theta\)",
    r"\(= 4\int_0^{\pi/4}\ell n(\sin\theta + \cos\theta)\sin 2\theta\, d\theta + 4\,\ell n\sqrt{2}\int_0^{\pi/4}\sin 2\theta\, d\theta\)",
    r"\(= 4\left[\left.-\ell n(\sin\theta + \cos\theta)\frac{\cos 2\theta}{2}\right|_0^{\pi/4} + \int_0^{\pi/4}\frac{\cos\theta - \sin\theta}{\sin\theta + \cos\theta}\cdot\frac{\cos 2\theta}{2}\,d\theta\right] + 4\,\ell n\sqrt{2}\left(\left.-\frac{\cos 2\theta}{2}\right|_0^{\pi/4}\right)\)",
    r"\(= 4\left[0 + \frac{1}{2}\int_0^{\pi/4}(\cos\theta - \sin\theta)^2 d\theta\right] + 4\,\ell n\sqrt{2}\left(0 + \frac{1}{2}\right)\)",
    r"\(= 4\left[0 + \frac{1}{2}\int_0^{\pi/4}(1 - \sin 2\theta)\,d\theta\right] + 2\,\ell n\sqrt{2} = 2\left[\theta + \frac{\cos 2\theta}{2}\right]_0^{\pi/4} + \ell n 2\)",
    r"\(= 2\left[\frac{\pi}{4} - \frac{1}{2}\right] + \ell n 2 = \frac{\pi}{2} - 1 + \ell n 2\)"))

at(3)

q(2, "Conic Sections",
  p(r"Let the tangent to the parabola S : \(y^2 = 2x\) at the point P(2, 2) meet the x-axis at Q and normal at it meet the parabola S at the point R. Then the area (in sq. units) of the triangle PQR is equal to :"),
  opts(r"\(\frac{35}{2}\)", r"\(\frac{25}{2}\)", r"\(\frac{15}{2}\)", "25"),
  ["B"],
  p(img(2, 3, (120, 430, 530, 665), "Parabola y squared equals 4(1/2)x opening to the right with vertex at the origin. The tangent at P(2, 2) meets the x-axis at Q(-2, 0), and the normal at P meets the parabola again at R below the x-axis."),
    r"Equation of tangent at P(2, 2) is \(T = 0\)",
    r"\(2y = x + 2\)",
    r"So, \(Q = (-2, 0)\)",
    r"\(2at_1 = 2 \Rightarrow t_1 = 2\)",
    r"\(t_2 = -t_1 - \frac{2}{t_1} = -2 - \frac{2}{2} = -3\)",
    r"\(\therefore R\left(\frac{1}{2}(-3)^2,\ 2\left(\frac{1}{2}\right)(-3)\right) = \left(\frac{9}{2}, -3\right)\)",
    r"Area of \(\Delta PQR = \frac{1}{2}\begin{vmatrix} 2 & 2 & 1 \\ -2 & 0 & 1 \\ \frac{9}{2} & -3 & 1 \end{vmatrix}\)",
    r"\(= \frac{1}{2}\left[2(0 + 3) - 2\left(-2 - \frac{9}{2}\right) + 1(6 - 0)\right] = \frac{1}{2}[6 + 4 + 9 + 6] = \frac{25}{2}\) sq. unit."))

at(4)

q(3, "Binomial Theorem",
  p(r"The coefficient of \(x^{256}\) in the expansion of \((1 - x)^{101}(x^2 + x + 1)^{100}\) is :"),
  opts(r"\(-{}^{100}C_{15}\)", r"\(-{}^{100}C_{16}\)", r"\({}^{100}C_{16}\)", r"\({}^{100}C_{15}\)"),
  ["D"],
  p(r"\(\Rightarrow (1 - x)^{101}(x^2 + x + 1)^{100}\)",
    r"\(\Rightarrow (1 - x)^{100}(x^2 + x + 1)^{100}(1 - x)\)",
    r"\(\Rightarrow (1 - x^3)^{100}(1 - x)\)",
    r"\(\Rightarrow (1 - x)\left({}^{100}C_0 - {}^{100}C_1 x^3 + {}^{100}C_2 x^6 + \ldots + {}^{100}C_{84}x^{252} - {}^{100}C_{85}x^{255} + {}^{100}C_{86}x^{256} + \ldots\right)\)",
    r"\(\Rightarrow {}^{100}C_{85}x^{256}\)",
    r"so, the coefficient of \(x^{256}\) is \({}^{100}C_{85}\)"),
  note="The printed working has a slip: the term after \\(x^{255}\\) in the series should be \\(x^{258}\\), not \\(x^{256}\\); the coefficient \\({}^{100}C_{85} = {}^{100}C_{15}\\) is correct.")

q(4, "Integrals",
  p(r"Let a be a positive real number such that \(\int_0^a e^{x - [x]}dx = 10e - 9\) where [x] is the greatest integer less than or equal to x. Then a is equal to :"),
  opts(r"\(10 + \log_e(1 + e)\)", r"\(10 - \log_e(1 + e)\)", r"\(10 + \log_e 2\)", r"\(10 + \log_e 3\)"),
  ["C"],
  p(r"Let \(a = 10 + K,\ 0 \le K \lt 1\)",
    r"\(\int_0^a e^{\{x\}}dx = 10e - 9\)",
    r"\(\int_0^{10} e^{\{x\}}dx + \int_{10}^{10+K} e^{\{x\}}dx = 10e - 10 + 1 \Rightarrow \int_{10}^{10+K} e^{\{x\}}dx = 1 \Rightarrow \int_0^K e^{\{x\}}dx = 1\)",
    r"\(e^K - 1 = 1\)",
    r"\(K = \ell n 2\)",
    r"so, \(a = 10 + \ell n 2\)"))

q(5, "Differential Equations",
  p(r"Let \(y = y(x)\) be the solution of the differential equation \(x\tan\left(\frac{y}{x}\right)dy = \left(y\tan\left(\frac{y}{x}\right) - x\right)dx\), \(-1 \le x \le 1\), \(y\left(\frac{1}{2}\right) = \frac{\pi}{6}\). Then the area of the region bounded by the curves \(x = 0\), \(x = \frac{1}{\sqrt{2}}\) and \(y = y(x)\) in the upper half plane is :"),
  opts(r"\(\frac{1}{6}(\pi - 1)\)", r"\(\frac{1}{12}(\pi - 3)\)", r"\(\frac{1}{8}(\pi - 1)\)", r"\(\frac{1}{4}(\pi - 2)\)"),
  ["C"],
  p(r"\(x\tan\left(\frac{y}{x}\right)dy = \left(y\tan\left(\frac{y}{x}\right) - x\right)dx\)",
    r"\(\Rightarrow \tan\left(\frac{y}{x}\right)dy = \left(\frac{y}{x}\tan\left(\frac{y}{x}\right) - 1\right)dx\)",
    r"let \(\frac{y}{x} = t\)",
    r"\(\Rightarrow \frac{dy}{dx} = t + x\frac{dt}{dx}\)",
    r"\(\Rightarrow t + x\frac{dt}{dx} = \frac{t\tan t - 1}{\tan t}\)",
    r"\(\Rightarrow t + \frac{x\,dt}{dx} = t - \cot t\)",
    r"\(\Rightarrow \int\tan t\,dt = -\int\frac{dx}{x} \Rightarrow \log|\sec t| = -\ln|x| + \ln c\)",
    r"\(\Rightarrow \ln\left|\sec\left(\frac{y}{x}\right)\right| = \ln\left|\frac{c}{x}\right|\)",
    r"When \(x \gt 0,\ y \gt 0\) then",
    r"\(\sec\left(\frac{y}{x}\right) = \frac{c}{x}\)",
    r"\(y\left(\frac{1}{2}\right) = \frac{\pi}{6}\)",
    r"\(\sec\left(\frac{\pi}{3}\right) = \frac{c}{\frac{1}{2}}\)",
    r"\(c = 1\)",
    r"\(\sec\left(\frac{y}{x}\right) = \frac{1}{x}\)",
    r"\(\frac{y}{x} = \sec^{-1}\left(\frac{1}{x}\right)\)",
    r"\(y = x\sec^{-1}\left(\frac{1}{x}\right)\)",
    r"Area \(= \int_0^{\frac{1}{\sqrt{2}}} x\sec^{-1}\left(\frac{1}{x}\right)dx = \int_0^{\frac{1}{\sqrt{2}}} x\cos^{-1}x\,dx\)",
    r"\(= \left.\frac{x^2}{2}\cos^{-1}x\right|_0^{\frac{1}{\sqrt{2}}} + \int_0^{\frac{1}{\sqrt{2}}}\frac{x^2}{2\sqrt{1 - x^2}}dx\)",
    r"\(= \left(\frac{1}{4}\cdot\frac{\pi}{4} - 0\right) + \frac{1}{2}\int_0^{\frac{1}{\sqrt{2}}}\frac{1 - (1 - x^2)}{\sqrt{1 - x^2}}dx\)",
    r"\(= \frac{\pi}{16} + \frac{1}{2}\left[\left.\sin^{-1}x\right|_0^{\frac{1}{\sqrt{2}}} - \int_0^{\frac{1}{\sqrt{2}}}\sqrt{1 - x^2}\,dx\right]\)",
    r"\(= \frac{\pi}{16} + \frac{1}{2}\left[\frac{\pi}{4} - \left.\left\{\frac{1}{2}x\sqrt{1 - x^2} + \frac{1}{2}\sin^{-1}x\right\}\right|_0^{\frac{1}{\sqrt{2}}}\right] = \frac{\pi}{16} + \frac{1}{2}\left[\frac{\pi}{4} - \left\{\frac{1}{4} + \frac{\pi}{8}\right\}\right] = \frac{\pi - 1}{8}\)"))

at(6)

q(6, "Application of Derivatives",
  p(r"Let a be a real number such that the function \(f(x) = ax^2 + 6x - 15\), \(x \in R\) is increasing in \(\left(-\infty, \frac{3}{4}\right)\) and decreasing in \(\left(\frac{3}{4}, \infty\right)\). The the function \(g(x) = ax^2 - 6x - 15\), \(x \in R\) has a :"),
  opts(r"local minimum at \(x = \frac{3}{4}\)", r"local maximum at \(x = -\frac{3}{4}\)", r"local minimum at \(x = -\frac{3}{4}\)", r"local maximum at \(x = \frac{3}{4}\)"),
  ["B"],
  p(r"\(f(x) = ax^2 + 6x - 15\)",
    r"\(f'(x) = 2ax + 6\)",
    r"For maxima &amp; minima \(f'(x) = 0 \Rightarrow x = -3/a\)",
    r"According to the question, \(\frac{-3}{a} = \frac{3}{4} \Rightarrow a = -4\)",
    r"Then \(g(x) = -4x^2 - 6x + 15\)",
    r"\(g'(x) = -8x - 6 = 0\)",
    r"\(x = -\frac{3}{4}\)",
    r"\(g'(x)\) changes sign from \(+\) to \(-\) at \(x = -3/4\)",
    r"\(\therefore x = -\frac{3}{4}\) is a point of local maxima"),
  note="The question prints \"The the function\" (typo for \"Then the function\"); kept as printed.")

at(7)

q(7, "Inverse Trigonometric Functions",
  p(r"The number of real roots of the equation \(\tan^{-1}\sqrt{x(x + 1)} + \sin^{-1}\sqrt{x^2 + x + 1} = \frac{\pi}{4}\) is :"),
  opts("1", "4", "0", "2"),
  ["C"],
  p(r"\(\tan^{-1}\sqrt{x(x + 1)} + \sin^{-1}\sqrt{x^2 + x + 1} = \frac{\pi}{4}\)",
    r"as \(x^2 + x \ge 0 \Rightarrow x^2 + x + 1 \ge 1\)",
    r"But \(x^2 + x + 1 \le 1\)",
    r"So, \(x^2 + x = 0\)",
    r"\(x = 0, -1\)",
    "x = 0, –1 does not satisfies the original equation",
    r"\(\therefore\) no solution"))

q(8, "Continuity and Differentiability",
  p(r"Let a function \(f : R \to R\) be defined as \(f(x) = \begin{cases} \sin x - e^x & ; \text{ if } x \le 0 \\ a + [-x] & ; \text{ if } 0 \lt x \lt 1 \\ 2x - b & ; \text{ if } x \ge 1 \end{cases}\) where [x] is the greatest integer less than or equal to x. If f is continuous on R, then (a + b) is equal to :"),
  opts("4", "5", "3", "2"),
  ["C"],
  p(r"Since \(f(x)\) is continuous at \(x = 0\)",
    r"So \(\lim_{x \to 0^-} f(x) = \lim_{x \to 0^+} f(x) = f(0)\)",
    r"\(-1 = a - 1 = -1 \Rightarrow a = 0\)",
    r"Since \(f(x)\) is continuous at \(x = 1\)",
    r"So \(\lim_{x \to 1^-} f(x) = \lim_{x \to 1^+} f(x) = f(1)\)",
    r"\(a - 1 = 2 - b = 2 - b\)",
    r"\(\Rightarrow a = 0\), so \(0 - 1 = 2 - b\)",
    r"\(\Rightarrow -3 = -b\)",
    r"\(\Rightarrow b = 3\)",
    r"So the value of \(a + b = 3\)"))

at(8)

q(9, "Statistics",
  p(r"The mean of 6 distinct observations is 6.5 and their variance is 10.25. If 4 out of 6 observations are 2, 4, 5 and 7, then the remaining two observations are :"),
  opts("3 ,18", "10, 11", "1, 20", "8, 13"),
  ["B"],
  p(r"Let two number x and y according to question",
    r"\(18 + x + y = 39\)",
    r"\(x + y = 21\) ............(1)",
    r"\(10.25 = \frac{\sum x_i^2}{n} - (\bar{x})^2\)",
    r"\(10.25 = \frac{x^2 + y^2 + 4 + 16 + 25 + 49}{6} - (6.5)^2\)",
    r"\(10.25 = \frac{x^2 + y^2 + 94}{6} - (6.5)^2\)",
    r"\(\Rightarrow x^2 + y^2 = 221\) ............(2)",
    "solving (1) and (2)",
    r"So, \(x = 10\) or \(y = 11\)"))

q(10, "Determinants",
  p(r"Let \(A = [a_{ij}]\) be a \(3 \times 3\) matrix, where \(a_{ij} = \begin{cases} 1 & , \text{ if } i = j \\ -x & , \text{ if } |i - j| = 1 \\ 2x + 1 & , \text{ otherwise} \end{cases}\). Let a function \(f : R \to R\) be defined as \(f(x) = \det(A)\). Then the sum of maximum and minimum values of f on R is equal to :"),
  opts(r"\(\frac{20}{27}\)", r"\(-\frac{20}{27}\)", r"\(-\frac{88}{27}\)", r"\(\frac{88}{27}\)"),
  ["C"],
  p(r"\(|A| = \begin{vmatrix} 1 & -x & 2x + 1 \\ -x & 1 & -x \\ 2x + 1 & -x & 1 \end{vmatrix} = 1 + x^2(2x + 1) + x^2(2x + 1) - (2x + 1)^2 - x^2 - x^2\)",
    r"\(\Rightarrow f(x) = 4x^3 - 4x^2 - 4x\)",
    r"\(\Rightarrow f'(x) = 12x^2 - 8x - 4\)",
    r"\(= 4(3x^2 - 2x - 1)\)",
    r"\(= 4(x - 1)(3x + 1)\)",
    r"\(f'(x)\) is \(+\) for \(x \lt -\frac{1}{3}\), \(-\) for \(-\frac{1}{3} \lt x \lt 1\), \(+\) for \(x \gt 1\)",
    r"\(\Rightarrow f(x)\) is maximum at \(x = -\frac{1}{3}\) and minimum at \(x = 1\)",
    r"\(\therefore\) maximum value \(= \frac{20}{27}\) and minimum value \(= -4\)",
    r"\(\therefore\) sum \(= \frac{20}{27} - 4 = -\frac{88}{27}\)"))

at(9)

q(11, "Sets",
  p(r"The Boolean expression \((p \wedge \sim q) \Rightarrow (q \vee \sim p)\) is equivalent to :"),
  opts(r"\(p \Rightarrow \sim q\)", r"\(\sim q \Rightarrow p\)", r"\(q \Rightarrow p\)", r"\(p \Rightarrow q\)"),
  ["D"],
  p(r"\((p \wedge \sim q) \Rightarrow (q \vee \sim p)\)",
    r"\(\Rightarrow (\sim p \vee q) \vee (q \vee \sim p)\)",
    r"\(\Rightarrow \sim p \vee q\)",
    r"\(= p \Rightarrow q\)"))

q(12, "Relations and Functions",
  p(r"Let [x] denote the greatest integer \(\le x\), where \(x \in R\). If the domain of the real valued function \(f(x) = \sqrt{\frac{\left||x|\right| - 2}{\left||x|\right| - 3}}\) is \((-\infty, a) \cup [b, c] \cup [4, \infty)\), \(a \lt b \lt c\), then the value of \(a + b + c\) is :"),
  opts("1", "-2", "8", "-3"),
  ["B"],
  p(r"\(\frac{\left|[x]\right| - 2}{\left|[x]\right| - 3} \ge 0\ \cap\ \left|[x]\right| - 3 \ne 0\)",
    r"Let \(t \in \left|[x]\right|,\ t \gt 0\)",
    r"\(\Rightarrow \frac{t - 2}{t - 3} \ge 0\)",
    r"\(\Rightarrow t \in (-\infty, 2] \cup (3, \infty) \cap t \gt 0\)",
    r"\(\Rightarrow \left|[x]\right| \in [0, 2] \cup (3, \infty)\)",
    r"\(\Rightarrow [x] \in (-\infty, -3) \cup [-2, 2] \cup (3, \infty)\)",
    r"\(\Rightarrow [x] \in (-\infty, -3) \cup [-2, 3) \cup (4, \infty)\)",
    r"So \(a = -3,\ b = -2,\ c = 3\)",
    r"So \(a + b + c = -2\)"),
  note="The question prints the domain as \\((-\\infty, a) \\cup [b, c] \\cup [4, \\infty)\\), but the working (and the Hindi version, which has \\([b, c)\\)) gives \\([-2, 3)\\); the working also writes \\((4, \\infty)\\) for the last interval. The answer is unaffected.")

at(10)

q(13, "Differential Equations",
  p(r"Let \(y = y(x)\) be the solution of the differential equation \(e^x\sqrt{1 - y^2}\,dx + \left(\frac{y}{x}\right)dy = 0\), \(y(1) = -1\). Then the value of \((y(3))^2\) is equal to :"),
  opts(r"\(1 + 4e^6\)", r"\(1 + 4e^3\)", r"\(1 - 4e^3\)", r"\(1 - 4e^6\)"),
  ["D"],
  p(r"\(e^x\sqrt{1 - y^2}\,dx = -\frac{y}{x}dy\)",
    r"\(\int xe^x dx = \int\frac{-y}{\sqrt{1 - y^2}}dy\)",
    r"Put \(1 - y^2 = t^2\)",
    r"\(-2y\,dy = 2t\,dt\)",
    r"\(\Rightarrow xe^x - e^x = \int\frac{t\,dt}{t}\)",
    r"\(\Rightarrow xe^x - e^x = \sqrt{1 - y^2} + c\)",
    r"Given \(y(1) = -1\)",
    r"\(\Rightarrow 0 = 0 + c \Rightarrow c = 0\)",
    r"\(xe^x - e^x = \sqrt{1 - y^2}\)",
    r"Put \(x = 3\)",
    r"\((3 - 1)e^3 = \sqrt{1 - y^2}\)",
    r"\(4e^6 = 1 - y^2\)",
    r"\((y(3))^2 = 1 - 4e^6\)"))

q(14, "Complex Numbers and Quadratic Equations",
  p(r"If \(\alpha\) and \(\beta\) are the distinct roots of the equation \(x^2 + (3)^{1/4}x + 3^{1/2} = 0\), then the value of \(\alpha^{96}(\alpha^{12} - 1) + \beta^{96}(\beta^{12} - 1)\) is equal to :"),
  opts(r"\(56 \times 3^{24}\)", r"\(52 \times 3^{24}\)", r"\(56 \times 3^{25}\)", r"\(28 \times 3^{25}\)"),
  ["B"],
  p(r"\(x^2 + \sqrt{3} = -3^{\frac{1}{4}}x\)",
    r"\(\Rightarrow x^4 + 2\sqrt{3}x^2 + 3 = \sqrt{3}x^2\)",
    r"\(\Rightarrow x^4 + \sqrt{3}x^2 + 3 = 0\)",
    r"\(\Rightarrow x^8 + 6x^4 + 9 = 3x^4\)",
    r"\(\Rightarrow x^8 + 3x^4 + 9 = 0\)",
    r"\(\Rightarrow \alpha^8 = -9 - 3\alpha^4\)",
    r"\(\Rightarrow \alpha^{12} = -9\alpha^4 - 3\alpha^8 = -9\alpha^4 - 3(-9 - 3\alpha^4) = 27\)",
    r"Similarly \(\beta^{12} = 27\)",
    r"\(\Rightarrow \alpha^{96}(\alpha^{12} - 1) + \beta^{96}(\beta^{12} - 1) = (27)^8\cdot 26 + (27)^8\cdot 26 = 52\cdot(27)^8 = 52\cdot 3^{24}\)"))

at(11)

q(15, "Trigonometric Functions",
  p(r"If in a triangle ABC, AB = 5 units, \(\angle B = \cos^{-1}\left(\frac{3}{5}\right)\) and radius of circumcircle of \(\Delta ABC\) is 5 units, then the area (in sq. units) of \(\Delta ABC\) is :"),
  opts(r"\(4 + 2\sqrt{3}\)", r"\(8 + 2\sqrt{2}\)", r"\(6 + 8\sqrt{3}\)", r"\(10 + 6\sqrt{2}\)"),
  ["C"],
  p(r"\(\cos B = \frac{3}{5} \Rightarrow \sin B = \frac{4}{5},\ R = 5\)",
    r"\(\Rightarrow \frac{b}{2R} = \frac{4}{5} \Rightarrow b = 8,\ c = 5\)",
    r"\(\cos B = \frac{a^2 + c^2 - b^2}{2ac} = \frac{3}{5} \Rightarrow \frac{a^2 + 25 - 64}{2a(5)} = \frac{3}{5}\)",
    r"\(a^2 - 39 = 6a \Rightarrow a^2 - 6a - 39 = 0\)",
    r"\(\Rightarrow a = \frac{6 + 8\sqrt{3}}{2} \Rightarrow a = 3 + 4\sqrt{3}\)",
    r"\(\Delta = \frac{abc}{4R} = \frac{(3 + 4\sqrt{3})(8)(5)}{4(5)} = 6 + 8\sqrt{3}\)"))

at(12)

q(16, "Probability",
  p(r"Words with or without meaning are to be formed using all the letters of the word EXAMINATION. The probability that the letter M appears at the fourth position in any such word is :"),
  opts(r"\(\frac{1}{11}\)", r"\(\frac{1}{66}\)", r"\(\frac{2}{11}\)", r"\(\frac{1}{9}\)"),
  ["A"],
  p("EXAMINATION",
    r"E \(\to\) 1, X \(\to\) 1, A \(\to\) 2, M \(\to\) 1, O \(\to\) 1, T \(\to\) 1, N \(\to\) 2, I \(\to\) 2",
    r"\(n(S) = \frac{11!}{2!\,2!\,2!}\)",
    r"\(n(E) = \frac{10!}{2!\,2!\,2!}\)",
    r"\(P(E) = \frac{n(E)}{n(S)} = \frac{1}{11}\)"))

q(17, "Probability",
  p(r"The probability of selecting integers \(a \in [-5, 30]\) such that \(x^2 + 2(a + 4)x - 5a + 64 \gt 0\) for all \(x \in R\), is :"),
  opts(r"\(\frac{7}{36}\)", r"\(\frac{2}{9}\)", r"\(\frac{1}{6}\)", r"\(\frac{1}{4}\)"),
  ["B"],
  p(r"\(x^2 + 2(a + 4)x - (5a - 64) \gt 0\)",
    r"\(D \lt 0\)",
    r"\(\therefore 4(a + 4)^2 + 4(5a - 64) \lt 0\)",
    r"\(\Rightarrow (a + 4)^2 + (5a - 64) \lt 0\)",
    r"\(\Rightarrow a^2 + 13a - 48 \lt 0\)",
    r"\(a = \frac{-13 \pm \sqrt{169 + 192}}{2} = -16, 3\)",
    r"So, \(a \in (-16, 3)\)",
    r"So, \(a = -5, -4, -3, -2, -1, 0, 1, 2\)",
    r"\(\therefore\) Required Probability \(= \frac{8}{36} = \frac{2}{9}\)"))

at(13)

q(18, "Vector Algebra",
  p(r"Let \(\vec{a} = 2\hat{i} + \hat{j} - 2\hat{k}\) and \(\vec{b} = \hat{i} + \hat{j}\). If \(\vec{c}\) is a vector such that \(\vec{a}\cdot\vec{c} = |\vec{c}|\), \(|\vec{c} - \vec{a}| = 2\sqrt{2}\) and the angle between \((\vec{a} \times \vec{b})\) and \(\vec{c}\) is \(\frac{\pi}{6}\), then the value of \(\left|(\vec{a} \times \vec{b}) \times \vec{c}\right|\) is :"),
  opts(r"\(\frac{2}{3}\)", "3", r"\(\frac{3}{2}\)", "4"),
  ["C"],
  p(r"\(\vec{a} \times \vec{b} = \begin{vmatrix} \hat{i} & \hat{j} & \hat{k} \\ 2 & 1 & -2 \\ 1 & 1 & 0 \end{vmatrix}\)",
    r"\(= \hat{i}(2) - \hat{j}(2) + \hat{k}(1)\)",
    r"\(= 2\hat{i} - 2\hat{j} + \hat{k}\)",
    r"\(|\vec{a} \times \vec{b}| = 3\)",
    r"\(|\vec{c} - \vec{a}|^2 = 8\)",
    r"\(|\vec{c}|^2 + |\vec{a}|^2 - 2\vec{a}\cdot\vec{c} = 8\)",
    r"\(|\vec{c}|^2 + 9 - 2|\vec{c}| = 8\)",
    r"\(|\vec{c}|^2 - 2|\vec{c}| + 1 = 0\)",
    r"\(|\vec{c}| = 1\)",
    r"\(\left|(\vec{a} \times \vec{b}) \times \vec{c}\right| = |\vec{a} \times \vec{b}||\vec{c}|\sin\frac{\pi}{6}\)",
    r"\(3 \times 1 \times \frac{1}{2} = \frac{3}{2}\)"))

q(19, "Matrices",
  p(r"Let \(A = \begin{bmatrix} 2 & 3 \\ a & 0 \end{bmatrix}\), \(a \in R\) be written as \(P + Q\) where P is a symmetric matrix and Q is skew symmetric matrix. If \(\det(Q) = 9\), then the modulus of the sum of all possible values of determinant of P is equal to :"),
  opts("45", "24", "18", "36"),
  ["D"],
  p(r"\(\because A = \frac{1}{2}(A + A^T) + \frac{1}{2}(A - A^T)\)",
    r"Where \(A + A^T\) is symmetric and \((A - A^T)\) is skew symmetric",
    r"\(\Rightarrow P = \frac{1}{2}(A + A^T)\) and \(Q = \frac{1}{2}(A - A^T)\)",
    r"\(\Rightarrow Q = \frac{1}{2}\begin{bmatrix} 0 & 3 - a \\ a - 3 & 0 \end{bmatrix}\)",
    r"\(\Rightarrow \det(Q) = \frac{1}{4}(a - 3)^2 = 9\)",
    r"\(\Rightarrow (a - 3)^2 = 36\)",
    r"\(\Rightarrow a = 9\) or \(-3\)",
    r"Now \(P = \frac{1}{2}\begin{bmatrix} 4 & 3 + a \\ a + 3 & 0 \end{bmatrix}\)",
    r"\(\Rightarrow \det(P) = -\frac{1}{4}(a + 3)^2 = -36\) or \(0\)",
    r"\(\Rightarrow\) sum of all possible values of \(\det(P) = 36\)"))

at(14)

q(20, "Complex Numbers and Quadratic Equations",
  p(r"If z and \(\omega\) are two complex numbers such that \(|z\omega| = 1\), \(\arg(z) - \arg(\omega) = \frac{3\pi}{2}\), then \(\arg\left(\frac{1 - 2\bar{z}\omega}{1 + 3\bar{z}\omega}\right)\), is :",
    "(Here arg (z) denotes the principal argument of complex number z)"),
  opts(r"\(-\frac{\pi}{4}\)", r"\(\frac{3\pi}{4}\)", r"\(-\frac{3\pi}{4}\)", r"\(\frac{\pi}{4}\)"),
  ["C"],
  p(r"\(|z\omega| = 1\) and \(\arg(z) - \arg(\omega) = \frac{3\pi}{2}\)",
    r"\(|z||\omega| = 1\) and \(\arg(z) = \arg(\omega) + \frac{3\pi}{2}\)",
    r"Let \(\omega = re^{i\theta}\)",
    r"\(\Rightarrow z = \frac{1}{r}e^{i\left(\frac{3\pi}{2} + \theta\right)}\)",
    r"\(\Rightarrow \frac{1 - 2\bar{z}\omega}{1 + 3\bar{z}\omega} = \frac{1 - 2re^{i\theta}\frac{1}{r}e^{i\left(-\frac{3\pi}{2} - \theta\right)}}{1 + 3re^{i\theta}\frac{1}{r}e^{i\left(-\frac{3\pi}{2} - \theta\right)}}\)",
    r"\(= \frac{1 - 2e^{-i3\pi/2}}{1 + 3e^{-i3\pi/2}} = \frac{1 - 2i}{1 + 3i}\)",
    r"\(\Rightarrow \arg\left(\frac{1 - 2\bar{z}\omega}{1 + 3\bar{z}\omega}\right) = \arg\left(\frac{1 - 2i}{1 + 3i}\right) = \tan^{-1}(-2) - \tan^{-1}(3) = -\frac{3\pi}{4}\)"))

at(15)

q(21, "Matrices",
  p(r"Let \(A = \begin{pmatrix} 1 & -1 & 0 \\ 0 & 1 & -1 \\ 0 & 0 & 1 \end{pmatrix}\) and \(B = 7A^{20} - 20A^7 + 2I\), where I is an identity matrix of order \(3 \times 3\). If \(B = [b_{ij}]\), then \(b_{13}\) is equal to –"),
  [],
  {"value": 910, "tolerance": 0},
  p(r"Let \(A = I + C\)",
    r"Where \(C = \begin{bmatrix} 0 & -1 & 0 \\ 0 & 0 & -1 \\ 0 & 0 & 0 \end{bmatrix}\)",
    r"\(C^2 = \begin{bmatrix} 0 & 0 & 1 \\ 0 & 0 & 0 \\ 0 & 0 & 0 \end{bmatrix}\)",
    r"\(C^3 = O\)",
    r"So \(A^2 = (I + C)^2 = I + 2C + C^2\)",
    r"\(A^3 = A^2 \cdot A = I + 3C + 3C^2\)",
    r"\(A^4 = I + 4C + 6C^2\)",
    r"\(A^5 = I + 5C + 10C^2\)",
    r"So, \(A^n = I + nC + \frac{n(n - 1)}{2}C^2\)",
    r"\(A^{20} = I + 20C + 190C^2\)",
    r"\(A^7 = I + 7C + 21C^2\)",
    r"\(B = 7A^{20} - 20A^7 + 2I\)",
    r"\(\Rightarrow B = -11I + 910C^2 = \begin{bmatrix} -11 & 0 & 910 \\ 0 & -11 & 0 \\ 0 & 0 & -11 \end{bmatrix}\)",
    r"\(\therefore b_{13} = 910\)"))

q(22, "Vector Algebra",
  p(r"Let \(\vec{a}, \vec{b}, \vec{c}\) be three mutually perpendicular vectors of the same magnitude and equally inclined at an angle \(\theta\) with the vector \(\vec{a} + \vec{b} + \vec{c}\). Then \(36\cos^2 2\theta\) is equal to –"),
  [],
  {"value": 4, "tolerance": 0},
  p(r"\(|\vec{a} + \vec{b} + \vec{c}|^2 = (\vec{a} + \vec{b} + \vec{c})\cdot(\vec{a} + \vec{b} + \vec{c}) = |\vec{a}|^2 + |\vec{b}|^2 + |\vec{c}|^2 = 3\)",
    r"\(\Rightarrow |\vec{a} + \vec{b} + \vec{c}| = \sqrt{3}\)",
    r"Now \(\vec{a}\cdot(\vec{a} + \vec{b} + \vec{c}) = |\vec{a}||\vec{a} + \vec{b} + \vec{c}|\cos\theta\)",
    r"\(\Rightarrow \cos\theta = \frac{1}{\sqrt{3}} \Rightarrow \cos 2\theta = 2\cos^2\theta - 1\)",
    r"\(\Rightarrow \cos 2\theta = -\frac{1}{3} \Rightarrow \cos^2 2\theta = \frac{1}{9} \Rightarrow 36\cos^2 2\theta = 4\)"))

at(16)

q(23, "Permutations and Combinations",
  p(r"There are 15 players in a cricket team, out of which 6 are bowlers, 7 are batsmen and 2 are wicketkeepers. Then number of ways, a team of 11 players be selected from them so as to include at least 4 bowlers, 5 batsmen and 1 wicketkeeper, is –"),
  [],
  {"value": 777, "tolerance": 0},
  p(r"<b>Case-I :</b> Team consist 5 Batsman, 5 Bollwers and 1 wicket keeper then number of ways.",
    r"\(= {}^6C_5 \times {}^7C_5 \times {}^2C_1 = 6 \times 21 \times 2 = 252\)",
    r"<b>Case-II</b> 4 Batsmen, 6 bollwers and 1 wicket keeper",
    r"\(= {}^6C_4 \times {}^7C_6 \times {}^2C_1 = 15 \times 7 \times 2 = 210\)",
    r"<b>Case-III</b> 4 Batsmen, 5 Bollwers and 2 wicket keepers",
    r"\({}^6C_4 \times {}^7C_5 \times {}^2C_2 = 15 \times 21 \times 1 = 315\)",
    r"Total \(252 + 210 + 315 = 777\)"))

q(24, "Three Dimensional Geometry",
  p(r"If the shortest distance between the lines \(\vec{r}_1 = \alpha\hat{i} + 2\hat{j} + 2\hat{k} + \lambda(\hat{i} - 2\hat{j} + 2\hat{k})\), \(\lambda \in R\), \(\alpha \gt 0\) and \(\vec{r}_2 = -4\hat{i} - \hat{k} + \mu(3\hat{i} - 2\hat{j} - 2\hat{k})\), \(\mu \in R\) is 9, then \(\alpha\) is equal to –"),
  [],
  {"value": 6, "tolerance": 0},
  p(r"Shortest distance \(= \left|\frac{(a_2 - a_1)\cdot(b_1 \times b_2)}{|b_1 \times b_2|}\right|\)",
    r"\(\Rightarrow 9 = \left|\frac{\left((\alpha + 4)\hat{i} + 2\hat{j} + 3\hat{k}\right)\cdot\left(8\hat{i} + 8\hat{j} + 4\hat{k}\right)}{\sqrt{64 + 64 + 16}}\right| \Rightarrow \left|\frac{8(\alpha + 4) + 16 + 12}{12}\right| = 9\)",
    r"\(\therefore \alpha = 6\)"))

at(17)

q(25, "Binomial Theorem",
  p(r"The number of rational terms in the binomial expansion of \(\left(4^{\frac{1}{4}} + 5^{\frac{1}{6}}\right)^{120}\) is –"),
  [],
  {"value": 21, "tolerance": 0},
  p(r"General term of \(\left(2^{\frac{1}{2}} + 5^{\frac{1}{6}}\right)^{120}\) is",
    r"given by \(T_{r+1} = {}^{120}C_r\left(2^{\frac{1}{2}}\right)^{120 - r}\left(5^{\frac{1}{6}}\right)^r\)",
    "For integral term, r should be a multiple of 6",
    r"i.e \(r \in \{0, 6, 12, 18, \ldots, 120\}\)",
    r"\(\therefore\) 21 integral terms are there in the expansion \(\left(2^{\frac{1}{2}} + 5^{\frac{1}{6}}\right)^{20}\)"),
  note="The printed working writes the exponent as 20 in its last line instead of 120; the answer 21 is correct.")

q(26, "Three Dimensional Geometry",
  p(r"Let P be a plane passing through the points (1, 0, 1), (1, -2, 1) and (0, 1, -2). Let a vector \(\vec{a} = \alpha\hat{i} + \beta\hat{j} + \gamma\hat{k}\) be such that \(\vec{a}\) is parallel to the plane P, perpendicular to \((\hat{i} + 2\hat{j} + 3\hat{k})\) and \(\vec{a}\cdot(\hat{i} + \hat{j} + 2\hat{k}) = 2\), then \((\alpha - \beta + \gamma)^2\) equals –"),
  [],
  {"value": 81, "tolerance": 0},
  p(r"Equation of plane P is",
    r"\(\begin{vmatrix} x - 1 & y - 0 & z - 1 \\ 0 & -2 & 0 \\ -1 & 1 & -3 \end{vmatrix} = 0\)",
    r"\(\Rightarrow -3(x + 1) + (z - 1) = 0\)",
    r"\(\Rightarrow 3x - z - 2 = 0\)",
    r"Normal vector to the plane P is \(\vec{n} = 3\hat{i} - \hat{k}\).",
    r"Now \(\vec{a} = \alpha\hat{i} + \beta\hat{j} + \gamma\hat{k}\) is perpendicular to \(\vec{n}\)",
    r"\(\Rightarrow \vec{a}\cdot\vec{n} = 0\)",
    r"\(\Rightarrow 3\alpha - \gamma = 0\) ......(1)",
    r"also \(\vec{a}\) is perpendicular to \(\vec{b} = \hat{i} + 2\hat{j} + 3\hat{k}\)",
    r"\(\Rightarrow \vec{a}\cdot\vec{b} = 0\)",
    r"\(\Rightarrow \alpha + 2\beta + 3\gamma = 0\) ......(2)",
    r"and \(\vec{a}\cdot(\hat{i} + \hat{j} + 2\hat{k}) = 2 \Rightarrow \alpha + \beta + 2\gamma = 2\) ......(3)",
    "by solving (1), (2) and (3)",
    r"\(\alpha = 1,\ \beta = -5,\ \gamma = 3 \Rightarrow (\alpha - \beta + \gamma)^2 = 81\)"))

at(18)

q(27, "Determinants",
  p(r"Let a, b, c, d be in arithmetic progression with common difference \(\lambda\). If \(\begin{vmatrix} x + a - c & x + b & x + a \\ x - 1 & x + c & x + b \\ x - b + d & x + d & x + c \end{vmatrix} = 2\), then value of \(\lambda^2\) is equal to -"),
  [],
  {"value": 1, "tolerance": 0},
  p(r"\(\begin{vmatrix} x + a - c & x + b & x + a \\ x - 1 & x + c & x + b \\ x - b + d & x + d & x + c \end{vmatrix} = 2\)",
    r"\(\Rightarrow \begin{vmatrix} x - 2\lambda & x + b & x + a \\ x - 1 & x + c & x + b \\ x + 2\lambda & x + d & x + c \end{vmatrix} = 2\) (\(\because c - a = 2\lambda = d - b\))",
    r"\(R_2 \to R_2 - R_1\) &amp; \(R_3 \to R_3 - R_2\)",
    r"\(\Rightarrow \begin{vmatrix} x - 2\lambda & x + b & x + a \\ -1 + 2\lambda & \lambda & \lambda \\ 2\lambda + 1 & \lambda & \lambda \end{vmatrix} = 2\)",
    r"\(R_3 \to R_3 - R_2\)",
    r"\(\Rightarrow \begin{vmatrix} x - 2\lambda & x + b & x + a \\ 2\lambda - 1 & \lambda & \lambda \\ 2 & 0 & 0 \end{vmatrix} = 2 \Rightarrow 2\lambda(x + b - x - a) = 2 \Rightarrow \lambda^2 = 1\)"))

at(19)

q(28, "Application of Integrals",
  p(r"Let T be the tangent to the ellipse E : \(x^2 + 4y^2 = 5\) at the point P(1, 1). If the area of the region bounded by the tangent T, ellipse E, lines \(x = 1\) and \(x = \sqrt{5}\) is \(\alpha\sqrt{5} + \beta + \gamma\cos^{-1}\left(\frac{1}{\sqrt{5}}\right)\), then \(|\alpha + \beta + \gamma|\) is equal to"),
  [],
  {"value": 1.25, "tolerance": 0},
  p(img(28, 19, (180, 435, 810, 825), "Ellipse x squared plus 4y squared equals 5 centred at the origin, with the tangent T at P(1, 1) sloping down to the right. The vertical lines x = 1 through P and x = root 5 through the vertex A on the x-axis bound the region between the tangent and the ellipse; Q is where the tangent meets x = root 5."),
    r"Equation of tangent at P(1, 1) is \(x + 4y = 5\)",
    "Now area bounded by the required region",
    r"\(= \int_1^{\sqrt{5}}\left(\left(\frac{5 - x}{4}\right) - \sqrt{\frac{5 - x^2}{4}}\right)dx\)",
    r"\(= \left.\left(\frac{5}{4}x - \frac{x^2}{8}\right)\right|_1^{\sqrt{5}} - \frac{1}{2}\left.\left[\frac{1}{2}\times\sqrt{5 - x^2} + \frac{5}{2}\sin^{-1}\frac{x}{\sqrt{5}}\right]\right|_1^{\sqrt{5}}\)",
    r"\(= \left(\frac{5\sqrt{5}}{4} - \frac{5}{8}\right) - \left(\frac{5}{4} - \frac{1}{8}\right) - \frac{1}{2}\left[\left(0 + \frac{5\pi}{4}\right)\right] - \left(1 + \frac{5}{2}\sin^{-1}\frac{1}{\sqrt{5}}\right)\)",
    r"\(= \frac{5}{4}(\sqrt{5} - 1) - \frac{1}{2} - \frac{5\pi}{8} + \frac{1}{2} + \frac{5}{4}\sin^{-1}\frac{1}{\sqrt{5}}\)",
    r"\(= \frac{5\sqrt{5}}{4} - \frac{5}{4} - \frac{5}{4}\cos^{-1}\frac{1}{\sqrt{5}} \Rightarrow \alpha = \frac{5}{4},\ \beta = -\frac{5}{4}\) and \(\gamma = -\frac{5}{4}\)",
    r"\(\Rightarrow |\alpha + \beta + \gamma| = \frac{5}{4}\)"),
  note="The printed working's middle steps contain small slips in the bracketing and in the term \\(\\sqrt{5 - x^2}\\) (the factor \\(x\\) is missing); the final values and the answer 1.25 are correct.")

at(20)

q(29, "Conic Sections",
  p(r"Let \(y = mx + c\), \(m \gt 0\) be the focal chord of \(y^2 = -64x\), which is tangent to \((x + 10)^2 + y^2 = 4\). Then, the value of \(4\sqrt{2}\,(m + c)\) is equal to –"),
  [],
  {"value": 34, "tolerance": 0},
  None,
  note="The solution printed in the PDF for this question is a repeat of the working of Q10 (the determinant question) and does not belong here, so no solution is given. The answer 34 is as printed and checks: the focus is (-16, 0), so \\(c = 16m\\), tangency to the circle gives \\(m^2 = \\frac{1}{8}\\), and \\(4\\sqrt{2}(m + c) = 34\\).")

q(30, "Limits and Derivatives",
  p(r"If the value \(\lim_{x \to 0}\left(2 - \cos x\sqrt{\cos 2x}\right)^{\left(\frac{x + 2}{x^2}\right)}\) is equal to \(e^a\), then a is equal to"),
  [],
  {"value": 3, "tolerance": 0},
  p(r"\(\lim_{x \to 0}\left(2 - \cos x\sqrt{\cos 2x}\right)^{\left(\frac{x + 2}{x^2}\right)} = e^{\lim_{x \to 0}\frac{\left(1 - \cos x\sqrt{\cos 2x}\right)(x + 2)}{x^2}}\)",
    r"\(= e^{\lim_{x \to 0}\frac{\left(1 - \cos^2 x\cdot\cos 2x\right)(x + 2)}{x^2\left(1 + \cos x\sqrt{\cos 2x}\right)}} = e^{\lim_{x \to 0}\frac{\left(1 - (1 - \sin^2 x)(1 - 2\sin^2 x)\right)(x + 2)}{x^2\left(1 + \cos x\sqrt{\cos 2x}\right)}}\)",
    r"\(= e^{\lim_{x \to 0}\frac{\left(3\sin^2 x - 2\sin^4 x\right)(x + 2)}{x^2\left(1 + \cos x\sqrt{\cos 2x}\right)}}\)",
    r"\(= e^{\lim_{x \to 0}\frac{\sin^2 x}{x^2}\frac{\left(3 - 2\sin^2 x\right)(x + 2)}{\left(1 + \cos x\sqrt{\cos 2x}\right)}}\)",
    r"\(= e^{\frac{3 \times 2}{1 + 1}}\)",
    r"\(= e^3\)",
    r"\(\therefore a = 3\)"))

paper.save()
