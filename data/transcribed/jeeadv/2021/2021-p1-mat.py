"""JEE Advanced 2021 Paper 1, Maths (Q1 - Q19 as printed), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2021-p1-mat")
q, img, at = paper.q, paper.img, paper.at

at(4)

q(1, "Straight Lines",
  p(r"Consider a triangle \(\Delta\) whose two sides lie on the x-axis and the line \(x + y + 1 = 0\). If the orthocenter of \(\Delta\) is \((1,1)\), then the equation of the circle passing through the vertices of the triangle \(\Delta\) is"),
  opts(r"\(x^2 + y^2 - 3x + y = 0\)", r"\(x^2 + y^2 + x + 3y = 0\)", r"\(x^2 + y^2 + 2y - 1 = 0\)", r"\(x^2 + y^2 + x + y = 0\)"),
  ["B"],
  p(r"Image of ortho-centre about any of the side of triangle lies on circumcircle.",
    r"So image of \((1, 1)\) about \(y = 0\) is \((1, -1)\)",
    r"So image of \((1, 1)\) about \(x + y + 1 = 0\) is \((-2, -2)\)",
    r"and intersection of \(y = 0,\ x + y + 1 = 0\) is \((-1, 0)\)",
    r"Let equation of circle be \(x^2 + y^2 + 2gx + 2fy + c = 0\)",
    r"\((1, -1) \rightarrow 2 + 2g - 2f + c = 0\) ......(1)",
    r"\((-1, 0) \rightarrow 1 - 2g + c = 0\) ......(2)",
    r"\((-2, -2) \rightarrow 8 - 4g - 4f + c = 0\) ......(3)",
    r"By using 1, 2 and 3: \(g = \frac{1}{2},\ f = \frac{3}{2},\ c = 0\)",
    r"So equation is \(x^2 + y^2 + x + 3y = 0\)",
    "Alter",
    img(1, 4, (170, 962, 420, 1210), "a triangle with vertices (-1, 0), (0, 0) and (1, -2) on its circumcircle, orthocentre H(1, 1), sides on the lines y = 0, x + y + 1 = 0 and x - y = 0"),
    r"\(x^2 + y^2 + 2gx + 2fy = 0\)",
    r"\((-1, 0) \rightarrow 1 - 2g = 0 \Rightarrow g = \frac{1}{2}\)",
    r"\((1, 2) \rightarrow 5 + 1 - 4f = 0 \Rightarrow f = \frac{3}{2}\)",
    r"Equation of circumcircle is \(x^2 + y^2 + x + 3y = 0\)"))

at(5)

q(2, "Application of Integrals",
  p(r"The area of the region",
    r"\(\left\{(x,y) : 0 \le x \le \frac{9}{4},\ 0 \le y \le 1,\ x \ge 3y,\ x + y \ge 2\right\}\) is"),
  opts(r"\(\frac{11}{32}\)", r"\(\frac{35}{96}\)", r"\(\frac{37}{96}\)", r"\(\frac{13}{32}\)"),
  ["A"],
  p(img(2, 5, (170, 325, 690, 590), "the region bounded by the lines x + y = 2, y = 1, x = 3y, x = 9/4 and y = 0, with intersection points (3/2, 1/2), (9/4, 3/4), (2, 0) and (9/4, 0)"),
    r"\(\text{Area} = \frac{1}{2}\begin{vmatrix} 3/2 & 1/2 & 1 \\ 2 & 0 & 1 \\ 9/4 & 3/4 & 1 \end{vmatrix} + \frac{1}{2} \times \left(\frac{9}{4} - 2\right) \times \frac{3}{4}\)",
    r"\(= \frac{1}{2} \times \left\{-2\left(\frac{1}{2} - \frac{3}{4}\right) - \left(\frac{9}{8} - \frac{9}{8}\right)\right\} + \frac{1}{2} \times \frac{1}{4} \times \frac{3}{4}\)",
    r"\(= \frac{3}{4} - \frac{1}{2} \times \frac{2}{2} + \frac{3}{32} = \frac{8 \times 1}{8 \times 4} + \frac{3}{32} = \frac{11}{32}\)"))

q(3, "Probability",
  p(r"Consider three set \(E_1 = \{1, 2, 3\}\), \(F_1 = \{1, 3, 4\}\) and \(G_1 = \{2, 3, 4, 5\}\). Two elements are chosen at random, without replacement, from the set \(E_1\), and let \(S_1\) denote the set of these chosen elements. Let \(E_2 = E_1 - S_1\) and \(F_2 = F_1 \cup S_1\). Now two elements are chosen at random, without replacement, from the set \(F_2\) and let \(S_2\) denote the set of these chosen elements.",
    r"Let \(G_2 = G_1 \cup S_2\). Finally, two elements are chosen at random, without replacement, from the set \(G_2\) and let \(S_3\) denote the set of those chosen elements. Let \(E_3 = E_2 \cup S_3\). Given that \(E_1 = E_3\), let p be the conditional probability of the event \(S_1 = \{1,2\}\). Then the value of p is"),
  opts(r"\(\frac{1}{5}\)", r"\(\frac{3}{5}\)", r"\(\frac{1}{2}\)", r"\(\frac{2}{5}\)"),
  ["A"],
  p(r"Clearly \(S_1 = S_3\)",
    r"(i) if \(S_1\) is \((1,2)\) \(\left(\text{pr} = \frac{1}{3}\right)\) then \(F_2 = \{1,2,3,4\}\) and \(S_2\) must contain (1) \(\left(\text{pr} = \frac{1}{2}\right)\) and \(S_3 = (1,2)\) from \(G_2 = \{1,2,3,4,5\}\) \(\left(\text{pr} = \frac{1}{10}\right)\)",
    r"\(\text{pr} = \frac{1}{3} \times \frac{1}{2} \times \frac{1}{10}\)",
    r"(ii) If \(S_1\) is \((1,3)\) \(\left(\text{pr} = \frac{1}{3}\right)\) then \(F_2 = \{1,3,4\}\) and \(S_2\) must contain (1) \(\left(\text{pr} = \frac{2}{3}\right)\) and \(S_3 = (1,3)\) from \(G_2 = \{1,2,3,4,5\}\) \(\left(\text{pr} = \frac{1}{10}\right)\)",
    r"\(\text{pr} = \frac{1}{3} \times \frac{2}{3} \times \frac{1}{10}\)",
    r"(iii) If \(S_1\) is \((2,3)\) \(\left(\text{pr} = \frac{1}{3}\right)\) then \(F_2 = \{1,2,3,4\}\) and \(S_2\) may (i) contain 1 \(\left(\text{pr} = \frac{1}{2}\right)\) and getting \(S_3 = (2,3)\) from \(G_2 = \{1,2,3,4,5\}\) \(\text{pr} = \frac{1}{10}\) or (ii) not contain (1) \(\left(\text{pr} = \frac{1}{2}\right)\) and getting (2,3) from \(G_2 = \{2,3,4,5\} = \frac{1}{6}\)",
    r"Thus \(p = \dfrac{\frac{1}{3} \times \frac{1}{2} \times \frac{1}{10}}{\frac{1}{3} \times \frac{1}{2} \times \frac{1}{10} + \frac{1}{3} \times \frac{2}{3} \times \frac{1}{10} + \frac{1}{3} \times \frac{1}{2} \times \frac{1}{10} + \frac{1}{3} \times \frac{1}{2} \times \frac{1}{6}} = \frac{\text{(i)}}{\text{(i)} + \text{(ii)} + \text{(iii)}} = \frac{3}{3 + 4 + 3 + 5} = \frac{1}{5}\)"))

at(6)

q(4, "Complex Numbers and Quadratic Equations",
  p(r"Let \(\theta_1, \theta_2, \ldots, \theta_{10}\) be positive valued angles (in radian) such that \(\theta_1 + \theta_2 + \ldots + \theta_{10} = 2\pi\). Define the complex numbers \(z_1 = e^{i\theta_1}\), \(z_k = z_{k-1}e^{i\theta_k}\) for \(k = 2, 3, \ldots, 10\), where \(i = \sqrt{-1}\). Consider the statements P and Q given below:",
    r"\(P: |z_2 - z_1| + |z_3 - z_2| + \ldots + |z_{10} - z_9| + |z_1 - z_{10}| \le 2\pi\)",
    r"\(Q: |z_2^2 - z_1^2| + |z_3^2 - z_2^2| + \ldots + |z_{10}^2 - z_9^2| + |z_1^2 - z_{10}^2| \le 4\pi\)",
    "then,"),
  opts("P is true and Q is false", "Q is true and P is false", "both P and Q are true", "both P and Q are false"),
  ["C"],
  p(r"\(z_1, z_2, \ldots, z_{10}\) all lies on circle of radius 1 centered at origin",
    img(4, 6, (170, 985, 440, 1225), "the unit circle centred at the origin with points Z1 and Z2 on it, the angle theta1 from the x-axis to Z1 and theta2 between Z1 and Z2"),
    r"Now \(|z_2 - z_1| \lt \theta_2\) (Length of direct distance \(\lt\) length of Arc)",
    r"Similarly \(|z_3 - z_2| \lt \theta_3\)",
    r"\(\vdots\)",
    r"\(|z_1 - z_{10}| \lt \theta_1\)",
    r"\(\Rightarrow |z_2 - z_1| + |z_3 - z_2| + \ldots + |z_1 - z_{10}| \lt \theta_1 + \theta_2 + \ldots + \theta_{10} = 2\pi\)",
    r"Hence (P) is true.",
    r"Also \(|z_2^2 - z_1^2| = |z_2 - z_1||z_2 + z_1| \le 2|z_2 - z_1|\)",
    r"Joining by previous argument, we can say that \(\theta \le 2 \times 2\pi = 4\pi\)"))

at(7)

q(5, "Probability",
  p(r"Three numbers are chosen at random, one after another with replacement, from the set \(S = \{1, 2, 3, \ldots, 100\}\). Let \(p_1\) be the probability that the maximum of chosen numbers is at least 81 and \(p_2\) be the probability that the minimum of chosen numbers is at most 40.",
    r"The value of \(\frac{625}{4}p_1\) is :"),
  [],
  {"value": 76.25, "tolerance": 0.01},
  p(r"\(p_1 = 1 - \text{pr}\) (all 3 numbers are \(\le 80\))",
    r"\(= 1 - \left(\frac{80}{100}\right)^3 = \frac{125 - 64}{125}\)",
    r"Thus \(\frac{625}{4}p_1 = \frac{5}{4} \times 61 = 76.25\)"))

q(6, "Probability",
  p(r"Three numbers are chosen at random, one after another with replacement, from the set \(S = \{1, 2, 3, \ldots, 100\}\). Let \(p_1\) be the probability that the maximum of chosen numbers is at least 81 and \(p_2\) be the probability that the minimum of chosen numbers is at most 40.",
    r"The value of \(\frac{125}{4}p_2\) is"),
  [],
  {"value": 24.5, "tolerance": 0.01},
  p(r"\(p_2 = 1 - \text{pr}\) (all 3 numbers are \(\gt 40\))",
    r"\(1 - \left(\frac{60}{100}\right)^3 = 1 - \frac{27}{125} = \frac{98}{125}\)",
    r"Thus \(\frac{125}{4}p_2 = \frac{98}{4} = 24.5\)"))

at(8)

STEM78 = (r"Let \(\alpha, \beta\) and \(\gamma\) be real numbers such that the system of linear equations",
          r"\(x + 2y + 3z = \alpha\)",
          r"\(4x + 5y + 6z = \beta\)",
          r"\(7x + 8y + 9z = \gamma - 1\)",
          r"is consistent. Let \(|M|\) represent the determinant of the matrix",
          r"\(M = \begin{bmatrix} \alpha & 2 & \gamma \\ \beta & 1 & 0 \\ -1 & 0 & 1 \end{bmatrix}\)",
          r"Let P be the plane containing all those \((\alpha, \beta, \gamma)\) for which the above system of linear equations is consistent, and D be the square of the distance of the point \((0, 1, 0)\) from the plane P.")

q(7, "Determinants",
  p(*STEM78, r"The value of \(|M|\) is"),
  [],
  {"value": 1, "tolerance": 0},
  p(r"Since determinant of coefficient matrix (A) is '0'",
    r"For consistency, \(\text{adj}\,A \cdot B = 0\)",
    r"\(\Rightarrow A = \begin{bmatrix} 1 & 2 & 3 \\ 4 & 5 & 6 \\ 7 & 8 & 9 \end{bmatrix}\), \(B = \begin{bmatrix} \alpha \\ \beta \\ \gamma - 1 \end{bmatrix}\)",
    r"\(\text{Adj}\,A \cdot B = \begin{bmatrix} -3 & 6 & -3 \\ 6 & -12 & 6 \\ -3 & 6 & -3 \end{bmatrix}\begin{bmatrix} \alpha \\ \beta \\ \gamma - 1 \end{bmatrix} = 0\)",
    r"\(\Rightarrow \alpha - 2\beta + \gamma - 1 = 0\)",
    r"\(|M| = \alpha - 2\beta + \gamma = 1\)"))

q(8, "Three Dimensional Geometry",
  p(*STEM78, r"The value of D is"),
  [],
  {"value": 1.5, "tolerance": 0.01},
  p(r"Plane 'p' is \(x - 2y + z - 1 = 0\) and square of its distance of \((0, 1, 0)\) \(= \left(\frac{3}{\sqrt{6}}\right)^2 = 1.5\)"))

at(9)

STEM910 = (r"Consider the lines \(L_1\) and \(L_2\) defined by",
           r"\(L_1 : x\sqrt{2} + y - 1 = 0\) and \(L_2 : x\sqrt{2} - y + 1 = 0\)",
           r"For a fixed constant \(\lambda\), let C be the locus of a point P such that the product of the distance of P from \(L_1\) and the distance of P from \(L_2\) is \(\lambda^2\). The line \(y = 2x + 1\) meets C at two points R and S, where the distance between R and S is \(\sqrt{270}\).",
           r"Let the perpendicular bisector of RS meet C at two distinct points R′ and S′. Let D be the square of the distance between R′ and S′.".replace(r"′", "&prime;"))

q(9, "Conic Sections",
  p(*STEM910, r"The value of \(\lambda^2\) is"),
  [],
  {"value": 9, "tolerance": 0},
  p(r"\(\left|\frac{h\sqrt{2} + k - 1}{\sqrt{3}}\right|\left|\frac{h\sqrt{2} - k + 1}{\sqrt{3}}\right| = \lambda^2\)",
    img(9, 9, (170, 510, 380, 745), "the lines L1 and L2 crossing at (0, 1), meeting the x-axis at (-1/sqrt2, 0) and (1/sqrt2, 0), with a point P(h, k)"),
    r"\(\Rightarrow\) Locus of 'P' is, \(c \equiv \left|2x^2 - (y-1)^2\right| = 3\lambda^2\)",
    r"Intersection of \(y = 2x + 1\) with 'c' gives",
    r"\(2x^2 = 3\lambda^2 \Rightarrow x = \pm\lambda\sqrt{\frac{3}{2}}\)",
    r"So, \(R \equiv \left(\lambda\sqrt{\frac{3}{2}},\ \lambda\sqrt{6} + 1\right)\) and \(S \equiv \left(-\lambda\sqrt{\frac{3}{2}},\ 1 - \lambda\sqrt{6}\right)\)",
    r"\(RS = \sqrt{\left(\sqrt{6}\lambda\right)^2 + \left(2\sqrt{6}\lambda\right)^2} = \sqrt{270} \Rightarrow \lambda^2 = 9\)"))

q(10, "Conic Sections",
  p(*STEM910, r"The value of D is"),
  [],
  {"value": 77.14, "tolerance": 0.01},
  p(r"The curve 'C' is \(\left|2x^2 - (y-1)^2\right| = 27\)",
    r"Mid-point of RS is \((0, 1)\) and perpendicular bisector is \(y = \frac{-x}{2} + 1\)",
    r"Solving it with 'C' gives \(\frac{7x^2}{4} = 27 \Rightarrow x = \pm 6\sqrt{\frac{3}{7}}\)",
    r"Thus, \(R' \equiv \left(6\sqrt{\frac{3}{7}},\ 1 - 3\sqrt{\frac{3}{7}}\right)\) and \(S' \equiv \left(-6\sqrt{\frac{3}{7}},\ 3\sqrt{\frac{3}{7}} + 1\right)\)",
    r"and \((R'S')^2 = 144 \times \frac{3}{7} + 36 \times \frac{3}{7} = \frac{180 \times 3}{7} = \frac{540}{7} = 77.14\)"))

at(10)

q(11, "Matrices",
  p(r"For any \(3 \times 3\) matrix M, let \(|M|\) denotes the determinant of M. Let",
    r"\(E = \begin{bmatrix} 1 & 2 & 3 \\ 2 & 3 & 4 \\ 8 & 13 & 18 \end{bmatrix},\ P = \begin{bmatrix} 1 & 0 & 0 \\ 0 & 0 & 1 \\ 0 & 1 & 0 \end{bmatrix}\) and \(F = \begin{bmatrix} 1 & 3 & 2 \\ 8 & 18 & 13 \\ 2 & 4 & 3 \end{bmatrix}\)",
    r"If Q is a nonsingular matrix of order \(3 \times 3\), then which of the following statements is(are) TRUE ?"),
  opts(r"\(F = PEP\) and \(P^2 = \begin{bmatrix} 1 & 0 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 1 \end{bmatrix}\)",
       r"\(|EQ + PFQ^{-1}| = |EQ| + |PFQ^{-1}|\)",
       r"\(|(EF)^3| \gt |EF|^2\)",
       r"Sum of the diagonal entries of \(P^{-1}EP + F\) is equal to the sum of diagonal entries of \(E + P^{-1}FP\)"),
  ["A", "B", "D"],
  p(r"\(PE = \begin{bmatrix} 1 & 2 & 3 \\ 8 & 13 & 18 \\ 2 & 3 & 4 \end{bmatrix}\)",
    r"\(PEP = \begin{bmatrix} 1 & 3 & 2 \\ 8 & 18 & 13 \\ 2 & 4 & 3 \end{bmatrix} = F\) and \(P^2 = I\). Hence (A) is correct",
    r"Clearly \(|E| = 0\)",
    r"\(|EQ + PEQ^{-1}| = |EQ + (PEP)Q^{-1}| = |E(Q + PQ^{-1})| = 0\)",
    r"Also \(|EQ| = 0\) and \(|PFQ^{-1}| = |P^2EPQ^{-1}| = 0\)",
    r"Thus (B) is also correct",
    r"\(|EF| = |E||F| = 0\). Hence (C) is incorrect as \(0 \gt 0\) is not correct",
    r"Since \(P^2 = I \Rightarrow P = P^{-1}\)",
    r"Thus \(P^{-1}EP = PEP = F\)",
    r"Similarly \(P^{-1}FP = E\)",
    r"And trace E = trace F. Hence (D) is correct"),
  multi=True)

at(11)

q(12, "Application of Derivatives",
  p(r"Let \(f : R \rightarrow R\) be defined by",
    r"\(f(x) = \frac{x^2 - 3x - 6}{x^2 + 2x + 4}\)",
    r"Then which of the following statements is(are) TRUE ?"),
  opts(r"f is decreasing in the interval \((-2, -1)\)",
       r"f is increasing in the interval \((1, 2)\)",
       r"f is onto",
       r"Range of f is \(\left[-\frac{3}{2}, 2\right]\)"),
  ["A", "B"],
  p(r"\(f'(x) = \frac{(x^2 + 2x + 4)(2x - 3) - (2x + 2)(x^2 - 3x - 6)}{Dr^2}\)",
    r"\(= \frac{(x^2 + 2x - 12) - (-4x^2 - 18x - 12)}{Dr^2}\)",
    r"\(= \frac{5x^2 + 20x}{Dr^2} = 0\) at \(x = 0\) and \(-4\)",
    img(12, 11, (170, 855, 560, 1145), "graph of f(x): rises to a maximum of 22/12 left of x = -4, falls through the horizontal asymptote y = 1 to a minimum of -3/2 at x = 0, then rises back toward y = 1"),
    r"Hence (A, B) are correct"),
  multi=True)

at(12)

q(13, "Probability",
  p(r"Let E, F and G be three events having probabilities",
    r"\(P(E) = \frac{1}{8},\ P(F) = \frac{1}{6}\) and \(P(G) = \frac{1}{4}\), and let \(P(E \cap F \cap G) = \frac{1}{10}\).",
    r"For any event H, if \(H^C\) denotes its complement, then which of the following statements is (are) TRUE ?"),
  opts(r"\(P(E \cap F \cap G^C) \le \frac{1}{40}\)",
       r"\(P(E^C \cap F \cap G) \le \frac{1}{15}\)",
       r"\(P(E \cup F \cup G) \le \frac{13}{24}\)",
       r"\(P(E^C \cap F^C \cap G^C) \le \frac{5}{12}\)"),
  ["A", "B", "C"],
  p(r"(i) \(P(E \cap F \cap G^c) = P(E \cap F) - P(E \cap F \cap G) \le P(E) - \frac{1}{10} \le \frac{1}{8} - \frac{1}{10} = \frac{1}{40}\)",
    r"(ii) \(P(E^c \cap F \cap G) = P(F \cap G) - P(E \cap F \cap G) \le P(F) - \frac{1}{10} = \frac{1}{6} - \frac{1}{10} = \frac{1}{15}\)",
    r"(iii) \(P(E \cup F \cup G) \le P(E) + P(F) + P(G) = \frac{1}{8} + \frac{1}{6} + \frac{1}{4} = \frac{3 + 4 + 6}{24} = \frac{13}{24}\)",
    r"(iv) \(P(E^c \cap F^c \cap G^c)_{max} = 1 - P(E \cap F \cap G)_{min}\)",
    r"\(\because P(E \cap F \cap G)_{min} = \frac{1}{4}\)",
    r"Thus \(P(E^c \cap F^c \cap G^c) \le \frac{3}{4}\)"),
  multi=True)

q(14, "Matrices",
  p(r"For any \(3 \times 3\) matrix M, let \(|M|\) denotes the determinant of M. Let I be the \(3 \times 3\) identity matrix. Let E and F be two \(3 \times 3\) matrices such that \((I - EF)\) is invertible. If \(G = (I - EF)^{-1}\), then which of the following statements is(are) TRUE ?"),
  opts(r"\(|FE| = |I - FE||FGE|\)", r"\((I - FE)(I + FGE) = I\)", r"\(EFG = GEF\)", r"\((I - FE)(I - FGE) = I\)"),
  ["A", "B", "C"],
  p(r"\(G = (I - EF)^{-1}\)",
    r"\(\Rightarrow (I - EF)G = G(I - EF)\)",
    r"\(\Rightarrow GEF = EFG\) (C)",
    "Consider",
    r"\((I - FE)(I + FGE) = I - FE + FGE - FEFGE\)",
    r"\(= I - FE + FGE - FGEFE\) ... (1)",
    r"\(= I - FE + FG(I - EF)E\)",
    r"\(= I - FE + FE\)",
    r"\(= I\) Hence (B)",
    r"Since \(I - FE + FGE - FGEFE = I\)",
    r"\(\Rightarrow FE = FGE(I - FE)\)",
    r"and \(|FE| = |FGE||I - FE|\) (A)",
    r"\((I - FE)(I - FGE) = I - FE - FGE + FEFGE\)",
    r"\(= I - FE - FGE + FGEFE\)",
    r"\(= I - FE - FG(I - EF)E\)",
    r"\(= I - FE - FGG^{-1}E\)",
    r"\(= I - 2FE \ne I\)"),
  multi=True)

at(13)

q(15, "Inverse Trigonometric Functions",
  p(r"For any positive integer n, let \(S_n : (0, \infty) \rightarrow R\) be defined by",
    r"\(S_n(x) = \sum_{k=1}^{n} \cot^{-1}\left(\frac{1 + k(k+1)x^2}{x}\right)\), where for any \(x \in R\), \(\cot^{-1}(x) \in (0, \pi)\) and \(\tan^{-1}(x) \in \left(-\frac{\pi}{2}, \frac{\pi}{2}\right)\). Then which of the following statements is (are) TRUE ?"),
  opts(r"\(S_{10}(x) = \frac{\pi}{2} - \tan^{-1}\left(\frac{1 + 11x^2}{10x}\right)\), for all \(x \gt 0\)",
       r"\(\lim_{n \to \infty} \cot(S_n(x)) = x\) for all \(x \gt 0\)",
       r"The equation \(S_3(x) = \frac{\pi}{4}\) has a root in \((0, \infty)\)",
       r"\(\tan(S_n(x)) \le \frac{1}{2}\), for all \(n \ge 1\) and \(x \gt 0\)"),
  ["A", "B"],
  p(r"\(S_n(x) = \sum_{k=1}^{n} \tan^{-1}(k+1)x - \tan^{-1}kx\)",
    r"\(S_n(x) = \tan^{-1}(n+1)x - \tan^{-1}x = \tan^{-1}\left(\frac{nx}{1 + (n+1)x^2}\right)\)",
    r"\(S_{10}(x) = \tan^{-1}11x - \tan^{-1}x = \tan^{-1}\frac{10x}{1 + 11x^2} = \frac{\pi}{2} - \cot^{-1}\frac{1 + 11x^2}{10x},\ x \gt 0\)  (A)",
    r"\(\lim_{n \to \infty}\cot\left(\tan^{-1}\frac{nx}{1 + x^2(x+1)}\right) = \lim_{n \to \infty}\frac{1 + x^2(n+1)}{nx} = x\)  (B)",
    r"\(S_3(x) = \tan^{-1}4x - \tan^{-1}x = \frac{\pi}{4}\)",
    r"\(\Rightarrow \tan^{-1}\frac{3x}{1 + 4x^2} = \frac{\pi}{4} \Rightarrow 1 + 4x^2 = 3x\)  Will not have real roots.",
    r"\(\tan(S_n(x)) = \frac{1}{x}\) when \(n \to \infty\), which is not upper bounded for \(x \gt 0\)"),
  multi=True)

q(16, "Complex Numbers and Quadratic Equations",
  p(r"For any complex number \(w = c + id\), let \(\arg(w) \in (-\pi, \pi]\), where \(i = \sqrt{-1}\). Let \(\alpha\) and \(\beta\) be real numbers such that for all complex numbers \(z = x + iy\) satisfying \(\arg\left(\frac{z + \alpha}{z + \beta}\right) = \frac{\pi}{4}\), the ordered pair \((x, y)\) lies on the circle \(x^2 + y^2 + 5x - 3y + 4 = 0\)",
    r"Then which of the following statements is(are) TRUE ?"),
  opts(r"\(\alpha = -1\)", r"\(\alpha\beta = 4\)", r"\(\alpha\beta = -4\)", r"\(\beta = 4\)"),
  ["B", "D"],
  p(r"If circle \(x^2 + y^2 + 5x - 3y + 4 = 0\) cuts x-axis then put \(y = 0\)",
    r"\(\Rightarrow x^2 + 5x + 4 = 0\)",
    r"\(\Rightarrow x = -1, -4\)",
    r"Hence \(\alpha = 1,\ \beta = 4\)"),
  multi=True)

at(14)

q(17, "Complex Numbers and Quadratic Equations",
  p(r"For \(x \in R\), the number of real roots of the equation \(3x^2 - 4|x^2 - 1| + x - 1 = 0\) is"),
  [],
  {"value": 4, "tolerance": 0},
  p(r"Case-1: \(x^2 - 1 \lt 0 \Rightarrow x \in (-1, 1)\)",
    r"\(3x^2 + 4(x^2 - 1) + x - 1 = 0\)",
    r"\(7x^2 + x - 5 = 0\)",
    r"\(x = \frac{-1 \pm \sqrt{1 + 140}}{2 \times 7} = \frac{-1 + \sqrt{141}}{14},\ \frac{-1 - \sqrt{141}}{14}\)   \(\sqrt{141} \approx 11.5\)",
    r"Both lie in \((-1, 1)\)",
    r"Case-2: When \(x^2 - 1 \ge 0 \Rightarrow x \in (-\infty, -1] \cup [1, \infty)\) ....... C-2",
    r"\(3x^2 - 4(x^2 - 1) + x - 1 = 0\)",
    r"\(x^2 - x - 3 = 0\)",
    r"\(x = \frac{1 \pm \sqrt{1 + 12}}{2} = \frac{1 + \sqrt{13}}{2},\ \frac{1 - \sqrt{13}}{2}\)   \(3 \lt \sqrt{13} \lt 4\)",
    r"Both lie in C-2",
    r"Number of real roots = 4"))

q(18, "Trigonometric Functions",
  p(r"In a triangle ABC, Let \(AB = \sqrt{23}\), \(BC = 3\) and \(CA = 4\). Then the value of \(\frac{\cot A + \cot C}{\cot B}\) is"),
  [],
  {"value": 2, "tolerance": 0},
  p(r"\(\dfrac{\frac{\cos A}{\sin A} + \frac{\cos C}{\sin C}}{\frac{\cos B}{\sin B}} = \frac{\sin(A + C)}{\sin A \sin C} \cdot \frac{\sin B}{\cos B} = \frac{\sin^2 B}{\sin A \sin C \cos B}\)",
    r"\(= \frac{b^2}{ac\cos B} = \frac{b^2}{ac\left(\frac{a^2 + c^2 - b^2}{2ac}\right)} = \frac{2b^2}{a^2 + c^2 - b^2} = \frac{32}{9 + 23 - 16} = 2\)"))

at(15)

q(19, "Vector Algebra",
  p(r"Let \(\vec{u}\), \(\vec{v}\) and \(\vec{w}\) be vectors in three-dimensional space, where \(\vec{u}\) and \(\vec{v}\) are unit vectors which are not perpendicular to each other and",
    r"\(\vec{u} \cdot \vec{w} = 1,\ \vec{v} \cdot \vec{w} = 1,\ \vec{w} \cdot \vec{w} = 4\)",
    r"If the volume of the parallelepiped, whose adjacent sides are represent by the vectors \(\vec{u}\), \(\vec{v}\) and \(\vec{w}\), is \(\sqrt{2}\), then the value of \(|3\vec{u} + 5\vec{v}|\) is"),
  [],
  {"value": 7, "tolerance": 0},
  p(r"Volume of parallelepiped \(= |[u\ v\ w]| = \sqrt{2}\)",
    r"Also \([u\ v\ w]^2 = \begin{vmatrix} u \cdot u & u \cdot v & u \cdot w \\ v \cdot u & v \cdot v & v \cdot w \\ w \cdot u & w \cdot v & w \cdot w \end{vmatrix}\)   Let \(u \cdot v = \lambda\)",
    r"\(\Rightarrow 2 = \begin{vmatrix} 1 & \lambda & 1 \\ \lambda & 1 & 1 \\ 1 & 1 & 4 \end{vmatrix} \Rightarrow 2 = 3 - \lambda(4\lambda - 1) + (\lambda - 1) \Rightarrow 4\lambda^2 - 2\lambda = 0 \Rightarrow \lambda = 0, \frac{1}{2}\)",
    r"Since \(\vec{u} \perp \vec{v}\) is not possible \(\Rightarrow u \cdot v = \frac{1}{2}\)",
    r"\(|3u + 5v| = \sqrt{9u^2 + 25v^2 + 30u \cdot v} = \sqrt{9 + 25 + 15} = 7\)"))

paper.save()
