"""18 Mar 2021 Shift 1, Maths (Q1-Q30), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2021-03-18-s1-mat")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(1, "Determinants",
  p(r"Let \(\alpha, \beta, \gamma\) be the real roots of the equation, \(x^3 + ax^2 + bx + c = 0\), (\(a, b, c \in R\) and \(a, b \ne 0\)). If the system of equations (in u, v, w) given by \(\alpha u + \beta v + \gamma w = 0;\ \beta u + \gamma v + \alpha w = 0;\ \gamma u + \alpha v + \beta w = 0\) has non-trivial solution, then the value of \(\frac{a^2}{b}\) is:"),
  opts("0", "5", "3", "1"),
  ["C"],
  p(r"\(\Delta = \begin{vmatrix} \alpha & \beta & \gamma \\ \gamma & \alpha & \beta \\ \beta & \gamma & \alpha \end{vmatrix} = 0\)",
    "Using standard results",
    r"Either \(\alpha + \beta + \gamma = 0\) or \(\alpha = \beta = \gamma\)",
    r"If \(\alpha + \beta + \gamma = 0\) then \(a = 0\) (not possible) \(\Rightarrow \alpha + \beta + \gamma \ne 0\)",
    r"\(\therefore\ \alpha = \beta = \gamma\)",
    r"\(\because\) sum of roots \(= \alpha + \beta + \gamma = -a \Rightarrow a = -3\alpha\) ............(1)",
    r"and product of roots \(= \alpha\beta + \beta\gamma + \gamma\alpha = b \Rightarrow b = 3\alpha^2\) ............(2)",
    r"Using eq. (1) &amp; (2) \(\Rightarrow \frac{a^2}{b} = 3\)"))

q(2, "Determinants",
  p(r"The solutions of the equation",
    r"\[\begin{vmatrix} 1 + \sin^2 x & \sin^2 x & \sin^2 x \\ \cos^2 x & 1 + \cos^2 x & \cos^2 x \\ 4\sin 2x & 4\sin 2x & 1 + 4\sin 2x \end{vmatrix} = 0,\ (0 \lt x \lt \pi),\]",
    "are :"),
  opts(r"\(\frac{7\pi}{12}, \frac{11\pi}{12}\)", r"\(\frac{\pi}{12}, \frac{\pi}{6}\)", r"\(\frac{\pi}{6}, \frac{5\pi}{6}\)", r"\(\frac{5\pi}{12}, \frac{7\pi}{12}\)"),
  ["A"],
  p(r"\[\begin{vmatrix} 1 + \sin^2 x & \sin^2 x & \sin^2 x \\ \cos^2 x & 1 + \cos^2 x & \cos^2 x \\ 4\sin 2x & 4\sin 2x & 1 + 4\sin 2x \end{vmatrix} = 0\]",
    r"\(C_1 \to C_1 - C_3\) and \(C_2 \to C_2 - C_3\)",
    r"\[\Rightarrow \begin{vmatrix} 1 & 0 & \sin^2 x \\ 0 & 1 & \cos^2 x \\ -1 & -1 & 1 + 4\sin 2x \end{vmatrix} = 0\]",
    r"\(\Rightarrow (1 + 4\sin 2x + \cos^2 x) - 0 + \sin^2 x = 0 \Rightarrow 1 + 4\sin 2x + 1 = 0\)",
    r"\(\Rightarrow \sin 2x = -\frac{1}{2} \Rightarrow 2x = \frac{7\pi}{6}, \frac{11\pi}{6} \Rightarrow x = \frac{7\pi}{12}, \frac{11\pi}{12}\)"))

at(3)

q(3, "Limits and Derivatives",
  p(r"If \(\lim_{x \to 0} \frac{\sin^{-1}x - \tan^{-1}x}{3x^3}\) is equal to L, then the value of \((6L + 1)\) is :"),
  opts(r"\(\frac{1}{6}\)", "2", "6", r"\(\frac{1}{2}\)"),
  ["B"],
  p("Using expansion",
    r"\[\lim_{x \to 0} \frac{\left(x + \frac{1^2 x^3}{3!} + \frac{1^2 \cdot 3^2 x^5}{5!} + \ldots\right) - \left(x - \frac{x^3}{3} + \frac{x^5}{5} - \ldots\right)}{3x^3} = \frac{1}{3}\left(\frac{1}{6} + \frac{1}{3}\right)\]",
    r"\(L = \frac{1}{3 \times 2}\)",
    r"\(6L + 1 = 6 \cdot \frac{1}{6} + 1 = 2\)"))

q(4, "Conic Sections",
  p("For the four circles M, N, O and P, following four equations are given:",
    r"Circle M : \(x^2 + y^2 = 1\)",
    r"Circle N : \(x^2 + y^2 - 2x = 0\)",
    r"Circle O : \(x^2 + y^2 - 2x - 2y + 1 = 0\)",
    r"Circle P : \(x^2 + y^2 - 2y = 0\)",
    "If the centre of circle M is joined with centre of the circle N, further centre of circle N is joined with centre of the circle O, centre of circle O is joined with centre of the circle P and lastly, centre of circle P is joined with centre of circle M, the these lines form the sides of a :"),
  opts("Rectangle", "Rhombus", "Square", "Parallelogram"),
  ["C"],
  p(img(4, 3, (180, 1120, 470, 1315), r"The four centres O1(0, 0), O2(1, 0), O3(1, 1) and O4(0, 1) shown as the corners of a square"),
    r"\(O_1O_2 = O_2O_3 = O_3O_4 = O_1O_4\) and \(O_1O_3 = O_2O_4\)",
    "So, this is square"))

at(4)

q(5, "Relations and Functions",
  p(r"If the functions are defined as \(f(x) = \sqrt{x}\) and \(g(x) = \sqrt{1 - x}\), then what is the common domain of the following functions : \(f + g,\ f - g,\ f/g,\ g/f,\ g - f\) where \((f \pm g)(x) = f(x) \pm g(x)\), \((f/g)(x) = \frac{f(x)}{g(x)}\)"),
  opts(r"\(0 \lt x \lt 1\)", r"\(0 \le x \le 1\)", r"\(0 \lt x \le 1\)", r"\(0 \le x \lt 1\)"),
  ["A"],
  p(r"Domain of f is \(\{x \mid x \ge 0\}\)",
    r"Domain of g is \(\{x \mid x \le 1\}\)",
    r"So, Domain of \(f + g,\ f - g,\ \frac{f}{g},\ \frac{g}{f},\ g - f\) is \(x \in (0, 1)\) \(\quad (\because f \ne 0,\ g \ne 0)\)"))

q(6, "Permutations and Combinations",
  p("The sum of all the 4-digit distinct numbers that can be formed with the digits 1, 2, 2 and 3 is :"),
  opts("26664", "122234", "22264", "122664"),
  ["A"],
  p(r"1 at unit place \(\Rightarrow\) Number of such numbers \(= \frac{3!}{2!} = 3\)",
    r"2 at unit place \(\Rightarrow\) number of such Numbers \(= 3! = 6\)",
    r"3 at unit place \(\Rightarrow\) number of such Numbers \(= \frac{3!}{2!} = 3\)",
    r"Hence sum of digits at unit place is \(= 3 \times 1 + 6 \times 2 + 3 \times 3 = 24\)",
    r"Hence sum of all 4 digit such numbers \(= 1111 \times 24 = 26664\)"))

q(7, "Complex Numbers and Quadratic Equations",
  p(r"If the equation \(a|z|^2 + \bar{\alpha}z + \alpha\bar{z} + d = 0\) represents a circle where a, d are real constants, then which of the following condition is correct?"),
  opts(r"\(|\alpha|^2 - ad \gt 0\) and \(a \in R - \{0\}\)", r"\(|\alpha|^2 - ad \ge 0\) and \(a \in R\)", r"\(|\alpha|^2 - ad \ne 0\)", r"\(\alpha = 0,\ a, d \in R^+\)"),
  ["A"],
  p(r"\(a|z|^2 + \bar{\alpha}z + \alpha\bar{z} + d = 0\)",
    r"\(a|z|^2 + \alpha\bar{z} + \bar{\alpha}z + d = 0\)",
    r"Put \(z = x + iy\) and \(\alpha = p + iq\)",
    r"\(\Rightarrow a(x^2 + y^2) + (p + iq)(x - iy) + (p - iq)(x + iy) + d = 0\)",
    r"\(\Rightarrow (a(x^2 + y^2)) + 2px + 2qy + d = 0\)",
    r"\(\Rightarrow x^2 + y^2 + \frac{2p}{a}x + \frac{2q}{a}y + \frac{d}{a} = 0\) be a circle",
    r"If \(a \ne 0\) and \(r^2 = \left(\frac{p^2}{a^2} + \frac{q^2}{a^2} - \frac{d}{a}\right) \gt 0\)",
    r"\(\Rightarrow p^2 + q^2 - ad \gt 0\)",
    r"\(\Rightarrow |\alpha|^2 - ad \gt 0\)"))

at(5)

q(8, "Conic Sections",
  p("Choose the correct statement about two circles whose equations are given below :",
    r"\(x^2 + y^2 - 10x - 10y + 41 = 0\)",
    r"\(x^2 + y^2 - 22x - 10y + 137 = 0\)"),
  opts("circles have no meeting point", "circles have same centre", "circles have only one meeting point", "circles have two meeting points"),
  ["C"],
  p(img(8, 5, (250, 610, 560, 775), "Two circles of equal radius with centres C1 (5, 5) and C2 (11, 5), touching each other at one point"),
    r"\(C_1C_2 = \sqrt{(11 - 5)^2 + (5 - 5)^2} = 6\)",
    r"\(r_1 = 3\) and \(r_2 = 3\)",
    r"\(\Rightarrow C_1C_2 = r_1 + r_2\)",
    "So, circle meet at only one point"))

q(9, "Binomial Theorem",
  p(r"Let \((1 + x + 2x^2)^{20} = a_0 + a_1x + a_2x^2 + \ldots + a_{40}x^{40}\). Then, \(a_1 + a_3 + a_5 + \ldots + a_{37}\) is equal to :"),
  opts(r"\(2^{19}(2^{20} + 21)\)", r"\(2^{20}(2^{20} - 21)\)", r"\(2^{19}(2^{20} - 21)\)", r"\(2^{20}(2^{20} + 21)\)"),
  ["C"],
  p(r"Put \(x = 1\): \(a_0 + a_1 + a_2 + \ldots + a_{39} + a_{40} = 4^{20}\) ..................(1)",
    r"Put \(x = -1\): \(a_0 - a_1 + a_2 - \ldots - a_{39} + a_{40} = 2^{20}\) ...................(2)",
    "Eq. (1) - Eq. (2)",
    r"\(2(a_1 + a_3 + \ldots + a_{39}) = 4^{20} - 2^{20}\)",
    r"\(\Rightarrow a_1 + a_3 + \ldots + a_{37} + a_{39} = 2^{39} - 2^{19}\)",
    r"Now \(a_{39}\) = Coefficient of \(x^{39} \Rightarrow \frac{20!(2x^2)^{19}x^1(1)^0}{19!\,1!\,0!}\)",
    r"\(\Rightarrow a_{39} = 20(2^{19})\)",
    r"Hence \(a_1 + a_3 + \ldots + a_{37} = 2^{39} - 2^{19} - a_{39}\)",
    r"\(= 2^{39} - 2^{19} - 20(2^{19})\)",
    r"\(= 2^{39} - 21(2^{19})\)",
    r"\(= 2^{19}(2^{20} - 21)\)"))

at(6)

q(10, "Vector Algebra",
  p(r"A vector \(\vec{a}\) has components 3p and 1 with respect to a rectangular cartesian system. This system is rotated through a certain angle about the origin in the counter clockwise sense. If with respect to new system, \(\vec{a}\) has components \(p + 1\) and \(\sqrt{10}\), then a value of p is equal to :"),
  opts("1", "-1", r"\(\frac{4}{5}\)", r"\(-\frac{5}{4}\)"),
  ["B"],
  p(img(10, 6, (165, 444, 505, 690), r"Axes x and y with origin O: the vector a with components (3p, 1), and the same vector after the counter clockwise rotation, with components (p + 1, √10)"),
    r"The length of the vector \(\vec{a}\) remains constant",
    r"So, \((p + 1)^2 + (\sqrt{10})^2 = (3p)^2 + 1^2\)",
    r"\(\Rightarrow p^2 + 1 + 2p + 10 = 9p^2 + 1\)",
    r"\(\Rightarrow 4p^2 - p - 5 = 0\)",
    r"\(\Rightarrow p = \frac{5}{4}, -1\)"))

q(11, "Relations and Functions",
  p(r"The real valued function \(f(x) = \frac{\operatorname{cosec}^{-1}x}{\sqrt{x - [x]}}\), where [x] denotes the greatest integer less than or equal to x, is defined for all x belonging to :"),
  opts("all reals except integers", r"all integers except 0, \(-1\), 1", r"all reals except the interval \([-1, 1]\)", r"all non-integers except the interval \([-1, 1]\)"),
  ["D"],
  p(r"\(x \in (-\infty, -1] \cup [1, \infty)\) and \(x - [x] \gt 0\)",
    r"\(\Rightarrow x \in (-\infty, -1] \cup [1, \infty)\) and \(\{x\} \gt 0\)",
    r"\(\Rightarrow x \in (-\infty, -1] \cup [1, \infty)\) and \(x \notin I\)",
    r"\(\Rightarrow x \in\) all non-integer except the interval \([-1, 1]\)"))

at(7)

q(12, "Sequences and Series",
  p(r"If \(\alpha, \beta\) are natural numbers such that \(100^{\alpha} - 199\beta = (100)(100) + (99)(101) + (98)(102) + \ldots + (1)(199)\), then the slope of the line passing through \((\alpha, \beta)\) and origin is :"),
  opts("510", "530", "550", "540"),
  ["C"],
  p(r"\(S = 100(100) + 99(101) + 98(102) + \ldots + 1(199)\)",
    r"\(T_n = \sum_{r=0}^{99} (100 - r)(100 + r)\)",
    r"\(= \sum_{r=0}^{99} (100^2 - r^2)\)",
    r"\(= 10^2 \times 100^2 - \sum_{r=0}^{99} r^2\)",
    r"\(= 100^3 - 199 \times 1650\)",
    r"\(\Rightarrow (\alpha, \beta) \equiv (3, 1650)\)",
    r"Slope \(= \frac{\beta - 0}{\alpha - 0} = \frac{1650}{3} = 550\)"))

q(13, "Sequences and Series",
  p(r"\(\frac{1}{3^2 - 1} + \frac{1}{5^2 - 1} + \frac{1}{7^2 - 1} + \ldots + \frac{1}{(201)^2 - 1}\) is equal to :"),
  opts(r"\(\frac{25}{101}\)", r"\(\frac{99}{400}\)", r"\(\frac{101}{408}\)", r"\(\frac{101}{404}\)"),
  ["A"],
  p(r"\(\sum_{r=1}^{100} \frac{1}{(2r + 1)^2 - 1} = \sum_{r=1}^{100} \frac{1}{(2r)(2r + 2)}\)",
    r"\(= \frac{1}{4}\sum_{r=1}^{100} \frac{1}{r(r + 1)}\)",
    r"\(= \frac{1}{4}\sum_{r=1}^{100} \left(\frac{1}{r} - \frac{1}{r + 1}\right)\)",
    r"\(= \frac{1}{4}\left[\left(\frac{1}{1} - \frac{1}{2}\right) + \left(\frac{1}{2} - \frac{1}{3}\right) + \left(\frac{1}{3} - \frac{1}{4}\right) + \ldots + \left(\frac{1}{100} - \frac{1}{101}\right)\right]\)",
    r"\(= \frac{1}{4}\left[1 - \frac{1}{101}\right]\)",
    r"\(= \frac{1}{4} \times \frac{100}{101} = \frac{25}{101}\)"))

at(8)

q(14, "Integrals",
  p(r"The integral \(\int \frac{(2x - 1)\cos\sqrt{(2x - 1)^2 + 5}}{\sqrt{4x^2 - 4x + 6}}\,dx\) is equal to : (where c is a constant of integration)"),
  opts(r"\(\frac{1}{2}\cos\sqrt{(2x - 1)^2 + 5} + c\)", r"\(\frac{1}{2}\sin\sqrt{(2x - 1)^2 + 5} + c\)", r"\(\frac{1}{2}\sin\sqrt{(2x + 1)^2 + 5} + c\)", r"\(\frac{1}{2}\cos\sqrt{(2x + 1)^2 + 5} + c\)"),
  ["B"],
  p(r"\(I = \int \frac{(2x - 1)\cos\sqrt{(2x - 1)^2 + 5}}{\sqrt{4x^2 - 4x + 6}}\,dx\)",
    r"Put \((2x - 1)^2 + 5 = t^2\)",
    r"\(2(2x - 1)\,dx = t\,dt \Rightarrow I = \frac{1}{2}\int \frac{\cos t}{t}\,t\,dt = \frac{1}{2}\sin t + C = \frac{1}{2}\sin\sqrt{(2x - 1)^2 + 5} + C\)"))

q(15, "Sequences and Series",
  p(r"The value of \(3 + \cfrac{1}{4 + \cfrac{1}{3 + \cfrac{1}{4 + \cfrac{1}{3 + \ldots\infty}}}}\) is equal to :"),
  opts(r"\(3 + 2\sqrt{3}\)", r"\(4 + \sqrt{3}\)", r"\(2 + \sqrt{3}\)", r"\(1.5 + \sqrt{3}\)"),
  ["D"],
  p(r"\(y = 3 + \cfrac{1}{4 + \cfrac{1}{y}}\)",
    r"\(y = 3 + \frac{y}{4y + 1}\)",
    r"\(y = \frac{12y + 3 + y}{4y + 1}\)",
    r"\(4y^2 + y = 13y + 3\)",
    r"\(4y^2 - 12y - 3 = 0\)",
    r"\(y = \frac{12 \pm \sqrt{144 + 48}}{8} = \frac{12 \pm \sqrt{192}}{8} \Rightarrow \frac{3}{2} + \sqrt{3}, \frac{3}{2} - \sqrt{3}\) (as y is greater than 3 so second value is rejected)",
    r"\(y = \frac{3}{2} + \sqrt{3}\)"))

at(9)

q(16, "Differential Equations",
  p(r"The differential equation satisfied by the system of parabolas \(y^2 = 4a(x + a)\) is :"),
  opts(r"\(y\left(\frac{dy}{dx}\right)^2 - 2x\left(\frac{dy}{dx}\right) - y = 0\)",
       r"\(y\left(\frac{dy}{dx}\right) + 2x\left(\frac{dy}{dx}\right) - y = 0\)",
       r"\(y\left(\frac{dy}{dx}\right)^2 - 2x\left(\frac{dy}{dx}\right) + y = 0\)",
       r"\(y\left(\frac{dy}{dx}\right)^2 + 2x\left(\frac{dy}{dx}\right) - y = 0\)"),
  ["D"],
  p(r"\(2y \cdot \frac{dy}{dx} = 4a \Rightarrow a = \frac{y}{2}\frac{dy}{dx}\)",
    r"\(\because y^2 = 4a(a + x)\)",
    r"\(y^2 = 4 \cdot \frac{y}{2}\frac{dy}{dx}\left(\frac{y}{2}\frac{dy}{dx} + x\right) \Rightarrow y\left(\frac{dy}{dx}\right)^2 + 2x\frac{dy}{dx} - y = 0\)"))

q(17, "Matrices",
  p(r"Let \(A + 2B = \begin{bmatrix} 1 & 2 & 0 \\ 6 & -3 & 3 \\ -5 & 3 & 1 \end{bmatrix}\) and \(2A - B = \begin{bmatrix} 2 & -1 & 5 \\ 2 & -1 & 6 \\ 0 & 1 & 2 \end{bmatrix}\). If Tr(A) denotes the sum of all diagonal elements of the matrix A, then Tr(A) - Tr(B) has value equal to :"),
  opts("0", "3", "2", "1"),
  ["C"],
  p(r"\(A + 2B = \begin{bmatrix} 1 & 2 & 0 \\ 6 & -3 & 3 \\ -5 & 3 & 1 \end{bmatrix}\) ........(1)",
    r"\(2A - B = \begin{bmatrix} 2 & -1 & 5 \\ 2 & -1 & 6 \\ 0 & 1 & 2 \end{bmatrix}\) ........(2)",
    "on solving (1) and (2)",
    r"\(B = \begin{bmatrix} 0 & 1 & -1 \\ 2 & -1 & 0 \\ -2 & 1 & 0 \end{bmatrix}\)",
    r"\(A = \begin{bmatrix} 1 & 0 & 2 \\ 2 & -1 & 3 \\ -1 & 1 & 1 \end{bmatrix}\)",
    r"\(\therefore\ \mathrm{Tr}(A) - \mathrm{Tr}(B) = (1 - 1 + 1) - (0 - 1 + 0) = 1 + 1 = 2\)"))

at(10)

q(18, "Continuity and Differentiability",
  p(r"If \(f(x) = \begin{cases} \frac{1}{|x|} & ;\ |x| \ge 1 \\ ax^2 + b & ;\ |x| \lt 1 \end{cases}\) is differentiable at every point of the domain, then the values of a and b are respectively :"),
  opts(r"\(\frac{1}{2}, \frac{1}{2}\)", r"\(-\frac{1}{2}, \frac{3}{2}\)", r"\(\frac{5}{2}, -\frac{3}{2}\)", r"\(\frac{1}{2}, -\frac{3}{2}\)"),
  ["B"],
  p(r"\(f(x)\) must be continuous at all points",
    r"\(\Rightarrow \lim_{x \to 1^+} f(x) = \lim_{x \to 1^-} f(x)\)",
    r"\(\Rightarrow 1 = a + b\) ......(1)",
    r"Also differentiable at \(x = 1\)",
    r"\(\Rightarrow\) RHD = LHD",
    r"\(\Rightarrow -\left(\frac{1}{x^2}\right)_{x=1} = (2ax + 0)_{x=1} \Rightarrow -1 = 2a\) ......(2)",
    r"by solving (1) &amp; (2) \(\Rightarrow a = -\frac{1}{2}\) and \(b = \frac{3}{2}\)"))

q(19, "Straight Lines",
  p(r"The equation of one of the straight lines which passes through the point (1, 3) and makes an angle \(\tan^{-1}(\sqrt{2})\) with the straight line, \(y + 1 = 3\sqrt{2}\,x\) is :"),
  opts(r"\(4\sqrt{2}\,x - 5y - (5 + 4\sqrt{2}) = 0\)", r"\(4\sqrt{2}\,x + 5y - 4\sqrt{2} = 0\)", r"\(5\sqrt{2}\,x + 4y - (15 + 4\sqrt{2}) = 0\)", r"\(4\sqrt{2}\,x + 5y - (15 + 4\sqrt{2}) = 0\)"),
  ["D"],
  p(r"Line passes through (1, 3) is \(y - 3 = m(x - 1)\)",
    r"Given: \(y + 1 = 3\sqrt{2}\,x\)",
    r"\(\tan\theta = \left|\frac{m - 3\sqrt{2}}{1 + 3\sqrt{2}m}\right| = \sqrt{2}\)",
    r"\(\Rightarrow m^2 - 6\sqrt{2}\,m + 18 = 2(1 + 18m^2 + 6\sqrt{2}\,m) \Rightarrow 35m^2 + 18\sqrt{2}\,m - 16 = 0\)",
    r"\(\Rightarrow m = \frac{-18\sqrt{2} \pm \sqrt{648 + 2240}}{70} = \frac{-18\sqrt{2} \pm 38\sqrt{2}}{70}\)",
    r"\(m = \frac{2\sqrt{2}}{7}, -\frac{4}{5}\sqrt{2}\)",
    r"\(\therefore\) Line is \(y - 3 = \frac{-4}{5}\sqrt{2}\,(x - 1)\)",
    r"\(5y - 15 = -4\sqrt{2}\,x + 4\sqrt{2} \Rightarrow 4\sqrt{2}\,x + 5y - 15 - 4\sqrt{2} = 0\) Or \(y - 3 = \frac{2\sqrt{2}}{7}(x - 1)\)",
    r"\(\Rightarrow 2\sqrt{2}\,x - 7y + 21 - 2\sqrt{2} = 0\)"))

at(11)

q(20, "Straight Lines",
  p(r"The number of integral values of m so that the abscissa of point of intersection of lines \(3x + 4y = 9\) and \(y = mx + 1\) is also an integer, is :"),
  opts("1", "3", "2", "0"),
  ["C"],
  p(r"\(y = mx + 1\) ... (1)",
    r"\(3x + 4y = 9\) .... (2)",
    "On solving the above equations",
    r"\(3x + 4(mx + 1) = 9\)",
    r"\(\Rightarrow x(3 + 4m) = 5 \Rightarrow x = \frac{5}{3 + 4m}\)",
    r"Given abscissa \(\left(\frac{5}{3 + 4m}\right)\) is an integer.",
    r"\(\Rightarrow 3 + 4m = \pm 1\) or \(3 + 4m = \pm 5\)",
    r"\(\Rightarrow 4m = -2, -4\) or \(4m = 2, -8\)",
    r"\(\Rightarrow m = -\frac{1}{2}, -1\) \(\Rightarrow m = \frac{1}{2}, -2\)",
    "Number of integral values of m are 2."))

q(21, "Three Dimensional Geometry",
  p(r"The equation of the planes parallel to the plane \(x - 2y + 2z - 3 = 0\) which are at unit distance from the point (1, 2, 3) is \(ax + by + cz + d = 0\). If \((b - d) = K(c - a)\), then the positive value of K is ________."),
  [],
  {"value": 4, "tolerance": 0},
  p(r"Let equation of plane be \(x - 2y + 2z + \lambda = 0\)",
    "Distance from point (1, 2, 3) is 1",
    r"\(\Rightarrow \left|\frac{1 - 2(2) + 2(3) + \lambda}{\sqrt{1^2 + 2^2 + 2^2}}\right| = 1 \Rightarrow |\lambda + 3| = 3 \Rightarrow \lambda = 0, -6\)",
    r"\(\lambda = -6\)",
    r"\(\therefore\) Equation of plane is \(x - 2y + 2z - 6 = 0\)",
    r"\(a = 1,\ b = -2,\ c = 2,\ d = -6\)",
    r"\(\because (b - d) = k(c - a) \Rightarrow 4 = k(1) \Rightarrow k = 4\)",
    r"For \(\lambda = 0\), equation of plane is \(x - 2y + 2z = 0\)",
    r"\(a = 1,\ b = -2,\ c = 2,\ d = 0\)",
    r"\(\because (b - d) = k(c - a) \Rightarrow k = -2\) (rejected)"))

q(22, "Three Dimensional Geometry",
  p(r"Let the plane \(ax + by + cz + d = 0\) bisect the line joining the points (4, \(-3\), 1) and (2, 3, \(-5\)) at the right angles. If a, b, c, d are integers, then the minimum value of \((a^2 + b^2 + c^2 + d^2)\) is ________."),
  [],
  {"value": 28, "tolerance": 0},
  p(r"Let \(A(4, -3, 1)\) and \(B(2, 3, -5)\)",
    r"Direction ratio of line \(AB = 2, -6, 6 \Rightarrow 1, -3, 3\) (direction ratio of normal)",
    r"Mid-point of \(AB = (3, 0, -2)\)",
    r"Equation of plane : \(1(x - 3) - 3(y - 0) + 3(z + 2) = 0 \Rightarrow x - 3y + 3z + 3 = 0\)",
    r"\(a^2 + b^2 + c^2 + d^2 = 1^2 + (-3)^2 + 3^2 + 3^2 = 28\)"))

at(12)

q(23, "Conic Sections",
  p(r"A square ABCD has all its vertices on the curve \(x^2y^2 = 1\). The midpoints of its sides also lie on the same curve. Then, the square of area of ABCD is ________."),
  [],
  {"value": 80, "tolerance": 0},
  p(r"Let \(A\left(t_1, \frac{1}{t_1}\right)\) and \(C\left(t_3, \frac{1}{t_3}\right)\) lies on \(xy = 1\) and \(B\left(t_2, -\frac{1}{t_2}\right)\) and \(D\left(t_4, -\frac{1}{t_4}\right)\) lies on \(xy = -1\) as shown in the figure.",
    r"ABCD is a square and by symmetry diagonal must intersects at (0, 0)",
    r"\(\Rightarrow \angle AOB = 90^\circ\)",
    r"\(\Rightarrow \frac{-1}{t_1^2} \cdot \frac{1}{t_2^2} = -1\)",
    r"\(\Rightarrow t_1^2 t_2^2 = 1\) ........(i)",
    r"Also mid point of AB is \(P\left(\frac{t_1 + t_2}{2}, \frac{t_2 - t_1}{2t_1t_2}\right)\)",
    r"lies on \(xy = 1\)",
    r"\(\Rightarrow \left(\frac{t_1 + t_2}{2}\right)\left(\frac{t_2 - t_1}{2t_1t_2}\right) = 1\)",
    r"\(t_2^2 - t_1^2 = 4t_1t_2\) ...... (2)",
    r"Now area of square \(= (AB)^2\)",
    r"\(= (t_1 - t_2)^2 + \left(\frac{1}{t_1} + \frac{1}{t_2}\right)^2\)",
    r"\(= (t_1 - t_2)^2 + \frac{(t_2 + t_1)^2}{t_1^2t_2^2}\)",
    r"\(= (t_1 - t_2)^2 + (t_2 + t_1)^2\)",
    r"\(= 2\left(t_1^2 + t_2^2\right)\)",
    r"\(= 2\sqrt{\left(t_2^2 - t_1^2\right)^2 + 4t_1^2t_2^2}\)",
    r"\(= 2\sqrt{16t_1^2t_2^2 + 4t_1^2t_2^2}\)",
    r"\(= 2\sqrt{20} = \sqrt{80}\)",
    "Square of Area = 80.00"))

q(24, "Complex Numbers and Quadratic Equations",
  p(r"Let \(z_1, z_2\) be the roots of the equation \(z^2 + az + 12 = 0\) and \(z_1, z_2\) form an equilateral triangle with origin. Then, the value of \(|a|\) is ________."),
  [],
  {"value": 6, "tolerance": 0},
  p(r"\(\because\ z_1, z_2\) and origin forms an equilateral \(\Delta\)",
    r"\(\therefore\ z_1^2 + z_2^2 = z_1z_2\)",
    r"\(\Rightarrow (z_1 + z_2)^2 = 3z_1z_2\)",
    r"\(\Rightarrow (-a)^2 = 3(12) \Rightarrow |a| = 6\)"))

at(13)

q(25, "Integrals",
  p(r"Let f(x) and g(x) be two functions satisfying \(f(x^2) + g(4 - x) = 4x^3\) and \(g(4 - x) + g(x) = 0\), then the value of \(\int_{-4}^{4} f(x^2)\,dx\) is ________."),
  [],
  {"value": 512, "tolerance": 0},
  p(r"\(I = \int_{-4}^{4} f(x^2)\,dx = 2\int_0^4 f(x^2)\,dx = 2\int_0^4 \left(4x^3 - g(4 - x)\right)dx\)",
    r"\(= 8\int_0^4 x^3\,dx - 2\int_0^4 g(4 - x)\,dx\)",
    r"\(= 8\left(\frac{x^4}{4}\right)_0^4 - 2I_1 = 2^9 - 2I_1\)",
    r"\(I_1 = \int_0^4 g(4 - x)\,dx\) ..................(1)",
    r"\(x \to 4 - x\)",
    r"\(I_1 = \int_0^4 g(x)\,dx\) ..................(2)",
    "Adding (1) and (2)",
    r"\(\Rightarrow 2I_1 = \int_0^4 \left(g(4 - x) + g(x)\right)dx = 0\)",
    r"So \(I = 2^9 = 512\)"))

q(26, "Permutations and Combinations",
  p("The number of times the digit 3 will be written when listing the integers from 1 to 1000 is ________."),
  [],
  {"value": 300, "tolerance": 0},
  p(r"Let the number be xyz, \(0 \le x, y, z \le 9\)",
    "Case-1: '3' appears only one time",
    r"\(\Rightarrow {}^3C_1 \times 9 \times 9 = 243\)",
    "Case-2: '3' appears two times",
    r"\(\Rightarrow {}^3C_2 \times 2 \times 9 = 54\)",
    r"Case-3: '3' appears three times \(\Rightarrow {}^3C_3 \times 3 = 3\)",
    "Total = 243 + 54 + 3 = 300"))

at(14)

q(27, "Relations and Functions",
  p("The missing value in the following figure is ________.",
    img(27, 14, (180, 262, 450, 528), r"A circle divided into eight outer sectors and an inner circle divided into four quarters. Outer sectors clockwise from top left: 2, 3, 5, 4, 7, 8, 12, 1. Inner quarters: top left 1, top right ?, bottom right 3^6, bottom left 4^24")),
  [],
  {"value": 4, "tolerance": 0},
  p(r"Pattern \(\Rightarrow\) Inside number \(= (\text{difference})^{(\text{difference})!}\)",
    r"So, number \(= 2^{2!} = 4\)"))

q(28, "Integrals",
  p(r"If \(f(x) = \int \frac{5x^8 + 7x^6}{(x^2 + 1 + 2x^7)^2}\,dx\), \((x \ge 0)\), \(f(0) = 0\) and \(f(1) = \frac{1}{K}\) then the value of K is ________."),
  [],
  {"value": 4, "tolerance": 0},
  p(r"\(I = \int \frac{5x^8 + 7x^6}{(x^2 + 1 + 2x^7)^2}\,dx\)",
    r"\(= \int \frac{\left(5x^{-6} + 7x^{-8}\right)}{\left(x^{-5} + x^{-7} + 2\right)^2}\,dx\)",
    r"Put \(x^{-5} + x^{-7} + 2 = t\)",
    r"\(\therefore -(5x^{-6} + 7x^{-8})\,dx = dt\)",
    r"\(= -\int \frac{dt}{t^2}\)",
    r"\(= -\left(\frac{1}{-t}\right) + C\)",
    r"\(\therefore\ I = \frac{1}{\left(x^{-5} + x^{-7} + 2\right)} + C\)",
    r"\(f(x) = \frac{x^7}{x^2 + 1 + 2x^7} + c\)",
    r"\(f(0) = 0 \Rightarrow c = 0\)",
    r"\(\therefore\ f(1) = \frac{1}{1 + 1 + 2} = \frac{1}{4}\)",
    r"\(\therefore\ k = 4\)"))

at(15)

q(29, "Trigonometric Functions",
  p(r"The number of solutions of the equation \(|\cot x| = \cot x + \frac{1}{\sin x}\) in the interval \([0, 2\pi]\) is ________."),
  [],
  {"value": 1, "tolerance": 0},
  p(r"If \(x \in \left(0, \frac{\pi}{2}\right]\) &amp; \(\left(\pi, \frac{3\pi}{2}\right]\)",
    r"\(\because \cot x\) is positive",
    r"\(\cot x = \cot x + \frac{1}{\sin x}\)",
    r"\(0 = \frac{1}{\sin x}\) i.e. No solution in \(\left(0, \frac{\pi}{2}\right] \cup \left(\pi, \frac{3\pi}{2}\right]\)",
    r"If \(x \in \left(\frac{\pi}{2}, \pi\right) \cup \left(\frac{3\pi}{2}, 2\pi\right)\)",
    r"\(\because \cot x\) is negative",
    r"\(-\cot x = \cot x + \frac{1}{\sin x}\)",
    r"\(\frac{-2\cos x}{\sin x} = \frac{1}{\sin x}\)",
    r"\(\cos x = -\frac{1}{2}\)",
    r"i.e. \(x = \frac{2\pi}{3}\); one solution in \(\left(\frac{\pi}{2}, \pi\right)\)",
    r"but in \(\left(\frac{3\pi}{2}, 2\pi\right)\) \(\cos x\) is positive",
    r"So no solution in \(\left(\frac{3\pi}{2}, 2\pi\right)\)",
    r"As \(0, 2\pi\) are not in domain.",
    r"\(\therefore\) only one solution in \([0, 2\pi]\)"))

q(30, "Statistics",
  p("The mean age of 25 teachers in a school is 40 years. A teacher retires at the age of 60 years and a new teacher is appointed in his place. If the mean age of the teachers in this school now is 39 years, then the age (in years) of the newly appointed teacher is ________."),
  [],
  {"value": 35, "tolerance": 0},
  p(r"\(n = 25,\ \bar{X} = 40\)",
    r"\(\therefore\ \bar{X} = \frac{\Sigma x}{n} \Rightarrow \Sigma x = 25 \times 40 = 1000\)",
    r"New sum \(= 1000 - 60 + x = 940 + x\)",
    "New average = 39",
    r"\(\therefore\ 39 = \frac{940 + x}{25}\)",
    r"\(\Rightarrow 975 = 940 + x \Rightarrow x = 35\)"))

paper.save()
