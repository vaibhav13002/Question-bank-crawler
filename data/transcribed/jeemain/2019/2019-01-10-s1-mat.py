"""10 Jan 2019 Shift 1, Maths (Q1-Q30), from Career Point's whole-paper questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2019-01-10-s1-mat")
q, img, at = paper.q, paper.img, paper.at

at(30)

q(1, "Sets",
  p(r"In a class of 140 students numbered 1 to 140, all even numbered students opted Mathematics course, those whose number is divisible by 3 opted Physics course and those whose number is divisible by 5 opted Chemistry course. Then the number of students who did not opt for any of the three courses is :"),
  opts(r"42", r"102", r"1", r"38"),
  ["D"],
  p(r"Maths \(= \{2, 4, 6, 8, \ldots, 138, 140\} \Rightarrow n(M) = 70\)",
    r"Physics \(= \{3, 6, 9, \ldots, 138\} \Rightarrow n(P) = 46\)",
    r"Maths & physics \(= \{6, 12, 18, \ldots, 138\} \Rightarrow n(M \cap P) = 23\)",
    r"Chem. \(= \{5, 10, 15, 20, \ldots, 140\} \Rightarrow n(C) = 28\)",
    r"Maths & Chem \(= \{10, 20, \ldots, 140\} \Rightarrow n(M \cap C) = 14\)",
    r"Phy & Chem \(= \{15, 30, \ldots, 135\} \Rightarrow n(P \cap C) = 9\)",
    r"All three subject \(= \{30, 60, \ldots, 120\} = 4 \Rightarrow n(P \cap C \cap M) = 4 = n(\cup) - n(P \cup C \cup M)\)",
    r"Number of students without any subject opted \(= 140 - (70) - 46 - 28 + 23 + 14 + 9 - 4 = 0 = 42 - 4 = 38\)"))

q(2, "Vector Algebra",
  p(r"Let \(\vec{a} = 2\hat{i} + \lambda_1\hat{j} + 3\hat{k}\), \(\vec{b} = 4\hat{i} + (3 - \lambda_2)\hat{j} + 6\hat{k}\), and \(\vec{c} = 3\hat{i} + 6\hat{j} + (\lambda_3 - 1)\hat{k}\) be three vectors such that \(\vec{b} = 2\vec{a}\) and \(\vec{a}\) is perpendicular to \(\vec{c}\). Then a possible value of \((\lambda_1, \lambda_2, \lambda_3)\) is -"),
  opts(r"\((1, 5, 1)\)", r"\((1, 3, 1)\)", r"\(\left(-\frac{1}{2}, 4, 0\right)\)", r"\(\left(\frac{1}{2}, 4, -2\right)\)"),
  ["C"],
  p(r"\(\vec{a} \cdot \vec{c} = 0 \Rightarrow 6 + 6\lambda_1 + 3(\lambda_3 - 1) = 0\)",
    r"\(\Rightarrow \lambda_3 = -2\lambda_1 - 1\)",
    r"\(\vec{b} = 2\vec{a} \Rightarrow 3 - \lambda_2 = 2\lambda_1\)",
    r"\(\Rightarrow \lambda_2 = 3 - 2\lambda_1\)",
    r"Let \(\lambda_1 = 1\) ; \(\lambda_2 = 1\) ; \(\lambda_3 = -3\)",
    r"\(\lambda_1 = -\frac{1}{2}\) ; \(\lambda_2 = 4\) ; \(\lambda_3 = 0\)",
    r"\(\lambda_1 = \frac{1}{2}\) ; \(\lambda_2 = 2\) ; \(\lambda_3 = -2\)"))

at(31)

q(3, "Principle of Mathematical Induction",
  p(r"Consider the statement : \"\(P(n) : n^2 - n + 41\) is prime\". Then which one of the following is true ?"),
  opts(r"\(P(5)\) is false but \(P(3)\) is true", r"Both \(P(3)\) and \(P(5)\) are true",
       r"\(P(3)\) is false but \(P(5)\) is true", r"Both \(P(3)\) and \(P(5)\) are false"),
  ["B"],
  p(r"\(P(n) = n^2 - n + 41\)",
    r"\(P(5) = 25 - 5 + 41 = 61\)",
    r"\(P(3) = 9 - 3 + 41 = 47\)",
    r"Both true"))

q(4, "Conic Sections",
  p(r"If a circle C passing through the point \((4, 0)\) touches the circle \(x^2 + y^2 + 4x - 6y = 12\) externally at the point \((1, -1)\), then the radius of C is -"),
  opts(r"\(5\)", r"\(2\sqrt{5}\)", r"\(4\)", r"\(\sqrt{57}\)"),
  ["A"],
  p(img(4, 31, (185, 555, 380, 665), "two circles touching externally at the point (1, -1): the small circle C on the left, with S2 marked inside it, and the larger circle S1 on the right"),
    r"Circle C \(\quad S_1 + \lambda S_2 = 0\)",
    r"\(x^2 + y^2 + 4x - 6y - 12 + \lambda\left((x - 1)^2 + (y + 1)^2\right) = 0\)",
    r"it passes through \((4, 0)\)",
    r"\(16 + 0 + 16 - 0 - 12 + \lambda(9 + 1) = 0\)",
    r"\(\lambda = -2\)",
    r"\(x^2 + y^2 + 4x - 6y - 12 - 2(x^2 + y^2 - 2x + 2y + 2) = 0\)",
    r"\(x^2 + y^2 - 8x + 10y + 16 = 0\)",
    r"\(r = \sqrt{16 + 25 - 16} = 5\)"))

q(5, "Conic Sections",
  p(r"If the parabolas \(y^2 = 4b(x - c)\) and \(y^2 = 8ax\) have a common normal, then which one of the following is a valid choice for the ordered triad \((a, b, c)\) ?"),
  opts(r"\((1, 1, 3)\)", r"\((1, 1, 0)\)", r"\(\left(\frac{1}{2}, 2, 0\right)\)", r"\(\left(\frac{1}{2}, 2, 3\right)\)"),
  ["A"],
  p(r"\(y^2 = 8ax\) Normal \(y = mx - 4am - 2am^3\) \(\quad\ldots..(1)\)",
    r"\(y^2 = 4b(x - c)\) Normal \(y = m'(x - c) - 2bm' - bm'^3\)",
    r"\(y = m'x - m'c - 2bm' - bm'^3\) \(\quad\ldots..(2)\)",
    r"For common normal ; compare eq.(1) & eq.(2)",
    r"\(\frac{1}{1} = \frac{m}{m'} = \frac{4am + 2am^3}{m'c + 2bm' + bm'^3}\)",
    r"\(m = m'\) ; \(m'c + 2bm' + bm'^3 = 4am + 2am^3\)",
    r"\(m\left(m^2(2a - b) + 4a - 2b - c\right) = 0\)",
    r"Case(I) \(m = 0\)",
    r"x-axis is common normal of both curve",
    r"All option are correct \((1), (2), (3), (4)\)",
    r"Case (II) \(m \ne 0\)",
    r"\(m^2 = \frac{2b + c - 4a}{2a - b} \gt 0\)",
    r"\(= \frac{c}{2a - b} - 2 \gt 0\)",
    r"Only option \((1)\), \((1, 1, 3)\) satisfy it"),
  status="NEEDS_REVIEW",
  key="Career Point answer key (prints \"[1] or [1, 2, 3, 4]\"; recorded as option 1)",
  note="The source prints the answer as \"[1] or [1, 2, 3, 4]\": for m = 0 (the x-axis is a common normal) all four options work, while for m ≠ 0 only option 1 does. Recorded as option A; the key is in doubt.")

at(32)

q(6, "Three Dimensional Geometry",
  p(r"The plane passing through the point \((4, -1, 2)\) and parallel to the lines \(\frac{x + 2}{3} = \frac{y - 2}{-1} = \frac{z + 1}{2}\) and \(\frac{x - 2}{1} = \frac{y - 3}{2} = \frac{z - 4}{3}\) also passes through the point -"),
  opts(r"\((1, 1, -1)\)", r"\((1, 1, 1)\)", r"\((-1, -1, -1)\)", r"\((-1, -1, 1)\)"),
  ["B"],
  p(r"Normal of plane \(= \begin{vmatrix} \hat{i} & \hat{j} & \hat{k} \\ 3 & -1 & 2 \\ 1 & 2 & 3 \end{vmatrix} = \hat{i}(-3 - 4) - \hat{j}(9 - 2) + \hat{k}(6 + 1)\)",
    r"\(= -7\hat{i} - 7\hat{j} + 7\hat{k}\)",
    r"D.r.s. of normal of plane \(= 1, 1, -1\)",
    r"Eq. of plane \(1(x - 4) + 1(y + 1) - 1(z - 2) = 0\)",
    r"\(x + y - z - 1 = 0\)",
    r"Option (2) point \((1, 1, 1)\) satisfy it"))

q(7, "Integrals",
  p(r"Let \(n \ge 2\) be a natural number and \(0 \lt \theta \lt \frac{\pi}{2}\). Then \(\displaystyle\int \frac{(\sin^n\theta - \sin\theta)^{1/n}\cos\theta}{\sin^{n+1}\theta}\, d\theta\) is equal to -",
    r"(where C is a constant of integration)"),
  opts(r"\(\frac{n}{n^2 - 1}\left(1 + \frac{1}{\sin^{n-1}\theta}\right)^{\frac{n+1}{n}} + C\)",
       r"\(\frac{n}{n^2 - 1}\left(1 - \frac{1}{\sin^{n+1}\theta}\right)^{\frac{n+1}{n}} + C\)",
       r"\(\frac{n}{n^2 - 1}\left(1 - \frac{1}{\sin^{n-1}\theta}\right)^{\frac{n+1}{n}} + C\)",
       r"\(\frac{n}{n^2 + 1}\left(1 - \frac{1}{\sin^{n-1}\theta}\right)^{\frac{n+1}{n}} + C\)"),
  ["C"],
  p(r"put \(\sin\theta = t \Rightarrow \cos\theta\, d\theta = dt\)",
    r"\(I = \displaystyle\int \frac{(t^n - t)^{1/n}}{t^{n+1}}\, dt = \int \frac{\left(1 - \frac{1}{t^{n-1}}\right)^{1/n}}{t^n}\, dt\)",
    r"\(= \displaystyle\int x^{1/n} \frac{dx}{(n - 1)}\) \(\qquad\) put \(1 - \frac{1}{t^{n-1}} = x\)",
    r"\(\Rightarrow (n - 1)t^{-(n-1)-1}\, dt = dx \Rightarrow (n - 1)\frac{dt}{t^n} = dx\)",
    r"\(= \frac{1}{(n - 1)} \frac{x^{\frac{1}{n} + 1}}{\frac{1}{n} + 1} + C\)",
    r"\(= \frac{n}{n^2 - 1}\left(1 - \frac{1}{\sin^{n-1}\theta}\right)^{\frac{n+1}{n}} + C\)"))

at(33)

q(8, "Statistics",
  p(r"The mean of five observations is 5 and their variance is 9.20. If three of the given five observations are 1, 3 and 8, then a ratio of other two observations is -"),
  opts(r"\(6 : 7\)", r"\(10 : 3\)", r"\(4 : 9\)", r"\(5 : 8\)"),
  ["C"],
  p(r"\(\mu = 5\); variance \(= 9.20\)",
    r"\(\mu = \frac{1 + 3 + 8 + x_1 + x_2}{5} = 5 \Rightarrow x_1 + x_2 = 13\)",
    r"\(9.20 = \frac{1}{n}\Sigma x_i^2 - \mu^2 \Rightarrow \Sigma x_i^2 = (9.20 + 25)5\)",
    r"\(1 + 9 + 64 + x_1^2 + x_2^2 = 171\)",
    r"\(x_1^2 + x_2^2 = 97 \Rightarrow x_1^2 + (13 - x_1)^2 = 97\)",
    r"\((x_1 - 9)(x_1 - 4) = 0\)",
    r"\(x_1 = 9\) ; \(x_2 = 4\)",
    r"\(x_1 = 4\) ; \(x_2 = 9\)",
    r"\(x_1 : x_2 = 4 : 9\) or \(9 : 4\)"))

q(9, "Determinants",
  p(r"If the system of equations",
    r"\(x + y + z = 5\)",
    r"\(x + 2y + 3z = 9\)",
    r"\(x + 3y + \alpha z = \beta\)",
    r"has infinitely many solutions, then \(\beta - \alpha\) equals -"),
  opts(r"\(8\)", r"\(21\)", r"\(18\)", r"\(5\)"),
  ["A"],
  p(r"\(\Delta = \begin{vmatrix} 1 & 1 & 1 \\ 1 & 2 & 3 \\ 1 & 3 & \alpha \end{vmatrix} = 2\alpha + 3 + 3 - 2 - 9 - \alpha = 0\)",
    r"\(\Rightarrow \alpha = 5\)",
    r"Here \(P_1 + P_3 = 2P_2\)",
    r"For \(\infty\) solution",
    r"\(\frac{5 + \beta}{2} = 9 \Rightarrow \beta = 13\) \(\quad\therefore \beta - \alpha = 8\)"))

at(34)

q(10, "Complex Numbers and Quadratic Equations",
  p(r"If \(5, 5r, 5r^2\) are the lengths of the sides of a triangle, then r cannot be equal to -"),
  opts(r"\(\frac{7}{4}\)", r"\(\frac{5}{4}\)", r"\(\frac{3}{4}\)", r"\(\frac{3}{2}\)"),
  ["A"],
  p(r"Sum of two sides \(\gt\) third side",
    r"\(5 + 5r \gt 5r^2 \Rightarrow r^2 - r - 1 \lt 0\)",
    r"\(\left(r - \frac{1}{2}\right)^2 - \frac{5}{4} \lt 0\)",
    r"\(\left(r - \frac{1}{2} + \frac{\sqrt{5}}{2}\right)\left(r - \frac{1}{2} - \frac{\sqrt{5}}{2}\right) \lt 0\)",
    r"\(\frac{1 - \sqrt{5}}{2} \lt r \lt \frac{1 + \sqrt{5}}{2} \approx 1.618\)",
    r"\(\frac{7}{4} \gt \frac{1 + \sqrt{5}}{2}\)"))

q(11, "Probability",
  p(r"An unbiased coin is tossed. If the outcome is a head then a pair of unbiased dice is rolled and the sum of the numbers obtained on them is noted. If the toss of the coin results in tail then a card from a well-shuffled pack of nine cards numbered 1, 2, 3, \(\ldots\), 9 is randomly picked and the number on the card is noted. The probability that the noted number is either 7 or 8 is -"),
  opts(r"\(\frac{19}{36}\)", r"\(\frac{15}{72}\)", r"\(\frac{13}{36}\)", r"\(\frac{19}{72}\)"),
  ["D"],
  p(r"Sum of number of dice is 7",
    r"\((1, 6)\), \((2, 5)\), \((3, 4)\)",
    r"\((6, 1)\), \((5, 2)\), \((4, 3)\)",
    r"Sum of number of dice is 8",
    r"\((2, 6)\), \((3, 5)\), \((4, 4)\), \((6, 2)\), \((5, 3)\)",
    r"\(P(\text{sum } 7 \text{ or } 8) = \frac{11}{36}\)",
    r"(Head + dice sum 7 or 8) \(\qquad\) (tail 1 + 7 or 8 appear)",
    r"\(P(A) = \frac{1}{2}\left(\frac{11}{36}\right) + \frac{1}{2}\left(\frac{2}{9}\right)\)",
    r"\(= \frac{11}{72} + \frac{1}{9} = \frac{19}{72}\)"))

q(12, "Continuity and Differentiability",
  p(r"Let \(f : R \to R\) be a function such that \(f(x) = x^3 + x^2 f'(1) + x f''(2) + f'''(3)\), \(x \in R\). Then \(f(2)\) equals -"),
  opts(r"\(30\)", r"\(-2\)", r"\(-4\)", r"\(8\)"),
  ["B"],
  p(r"\(f(x) = x^3 + x^2 f'(1) + x f''(2) + f'''(3)\), \(x \in R\)",
    r"\(f'(x) = 3x^2 + 2x f'(1) + f''(2) \Rightarrow f'(1) = 3 + 2f'(1) + f''(2)\)",
    r"\(\Rightarrow f'(1) + f''(2) + 3 = 0\)",
    r"\(f''(x) = 6x + 2f'(1) \Rightarrow f''(2) = 12 + 2f'(1)\)",
    r"\(\Rightarrow -f'(1) - 3 = 12 + 2f'(1)\)",
    r"\(\Rightarrow f'(1) = -5\) ; \(f''(2) = 2\)",
    r"\(f'''(x) = 6 \Rightarrow f'''(3) = 6\)",
    r"\(f(x) = x^3 - 5x^2 + 2x + 6\)",
    r"\(f(2) = 8 - 20 + 4 + 6 = -2\)"))

at(35)

q(13, "Conic Sections",
  p(r"The equation of a tangent to the hyperbola \(4x^2 - 5y^2 = 20\) parallel to the line \(x - y = 2\) is -"),
  opts(r"\(x - y + 9 = 0\)", r"\(x - y - 3 = 0\)", r"\(x - y + 1 = 0\)", r"\(x - y + 7 = 0\)"),
  ["C"],
  p(r"\(\frac{x^2}{5} - \frac{y^2}{4} = 1\) \(\qquad\) \(x - y = 2\)",
    r"\(y = mx \pm \sqrt{a^2m^2 - b^2}\) \(\qquad\) \(m = 1\)",
    r"\(y = x \pm \sqrt{5 - 4}\)",
    r"\(x - y \pm 1 = 0\)"))

q(14, "Differential Equations",
  p(r"If \(\frac{dy}{dx} + \frac{3}{\cos^2 x}\,y = \frac{1}{\cos^2 x}\), \(x \in \left(\frac{-\pi}{3}, \frac{\pi}{3}\right)\) and \(y\left(\frac{\pi}{4}\right) = \frac{4}{3}\), then \(y\left(-\frac{\pi}{4}\right)\) equals -"),
  opts(r"\(\frac{1}{3} + e^6\)", r"\(\frac{1}{3}\)", r"\(\frac{1}{3} + e^3\)", r"\(-\frac{4}{3}\)"),
  ["A"],
  p(r"\(\frac{dy}{dx} + 3\sec^2 x\, y = \sec^2 x\) \(\qquad\) \(x \in \left(-\frac{\pi}{3}, \frac{\pi}{3}\right)\)",
    r"\(IF = e^{\int 3\sec^2 x\, dx} = e^{3\tan x}\)",
    r"\(y e^{3\tan x} = \displaystyle\int e^{3\tan x}\sec^2 x\, dx\)",
    r"\(y e^{3\tan x} = \displaystyle\int e^t \frac{dt}{3}\) \(\qquad\) put \(3\tan x = t \Rightarrow 3\sec^2 x\, dx = dt\)",
    r"\(y e^{3\tan x} = \frac{e^t}{3} + C = \frac{e^{3\tan x}}{3} + C\)",
    r"\(y\left(\frac{\pi}{4}\right) = \frac{4}{3} \Rightarrow \frac{4}{3}e^3 = \frac{e^3}{3} + C \Rightarrow C = e^3\)",
    r"\(y\left(\frac{-\pi}{4}\right)e^{-3} = \frac{e^{-3}}{3} + e^3 \Rightarrow y\left(\frac{-\pi}{4}\right) = \frac{1}{3} + e^6\)"))

at(36)

q(15, "Straight Lines",
  p(r"A point P moves on the line \(2x - 3y + 4 = 0\). If \(Q(1, 4)\) and \(R(3, -2)\) are fixed points, then the locus of the centroid of \(\Delta PQR\) is a line -"),
  opts(r"parallel to y-axis", r"with slope \(\frac{2}{3}\)", r"parallel to x-axis", r"with slope \(\frac{3}{2}\)"),
  ["B"],
  p(r"\(P\left(h, \frac{2h + 4}{3}\right)\)",
    r"\(Q(1, 4)\) \(R(3, -2)\)",
    r"Centroid \(G(\alpha, \beta) \equiv \left(\frac{h + 4}{3}, \frac{2h + 4 + 12 - 6}{9}\right)\)",
    r"\(\alpha = \frac{h + 4}{3}\) ; \(\beta = \frac{2h + 10}{9}\) ; \(\beta = \frac{2(3\alpha - 4) + 10}{9}\) ; \(9\beta = 6\alpha + 2\)",
    r"Locus \(\alpha = x\) ; \(\beta = y\) ; \(y = \frac{2}{3}x + \frac{2}{9}\) ; Slope \(= \frac{2}{3}\)"))

q(16, "Sequences and Series",
  p(r"The sum of all two digit positive numbers which when divided by 7 yield 2 or 5 as remainder is -"),
  opts(r"\(1356\)", r"\(1256\)", r"\(1365\)", r"\(1465\)"),
  ["A"],
  p(r"Remainder is 2 \(\{16, 23, \ldots\ldots, 93\}\) \(\quad\) 12 terms",
    r"Remainder is 5 \(\{12, 19, \ldots\ldots, 96\}\) \(\quad\) 13 terms",
    r"Sum \(= 6(16 + 93) + \frac{13}{2}(12 + 96)\)",
    r"\(= 1356\)"))

q(17, "Binomial Theorem",
  p(r"If \(\displaystyle\sum_{i=1}^{20}\left(\frac{{}^{20}C_{i-1}}{{}^{20}C_i + {}^{20}C_{i-1}}\right)^3 = \frac{k}{21}\) then k is equal to"),
  opts(r"\(100\)", r"\(200\)", r"\(50\)", r"\(400\)"),
  ["A"],
  p(r"\(\displaystyle\sum_{i=1}^{20}\left(\frac{{}^{20}C_{i-1}}{{}^{21}C_i}\right)^3 = \sum_{i=1}^{20}\left(\frac{i}{21}\right)^3 = \frac{1}{(21)^3}\left(\frac{20 \cdot 21}{2}\right)^2\)",
    r"\(\frac{100}{21} = \frac{k}{21}\)",
    r"\(\therefore k = 100\)"))

q(18, "Complex Numbers and Quadratic Equations",
  p(r"Consider the quadratic equation \((c - 5)x^2 - 2cx + (c - 4) = 0\), \(c \ne 5\). Let S be the set of all integral values of c for which one root of the equation lies in the interval \((0, 2)\) and its other root lies in the interval \((2, 3)\). Then the number of elements in S is -"),
  opts(r"\(12\)", r"\(18\)", r"\(10\)", r"\(11\)"),
  ["D"],
  p(r"\(f(x) = (c - 5)x^2 - 2cx + (c - 4) = 0\), \(c \ne 5\)",
    r"\(f(0)\,f(2) \lt 0\)",
    r"\(\Rightarrow (c - 4)(c - 24) \lt 0\)",
    r"\(\Rightarrow c \in (4, 24)\) \(\quad\ldots\ldots.(i)\)",
    r"\(f(2)\,f(3) \lt 0\)",
    r"\(\Rightarrow (c - 24)(4c - 49) \lt 0\)",
    r"\(\Rightarrow \frac{49}{4} \lt c \lt 24\) \(\quad\ldots\ldots.(ii)\)",
    r"Eq.(i) \(\cap\) (ii)",
    r"\(\frac{49}{4} \lt c \lt 24\)",
    r"\(c \in \{13, 14, \ldots\ldots, 23\}\) \(\quad\) 11 elements"))

at(37)

q(19, "Application of Integrals",
  p(r"If the area enclosed between the curves \(y = kx^2\) and \(x = ky^2\), \((k \gt 0)\), is 1 square unit. Then k is -"),
  opts(r"\(\sqrt{3}\)", r"\(\frac{\sqrt{3}}{2}\)", r"\(\frac{2}{\sqrt{3}}\)", r"\(\frac{1}{\sqrt{3}}\)"),
  ["D"],
  p(img(19, 37, (185, 660, 350, 825), "an upward parabola y = kx^2 and a sideways parabola x = ky^2 both through the origin O, with the region between them in the first quadrant shaded and the point 1/k marked on the x-axis"),
    r"\(y = kx^2\)",
    r"\(x = ky^2 \Rightarrow x = k(kx^2)^2 \Rightarrow x = k^3x^4 \Rightarrow x = 0\)",
    r"\(x = \frac{1}{k}\)",
    r"Area \(= \displaystyle\int_0^{1/k} \sqrt{\frac{x}{k}} - kx^2\, dx\)",
    r"\(= \left.\frac{1}{\sqrt{k}}\frac{x^{3/2}}{3/2} - k\frac{x^3}{3}\right|_0^{1/k} = 1 \Rightarrow \frac{2}{3k^2} - \frac{1}{3k^2} = 1\)",
    r"\(k^2 = \frac{1}{3} \Rightarrow k = \frac{1}{\sqrt{3}}\)"))

q(20, "Trigonometric Functions",
  p(r"Consider a triangular plot ABC with sides \(AB = 7\) m, \(BC = 5\) m and \(CA = 6\) m. A vertical lamp-post at the mid point D of AC subtends an angle \(30^\circ\) at B. The height (in m) of the lamp-post is -"),
  opts(r"\(2\sqrt{21}\)", r"\(\frac{3}{2}\sqrt{21}\)", r"\(7\sqrt{3}\)", r"\(\frac{2}{3}\sqrt{21}\)"),
  ["D"],
  p(img(20, 38, (180, 100, 390, 355), "triangle ABC with AB = 7, BC = 5, AC = 6 split at its midpoint D into segments of 3 each; the vertical lamp-post of height h rises from D and the line from B to its top makes a 30 degree angle with BD"),
    r"Median \(m_B = \frac{1}{2}\sqrt{2a^2 + 2c^2 - b^2}\)",
    r"\(= \frac{1}{2}\sqrt{2(49) + 2(25) - 36} = \sqrt{28}\)",
    r"\(\tan 30^\circ = \frac{h}{BD} = \frac{1}{\sqrt{3}} \Rightarrow h = \frac{\sqrt{28}}{\sqrt{3}} = \frac{2\sqrt{21}}{3}\) cm"))

at(38)

q(21, "Application of Derivatives",
  p(r"The shortest distance between the point \(\left(\frac{3}{2}, 0\right)\) and the curve \(y = \sqrt{x}\), \((x \gt 0)\), is -"),
  opts(r"\(\frac{\sqrt{3}}{2}\)", r"\(\frac{5}{4}\)", r"\(\frac{3}{2}\)", r"\(\frac{\sqrt{5}}{2}\)"),
  ["D"],
  p(r"\((t, \sqrt{t})\) \(\left(\frac{3}{2}, 0\right)\)",
    r"\((\text{distance})^2 = \left(\frac{3}{2} - t\right)^2 + (\sqrt{t})^2 = (t - 1)^2 + \frac{5}{4}\)",
    r"square of minimum (distance) \(= \frac{5}{4}\) at \((1, 1)\)",
    r"minimum distance \(= \frac{\sqrt{5}}{2}\)"))

q(22, "Integrals",
  p(r"Let \(I = \displaystyle\int_a^b (x^4 - 2x^2)\, dx\). If I is minimum then the ordered pair \((a, b)\) is -"),
  opts(r"\((\sqrt{2}, -\sqrt{2})\)", r"\((0, \sqrt{2})\)", r"\((-\sqrt{2}, \sqrt{2})\)", r"\((-\sqrt{2}, 0)\)"),
  ["C"],
  p(r"\(I = \displaystyle\int_a^b (x^4 - 2x^2)\, dx\)",
    r"\(f(x) = x^4 - 2x^2 = x^2(x - \sqrt{2})(x + \sqrt{2})\)",
    img(22, 39, (245, 105, 655, 270), "graph of f(x) = x^4 - 2x^2 with a double hump below the x-axis: it touches the x-axis at the origin O and crosses it at -sqrt(2) and sqrt(2); the area between the curve and the axis from -sqrt(2) to sqrt(2) is shaded"),
    r"\(-\sqrt{2} \le x \le \sqrt{2}\) integration will be greatest negative",
    r"so for minimum value of I \(\quad a = -\sqrt{2}\), \(b = \sqrt{2}\)"))

at(39)

q(23, "Limits and Derivatives",
  p(r"For each \(t \in R\), let \([t]\) be the greatest integer less than or equal to t.",
    r"Then \(\displaystyle\lim_{x \to 1^+} \frac{(1 - |x| + \sin|1 - x|)\sin\left(\frac{\pi}{2}[1 - x]\right)}{|1 - x|\,[1 - x]}\)"),
  opts(r"equals \(-1\)", r"equals \(1\)", r"equals \(0\)", r"does not exist"),
  ["C"],
  p(r"\(\displaystyle\lim_{x \to 1^+} \frac{(1 - |x| + \sin|1 - x|)\sin\left(\frac{\pi}{2}[1 - x]\right)}{|1 - x|\,[1 - x]}\)",
    r"\(x = 1 + h\)",
    r"\(= \displaystyle\lim_{h \to 0} \frac{(1 - 1 - h + \sin h)\sin\left(\frac{\pi}{2}(-1)\right)}{h(-1)}\)",
    r"\(= \displaystyle\lim_{h \to 0}\left(\frac{\sin h - h}{-h}\right)(-1) = \lim_{h \to 0} \frac{\sin h}{h} - 1 = 1 - 1 = 0\)"))

q(24, "Complex Numbers and Quadratic Equations",
  p(r"Let \(z_1\) and \(z_2\) be any two non-zero complex numbers such that \(3|z_1| = 4|z_2|\). If \(z = \frac{3z_1}{2z_2} + \frac{2z_2}{3z_1}\) then -"),
  opts(r"\(\text{Im}(z) = 0\)", r"\(|z| = \sqrt{\frac{5}{2}}\)", r"\(|z| = \frac{1}{2}\sqrt{\frac{17}{2}}\)", r"\(\text{Re}(z) = 0\)"),
  ["A", "B", "C", "D"],
  p(r"\(3|z_1| = 4|z_2|\)",
    r"\(\Rightarrow 9|z_1|^2 = 16|z_2|^2\)",
    r"\(\Rightarrow 9z_1\bar{z}_1 = 16z_2\bar{z}_2\)",
    r"\(\Rightarrow \frac{3z_1}{2z_2} = \frac{8}{3}\left(\frac{\bar{z}_2}{\bar{z}_1}\right)\) \(\qquad\) let \(\frac{3z_1}{2z_2} = re^{i\theta}\)",
    r"\(re^{i\theta} = \frac{8}{3}\overline{\left(\frac{1}{\frac{2}{3}re^{i\theta}}\right)}\)",
    r"\(\Rightarrow re^{i\theta} = \frac{4}{r}e^{+i\theta}\)",
    r"\(\Rightarrow r^2 = 4 \Rightarrow r = 2\)",
    r"\(z = \frac{3z_1}{2z_2} + \frac{2z_2}{3z_1} = re^{i\theta} + \frac{1}{re^{i\theta}}\)",
    r"\(z = 2e^{i\theta} + \frac{1}{2}e^{-i\theta}\)",
    r"\(z = \frac{5}{2}\cos\theta + i\frac{3}{2}\sin\theta\)",
    r"\(|z| = \sqrt{\frac{25}{4} + \frac{9}{4}} = \sqrt{\frac{17}{2}}\)",
    r"\(\therefore\) No option are matched"),
  status="BONUS",
  key="Career Point answer key (Bonus: the source's own solution gets |z| = √(17/2), which is not among the options)",
  note="The source marks the answer as Bonus; its solution gets |z| = √(17/2), which matches none of the options. Recorded as BONUS with all four options accepted.")

at(40)

q(25, "Straight Lines",
  p(r"If the line \(3x + 4y - 24 = 0\) intersects the x-axis at the point A and the y-axis at the point B, then the incentre of the triangle OAB, where O is the origin, is -"),
  opts(r"\((3, 4)\)", r"\((2, 2)\)", r"\((4, 4)\)", r"\((4, 3)\)"),
  ["B"],
  p(img(25, 40, (185, 825, 480, 1010), "the line 3x + 4y - 24 = 0 cutting the y-axis at B(0, 6) and the x-axis at A(8, 0); a circle with centre C is drawn inside triangle OAB touching the line at the point P"),
    r"Circle \(C(r, r)\), radius r, \(3x + 4y - 24 = 0\) tangent",
    r"\(p = r\)",
    r"\(\left|\frac{3r + 4r - 24}{5}\right| = r\)",
    r"\(|7r - 24| = 5r\)",
    r"\(7r - 24 = \pm 5r\) ; \(r = 6\) (not possible) ; \(r = 2\) centre \((2, 2)\)"))

q(26, "Trigonometric Functions",
  p(r"The sum of all values of \(\theta \in \left(0, \frac{\pi}{2}\right)\) satisfying \(\sin^2 2\theta + \cos^4 2\theta = \frac{3}{4}\) is -"),
  opts(r"\(\frac{5\pi}{4}\)", r"\(\frac{\pi}{2}\)", r"\(\pi\)", r"\(\frac{3\pi}{8}\)"),
  ["B"],
  p(r"\(1 - \cos^2 2\theta + \cos^4 2\theta = \frac{3}{4}\)",
    r"\(\Rightarrow \cos^4 2\theta - \cos^2 2\theta + \frac{1}{4} = 0\)",
    r"\(\Rightarrow \left(\cos^2 2\theta - \frac{1}{2}\right)^2 = 0\)",
    r"\(\cos^2 2\theta = \frac{1}{2} = \cos^2\frac{\pi}{4}\)",
    r"\(2\theta = n\pi + \frac{\pi}{4}\)",
    r"\(\theta = \frac{n\pi}{2} + \frac{\pi}{8}\) \(\qquad\) \(\theta \in \left(0, \frac{\pi}{2}\right)\)",
    r"\(n = 0\) \(\quad\theta = \frac{\pi}{8}\) \(\checkmark\)",
    r"\(n = 1\) \(\quad\theta = \frac{\pi}{2} + \frac{\pi}{8} = \frac{5\pi}{8}\) \(\times\)",
    r"\(\theta = \frac{\pi}{2} - \frac{\pi}{8} = \frac{3\pi}{8}\) \(\checkmark\)",
    r"Sum of angles \(= \frac{\pi}{8} + \frac{3\pi}{8} = \frac{\pi}{2}\)"))

at(41)

q(27, "Three Dimensional Geometry",
  p(r"Let A be a point on the line \(\vec{r} = (1 - 3\mu)\hat{i} + (\mu - 1)\hat{j} + (2 + 5\mu)\hat{k}\) and \(B(3, 2, 6)\) be a point in the space. Then the value of \(\mu\) for which the vector \(\overrightarrow{AB}\) is parallel to the plane \(x - 4y + 3z = 1\) is -"),
  opts(r"\(\frac{1}{8}\)", r"\(\frac{1}{2}\)", r"\(\frac{1}{4}\)", r"\(-\frac{1}{4}\)"),
  ["C"],
  p(r"\(\overrightarrow{AB} = (3 - 1 + 3\mu)\hat{i} + (2 - \mu + 1)\hat{j} + (6 - 2 - 5\mu)\hat{k}\)",
    r"\(= (2 + 3\mu)\hat{i} + (3 - \mu)\hat{j} + (4 - 5\mu)\hat{k}\)",
    r"\(\overrightarrow{AB} \perp\) normal of plane",
    r"\((2 + 3\mu)(1) + (3 - \mu)(-4) + (4 - 5\mu)(3) = 0\)",
    r"\(2 - 8\mu = 0 \Rightarrow \mu = \frac{1}{4}\)"))

q(28, "Determinants",
  p(r"Let \(d \in R\), and \(A = \begin{bmatrix} -2 & 4 + d & (\sin\theta) - 2 \\ 1 & (\sin\theta) + 2 & d \\ 5 & (2\sin\theta) - d & (-\sin\theta) + 2 + 2d \end{bmatrix}\), \(\theta \in [0, 2\pi]\). If the minimum value of \(\det(A)\) is 8, then a value of d is -"),
  opts(r"\(-7\)", r"\(2(\sqrt{2} + 2)\)", r"\(-5\)", r"\(2(\sqrt{2} + 1)\)"),
  ["C"],
  p(r"\(R_3 \to R_3 + R_1 - 2R_2\)",
    r"\(\det(A) = \begin{vmatrix} -2 & 4 + d & \sin\theta - 2 \\ 1 & 2 + \sin\theta & d \\ 1 & 0 & 0 \end{vmatrix}\)",
    r"\(= d^2 + 4d + 4 - \sin^2\theta\)",
    r"\(\det(A) = (d + 2)^2 - \sin^2\theta\)",
    r"min of \(\det(A) = 8 = (d + 2)^2 - 1\)",
    r"\((d + 2)^2 = 9 \Rightarrow d + 2 = \pm 3\)",
    r"\((+)\), \(d = 1\) ; \((-)\) \(d = -5\)"))

at(42)

q(29, "Continuity and Differentiability",
  p(r"Let \(f(x) = \begin{cases} \max\{|x|, x^2\} & |x| \le 2 \\ 8 - 2|x| & 2 \lt |x| \le 4 \end{cases}\)",
    r"Let S be the set of points in the interval \((-4, 4)\) at which f is not differentiable. Then S"),
  opts(r"equals \(\{-2, -1, 1, 2\}\)", r"equals \(\{-2, -1, 0, 1, 2\}\)", r"equals \(\{-2, 2\}\)", r"is an empty set"),
  ["B"],
  p(img(29, 42, (185, 700, 700, 970), "graph of f(x), symmetric about the y-axis: it is 0 at the origin, follows the parabola x^2 between -1 and 1 and the lines y = |x| beyond, rises to a peak of 4 at x = -2 and x = 2 (dashed verticals), then falls in straight lines to zero at x = -4 and x = 4"),
    r"not differentiable at \(x = \pm 2, \pm 1, 0\)"))

q(30, "Binomial Theorem",
  p(r"If the third term in the binomial expansion of \(\left(1 + x^{\log_2 x}\right)^5\) equals 2560, then a possible value of x is -"),
  opts(r"\(2\sqrt{2}\)", r"\(4\sqrt{2}\)", r"\(\frac{1}{8}\)", r"\(\frac{1}{4}\)"),
  ["D"],
  p(r"\(\left(1 + x^{\log_2 x}\right)^5\)",
    r"\(T_3 = {}^5C_2\left(x^{\log_2 x}\right)^2 = 2560\)",
    r"\(x^{\log_2 x} = 16\)",
    r"\(\log_2 x \cdot \log_2 x = \log_2 16 = 4\)",
    r"\(\log_2 x = \pm 2\)",
    r"\(\Rightarrow x = 2^2 = 4\) \(x = 2^{-2} = \frac{1}{4}\)"))

paper.save()
