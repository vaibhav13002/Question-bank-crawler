"""24 Jun 2022 Shift 1, Maths (Q1-Q30), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2022-06-24-s1-mat")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(1, "Complex Numbers and Quadratic Equations",
  p(r"Let \(A = \{z \in \mathbb{C} : 1 \le |z - (1 + i)| \le 2\}\) and \(B = \{z \in A : |z - (1 - i)| = 1\}\). Then, B :"),
  opts("is an empty set", "contains exactly two elements", "Contains exactly three elements", "is an infinite set"),
  ["D"],
  p(img(1, 2, (300, 505, 600, 752), "Argand diagram with axes: a large circle of radius 2 centred at 1 + i, and two unit circles centred at 1 + i and 1 - i touching each other on the real axis; the points A and B mark the ends of the minor arc of the lower unit circle that lies inside the large circle."),
    r"Set A contains all points on minor arc AB of circle \(|z - (1 - i)| = 1\)"))

q(2, "Binomial Theorem",
  p(r"The remainder when \(3^{2022}\) is divided by 5 is :"),
  opts("1", "2", "3", "4"),
  ["D"],
  p(r"\(9^{1011} = (10 - 1)^{1011} = 10\lambda - 1 = 5\mu - 1\)",
    r"\(\Rightarrow\) remainder = 4"))

q(3, "Application of Derivatives",
  p("The surface area of a balloon of spherical shape being inflated, increases at a constant rate. If initially, the radius of balloon is 3 units and after 5 seconds, it becomes 7 units, then its radius after 9 seconds is :"),
  opts("9", "10", "11", "12"),
  ["A"],
  p(r"\(A = 4\pi r^2\)",
    r"\(\frac{dA}{dt} = 8\pi r\frac{dr}{dt} = k\)",
    r"\(4\pi r^2 = kt + C\)",
    r"at \(t = 0,\ r = 3 \Rightarrow 36\pi = C\)",
    r"at \(t = 5,\ r = 7 \Rightarrow 4\pi \times 49 = 5k + 36\pi\)",
    r"\(\Rightarrow 5K = 4\pi(49 - 9)\)",
    r"\(5K = 4\pi \times 40\)",
    r"\(K = 32\pi\)",
    r"\(\Rightarrow 4\pi r^2 = 32\pi t + 36\pi\)",
    r"\(\Rightarrow r^2 = 8t + 9 \Rightarrow r^2 = 81 \Rightarrow r = 9\)"))

at(3)

q(4, "Probability",
  p(r"Bag A contains 2 white, 1 black and 3 red balls and bag B contains 3 black, 2 red and n white balls. One bag is chosen at random and 2 balls drawn from it at random, are found to be 1 red and 1 black. If the probability that both balls come from Bag A is \(\frac{6}{11}\), then n is equal to _________."),
  opts("13", "6", "4", "3"),
  ["C"],
  None)

q(5, "Conic Sections",
  p(r"Let \(x^2 + y^2 + Ax + By + C = 0\) be a circle passing through (0, 6) and touching the parabola \(y = x^2\) at (2, 4). Then A + C is equal to _________."),
  opts("16", r"\(88/5\)", "72", "-8"),
  ["A"],
  p(img(5, 3, (300, 975, 700, 1345), "Parabola y = x^2 with a circle passing through the point (0, 6) and touching the parabola at (2, 4)."),
    r"Equation of tangent to parabola at (2,4) \(y - 4 = m(x - 2)\)",
    r"\(\frac{dy}{dx} = 2x \Rightarrow m = \left.\frac{dy}{dx}\right|_{(2,4)} = 4\)",
    r"\(y - 4 = 4(x - 2) \Rightarrow 4x - y - 4 = 0\)",
    r"Let equation of circle be \(S + \lambda L = 0\)",
    r"\((x - 2)^2 + (y - 4)^2 + \lambda(4x - y - 4) = 0\)",
    r"It passes through (0,6) \(\Rightarrow 4 + 4 + \lambda(0 - 6 - 4) = 0\)",
    r"\(\lambda = \frac{8}{10} = \frac{4}{5}\)",
    r"\((x - 2)^2 + (y - 4)^2 + \frac{4}{5}(4x - y - 4) = 0\)",
    r"\(x^2 + y^2 + \left(\frac{16}{5}x - 4x\right) + \left(-8y - \frac{4}{5}y\right) + \left(20 - \frac{16}{5}\right) = 0\)",
    r"\(x^2 + y^2 - \frac{4}{5}x - \frac{44y}{5} + \frac{84}{5} = 0\)",
    r"\(A = -\frac{4}{5},\ B = -\frac{44}{5},\ C = \frac{84}{5}\)",
    r"\(A + C = \frac{80}{5} = 16\)"))

at(4)

q(6, "Determinants",
  p(r"The number of values of \(\alpha\) for which the system of equations :",
    r"\(x + y + z = \alpha\)",
    r"\(\alpha x + 2\alpha y + 3z = -1\)",
    r"\(x + 3\alpha y + 5z = 4\)",
    "is inconsistent, is"),
  opts("0", "1", "2", "3"),
  ["B"],
  None)

q(7, "Complex Numbers and Quadratic Equations",
  p(r"If the sum of the squares of the reciprocals of the roots \(\alpha\) and \(\beta\) of the equation \(3x^2 + \lambda x - 1 = 0\) is 15, then \(6(\alpha^3 + \beta^3)^2\) is equal to :"),
  opts("18", "24", "36", "96"),
  ["B"],
  p(r"\(3x^2 + \lambda x - 1 = 0\)",
    r"\(\alpha + \beta = \frac{-\lambda}{3},\ \alpha\beta = -\frac{1}{3}\)",
    r"\(\frac{1}{\alpha^2} + \frac{1}{\beta^2} = 15 \Rightarrow \alpha^2 + \beta^2 = 15\alpha^2\beta^2\)",
    r"\(\Rightarrow (\alpha + \beta)^2 - 2\alpha\beta = 15(\alpha\beta)^2\)",
    r"\(\Rightarrow \frac{\lambda^2}{9} - 2\left(-\frac{1}{3}\right) = 15\left(-\frac{1}{3}\right)^2\)",
    r"\(\Rightarrow \frac{\lambda^2}{9} + \frac{2}{3} = \frac{5}{3} \Rightarrow \lambda^2 = 9\)",
    r"\(6(\alpha^3 + \beta^3)^2 = 6\left((\alpha + \beta)^3 - 3\alpha\beta(\alpha + \beta)\right)^2\)",
    r"\(= 6\left(-\frac{\lambda^3}{27} + \left(-\frac{\lambda}{3}\right)\right)^2\)",
    r"\(= 6\frac{\lambda^2}{9}\left(\frac{\lambda^2}{9} + 1\right)^2\)",
    r"\(= 6 \times \frac{9}{9} \times \left(\frac{9}{9} + 1\right)^2 = 6 \times 4 = 24\)"))

at(5)

q(8, "Inverse Trigonometric Functions",
  p(r"The set of all values of k for which \((\tan^{-1}x)^3 + (\cot^{-1}x)^3 = k\pi^3,\ x \in \mathbf{R}\), is the interval :"),
  opts(r"\(\left[\frac{1}{32}, \frac{7}{8}\right)\)", r"\(\left(\frac{1}{24}, \frac{13}{16}\right]\)",
       r"\(\left[\frac{1}{48}, \frac{13}{16}\right]\)", r"\(\left[\frac{1}{32}, \frac{9}{8}\right)\)"),
  ["A"],
  p(r"Let \(\tan^{-1}x = t,\ \cot^{-1}x = \frac{\pi}{2} - t\)",
    r"\(y = t^3 + \left(\frac{\pi}{2} - t\right)^3\)",
    r"\(y = t^3 + \left(\frac{\pi^3}{8} - t^3 + \frac{3\pi}{2}t^2 - \frac{3\pi^2}{4}t\right)\)",
    r"\(y = \frac{3\pi}{2}t^2 - \frac{3\pi^2}{4}t + \frac{\pi^3}{8},\ t \in \left(-\frac{\pi}{2}, \frac{\pi}{2}\right)\)",
    r"\(t = -\frac{b}{2a} = \frac{\frac{3\pi^2}{4}}{2 \times \frac{3\pi}{2}} = \frac{\pi}{4}\)",
    img(8, 6, (310, 224, 600, 395), "Upward-opening parabola y against t, with t-axis marks at minus pi over 2, pi over 4 (the vertex) and pi over 2."),
    r"Range of \(y \in \left[F\left(\frac{\pi}{4}\right), F\left(-\frac{\pi}{2}\right)\right]\)",
    r"\(t = \frac{\pi}{4},\ y = \frac{\pi^3}{64} + \frac{\pi^3}{64} = \frac{\pi^3}{32}\)",
    r"\(t = -\frac{\pi}{2},\ y = -\frac{\pi^3}{8} + \pi^3 = \frac{7}{8}\pi^3\)",
    r"\(y \in \left[\frac{\pi^3}{32}, \frac{7\pi^3}{8}\right) \Rightarrow k \in \left[\frac{1}{32}, \frac{7}{8}\right)\)"))

q(9, "Determinants",
  p(r"Let \(S = \{\sqrt{n} : 1 \le n \le 50 \text{ and } n \text{ is odd}\}\).",
    r"Let \(a \in S\) and \(A = \begin{bmatrix} 1 & 0 & a \\ -1 & 1 & 0 \\ -a & 0 & 1 \end{bmatrix}\).",
    r"If \(\sum_{a \in S} \det(\operatorname{adj} A) = 100\lambda\), then \(\lambda\) is equal to :"),
  opts("218", "221", "663", "1717"),
  ["B"],
  p(r"\(|\operatorname{adj}A| = |A|^{n-1}\), \(n \to\) order of det",
    r"\(|\operatorname{adj}A| = |A|^2\)",
    r"\(|A| = \begin{vmatrix} 1 & 0 & a \\ -1 & 1 & 0 \\ -a & 0 & 1 \end{vmatrix} = 1(1 - 0) + a(a) = 1 + a^2\)",
    r"\(|\operatorname{adj}A| = (1 + a^2)^2\)",
    r"Now \(S = \{\sqrt{n},\ 1 \le n \le 50\}\), n = odd integer",
    r"\(\sum \det(\operatorname{adj}A) = \sum (a^2 + 1)^2 = \sum (n + 1)^2\)",
    r"\(= 2^2 + 4^2 + \dots + 48^2 + 50^2\)",
    r"\(= 2^2(1^2 + 2^2 + \dots + 25^2)\)",
    r"\(= 2^2\,\frac{25 \times 26 \times 51}{6}\)",
    r"\(= 100 \times 221\)",
    r"\(\Rightarrow \lambda = 221\)"))

at(6)

q(10, "Application of Derivatives",
  p(r"For the function \(f(x) = 4\log_e(x - 1) - 2x^2 + 4x + 5,\ x \gt 1\), which one of the following is NOT correct ?"),
  opts(r"\(f\) is increasing in \((1, 2)\) and decreasing in \((2, \infty)\)",
       r"\(f(x) = -1\) has exactly two solutions",
       r"\(f'(e) - f''(2) \lt 0\)",
       r"\(f(x) = 0\) has a root in the interval \((e, e + 1)\)"),
  ["C"],
  None)

q(11, "Application of Derivatives",
  p(r"If the tangent at the point \((x_1, y_1)\) on the curve \(y = x^3 + 3x^2 + 5\) passes through the origin, then \((x_1, y_1)\) does NOT lie on the curve :"),
  opts(r"\(x^2 + \frac{y^2}{81} = 2\)", r"\(\frac{y^2}{9} - x^2 = 8\)", r"\(y = 4x^2 + 5\)", r"\(\frac{x}{3} - y^2 = 2\)"),
  ["D"],
  None)

at(7)

q(12, "Application of Derivatives",
  p(r"The sum of absolute maximum and absolute minimum values of the function \(f(x) = |2x^2 + 3x - 2| + \sin x\cos x\) in the interval \([0, 1]\) is :"),
  opts(r"\(3 + \frac{\sin(1)\cos^2(\frac{1}{2})}{2}\)", r"\(3 + \frac{1}{2}(1 + 2\cos(1))\sin(1)\)",
       r"\(5 + \frac{1}{2}(\sin(1) + \sin(2))\)", r"\(2 + \sin\left(\frac{1}{2}\right)\cos\left(\frac{1}{2}\right)\)"),
  ["B"],
  p(r"\(f(x) = |2x^2 + 3x - 2| + \sin x\cos x\), \(x \in [0, 1]\)",
    r"\(y = 2x^2 + 3x - 2 = (x + 2)(2x - 1)\)",
    r"\(f(x) = |(x + 2)(2x - 1)| + \frac{1}{2}\sin(2x)\)",
    r"C-1 when \(0 \le x \le \frac{1}{2}\)",
    r"\(f(x) = -(2x^2 + 3x - 2) + \frac{1}{2}\sin(2x)\)",
    r"\(f'(x) = -(4x + 3) + \cos(2x)\)",
    r"\(x \in \left[0, \frac{1}{2}\right) \Rightarrow 4x + 3 \in [3, 5) \Rightarrow -(4x + 3) \in [-5, -3]\)",
    r"\(f'(x) \lt 0\ \forall\ x \in \left[0, \frac{1}{2}\right) \Rightarrow f(x)\downarrow\)",
    r"\(f(x)_{\max} = f(0) = 2,\ f(x)_{\min} = f(1/2) = \frac{\sin 1}{2}\)",
    r"C-2 When \(x \in \left[\frac{1}{2}, 1\right]\)",
    r"\(f(x) = (2x^2 + 3x - 2) + \frac{1}{2}\sin(2x)\)",
    r"\(f'(x) = 4(x + 3) + \cos(2x)\)",
    r"For \(x \in \left[\frac{1}{2}, 1\right] \Rightarrow 4x + 3 \in [5, 7]\)",
    r"\(f'(x) \gt 0\ \forall\ x \in \left[\frac{1}{2}, 1\right] \Rightarrow f(x)\uparrow\)",
    r"\(f(0) = 2,\ f\left(\frac{1}{2}\right) = \sin(1),\ f(1) = 3 + \frac{1}{2}\sin(2)\)",
    "sum of maximum and minimum",
    r"\(= 3 + \frac{1}{2}(\sin 2 + \sin 1)\)",
    img(12, 9, (540, 160, 820, 320), "V-shaped graph of f on [0, 1] with its minimum at x = 1/2, higher at both end points 0 and 1.")),
  note="The printed working has a slip: f'(x) on [1/2, 1] is written 4(x + 3) + cos 2x instead of 4x + 3 + cos 2x; the answer is unaffected.")

at(8)

q(13, "Sequences and Series",
  p(r"If \(\{a_i\}_{i=1}^{n}\), where n is an even integer, is an arithmetic progression with common difference 1, and \(\sum_{i=1}^{n} a_i = 192\), \(\sum_{i=1}^{n/2} a_{2i} = 120\), then n is equal to :"),
  opts("48", "96", "92", "104"),
  ["B"],
  p(r"\(a_1 + a_2 + a_3 + a_4 + \dots + a_n = 192\)",
    r"\(a_2 + a_4 + a_6 + a_8 + \dots = 120\) .....(i)",
    r"\(\Rightarrow a_1 + a_3 + a_5 + \dots = 192 - 120 = 72\) ....(ii)",
    "By (i) and (ii)",
    r"\((a_2 - a_1) + (a_4 - a_3) + \dots = 48\)",
    r"\(1 + 1 + \dots \frac{n}{2}\) terms \(= 48\)",
    r"\(\Rightarrow \frac{n}{2} = 48 \Rightarrow n = 96\)"))

q(14, "Differential Equations",
  p(r"If \(x = x(y)\) is the solution of the differential equation \(y\frac{dx}{dy} = 2x + y^3(y + 1)e^y\), \(x(1) = 0\); then \(x(e)\) is equal to :"),
  opts(r"\(e^3(e^e - 1)\)", r"\(e^e(e^3 - 1)\)", r"\(e^2(e^e + 1)\)", r"\(e^e(e^2 - 1)\)"),
  ["A"],
  None)

at(9)

q(15, "Conic Sections",
  p(r"Let \(\lambda x - 2y = \mu\) be a tangent to the hyperbola \(a^2x^2 - y^2 = b^2\). Then \(\left(\frac{\lambda}{a}\right)^2 - \left(\frac{\mu}{b}\right)^2\) is equal to :"),
  opts("-2", "-4", "2", "4"),
  ["D"],
  None)

q(16, "Vector Algebra",
  p(r"Let \(\hat{a}, \hat{b}\) be unit vectors. If \(\vec{c}\) be a vector such that the angle between \(\hat{a}\) and \(\vec{c}\) is \(\frac{\pi}{12}\), and \(\hat{b} = \vec{c} + 2(\vec{c} \times \hat{a})\), then \(|6\vec{c}|^2\) is equal to :"),
  opts(r"\(6(3 - \sqrt{3})\)", r"\(3 + \sqrt{3}\)", r"\(6(3 + \sqrt{3})\)", r"\(6(\sqrt{3} + 1)\)"),
  ["C"],
  p(r"\(|\vec{b}| = \sqrt{c^2 + 4(\vec{c} \times \vec{a})^2 + 0}\)",
    r"\(1 = c^2 + 4c^2\sin^2\frac{\pi}{12}\)",
    r"\(1 = c^2 + 4c^2 \times \left(\frac{\sqrt{3} - 1}{2\sqrt{2}}\right)^2\)",
    r"\(1 = c^2 + c^2\left(\frac{4 - 2\sqrt{3}}{2}\right) \Rightarrow 1 = c^2 + c^2(2 - \sqrt{3})\)",
    r"\(1 = c^2(3 - \sqrt{3}) \Rightarrow 3 + \sqrt{3} = c^2(3 - \sqrt{3})(3 + \sqrt{3})\)",
    r"\(3 + \sqrt{3} = 6c^2\)",
    r"\(6(3 + \sqrt{3}) = (6c)^2\)"))

at(10)

q(17, "Probability",
  p(r"If a random variable X follows the Binomial distribution B(33, p) such that \(3P(X = 0) = P(X = 1)\), then the value of \(\frac{P(X = 15)}{P(X = 18)} - \frac{P(X = 16)}{P(X = 17)}\) is equal to :"),
  opts("1320", "1088", r"\(\frac{120}{1331}\)", r"\(\frac{1088}{1089}\)"),
  ["A"],
  None)

q(18, "Relations and Functions",
  p(r"The domain of the function \(f(x) = \frac{\cos^{-1}\left(\frac{x^2 - 5x + 6}{x^2 - 9}\right)}{\log_e(x^2 - 3x + 2)}\) is :"),
  opts(r"\((-\infty, 1) \cup (2, \infty)\)", r"\((2, \infty)\)", r"\(\left[-\frac{1}{2}, 1\right) \cup (2, \infty)\)",
       r"\(\left[-\frac{1}{2}, 1\right) \cup (2, \infty) - \left\{\frac{3 + \sqrt{5}}{2}, \frac{3 - \sqrt{5}}{2}\right\}\)"),
  ["A", "B", "C", "D"],
  p(r"\(\frac{x^2 - 5x + 6}{x^2 - 9} = \frac{x - 2}{x + 3}\) for \(x \ne \pm 3\); \(-1 \le \frac{x - 2}{x + 3} \le 1\) gives \(x \ge -\frac{1}{2}\)",
    r"\(x^2 - 3x + 2 \gt 0\) gives \(x \lt 1\) or \(x \gt 2\), and \(x^2 - 3x + 2 \ne 1\) gives \(x \ne \frac{3 \pm \sqrt{5}}{2}\)",
    r"So the domain is \(\left[-\frac{1}{2}, 1\right) \cup (2, \infty) - \left\{\frac{3 + \sqrt{5}}{2}, \frac{3 - \sqrt{5}}{2}, 3\right\}\), which matches no option exactly (option D leaves out the point 3)."),
  status='BONUS',
  key='Bonus on review (NTA key: option D, Resonance: D or Bonus)',
  note='The domain is [-1/2, 1) U (2, infinity) minus {(3 + sqrt5)/2, (3 - sqrt5)/2, 3}: x = 3 must also be removed because x^2 - 9 = 0 there. Option D leaves x = 3 in, so no option is exactly right. A solution has been added.')

q(19, "Trigonometric Functions",
  p(r"Let \(S = \left\{\theta \in [-\pi, \pi] - \left\{\pm\frac{\pi}{2}\right\} : \sin\theta\tan\theta + \tan\theta = \sin 2\theta\right\}\). If \(T = \sum_{\theta \in S}\cos 2\theta\), then \(T + n(S)\) is equal to :"),
  opts(r"\(7 + \sqrt{3}\)", "9", r"\(8 + \sqrt{3}\)", "10"),
  ["B"],
  p(r"\(\sin\theta\tan\theta + \tan\theta = \sin 2\theta\)",
    r"\(\tan\theta(\sin\theta + 1) - 2\sin\theta\cos\theta = 0\)",
    r"\(\sin\theta\left(\frac{\sin\theta + 1}{\cos\theta} - 2\cos\theta\right) = 0\)",
    r"\(\sin\theta = 0\) or \(\sin\theta + 1 - 2\cos^2\theta = 0\)",
    r"\(\theta = 0, \pi, -\pi\)",
    r"\(\sin\theta + 1 - 2(1 - \sin^2\theta) = 0\)",
    r"\(2\sin^2\theta + \sin\theta - 1 = 0\)",
    r"\(\sin\theta = -1, \frac{1}{2}\)",
    r"\(\theta = -\frac{\pi}{2}, \frac{\pi}{6}, \frac{5\pi}{6}\)",
    r"Hence, \(S = \left\{0, \frac{\pi}{6}, \frac{5\pi}{6}\right\} \Rightarrow n(S) = 5\)",
    r"\(T = \sum\cos(2\theta) = \cos(0) + \cos(\pi/3) + \cos(5\pi/3) + \cos(2\pi) + \cos(-2\pi)\)",
    r"\(= 1 + \frac{1}{2} + \frac{1}{2} + 1 + 1 = 4\)",
    r"\(T + n(S) = 4 + 5 = 9\)"),
  note="The printed working omits 0, pi and -pi from the set S it writes down, but counts them in n(S) = 5 and in T; the answer is unaffected.")

at(11)

q(20, "Sets",
  p(r"The number of choices for \(\Delta \in \{\wedge, \vee, \Rightarrow, \Leftrightarrow\}\), such that \((p\ \Delta\ q) \Rightarrow ((p\ \Delta \sim q) \vee ((\sim p)\ \Delta\ q))\) is a tautology, is :"),
  opts("1", "2", "3", ""),
  ["B"],
  p(r"\(\wedge\): for p, q both true, \(p \wedge q\) is true but \((p \wedge \sim q) \vee (\sim p \wedge q)\) is false, so it is not a tautology.",
    r"\(\vee\): \((p \vee \sim q) \vee (\sim p \vee q)\) is always true, so it is a tautology.",
    r"\(\Rightarrow\): \((p \Rightarrow \sim q) \vee (\sim p \Rightarrow q) = (\sim p \vee \sim q) \vee (p \vee q)\) is always true, so it is a tautology.",
    r"\(\Leftrightarrow\): for p, q both true, \(p \Leftrightarrow q\) is true but \((p \Leftrightarrow \sim q) \vee (\sim p \Leftrightarrow q)\) is false, so it is not a tautology.",
    r"So there are 2 choices."),
  status='NEEDS_REVIEW',
  note='Option (D) is blank in the source PDF: copy its text from the NTA paper (most likely 4). The answer itself is verified: only the choices disjunction and implication make the statement a tautology, so the count is 2 (option B); a solution has been added.')

q(21, "Permutations and Combinations",
  p(r"The number of one-one functions \(f : \{a, b, c, d\} \to \{0, 1, 2, \dots, 10\}\) such that \(2f(a) - f(b) + 3f(c) + f(d) = 0\) is _________."),
  [],
  {"value": 31, "tolerance": 0},
  None)

q(22, "Permutations and Combinations",
  p(r"In an examination, there are 5 multiple choice questions with 3 choices, out of which exactly one is correct. There are 3 marks for each correct answer, \(-2\) marks for each wrong answer and 0 mark if the question is not attempted. Then, the number of ways a student appearing in the examination gets 5 marks is _________."),
  [],
  {"value": 40, "tolerance": 0},
  None)

at(12)

q(23, "Straight Lines",
  p(r"Let \(A\left(\frac{3}{\sqrt{a}}, \sqrt{a}\right)\), \(a \gt 0\), be a fixed point in the xy-plane. The image of A in y-axis be B and the image of B in x-axis be C. If \(D(3\cos\theta, a\sin\theta)\) is a point in the fourth quadrant such that the maximum area of \(\triangle ACD\) is 12 square units, then a is equal to _________."),
  [],
  {"value": 8, "tolerance": 0},
  None)

q(24, "Three Dimensional Geometry",
  p(r"Let a line having direction ratios 1, \(-4\), 2 intersect the lines \(\frac{x - 7}{3} = \frac{y - 1}{-1} = \frac{z + 2}{1}\) and \(\frac{x}{2} = \frac{y - 7}{3} = \frac{z}{1}\) at the points A and B. Then \((AB)^2\) is equal to _________."),
  [],
  {"value": 84, "tolerance": 0},
  None)

q(25, "Continuity and Differentiability",
  p(r"The number of points where the function",
    r"\(f(x) = \begin{cases} |2x^2 - 3x - 7| & \text{if } x \le -1 \\ [4x^2 - 1] & \text{if } -1 \lt x \lt 1 \\ |x + 1| + |x - 2| & \text{if } x \ge 1, \end{cases}\)",
    r"\([t]\) denotes the greatest integer \(\le t\), is discontinuous is _________."),
  [],
  {"value": 7, "tolerance": 0},
  p(r"At \(x = -1\): \(f(-1) = |2 + 3 - 7| = 2\), and as \(x \to -1^+\), \(4x^2 - 1 \to 3^-\), so \([4x^2 - 1] \to 2\). f is continuous at \(x = -1\).",
    r"In \((-1, 1)\), \([4x^2 - 1]\) jumps where \(4x^2 - 1 = 0, 1, 2\), i.e. at \(x = \pm\frac{1}{2}, \pm\frac{1}{\sqrt{2}}, \pm\frac{\sqrt{3}}{2}\): 6 points (at \(x = 0\), \(4x^2 - 1 = -1\) is a minimum and f stays continuous).",
    r"At \(x = 1\): left limit \([3^-] = 2\), but \(f(1) = |2| + |-1| = 3\), so f is discontinuous.",
    r"Total number of points of discontinuity = 6 + 1 = 7"),
  key='Verified on review (NTA key: 7, Resonance: 8)',
  note="f is continuous at x = -1 (both sides give 2), [4x^2 - 1] jumps at x = +-1/2, +-1/sqrt2, +-sqrt3/2 (6 points), and at x = 1 the left limit is 2 while f(1) = 3, so there are 7 points of discontinuity, NTA's answer. The source prints no working; a solution has been added.")

q(26, "Integrals",
  p(r"Let \(f(\theta) = \sin\theta + \int_{-\pi/2}^{\pi/2}(\sin\theta + t\cos\theta)f(t)\,dt\). Then the value of \(\left|\int_0^{\pi/2}f(\theta)\,d\theta\right|\) is _________."),
  [],
  {"value": 1, "tolerance": 0},
  None)

q(27, "Integrals",
  p(r"Let \(\max_{0 \le x \le 2}\left\{\frac{9 - x^2}{5 - x}\right\} = \alpha\) and \(\min_{0 \le x \le 2}\left\{\frac{9 - x^2}{5 - x}\right\} = \beta\).",
    r"If \(\int_{\beta - \frac{8}{3}}^{2\alpha - 1}\max\{\frac{9 - x^2}{5 - x}, x\}\,dx = \alpha_1 + \alpha_2\log_e\left(\frac{8}{15}\right)\) then \(\alpha_1 + \alpha_2\) is equal to _________."),
  [],
  {"value": 34, "tolerance": 0},
  None)

at(13)

q(28, "Conic Sections",
  p(r"If two tangents drawn from a point \((\alpha, \beta)\) lying on the ellipse \(25x^2 + 4y^2 = 1\) to the parabola \(y^2 = 4x\) are such that the slope of one tangent is four times the other, then the value of \((10\alpha + 5)^2 + (16\beta^2 + 50)^2\) equals _________."),
  [],
  {"value": 2929, "tolerance": 0},
  None)

q(29, "Application of Integrals",
  p(r"Let S be the region bounded by the curves \(y = x^3\) and \(y^2 = x\). The curve \(y = 2|x|\) divides S into two regions of areas \(R_1\) and \(R_2\). If \(\max\{R_1, R_2\} = R_2\), then \(\frac{R_2}{R_1}\) is equal to _________."),
  [],
  {"value": 19, "tolerance": 0},
  None)

q(30, "Three Dimensional Geometry",
  p(r"If the shortest distance between the lines \(\vec{r} = (-\hat{i} + 3\hat{k}) + \lambda(\hat{i} - a\hat{j})\) and \(\vec{r} = (-\hat{j} + 2\hat{k}) + \mu(\hat{i} - \hat{j} + \hat{k})\) is \(\sqrt{\frac{2}{3}}\), then the integral value of a is equal to _________."),
  [],
  {"value": 2, "tolerance": 0},
  None,
  key="NTA answer as quoted by Resonance (Resonance prints no answer of its own)")

paper.save()
