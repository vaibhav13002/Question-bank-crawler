"""1 Feb 2023 Shift 2, Maths (Q61-Q90), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2023-02-01-s2-mat")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(61, "Relations and Functions",
  p(r"Let \(P(S)\) denote the power set of \(S = \{1, 2, 3, \ldots, 10\}\). Define the relation \(R_1\) and \(R_2\) on \(P(S)\) as \(A R_1 B\) if \((A \cap B^c) \cup (B \cap A^c) = \phi\) and \(A R_2 B\) if \(A \cup B^c = B \cup A^c\), \(\forall A, B \in P(S)\). Then"),
  opts(r"both \(R_1\) and \(R_2\) are not equivalence relations",
       r"only \(R_2\) is an equivalence relation",
       r"only \(R_1\) is an equivalence relation",
       r"both \(R_1\) and \(R_2\) are equivalence relations"),
  ["D"],
  p(r"\(A R_1 B \Rightarrow (A \cap B') \cup (B \cap A') = \phi\)",
    r"\(\Rightarrow A \cap B' = \phi\) & \(B \cap A' = \phi\)",
    r"\(\Rightarrow A = B\)",
    r"\(\therefore A R_1 B\) is equivalence relation",
    r"\(A R_2 B \Rightarrow A \cup B' = B \cup A'\)",
    r"\(\Rightarrow A = B\)",
    r"\(\therefore A R_2 B\) is equivalence relation"))

q(62, "Sequences and Series",
  p(r"The sum \(\sum_{n=1}^{\infty} \frac{2n^2 + 3n + 4}{(2n)!}\) is equal to"),
  opts(r"\(\frac{11e}{2} + \frac{7}{2e} - 4\)", r"\(\frac{11e}{2} + \frac{7}{2e}\)",
       r"\(\frac{13e}{4} + \frac{5}{4e} - 4\)", r"\(\frac{13e}{4} + \frac{5}{4e}\)"),
  ["C"],
  p(r"\(\sum_{n=1}^{\infty} \frac{2n^2 + 3n + 4}{2n!}\)",
    r"\(= \frac{1}{2}\sum_{n=1}^{\infty} \frac{2n(2n - 1) + 8n + 8}{2n!}\)",
    r"\(= \frac{1}{2}\sum_{n=1}^{\infty} \left\{\frac{1}{(2n - 2)!} + \frac{4}{(2n - 1)!} + \frac{8}{2n!}\right\}\)",
    r"\(= \frac{1}{2}\left\{\left(\frac{e + e^{-1}}{2}\right) + 4\left(\frac{e - e^{-1}}{2}\right) + 8\left(\frac{e + e^{-1}}{2} - 1\right)\right\}\)",
    r"\(= \frac{1}{4}\left(13e + 5e^{-1} - 16\right)\)",
    r"\(= \frac{13}{4}e + \frac{5}{4e} - 4\)"))

q(63, "Continuity and Differentiability",
  p(r"If \(y(x) = x^x\), \(x > 0\) then \(y''(2) - 2y'(2)\) is equal to"),
  opts(r"\(4(\log_e 2)^2 - 2\)", r"\(8\log_e 2 - 2\)", r"\(4(\log_e 2)^2 + 2\)", r"\(4\log_e 2 + 2\)"),
  ["A"],
  p(r"\(y = x^x\)",
    r"\(\ln y = x \ln x\)",
    r"\(\frac{1}{y}y' = 1 + \ln x\)",
    r"\(y' = y(1 + \ln x)\) ..................(1)",
    r"\(y' = x^x(1 + \ln x)\)",
    r"at \(x = 2\) we have \(y = 4\)",
    r"So \(y'(2) = 4(1 + \ln 2)\) ..................(2)",
    r"and \(y'' = y'(1 + \ln x) + \frac{y}{x}\)",
    r"\(y''(2) = y'(1 + \ln 2) + 2\)",
    r"\(y''(2) - y'(2) = y'(\ln 2) + 2\)",
    r"\(y''(2) - 2y'(2) = (\ln 2 - 1)y'(2) + 2\)",
    r"\(= 4(\ln 2 - 1)(\ln 2 + 1) + 2\)",
    r"\(= 4(\ln 2)^2 - 2\)"))

at(3)

q(64, "Vector Algebra",
  p(r"Let \(\vec{a} = 2\hat{i} - 7\hat{j} + 5\hat{k}\), \(\vec{b} = \hat{i} + \hat{k}\) and \(\vec{c} = \hat{i} + 2\hat{j} - 3\hat{k}\) be three given vectors. If \(\vec{r}\) is a vector such that \(\vec{r} \times \vec{a} = \vec{c} \times \vec{a}\) and \(\vec{r} \cdot \vec{b} = 0\), then \(|\vec{r}|\) is"),
  opts(r"\(\frac{11}{7}\sqrt{2}\)", r"\(\frac{11}{7}\)", r"\(\frac{\sqrt{914}}{7}\)", r"\(\frac{11}{5}\sqrt{2}\)"),
  ["A"],
  p(r"\(\vec{r} \times \vec{a} = \vec{c} \times \vec{a}\)",
    r"\(\Rightarrow (\vec{r} - \vec{c}) \times \vec{a} = 0\)",
    r"\(\Rightarrow (\vec{r} - \vec{c}) = \lambda\vec{a}\)",
    r"\(\Rightarrow \vec{r} = \vec{c} + \lambda\vec{a}\)",
    r"\(\Rightarrow \vec{r} \cdot \vec{b} = \vec{c} \cdot \vec{b} + \lambda\vec{a} \cdot \vec{b}\)",
    r"\(\Rightarrow 0 = (1 - 3) + \lambda(2 + 5)\)",
    r"\(2 = 7\lambda \Rightarrow \lambda = \frac{2}{7}\)",
    r"\(\vec{r} = \vec{c} + \frac{2}{7}\vec{a}\)",
    r"\(= \hat{i} + 2\hat{j} - 3\hat{k} + \frac{2}{7}(2\hat{i} - 7\hat{j} + 5\hat{k})\)",
    r"\(\vec{r} = \frac{11\hat{i} - 11\hat{k}}{7}\)",
    r"\(|\vec{r}| = \frac{\sqrt{121 + 121}}{7}\)",
    r"\(|\vec{r}| = \frac{11\sqrt{2}}{7}\)"))

at(4)

q(65, "Inverse Trigonometric Functions",
  p(r"Let \(S = \left\lbrace x \in R,\ 0 \lt x \lt 1 \text{ and } 2\tan^{-1}\left(\frac{1 - x}{1 + x}\right) = \cos^{-1}\left(\frac{1 - x^2}{1 + x^2}\right)\right\}\). If \(n(S)\) denotes the number of elements in S then"),
  opts(r"\(n(S) = 2\) and only one element in S is less than \(\frac{1}{2}\).",
       r"\(n(S) = 1\) and the element in S is less than \(\frac{1}{2}\).",
       r"\(n(S) = 1\) and the element in S is more than \(\frac{1}{2}\).",
       r"\(n(S) = 0\)"),
  ["B"],
  p(r"Put \(x = \tan\theta\), \(\theta \in \left(0, \frac{\pi}{4}\right)\)",
    r"\(2\tan^{-1}\left(\frac{1 - \tan\theta}{1 + \tan\theta}\right) = \cos^{-1}\left(\frac{1 - \tan^2\theta}{1 + \tan^2\theta}\right)\)",
    r"\(2\tan^{-1}\left[\tan\left(\frac{\pi}{4} - \theta\right)\right] = \cos^{-1}[\cos(2\theta)]\)",
    r"\(\Rightarrow 2\left(\frac{\pi}{4} - \theta\right) = 2\theta \Rightarrow \theta = \frac{\pi}{8}\)",
    r"\(\Rightarrow x = \tan\frac{\pi}{8} = \sqrt{2} - 1 \lt \frac{1}{2}\)"))

q(66, "Determinants",
  p(r"For the system of linear equations \(\alpha x + y + z = 1\), \(x + \alpha y + z = 1\), \(x + y + \alpha z = \beta\) which one of the following statements is NOT correct ?"),
  opts(r"It has infinitely many solutions if \(\alpha = 2\) and \(\beta = -1\)",
       r"\(x + y + z = \frac{3}{4}\) if \(\alpha = 2\) and \(\beta = 1\)",
       r"It has infinitely many solutions if \(\alpha = 1\) and \(\beta = 1\)",
       r"It has no solution if \(\alpha = -2\) and \(\beta = 1\)"),
  ["A"],
  p(r"\(\begin{vmatrix} \alpha & 1 & 1 \\ 1 & \alpha & 1 \\ 1 & 1 & \alpha \end{vmatrix} = \alpha(\alpha^2 - 1) - (\alpha - 1) + (1 - \alpha) = \alpha^3 - 3\alpha + 2 = (\alpha - 1)(\alpha^2 + \alpha - 2)\)",
    r"\((\alpha - 1)(\alpha - 1)(\alpha + 2)\)",
    r"for \(\alpha = 1\) system of equations is",
    r"\(x + y + z = 1\)",
    r"\(x + y + z = 1\)",
    r"\(x + y + z = \beta \Rightarrow \beta = 1\) then infinitely many solutions",
    r"If \(\alpha = 2\), \(\beta = -1\) then",
    r"\(2x + y + z = 1\)",
    r"\(x + 2y + z = 1\)",
    r"\(x + y + 2z = -1\) No solution"),
  note="The printed working concludes 'No solution' for alpha = 2, beta = -1, but the determinant is 4, not 0, so the system has a unique solution; the statement is still not correct, so the answer (1) stands.")

at(5)

q(67, "Complex Numbers and Quadratic Equations",
  p(r"The number of integral values of k, for which one root of the equation \(2x^2 - 8x + k = 0\) lies in the interval \((1, 2)\) and its other root lies in the interval \((2, 3)\) is"),
  opts("2", "0", "1", "3"),
  ["C"],
  p(r"Let \(f(x) = 2x^2 - 8x + k = 0\)",
    r"\(f(1) > 0\)",
    r"\(f(2) < 0\)",
    r"\(f(3) > 0\)",
    r"\(f(1) > 0 \Rightarrow 2 - 8 + k > 0 \Rightarrow k > 6\) (1)",
    r"\(f(2) < 0 \Rightarrow 8 - 16 + k < 0 \Rightarrow k < 8\) (2)",
    r"\(f(3) > 0 \Rightarrow 18 - 24 + k > 0 \Rightarrow k > 6\) (3)",
    r"\(k \in (6, 8)\) \(\therefore\) integral \(k = 7\)"))

q(68, "Matrices",
  p(r"If \(A = \frac{1}{2}\begin{bmatrix} 1 & \sqrt{3} \\ -\sqrt{3} & 1 \end{bmatrix}\), then"),
  opts(r"\(A^{30} - A^{25} = 2I\)", r"\(A^{30} = A^{25}\)", r"\(A^{30} + A^{25} - A = I\)", r"\(A^{30} + A^{25} + A = I\)"),
  ["C"],
  p(r"\(A = \begin{bmatrix} \frac{1}{2} & \frac{\sqrt{3}}{2} \\ -\frac{\sqrt{3}}{2} & \frac{1}{2} \end{bmatrix} = \begin{bmatrix} \cos 60^\circ & \sin 60^\circ \\ -\sin 60^\circ & \cos 60^\circ \end{bmatrix}\) ............(1)",
    r"\(\because A(\alpha) \cdot A(\beta) = A(\alpha + \beta)\)",
    "So by above,",
    r"\(A^{30}\left(\frac{\pi}{3}\right) = \begin{bmatrix} \cos 30\left(\frac{\pi}{3}\right) & \sin 30\left(\frac{\pi}{3}\right) \\ -\sin 30\left(\frac{\pi}{3}\right) & \cos 30\left(\frac{\pi}{3}\right) \end{bmatrix} = \begin{bmatrix} 1 & 0 \\ 0 & 1 \end{bmatrix} = I\)",
    r"\(A^{25}\left(\frac{\pi}{3}\right) = \begin{bmatrix} \cos 25\left(\frac{\pi}{3}\right) & \sin 25\left(\frac{\pi}{3}\right) \\ -\sin 25\left(\frac{\pi}{3}\right) & \cos 25\left(\frac{\pi}{3}\right) \end{bmatrix} = \begin{bmatrix} \frac{1}{2} & +\frac{\sqrt{3}}{2} \\ -\frac{\sqrt{3}}{2} & \frac{1}{2} \end{bmatrix} = A\)",
    r"\(A^{30} + A^{25} - A = I\)"))

q(69, "Vector Algebra",
  p(r"Let \(\vec{a} = 5\hat{i} - \hat{j} - 3\hat{k}\) and \(\vec{b} = \hat{i} + 3\hat{j} + 5\hat{k}\) be two vectors. Then which one of the following statements is TRUE ?"),
  opts(r"Projection of \(\vec{a}\) on \(\vec{b}\) is \(\frac{17}{\sqrt{35}}\) and the direction of the projection vector is same as of \(\vec{b}\).",
       r"Projection of \(\vec{a}\) on \(\vec{b}\) is \(\frac{17}{\sqrt{35}}\) and the direction of the projection vector is opposite to the direction of \(\vec{b}\).",
       r"Projection of \(\vec{a}\) on \(\vec{b}\) is \(\frac{-17}{\sqrt{35}}\) and the direction of the projection vector is same as of \(\vec{b}\).",
       r"Projection of \(\vec{a}\) on \(\vec{b}\) is \(\frac{-17}{\sqrt{35}}\) and the direction of the projection vector is opposite to the direction of \(\vec{b}\)."),
  ["A", "B", "C", "D"],
  p(r"\(\vec{a} = 5\hat{i} - \hat{j} - 3\hat{k}\), \(\vec{b} = \hat{i} + 3\hat{j} + 5\hat{k}\)",
    r"Projection of \(\vec{a}\) on \(\vec{b} = \vec{a} \cdot \hat{b} = \frac{(5 - 3 - 15)}{\sqrt{1 + 9 + 25}} = \frac{-13}{\sqrt{35}}\)"),
  status="BONUS",
  key="Resonance: Bonus",
  note="Resonance marks this Bonus. The projection works out to -13/sqrt(35), which matches none of the options. All four options are listed as accepted.")

at(6)

q(70, "Sets",
  p("Which of the following statements is a tautology"),
  opts(r"\(p \vee (p \wedge q)\)", r"\((p \wedge (p \rightarrow q)) \rightarrow \sim q\)",
       r"\((p \wedge q) \rightarrow (\sim p \rightarrow q)\)", r"\(p \rightarrow (p \wedge (p \rightarrow q))\)"),
  ["C"],
  p(r"(1) \(p \vee (p \wedge q) \neq t\)",
    r"(2) \(p \wedge (\sim p \vee q) \rightarrow \sim q\)",
    r"\(\equiv ((p \wedge \sim p) \vee (p \wedge q)) \rightarrow \sim q\)",
    r"\(\equiv (p \wedge q) \rightarrow \sim q\)",
    r"\(\equiv \sim(p \wedge q) \vee \sim q\)",
    r"\(\equiv \sim p \vee \sim q \vee \sim q\)",
    r"\(\equiv \sim p \vee \sim q \neq t\)",
    r"(3) \((p \wedge q) \rightarrow ((\sim p) \rightarrow q)\)",
    r"\((p \wedge q) \rightarrow (p \vee q)\)",
    r"\(\sim(p \wedge q) \vee (p \vee q)\)",
    r"\((\sim p \vee \sim q) \vee (p \vee q) \equiv t\)",
    r"(4) \(\sim p \vee (p \wedge (\sim p \vee q))\)",
    r"\(\equiv \sim p \vee (p \wedge q) \equiv t \wedge (\sim p \vee q) \equiv \sim p \vee q \neq t\)"))

q(71, "Application of Integrals",
  p(r"The area of the region given by \(\{(x, y) : xy \le 8,\ 1 \le y \le x^2\}\) is"),
  opts(r"\(16\log_e 2 - \frac{14}{3}\)", r"\(8\log_e 2 - \frac{13}{3}\)", r"\(8\log_e 2 + \frac{7}{6}\)", r"\(16\log_e 2 + \frac{7}{3}\)"),
  ["A"],
  p(r"\(A = \int_1^4 \left(\frac{8}{y} - \sqrt{y}\right)dy\)",
    img(71, 6, (170, 1000, 720, 1235), "Curves y = x^2 and xy = 8 meeting at (2, 4), with the horizontal lines y = 1 and y = 4 and the region between them marked by dashed lines"),
    r"\(= \left[8\ln y - \frac{y^{3/2}}{3/2}\right]_1^4 = 8(\ln 4 - \ln 1) - \frac{2}{3}(4^{3/2} - 1)\)",
    r"\(= 8\ln 4 - \frac{16}{3} + \frac{2}{3} = 8\ln 4 - \frac{14}{3}\)"))

at(7)

q(72, "Differential Equations",
  p(r"Let \(\alpha x = \exp(x^\beta y^\gamma)\) be the solution of differential equation \(2x^2 y\,dy - (1 - xy^2)dx = 0\), \(x > 0\), \(y(2) = \sqrt{\log_e 2}\). Then \(\alpha + \beta - \gamma\) equals"),
  opts("0", "-1", "1", "3"),
  ["C"],
  p(r"\(2x^2 y\,dy = (1 - xy^2)dx\)",
    r"\(2x^2 y\frac{dy}{dx} = 1 - xy^2\)",
    r"\(2y\frac{dy}{dx} + \frac{1}{x}y^2 = \frac{1}{x^2}\)",
    r"Let \(y^2 = t\) \(\therefore 2y\frac{dy}{dx} = \frac{dt}{dx}\) \(\therefore \frac{dt}{dx} + \frac{1}{x}t = \frac{1}{x^2}\) Linear in t",
    r"\(\therefore\) I.F solution is \(= e^{\int \frac{dx}{x}} = e^{\ln x} = x\)",
    r"\(t \cdot x = \int \frac{1}{x^2}x\,dx + c\)",
    r"\(y^2 x = \ln x + c\)",
    r"\(\because y(2) = \sqrt{\ln 2}\) \(\therefore \ln 2 \cdot 2 = \ln 2 + c\) \(c = \ln 2\)",
    r"\(\therefore\) solution is \(xy^2 = \ln x + \ln 2\)",
    r"\(xy^2 = \ln 2x \Rightarrow 2x = e^{xy^2}\)",
    r"given solution is \(\alpha x = e^{x^\beta y^\gamma}\)",
    r"\(\therefore \alpha = 2, \beta = 1, \gamma = 2\)",
    r"\(\therefore \alpha + \beta - \gamma = 1\)"))

q(73, "Complex Numbers and Quadratic Equations",
  p(r"Let a, b be two real numbers such that \(ab < 0\). If the complex number \(\frac{1 + ai}{b + i}\) is unit modulus and \(a + ib\) lies on the circle \(|z - 1| = |2z|\), then a possible value of \(\frac{1 + [a]}{4b}\), where \([t]\) is greatest integer function, is"),
  opts(r"\(\frac{1}{2}\)", r"\(-\frac{1}{2}\)", "1", "-1"),
  ["A", "B", "C", "D"],
  p(r"\(ab < 0\), \(\left|\frac{1 + ai}{b + i}\right| = 1 \Rightarrow a = \pm b\) ___(1)",
    r"\(a + ib\) lies on \(|z - 1| = |2z|\)",
    r"\(\Rightarrow |a + ib - 1| = |2a + 2ib|\)",
    r"\(\Rightarrow a^2 - 2a + 1 + b^2 = 4a^2 + 4b^2\)",
    r"\(\Rightarrow 3a^2 + 3b^2 + 2a - 1 = 0\) ______ (2)",
    r"by (1) & (2) \(6a^2 + 2a - 1 = 0\)",
    r"\(a = \frac{-1 \pm \sqrt{7}}{6} \left\langle \begin{matrix} \frac{-1 + \sqrt{7}}{6} \\ \frac{-1 - \sqrt{7}}{6} \end{matrix}\right.\)",
    r"\([a] = 0\) or \(-1\)",
    r"\(b = -a\)",
    r"\(\frac{1 + [a]}{4b} = 0\) or \(\frac{+1}{4b}\) No option is correct"),
  status="BONUS",
  key="NTA and Resonance: Bonus",
  note="Both NTA and Resonance mark this Bonus; the working finds no option correct (the value is 0 or 1/(4b)). All four options are listed as accepted.")

at(8)

q(74, "Application of Derivatives",
  p(r"The sum of the absolute maximum and minimum values of the function \(f(x) = |x^2 - 5x + 6| - 3x + 2\) in the interval \([-1, 3]\) is equal to"),
  opts("12", "10", "24", "13"),
  ["B"],
  p(r"\(f(x) = \begin{cases} x^2 - 5x + 6 - 3x + 2 & , \ x \in (-\infty, 2) \cup [3, \infty) \\ -(x^2 - 5x + 6) - 3x + 2 & , \ x \in [2, 3] \end{cases}\)",
    r"\(\Rightarrow f(x) = \begin{cases} x^2 - 8x + 8 & , \ x \in (-\infty, 2) \cup [3, \infty) \\ -x^2 + 2x - 4 & , \ x \in [2, 3] \end{cases}\)",
    img(74, 8, (165, 455, 600, 728), "Graph of f(x): a curve through the origin region falling from the upper left, with the vertical guide lines at x = 2, 3 and 4, the minimum near x = 4, then rising to the right; the y-intercept (0, 8) and the point -1 on the x-axis are marked"),
    r"absolute maximum \(= f(-1) = (-1)^2 - 8(-1) + 8 = 17\)",
    r"absolute minimum \(= f(3) = -7\)",
    r"sum \(= 17 - 7 = 10\)"))

q(75, "Statistics",
  p(r"Let \(9 = x_1 \lt x_2 \lt \ldots \lt x_7\) in an A.P. with common difference d. If the standard deviation of \(x_1, x_2, \ldots, x_7\) is 4 and the mean is \(\bar{x}\), then \(\bar{x} + x_6\) is equal to"),
  opts(r"\(18\left(1 + \frac{1}{\sqrt{3}}\right)\)", r"\(2\left(9 + \frac{8}{\sqrt{7}}\right)\)", "34", "25"),
  ["C"],
  p(r"Mean \(\Rightarrow \bar{x} = \frac{\sum_{i=1}^{7} x_i}{7} = \frac{\frac{7}{2}[2a + 6d]}{7} = a + 3d = x_4\)",
    r"Variance \(= \frac{\sum_{i=1}^{7}(x_i - \bar{x})^2}{7} = (4)^2 \Rightarrow \frac{\sum_{i=1}^{7}(x_i - x_4)^2}{7} = 16\)",
    r"\(\Rightarrow \frac{(3d)^2 + (2d)^2 + d^2 + 0 + d^2 + (2d)^2 + (3d)^2}{7} = 16\)",
    r"\(= 4d^2 = 16 \Rightarrow d = 2\)",
    r"\(\Rightarrow \bar{x} = 9 + 3(2) = 15\)",
    r"& \(x_6 = a + 5d = 9 + 5(2) = 19 \Rightarrow \bar{x} + x_6 = 34\)"))

at(9)

q(76, "Integrals",
  p(r"The value of the integral \(\int_{-\pi/4}^{\pi/4} \frac{x + \frac{\pi}{4}}{2 - \cos 2x}dx\) is"),
  opts(r"\(\frac{\pi^2}{12\sqrt{3}}\)", r"\(\frac{\pi^2}{6}\)", r"\(\frac{\pi^2}{3\sqrt{3}}\)", r"\(\frac{\pi^2}{6\sqrt{3}}\)"),
  ["D"],
  p(r"\(I = \int_{-\pi/4}^{\pi/4} \frac{x + \frac{\pi}{4}}{2 - \cos 2x}dx\) ...................(1)",
    "replacing x by −x",
    r"\(\Rightarrow I = \int_{-\pi/4}^{\pi/4} \frac{-x + \frac{\pi}{4}}{2 - \cos 2x}dx\) ...................(2)",
    r"(1) + (2) \(\Rightarrow 2I = \int_{-\pi/4}^{\pi/4} \frac{\frac{\pi}{2}}{2 - \cos 2x}dx\)",
    r"\(I = \frac{\pi}{4}\int_{-\pi/4}^{\pi/4} \frac{dx}{2 - \cos 2x}\)",
    r"\(= \frac{\pi}{4} \cdot 2\int_0^{\pi/4} \frac{dx}{2 - \cos 2x} = \frac{\pi}{2}\int_0^{\pi/4} \frac{dx}{2 - \frac{1 - \tan^2 x}{1 + \tan^2 x}}\)",
    r"\(I = \frac{\pi}{2}\int_0^{\pi/4} \frac{\sec^2 x}{1 + 3\tan^2 x}dx\) Let \(\tan x = t\) \(\Rightarrow \sec^2 x\,dx = dt\)",
    r"\(= \frac{\pi}{2}\int_0^1 \frac{dt}{1 + 3t^2}\)",
    r"\(= \frac{\pi}{2} \cdot \frac{1}{\sqrt{3}}\left(\tan^{-1}\sqrt{3}t\right)_0^1 = \frac{\pi}{2\sqrt{3}}\left(\tan^{-1}\sqrt{3} - \tan^{-1}0\right)\)",
    r"\(I = \frac{\pi^2}{6\sqrt{3}}\)"))

q(77, "Conic Sections",
  p(r"Let \(P(x_0, y_0)\) be the point on the hyperbola \(3x^2 - 4y^2 = 36\) which is nearest to line \(3x + 2y = 1\). Then \(\sqrt{2}(y_0 - x_0)\) is equal to"),
  opts("-9", "3", "9", "-3"),
  ["A"],
  p(r"Equation of tangent at \((x_0, y_0)\) is \(T = 0\)",
    r"\(\Rightarrow 3xx_0 - 4yy_0 = 36\)",
    r"it should be parallel to \(3x + 2y = 1\)",
    r"\(\frac{3x_0}{4y_0} = \frac{-3}{2} \Rightarrow x_0 = -2y_0\)",
    r"\(\because (x_0, y_0)\) lies on curve \(\Rightarrow 3x_0^2 - 4y_0^2 = 36\)",
    r"\(\Rightarrow 3(-2y_0)^2 - 4y_0^2 = 36\)",
    r"\(\Rightarrow y_0^2 = \frac{9}{2} \Rightarrow y_0 = \pm\frac{3}{\sqrt{2}} \Rightarrow x_0 = \mp 3\sqrt{2}\)",
    r"Point \(\Rightarrow \left(3\sqrt{2}, -\frac{3}{\sqrt{2}}\right)\) or \(\left(-3\sqrt{2}, \frac{3}{\sqrt{2}}\right)\)",
    r"Nearest point is \(\left(3\sqrt{2}, -\frac{3}{\sqrt{2}}\right)\)",
    r"\(\Rightarrow \sqrt{2}(y_0 - x_0) = \sqrt{2}\left(\left(-\frac{3}{\sqrt{2}}\right) - 3\sqrt{2}\right) = -9\)"))

at(10)

q(78, "Probability",
  p("Two dice are thrown independently. Let A be the event that the number appeared on the first die is less than the number appeared on the second die, B be the event that the number appeared on first die is even and that on the second die is odd and C be the event that the number appeared on the first die is odd and that on second is even. Then"),
  opts("A and B are mutually exclusive",
       "the number of favourable cases of the events A, B and C are 15, 6 and 6 respectively",
       "B and C are independent",
       r"the number of favourable cases of the event \((A \cup B) \cap C\) is 6"),
  ["D"],
  p(r"A (I &lt; II) &nbsp; B (EO) &nbsp; C (OE)",
    r"\(n(A) = 15\), \(n(B) = 9\), \(n(C) = 9\)",
    r"\(n(A \cap B) = 3\), \(n(A \cap C) = 6\), \(n(B \cap C) = 0\)",
    r"\(n(A \cap B \cap C) = 0\)",
    r"\(n((A \cup B) \cap C) = n(A \cap C) + n(B \cap C) - n(A \cap B \cap C) = 6\)"))

q(79, "Relations and Functions",
  p(r"Let \(f : R - \{0, 1\} \rightarrow R\) be a function such that \(f(x) + f\left(\frac{1}{1 - x}\right) = 1 + x\). then \(f(2)\) is equal to"),
  opts(r"\(\frac{7}{3}\)", r"\(\frac{9}{2}\)", r"\(\frac{9}{4}\)", r"\(\frac{7}{4}\)"),
  ["C"],
  p(r"\(x = 2 \Rightarrow f(2) + f(-1) = 3\) ..............(1)",
    r"\(x = \frac{1}{2} \Rightarrow f\left(\frac{1}{2}\right) + f(2) = \frac{3}{2}\) ..............(2)",
    r"\(x = -1 \Rightarrow f(-1) + f\left(\frac{1}{2}\right) = 0\) ..............(3)",
    r"(2) \(-\) (3) \(\Rightarrow f(2) - f(-1) = \frac{3}{2}\) ..............(4)",
    r"(1) + (4) \(\Rightarrow 2f(2) = \frac{9}{2} \Rightarrow f(2) = \frac{9}{4}\)"))

at(11)

q(80, "Three Dimensional Geometry",
  p(r"Let the plane P pass through the intersection of the planes \(2x + 3y - z = 2\) and \(x + 2y + 3z = 6\), and be perpendicular to the plane \(2x + y - z + 1 = 0\). If d is the distance of P from the point \((-7, 1, 1)\), then \(d^2\) is equal to"),
  opts(r"\(\frac{25}{83}\)", r"\(\frac{250}{83}\)", r"\(\frac{15}{53}\)", r"\(\frac{250}{82}\)"),
  ["B"],
  p(r"A plane through intersection of \(2x + 3y - z = 2\) & \(x + 2y + 3z = 6\) is",
    r"\(2x + 3y - z - 2 + \lambda(x + 2y + 3z - 6) = 0\)",
    r"\(\Rightarrow (2 + \lambda)x + (3 + 2\lambda)y + (3\lambda - 1)z - (2 + 6\lambda) = 0\)",
    r"Plane is \(\perp\) to \(2x + y - z + 1 = 0\)",
    r"\(\therefore 2(2 + \lambda) + 1(3 + 2\lambda) - (3\lambda - 1) = 0\)",
    r"\(4 + 2\lambda + 3 + 2\lambda - 3\lambda + 1 = 0\)",
    r"\(\lambda = -8\)",
    r"\(\therefore\) plane is \(6x + 13y + 25z - 46 = 0\)",
    r"\(\therefore d = \frac{|-42 + 13 + 25 - 46|}{\sqrt{36 + 169 + 625}} = \frac{50}{\sqrt{830}}\)",
    r"\(\therefore d^2 = \frac{50 \times 50}{830} = \frac{250}{83}\)"))

q(81, "Permutations and Combinations",
  p("The total number of six digit numbers, formed using the digits 4, 5, 9 only and divisible by 6, is"),
  [], {"value": 81, "tolerance": 0},
  p("Unit digit must be 4 since number should be divisible by 2.",
    "Four out of remaining five places, each has 3 options and remaining one place will have only one option",
    r"so total number of six digit numbers \(= 3 \cdot 3 \cdot 3 \cdot 3 \cdot 1 = 81\)"))

q(82, "Permutations and Combinations",
  p(r"Number of integral solutions to the equation \(x + y + z = 21\) where \(x \ge 1, y \ge 3, z \ge 4\), is equal to"),
  [], {"value": 105, "tolerance": 0},
  p(r"\(x \ge 1, y \ge 3, z \ge 4 \Rightarrow x - 1 \ge 0, y - 3 \ge 0, z - 4 \ge 0\)",
    r"Let \(x - 1 = X, y - 3 = Y, z - 4 = Z\)",
    r"So \(x + y + z = 21\)",
    r"\(X + 1 + Y + 3 + Z + 4 = 21\)",
    r"\(X + Y + Z = 13\), \(X \ge 0, Y \ge 0, Z \ge 0\)",
    r"No. of integral solution \(= {}^{13 + 3 - 1}C_2 = {}^{15}C_2 = \frac{15 \times 14}{2} = 105\)"))

q(83, "Binomial Theorem",
  p(r"Let the sixth term in the binomial expansion of \(\left(\sqrt{2^{\log_2(10 - 3^x)}} + \sqrt[5]{2^{(x - 2)\log_2 3}}\right)^m\), in the increasing powers of \(2^{(x - 2)\log_2 3}\), be 21. If the binomial coefficients of the second, third and fourth terms in the expansion are respectively the first, third and fifth terms of an A.P., then the sum of the squares of all possible values of x is"),
  [], {"value": 4, "tolerance": 0},
  p(r"\(t_1 = {}^mC_1\), \(t_3 = {}^mC_2\), \(t_5 = {}^mC_3\)",
    r"\(\Rightarrow 2\,{}^mC_2 = {}^mC_1 + {}^mC_3\)",
    r"\(\Rightarrow 2 = \frac{{}^mC_1}{{}^mC_2} + \frac{{}^mC_3}{{}^mC_2}\)",
    r"\(\Rightarrow 2 = \frac{1}{\frac{m - 2 + 1}{2}} + \frac{m - 3 + 1}{3}\)",
    r"\(\Rightarrow 2 = \frac{2}{m - 1} + \frac{m - 2}{3}\)",
    r"\(\Rightarrow 6m - 6 = 6 + m^2 - 3m + 2\)",
    r"\(\Rightarrow m^2 - 9m + 14 = 0\)",
    r"\(\Rightarrow (m - 2)(m - 7) = 0\)",
    r"\(\Rightarrow m = 2\) & \(m = 7\)",
    r"\(\therefore m = 7\) \((m \ne 2)\)",
    r"Now \(\left(\sqrt{10 - 3^x} + \sqrt[5]{3^{(x - 2)}}\right)^7\)",
    r"\(t_6 = {}^7C_5 \cdot \left(\sqrt{(10 - 3^x)}\right)^2 \cdot 3^{x - 2} = 21\)",
    r"\((10 - 3^x) \cdot \frac{3^x}{9} = 1\)",
    r"\(10 \cdot 3^x - (3^x)^2 = 9\)",
    r"\(t^2 - 10t + 9 = 0\)",
    r"\((t - 1)(t - 9) = 0\)",
    r"\(t = 1, \ t = 9\)",
    r"\(3^x = 1, \ 3^x = 3^2\)",
    r"\(x = 0, \ x = 2\)",
    r"\(\therefore\) sum of squares \(= 0^2 + 2^2 = 4\)"),
  note="The PDF prints no options for this question (answer printed as (4), which is the value of the sum of squares), so it is entered as a numerical question.")

at(12)

q(84, "Binomial Theorem",
  p(r"If the term without x in the expansion of \(\left(x^{\frac{2}{3}} + \frac{\alpha}{x^3}\right)^{22}\) is 7315, then \(|\alpha|\) is equal to"),
  [], {"value": 1, "tolerance": 0},
  p(r"\(T_{r+1} = {}^{22}C_r \left(\frac{\alpha}{x^3}\right)^r \cdot \left(x^{\frac{2}{3}}\right)^{22 - r}\)",
    r"\(= {}^{22}C_r \cdot \alpha^r \cdot x^{\frac{44 - 11r}{3}}\)",
    r"for \(x^0 \Rightarrow r = 4\)",
    r"coefficient of \(x^0 = {}^{22}C_4 \cdot \alpha^4 = 7315\)",
    r"\(\Rightarrow \frac{22 \cdot 21 \cdot 20 \cdot 19}{4 \cdot 3 \cdot 2}\alpha^4 = 7315\)",
    r"\(\Rightarrow (11 \times 7 \times 5 \times 19)\alpha^4 = 7315\)",
    r"\(\Rightarrow \alpha^4 = 1\)",
    r"\(\Rightarrow |\alpha| = 1\)"))

at(13)

q(85, "Three Dimensional Geometry",
  p(r"The point of intersection C of the plane \(8x + y + 2z = 0\) and the line joining the points \(A(-3, -6, 1)\) and \(B(2, 4, -3)\) divides the line segment AB internally in the ration k : 1. If a, b, c (\(|a|, |b|, |c|\) are co-prime) are the direction ratios of the perpendicular from the point C on the line \(\frac{1 - x}{1} = \frac{y + 4}{2} = \frac{z + 2}{3}\) then \(|a + b + c|\) is equal to"),
  [], {"value": 10, "tolerance": 0},
  p(r"\(C\left(\frac{2k - 3}{k + 1}, \frac{4k - 6}{k + 1}, \frac{-3k + 1}{k + 1}\right)\)",
    r"C lies on \(8x + y + 2z = 0\)",
    r"\(\therefore 8(2k - 3) + (4k - 6) + 2(-3k + 1) = 0\)",
    r"\(16k - 24 + 4k - 6 - 6k + 2 = 0\)",
    r"\(14k = 28 \Rightarrow k = 2\)",
    r"\(\therefore C\) is \(\left(\frac{1}{3}, \frac{2}{3}, \frac{-5}{3}\right)\)",
    r"Any point on line \(\frac{x - 1}{-1} = \frac{y + 4}{2} = \frac{z + 2}{3}\) is \(D(1 - \lambda, -4 + 2\lambda, -2 + 3\lambda)\)",
    r"Drs of \(CD = 1 - \lambda - \frac{1}{3}, -4 + 2\lambda - \frac{2}{3}, -2 + 3\lambda + \frac{5}{3}\)",
    r"\(= \frac{2 - 3\lambda}{3}, \frac{-14 + 6\lambda}{3}, \frac{-1 + 9\lambda}{3}\)",
    r"CD \(\perp\) to line : \(-1(2 - 3\lambda) + 2(6\lambda - 14) + 3(9\lambda - 1) = 0\)",
    r"\(\Rightarrow -2 + 3\lambda + 12\lambda - 28 + 27\lambda - 3 = 0\)",
    r"\(42\lambda = 33 \Rightarrow \lambda = \frac{33}{42} = \frac{11}{14}\)",
    r"\(\therefore\) drs of \(CD = \frac{2 - \frac{33}{14}}{3}, \frac{-14 + \frac{66}{14}}{3}, \frac{-1 + \frac{99}{14}}{3}\)",
    r"\(= -5, -130, 85\)",
    r"\(= -1, -26, 17\)",
    r"\(\therefore (-1 - 26 + 17) = 10\)"),
  note="The working ends '(-1 - 26 + 17) = 10'; the sum is -10, so |a + b + c| = 10 as the question asks and the answer is unaffected.")

q(86, "Sequences and Series",
  p("The sum of common terms of the following three arithmetic progressions.",
    "3, 7, 11, 15, ………, 399",
    "2, 5, 8, 11, ………, 359 and",
    "2, 7, 12, 17, ………, 197",
    "is equal to"),
  [], {"value": 321, "tolerance": 0},
  p(r"\(S_1 = \{2, 5, 8, 11, 14, \_\_\_\_\_, 359\}\)",
    r"\(S_2 = \{3, 7, 11, 15, \_\_\_\_\_, 239\}\)",
    r"\(S_3 = \{7, 12, 17, 22, \_\_\_\_\_, 197\}\)",
    "common AP",
    r"\(S = \{47, 107, 167\}\)",
    "Hence sum of common AP = 321"),
  note="The sets in the printed working are garbled (labels, and S_2 ends at 239 instead of 399); the common terms 47, 107, 167 and the sum 321 are correct.")

at(14)

q(87, "Integrals",
  p(r"If \(\int_0^{\pi} \frac{5^{\cos x}\left(1 + \cos x \cos 3x + \cos^2 x + \cos^3 x \cos 3x\right)}{1 + 5^{\cos x}}dx = \frac{k\pi}{16}\), then k is equal to"),
  [], {"value": 13, "tolerance": 0},
  p(r"\(I = \int_0^{\pi} \frac{5^{\cos x}\left(1 + \cos x \cos 3x + \cos^2 x + \cos^3 x \cos 3x\right)}{1 + 5^{\cos x}}dx\)",
    r"Using \(x \to \pi - x\) and adding: \(2I = \int_0^{\pi}\left(1 + \cos x \cos 3x + \cos^2 x + \cos^3 x \cos 3x\right)dx = 2\int_0^{\pi/2}\left(1 + \cos x \cos 3x + \cos^2 x + \cos^3 x \cos 3x\right)dx\)",
    r"\(\Rightarrow I = \int_0^{\pi/2}\left(1 + \cos x \cos 3x + \cos^2 x + \cos^3 x \cos 3x\right)dx\)",
    r"\(= \frac{1}{2}\int_0^{\pi/2}\left(2 + \cos 4x + \cos 2x + 1 + \cos 2x + 2\cos 3x\left(\frac{\cos 3x + 3\cos x}{4}\right)\right)dx\)",
    r"\(= \frac{1}{2}\int_0^{\pi/2} 3\,dx + 0 + 0 + 0 + \frac{1}{4}\int_0^{\pi/2}(\cos^2 3x + 3\cos x \cos 3x)dx\)",
    r"\(= \frac{3\pi}{4} + \frac{1}{8}\int_0^{\pi/2}(1 + \cos 6x + 3(\cos 4x + \cos 2x))dx\)",
    r"\(= \frac{3\pi}{4} + \frac{1}{8} \cdot \frac{\pi}{2} = \frac{13\pi}{16} = \frac{k\pi}{16}\)",
    r"\(\Rightarrow k = 13\)"),
  key='Verified on review (printed key: 13)',
  note='The printed working ended with k = 26 because it lost the factor 1/2 from the x -> pi - x step; that step and the following lines were corrected. Direct evaluation gives I = 13pi/16, so k = 13, the printed key.')

q(88, "Conic Sections",
  p(r"If the x-intercept of a focal chord of the parabola \(y^2 = 8x + 4y + 4\) is 3, then the length of this chord is equal to"),
  [], {"value": 16, "tolerance": 0},
  p(r"\(y^2 = 8x + 4y + 4\)",
    r"\(y^2 - 4y = 8x + 4\)",
    r"\((y - 2)^2 = 8(x + 1)\)",
    r"\(a = 2\),",
    r"focus \((a, 0)\)",
    r"\(x + 1 = 2, y - 2 = 0\)",
    r"\(x = 1, y = 2\) \(\therefore\) focus is \((1, 2)\)",
    r"\(\therefore\) Eq. of focal chord is \(y - 2 = m(x - 1)\)",
    r"But \(y = 0 \Rightarrow -2 = m(3 - 1) \Rightarrow m = -1\)",
    r"\(\therefore\) Eq. of focal chord is \(y - 2 = -(x - 1)\)",
    r"L. of focal chord \(= 4a\csc^2\alpha\)",
    r"\(= 4 \cdot 2\csc^2(135^\circ)\)",
    r"\(= 8 \cdot (\sqrt{2})^2 = 16\)"))

at(15)

q(89, "Three Dimensional Geometry",
  p(r"Let \(\alpha x + \beta y + \gamma z = 1\) be the equation of a plane passing through the point \((3, -2, 5)\) and perpendicular to the line joining the points \((1, 2, 3)\) and \((-2, 3, 5)\). Then the value of \(\alpha\beta\gamma\) is equal to"),
  [], {"value": 6, "tolerance": 0},
  p(r"\(\alpha x + \beta y + \gamma z = 1\)",
    r"Drs of line \(A(1, 2, 3)\) & \(B(-2, 3, 5)\) is \(3, -1, -2\)",
    r"\(\therefore \frac{\alpha}{3} = \frac{\beta}{-1} = \frac{\gamma}{-2} = \lambda\)",
    r"\(\Rightarrow \alpha = 3\lambda, \beta = -\lambda, \gamma = -2\lambda\)",
    r"& \(3\alpha - 2\beta + 5\gamma = 1\)",
    r"\(\therefore 9\lambda + 2\lambda - 10\lambda = 1\) \(\therefore \lambda = 1\)",
    r"\(\therefore \alpha = 3, \beta = -1, \gamma = -2\) \(\therefore \alpha \cdot \beta \cdot \gamma = 6\)"))

q(90, "Conic Sections",
  p(r"The line \(x = 8\) is the directrix of the ellipse \(E : \frac{x^2}{a^2} + \frac{y^2}{b^2} = 1\) with the corresponding focus \((2, 0)\). If the tangent to E at the point P in the first quadrant passes through the point \((0, 4\sqrt{3})\) and intersects the x-axis at Q, then \((3PQ)^2\) is equal to"),
  [], {"value": 39, "tolerance": 0},
  p(r"\(E : \frac{x^2}{a^2} + \frac{y^2}{b^2} = 1\)",
    img(90, 15, (570, 640, 950, 950), "Ellipse centred at O with the focus S at (2, 0), the tangent from P on the ellipse meeting the x-axis at Q, and the directrix x = 8 as a vertical line"),
    r"\(ae = 2\)",
    r"\(\frac{a}{e} = 8\)",
    r"\(e = \frac{1}{2}\), \(a^2 = 16\), \(a = 4\)",
    r"\(b^2 = a^2(1 - e^2) = 16\left(1 - \frac{1}{4}\right) = 16 \times \frac{3}{4} = 12\)",
    r"\(\therefore\) Ellipse is \(\frac{x^2}{16} + \frac{y^2}{12} = 1\)",
    r"Tangent at P is \(\frac{x\cos\theta}{4} + \frac{y\sin\theta}{2\sqrt{3}} = 1\)",
    r"Passing through \((0, 4\sqrt{3})\)",
    r"\(\therefore 0 + \frac{4\sqrt{3}\sin\theta}{2\sqrt{3}} = 1\)",
    r"\(\sin\theta = \frac{1}{2} \Rightarrow \theta = 30^0\)",
    r"\(\therefore\) Tangent is \(\frac{x}{4} \cdot \frac{\sqrt{13}}{2} + \frac{y}{2\sqrt{3}} \cdot \frac{1}{2} = 1\)",
    r"\(\frac{\sqrt{3}x}{8} + \frac{y}{4\sqrt{3}} = 1\)",
    r"\(Q\left(\frac{8}{\sqrt{3}}, 0\right)\) &nbsp; \(P(4\cos\theta, 2\sqrt{3}\sin\theta)\)",
    r"\(P(2\sqrt{3}, \sqrt{3})\)",
    r"\(PQ = \sqrt{\left(\frac{8}{\sqrt{3}} - 2\sqrt{3}\right)^2 + 3} = \sqrt{\left(\frac{2}{\sqrt{3}}\right)^2 + 3} = \sqrt{\frac{4}{3} + 3}\)",
    r"\(= \sqrt{\frac{13}{3}}\)",
    r"\(PQ^2 = \frac{13}{3} \Rightarrow (3PQ)^2 = \frac{13}{3} \times 9 = 39\)"),
  note="The printed working has a slip: the tangent at theta = 30 degrees is written with sqrt(13)/2 where cos 30 degrees = sqrt(3)/2 should stand; the next line (sqrt(3)x/8 + y/(4 sqrt(3)) = 1) and the answer are correct.")

paper.save()
