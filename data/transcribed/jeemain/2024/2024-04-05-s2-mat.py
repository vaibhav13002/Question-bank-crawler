"""5 Apr 2024 Shift 2, Maths (Q61-Q90), from Career Point's whole-paper questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2024-04-05-s2-mat")
q, img, at = paper.q, paper.img, paper.at

at(21)

q(61, "Continuity and Differentiability",
  p(r"Let \(f : [-1, 2] \to \mathbf{R}\) be given by \(f(x) = 2x^2 + x + [x^2] - [x]\), where \([t]\) denotes the greatest integer less than or equal to \(t\). The number of points, where \(f\) is not continuous, is :"),
  opts("6", "3", "4", "5"),
  ["C"],
  p(r"Doubtful points : \(-1, 0, 1, \sqrt{2}, \sqrt{3}, 2\)",
    r"at \(x = \sqrt{2}, \sqrt{3}\)",
    r"\(f(x) = (2x^2 + x - [x]) + [x^2]\) = Discount (the part \(2x^2 + x - [x]\) is continuous there)",
    r"at \(x = -1\) :",
    r"RHL \(\Rightarrow f(x) = 2 - 1 - (-1) + 0 = 2\), \(f(-1) = 2 - 1 - (-1) + 1 = 3\) : Dis.",
    r"at \(x = 2\) :",
    r"LHL \(\Rightarrow f(x) = 8 + 2 - 1 + 3 = 12\), \(f(2) = 8 + 2 - 2 + 4 = 12\) : cont.",
    r"at \(x = 0\) :",
    r"LHL \(\Rightarrow 0 + 0 - (-1) + 0 = 1\), \(f(0) = 0\) : Dis.",
    r"at \(x = 1\)",
    r"LHL \(\Rightarrow 2 + 1 - 0 + 0 = 3\), \(f(1) = 3 - 1 + 1 = 3\), RHL \(\Rightarrow 2 + 1 - 1 + 1 = 3\) : Cont."))

q(62, "Differential Equations",
  p(r"The differential equation of the family of circles passing the origin and having center at the line \(y = x\) is :"),
  opts(r"\((x^2 - y^2 + 2xy)dx = (x^2 - y^2 + 2xy)dy\)",
       r"\((x^2 + y^2 + 2xy)dx = (x^2 + y^2 - 2xy)dy\)",
       r"\((x^2 - y^2 + 2xy)dx = (x^2 - y^2 - 2xy)dy\)",
       r"\((x^2 + y^2 - 2xy)dx = (x^2 + y^2 + 2xy)dy\)"),
  ["C"],
  p(r"\(C \equiv x^2 + y^2 + gx + gy = 0\) .....(1)",
    r"\(2x + 2yy' + g + gy' = 0\)",
    r"\(g = -\left(\dfrac{2x + 2yy'}{1 + y'}\right)\)",
    "put in (1)",
    r"\(x^2 + y^2 - \left(\dfrac{2x + 2yy'}{1 + y'}\right)(x + y) = 0\)",
    r"\((x^2 - y^2 - 2xy)y' = x^2 - y^2 + 2xy\)"))

q(63, "Complex Numbers and Quadratic Equations",
  p(r"Let \(S_1 = \{z \in C : |z| \le 5\}\), \(S_2 = \{z \in C : \operatorname{Im}\left(\dfrac{z + 1 - \sqrt{3}i}{1 - \sqrt{3}i}\right) \ge 0\}\) and \(S_3 = \{z \in C : \operatorname{Re}(z) \ge 0\}\). Then the area of region \(S_1 \cap S_2 \cap S_3\) is"),
  opts(r"\(\dfrac{125\pi}{6}\)", r"\(\dfrac{125\pi}{24}\)", r"\(\dfrac{125\pi}{4}\)", r"\(\dfrac{125\pi}{12}\)"),
  ["D"],
  p(r"\(S_1 : x^2 + y^2 \le 25\) .....(1)",
    r"\(S_2 : \operatorname{Im}\) of \(\dfrac{z + (1 - \sqrt{3}i)}{(1 - \sqrt{3}i)} \ge 0\)",
    r"\(\operatorname{Im}\) of \(\left(\dfrac{x + iy}{1 - \sqrt{3}i} + 1\right) \ge 0\)",
    r"\(\operatorname{Im}\) of \(\left(\dfrac{(x + iy)(1 + \sqrt{3}i)}{4}\right) \ge 0\)",
    r"\(\Rightarrow \sqrt{3}x + y \ge 0\) ......(2)",
    r"\(S_3 : x \ge 0\) ......(3)",
    r"Area \(= \dfrac{5}{12}(\pi(5)^2)\)",
    img(63, 22, (195, 450, 500, 668), "Circle centred at the origin; the line y = minus root 3 x passes through the centre at 60 degrees below the positive x-axis; the region to the right of the y-axis (x at least 0) lying above this line inside the circle is shaded")))

at(22)

q(64, "Application of Integrals",
  p(r"The area enclosed between the curves \(y = x|x|\) and \(y = x - |x|\) is :"),
  opts(r"\(\dfrac{8}{3}\)", r"\(\dfrac{2}{3}\)", "1", r"\(\dfrac{4}{3}\)"),
  ["D"],
  p(img(64, 22, (205, 830, 565, 1095), "Graph of y = x squared for x greater than 0 and y = minus x squared for x less than 0, with the line y = 2x for x less than 0 and y = 0 for x greater than 0; they meet at (0, 0) and (-2, -4), and the thin region between y = 2x and y = minus x squared for x from -2 to 0 is shaded"),
    r"\(A = \displaystyle\int_{-2}^{0} (-x^2 - 2x)\,dx = \dfrac{4}{3}\)"))

q(65, "Permutations and Combinations",
  p(r"60 words can be made using all the letters of the word BHBJO, with or without meaning. If these words are written as in a dictionary, then the 50\(^{\text{th}}\) word is :"),
  opts("OBBHJ", "HBBJO", "OBBJH", "JBBOH"),
  ["C"],
  p(r"B B H J O",
    r"B \(\_\_\_\_\_\) \(4! = 24\)",
    r"H \(\_\_\_\_\_\) \(\dfrac{4!}{2!} = 12\)",
    r"J \(\_\_\_\_\_\) \(\dfrac{4!}{2!} = 12\)",
    r"O B B H J",
    r"O B B J H \(\rightarrow 50^{\text{th}}\) rank"))

at(23)

q(66, "Vector Algebra",
  p(r"Let \(\vec{a} = 2\hat{i} + 5\hat{j} - \hat{k}\), \(\vec{b} = 2\hat{i} - 2\hat{j} + 2\hat{k}\) and \(\vec{c}\) be three vectors such that \((\vec{c} + \hat{i}) \times (\vec{a} + \vec{b} + \hat{i}) = \vec{a} \times (\vec{c} + \hat{i})\), \(\vec{a} \cdot \vec{c} = -29\), then \(\vec{c} \cdot (-2\hat{i} + \hat{j} + \hat{k})\) is equal to :"),
  opts("10", "5", "15", "12"),
  ["B"],
  p(r"Let's assume \(\vec{v} = \vec{a} + \vec{b} + \hat{i} = 5\hat{i} + 3\hat{j} + \hat{k}\) and \(\vec{c} + \hat{i} = \vec{p}\)",
    "So,",
    r"\(\vec{p} \times \vec{v} = \vec{a} \times \vec{p}\)",
    r"\(\vec{p} \times \vec{v} + \vec{p} \times \vec{a} = \vec{0}\)",
    r"\(\vec{p} \times (\vec{v} + \vec{a}) = \vec{0}\)",
    r"\(\Rightarrow \vec{p} = \lambda(\vec{v} + \vec{a})\)",
    r"\(\vec{c} + \hat{i} = \lambda(7\hat{i} + 8\hat{j})\)",
    r"\(\vec{a} \cdot \vec{c} + \vec{a} \cdot \hat{i} = \lambda\,\vec{a}\,(7\hat{i} + 8\hat{j})\)",
    r"\(-29 + 2 = \lambda(14 + 40)\)",
    r"\(\lambda = -\dfrac{1}{2}\)",
    r"\(\vec{c} \cdot (-2\hat{i} + \hat{j} + \hat{k}) + \hat{i} \cdot (-2\hat{i} + \hat{j} + \hat{k}) = \lambda(7\hat{i} + 8\hat{j}) \cdot (-2\hat{i} + \hat{j} + \hat{k})\)",
    r"\(= -\dfrac{1}{2}(-14 + 8) + 2 = 5\)"))

q(67, "Vector Algebra",
  p(r"Consider three vectors \(\vec{a}, \vec{b}, \vec{c}\). Let \(|\vec{a}| = 2, |\vec{b}| = 3\) and \(\vec{a} = \vec{b} \times \vec{c}\). If \(\alpha \in \left[0, \dfrac{\pi}{3}\right]\) is the angle between the vectors \(\vec{b}\) and \(\vec{c}\), then the minimum value of \(27|\vec{c} - \vec{a}|^2\) is equal to :"),
  opts("110", "105", "124", "121"),
  ["C"],
  p(r"\(|\vec{c} - \vec{a}|^2 = |\vec{c}|^2 + |\vec{a}|^2 - 2\vec{a} \cdot \vec{c}\)",
    r"\(= |\vec{c}|^2 + 4 - 0\)",
    r"\(\because \vec{a} = \vec{b} \times \vec{c}\)",
    r"\(|\vec{a}| = |\vec{b} \times \vec{c}|\)",
    r"\(2 = 3\,|\vec{c}|\sin\alpha\)",
    r"\(|\vec{c}| = \dfrac{2}{3}\operatorname{cosec}\alpha\), \(\alpha \in \left[0, \dfrac{\pi}{3}\right]\)",
    r"\(|\vec{c}|_{\min} = \dfrac{2}{3} \times \dfrac{2}{\sqrt{3}}\), \(\operatorname{cosec}\alpha \in \left[\dfrac{2}{\sqrt{3}}, \infty\right)\)",
    r"\(\Rightarrow 27\,|\vec{c} - \vec{a}|^2_{\min} = 27\left(\dfrac{16}{27} + 4\right) = 124\)"))

at(24)

q(68, "Straight Lines",
  p(r"Let \(A(-1, 1)\) and \(B(2, 3)\) be two points and P be a variable point above the line AB such that the area of \(\triangle PAB\) is 10. If the locus of P is \(ax + by = 15\), then \(5a + 2b\) is :"),
  opts(r"\(-\dfrac{12}{5}\)", r"\(-\dfrac{6}{5}\)", "4", "6"),
  ["A"],
  p(img(68, 24, (205, 260, 465, 470), "Coordinate axes with the line AB through A(-1, 1) and B(2, 3), and a point P(h, k) above the line joined to A and B by dashed lines"),
    r"\(\dfrac{1}{2}\begin{vmatrix} h & k & 1 \\ -1 & 1 & 1 \\ 2 & 3 & 1 \end{vmatrix} = 10\)",
    r"\(-2x + 3y = 25\)",
    r"\(-\dfrac{6}{5}x + \dfrac{9}{5}y = 15\)",
    r"\(a = -\dfrac{6}{5},\ b = \dfrac{9}{5}\)",
    r"\(5a = -6,\ 2b = \dfrac{18}{5}\)"))

q(69, "Three Dimensional Geometry",
  p(r"Let \((\alpha, \beta, \gamma)\) be the image of the point \((8, 5, 7)\) in the line \(\dfrac{x - 1}{2} = \dfrac{y + 1}{3} = \dfrac{z - 2}{5}\). Then \(\alpha + \beta + \gamma\) is equal to"),
  opts("16", "18", "14", "20"),
  ["C"],
  p(img(69, 24, (190, 925, 535, 1160), "A line with direction 2i + 3j + 5k; the point A(8, 5, 7) above it, its foot of perpendicular M(2 lambda + 1, 3 lambda - 1, 5 lambda + 2) on the line, and the image A' below, with AM and MA' marked equal"),
    r"\(\overrightarrow{AM} \cdot (2\hat{i} + 3\hat{j} + 5\hat{k}) = 0\)",
    r"\((2\lambda - 7)(2) + (3\lambda - 6)(3) + (5\lambda - 5)(5) = 0\)",
    r"\(38\lambda = 57\)",
    r"\(\lambda = \dfrac{3}{2}\)",
    r"\(M\left(4, \dfrac{7}{2}, \dfrac{19}{2}\right)\)",
    r"\(A'(0, 2, 12)\)"))

at(25)

q(70, "Binomial Theorem",
  p(r"If the constant term in the expansion of \(\left(\dfrac{\sqrt[5]{3}}{x} + \dfrac{2x}{\sqrt[3]{5}}\right)^{12}\), \(x \ne 0\), is \(\alpha \times 2^8 \times \sqrt[5]{3}\), then \(25\alpha\) is equal to :"),
  opts("639", "724", "693", "742"),
  ["C"],
  p(r"\(T_{r+1} = {}^{12}C_r \left(\dfrac{3^{1/5}}{x}\right)^{12-r} \left(\dfrac{2x}{5^{1/3}}\right)^r\)",
    r"\(T_{r+1} = \dfrac{{}^{12}C_r\,(3)^{\frac{12-r}{5}}\,(2)^r\,(x)^{2r-12}}{(5)^{r/3}}\)",
    r"\(r = 6\)",
    r"\(T_7 = \dfrac{{}^{12}C_6\,(3)^{6/5}\,(2)^6}{5^2} = \left(\dfrac{9 \times 11 \times 7}{25}\right) 2^8 \cdot 3^{1/5}\)",
    r"\(25\alpha = 693\)"))

q(71, "Relations and Functions",
  p(r"Let \(f, g : \mathbf{R} \to \mathbf{R}\) be defined as : \(f(x) = |x - 1|\) and \(g(x) = \begin{cases} e^x, & x \ge 0 \\ x + 1, & x \le 0 \end{cases}\). Then the function \(f(g(x))\) is"),
  opts("neither one-one nor onto.", "one-one but not onto.", "both one-one and onto.", "onto but not one-one."),
  ["A"],
  p(r"\(f(g(x)) = |g(x) - 1|\)",
    r"\(f\circ g = \begin{cases} |e^x - 1|, & x \ge 0 \\ |x + 1 - 1|, & x \le 0 \end{cases}\)",
    r"\(f\circ g = \begin{cases} e^x - 1, & x \ge 0 \\ -x, & x \le 0 \end{cases}\)",
    img(71, 25, (185, 850, 345, 960), "Graph of f(g(x)): a straight line of negative slope through the origin for x less than 0 and the rising exponential curve e to the x minus 1 for x greater than 0, both starting at the origin")))

q(72, "Conic Sections",
  p(r"Let the circle \(C_1 : x^2 + y^2 - 2(x + y) + 1 = 0\) and \(C_2\) be a circle having centre at \((-1, 0)\) and radius 2. If the line of the common chord of \(C_1\) and \(C_2\) intersects the y-axis at the point P, then the square of the distance of P from the centre of \(C_1\) is :"),
  opts("2", "1", "6", "4"),
  ["A"],
  p(r"\(S_1 : x^2 + y^2 - 2x - 2y + 1 = 0\)",
    r"\(S_2 : x^2 + y^2 + 2x - 3 = 0\)",
    r"Common chord \(= S_1 - S_2 = 0\)",
    r"\(-4x - 2y + 4 = 0\)",
    r"\(2x + y = 2 \Rightarrow P(0, 2)\)",
    r"\(d^2_{(c.p)} = (1 - 0)^2 + (2 - 1)^2 = 2\)"))

q(73, "Permutations and Combinations",
  p(r"Let the set \(S = \{2, 4, 8, 16, \ldots\ldots, 512\}\) be partitioned into 3 sets A, B, C with equal number of elements such that \(A \cup B \cup C = S\) and \(A \cap B = B \cap C = A \cap C = \phi\). The maximum number of such possible partitions of S is equal to :"),
  opts("1680", "1520", "1710", "1640"),
  ["A"],
  p(img(73, 26, (195, 115, 355, 230), "Three sets A, B and C drawn as circles inside a rectangle, each containing three dots"),
    r"\(\dfrac{9!}{(3!\,3!\,3!)\,3!} \times 3!\)"))

at(26)

q(74, "Determinants",
  p(r"The values of m, n, for which the system of equations",
    r"\(x + y + z = 4\),",
    r"\(2x + 5y + 5z = 17\),",
    r"\(x + 2y + mz = n\) has infinitely many solutions, satisfy the equation :"),
  opts(r"\(m^2 + n^2 - m - n = 46\)", r"\(m^2 + n^2 + m + n = 64\)", r"\(m^2 + n^2 + mn = 68\)", r"\(m^2 + n^2 - mn = 39\)"),
  ["D"],
  p(r"\(D = \begin{vmatrix} 1 & 1 & 1 \\ 2 & 5 & 5 \\ 1 & 2 & m \end{vmatrix} = 0 \Rightarrow m = 2\)",
    r"\(D_3 = \begin{vmatrix} 1 & 1 & 4 \\ 2 & 5 & 17 \\ 1 & 2 & n \end{vmatrix} = 0 \Rightarrow n = 7\)"))

q(75, "Probability",
  p(r"The coefficients a, b, c in the quadratic equation \(ax^2 + bx + c = 0\) are from the set \(\{1, 2, 3, 4, 5, 6\}\). If the probability of this equation having one real root bigger than the other is p, then 216p equals :"),
  opts("57", "38", "19", "76"),
  ["B"],
  p(r"\(D \gt 0\)",
    r"\(b^2 \gt 4ac\)",
    r"\(b = 3 : (a, c) = (1, 1)(1, 2)(2, 1)\)",
    r"\(b = 4 : (a, c) = (1, 1)(1, 2)(2, 1)(1, 3)(3, 1)\)",
    r"\(b = 5 : (a, c) = (1, 1)(1, 2)(2, 1)(1, 3)(3, 1)(1, 4)(4, 1)(1, 5)(5, 1)(1, 6)(6, 1)(2, 3)(3, 2)(2, 2)\)",
    r"\(b = 6 : (a, c) = (1, 1)(1, 2)(2, 1)(1, 3)(3, 1)(1, 4)(4, 1)(1, 5)(5, 1)(1, 6)(6, 1)(2, 3)(3, 2)(2, 4)(4, 2)(2, 2)\)",
    r"fav. cases \(= 38\)",
    r"Prob. : \(\dfrac{38}{6 \times 6 \times 6}\)"))

q(76, "Conic Sections",
  p(r"Let ABCD and AEFG be squares of side 4 and 2 units, respectively. The point E is on the line segment AB and the point F is on the diagonal AC. Then the radius r of the circle passing through the point F and touching the line segments BC and CD satisfies :"),
  opts(r"\(r = 1\)", r"\(r^2 - 8r + 8 = 0\)", r"\(2r^2 - 4r + 1 = 0\)", r"\(2r^2 - 8r + 7 = 0\)"),
  ["B"],
  p(img(76, 26, (210, 1155, 500, 1415), "Square ABCD with A(0, 0), B(4, 0), C(4, 4), D(0, 4); the diagonal AC passes through F(2, 2), and E(2, 0) on AB is joined vertically to F"),
    img(76, 27, (190, 105, 500, 298), "A circle of radius r touching the lines y = 4 and x = 4, with centre O(4 - r, 4 - r) and the point F(2, 2) on the circle"),
    r"\(OF^2 = r^2\)",
    r"\((2 - r)^2 + (2 - r)^2 = r^2\)",
    r"\(r^2 - 8r + 8 = 0\)"))

at(27)

q(77, "Integrals",
  p(r"Let \(\beta(m, n) = \displaystyle\int_0^1 x^{m-1}(1 - x)^{n-1}dx,\ m, n \gt 0\). If \(\displaystyle\int_0^1 (1 - x^{10})^{20}dx = a \times \beta(b, c)\), then \(100\,(a + b + c)\) equals \(\_\_\_\_\_\_\)."),
  opts("1021", "1120", "2012", "2120"),
  ["D"],
  p(r"\(I = \displaystyle\int_0^1 1 \cdot (1 - x^{10})^{20}dx\)",
    r"\(x^{10} = t\)",
    r"\(x = t^{1/10}\)",
    r"\(dx = \dfrac{1}{10}(t)^{-9/10}dt\)",
    r"\(I = \displaystyle\int_0^1 (1 - t)^{20}\,\dfrac{1}{10}(t)^{-9/10}dt\)",
    r"\(I = \dfrac{1}{10}\displaystyle\int_0^1 t^{-9/10}(1 - t)^{20}dt\)",
    r"\(a = \dfrac{1}{10}\), \(b = \dfrac{1}{10}\), \(c = 21\)"))

q(78, "Determinants",
  p(r"Let \(\alpha\beta \ne 0\) and \(A = \begin{bmatrix} \beta & \alpha & 3 \\ \alpha & \alpha & \beta \\ -\beta & \alpha & 2\alpha \end{bmatrix}\).",
    r"If \(B = \begin{bmatrix} 3\alpha & -9 & 3\alpha \\ -\alpha & 7 & -2\alpha \\ -2\alpha & 5 & -2\beta \end{bmatrix}\) is the matrix of co-factors of the elements of A, then \(\det(AB)\) is equal to :"),
  opts("343", "125", "64", "216"),
  ["D"],
  p(r"Equating co-factor of \(A_{21}\)",
    r"\((2\alpha^2 - 3\alpha) = \alpha\)",
    r"\(\alpha = 0, 2\) (accept)",
    r"Now, \(2\alpha^2 - \alpha\beta = 3\alpha\)",
    r"\(\alpha = 2\), \(\beta = 1\)",
    r"\(|AB| = |A\,\operatorname{cof}(A)| = |A|^3\)",
    r"\(A = \begin{vmatrix} 1 & 2 & 3 \\ 2 & 2 & 1 \\ -1 & 2 & 4 \end{vmatrix} = 6 - 2(9) + 3(6) = 6\)"))

at(28)

q(79, "Continuity and Differentiability",
  p(r"If \(y(\theta) = \dfrac{2\cos\theta + \cos 2\theta}{\cos 3\theta + 4\cos 2\theta + 5\cos\theta + 2}\), then at \(\theta = \dfrac{\pi}{2}\), \(y'' + y' + y\) is equal to :"),
  opts(r"\(\dfrac{3}{2}\)", "1", r"\(\dfrac{1}{2}\)", "2"),
  ["D"],
  p(r"\(y = \dfrac{2\cos\theta + 2\cos^2\theta - 1}{4\cos^3\theta - 3\cos\theta + 8\cos^2\theta - 4 + 5\cos\theta + 2}\)",
    r"\(y = \dfrac{(2\cos^2\theta + 2\cos\theta - 1)}{(2\cos^2\theta + 2\cos\theta - 1)(2\cos\theta + 2)}\)",
    r"\(y = \dfrac{1}{2}\left(\dfrac{1}{1 + \cos\theta}\right)\)",
    r"\(\Rightarrow \theta = \dfrac{\pi}{2}\), \(y = \dfrac{1}{2}\)",
    r"\(y' = \dfrac{1}{2}\left(\dfrac{-1}{(1 + \cos\theta)^2} \times (-\sin\theta)\right)\)",
    r"\(\Rightarrow \theta = \dfrac{\pi}{2}\), \(y' = \dfrac{1}{2}\)",
    r"\(y'' = \dfrac{1}{2}\left[\dfrac{\cos\theta(1 + \cos\theta)^2 - \sin\theta(2)(1 + \cos\theta)(-\sin\theta)}{(1 + \cos\theta)^4}\right]\)",
    r"\(\Rightarrow \theta = \dfrac{\pi}{2}\), \(y'' = 1\)"))

q(80, "Sequences and Series",
  p(r"For \(x \ge 0\), the least value of K, for which \(4^{1+x} + 4^{1-x}\), \(\dfrac{K}{2}\), \(16^x + 16^{-x}\) are three consecutive terms of an A.P. is equal to :"),
  opts("10", "4", "8", "16"),
  ["A"],
  p(r"\(k = 4\left(4^x + \dfrac{1}{4^x}\right) + \left(4^{2x} + \dfrac{1}{4^{2x}}\right)\)",
    r"Each bracket \(\ge 2\)",
    r"\(k \ge 10\)"))

q(81, "Probability",
  p(r"Let the mean and the standard deviation of the probability distribution",
    r"""<table><tr><td>X</td><td>\(\alpha\)</td><td>1</td><td>0</td><td>\(-3\)</td></tr><tr><td>P(X)</td><td>\(\dfrac{1}{3}\)</td><td>K</td><td>\(\dfrac{1}{6}\)</td><td>\(\dfrac{1}{4}\)</td></tr></table>""",
    r"be \(\mu\) and \(\sigma\), respectively. If \(\sigma - \mu = 2\), then \(\sigma + \mu\) is equal to \(\_\_\_\_\_\)."),
  [],
  {"value": 5, "tolerance": 0},
  p(r"\(\dfrac{1}{3} + k + \dfrac{1}{6} + \dfrac{1}{4} = 1 \Rightarrow k = \dfrac{1}{4}\)",
    r"\(\mu = \dfrac{\alpha}{3} + \dfrac{1}{4} - \dfrac{3}{4} \Rightarrow \mu = \dfrac{\alpha}{3} - \dfrac{1}{2}\)",
    r"\(\sigma = \sqrt{\left(\alpha^2\,\dfrac{1}{3} + \dfrac{1}{4} + 9\,\dfrac{1}{4}\right) - \left(\dfrac{\alpha}{3} - \dfrac{1}{2}\right)^2}\)",
    r"\(\sigma = \sqrt{\dfrac{2\alpha^2}{9} + \dfrac{\alpha}{3} + \dfrac{9}{4}}\)",
    r"\(\sigma = \mu + 2\)",
    r"\(\sigma^2 = (\mu + 2)^2 \Rightarrow \dfrac{2\alpha^2}{9} + \dfrac{\alpha}{3} + \dfrac{9}{4} = \dfrac{\alpha^2}{9} + \dfrac{9}{4} + \alpha\)",
    r"\(\dfrac{\alpha^2}{9} - \dfrac{2\alpha}{3} = 0\)",
    r"\(\alpha = 0\), (reject) or \(\alpha = 6\)  (\(\therefore x = 0\) is already given)",
    r"\(\Rightarrow \sigma + \mu = 2\mu + 2 = 5\)"))

at(29)

q(82, "Differential Equations",
  p(r"Let \(y = y(x)\) be the solution of the differential equation \(\dfrac{dy}{dx} + \dfrac{2x}{(1 + x^2)^2}\,y = x e^{\frac{1}{(1 + x^2)}}\); \(y(0) = 0\). Then the area enclosed by the curve \(f(x) = y(x)\,e^{\frac{-1}{(1 + x^2)}}\) and the line \(y - x = 4\) is \(\_\_\_\_\_\_\_\)."),
  [],
  {"value": 18, "tolerance": 0},
  p(r"\(\mathrm{IF} = e^{\int \frac{2x}{(1 + x^2)^2}dx} = e^{\frac{-1}{1 + x^2}}\)",
    r"\(y \cdot e^{\frac{-1}{1 + x^2}} = \displaystyle\int x \cdot e^{\frac{1}{1 + x^2}} \cdot e^{\frac{-1}{1 + x^2}}dx\)",
    r"\(y \cdot e^{\frac{-1}{1 + x^2}} = \dfrac{x^2}{2} + c\)",
    r"\((0, 0) \Rightarrow\) \(C = 0\)",
    r"\(y(x) = \dfrac{x^2}{2}\,e^{\frac{1}{1 + x^2}}\)",
    r"\(f(x) = \dfrac{x^2}{2}\)",
    img(82, 29, (185, 1110, 440, 1315), "Parabola y = x squared over 2 and a straight line (labelled y = x/4 in the source) meeting at (-2, 2) and (4, 8); the region between the line and the parabola is shaded"),
    r"\(A = \displaystyle\int_{-2}^{4} \left((x + 4) - \dfrac{x^2}{2}\right)dx = 18\)"),
  key="Verified on review (printed key: 18)",
  note="Restored the exponent in f(x) from +1/(1+x²) to -1/(1+x²): as printed f would be (x²/2)e^(2/(1+x²)), while the solution uses f = y·e^(-1/(1+x²)) = x²/2, which meets y = x + 4 at x = -2 and 4 and encloses area 18. The solution figure labels the line 'y = x/4' where y = x + 4 is meant.")

at(30)

q(83, "Trigonometric Functions",
  p(r"The number of solutions of \(\sin^2 x + (2 + 2x - x^2)\sin x - 3(x - 1)^2 = 0\), where \(-\pi \le x \le \pi\), is"),
  [],
  {"value": 2, "tolerance": 0},
  p(r"\(\sin^2 x - (x^2 - 2x - 2)\sin x - 3(x - 1)^2 = 0\)",
    r"\(\sin^2 x - (x - 1)^2\sin x - 3(x - 1)^2 = 0\)",
    r"roots : \(-3\), \((x - 1)^2\)",
    r"\(\sin x = -3\) (reject) or \((x - 1)^2\)",
    r"\(\sin x = (x - 1)^2\)",
    img(83, 30, (185, 355, 580, 590), "Graphs of y = sin x and the parabola y = (x - 1) squared with vertex at (1, 0); the two curves intersect at two points, circled")))

q(84, "Three Dimensional Geometry",
  p(r"Let the point \((-1, \alpha, \beta)\) lie on the line of the shortest distance between the lines \(\dfrac{x + 2}{-3} = \dfrac{y - 2}{4} = \dfrac{z - 5}{2}\) and \(\dfrac{x + 2}{-1} = \dfrac{y + 6}{2} = \dfrac{z - 1}{0}\). Then \((\alpha - \beta)^2\) is equal to \(\_\_\_\_\_\)."),
  [],
  {"value": 25, "tolerance": 0},
  p(img(84, 30, (190, 770, 650, 1110), "Two skew lines: the upper one through (-2, -6, 1) with direction -i + 2j and meeting the common perpendicular at Q, the lower one through (-2, 2, 5) with direction -3i + 4j + 2k; the common perpendicular joins them and passes through (-1, alpha, beta)"),
    r"\(P(-3\lambda - 2,\ 4\lambda + 2,\ 2\lambda + 5)\)",
    r"\(Q(-\mu - 2,\ 2\mu - 6,\ 1)\)",
    r"DRS of \(PQ = (3\lambda - \mu,\ 2\mu - 4\lambda - 8,\ -2\lambda - 4)\)",
    r"DRS of \(PQ = \begin{vmatrix} \hat{i} & \hat{j} & \hat{k} \\ -1 & 2 & 0 \\ -3 & 4 & 2 \end{vmatrix} = (4\hat{i} + 2\hat{j} + 2\hat{k})\)",
    "OR",
    r"\((2, 1, 1)\)",
    r"\(\dfrac{3\lambda - \mu}{2} = \dfrac{2\mu - 4\lambda - 8}{1} = \dfrac{-2\lambda - 4}{1}\)",
    r"\(\Rightarrow \mu = \lambda + 2\) & \(7\lambda = \mu - 8\)",
    r"\(\lambda = -1\), \(\mu = 1\)",
    r"\(Q : (-3, -4, 1)\)",
    r"\(L_{PQ} = \dfrac{x + 3}{2} = \dfrac{y + 4}{1} = \dfrac{z - 1}{1}\)",
    r"\((-1, \alpha, \beta) \Rightarrow 1 = \dfrac{\alpha + 4}{1} = \dfrac{\beta - 1}{1}\)",
    r"\(\Rightarrow \alpha = -3,\ \beta = 2\)",
    r"\((\alpha - \beta)^2 = 25\)"))

at(31)

q(85, "Sequences and Series",
  p(r"If \(1 + \dfrac{\sqrt{3} - \sqrt{2}}{2\sqrt{3}} + \dfrac{5 - 2\sqrt{6}}{18} + \dfrac{9\sqrt{3} - 11\sqrt{2}}{36\sqrt{3}} + \dfrac{49 - 20\sqrt{6}}{180} + \ldots\) upto \(\infty = 2\left(\sqrt{\dfrac{b}{a}} + 1\right)\log_e\left(\dfrac{a}{b}\right)\), where a and b are integers with \(\gcd(a, b) = 1\), then \(11a + 18b\) is equal to \(\_\_\_\_\_\_\_\)."),
  [],
  {"value": 76, "tolerance": 0},
  p(r"\(S = 1 + \dfrac{x}{2\sqrt{3}} + \dfrac{x^2}{18} + \dfrac{x^3}{36\sqrt{3}} + \dfrac{x^4}{180} + \ldots\infty\)",
    r"Put \(\dfrac{x}{\sqrt{3}} = t\), where \(x = \sqrt{3} - \sqrt{2}\)",
    r"\(S = 1 + \dfrac{t}{2} + \dfrac{t^2}{6} + \dfrac{t^3}{12} + \dfrac{t^4}{20} + \ldots\)",
    r"\(S = 1 + t\left(1 - \dfrac{1}{2}\right) + t^2\left(\dfrac{1}{2} - \dfrac{1}{3}\right) + t^3\left(\dfrac{1}{3} - \dfrac{1}{4}\right) + t^4\left(\dfrac{1}{4} - \dfrac{1}{5}\right) + \ldots\)",
    r"\(S = \left(1 + t + \dfrac{t^2}{2} + \dfrac{t^3}{3} + \dfrac{t^4}{4} + \ldots\right) - \left(\dfrac{t}{2} + \dfrac{t^2}{3} + \dfrac{t^3}{4} + \dfrac{t^4}{5} + \ldots\right)\)",
    r"\(S = \left(t + \dfrac{t^2}{2} + \ldots\right) - \dfrac{1}{t}\left(t + \dfrac{t^2}{2} + \dfrac{t^3}{3} + \ldots\right) + 2\)",
    r"\(S = 2 + \left(1 - \dfrac{1}{t}\right)(-\log(1 - t)) = \left(\dfrac{1}{t} - 1\right)\log(1 - t) + 2\)",
    r"\(S = 2 + \left(\dfrac{\sqrt{3}}{\sqrt{3} - \sqrt{2}} - 1\right)\log\left(1 - \dfrac{\sqrt{3} - \sqrt{2}}{\sqrt{3}}\right)\)",
    r"\(S = 2 + \left(\dfrac{\sqrt{2}}{\sqrt{3} - \sqrt{2}}\right)\log\dfrac{\sqrt{2}}{\sqrt{3}}\)",
    r"\(S = 2 + \dfrac{(\sqrt{6} + 2)}{2}\log\dfrac{2}{3} = 2 + \left(\sqrt{\dfrac{3}{2}} + 1\right)\log\dfrac{2}{3}\)",
    r"\(a = 2,\ b = 3\)",
    r"\(11a + 18b = 11 \times 2 + 18 \times 3 = 76\)"))

q(86, "Limits and Derivatives",
  p(r"Let \(a \gt 0\) be a root of the equation \(2x^2 + x - 2 = 0\). If \(\displaystyle\lim_{x \to \frac{1}{a}} \dfrac{16\left(1 - \cos(2 + x - 2x^2)\right)}{(1 - ax)^2} = \alpha + \beta\sqrt{17}\), where \(\alpha, \beta \in Z\) then \(\alpha + \beta\) is equal to \(\_\_\_\_\_\_\)."),
  [],
  {"value": 170, "tolerance": 0},
  p(r"\(2x^2 + x - 2 = 0\) has roots \(a, b\)",
    r"\(2x^2 - x - 2 = 0\) has roots \(\dfrac{1}{a}, \dfrac{1}{b}\)",
    r"\(2x^2 - x - 2 = 2\left(x - \dfrac{1}{a}\right)\left(x - \dfrac{1}{b}\right)\)",
    r"\(= \displaystyle\lim_{x \to \frac{1}{a}} 16 \cdot \dfrac{\left(1 - \cos 2\left(x - \frac{1}{a}\right)\left(x - \frac{1}{b}\right)\right)}{4\left(x - \frac{1}{b}\right)^2} \times \dfrac{4\left(x - \frac{1}{b}\right)^2}{a^2\left(x - \frac{1}{a}\right)^2}\)",
    r"\(= 16 \times \dfrac{2}{a^2}\left(\dfrac{1}{a} - \dfrac{1}{b}\right)^2\)",
    r"\(= \dfrac{32}{a^2}\left(\dfrac{17}{4}\right) = \dfrac{17 \cdot 8}{a^2} = \dfrac{17 \times 8 \times 16}{\left(-1 + \sqrt{17}\right)^2}\)",
    r"\(= \dfrac{136 \cdot 16}{18 - 2\sqrt{17}} \times \dfrac{18 + 2\sqrt{17}}{18 + 2\sqrt{17}}\)",
    r"\(= \dfrac{136}{256}\left(18 + 2\sqrt{17}\right)16\)",
    r"\(= 153 + 17\sqrt{17}\)",
    r"\(= \alpha + \beta\sqrt{17}\)",
    r"\(\alpha + \beta = 153 + 17 = 170\)"),
  key="Verified on review (printed key: 170)",
  note="Restored the denominator from (1 - ax²) to (1 - ax)², which the solution uses; as printed the denominator does not vanish at x = 1/a and the limit would be 0. With (1 - ax)² the limit is 136/a² = 153 + 17√17, so α + β = 170.")

at(32)

q(87, "Integrals",
  p(r"If \(f(t) = \displaystyle\int_0^{\pi} \dfrac{2x\,dx}{1 - \cos^2 t\,\sin^2 x}\), \(0 \lt t \lt \pi\), then the value of \(\displaystyle\int_0^{\frac{\pi}{2}} \dfrac{\pi^2\,dt}{f(t)}\) equals \(\_\_\_\_\_\_\_\)."),
  [],
  {"value": 1, "tolerance": 0},
  p(r"\(f(t) = \displaystyle\int_0^{\pi} \dfrac{2x}{1 - \cos^2 t\,\sin^2 x}dx\) .......(1)",
    r"\(= 2\displaystyle\int_0^{\pi} \dfrac{(\pi - x)dx}{1 - \cos^2 t\,\sin^2 x}\) .......(2)",
    r"\(2f(t) = 2\displaystyle\int_0^{\pi} \dfrac{\pi}{1 - \cos^2 t\,\sin^2 x}dx\)",
    r"\(f(t) = \displaystyle\int_0^{\pi} \dfrac{\pi}{1 - \cos^2 t\,\sin^2 x}dx\)",
    r"divide numerator & denominator by \(\cos^2 x\)",
    r"\(f(t) = \pi\displaystyle\int_0^{\pi} \dfrac{\sec^2 x\,dx}{\sec^2 x - \cos^2 t\tan^2 x}\)",
    r"\(f(t) = 2\pi\displaystyle\int_0^{\pi/2} \dfrac{\sec^2 x\,dx}{\sec^2 x - \cos^2 t\tan^2 x}\)",
    r"\(\tan x = z\), \(\sec^2 x\,dx = dz\)",
    r"\(f(t) = 2\pi\displaystyle\int_0^{\infty} \dfrac{dz}{1 + \sin^2 t \cdot z^2} = \dfrac{\pi^2}{\sin t}\)",
    r"Then \(\displaystyle\int_0^{\pi/2} \dfrac{\pi^2}{f(t)}dt = \int_0^{\pi/2} \sin t\,dt = 1\)"))

at(33)

q(88, "Conic Sections",
  p(r"Let the maximum and minimum values of \(\left(\sqrt{8x - x^2 - 12} - 4\right)^2 + (x - 7)^2\), \(x \in \mathbf{R}\) be M and m respectively. Then \(M^2 - m^2\) is equal to \(\_\_\_\_\_\)."),
  [],
  {"value": 1600, "tolerance": 0},
  p(r"\((x - 7)^2 + (y - 4)^2\)",
    r"\(y = \sqrt{8x - x^2 - 12}\)",
    r"\(y^2 = -(x - 4)^2 + 16 - 12\)",
    r"\((x - 4)^2 + y^2 = 4\)",
    img(88, 33, (200, 725, 530, 880), "Upper semicircle with centre C(4, 0) and radius 2 meeting the x-axis at B(2, 0) and (6, 0); the point P(7, 4) outside it, with the segment from P to C cutting the arc at A"),
    r"\(m = 9\)",
    r"\(M = 41\)",
    r"\(M^2 - m^2 = 41^2 - 9^2 = 1600\)"))

q(89, "Conic Sections",
  p(r"Let a line perpendicular to the line \(2x - y = 10\) touch the parabola \(y^2 = 4(x - 9)\) at the point P. The distance of the point P from the centre of the circle \(x^2 + y^2 - 14x - 8y + 56 = 0\) is \(\_\_\_\_\_\_\)."),
  [],
  {"value": 10, "tolerance": 0},
  p(r"\(y^2 = 4(x - 9)\)",
    r"slope of tangent \(= \dfrac{-1}{2}\)",
    r"Point of contact \(P\left(9 + \dfrac{1}{\left(-\frac{1}{2}\right)^2},\ \dfrac{2 \times 1}{\frac{-1}{2}}\right)\)",
    r"\(P(13, -4)\)",
    r"centre of circle \(C(7, 4)\)",
    r"distance \(CP = \sqrt{(13 - 7)^2 + (-4 - 4)^2}\)",
    r"\(= 10\)"))

at(34)

q(90, "Complex Numbers and Quadratic Equations",
  p(r"The number of real solutions of the equation \(x\,|x + 5| + 2|x + 7| - 2 = 0\) is \(\_\_\_\_\_\)."),
  [],
  {"value": 3, "tolerance": 0},
  p(r"Case I : \(x \ge -5\)",
    r"\(x^2 + 5x + 2x + 12 = 0\)",
    r"\(x^2 + 7x + 12 = 0\)",
    r"\(x = -3, -4\)",
    r"Case II : \(-7 \lt x \lt -5\)",
    r"\(-x^2 - 5x + 2x + 14 - 2 = 0\)",
    r"\(-x^2 - 3x + 12 = 0\)",
    r"\(x = \dfrac{-3 \pm \sqrt{9 + 48}}{2} = \dfrac{-3 \pm \sqrt{57}}{2}\)",
    r"\(x = \dfrac{-3 - \sqrt{57}}{2},\ \dfrac{-3 + \sqrt{57}}{2}\) (rejected)",
    r"Case III : \(x \le -7\)",
    r"\(-x^2 - 5x - 2x - 14 - 2 = 0\)",
    r"\(x^2 + 7x + 16 = 0\)",
    r"\(D = 49 - 64 \lt 0\)",
    "No solutions",
    "No. of solutions = 3"))

paper.save()
