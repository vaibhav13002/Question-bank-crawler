"""8 Apr 2023 Shift 2, Maths (Q1-Q30), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2023-04-08-s2-mat")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(1, "Vector Algebra",
  p(r"The area of the quadrilateral ABCD with vertices A (2, 1, 1), B(1, 2, 5), C (\(-2, -3, 5\)) and D(1, \(-6, -7\)) is equal to"),
  opts(r"\(8\sqrt{38}\)", "48", "54", r"\(9\sqrt{38}\)"),
  ["A"],
  p(r"\(\overrightarrow{AC} = -4\hat{i} - 4\hat{j} + 4\hat{k}\)",
    r"\(\overrightarrow{BD} = -0\hat{i} - 8\hat{j} + 12\hat{k}\)",
    r"Area \(= \frac{1}{2}|\overrightarrow{AC} \times \overrightarrow{BD}| = \frac{1}{2} \times 4 \times 4\sqrt{5^2 + 3^2 + 2^2}\)",
    r"Area \(= 8\sqrt{38}\)"),
  note="The printed working writes BD = -0i - 8j + 12k; from the given points BD = 0i - 8j - 12k (the sign of the k term is a typo). The cross product magnitude and the answer are unaffected.")

q(2, "Trigonometric Functions",
  p(r"The value of \(36\left(4\cos^2 9^{\circ} - 1\right)\left(4\cos^2 27^{\circ} - 1\right)\left(4\cos^2 81^{\circ} - 1\right)\left(4\cos^2 243^{\circ} - 1\right)\) is"),
  opts("27", "18", "54", "36"),
  ["D"],
  p(r"\(36\left(4\cos^2 9^{\circ} - 1\right)\left(4\sin^2 9^{\circ} - 1\right)\left(4\cos^2 27^{\circ} - 1\right)\left(4\sin^2 27^{\circ} - 1\right)\)",
    r"\(36\left[\left(16\sin^2 9^{\circ}\cos^2 9^{\circ} - 4 + 1\right)\left(16\sin^2 27^{\circ}\cos^2 27^{\circ} - 4 + 1\right)\right]\)",
    r"\(36\left[\left(4\sin^2 18^{\circ} - 3\right)\left(4\sin^2 54^{\circ} - 3\right)\right]\)",
    r"\(36\left[4\left(\frac{\sqrt{5} - 1}{4}\right)^2 - 3\right]\left[4\left(\frac{\sqrt{5} + 1}{4}\right)^2 - 3\right]\)",
    r"\(36\left(\frac{6 - 2\sqrt{5} - 12}{4}\right)\left(\frac{6 + 2\sqrt{5} - 12}{4}\right)\)",
    r"\(9\left(-3 - \sqrt{5}\right)\left(-3 + \sqrt{5}\right)\)",
    r"\(9(9 - 5) = 36\)"))

q(3, "Complex Numbers and Quadratic Equations",
  p(r"Let \(A = \left\{\theta \in (0, 2\pi) : \frac{1 + 2i\sin\theta}{1 - i\sin\theta} \text{ is purely imaginary}\right\}\). The sum of elements in \(A\) is"),
  opts(r"\(\pi\)", r"\(2\pi\)", r"\(3\pi\)", r"\(4\pi\)"),
  ["D"],
  p(r"\(\text{Re}\left(\frac{1 + 2i\sin\theta}{1 - i\sin\theta} \times \frac{1 + i\sin\theta}{1 + \sin\theta}\right) = 0\)",
    r"\(1 - 2\sin^2\theta = 0\)",
    r"\(\sin\theta = \pm\frac{1}{\sqrt{2}}\)",
    r"\(\theta = \frac{\pi}{4}, \frac{3\pi}{4}, \frac{5\pi}{4}, \frac{7\pi}{4}\)",
    r"Sum is \(4\pi\)"))

at(3)

q(4, "Probability",
  p(r"If the probability that the random variable \(X\) take values \(x\) is given by \(P(X = x) = k(x + 1)3^{-x}\), \(x = 0, 1, 2, 3, \ldots\), where \(k\) is a constant, then \(P(X \ge 2)\) is"),
  opts(r"\(\frac{20}{27}\)", r"\(\frac{7}{18}\)", r"\(\frac{7}{27}\)", r"\(\frac{11}{18}\)"),
  ["C"],
  p(r"\(P(x = 0) + P(x = 1) + P(x = 2) + P(x = 3) + \ldots = 1\)",
    r"\(\frac{K}{3^0} + \frac{2K}{3^1} + \frac{3K}{3^2} + \frac{4K}{3^3} + \ldots\infty = 1\)",
    r"\(K\left(1 + \frac{2}{3} + \frac{3}{3^2} + \frac{4}{3^3} + \ldots\infty\right) = 1\)",
    r"Now",
    r"Let \(S = 1 + \frac{2}{3} + \frac{3}{3^2} + \frac{4}{3^3} + \ldots\infty\)",
    r"\(\frac{S}{3} = 0 + \frac{1}{3} + \frac{2}{3^2} + \frac{3}{3^3} + \ldots\infty\)",
    r"\(\frac{2S}{3} = 1 + \frac{1}{3} + \frac{1}{3^2} + \frac{1}{3^3} + \ldots\infty\)",
    r"\(= \frac{1}{1 - \frac{1}{3}}\)",
    r"\(S = \frac{3}{2} \times \frac{3}{2} = \frac{9}{4}\)",
    r"Now \(K \cdot \frac{9}{4} = 1\)",
    r"\(K = \frac{4}{9}\)",
    r"Now \(P(x \ge 2) = P(2) + P(3) + \ldots\infty\)",
    r"\(= 1 - P(0) - P(1)\)",
    r"\(= 1 - \left(\frac{K}{1} + \frac{2K}{3}\right) = 1 - \frac{5K}{3}\)",
    r"\(1 - \frac{20}{27} = \frac{7}{27}\)"))

q(5, "Three Dimensional Geometry",
  p(r"For \(a, b \in Z\) and \(a - b \le 10\), let the angle between the plane \(P : ax + y - z = b\) and the line \(l : x - 1 = a - y = z + 1\) be \(\cos^{-1}\left(\frac{1}{3}\right)\). If the distance of the point \((6, -6, 4)\) from the plane \(P\) is \(3\sqrt{6}\), then \(a^4 + b^2\) is equal to"),
  opts("32", "25", "48", "85"),
  ["A"],
  p(r"\(ax + y - z = b\)",
    r"\(\frac{x - 1}{1} = \frac{y - a}{-1} = \frac{z + 1}{1}\)",
    r"\(\vec{n} = a\hat{i} + \hat{j} + \hat{k}\)",
    r"\(\vec{p} = \hat{i} - \hat{j} + \hat{k}\)",
    r"\(\sin\theta = \left|\frac{\vec{n} \cdot \vec{p}}{|\vec{n}||\vec{p}|}\right|\)",
    r"\(\left|\frac{a - 1 - 1}{\sqrt{a^2 + 2}\sqrt{3}}\right| = \frac{2\sqrt{2}}{3}\)",
    r"\(3(a - 2)^2 = 8 \times 3(a^2 + 2)\)",
    r"\(5a^2 + 12a + 4 = 0 \Rightarrow (5a + 2)(a + 2) = 0\)",
    r"\(a = -2\)  &  \(a = -2/5\) (reject)",
    r"\(a = -2, \ a - b \le 10\)",
    r"\(b \ge -8\)",
    r"Now distance of given point from the plane",
    r"\(-2x + y - z = b\)",
    r"\(2x - y + z + b = 0\)",
    r"\(\frac{12 + 6 + 4 + b}{\sqrt{6}} = \pm 3\sqrt{6}\)",
    r"\(b + 22 = \pm 18\)",
    r"\(b = -4\) and \(b = -40\) (Reject)",
    r"\(a^4 + b^2 = 16 + 16 = 32\)"),
  note="The printed working takes the plane's normal as a i + j + k (it is a i + j - k, and the next line uses -1 correctly) and writes 3(a-2)^2 = 8 x 3(a^2+2) where 8(a^2+2) is meant; the following quadratic is correct and the answer is unaffected.")

at(4)

q(6, "Sequences and Series",
  p(r"Let \(a_n\) be the \(n^{th}\) term of the series \(5 + 8 + 14 + 23 + 35 + 50 + \ldots\). And \(S_n = \sum_{k=1}^{n} a_k\). Then \(S_{30} - a_{40}\) is equal to"),
  opts("11280", "11290", "11310", "11260"),
  ["B"],
  p(r"\(S_n = 5 + 8 + 14 + 23 + 35 + \ldots\ldots + a_{n-1} + a_n\)",
    r"\(S_n = 5 + 8 + 14 + 23\)",
    r"\(a_n = 5 + 3 + 6 + 9 + 12 + \ldots\ldots\)",
    r"\(a_n = 5 + \frac{n - 1}{2}\left[6 + (n - 2)3\right]\)",
    r"\(a_n + 5 + a_n = 5 + \left(\frac{n - 1}{2}\right)(3x) = \frac{3}{2}x(x - 1) + 5\)",
    r"\(a_n = \frac{3x^2}{2} - \frac{3x}{2} + 5\)",
    r"\(a_{40} = 3 \times \frac{40^2}{2} - 3 \times \frac{40}{2} + 5\)",
    r"\(= 2400 - 60 + 5 = 2345\)",
    r"\(a_{30} = \frac{3}{2} \times \frac{30 \times 31 \times 61}{2} 6 - \frac{3}{2}\frac{30 \times 31}{2} + 5 \times 30\)",
    r"\(= \frac{30 \times 30 \times 31}{2}\frac{6}{6} - \frac{1}{2} + 150\)",
    r"\(= 13635\)",
    r"\(S_{30} - a_{40} = 11290\)",
    r"\(a_n = \frac{3}{2}n(n - 1) + 5\)",
    r"\(S_n = \frac{3}{2} \times \frac{1}{3}n(n - 1)(n + 1) + 5n\)",
    r"\(S_{30} - a_{40} = \frac{1}{2} \times 30 \times 29 \times 31 + 150 - \frac{3}{2} \times 40 \times 39 - 5\)",
    r"\(= 11290\)"),
  note="The first part of the printed working is garbled (x used for n, S30 written as a30 and a40 as q40, a misprinted fraction); typed as printed. The second part (a_n = 3n(n-1)/2 + 5, S_n = n(n-1)(n+1)/2 + 5n) gives S30 - a40 = 11290, the key.")

at(5)

q(7, "Relations and Functions",
  p(r"Let \(A = \{1, 2, 3, 4, 5, 6, 7\}\). Then the relation \(R = \{(x, y) \in A \times A : x + y = 7\}\) is"),
  opts("reflexive but neither symmetric nor transitive",
       "transitive but neither symmetric nor reflexive",
       "symmetric but neither reflexive nor transitive",
       "an equivalence relation"),
  ["C"],
  p(r"Reflexive :- \(xRx \Rightarrow x + x = 7\). \(\Rightarrow x \notin A\), \(R\) is not reflexive.",
    r"Symmetric :- \(xRy \Rightarrow x + y = 7 \Rightarrow y + x = 7 \Rightarrow yRx \Rightarrow R\) is symmetric",
    r"Transitive :- \(1R6\) & \(6R1\) but 1 is not related to 1 so not transitive"))

q(8, "Binomial Theorem",
  p(r"The absolute difference of the coefficients of \(x^{10}\) and \(x^7\) in the expansion of \(\left(2x^2 + \frac{1}{2x}\right)^{11}\) is equal to"),
  opts(r"\(10^3 - 10\)", r"\(13^3 - 13\)", r"\(11^3 - 11\)", r"\(12^3 - 12\)"),
  ["D"],
  p(r"\(T_{r+1} = {}^{11}C_r(2x^2)^{11-r}(2x)^{-r}\)",
    r"for coeff. \(x^7\) put \(22 - 2r - r = 7\)",
    r"\(r = 5\)",
    r"and for coeff \(x^{10}\) put \(22 - 3r = 10\)",
    r"\(r = 4\)",
    r"abs. diff. \(= \left|{}^{11}C_5 \cdot \frac{2^6}{2^5} - {}^{11}C_4 \cdot \frac{2^7}{2^4}\right|\)",
    r"\(|924 - 2640| = 1716 = 12^3 - 12\)"))

at(6)

q(9, "Integrals",
  p(r"The integral \(\int\left(\left(\frac{x}{2}\right)^x + \left(\frac{2}{x}\right)^x\right)\log_2 x\, dx\) is equal to"),
  opts(r"\(\left(\frac{x}{2}\right)^x - \left(\frac{2}{x}\right)^x + C\)",
       r"\(\left(\frac{x}{2}\right)^x \log_2\left(\frac{2}{x}\right)^x + C\)",
       r"\(\left(\frac{x}{2}\right)^x + \left(\frac{2}{x}\right)^x\)",
       r"\(\left(\frac{x}{2}\right)^x \log_2\left(\frac{x}{2}\right)^x\)"),
  ["A", "B", "C", "D"],
  p(r"\(\frac{d}{dx}\left[\left(\frac{x}{2}\right)^x - \left(\frac{2}{x}\right)^x\right] = \left(\frac{x}{2}\right)^x\left(\ln\frac{x}{2} + 1\right) - \left(\frac{2}{x}\right)^x\left(\ln\frac{2}{x} - 1\right) = \left[\left(\frac{x}{2}\right)^x + \left(\frac{2}{x}\right)^x\right]\ln\frac{ex}{2}\)",
    r"This is not \(\left[\left(\frac{x}{2}\right)^x + \left(\frac{2}{x}\right)^x\right]\log_2 x\), and options (2), (3), (4) do not differentiate to it either, so no option is correct."),
  status="BONUS",
  key="Bonus on review (NTA key: option 1, Resonance: Bonus)",
  note="Option 1 differentiates to ((x/2)^x + (2/x)^x) ln(ex/2), not ((x/2)^x + (2/x)^x) log2 x, and no other option works (checked numerically), so no option is correct as printed. A short working showing this has been added.")

q(10, "Matrices",
  p(r"If \(A = \begin{bmatrix} 1 & 5 \\ \lambda & 10 \end{bmatrix}\), \(A^{-1} = \alpha A + \beta I\) and \(\alpha + \beta = -2\), then \(4\alpha^2 + \beta^2 + \lambda^2\) is equal to :"),
  opts("10", "19", "14", "12"),
  ["C"],
  p(r"\(A = \begin{bmatrix} 1 & 5 \\ \lambda & 10 \end{bmatrix}\)",
    r"Characteristic Equation: \(A^2 - 11A + (10 - 5\lambda)I = 0\)",
    r"given \(A^{-1} = \alpha A + \beta I\)",
    r"\(\alpha A^2 + \beta A - I = 0\)",
    r"\(A^2 - 11A + (10 - 5\lambda)I = 0\)",
    r"\(\frac{\alpha}{1} = \frac{\beta}{-11} = \frac{+1}{5\lambda - 10} = K\) (let)",
    r"\(\alpha + \beta = -2\)",
    r"\(K - 11K = -2\)",
    r"\(K = \frac{1}{5}\)",
    r"\(\alpha = \frac{1}{5}\)",
    r"\(\beta = \frac{-11}{5}\)",
    r"\(5\lambda - 10 = 5\)",
    r"\(\lambda = 3\)",
    r"\(4\alpha^2 + \beta^2 + \lambda^2\)",
    r"\(= 4 \times \frac{1}{25} + \frac{121}{25} + 9 = 14\)"))

q(11, "Sets",
  p(r"The negation of \((p \wedge (\sim q)) \vee (\sim p)\) is equivalent to"),
  opts(r"\(p \vee (q \vee (\sim p))\)", r"\(p \wedge q\)", r"\(p \wedge (q \wedge (\sim p))\)", r"\(p \wedge (\sim p)\)"),
  ["B"],
  p(r"\(\sim\left[(p \wedge \sim q) \vee (\sim p)\right]\)",
    r"\(\sim\left[(p \wedge \sim q) \wedge (p)\right]\)",
    r"\((\sim p \vee q) \wedge (p) = (\sim p \wedge p) \vee (q \wedge p)\)",
    r"\(C \vee (p \wedge q) = (p \wedge q)\)"),
  note="The second line of the printed working has the connective between (p and not q) and p as 'and' where 'or' (inside the negation) is meant; the result and answer are unaffected.")

at(7)

q(12, "Limits and Derivatives",
  p(r"If \(\alpha > \beta > 0\) are the roots of the equation \(ax^2 + bx + 1 = 0\), and \(\lim_{x \to \frac{1}{\alpha}}\left(\frac{1 - \cos\left(x^2 + bx + a\right)}{2(1 - \alpha x)^2}\right)^{\frac{1}{2}} = \frac{1}{k}\left(\frac{1}{\beta} - \frac{1}{\alpha}\right)\), then \(k\) is equal to"),
  opts(r"\(2\alpha\)", r"\(2\beta\)", r"\(\beta\)", r"\(\alpha\)"),
  ["A"],
  p(r"Equation whose roots are \(\frac{1}{\alpha}, \frac{1}{\beta}\) is \(a + bx + x^2 = \left(x - \frac{1}{\alpha}\right)\left(x - \frac{1}{\beta}\right)\)",
    r"\(\lim_{x \to \frac{1}{\alpha}}\left(\frac{1 - \cos\left(\left(x - \frac{1}{\alpha}\right)\left(x - \frac{1}{\beta}\right)\right)}{2\alpha^2\left(x - \frac{1}{\alpha}\right)^2\left(x - \frac{1}{\beta}\right)^2}\right)^{\frac{1}{2}} \times \left|x - \frac{1}{\beta}\right| = \left(\frac{1}{2 \cdot 2\alpha^2}\right)^{\frac{1}{2}}\left|\left(\frac{1}{\alpha} - \frac{1}{\beta}\right)\right| = \frac{1}{2\alpha}\left(\frac{1}{\beta} - \frac{1}{\alpha}\right)\)"))

q(13, "Permutations and Combinations",
  p(r"If the number of words, with or without meaning, which can be made using all the letters of the word MATHEMATICS in which C and S do not come together, is \((6!)k\), then \(k\) is equal to"),
  opts("1890", "2835", "5670", "945"),
  ["C"],
  p(r"Required no. of ways \(= \frac{11!}{2!\,2!\,2!} - \frac{10!}{2!\,2!\,2!} \times 2!\)",
    r"\(= \frac{9 \times 10!}{8}\)",
    r"now \(\frac{9 \times 10!}{8} = k \times 6!\)",
    r"\(k = 9 \times 9 \times 10 \times 7\)",
    r"\(= 5670\)"))

q(14, "Determinants",
  p(r"Let \(S\) be the set of all values of \(\theta \in [-\pi, \pi]\) for which the system of linear equations",
    r"\(x + y + \sqrt{3}z = 0\)",
    r"\(-x + (\tan\theta)y + \sqrt{7}z = 0\)",
    r"\(x + y + (\tan\theta)z = 0\)",
    r"has non-trivial solution. Then \(\frac{120}{\pi}\sum_{\theta \in S}\theta\) is equal to"),
  opts("20", "30", "10", "10"),
  ["A"],
  p(r"\(\begin{vmatrix} 1 & 1 & \sqrt{3} \\ -1 & \tan\theta & \sqrt{7} \\ 1 & 1 & \tan\theta \end{vmatrix} = 0\)",
    r"\(\tan^2\theta - \sqrt{3} + \sqrt{7} - \sqrt{3}\tan\theta - \sqrt{7} + \tan\theta = 0\)",
    r"\(\tan\theta[\tan\theta + 1] - \sqrt{3}[\tan\theta + 1] = 0\)",
    r"\(\tan\theta = \sqrt{3}, -1\)",
    r"\(\sum\theta = \frac{\pi}{3} + (-\pi) + \frac{\pi}{3} + \left(\frac{\pi}{4}\right) + (+\pi) - \frac{\pi}{4}\)",
    r"\(\sum = \frac{2\pi}{3} + \frac{\pi}{2} = \frac{\pi}{6}\)",
    r"\(\frac{120}{\pi}\sum\theta = \frac{120}{\pi} \times \frac{\pi}{6} = 20\)"),
  note="The question prints options (3) and (4) both as 10 (kept as printed). The printed list of angles and the sum 2pi/3 + pi/2 = pi/6 are garbled; the correct angles are pi/3, -2pi/3, 3pi/4, -pi/4 with sum pi/6, which gives 20, the key.")

at(8)

q(15, "Three Dimensional Geometry",
  p(r"Let \(P\) be the plane passing through the line \(\frac{x - 1}{1} = \frac{y - 2}{-3} = \frac{z + 5}{7}\) and the point \((2, 4, -3)\). If the image of the point \((-1, 3, 4)\) in the plane \(P\) is \((\alpha, \beta, \lambda)\) then \(\alpha + \beta + \lambda\) is equal to"),
  opts("12", "9", "10", "11"),
  ["C"],
  p(img(15, 8, (180, 780, 470, 1003), "Diagram of the line through A(1, 2, -5) with direction vector P = (1, -3, 7) drawn as a horizontal arrow, the point B(2, 4, -3) above it, and the normal vector n drawn as an arrow pointing up", level=215),
    r"\(\vec{P} = \hat{i} - 3\hat{j} + 7\hat{k}\)",
    r"\(\overrightarrow{AB} = \hat{i} + 2\hat{j} + 2\hat{k}\)",
    r"\(\vec{P} \times \overrightarrow{AB} = -20\hat{i} + 5\hat{j} + 5\hat{k}\)",
    r"\(\vec{n} = 4\hat{i} - \hat{j} - \hat{k}\)",
    r"eq\(^n\) of plane \(\Rightarrow 4(x - 1) + (-1)(y - 2) + (-1)(z + 5) = 0\)",
    r"\(4x - y - z - 7 = 0\)",
    r"Image of \((-1, 3, 4)\) is \((\alpha, \beta, \gamma)\)",
    r"\(\frac{\alpha + 1}{4} = \frac{\beta - 13}{-1} = \frac{\gamma - 4}{-1} = \frac{-2(-4 - 3 - 4 - 7)}{16 + 1 + 1} = 2\)",
    r"\(\alpha = 7, \quad \beta = 1, \quad \gamma = 2\)",
    r"\(\alpha + \beta + \gamma = 10\)"),
  note="The printed working writes beta - 13 where beta - 3 is meant (the values alpha = 7, beta = 1, gamma = 2 and the answer are unaffected).")

at(9)

q(16, "Conic Sections",
  p(r"Let \(O\) be the origin and \(OP\) and \(OQ\) be the tangents to the circle \(x^2 + y^2 - 6x + 4y + 8 = 0\) at the points \(P\) and \(Q\) on it. If the circumcircle of the triangle \(OPQ\) passes through the point \(\left(\alpha, \frac{1}{2}\right)\) then a value of \(\alpha\) is"),
  opts(r"\(\frac{3}{2}\)", r"\(-\frac{1}{2}\)", "1", r"\(\frac{5}{2}\)"),
  ["D"],
  p(r"Equation of circumcircle whose diametric end point is \((3, -2)\) & \((0, 0)\)",
    r"\(x(x - 3) + y(y + 2) = 0\)",
    r"\(x^2 + y^2 - 3x + 2y = 0\)",
    r"pt \(\left(\alpha, \frac{1}{2}\right)\) is on circle",
    r"\(\alpha^2 + \frac{1}{4} - 3\alpha + 1 = 0\)",
    r"\(\alpha^2 - 3\alpha + \frac{5}{4} = 0\)",
    r"\(4\alpha^2 - 12\alpha + 5 = 0\)",
    r"\(\alpha = \frac{10}{4}, \alpha = \frac{2}{4}\)",
    r"\(\alpha = \frac{5}{2}, \frac{1}{2}\)"))

q(17, "Statistics",
  p(r"Let the mean and variance of 12 observations be \(\frac{9}{2}\) and 4 respectively. Later on, it was observed that two observations were considered as 9 and 10 instead of 7 and 14 respectively. If the correct variance is \(\frac{m}{n}\), where \(m\) and \(n\) are coprime, then \(m + n\) is equal to"),
  opts("316", "317", "314", "315"),
  ["B"],
  p(r"\(\frac{\sum x_i}{12} = \frac{9}{2} \Rightarrow \sum x_i = 54\).",
    r"correct \(\sum x_i = 54 + 7 + 14 - 9 - 10 = 56\).",
    r"correct \(\bar{x}_i = \frac{56}{12} = \frac{14}{3}\)",
    r"\(\sigma^2 = \frac{\sum x_i^2}{12} - \left(\frac{9}{2}\right)^2 = 4\)",
    r"\(\Rightarrow \frac{\sum x^2}{12} = \frac{97}{4} \Rightarrow \sum x_i^2 = 291\)",
    r"corr. \(\sum x_i^2 = 291 + 64 = 355\)",
    r"corr \(\sigma^2 = \frac{\sum x^2}{12} - (\bar{x})^2\)",
    r"\(= \frac{355}{12} - \left(\frac{14}{3}\right)^2\)",
    r"\(= \frac{281}{36} = \frac{m}{n}\)",
    r"\(m + n = 281 + 36 = 317\)"))

at(10)

q(18, "Vector Algebra",
  p(r"Let the vectors \(\vec{u}_1 = \hat{i} + \hat{j} + a\hat{k}\), \(\vec{u}_2 = \hat{i} + b\hat{j} + \hat{k}\) and \(\vec{u}_3 = c\hat{i} + \hat{j} + \hat{k}\) be coplanar. If the vectors \(\vec{v}_1 = (a + b)\hat{i} + c\hat{j} + c\hat{k}\), \(\vec{v}_2 = a\hat{i} + (b + c)\hat{j} + a\hat{k}\) and \(\vec{v}_3 = b\hat{i} + b\hat{j} + (c + a)\hat{k}\) are also coplanar, then \(6(a + b + c)\) is equal to"),
  opts("4", "0", "12", "6"),
  ["C"],
  p(r"\(\begin{vmatrix} 1 & 1 & a \\ 1 & b & 1 \\ c & 1 & 1 \end{vmatrix} = 0\)",
    r"\(a + b + c - 1 - 1 - abc = 0\)",
    r"& \(\begin{vmatrix} a + b & c & c \\ a & b + c & a \\ b & b & a + c \end{vmatrix} = 0\)",
    r"\(R_3 \to R_3 - (R_1 + R_2)\)",
    r"\(\begin{vmatrix} a + b & c & c \\ a & b + c & a \\ -2a & -2c & 0 \end{vmatrix} = 0\)",
    r"\(-2ac^2 - 2a^2c - 2ac(b + c) - 2ac(a + b) = 0\)",
    r"\(ac^2 + a^2c - abc - ac^2 - a^2c - abc = 0\)",
    r"\(-2abc = 0\)",
    r"\(abc = 0\)",
    r"\(2 - a - b - c = 0\)",
    r"\(a + b + c = 12\)   \(6(a + b + c) = 12\)"),
  note="The printed working ends 'a + b + c = 12, 6(a + b + c) = 12'; from 2 - a - b - c = 0 the sum is 2, so 6(a + b + c) = 12, the key. Typed as printed.")

q(19, "Conic Sections",
  p(r"Let \(A(0, 1)\), \(B(1, 1)\) and \(C(1, 0)\) be the mid-points of the sides of a triangle with incentre at the point \(D\). If the focus of the parabola \(y^2 = 4ax\) passing through \(D\) is \((\alpha + \beta\sqrt{2}, 0)\), where \(\alpha\) and \(\beta\) are rational numbers, then \(\frac{\alpha}{\beta^2}\) is equal to"),
  opts("8", "6", r"\(\frac{9}{2}\)", "12"),
  ["A"],
  p(img(19, 11, (225, 195, 680, 490), "Triangle PQR with P(0, 2), Q(0, 0), R(2, 0); the mid-points A(0, 1) on PQ, B(1, 1) on PR and C(1, 0) on QR are marked, with the incentre D(x, y) inside the triangle"),
    r"\(D \equiv \left(\frac{0 + 4 + 0}{4 + 2\sqrt{2}}, \frac{4}{4 + 2\sqrt{2}}\right)\)",
    r"\(D \equiv \left(\frac{2}{2 + \sqrt{2}}, \frac{2}{2 + \sqrt{2}}\right)\)",
    r"\(D \equiv \left(2 - \sqrt{2}, 2 - \sqrt{2}\right)\)",
    r"\(y^2 = 4ax\)",
    r"\(\left(2 - \sqrt{2}\right)^2 = 4a\left(2 - \sqrt{2}\right)\)",
    r"\(a = \frac{2 - \sqrt{2}}{4}\)",
    r"focus \((a, 0)\)",
    r"\(\frac{1}{2} - \frac{1}{4}\sqrt{2} = \alpha + \beta\sqrt{2}\)",
    r"\(\alpha = \frac{1}{2}, b = -\frac{1}{4}\)",
    r"\(\frac{\alpha}{\beta^2} = \frac{\frac{1}{2}}{\frac{1}{16}} = 8\)"))

at(11)

q(20, "Binomial Theorem",
  p(r"\(25^{190} - 19^{190} - 8^{190} + 2^{190}\) is divisible by"),
  opts("34 but not by 14", "neither 14 nor 34", "14 but not by 34", "both 14 and 34"),
  ["A"],
  p(r"\((25^{190} - 19^{190}) - (8^{190} - 2^{190})\) is divisible by 6.",
    r"\((25^{190} - 8^{190}) - (19^{190} - 2^{190})\) is divisible by 17.",
    r"\(25^{190} - 8^{190}\) is not divisible by 7",
    r"but \(19^{190} - 2^{190}\) is divisible by 7",
    r"So, \(25^{190} - 19^{190} - 8^{190} + 2^{190}\) is divisible by 34 but not 14"))

at(12)

q(21, "Differential Equations",
  p(r"Let the solution curve \(x = x(y)\), \(0 \lt y \lt \frac{\pi}{2}\), of the differential equation \(\left(\log_e\cos y\right)^2\cos y\, dx - \left(1 + 3x\log_e(\cos y)\right)\sin y\, dy = 0\) satisfy \(x\left(\frac{\pi}{3}\right) = \frac{1}{2\log_e 2}\). If \(x\left(\frac{\pi}{6}\right) = \frac{1}{\log_e m - \log_e n}\), where \(m\) and \(n\) are coprime, then \(mn\) is equal to"),
  [],
  {"value": 12, "tolerance": 0},
  p(r"\(\frac{dy}{dx} - \frac{3\sin y}{(\ln(\cos y))\cos y}x = \frac{\sin y}{(\ln\cos y)^2\cos y}\)",
    r"I.f. \(= e^{-\int 3\frac{\sin y}{\cos y \cdot \ln\cos y}dy}\)",
    r"\(\ln\cos y = t\)",
    r"\(-\frac{1}{\cos y}\cdot\sin y\, dy = dt\)",
    r"\(= e^{3\int\frac{1}{t}dt} = e^{3\ln t} = t^3 = (\ln\cos y)^3\)",
    r"Sol. \(x \cdot (\ln\cos y)^3 = \int\ln\cos y \cdot\frac{\sin y}{\cos y}dy + C\)",
    r"\(x(\ln\cos y)^3 = -\frac{-(\ln\cos y)^2}{2} + C\)",
    r"\(y = \frac{\pi}{3}, \ x = \frac{1}{2\ln 2}\)",
    r"\(\frac{1}{2\ln 2}\left(\ln\frac{1}{2}\right)^3 = -\frac{\left(\ln\frac{1}{2}\right)^3}{2} + C\)",
    r"\(-\frac{(\ln 2)^2}{2} = -\frac{(\ln 2)^2}{2} + C\)",
    r"\(C = 0\)",
    r"\(x = \frac{1}{2\ln\cos y}\)  \(y = \frac{\pi}{6}\)",
    r"\(x = -\frac{1}{2\ln\frac{\sqrt{3}}{2}}\)",
    r"\(x = \frac{1}{\ln 4 - \ln 3}, \quad m = 4, \quad n = 3, \quad m \cdot n = 12\)"),
  note="The printed working writes dy/dx where dx/dy is meant, and drops a minus sign in 'x = 1/(2 ln cos y)' (it should be x = -1/(2 ln cos y), as in the next line); typed as printed, the answer 12 is unaffected.")

q(22, "Sequences and Series",
  p(r"Let \(0 \lt z \lt y \lt x\) be three real numbers such that \(\frac{1}{x}, \frac{1}{y}, \frac{1}{z}\) are in an arithmetic progression and \(x, \sqrt{2}y, z\) are in a geometric progression. If \(xy + yz + zx = \frac{3}{\sqrt{2}}xyz\), then \(3(x + y + z)^2\) is equal to ______."),
  [],
  {"value": 150, "tolerance": 0},
  p(r"At the same time, \(\frac{2}{y} = \frac{1}{x} + \frac{1}{z}\) ......(1)",
    r"\(\frac{1}{x} + \frac{1}{y} + \frac{1}{z} = \frac{3}{\sqrt{2}} \Rightarrow \frac{3}{y} = \frac{3}{\sqrt{2}}\)",
    r"\(y = \sqrt{2}\) ......(2)",
    r"\(x, \sqrt{2}y, z\) are in G.P.",
    r"\(2y^2 = xz\)",
    r"\(xz = 4\) ........(3)",
    r"from (1) \(x + z = \sqrt{2}\,xz\)",
    r"\(x + z = 4\sqrt{2}\)",
    r"now \(3(x + y + z)^2 = 3\left(4\sqrt{2} + \sqrt{2}\right)^2 = 150\)"))

at(13)

q(23, "Continuity and Differentiability",
  p(r"Let \(k\) and \(m\) be positive real numbers such that the function \(f(x) = \begin{cases} 3x^2 + k\sqrt{x + 1}, & 0 \lt x \lt 1 \\ mx^2 + k^2, & x \ge 1 \end{cases}\) is differentiable for all \(x > 0\). Then \(\frac{8f'(8)}{f'\left(\frac{1}{8}\right)}\) is equal to ______."),
  [],
  {"value": 309, "tolerance": 0},
  p(r"\(f(1^-) = f(1) = f(1^+)\)",
    r"\(3 + k\sqrt{2} = m + k^2\)  ---------(1)",
    r"\(f'(1^-) = f'(1^+)\)",
    r"\(6 + \frac{k}{2\sqrt{2}} = 2m\)  ----------(2)",
    r"from (1) & (2)",
    r"\(3 + k\sqrt{2} = 3 + \frac{k}{4\sqrt{2}} + k^2 \quad \Rightarrow \quad k^2 + k\left(\frac{1}{4\sqrt{2}} - \sqrt{2}\right) = 0\)",
    r"\(k = 0, \ k = \frac{7}{4\sqrt{2}} \Rightarrow\) If \(k = \frac{7}{4\sqrt{2}}\), \(m = 3 + \frac{7}{32} = \frac{103}{32}\)",
    r"\(f'(x) = \begin{cases} 6x + \frac{k}{2\sqrt{x + 1}} \\ 2mx \end{cases}\)",
    r"\(f'(8) = \frac{103}{2}\)",
    r"\(f'\left(\frac{1}{8}\right) = \frac{6}{8} + \frac{k \cdot 2\sqrt{2}}{2 \cdot 3} = \frac{3}{4} + \frac{\sqrt{2}k}{3} = \frac{4}{3}\)  now  \(\frac{8 \cdot f'(8)}{f'\left(\frac{1}{8}\right)} = 309\)"),
  note="Printed with the lower limit of the first branch as 'theta < x < 1'; typed as 0 < x < 1.")

q(24, "Relations and Functions",
  p(r"If domain of the function \(\log_e\left(\frac{6x^2 + 5x + 1}{2x - 1}\right) + \cos^{-1}\left(\frac{2x^2 - 3x + 4}{3x - 5}\right)\) is \((\alpha, \beta) \cup (\gamma, \delta]\), then \(18\left(\alpha^2 + \beta^2 + \gamma^2 + \delta^2\right)\) is equal to ______."),
  [],
  {"value": 20, "tolerance": 0},
  p(r"\(\frac{6x^2 + 5x + 1}{2x - 1} > 0\) & \(-1 \le \frac{2x^2 - 3x + 4}{3x - 5} \le 1\)",
    r"\(\frac{(3x + 1)(2x + 1)}{2x - 1} > 0\) & \(\frac{2x^2 - 6x + 9}{3x - 5} \le 0\) & \(\frac{2x^2 - 1}{3x - 5} \ge 0\)",
    img(24, 14, (190, 255, 835, 605), "Four number lines marking the solution sets of the three inequalities (critical points -1/2, -1/3, 1/2 for the first; 5/3 for the second; -1/sqrt2, 1/sqrt2, 5/3 for the third), with the intervals (-1/2, -1/3) and (1/2, 1/sqrt2] common to all"),
    r"Common \(\left(-\frac{1}{2}, -\frac{1}{3}\right) \cup \left(\frac{1}{2}, \frac{1}{\sqrt{2}}\right]\)",
    r"\((\alpha, \beta) \cup (\gamma, \delta]\)",
    r"\(18\left(\alpha^2 + \beta^2 + \gamma^2 + \delta^2\right) = \left(\frac{1}{4} + \frac{1}{9} + \frac{1}{4} + \frac{1}{2}\right)18 = \frac{10}{9} \times 18 = 20\)"))

at(14)

q(25, "Integrals",
  p(r"Let \([t]\) denote the greatest integer function. If \(\int_0^{2.4}\left[x^2\right]dx = \alpha + \beta\sqrt{2} + \gamma\sqrt{3} + \delta\sqrt{5}\), then \(\alpha + \beta + \gamma + \delta\) is equal to ______."),
  [],
  {"value": 6, "tolerance": 0},
  p(r"\(= \int_0^1 0\,dx + \int_1^{\sqrt{2}} 1\,dx + \int_{\sqrt{2}}^{\sqrt{3}} 2\,dx + \int_{\sqrt{3}}^2 3\,dx + \int_2^{\sqrt{5}} 4\,dx + \int_{\sqrt{5}}^{2.4} 5\,dx\)",
    r"\(= (x)_1^{\sqrt{2}} + 2(x)_{\sqrt{2}}^{\sqrt{3}} + 3(x)_{\sqrt{3}}^2 + 4(x)_2^{\sqrt{5}} + 5(x)_{\sqrt{5}}^{2.4}\)",
    r"\(= \left(\sqrt{2} - 1\right) + 2\left(\sqrt{3} - \sqrt{2}\right) + 3\left(2 - \sqrt{3}\right) + 4\left(\sqrt{5} - 2\right) + 5\left(2.4 - \sqrt{5}\right)\)",
    r"\(= -1 - \sqrt{2} - \sqrt{3} - 2 + 12 - \sqrt{5}\)",
    r"\(= 9 - \sqrt{2} - \sqrt{3} - \sqrt{5}\)",
    r"\(= \alpha = 9, \beta = -1, \gamma = -1, \delta = -1\)",
    r"\(= \alpha + \beta + \gamma + \delta = 6\)"))

q(26, "Three Dimensional Geometry",
  p(r"Let \(P_1\) be the plane \(3x - y - 7z = 11\) and \(P_2\) be the plane passing through the points \((2, -1, 0)\), \((2, 0, -1)\), and \((5, 1, 1)\). If the foot of the perpendicular drawn from the point \((7, 4, -1)\) on the line of intersection of the planes \(P_1\) and \(P_2\) is \((\alpha, \beta, \gamma)\), then \(\alpha + \beta + \gamma\) is equal to ______."),
  [],
  {"value": 11, "tolerance": 0},
  p(r"\(P_1 : 3x - y - 7z = 11\)",
    r"\(P_2 : \begin{vmatrix} x - 2 & y + 1 & z \\ 0 & 1 & -1 \\ 3 & +2 & 1 \end{vmatrix} = 0\)",
    r"\((x - 2) - (y + 1)(+3) + z(+3) = 0\)",
    r"\(P_2 : x - y - z - 3\)",
    r"\(\vec{P} = \vec{n}_1 \times \vec{n}_2\)",
    r"\(\vec{n}_1 = 3\hat{i} - \hat{j} - 7\hat{k}\)",
    r"\(\vec{n}_2 = \hat{i} - \hat{j} - \hat{k}\)",
    r"\(\vec{n}_1 \times \vec{n}_2 = -6\hat{i} - 4\hat{j} - 2\hat{k}\)",
    r"\(\vec{P} = 3\hat{i} + 2\hat{j} + \hat{k}\)  common point on the planes",
    r"Put \(z = 0\)",
    r"\(3x - y = 11\)",
    r"\(x - y = 3\)",
    r"\(x = 4, \ y = 1, \ z = 0\)",
    r"Line is \(\frac{x - 4}{3} = \frac{y - 1}{2} = \frac{z - 0}{1}\)",
    r"Let point on this line \(\equiv (3\lambda + 4, 2\lambda + 1, \lambda) \equiv N\)",
    r"given point is \(A \equiv (7, 4, -1)\)",
    r"\(\overrightarrow{AN} = (3\lambda - 3)\hat{i} + (2\lambda - 3)\hat{j} + (\lambda + 1)\hat{k} = 0\)",
    r"\(\overrightarrow{AN} \cdot \vec{P} = 0\)",
    r"\(3(3\lambda - 3) + 2(2\lambda - 3) + 1(\lambda + 1) = 0\)",
    r"\(14\lambda - 14 = 0\)   \(N \equiv (7, 3, 1)\)",
    r"\(\lambda = 1\)   \((\alpha, \beta, \gamma)\)",
    r"\(\alpha + \beta + \gamma = 11\)"),
  note="The printed working has sign slips in the expansion of the P2 determinant; the plane x - y - z - 3 = 0, N(7, 3, 1) and the answer are correct.")

at(15)

q(27, "Conic Sections",
  p(r"The ordinates of the points \(P\) and \(Q\) on the parabola with focus \((3, 0)\) and directrix \(x = -3\) are in the ratio 3 : 1. If \(R(\alpha, \beta)\) is the point of intersection of the tangents to the parabola at \(P\) and \(Q\), then \(\frac{\beta^2}{\alpha}\) is equal to ______."),
  [],
  {"value": 16, "tolerance": 0},
  p(r"Parabola is \(y^2 = 12x\)",
    img(27, 16, (222, 195, 480, 465), "Parabola y^2 = 12x opening to the right with points P and Q on its upper branch and the two tangents at P and Q meeting at the point R(alpha, beta) above the curve"),
    r"\(a = 3\)",
    r"\(P(at_1^2, 2at_1)\),  \(Q(at_2^2, 2at_2)\)  \(\alpha = at_1t_2\) and \(\beta = a(t_1 + t_2)\)",
    r"\(2at_2 = 3.2at_1\)",
    r"\(t_2 = 3t_1\)",
    r"\(\frac{\beta^2}{\alpha} = \frac{a^2(t_1 + t_2)^2}{at_1t_2} = \frac{a\left(16t_1^2\right)}{3t_1^2} = 16\)"))

at(16)

q(28, "Complex Numbers and Quadratic Equations",
  p(r"Let \(m\) and \(n\) be the numbers of real roots of the quadratic equations \(x^2 - 12x + [x] + 31 = 0\) and \(x^2 - 5|x + 2| - 4 = 0\) respectively, where \([x]\) denotes the greatest integer \(\le x\). Then \(m^2 + mn + n^2\) is equal to ______."),
  [],
  {"value": 9, "tolerance": 0},
  p(r"\(x^2 - 12x + 35 = 4 - [x]\)",
    r"\((x - 5)(x - 7) = 4 - [x]\)",
    img(28, 16, (170, 905, 500, 1050), "Graph of the parabola y = (x - 5)(x - 7) with the step function 4 - [x] drawn as short red horizontal segments over the intervals between 3 and 7; the parabola does not meet any segment"),
    r"No solution so \(m = 0\)",
    r"\(\frac{x^2 - 4}{5} = |x + 2|\)",
    img(28, 16, (170, 1175, 480, 1315), "Graph of the parabola y = (x^2 - 4)/5 with vertex near x = 0 and the V-shaped graph y = |x + 2| with its vertex at x = -2; the two graphs meet at three points"),
    r"Number of solution are 3 so \(n = 3\)",
    r"\(m^2 + mn + n^2 = 0 + 0 + 9 = 9\)"))

at(17)

q(29, "Relations and Functions",
  p(r"Let \(R = \{a, b, c, d, e\}\) and \(S = \{1, 2, 3, 4\}\). Total number of onto functions \(f : R \to S\) such that \(f(a) \ne 1\), is equal to ______."),
  [],
  {"value": 180, "tolerance": 0},
  p(r"If \(f(a) \ne 1\)",
    r"For \(a\) [remaining 4 to all 4 + remaining 4 to remaining 3]",
    r"\({}^3C_1\left[4! + \frac{4!}{2!\,2!} \times 3!\right]\)",
    r"\(3 \times (24 + 36) = 180\)"),
  key="Verified on review (NTA key: 384, Resonance: 180)",
  note="There are 240 onto maps from 5 elements to 4, and by symmetry a quarter of them (60) have f(a) = 1, leaving 180, which matches Resonance's working (checked by full enumeration). NTA's 384 is wrong.")

q(30, "Application of Integrals",
  p(r"Let the area enclosed by the lines \(x + y = 2\), \(y = 0\), \(x = 0\) and the curve \(f(x) = \min\left\lbrace x^2 + \frac{3}{4}, 1 + [x]\right\rbrace\) where \([\ ]\) denotes the greatest integer \(\le x\), be \(A\). Then the value of \(12A\) is ______."),
  [],
  {"value": 17, "tolerance": 0},
  p(r"\(A = \int_0^{1/2}\left(x^2 + \frac{3}{4}\right)dx + \frac{1}{2}\left(\frac{3}{2} + \frac{1}{2}\right)\)",
    r"\(= \frac{1}{3} \cdot \frac{1}{8} + \frac{3}{4} \cdot \frac{1}{2} + 1\)",
    img(30, 17, (200, 840, 455, 1035), "Graph of the parabola y = x^2 + 3/4 for x up to 1/2, the horizontal line y = 1 and the line x + y = 2 meeting the x-axis at 2; the region under the curve and the line, between x = 0 and x = 2, is shaded"),
    r"\(12A = \frac{1}{2} + \frac{9}{2} + 12 = 17\)"),
  note="The printed working has a stray superscript '2' after the trapezoid term; that term equals 1, as used in the next line.")

paper.save()
