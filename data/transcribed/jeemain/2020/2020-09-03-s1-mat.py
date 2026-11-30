"""3 Sep 2020 Shift 1, Maths (Q1-Q25), from Career Point's whole-paper questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2020-09-03-s1-mat")
q, img, at = paper.q, paper.img, paper.at

at(23)

q(1, "Sets",
  p(r"The proposition \(p \to \sim(p \wedge \sim q)\) is equivalent to"),
  opts(r"\((\sim p) \vee q\)", r"\((\sim p) \vee (\sim q)\)", r"\(q\)", r"\((\sim p) \wedge q\)"),
  ["A"],
  p(r"\(p \to \sim(p \wedge \sim q)\)",
    r"\(= \sim p \vee \sim(p \wedge \sim q)\)",
    r"\(= \sim p \vee \sim p \vee q\)",
    r"\(= \sim(p \wedge q) \vee q\)",
    r"\(= \sim p \vee q\)"))

q(2, "Application of Integrals",
  p(r"The area (in sq. units) of the region \(\{(x, y) : 0 \le y \le x^2 + 1,\ 0 \le y \le x + 1,\ \frac{1}{2} \le x \le 2\}\) is"),
  opts(r"\(\frac{23}{6}\)", r"\(\frac{79}{24}\)", r"\(\frac{79}{16}\)", r"\(\frac{23}{16}\)"),
  ["B"],
  p(r"\(0 \le y \le x^2 + 1,\ 0 \le y \le x + 1,\ \frac{1}{2} \le x \le 2\)",
    img(2, 23, (455, 895, 775, 1118), "the parabola y = x squared + 1 and the line y = x + 1 drawn with the vertical lines x = 1/2, x = 1 and x = 2; they meet at (2, 3) and the region under the parabola from x = 1/2 to 1, then under the line from x = 1 to 2, down to the x-axis, is shaded"),
    r"Required area \(= \displaystyle\int_{1/2}^{1} (x^2 + 1)\,dx + \frac{1}{2}(2 + 3) \times 1\)",
    r"\(= \frac{19}{24} + \frac{5}{2} = \frac{79}{24}\)"))

q(3, "Binomial Theorem",
  p(r"If the number of integral terms in the expansion of \((3^{1/2} + 5^{1/8})^n\) is exactly 33, then the least value of n is-"),
  opts("128", "264", "256", "248"),
  ["C"],
  p(r"\(T_{r+1} = {}^nC_r\,(3)^{\frac{n-r}{2}}(5)^{\frac{r}{8}}\ \ (n \ge r)\)",
    r"Clearly r should be a multiple of 8.",
    r"\(\therefore\) there are exactly 33 integral terms",
    r"possible values of r can be",
    r"\(0, 8, 16, \ldots, 32 \times 8\)",
    r"\(\therefore\) least value of \(n = 256\)."))

at(24)

q(4, "Inverse Trigonometric Functions",
  p(r"\(2\pi - \left(\sin^{-1}\frac{4}{5} + \sin^{-1}\frac{5}{13} + \sin^{-1}\frac{16}{65}\right)\) is equal to-"),
  opts(r"\(\frac{3\pi}{2}\)", r"\(\frac{7\pi}{4}\)", r"\(\frac{\pi}{2}\)", r"\(\frac{5\pi}{4}\)"),
  ["A"],
  p(r"\(2\pi - \left(\sin^{-1}\left(\frac{4}{5}\right) + \sin^{-1}\left(\frac{5}{13}\right) + \sin^{-1}\left(\frac{16}{65}\right)\right)\)",
    r"\(= 2\pi - \left(\tan^{-1}\left(\frac{4}{3}\right) + \tan^{-1}\left(\frac{5}{12}\right) + \tan^{-1}\left(\frac{16}{63}\right)\right)\)",
    r"\(= 2\pi - \left(\tan^{-1}\left(\frac{63}{16}\right) + \tan^{-1}\left(\frac{16}{63}\right)\right)\)",
    r"\(= 2\pi - \frac{\pi}{2} = \frac{3\pi}{2}\)"))

q(5, "Three Dimensional Geometry",
  p(r"The lines",
    r"\(\vec{r} = (\hat{i} - \hat{j}) + l(2\hat{i} + \hat{k})\) and",
    r"\(\vec{r} = (2\hat{i} - \hat{j}) + m(\hat{i} + \hat{j} - \hat{k})\)"),
  opts(r"intersect for all values of \(l\) and \(m\)",
       r"do not intersect for any values of \(l\) and \(m\)",
       r"intersect when \(l = 2\) and \(m = \frac{1}{2}\)",
       r"intersect when \(l = 1\) and \(m = 2\)"),
  ["B"],
  p(r"\(\vec{r} = \hat{i}(1 + 2\ell) + \hat{j}(-1) + \hat{k}(\ell)\)",
    r"\(\vec{r} = \hat{i}(2 + m) + \hat{j}(m - 1) + \hat{k}(-m)\)",
    r"For intersection",
    r"\(1 + 2\ell = 2 + m\) ....(i)",
    r"\(-1 = m - 1\) ....(ii)",
    r"\(\ell = -m\) .......(iii)",
    r"from (ii) \(m = 0\)",
    r"from (iii) \(\ell = 0\)",
    r"These values of m and \(\ell\) do not satisfy equation (i).",
    r"Hence the two lines do not intersect for any values of \(\ell\) and m"))

at(25)

q(6, "Integrals",
  p(r"\(\displaystyle\int_{-\pi}^{\pi} \left| \pi - |x| \right| dx\) is equal to-"),
  opts(r"\(\pi^2\)", r"\(\frac{\pi^2}{2}\)", r"\(2\pi^2\)", r"\(\sqrt{2}\,\pi^2\)"),
  ["A"],
  p(r"\(\displaystyle\int_{-\pi}^{\pi} \left| \pi - |x| \right| dx = 2\int_0^{\pi} |\pi - x|\,dx\)",
    r"\(= 2\displaystyle\int_0^{\pi} (\pi - x)\,dx\)",
    r"\(= 2\left[\pi x - \frac{x^2}{2}\right]_0^{\pi} = \pi^2\)"))

q(7, "Complex Numbers and Quadratic Equations",
  p(r"Consider the two sets :",
    r"\(A = \{m \in R : \text{both the roots of } x^2 - (m + 1)x + m + 4 = 0 \text{ are real}\}\) and \(B = \{-3, 5\}\).",
    r"Which of the following is not true ?"),
  opts(r"\(A \cap B = \{-3\}\)", r"\(A \cup B = R\)", r"\(A - B = (-\infty, -3) \cup (5, \infty)\)", r"\(B - A = (-3, 5)\)"),
  ["C"],
  p(r"\(A : D \ge 0\)",
    r"\(\Rightarrow (m + 1)^2 - 4(m + 4) \ge 0\)",
    r"\(\Rightarrow m^2 + 2m + 1 - 4m - 16 \ge 0\)",
    r"\(\Rightarrow m^2 - 2m - 15 \ge 0\)",
    r"\(\Rightarrow (m - 5)(m + 3) \ge 0\)",
    r"\(\Rightarrow m \in (-\infty, -3] \cup [5, \infty)\)",
    r"\(\therefore A = (-\infty, -3] \cup [5, \infty)\)",
    r"\(B = [-3, 5]\)",
    r"\(A - B = (-\infty, -3) \cup [5, \infty)\)",
    r"\(A \cap B = \{-3\}\)",
    r"\(B - A = (-3, 5)\)",
    r"\(A \cup B = R\)"),
  note="In the solution the printed B is the interval [-3, 5], while the question says B = {-3, 5}; the answer is unaffected.")

at(26)

q(8, "Complex Numbers and Quadratic Equations",
  p(r"If \(\alpha\) and \(\beta\) are the roots of the equation \(x^2 + px + 2 = 0\) and \(\frac{1}{\alpha}\) and \(\frac{1}{\beta}\) are the roots of the equation \(2x^2 + 2qx + 1 = 0\), then \(\left(\alpha - \frac{1}{\alpha}\right)\left(\beta - \frac{1}{\beta}\right)\left(\alpha + \frac{1}{\beta}\right)\left(\beta + \frac{1}{\alpha}\right)\) is equal to-"),
  opts(r"\(\frac{9}{4}(9 - q^2)\)", r"\(\frac{9}{4}(9 + q^2)\)", r"\(\frac{9}{4}(9 - p^2)\)", r"\(\frac{9}{4}(9 + p^2)\)"),
  ["C"],
  p(r"\(\alpha, \beta\) are roots of \(x^2 + px + 2 = 0\)",
    r"\(\Rightarrow \alpha^2 + p\alpha + 2 = 0\) & \(\beta^2 + p\beta + 2 = 0\)",
    r"\(\Rightarrow \frac{1}{\alpha}, \frac{1}{\beta}\) are roots of \(2x^2 + px + 1 = 0\)",
    r"But \(\frac{1}{\alpha}, \frac{1}{\beta}\) are roots of \(2x^2 + 2qx + 1 = 0\)",
    r"\(\Rightarrow p = 2q\)",
    r"Also \(\alpha + \beta = -p\), \(\alpha\beta = 2\)",
    r"\(\left(\alpha - \frac{1}{\alpha}\right)\left(\beta - \frac{1}{\beta}\right)\left(\alpha + \frac{1}{\beta}\right)\left(\beta + \frac{1}{\alpha}\right)\)",
    r"\(= \left(\frac{\alpha^2 - 1}{\alpha}\right)\left(\frac{\beta^2 - 1}{\beta}\right)\left(\frac{\alpha\beta + 1}{\beta}\right)\left(\frac{\alpha\beta + 1}{\alpha}\right)\)",
    r"\(= \frac{(-p\alpha - 3)(-p\beta - 3)(\alpha\beta + 1)^2}{(\alpha\beta)^2}\)",
    r"\(= \frac{9}{4}\left(p\alpha\beta + 3p(\alpha + \beta) + 9\right)\)",
    r"\(= \frac{9}{4}(9 - p^2) = \frac{9}{4}(9 - 4q^2)\)"))

q(9, "Conic Sections",
  p(r"Let P be a point on the parabola, \(y^2 = 12x\) and N be the foot of the perpendicular drawn from P on the axis of the parabola. A line is now drawn through the mid-point M of PN, parallel to its axis which meets the parabola at Q. If the y-intercept of the line NQ is \(\frac{4}{3}\), then-"),
  opts(r"\(PN = 4\)", r"\(MQ = \frac{1}{4}\)", r"\(PN = 3\)", r"\(MQ = \frac{1}{3}\)"),
  ["B"],
  p(img(9, 26, (185, 1060, 525, 1350), "the parabola y squared = 12x opening to the right with P on its upper branch; N is the foot of the perpendicular from P on the x-axis and M is the mid-point of PN; the horizontal line through M meets the parabola at Q; the line NQ is extended to cut the y-axis at the point (0, 4/9)"),
    r"Let \(P = (3t^2, 6t)\); \(N = (3t^2, 0)\)",
    r"\(M = (3t^2, 3t)\)",
    r"Equation of MQ : \(y = 3t\)",
    r"\(\therefore Q = \left(\frac{3}{4}t^2, 3t\right)\)",
    r"Equation of NQ",
    r"\(y = \dfrac{3t}{\left(\frac{3}{4}t^2 - 3t^2\right)}(x - 3t^2)\)",
    r"y-intercept of \(NQ = 4t = \frac{4}{3} \Rightarrow t = \frac{1}{3}\)",
    r"\(\therefore MQ = \frac{9}{4}t^2 = \frac{1}{4}\)",
    r"\(PN = 6t = 2\)"),
  note="The printed figure labels the y-intercept as (0, 4/9), but the question and working use 4/3.")

at(27)

q(10, "Determinants",
  p(r"If \(\Delta = \begin{vmatrix} x - 2 & 2x - 3 & 3x - 4 \\ 2x - 3 & 3x - 4 & 4x - 5 \\ 3x - 5 & 5x - 8 & 10x - 17 \end{vmatrix} = Ax^3 + Bx^2 + Cx + D\), then B + C is equal to-"),
  opts("-3", "9", "-1", "1"),
  ["A"],
  p(r"\(\Delta = \begin{vmatrix} x - 2 & 2x - 3 & 3x - 4 \\ 2x - 3 & 3x - 4 & 4x - 5 \\ 3x - 5 & 5x - 8 & 10x - 17 \end{vmatrix} = Ax^3 + Bx^2 + Cx + D\)",
    r"\(R_2 \to R_2 - R_1\), \(R_3 \to R_3 - R_2\)",
    r"\(\Delta = \begin{vmatrix} x - 2 & 2x - 3 & 3x - 4 \\ x - 1 & x - 1 & x - 1 \\ x - 2 & 2(x - 2) & 6(x - 2) \end{vmatrix}\)",
    r"\(= (x - 1)(x - 2)\begin{vmatrix} x - 2 & 2x - 3 & 3x - 4 \\ 1 & 1 & 1 \\ 1 & 2 & 6 \end{vmatrix}\)",
    r"\(= -3(x - 1)^2(x - 2) = -3x^3 + 12x^2 - 15x + 6\)",
    r"\(\therefore B + C = 12 - 15 = -3\)"))

q(11, "Sequences and Series",
  p(r"If the first term of an A.P. is 3 and the sum of its first 25 terms is equal to the sum of its next 15 terms, then the common difference of this A.P. is-"),
  opts(r"\(\frac{1}{7}\)", r"\(\frac{1}{4}\)", r"\(\frac{1}{5}\)", r"\(\frac{1}{6}\)"),
  ["D"],
  p(r"Sum of \(1^{st}\) 25 terms = sum of its next 15 terms",
    r"\(\Rightarrow (T_1 + \ldots + T_{25}) = (T_{26} + \ldots + T_{40})\)",
    r"\(\Rightarrow (T_1 + \ldots + T_{40}) = 2(T_1 + \ldots + T_{25})\)",
    r"\(\Rightarrow \frac{40}{2}[2 \times 3 + (39d)] = 2 \times \frac{25}{2}[2 \times 3 + 24d]\)",
    r"\(\Rightarrow d = \frac{1}{6}\)"),
  note="The printed working has [2 x 2 + 24d] on the right-hand side, a typo for [2 x 3 + 24d] (first term 3); the printed answer d = 1/6 is correct with 3. The solution is given with 3.")

at(28)

q(12, "Probability",
  p(r"A dice is thrown two times and the sum of the scores appearing on the dice is observed to be a multiple of 4. Then the conditional probability that the score 4 has appeared atleast once is-"),
  opts(r"\(\frac{1}{8}\)", r"\(\frac{1}{9}\)", r"\(\frac{1}{3}\)", r"\(\frac{1}{4}\)"),
  ["B"],
  p(r"A : Sum obtained is a multiple of 4.",
    r"\(A = \{(1, 3), (2, 2), (3, 1), (2, 6), (3, 5), (4, 4), (5, 3), (6, 2), (6, 6)\}\)",
    r"B : Score of 4 has appeared at least once.",
    r"\(B = \{(1, 4), (2, 4), (3, 4), (4, 4), (5, 4), (6, 4), (4, 1), (4, 2), (4, 3), (4, 5), (4, 6)\}\)",
    r"Required probability \(= P\left(\frac{B}{A}\right) = \frac{P(B \cap A)}{P(A)}\)",
    r"\(= \frac{1/36}{9/36} = \frac{1}{9}\)"))

q(13, "Permutations and Combinations",
  p(r"The value of \((2 \cdot {}^1P_0 - 3 \cdot {}^2P_1 + 4 \cdot {}^3P_2 - \ldots\) up to \(51^{th}\) term) + \((1! - 2! + 3! - \ldots\) up to \(51^{th}\) term) is equal to-"),
  opts(r"\(1 + (52)!\)", r"\(1 - 51(51)!\)", "1", r"\(1 + (51)!\)"),
  ["A"],
  p(r"\(S = (2 \cdot {}^1P_0 - 3 \cdot {}^2P_1 + 4 \cdot {}^3P_2 \ldots\) upto 51 terms)",
    r"\(+ (1! - 2! + 3! \ldots\) upto 51 terms)",
    r"\([\because {}^nP_{n-1} = n!]\)",
    r"\(\therefore S = (2 \times 1! - 3 \times 2! + 4 \times 3! \ldots 52 \cdot 51!)\)",
    r"\(+ (1! - 2! + 3! \ldots (51)!)\)",
    r"\(= (2! - 3! + 4! \ldots + 52!)\)",
    r"\(+ (1! - 2! + 3! - 4! + \ldots + (51)!)\)",
    r"\(= 1! + 52!\)"))

q(14, "Three Dimensional Geometry",
  p(r"The foot of the perpendicular drawn from the point (4, 2, 3) to the line joining the points (1, -2, 3) and (1, 1, 0) lies on the plane."),
  opts(r"\(x + 2y - z = 1\)", r"\(x - y - 2z = 1\)", r"\(x - 2y + z = 1\)", r"\(2x + y - z = 1\)"),
  ["D"],
  p(img(14, 28, (180, 1120, 560, 1305), "point P(4, 2, 3) above the line segment AB with A(1, -2, 3) and B(1, 1, 0); the perpendicular from P meets AB at M with a right angle marked"),
    r"Equation of \(AB = \vec{r} = (\hat{i} + \hat{j}) + \lambda(3\hat{j} - 3\hat{k})\)",
    r"Let coordinates of \(M = (1, (1 + 3\lambda), -3\lambda)\),",
    r"\(\overrightarrow{PM} = -3\hat{i} + (3\lambda - 1)\hat{j} - 3(\lambda + 1)\hat{k}\)",
    r"\(\overrightarrow{AB} = 3\hat{j} - 3\hat{k}\)",
    r"\(\therefore \overrightarrow{PM} \perp \overrightarrow{AB} \Rightarrow \overrightarrow{PM} \cdot \overrightarrow{AB} = 0\)",
    r"\(\Rightarrow 3(3\lambda - 1) + 9(\lambda + 1) = 0\)",
    r"\(\Rightarrow \lambda = -\frac{1}{3}\)",
    r"\(\therefore M = (1, 0, 1)\)",
    r"Clearly M lies on \(2x + y - z = 1\)."))

at(29)

q(15, "Limits and Derivatives",
  p(r"Let [t] denote the greatest integer \(\le t\). If for some \(\lambda \in R - \{0, 1\}\), \(\displaystyle\lim_{x \to 0}\left|\frac{1 - x + |x|}{\lambda - x + [x]}\right| = L\), then L is equal to-"),
  opts(r"\(\frac{1}{2}\)", "0", "2", "1"),
  ["C"],
  p(r"LHL : \(\displaystyle\lim_{x \to 0^-}\left|\frac{1 - x - x}{\lambda - x - 1}\right| = \left|\frac{1}{\lambda - 1}\right|\)",
    r"RHL : \(\displaystyle\lim_{x \to 0^+}\left|\frac{1 - x + x}{\lambda - x + 0}\right| = \left|\frac{1}{\lambda}\right|\)",
    r"For existence of limit",
    r"LHL = RHL",
    r"\(\Rightarrow \frac{1}{|\lambda - 1|} = \frac{1}{|\lambda|} \Rightarrow \lambda = \frac{1}{2}\)",
    r"\(\therefore L = \frac{1}{|\lambda|} = 2\)"),
  note="In the printed RHL working the denominator is written as lambda - x + 1; since [x] = 0 for x slightly above 0 it should be lambda - x + 0. The result 1/|lambda| is unchanged. The solution is given with 0.")

q(16, "Application of Derivatives",
  p(r"The function, \(f(x) = (3x - 7)x^{2/3},\ x \in R\), is increasing for all x lying in"),
  opts(r"\((-\infty, 0) \cup \left(\frac{3}{7}, \infty\right)\)", r"\((-\infty, 0) \cup \left(\frac{14}{15}, \infty\right)\)",
       r"\(\left(-\infty, \frac{14}{15}\right)\)", r"\(\left(-\infty, \frac{14}{15}\right) \cup (0, \infty)\)"),
  ["B"],
  p(r"\(f(x) = (3x - 7)x^{2/3}\)",
    r"\(\Rightarrow f(x) = 3x^{5/3} - 7x^{2/3}\)",
    r"\(\Rightarrow f'(x) = 5x^{2/3} - \frac{14}{3x^{1/3}}\)",
    r"\(= \frac{15x - 14}{3x^{1/3}} > 0\)",
    r"Sign of \(f'(x)\): \(+\) for \(x \lt 0\), \(-\) for \(0 \lt x \lt \frac{14}{15}\), \(+\) for \(x \gt \frac{14}{15}\)",
    r"\(\therefore f'(x) > 0\ \forall x \in (-\infty, 0) \cup \left(\frac{14}{15}, \infty\right)\)"))

at(30)

q(17, "Differential Equations",
  p(r"The solution curve of differential equation, \((1 + e^{-x})(1 + y^2)\dfrac{dy}{dx} = y^2\), which passes through the point (0, 1) is-"),
  opts(r"\(y^2 + 1 = y\left(\log_e\left(\frac{1 + e^x}{2}\right) + 2\right)\)",
       r"\(y^2 = 1 + y\log_e\left(\frac{1 + e^x}{2}\right)\)",
       r"\(y^2 = 1 + y\log_e\left(\frac{1 + e^{-x}}{2}\right)\)",
       r"\(y^2 + 1 = y\left(\log_e\left(\frac{1 + e^{-x}}{2}\right) + 2\right)\)"),
  ["B"],
  p(r"\((1 + e^{-x})(1 + y^2)\dfrac{dy}{dx} = y^2\)",
    r"\(\Rightarrow (1 + y^{-2})\,dy = \left(\dfrac{e^x}{1 + e^x}\right)dx\)",
    r"\(\Rightarrow \left(y - \dfrac{1}{y}\right) = \ln(1 + e^x) + c\)",
    r"\(\therefore\) It passes through \((0, 1) \Rightarrow c = -\ln 2\)",
    r"\(\Rightarrow y^2 = 1 + y\,\ln\left(\dfrac{1 + e^x}{2}\right)\)"))

q(18, "Conic Sections",
  p(r"A hyperbola having the transverse axis of length \(\sqrt{2}\) has the same foci as that of the ellipse \(3x^2 + 4y^2 = 12\), then this hyperbola does not pass through which of the following points ?"),
  opts(r"\(\left(\frac{\sqrt{3}}{2}, \frac{1}{\sqrt{2}}\right)\)", r"\(\left(-\sqrt{\frac{3}{2}}, 1\right)\)",
       r"\(\left(\frac{1}{\sqrt{2}}, 0\right)\)", r"\(\left(1, -\frac{1}{\sqrt{2}}\right)\)"),
  ["A"],
  p(r"Ellipse : \(\frac{x^2}{4} + \frac{y^2}{3} = 1\)",
    r"eccentricity \(= \sqrt{1 - \frac{3}{4}} = \frac{1}{2}\)",
    r"\(\therefore\) foci \(= (\pm 1, 0)\)",
    r"for hyperbola, given \(2a = \sqrt{2} \Rightarrow a = \frac{1}{\sqrt{2}}\)",
    r"\(\therefore\) hyperbola will be",
    r"\(\frac{x^2}{1/2} - \frac{y^2}{b^2} = 1\)",
    r"eccentricity \(= \sqrt{1 + 2b^2}\)",
    r"\(\therefore\) foci \(= \left(\pm\sqrt{\frac{1 + 2b^2}{2}}, 0\right)\)",
    r"\(\because\) Ellipse and hyperbola have same foci",
    r"\(\Rightarrow \sqrt{\frac{1 + 2b^2}{2}} = 1\)",
    r"\(\Rightarrow b^2 = \frac{1}{2}\)",
    r"\(\therefore\) Equation of hyperbola : \(\frac{x^2}{1/2} - \frac{y^2}{1/2} = 1\)",
    r"\(\Rightarrow x^2 - y^2 = \frac{1}{2}\)",
    r"Clearly \(\left(\frac{\sqrt{3}}{2}, \frac{1}{\sqrt{2}}\right)\) does not lie on it."))

at(31)

q(19, "Continuity and Differentiability",
  p(r"If \(y^2 + \log_e(\cos^2 x) = y,\ x \in \left(-\frac{\pi}{2}, \frac{\pi}{2}\right)\), then-"),
  opts(r"\(|y''(0)| = 2\)", r"\(|y'(0)| + |y''(0)| = 3\)", r"\(|y'(0)| + |y''(0)| = 1\)", r"\(y''(0) = 0\)"),
  ["A"],
  p(r"\(y^2 + \ln(\cos^2 x) = y\), \(x \in \left(-\frac{\pi}{2}, \frac{\pi}{2}\right)\)",
    r"for \(x = 0\), \(y = 0\) or \(1\)",
    r"Differentiating wrt x",
    r"\(\Rightarrow 2yy' - 2\tan x = y'\)",
    r"At \((0, 0)\) \(y' = 0\)",
    r"At \((0, 1)\) \(y' = 0\)",
    r"Differentiating wrt x",
    r"\(2yy'' + 2(y')^2 - 2\sec^2 x = y''\)",
    r"At \((0, 0)\) \(y'' = -2\)",
    r"At \((0, 1)\) \(y'' = 2\)",
    r"\(\therefore |y''(0)| = 2\)"))

q(20, "Statistics",
  p(r"For the frequency distribution :",
    r"Variate (x) : \(x_1, x_2, x_3, \ldots, x_{15}\)",
    r"Frequency (f) : \(f_1, f_2, f_3, \ldots, f_{15}\)",
    r"where \(0 \lt x_1 \lt x_2 \lt x_3 \lt \ldots \lt x_{15} = 10\) and \(\displaystyle\sum_{i=1}^{15} f_i > 0\), the standard deviation cannot be"),
  opts("1", "4", "2", "6"),
  ["D"],
  p(r"\(\because \sigma^2 \le \frac{1}{4}(M - m)^2\)",
    r"Where M and m are upper and lower bounds of values of any random variable.",
    r"\(\because \sigma^2 \le \frac{1}{4}(10 - 0)^2\)",
    r"\(\Rightarrow 0 \lt \sigma \lt 5\)",
    r"\(\therefore \sigma \ne 6\)."))

at(32)

q(21, "Conic Sections",
  p(r"The diameter of the circle, whose centre lies on the line \(x + y = 2\) in the first quadrant and which touches both the lines \(x = 3\) and \(y = 2\), is ______."),
  [],
  {"value": 3, "tolerance": 0},
  p(img(21, 32, (185, 420, 490, 660), "a circle with its centre on the line x + y = 2, touching the vertical line x = 3 on its right and the horizontal line y = 2 on its top"),
    r"\(\because\) center lies on \(x + y = 2\) and in \(1^{st}\) quadrant",
    r"center \(= (\alpha, 2 - \alpha)\)",
    r"where \(\alpha > 0\) and \(2 - \alpha > 0 \Rightarrow 0 \lt \alpha \lt 2\)",
    r"\(\because\) circle touches \(x = 3\) and \(y = 2\)",
    r"\(\Rightarrow |3 - \alpha| = |2 - (2 - \alpha)| = \) radius",
    r"\(\Rightarrow |3 - \alpha| = |\alpha| \Rightarrow \alpha = \frac{3}{2}\)",
    r"\(\therefore\) radius \(= \alpha\)",
    r"\(\Rightarrow\) Diameter \(= 2\alpha = 3\)"))

q(22, "Limits and Derivatives",
  p(r"If \(\displaystyle\lim_{x \to 0}\left\{\frac{1}{x^8}\left(1 - \cos\frac{x^2}{2} - \cos\frac{x^2}{4} + \cos\frac{x^2}{2}\cos\frac{x^2}{4}\right)\right\} = 2^{-k}\), then the value of k is ______."),
  [],
  {"value": 8, "tolerance": 0},
  p(r"\(\displaystyle\lim_{x \to 0}\left\{\frac{1}{x^8}\left(1 - \cos\frac{x^2}{2} - \cos\frac{x^2}{4} + \cos\frac{x^2}{2}\cos\frac{x^2}{4}\right)\right\} = 2^{-k}\)",
    r"\(\Rightarrow \displaystyle\lim_{x \to 0}\frac{\left(1 - \cos\frac{x^2}{2}\right)\left(1 - \cos\frac{x^2}{4}\right)}{4\left(\frac{x^2}{2}\right)^2 \cdot 16\left(\frac{x^2}{4}\right)^2} = \frac{1}{8} \times \frac{1}{32} = 2^{-k}\)",
    r"\(\Rightarrow 2^{-8} = 2^{-k} \Rightarrow k = 8\)."))

at(33)

q(23, "Matrices",
  p(r"Let \(A = \begin{bmatrix} x & 1 \\ 1 & 0 \end{bmatrix},\ x \in R\) and \(A^4 = [a_{ij}]\). If \(a_{11} = 109\), then \(a_{22}\) is equal to ______."),
  [],
  {"value": 10, "tolerance": 0},
  p(r"\(A = \begin{bmatrix} x & 1 \\ 1 & 0 \end{bmatrix}\)",
    r"\(A^2 = \begin{bmatrix} x & 1 \\ 1 & 0 \end{bmatrix}\begin{bmatrix} x & 1 \\ 1 & 0 \end{bmatrix} = \begin{bmatrix} x^2 + 1 & x \\ x & 1 \end{bmatrix}\)",
    r"\(A^4 = \begin{bmatrix} x^2 + 1 & x \\ x & 1 \end{bmatrix}\begin{bmatrix} x^2 + 1 & x \\ x & 1 \end{bmatrix}\)",
    r"\(= \begin{bmatrix} (x^2 + 1)^2 + x^2 & x(x^2 + 1) + x \\ x(x^2 + 1) + x & x^2 + 1 \end{bmatrix}\)",
    r"\(a_{11} = (x^2 + 1)^2 + x^2 = 109\)",
    r"\(\Rightarrow x = \pm 3\)",
    r"\(a_{22} = x^2 + 1 = 10\)"))

q(24, "Sequences and Series",
  p(r"The value of \((0.16)^{\log_{2.5}\left(\frac{1}{3} + \frac{1}{3^2} + \frac{1}{3^3} + \ldots\text{ to }\infty\right)}\) is equal to ______."),
  [],
  {"value": 4, "tolerance": 0},
  p(r"\((0.16)^{\log_{2.5}\left(\frac{1}{3} + \frac{1}{3^2} + \ldots\text{ to }\infty\right)}\)",
    r"\(= \left(\frac{4}{25}\right)^{\log_{\left(\frac{5}{2}\right)}\left(\frac{1}{2}\right)}\)",
    r"\(= \left(\frac{1}{2}\right)^{\log_{\left(\frac{5}{2}\right)}\left(\frac{4}{25}\right)} = \left(\frac{1}{2}\right)^{-2} = 4\)"))

q(25, "Complex Numbers and Quadratic Equations",
  p(r"If \(\left(\frac{1 + i}{1 - i}\right)^{m/2} = \left(\frac{1 + i}{1 - i}\right)^{n/3} = 1\), \((m, n \in N)\), then the greatest common divisor of the least values of m and n is ______."),
  [],
  {"value": 4, "tolerance": 0},
  p(r"\(\left(\frac{1 + i}{1 - i}\right)^{m/2} = \left(\frac{1 + i}{i - 1}\right)^{n/3} = 1\)",
    r"\(\Rightarrow \left(\frac{(1 + i)^2}{2}\right)^{m/2} = \left(\frac{(1 + i)^2}{-2}\right)^{n/3} = 1\)",
    r"\(\Rightarrow (i)^{m/2} = (-i)^{n/3} = 1\)",
    r"\(\Rightarrow \frac{m}{2} = 4k_1\) and \(\frac{n}{3} = 4k_2\)",
    r"\(\Rightarrow m = 8k_1\) and \(n = 12k_2\)",
    r"Least value of \(m = 8\) and \(n = 12\).",
    r"\(\therefore\) GCD \(= 4\)"),
  note="The printed working writes the base of the second power as (1+i)/(i-1) instead of the question's (1+i)/(1-i); it is kept as printed and the answer is unaffected.")

paper.save()
