"""2016 (offline) Maths (Q61-Q90), from Career Point's whole-paper questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2016-offline-mat")
q, img, at = paper.q, paper.img, paper.at

at(33)

q(61, "Relations and Functions",
  p(r"If \(f(x) + 2f\left(\frac{1}{x}\right) = 3x\), \(x \neq 0\), and \(S = \{x \in R : f(x) = f(-x)\}\); then S :"),
  opts("is an empty set", "contains exactly one element", "contains exactly two elements", "contains more than two elements"),
  ["C"],
  p(r"Given that \(f(x) + 2f\left(\frac{1}{x}\right) = 3x,\ x \neq 0\) ....(1)",
    r"Replace \(x \to \frac{1}{x}\) then \(2f(x) + f\left(\frac{1}{x}\right) = \frac{3}{x}\) ...(2)",
    r"from (1) &amp; (2)",
    r"\(f(x) = -x + \frac{2}{x}\)",
    r"\(\therefore f(-x) = x - \frac{2}{x}\)",
    r"\(f(x) = f(-x)\) (Given)",
    r"\(\Rightarrow -x + \frac{2}{x} = x - \frac{2}{x}\)",
    r"\(\Rightarrow 2x^2 = 4\)",
    r"\(\Rightarrow x^2 = 2\)",
    r"\(\Rightarrow x = \pm\sqrt{2}\)",
    "So numbers of solutions is equal to 2."))

q(62, "Complex Numbers and Quadratic Equations",
  p(r"A value of \(\theta\) for which \(\frac{2 + 3i\sin\theta}{1 - 2i\sin\theta}\) is purely imaginary, is :"),
  opts(r"\(\frac{\pi}{3}\)", r"\(\frac{\pi}{6}\)", r"\(\sin^{-1}\left(\frac{\sqrt{3}}{4}\right)\)", r"\(\sin^{-1}\left(\frac{1}{\sqrt{3}}\right)\)"),
  ["D"],
  p("For purely imaginary, real part of the given complex number should be zero.",
    r"\(\therefore \mathrm{Re}\left[\frac{2 + 3i\sin\theta}{1 - 2i\sin\theta}\right] = 0\)",
    r"\(\mathrm{Re}\left[\frac{2 + 3i\sin\theta}{1 - 2i\sin\theta} \times \frac{1 + 2i\sin\theta}{1 + 2i\sin\theta}\right] = 0\)",
    r"\(\mathrm{Re}\left[\frac{2 - 6\sin^2\theta}{1 + 4\sin^2\theta} + \frac{i7\sin\theta}{1 + 4\sin^2\theta}\right] = 0\)",
    r"\(\Rightarrow \frac{2 - 6\sin^2\theta}{1 + 4\sin^2\theta} = 0\)",
    r"\(\Rightarrow \sin^2\theta = \frac{1}{3}\)",
    r"\(\Rightarrow \sin\theta = \pm\frac{1}{\sqrt{3}}\)",
    r"\(\Rightarrow \theta = \sin^{-1}\left(\frac{1}{\sqrt{3}}\right),\ \sin^{-1}\left(-\frac{1}{\sqrt{3}}\right)\)"))

at(34)

q(63, "Complex Numbers and Quadratic Equations",
  p(r"The sum of all real values of x satisfying the equation \(\left(x^2 - 5x + 5\right)^{x^2 + 4x - 60} = 1\) is"),
  opts(r"\(3\)", r"\(-4\)", r"\(6\)", r"\(5\)"),
  ["A"],
  p(r"Given equation \(\left(x^2 - 5x + 5\right)^{x^2 + 4x - 60} = 1\)",
    r"<strong>Case I :</strong> \((1)^{\text{Any finite real number}} = 1\)",
    r"\(\therefore (x^2 - 5x + 5) = 1\) and \((x^2 + 4x - 60)\) = any finite real number",
    r"\(\Rightarrow (x^2 - 5x + 4) = 0\)",
    r"\(\Rightarrow (x - 1)(x - 4) = 0\)",
    r"\(x = 1, 4 \Rightarrow x = 1, 4\) satisfies given equation",
    r"<strong>Case II :</strong> \((-1)^{\text{even integer}} = 1\)",
    r"\(\therefore (x^2 - 5x + 5) = -1\) and \(x^2 + 4x - 60\) = even integer",
    r"\(\Rightarrow x^2 - 5x + 6 = 0\)",
    r"\(\Rightarrow x = 2, 3\)",
    r"Check (A) : At \(x = 2 \Rightarrow x^2 + 4x - 60 = -48\) (= even integer) \(\Rightarrow x = 2\) is root",
    r"Check (B) : At \(x = 3 \Rightarrow x^2 + 4x - 60 = -39 \neq\) even integer \(\Rightarrow x = 3\) is not root",
    r"<strong>Case III :</strong> \((\text{Any non zero real number})^0 = 1\)",
    r"\(\therefore (x^2 - 5x + 5)\) is any non zero real number and \(x^2 + 4x - 60 = 0\)",
    r"\(\Rightarrow (x + 10)(x - 6) = 0\)",
    r"\(\Rightarrow x = 6, -10\) are the roots",
    r"\(\therefore\) overall roots are \(1, 4, 2, -10, 6\)",
    r"Hence sum of roots \(= 1 + 4 + 2 + 6 - 10 = 3\)"))

at(35)

q(64, "Matrices",
  p(r"If \(A = \begin{bmatrix} 5a & -b \\ 3 & 2 \end{bmatrix}\) and \(A\,\mathrm{adj}\,A = AA^T\), then \(5a + b\) is equal to"),
  opts(r"\(-1\)", r"\(5\)", r"\(4\)", r"\(13\)"),
  ["B"],
  p(r"\(A = \begin{bmatrix} 5a & -b \\ 3 & 2 \end{bmatrix}\)",
    r"\(A.\mathrm{Adj}\,A = A.A^T\) (given)",
    r"\(\Rightarrow |A|(I_2) = \begin{bmatrix} 5a & -b \\ 3 & 2 \end{bmatrix} \cdot \begin{bmatrix} 5a & 3 \\ -b & 2 \end{bmatrix}\), \(\{\)using property \(A.\mathrm{Adj}\,A = |A| \cdot I_2\}\)",
    r"\(\Rightarrow (10a + 3b) \cdot \begin{bmatrix} 1 & 0 \\ 0 & 1 \end{bmatrix} = \begin{bmatrix} 25a^2 + b^2 & 15a - 2b \\ 15a - 2b & 13 \end{bmatrix}\), \(\{|A| = 10a + 3b\}\)",
    r"\(\Rightarrow \begin{bmatrix} 10a + 3b & 0 \\ 0 & 10a + 3b \end{bmatrix} = \begin{bmatrix} 25a^2 + b^2 & 15a - 2b \\ 15a - 2b & 13 \end{bmatrix}\)",
    r"\(\Rightarrow 15a - 2b = 0\) ...(1)",
    r"\(\Rightarrow 10a + 3b = 13\) ...(2)",
    r"\(\Rightarrow 25a^2 + b^2 = 13\) ...(3)",
    "By solving eq. (1) and (2)",
    r"\(a = \frac{2}{5};\ b = 3\)",
    "Check eq. (3)",
    r"Also at \(a = \frac{2}{5}\), \(b = 3\)",
    r"\(25a^2 + b^2 = \left(25 \times \frac{4}{25}\right) + 9 = 13\)",
    "satisfying equation (3)",
    r"\(\therefore 5a + b = \left(5 \times \frac{2}{5}\right) + 3 = 2 + 3 = 5\)"))

q(65, "Determinants",
  p("The system of linear equations",
    r"\(x + \lambda y - z = 0\)",
    r"\(\lambda x - y - z = 0\)",
    r"\(x + y - \lambda z = 0\)",
    "has a non-trivial solution for"),
  opts(r"infinitely many values of \(\lambda\)", r"exactly one value of \(\lambda\)",
       r"exactly two values of \(\lambda\)", r"exactly three values of \(\lambda\)"),
  ["D"],
  p(r"For non-trivial solution, \(\Delta = 0\)",
    r"\(\Delta = \begin{vmatrix} 1 & \lambda & -1 \\ \lambda & -1 & -1 \\ 1 & 1 & -\lambda \end{vmatrix} = 0\)",
    r"\(\Rightarrow 1(\lambda + 1) - \lambda(-\lambda^2 + 1) - 1(\lambda + 1) = 0\)",
    r"\(\Rightarrow \lambda^3 - \lambda = 0\)",
    r"\(\Rightarrow \lambda(\lambda^2 - 1) = 0\)",
    r"\(\Rightarrow \lambda = 0, 1, -1\)",
    r"\(\therefore\) exactly three values of \(\lambda\) exist for which the given system of linear equations has non-trivial solution."))

at(36)

q(66, "Permutations and Combinations",
  p("If all the words (with or without meaning) having five letters, formed using the letters of the word SMALL and arranged as in a dictionary; then the position of the word SMALL is :"),
  opts(r"\(46^{\text{th}}\)", r"\(59^{\text{th}}\)", r"\(52^{\text{nd}}\)", r"\(58^{\text{th}}\)"),
  ["D"],
  p("<strong>Method-I: Short Trick</strong>",
    "Arrange the letters alphabetically as A, L, L, M, S and count the words that come before SMALL, letter by letter:",
    r"\(\frac{4 \times 4!}{2!} + \frac{3 \times 3!}{2!} + \frac{0 \times 2!}{2!} + \frac{0 \times 1!}{2!} + (1 \times 0!)\)",
    r"\(= 48 + 9 + 0 + 0 + 1\)",
    r"\(= 58^{\text{th}}\) rank",
    "<strong>Method-II : Actual Method</strong>",
    r"(1) Words start with A \(\Rightarrow\) letters S, M, L, L fill the other four places: \(\frac{4!}{2!} = 12\)",
    r"(2) Words start with L \(\Rightarrow\) letters A, S, L, M fill the other four places: \(4! = 24\)",
    r"(3) Words start with M \(\Rightarrow\) letters A, S, L, L fill the other four places: \(\frac{4!}{2!} = 12\)",
    r"(4) Words start with SA \(\Rightarrow\) letters M, L, L fill the other three places: \(\frac{3!}{2!} = 3\)",
    r"(5) Words start with SL \(\Rightarrow\) letters A, M, L fill the other three places: \(3! = 6\)",
    r"(6) Words start with SMALL \(\Rightarrow 1\)",
    r"Total rank \(= 12 + 24 + 12 + 3 + 6 + 1 = 58\)"))

at(37)

q(67, "Binomial Theorem",
  p(r"If the number of terms in the expansion of \(\left(1 - \frac{2}{x} + \frac{4}{x^2}\right)^n\), \(x \neq 0\), is 28, then the sum of the coefficients of all the terms in this expansion, is"),
  opts(r"\(64\)", r"\(2187\)", r"\(243\)", r"\(729\)"),
  ["A", "B", "C", "D"],
  p("Given expansion",
    r"\(\left(1 - \frac{2}{x} + \frac{4}{x^2}\right)^n\), \(x \neq 0\)",
    r"\(\frac{(x^2 - 2x + 4)^n}{x^{2n}}\), \(x \neq 0\)",
    r"No. of terms in given polynomial \(= 2n + 1 = 28\)",
    r"\(n = \frac{27}{2}\) which is not possible",
    "<strong>If multinomial theorem is used then</strong>",
    r"\(\left(1 - \frac{2}{x} + \frac{4}{x^2}\right)^n = \frac{(x^2 - 2x + 4)^n}{x^{2n}}\)",
    r"then no. of terms \(= {}^{n+3-1}C_{3-1} = 28\)",
    r"\(\Rightarrow {}^{n+2}C_2 = 28 \Rightarrow \frac{(n + 2)(n + 1)}{2!} = 28\)",
    r"\(\Rightarrow (n + 2)(n + 1) = 8 \times 7\)",
    r"\(\Rightarrow n + 2 = 8\)",
    r"\(\Rightarrow n = 6\)",
    r"\(\therefore\) sum of coefficient (put \(x = 1\)) \(= \left(1 - \frac{2}{1} + \frac{4}{1}\right)^{n=6} = (3)^6 = 729\)",
    "Although, application of multinomial theorem for one variable expression is conceptually wrong, hence bonus must be awarded."),
  status="BONUS",
  key="Career Point: Bonus (marks to all); no option is marked correct",
  note=r"Career Point's answer is Bonus: with a single variable the number of terms is \(2n + 1 = 28\), which gives no integer n. Treating it as a multinomial gives n = 6 and sum of coefficients 729 (option D), but the source says this is conceptually wrong. All options are entered as accepted only because an answer is required.")

at(38)

q(68, "Sequences and Series",
  p(r"If the \(2^{\text{nd}}\), \(5^{\text{th}}\) and \(9^{\text{th}}\) terms of a non-constant A.P. are in G.P., then the common ratio of this G.P. is"),
  opts(r"\(\frac{8}{5}\)", r"\(\frac{4}{3}\)", r"\(1\)", r"\(\frac{7}{4}\)"),
  ["B"],
  p(r"Let a be the first term and d is the common difference of A.P.",
    r"Now \(2^{\text{nd}}\), \(5^{\text{th}}\) and \(9^{\text{th}}\) terms of A.P. are",
    r"\(T_2 = a + d\)",
    r"\(T_5 = a + 4d\)",
    r"\(T_9 = a + 8d\)",
    "These terms are in G.P.",
    r"\(\therefore (a + 4d)^2 = (a + d)(a + 8d)\)",
    r"\(\Rightarrow a^2 + 16d^2 + 8ad = a^2 + 9ad + 8d^2\)",
    r"\(\Rightarrow 8d^2 = ad\)",
    r"\(\Rightarrow 8d = a\) \((d \neq 0)\)",
    r"Now common ratio \(r = \frac{a + 4d}{a + d} = \frac{8d + 4d}{8d + d} = \frac{4}{3}\)"))

q(69, "Sequences and Series",
  p(r"If the sum of the first ten terms of the series \(\left(1\frac{3}{5}\right)^2 + \left(2\frac{2}{5}\right)^2 + \left(3\frac{1}{5}\right)^2 + 4^2 + \left(4\frac{4}{5}\right)^2 + \ldots\), is \(\frac{16}{5}m\), then m is equal to"),
  opts(r"\(102\)", r"\(101\)", r"\(100\)", r"\(99\)"),
  ["B"],
  p(r"\(\frac{1}{5^2}\left[8^2 + 12^2 + 16^2 + 20^2 + \ldots + \text{upto } 10 \text{ terms}\right] = \frac{16}{5}m\)",
    r"\(\frac{4^2}{5^2}\left[2^2 + 3^2 + \ldots + 11^2\right] = \frac{16}{5}m\)",
    r"\(\frac{1}{5}\left[(1^2 + 2^2 + \ldots + 11^2) - 1^2\right] = m\)",
    r"\(\frac{1}{5}\left[\left(\frac{11 \times 12 \times 23}{6} - 1\right)\right] = m\)",
    r"\((22 \times 23 - 1) = 5m\)",
    r"\(m = 101\)"))

at(39)

q(70, "Limits and Derivatives",
  p(r"Let \(p = \lim_{x \to 0^+} (1 + \tan^2\sqrt{x})^{\frac{1}{2x}}\) then \(\log p\) is equal to"),
  opts(r"\(2\)", r"\(1\)", r"\(\frac{1}{2}\)", r"\(\frac{1}{4}\)"),
  ["C"],
  p(r"Indeterminate form \(1^\infty\).",
    r"So \(p = e^{\lim_{x \to 0^+} (\tan^2\sqrt{x}) \cdot \frac{1}{2x}}\)",
    r"\(\Rightarrow p = e^{1/2}\)",
    r"\(\Rightarrow \log p = \frac{1}{2}\)"))

q(71, "Continuity and Differentiability",
  p(r"For \(x \in R\), \(f(x) = |\log 2 - \sin x|\) and \(g(x) = f(f(x))\), then :"),
  opts(r"g is not differentiable at \(x = 0\)", r"\(g'(0) = \cos(\log 2)\)", r"\(g'(0) = -\cos(\log 2)\)",
       r"g is differentiable at \(x = 0\) and \(g'(0) = -\sin(\log 2)\)"),
  ["B"],
  p(r"\(f(x) = \log 2 - \sin x\), \(\{\because\) when \(x \to 0,\ \log 2 - \sin x > 0\}\)",
    r"\(g(x) = \log 2 - \sin(\log 2 - \sin x)\)",
    r"\(\Rightarrow g'(x) = 0 + \cos(\log 2 - \sin x) \cdot \cos x\)",
    r"\(\Rightarrow g'(0) = \cos(\log 2)\)"))

at(40)

q(72, "Application of Derivatives",
  p(r"Consider \(f(x) = \tan^{-1}\left(\sqrt{\frac{1 + \sin x}{1 - \sin x}}\right)\), \(x \in \left(0, \frac{\pi}{2}\right)\). A normal to \(y = f(x)\) at \(x = \frac{\pi}{6}\) also passes through the point :"),
  opts(r"\((0, 0)\)", r"\(\left(0, \frac{2\pi}{3}\right)\)", r"\(\left(\frac{\pi}{6}, 0\right)\)", r"\(\left(\frac{\pi}{4}, 0\right)\)"),
  ["B"],
  p(r"\(f(x) = \tan^{-1}\sqrt{\frac{1 + \sin x}{1 - \sin x}}\), \(x \in \left(0, \frac{\pi}{2}\right)\)",
    r"\(f(x) = \tan^{-1}\left|\frac{\cos\frac{x}{2} + \sin\frac{x}{2}}{\cos\frac{x}{2} - \sin\frac{x}{2}}\right|\), \(\frac{x}{2} \in \left(0, \frac{\pi}{4}\right)\)",
    r"\(\Rightarrow f(x) = \tan^{-1}\left(\frac{\cos\frac{x}{2} + \sin\frac{x}{2}}{\cos\frac{x}{2} - \sin\frac{x}{2}}\right)\)",
    r"\(\Rightarrow f(x) = \tan^{-1}\tan\left(\frac{\pi}{4} + \frac{x}{2}\right)\)",
    r"\(\Rightarrow f(x) = \frac{\pi}{4} + \frac{x}{2}\)",
    r"\(\Rightarrow f'(x) = \frac{1}{2}\)",
    r"\(\Rightarrow\) Slope of tangent \(= \frac{1}{2}\)",
    r"\(\Rightarrow\) Slope of normal \(= -2\)",
    r"\(\therefore\) Equation of normal at \(\left(\frac{\pi}{6}, \frac{\pi}{3}\right)\) is",
    r"\(y - \frac{\pi}{3} = -2\left(x - \frac{\pi}{6}\right)\)",
    r"\(\Rightarrow y = -2x + \frac{2\pi}{3}\) passes through \(\left(0, \frac{2\pi}{3}\right)\)"))

at(41)

q(73, "Application of Derivatives",
  p("A wire of length 2 units is cut into two parts which are bent respectively to form a square of side = x units and a circle of radius = r units. If the sum of the areas of the square and the circle so formed is minimum, then :"),
  opts(r"\(2x = (\pi + 4)r\)", r"\((4 - \pi)x = \pi r\)", r"\(x = 2r\)", r"\(2x = r\)"),
  ["C"],
  p(img(73, 41, (185, 375, 500, 490), "a straight wire from O to P with a point Q on it; arrows show that the part OQ is bent into a circle of radius r units and the part QP into a square of side x units"),
    r"\(OQ + QP = 2\) (given)",
    r"\(\Rightarrow 4x + 2\pi r = 2\)",
    r"\(\Rightarrow 2x + \pi r = 1\) \(\ldots\) (1)",
    r"\(r = \frac{1 - 2x}{\pi}\)",
    r"Sum of areas \(= A = x^2 + \pi r^2\)",
    r"\(A = x^2 + \pi\frac{(1 - 2x)^2}{\pi^2}\)",
    r"\(\frac{dA}{dx} = 2x + \frac{2(1 - 2x)}{\pi}(-2)\)",
    r"\(\Rightarrow 2x - 4r = 0\)",
    r"\(\Rightarrow 4r = 2x\)",
    r"\(\Rightarrow 2r = x\)"))

q(74, "Integrals",
  p(r"The integral \(\int \frac{2x^{12} + 5x^9}{(x^5 + x^3 + 1)^3}\,dx\) is equal to -",
    "where C is an arbitrary constant."),
  opts(r"\(\frac{-x^5}{(x^5 + x^3 + 1)^2} + C\)", r"\(\frac{x^{10}}{2(x^5 + x^3 + 1)^2} + C\)",
       r"\(\frac{x^5}{2(x^5 + x^3 + 1)^2} + C\)", r"\(\frac{-x^{10}}{2(x^5 + x^3 + 1)^2} + C\)"),
  ["B"],
  p(r"\(I = \int \frac{2x^{12} + 5x^9}{(x^5 + x^3 + 1)^3}\,dx\)",
    r"\(I = \int \frac{\frac{2}{x^3} + \frac{5}{x^6}}{\left(1 + \frac{1}{x^2} + \frac{1}{x^5}\right)^3}\,dx\)",
    r"\(\{\) Let \(1 + \frac{1}{x^2} + \frac{1}{x^5} = t \Rightarrow \left(\frac{-2}{x^3} - \frac{5}{x^6}\right)dx = dt\}\)",
    r"\(\therefore I = \int \frac{-dt}{t^3}\)",
    r"\(\Rightarrow I = -\int t^{-3}\,dt\)",
    r"\(\Rightarrow I = \frac{-t^{-2}}{-2} + C = \frac{1}{2t^2} + C\)",
    r"\(\Rightarrow I = \frac{1}{2\left(1 + \frac{1}{x^2} + \frac{1}{x^5}\right)^2} + C\)",
    r"\(\Rightarrow I = \frac{x^{10}}{2(x^5 + x^3 + 1)^2} + C\)"))

at(42)

q(75, "Integrals",
  p(r"\(\lim_{n \to \infty}\left(\frac{(n + 1)(n + 2)\ldots 3n}{n^{2n}}\right)^{1/n}\) is equal to -"),
  opts(r"\(\frac{18}{e^4}\)", r"\(\frac{27}{e^2}\)", r"\(\frac{9}{e^2}\)", r"\(3\log 3 - 2\)"),
  ["B"],
  p(r"\(y = \left[\left(\frac{n + 1}{n}\right)\left(\frac{n + 2}{n}\right)\ldots\left(\frac{n + 2n}{n}\right)\right]^{1/n}\)",
    "Taking log both sides",
    r"\(\log y = \frac{1}{n}\sum_{r=1}^{2n} \log\left(1 + \frac{r}{n}\right)\)",
    r"\(\Rightarrow \log y = \int_0^2 \log(1 + x)\,dx\) \(\{\)Put \(1 + x = t \therefore dx = dt\}\)",
    r"\(\Rightarrow \log y = \int_1^3 \log t\,dt = \left[t\log t - t\right]_1^3\)",
    r"\(\Rightarrow \log y = 3\log 3 - 3 - [-1]\)",
    r"\(\Rightarrow \log y = \log 27 - 2\)",
    r"\(\Rightarrow y = e^{\log 27 - 2}\)",
    r"\(\Rightarrow y = 27e^{-2}\)"))

at(43)

q(76, "Application of Integrals",
  p(r"The area (in sq. units) of the region \(\{(x, y) : y^2 \ge 2x \text{ and } x^2 + y^2 \le 4x,\ x \ge 0,\ y \ge 0\}\) is -"),
  opts(r"\(\pi - \frac{4}{3}\)", r"\(\pi - \frac{8}{3}\)", r"\(\pi - \frac{4\sqrt{2}}{3}\)", r"\(\frac{\pi}{2} - \frac{2\sqrt{2}}{3}\)"),
  ["B"],
  p(img(76, 43, (185, 605, 460, 815), "the circle with centre (2, 0) and radius 2, and the parabola y squared equals 2x through the origin meeting the circle at P(2, 2) and Q(2, -2); the thin region in the first quadrant between the parabola and the circle, from the origin to P, is shaded"),
    r"\(\Rightarrow y^2 \ge 2x\) ...(1)",
    r"\(\Rightarrow x^2 + y^2 \le 4x\)",
    r"\(\Rightarrow x^2 - 4x + y^2 \le 0\)",
    r"\(\Rightarrow (x - 2)^2 + y^2 \le 2^2\) ...(2)",
    "for point of intersection",
    r"\(x^2 + 2x = 4x\)",
    r"\(x^2 - 2x = 0\)",
    r"\(x(x - 2) = 0\)",
    r"\(x = 0, 2\)",
    r"\(\therefore\) at \(x = 0,\ y = 0\) and at \(x = 2,\ y = \pm 2\)",
    r"\(\therefore P(2, 2)\) and \(Q(2, -2)\)",
    "Hence required area",
    r"\(= \int_0^2 \left(\sqrt{4x - x^2} - \sqrt{2x}\right)dx\)",
    r"\(= \int_0^2 \left(\sqrt{4 - (x - 2)^2} - \sqrt{2x}\right)dx\)",
    r"\(= \left[\frac{x - 2}{2}\sqrt{4x - x^2} + \frac{4}{2}\sin^{-1}\left(\frac{x - 2}{2}\right) - \frac{\sqrt{2}x^{3/2}}{3/2}\right]_0^2\)",
    r"\(= \left[-\sqrt{2}\,2^{3/2} \times \frac{2}{3} - \left(\frac{4}{2} \times \frac{-\pi}{2}\right)\right]\)",
    r"\(= \left[-\frac{4 \times 2}{3} + \pi\right] = \pi - \frac{8}{3}\)"))

at(44)

q(77, "Differential Equations",
  p(r"If a curve \(y = f(x)\) passes through the point \((1, -1)\) and satisfies the differential equation, \(y(1 + xy)dx = x\,dy\), then \(f\left(-\frac{1}{2}\right)\) is equal to -"),
  opts(r"\(-\frac{2}{5}\)", r"\(-\frac{4}{5}\)", r"\(\frac{2}{5}\)", r"\(\frac{4}{5}\)"),
  ["D"],
  p(r"\(y(1 + xy) = x\frac{dy}{dx}\)",
    r"\(\frac{dy}{dx} = \frac{y}{x} + y^2\)",
    r"\(\Rightarrow \frac{dy}{dx} - \frac{y}{x} = y^2\)",
    r"\(\Rightarrow \frac{1}{y^2}\frac{dy}{dx} - \frac{1}{x}\cdot\frac{1}{y} = 1\)  Let \(-\frac{1}{y} = t \Rightarrow \frac{1}{y^2}\frac{dy}{dx} = \frac{dt}{dx}\)",
    r"\(\frac{dt}{dx} + \frac{1}{x}\cdot t = 1\)",
    r"I.F. \(= e^{\int \frac{1}{x}dx} = e^{\ln x}\)",
    r"I.F. \(= x\)",
    "Solution of this differential equation is",
    r"\(\Rightarrow t.x = \int x\,dx\)",
    r"\(\Rightarrow tx = \frac{x^2}{2} + C\)",
    r"\(\Rightarrow -\frac{x}{y} = \frac{x^2}{2} + C\) this curve passes through \((1, -1)\) so",
    r"\(-(-1) = \frac{1}{2} + C \Rightarrow C = \frac{1}{2}\)",
    r"\(\Rightarrow -\frac{x}{y} = \frac{x^2}{2} + \frac{1}{2}\) ....(1)",
    r"from (1) at \(x = -\frac{1}{2}\)",
    r"\(\frac{1}{2y} = \frac{1}{8} + \frac{1}{2} \Rightarrow \frac{1}{y} = \frac{1}{4} + 1 \Rightarrow y = \frac{4}{5}\)"))

at(45)

q(78, "Straight Lines",
  p(r"Two sides of a rhombus are along the lines, \(x - y + 1 = 0\) and \(7x - y - 5 = 0\). If its diagonals intersect at \((-1, -2)\), then which one of the following is a vertex of this rhombus ?"),
  opts(r"\((-3, -9)\)", r"\((-3, -8)\)", r"\(\left(\frac{1}{3}, -\frac{8}{3}\right)\)", r"\(\left(-\frac{10}{3}, -\frac{7}{3}\right)\)"),
  ["C"],
  p(img(78, 45, (180, 545, 470, 675), "a rhombus ABCD with A at the lower left, B at the lower right, C at the upper right with coordinates (x1, y1) and D at the upper left; the diagonals AC and BD cross at the point P"),
    r"Equation of AB \(\Rightarrow x - y + 1 = 0\) \(\ldots\) (1)",
    r"Equation of AD \(\Rightarrow 7x - y - 5 = 0\) \(\ldots\) (2)",
    r"Solve (1) &amp; (2) \(\Rightarrow A(1, 2)\)",
    r"\(\because\) Point \(P(-1, -2)\) is the mid-point of the diagonals AC &amp; BD",
    r"\(\because AP = CP \Rightarrow C \Rightarrow \begin{cases} \frac{x_1 + 1}{2} = -1 \Rightarrow x_1 = -3 \\ \frac{y_1 + 2}{2} = -2 \Rightarrow y_1 = -6 \end{cases}\)",
    r"\(C(-3, -6)\)",
    r"\(\therefore\) Equation of BC \(\Rightarrow 7x - y + \lambda_1 = 0\)",
    "It's passes through the point C, then",
    r"\(\Rightarrow 7(-3) - (-6) + \lambda_1 = 0\)",
    r"\(\Rightarrow \lambda_1 = 15\)",
    r"\(\therefore\) Equation of BC is \(\Rightarrow 7x - y + 15 = 0\) \(\ldots\) (3)",
    r"Solve (1) &amp; (3) \(\Rightarrow B\left(\frac{-7}{3}, \frac{-4}{3}\right)\)",
    r"\(\therefore\) Equation of CD \(\Rightarrow x - y + \lambda_2 = 0\)",
    r"\(\Rightarrow x - y - 3 = 0\) \(\ldots\) (4)",
    r"Solve (2) &amp; (4) \(\Rightarrow D\left(\frac{1}{3}, \frac{-8}{3}\right)\)"))

at(46)

q(79, "Conic Sections",
  p(r"The centres of those circles which touch the circle, \(x^2 + y^2 - 8x - 8y - 4 = 0\), externally and also touch the x-axis, lie on :"),
  opts("a circle", "an ellipse which is not a circle", "a hyperbola", "a parabola"),
  ["D"],
  p(r"\(x^2 + y^2 - 8x - 8y - 4 = 0\) \(\ldots\) (1)",
    r"\(C_1\) = centre \((4, 4)\)",
    r"\(r_1\) = radius \(= \sqrt{16 + 16 + 4} = 6\)",
    img(79, 46, (185, 490, 500, 750), "circle (1) with centre C1(4, 4) passing near the origin O; a smaller circle (2) with centre C2 touches circle (1) externally, with C1C2 = r1 + r2, and touches the x-axis at M, where C2M is perpendicular to the x-axis"),
    r"Locus of the centre \(C_2(h, k) = ?\)",
    r"\(\because\) radius of circle (2) is \(r_2 = |k|\)",
    "&amp; circle (2) touches the circle (1) externally,",
    r"So, \(C_1C_2 = r_1 + r_2\)",
    r"\(\Rightarrow (h + 4)^2 + (k - 4)^2 = (6 + |k|)^2\)",
    r"\(\Rightarrow h^2 + 16 - 8h + k^2 + 16 - 8k = 36 + k^2 + 12|k|\)",
    r"\(\Rightarrow\) Replaced h by x &amp; k by y then",
    r"\(\Rightarrow x^2 - 8x - 8y - 12|y| - 4 = 0\)",
    r"\(\because |y| \Rightarrow \begin{cases} y; \text{ If } y \ge 0 \\ -y; \text{ If } y \lt 0 \end{cases}\)",
    r"<strong>Case (I) :</strong> If \(y \ge 0\) \(\Rightarrow x^2 - 8x - 20y - 4 = 0\)",
    r"<strong>Case (II) :</strong> If \(y \lt 0\) \(\Rightarrow x^2 - 8x + 4y - 4 = 0\)",
    "Both of these equations are the equation of parabola."),
  note=r"The printed working writes \((h + 4)^2\) for the distance squared from \(C_1(4, 4)\); it should be \((h - 4)^2\). The final locus is unaffected.")

at(47)

q(80, "Conic Sections",
  p(r"If one of the diameters of the circle, given by the equation, \(x^2 + y^2 - 4x + 6y - 12 = 0\), is a chord of a circle S, whose centre is at \((-3, 2)\), then the radius of S is -"),
  opts(r"\(5\sqrt{2}\)", r"\(5\sqrt{3}\)", r"\(5\)", r"\(10\)"),
  ["B"],
  p(img(80, 47, (180, 380, 500, 600), "a circle (1) with centre C1 and a vertical diameter AB, which is a chord of a larger dashed circle (2) with centre C2 to the right; the lines C1C2 and C2A are drawn"),
    r"\(x^2 + y^2 - 4x + 6y - 12 = 0\) \(\ldots\) (1)",
    r"centre \(C_1(2, -3)\)",
    r"radius \(r_1 = 5\)",
    r"&amp; centre of circle (2) is \(C_2(-3, 2)\)",
    r"\(\therefore C_1C_2 = \sqrt{(2 + 3)^2 + (-3 - 2)^2} = \sqrt{25 + 25} = 5\sqrt{2}\)",
    r"\(\therefore\) radius \((r_2)\) of circle (2) is",
    r"\(\Rightarrow r_2 = C_2A = \sqrt{C_1A^2 + C_1C_2^2} = \sqrt{5^2 + (5\sqrt{2})^2}\)",
    r"\(= \sqrt{25 + 50} = \sqrt{75} = 5\sqrt{3}\)"))

q(81, "Conic Sections",
  p(r"Let P be the point on the parabola, \(y^2 = 8x\) which is at a minimum distance from the centre C of the circle, \(x^2 + (y + 6)^2 = 1\). Then the equation of the circle, passing through C and having its centre at P is -"),
  opts(r"\(x^2 + y^2 - 4x + 8y + 12 = 0\)", r"\(x^2 + y^2 - x + 4y - 12 = 0\)",
       r"\(x^2 + y^2 - \frac{x}{4} + 2y - 24 = 0\)", r"\(x^2 + y^2 - 4x + 9y + 18 = 0\)"),
  ["A"],
  p(r"\(y^2 = 8x\)",
    r"Let, the point \(P(2t^2, 4t)\) lies on the parabola &amp; centre of the given circle is \(C(0, -6)\)",
    r"\(\therefore\) Distance between the points C &amp; P.",
    r"\(D = \sqrt{4t^4 + (4t + 6)^2}\)",
    "For minimum distance",
    r"\(\Rightarrow \frac{dD}{dt} = \frac{4(4t^3) + 2(4t + 6) \times 4}{2\sqrt{4t^4 + (4t + 6)^2}} = 0\)",
    r"\(4t^3 + 8t + 12 = 0\)",
    r"\(t^3 + 2t + 3 = 0\)",
    r"\(t^2(t + 1) - t(t + 1) + 3(t + 1) = 0\)",
    r"\((t^2 - t + 3)(t + 1) = 0\)",
    r"\(t = -1\)",
    r"\(\therefore\) point \(P(2, -4)\)",
    r"centre \(C(0, -6)\)",
    r"\(\therefore CP\) = radius of circle \(= \sqrt{4 + 4} = 2\sqrt{2}\)",
    r"\(\therefore\) Equation of circle \(\Rightarrow (x - 2)^2 + (y + 4)^2 = 8\)",
    r"\(x^2 - 4x + 4 + y^2 + 8y + 16 = 8\)",
    r"\(x^2 + y^2 - 4x + 8y + 12 = 0\)"),
  note=r"The printed working has typos: the distance is written as \(D = \sqrt{4 + 4 + (4t + 6)^2}\) (it should be \(\sqrt{4t^4 + (4t + 6)^2}\)), the derivative is garbled, and the last line reads \(x^2 + y^2 - 4x + 8y + 12 = 10\) instead of \(= 0\). The answer (option 1) is unaffected; the corrected forms are typed here.")

at(48)

q(82, "Conic Sections",
  p("The eccentricity of the hyperbola whose length of the latus rectum is equal to 8 and the length of its conjugate axis is equal to half of the distance between its foci, is -"),
  opts(r"\(\frac{4}{3}\)", r"\(\frac{4}{\sqrt{3}}\)", r"\(\frac{2}{\sqrt{3}}\)", r"\(\sqrt{3}\)"),
  ["C"],
  p(r"Let eqn. of hyperbola is \(\frac{x^2}{a^2} - \frac{y^2}{b^2} = 1\)",
    r"It's length of latus-rectum is \(\frac{2b^2}{a} = 8\)",
    r"\(\Rightarrow b^2 = 4a\) \(\ldots\)(1)",
    "&amp; length of it's conjugate axis = half of the distance between it's foci",
    r"\(\Rightarrow 2b = \frac{1}{2}(2ae)\)",
    r"\(\Rightarrow b = \frac{ae}{2}\) \(\ldots\)(2)",
    r"\(\because b^2 = a^2(e^2 - 1)\) \(\ldots\)(3)",
    "By eqn (2) &amp; (3)",
    r"\(\Rightarrow \frac{a^2e^2}{4} = a^2(e^2 - 1)\)",
    r"\(\Rightarrow e^2 - \frac{e^2}{4} = 1\)",
    r"\(\Rightarrow \frac{3e^2}{4} = 1\)",
    r"\(\Rightarrow e = \frac{2}{\sqrt{3}}\)"))

at(49)

q(83, "Three Dimensional Geometry",
  p(r"The distance of the point \((1, -5, 9)\) from the plane \(x - y + z = 5\) measured along the line \(x = y = z\) is :"),
  opts(r"\(3\sqrt{10}\)", r"\(10\sqrt{3}\)", r"\(\frac{10}{\sqrt{3}}\)", r"\(\frac{20}{3}\)"),
  ["B"],
  p(r"Given plane \(x - y + z = 5\) \(\ldots\)(1)",
    r"and line \(x = y = z\) \(\ldots\)(2)",
    img(83, 49, (225, 380, 520, 620), "a plane (Plane 1) with the point P(1, -5, 9) above it; a line through P parallel to the line x = y = z (Line 2) meets the plane at the point M"),
    r"\(\because\) Given line is parallel to line PM",
    r"\(\therefore\) DR's of line PM = DR's of given line \(= 1, 1, 1\)",
    r"\(\therefore\) Eqn. of line PM is \(\Rightarrow \frac{x - 1}{1} = \frac{y + 5}{1} = \frac{z - 9}{1} = \lambda\) (Let)",
    r"\(\therefore\) Coordinates of point M is \((\lambda + 1, \lambda - 5, \lambda + 9)\)",
    r"\(\because\) Point M lies on the plane \(x - y + z = 5\)",
    r"That's why \(\Rightarrow (\lambda + 1) - (\lambda - 5) + (\lambda + 9) = 5\)",
    r"\(\Rightarrow \lambda + 15 = 5\)",
    r"\(\lambda = -10\)",
    r"\(\therefore M(-9, -15, -1)\)",
    r"\(\therefore PM = \sqrt{(1 + 9)^2 + (-5 + 15)^2 + (9 + 1)^2} = \sqrt{100 + 100 + 100} = 10\sqrt{3}\)"))

q(84, "Three Dimensional Geometry",
  p(r"If the line, \(\frac{x - 3}{2} = \frac{y + 2}{-1} = \frac{z + 4}{3}\) lies in the plane, \(lx + my - z = 9\), then \(l^2 + m^2\) is equal to :"),
  opts(r"\(26\)", r"\(18\)", r"\(5\)", r"\(2\)"),
  ["D"],
  p(img(84, 50, (185, 140, 515, 315), "a line (Line 1) lying in the plane lx + my - z = 9 and passing through the point P on the plane"),
    r"\(\frac{x - 3}{2} = \frac{y + 2}{-1} = \frac{z + 4}{3}\) \(\ldots\)(1) lie on plane",
    "Let point P lies on line (1)",
    r"\(\therefore P(3, -2, -4)\)",
    r"\(\therefore\) Point P also lies on plane \(lx + my - z = 9\) \(\ldots\)(2)",
    r"\(3l - 2m + 4 = 9 \Rightarrow 3l - 2m = 5\) \(\ldots\)(3)",
    r"\(2l - m - 3 = 0 \Rightarrow 4l - 2m = 6\) \(\ldots\)(4)",
    r"On solving eq. (3) &amp; (4): \(-l = -1 \Rightarrow l = 1\), \(m = -1\)",
    r"\(\therefore l^2 + m^2 = 2\)"))

at(50)

q(85, "Vector Algebra",
  p(r"Let \(\vec{a}, \vec{b}\) and \(\vec{c}\) be three unit vectors such that \(\vec{a} \times (\vec{b} \times \vec{c}) = \frac{\sqrt{3}}{2}(\vec{b} + \vec{c})\). If \(\vec{b}\) is not parallel to \(\vec{c}\), then the angle between \(\vec{a}\) and \(\vec{b}\) is :"),
  opts(r"\(\frac{3\pi}{4}\)", r"\(\frac{\pi}{2}\)", r"\(\frac{2\pi}{3}\)", r"\(\frac{5\pi}{6}\)"),
  ["D"],
  p(r"\(\vec{a} \times (\vec{b} \times \vec{c}) = \frac{\sqrt{3}}{2}(\vec{b} + \vec{c})\)",
    r"\((\vec{a} \cdot \vec{c})\vec{b} - (\vec{a} \cdot \vec{b})\vec{c} = \frac{\sqrt{3}}{2}\vec{b} + \frac{\sqrt{3}}{2}\vec{c}\)",
    r"Now comparing both sides (\(\vec{b}\) and \(\vec{c}\) are not parallel)",
    r"\(\Rightarrow \vec{a} \cdot \vec{c} = \frac{\sqrt{3}}{2}\) &amp; \(\vec{a} \cdot \vec{b} = -\frac{\sqrt{3}}{2}\)",
    r"\(\because |\vec{a}| = |\vec{b}| = 1\) and if angle between \(\vec{a}\) and \(\vec{b}\) is \(\theta\) then",
    r"\(\cos\theta = -\frac{\sqrt{3}}{2}\)",
    r"\(\theta = \frac{5\pi}{6}\)"))

at(51)

q(86, "Statistics",
  p(r"If the standard deviation of the numbers 2, 3, a and 11 is 3.5, then which of the following is true ?"),
  opts(r"\(3a^2 - 26a + 55 = 0\)", r"\(3a^2 - 32a + 84 = 0\)", r"\(3a^2 - 34a + 91 = 0\)", r"\(3a^2 - 23a + 44 = 0\)"),
  ["B"],
  p(r"Observations are \(2, 3, a, 11\)",
    r"Mean \(\bar{x} = \frac{2 + 3 + a + 11}{4} = 4 + \frac{a}{4}\) and \(\sigma^2 = (3.5)^2 = 12.25\)",
    r"Now, \(\sigma^2 = \frac{1}{n}\sum_{i=1}^{n} x_i^2 - (\bar{x})^2\)",
    r"\(12.25 = \frac{1}{4}\left[4 + 9 + a^2 + 121\right] - \left(4 + \frac{a}{4}\right)^2\)",
    r"\(\Rightarrow 12.25 = \frac{134 + a^2}{4} - 16 - \frac{a^2}{16} - 2a\)",
    r"\(\Rightarrow 12.25 = 33.5 + \frac{a^2}{4} - 16 - \frac{a^2}{16} - 2a\)",
    r"\(\Rightarrow \frac{3a^2}{16} - 2a + 5.25 = 0\)",
    r"\(\Rightarrow 3a^2 - 32a + 84 = 0\)"))

q(87, "Probability",
  p(r"Let two fair six-faced dice A and B be thrown simultaneously. If \(E_1\) is the event that die A shows up four, \(E_2\) is the event that die B shows up two and \(E_3\) is the event that the sum of numbers on both dice is odd, then which of the following statements is NOT true ?"),
  opts(r"\(E_1\) and \(E_2\) are independent", r"\(E_2\) and \(E_3\) are independent",
       r"\(E_1\) and \(E_3\) are independent", r"\(E_1\), \(E_2\) and \(E_3\) are independent"),
  ["D"],
  p(r"\(P(E_1) = \frac{1}{6}\)  \(E_1\) = shows 4",
    r"\(P(E_2) = \frac{1}{6}\)  \(E_2\) = shows 2",
    r"\(P(E_3) = \frac{18}{36}\)  \(E_3\) = sum equal to odd on both dice",
    r"\(P(E_1 \cap E_2) = \frac{1}{36}\)  \(E_1 \cap E_2 = \{(4, 2)\}\)",
    r"\(P(E_1 \cap E_3) = \frac{3}{36}\)  \(E_1 \cap E_3 = \{(4, 1), (4, 3), (4, 5)\}\)",
    r"\(P(E_2 \cap E_3) = \frac{3}{36}\)  \(E_2 \cap E_3 = \{(2, 1), (2, 3), (2, 5)\}\)",
    r"\(E_1 \cap E_2 \cap E_3 = \{\ \}\)",
    "Check by options",
    r"(1) \(P(E_1 \cap E_2) = P(E_1) \times P(E_2)\): \(\frac{1}{36} = \frac{1}{6} \times \frac{1}{6} \Rightarrow E_1\) and \(E_2\) are independent \(\to\) True",
    r"(2) \(P(E_2 \cap E_3) = P(E_2) \times P(E_3)\): \(\frac{3}{36} = \frac{1}{6} \times \frac{18}{36} \Rightarrow E_2\) and \(E_3\) are independent \(\to\) True",
    r"(3) \(P(E_1 \cap E_3) = P(E_1) \times P(E_3)\): \(\frac{3}{36} = \frac{1}{6} \times \frac{18}{36} \Rightarrow E_1\) and \(E_3\) are independent \(\to\) True",
    r"(4) \(P(E_1 \cap E_2 \cap E_3) \neq P(E_1) \times P(E_2) \times P(E_3)\): \(0 \neq \frac{1}{6} \times \frac{1}{6} \times \frac{18}{36} \Rightarrow E_1, E_2, E_3\) are not independent \(\to\) False"))

at(52)

q(88, "Trigonometric Functions",
  p(r"If \(0 \le x \lt 2\pi\), then the number of real values of x, which satisfy the equation \(\cos x + \cos 2x + \cos 3x + \cos 4x = 0\), is :"),
  opts("3", "5", "7", "9"),
  ["C"],
  p(r"\(\cos x + \cos 2x + \cos 3x + \cos 4x = 0\)",
    r"\(\Rightarrow \frac{\cos\left[x + \left(\frac{4 - 1}{2}\right)x\right] \cdot \sin\left(\frac{4x}{2}\right)}{\sin\frac{x}{2}} = 0\) [By using series formula]",
    r"\(\Rightarrow \cos\frac{5x}{2} \cdot \sin 2x = 0\) But \(\left(\sin\frac{x}{2} \neq 0\right)\)",
    r"\(\therefore \sin 2x = 0 \Rightarrow 2x = n\pi \Rightarrow x = \frac{n\pi}{2},\ n \in I\)",
    r"\(\Rightarrow x = 0, \frac{\pi}{2}, \pi, \frac{3\pi}{2}, 2\pi\)",
    r"or \(\cos\frac{5x}{2} = 0 \Rightarrow \frac{5x}{2} = (2n + 1)\frac{\pi}{2} \Rightarrow x = (2n + 1)\frac{\pi}{5},\ n \in I\)",
    r"\(x = \frac{\pi}{5}, \frac{3\pi}{5}, \pi, \frac{7\pi}{5}, \frac{9\pi}{5}\)",
    r"But \(x = 0, 2\pi\) does not satisfy (\(\because \sin\frac{x}{2} \neq 0\))",
    r"\(\therefore\) Solutions are \(x = \frac{\pi}{2}, \pi, \frac{3\pi}{2}, \frac{\pi}{5}, \frac{3\pi}{5}, \frac{7\pi}{5}, \frac{9\pi}{5}\)",
    "7 solutions"))

at(53)

q(89, "Trigonometric Functions",
  p(r"A man is walking towards a vertical pillar in a straight path, at a uniform speed. At a certain point A on the path, he observes that the angle of elevation of the top of the pillar is \(30^\circ\). After walking for 10 minutes from A in the same direction, at a point B, he observes that the angle of elevation of the top of the pillar is \(60^\circ\). Then the time taken (in minutes) by him, from B to reach the pillar, is :"),
  opts("6", "10", "20", "5"),
  ["D"],
  p(img(89, 53, (185, 735, 470, 1000), "a vertical pillar CD of height h with its foot at C; the points A and B lie on the ground to the left of C in that order, with AB = x and BC = y; the angle of elevation of D is 30 degrees at A and 60 degrees at B"),
    r"In \(\Delta ACD\), \(\tan 30^\circ = \frac{h}{x + y}\)",
    r"\(\Rightarrow h = \frac{x + y}{\sqrt{3}}\)",
    r"Now in \(\Delta BCD\), \(\tan 60^\circ = \frac{h}{y}\)",
    r"\(\Rightarrow \sqrt{3}\,y = h \Rightarrow \sqrt{3}\,y = \frac{x + y}{\sqrt{3}} \Rightarrow x = 2y \Rightarrow y = \frac{x}{2}\)",
    r"Given that travelling time \(x = 10\) min",
    r"\(\therefore\) travelling time \(y = \frac{10}{2} = 5\) min"))

at(54)

q(90, "Sets",
  p(r"The Boolean Expression \((p \wedge \sim q) \vee q \vee (\sim p \wedge q)\) is equivalent to :"),
  opts(r"\(\sim p \wedge q\)", r"\(p \wedge q\)", r"\(p \vee q\)", r"\(p \vee \sim q\)"),
  ["C"],
  p(r"Truth table (columns: \(p\), \(q\), \(\sim p\), \(\sim q\), \((p \wedge \sim q)\), (1) \((\sim p \wedge q)\), \((p \wedge \sim q) \vee q\), \((p \wedge \sim q) \vee q \vee (\sim p \wedge q)\), (2) \(p \wedge q\), (3) \(p \vee q\), (4) \(p \vee \sim q\)):",
    "T T F F F F T T T T T",
    "T F F T T F T T F T T",
    "F T T F F T T T F T T",
    "F F T T F F F F F F T",
    r"The column of \((p \wedge \sim q) \vee q \vee (\sim p \wedge q)\) matches that of (3) \(p \vee q\)."))

paper.save()
