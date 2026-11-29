"""9 Apr 2024 Shift 2, Maths (Q61-Q90), from Career Point's whole-paper questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2024-04-09-s2-mat")
q, img, at = paper.q, paper.img, paper.at

at(24)

q(61, "Limits and Derivatives",
  p(r"\(\displaystyle\lim_{x \to 0} \dfrac{e - (1 + 2x)^{\frac{1}{2x}}}{x}\) is equal to :"),
  opts(r"\(e\)", r"\(\dfrac{-2}{e}\)", "0", r"\(e - e^2\)"),
  ["A"],
  p(r"\(\displaystyle\lim_{x \to 0} \dfrac{e - e^{\frac{1}{2x}\ln(1 + 2x)}}{x}\)",
    r"\(= \displaystyle\lim_{x \to 0} (-e)\,\dfrac{e^{\frac{\ln(1 + 2x)}{2x} - 1} - 1}{x}\)",
    r"\(= \displaystyle\lim_{x \to 0} (-e)\,\dfrac{\ln(1 + 2x) - 2x}{2x^2}\)",
    r"\(= (-e) \times (-1)\,\dfrac{4}{2 \times 2} = e\)"))

at(25)

q(62, "Three Dimensional Geometry",
  p(r"Consider the line L passing through the points \((1, 2, 3)\) and \((2, 3, 5)\). The distance of the point \(\left(\dfrac{11}{3}, \dfrac{11}{3}, \dfrac{19}{3}\right)\) from the line L along the line \(\dfrac{3x - 11}{2} = \dfrac{3y - 11}{1} = \dfrac{3z - 19}{2}\) is equal to :"),
  opts("3", "5", "4", "6"),
  ["A"],
  p(r"\(\dfrac{x - 1}{2 - 1} = \dfrac{y - 2}{3 - 2} = \dfrac{z - 3}{5 - 3}\)",
    r"\(\Rightarrow \dfrac{x - 1}{1} = \dfrac{y - 2}{1} = \dfrac{z - 3}{2} = \lambda\)",
    img(62, 25, (190, 383, 570, 630), "Two lines crossing at the point B. The line L passes through B; the second line passes through A(11/3, 11/3, 19/3) and B and has direction ratios 2/3, 1/3, 2/3, that is <2, 1, 2>"),
    r"\(B(1 + \lambda, 2 + \lambda, 3 + 2\lambda)\)",
    r"D.R. of \(AB = \left\langle \dfrac{3\lambda - 8}{3}, \dfrac{3\lambda - 5}{3}, \dfrac{6\lambda - 10}{3} \right\rangle \equiv \left\langle \dfrac{5}{3}, \dfrac{8}{3}, \dfrac{13}{3} \right\rangle\)",
    r"\(\dfrac{3\lambda - 8}{3\lambda - 5} = \dfrac{2}{1} \Rightarrow 3\lambda - 8 = 6\lambda - 10\)",
    r"\(3\lambda = 2\)",
    r"\(\lambda = \dfrac{2}{3}\)",
    r"\(AB = \dfrac{\sqrt{36 + 9 + 36}}{3} = \dfrac{9}{3} = 3\)"),
  note="The solution's D.R. line is garbled in print (the D.R. of AB is compared with the direction <2, 1, 2>); typed as printed.")

q(63, "Differential Equations",
  p(r"Let \(\displaystyle\int_0^x \sqrt{1 - (y'(t))^2}\,dt = \int_0^x y(t)\,dt,\ 0 \le x \le 3,\ y \ge 0,\ y(0) = 0\). Then at \(x = 2\), \(y'' + y + 1\) is equal to :"),
  opts("1", "2", r"\(\sqrt{2}\)", r"\(1/2\)"),
  ["A"],
  p(r"\(\sqrt{1 - (y'(x))^2} = y(x)\)",
    r"\(1 - \left(\dfrac{dy}{dx}\right)^2 = y^2\)",
    r"\(\left(\dfrac{dy}{dx}\right)^2 = 1 - y^2\)",
    r"\(\dfrac{dy}{\sqrt{1 - y^2}} = dx\) or \(\dfrac{dy}{\sqrt{1 - y^2}} = -dx\)",
    r"\(\Rightarrow \sin^{-1} y = x + c,\ \sin^{-1} y = -x + c\)",
    r"\(x = 0,\ y = 0 \Rightarrow c = 0\)",
    r"\(\sin^{-1} y = x\), as \(y \ge 0\)",
    r"\(\sin x = y\)",
    r"\(\Rightarrow \dfrac{dy}{dx} = \cos x\)",
    r"\(\dfrac{d^2y}{dx^2} = -\sin x\)",
    r"\(\Rightarrow -\sin x + \sin x + 1 = 1\)"))

at(26)

q(64, "Complex Numbers and Quadratic Equations",
  p(r"Let z be a complex number such that the real part of \(\dfrac{z - 2i}{z + 2i}\) is zero. Then, the maximum value of \(|z - (6 + 8i)|\) is equal to :"),
  opts("12", r"\(\infty\)", "10", "8"),
  ["A"],
  p(r"\(\dfrac{z - 2i}{z + 2i} + \dfrac{\bar{z} + 2i}{\bar{z} - 2i} = 0\)",
    r"\(z\bar{z} - 2i\bar{z} - 2iz + 4(-1) + z\bar{z} + 2zi + 2\bar{z}i + 4(-1) = 0\)",
    r"\(\Rightarrow 2|z|^2 = 8 \Rightarrow |z| = 2\)",
    r"\(|z - (6 + 8i)|_{\text{maximum}} = 10 + 2 = 12\)"))

q(65, "Application of Integrals",
  p(r"The area (in square units) of the region enclosed by the ellipse \(x^2 + 3y^2 = 18\) in the first quadrant below the line \(y = x\) is :"),
  opts(r"\(\sqrt{3}\pi + \dfrac{3}{4}\)", r"\(\sqrt{3}\pi\)", r"\(\sqrt{3}\pi - \dfrac{3}{4}\)", r"\(\sqrt{3}\pi + 1\)"),
  ["B"],
  p(r"\(\dfrac{x^2}{18} + \dfrac{y^2}{6} = 1\)",
    img(65, 26, (200, 740, 470, 925), "Ellipse centred at the origin with the line y = x drawn through it; the region in the first quadrant between the x-axis and the line y = x, up to the ellipse, is shaded with hatching"),
    r"\(\dfrac{x^2}{18} + \dfrac{3x^2}{18} = 1 \Rightarrow 4x^2 = 18 \Rightarrow x^2 = \dfrac{9}{2}\)",
    r"\(\displaystyle\int_{3/\sqrt{2}}^{3\sqrt{2}} \dfrac{\sqrt{18 - x^2}}{\sqrt{3}}\,dx\)",
    r"\(= \dfrac{1}{\sqrt{3}}\left(\dfrac{x\sqrt{18 - x^2}}{2} + \dfrac{18}{2}\sin^{-1}\dfrac{x}{3\sqrt{2}}\right)_{3/\sqrt{2}}^{3\sqrt{2}}\)",
    r"\(= \dfrac{1}{\sqrt{3}}\left(9 \times \dfrac{\pi}{2} - \dfrac{3}{2\sqrt{2}} \times \dfrac{3\sqrt{3}}{\sqrt{2}} - 9 \times \dfrac{\pi}{6}\right)\)",
    "Required Area",
    r"\(= \dfrac{1}{2} \times \dfrac{9}{2} + \left(\dfrac{18\pi}{6} - \dfrac{9\sqrt{3}}{4}\right)\dfrac{1}{\sqrt{3}}\)",
    r"\(= \sqrt{3}\pi\)"))

at(27)

q(66, "Conic Sections",
  p(r"Let the foci of a hyperbola H coincide with the foci of the ellipse \(E : \dfrac{(x - 1)^2}{100} + \dfrac{(y - 1)^2}{75} = 1\) and the eccentricity of the hyperbola H be the reciprocal of the eccentricity of the ellipse E. If the length of the transverse axis of H is \(\alpha\) and the length of its conjugate axis is \(\beta\), then \(3\alpha^2 + 2\beta^2\) is equal to :"),
  opts("242", "225", "237", "205"),
  ["B"],
  p(img(66, 27, (200, 300, 450, 508), "Ellipse centred at (1, 1) with a hyperbola whose two branches pass through the foci of the ellipse; the foci are marked F2 on the left and F1 on the right, on the horizontal axis through the centre"),
    r"\(e_1 = \sqrt{1 - \dfrac{75}{100}} = \dfrac{5}{10} = \dfrac{1}{2}\)",
    r"\(e_2 = 2\)",
    r"\(F_1(6, 1),\ F_2(-4, 1)\)",
    r"\(2ae_2 = 10 \Rightarrow a = \dfrac{5}{2} \Rightarrow 2a = 5\)",
    r"\(\Rightarrow \alpha = 5\)",
    r"\(4 = 1 + \dfrac{b^2}{a^2} \Rightarrow b^2 = 3a^2\)",
    r"\(b = \sqrt{3} \times \dfrac{5}{2}\)",
    r"\(\beta = 5\sqrt{3}\)",
    r"\(3\alpha^2 + 2\beta^2 = 3 \times 25 + 2 \times 25 \times 3\)",
    r"\(= 225\)"))

q(67, "Straight Lines",
  p(r"Two vertices of a triangle ABC are \(A(3, -1)\) and \(B(-2, 3)\), and its orthocentre is \(P(1, 1)\). If the coordinates of the point C are \((\alpha, \beta)\) and the centre of the circle circumscribing the triangle PAB is \((h, k)\), then the value of \((\alpha + \beta) + 2(h + k)\) equals :"),
  opts("51", "81", "5", "15"),
  ["C"],
  p(img(67, 27, (190, 1115, 470, 1360), "Triangle ABC with C(alpha, beta) at the top, A(3, -1) at bottom left and B(-2, 3) at bottom right; the altitudes from the three vertices meet at the orthocentre P(1, 1); D is the foot of the altitude from C on AB"),
    r"\(M_{AB} = \dfrac{4}{-5} \Rightarrow M_{DP} = \dfrac{5}{4}\)",
    r"Equation of PC is \(y - 1 = \dfrac{5}{4}(x - 1)\) \(\ldots\)(1)",
    r"\(M_{AP} = \dfrac{2}{-2} \Rightarrow M_{BC} = +1\)",
    r"Equation of BC is \(y - 3 = (x + 2)\) \(\ldots\)(2)",
    "On solving (1) and (2)",
    r"\(x + 4 = \dfrac{5}{4}(x - 1) \Rightarrow 4x + 16 = 5x - 5 \Rightarrow \alpha = 21\)",
    r"\(\Rightarrow \beta = y = x + 5 = 26\)",
    r"\(\alpha + \beta = 47\)",
    r"Equation of \(\perp\) bisector of AP",
    r"\(y - 0 = (x - 2)\) \(\ldots\)(3)",
    r"Equation of \(\perp\) bisector of AB",
    r"\(y - 1 = \dfrac{5}{4}\left(x - \dfrac{1}{2}\right)\) \(\ldots\)(4)",
    "On solving (3) & (4)",
    r"\((x - 3)4 = 5x - \dfrac{5}{2}\)",
    r"\(x = \dfrac{-19}{2} = h\)",
    r"\(y = \dfrac{-23}{2} = k\)",
    r"\(\Rightarrow 2(h + k) = -42\)"))

at(28)

q(68, "Statistics",
  p(r"If the variance of the frequency distribution is 160, then the value of \(c \in N\) is",
    "<table><tr><td>x</td><td>c</td><td>2c</td><td>3c</td><td>4c</td><td>5c</td><td>6c</td></tr>"
    "<tr><td>f</td><td>2</td><td>1</td><td>1</td><td>1</td><td>1</td><td>1</td></tr></table>"),
  opts("5", "8", "7", "6"),
  ["C"],
  p("<table><tr><td>x</td><td>c</td><td>2c</td><td>3c</td><td>4c</td><td>5c</td><td>6c</td></tr>"
    "<tr><td>f</td><td>2</td><td>1</td><td>1</td><td>1</td><td>1</td><td>1</td></tr></table>",
    r"\(\bar{x} = \dfrac{(2 + 2 + 3 + 4 + 5 + 6)c}{7} = \dfrac{22c}{7}\)",
    r"\(\text{Var}(x) = \dfrac{c^2(2 + 2^2 + 3^2 + 4^2 + 5^2 + 6^2)}{7} - \left(\dfrac{22c}{7}\right)^2\)",
    r"\(= \dfrac{92c^2}{7} - c^2 \times \dfrac{484}{49}\)",
    r"\(= \dfrac{(644 - 484)c^2}{49} = \dfrac{160c^2}{49}\)",
    r"\(160 = \dfrac{160 \times c^2}{49} \Rightarrow c = 7\)"))

at(29)

q(69, "Relations and Functions",
  p(r"Let the range of the function \(f(x) = \dfrac{1}{2 + \sin 3x + \cos 3x},\ x \in \mathbb{R}\) be \([a, b]\). If \(\alpha\) and \(\beta\) are respectively the A.M. and the G.M. of a and b, then \(\dfrac{\alpha}{\beta}\) is equal to :"),
  opts(r"\(\sqrt{2}\)", "2", r"\(\sqrt{\pi}\)", r"\(\pi\)"),
  ["A"],
  p(r"\(f(x) = \dfrac{1}{2 + \sin 3x + \cos 3x}\)",
    r"\(\left[\dfrac{1}{2 + \sqrt{2}}, \dfrac{1}{2 - \sqrt{2}}\right]\)",
    r"\(\dfrac{\alpha}{\beta} = \dfrac{a + b}{2\sqrt{ab}} = \dfrac{1}{2}\left(\sqrt{\dfrac{a}{b}} + \sqrt{\dfrac{b}{a}}\right)\)",
    r"\(= \dfrac{1}{2}\left(\sqrt{\dfrac{2 - \sqrt{2}}{2 + \sqrt{2}}} + \sqrt{\dfrac{2 + \sqrt{2}}{2 - \sqrt{2}}}\right)\)",
    r"\(= \dfrac{(2 - \sqrt{2}) + (2 + \sqrt{2})}{2 \times \sqrt{2}} = \sqrt{2}\)"))

q(70, "Vector Algebra",
  p("Between the following two statements :",
    r"<b>Statement-I :</b> Let \(\vec{a} = \hat{i} + 2\hat{j} - 3\hat{k}\) and \(\vec{b} = 2\hat{i} + \hat{j} - \hat{k}\). Then the vector \(\vec{r}\) satisfying \(\vec{a} \times \vec{r} = \vec{a} \times \vec{b}\) and \(\vec{a} \cdot \vec{r} = 0\) is of magnitude \(\sqrt{10}\).",
    r"<b>Statement-II :</b> In a triangle ABC, \(\cos 2A + \cos 2B + \cos 2C \ge -\dfrac{3}{2}\)."),
  opts("Both Statement-I and Statement-II are incorrect",
       "Statement-I is incorrect but Statement-II is correct",
       "Both Statement-I and Statement-II are correct",
       "Statement-I is correct but Statement-II is incorrect"),
  ["B"],
  p(r"\(\vec{a} = \hat{i} + 2\hat{j} - 3\hat{k}\)",
    r"\(\vec{b} = 2\hat{i} + \hat{j} - \hat{k}\)",
    r"\(\vec{a} \times \vec{r} = \vec{a} \times \vec{b};\ \vec{a} \cdot \vec{r} = 0\)",
    r"\(\Rightarrow \vec{a} \times (\vec{r} - \vec{b}) = \vec{0}\)",
    r"\(\Rightarrow \vec{a} = \lambda(\vec{r} - \vec{b})\)",
    r"\(\vec{a} \cdot \vec{a} = \lambda(\vec{a} \cdot \vec{r} - \vec{a} \cdot \vec{b})\)",
    r"\(14 = -7\lambda \Rightarrow \lambda = -2\)",
    r"\(\dfrac{-\vec{a}}{2} = \vec{r} - \vec{b} \Rightarrow \vec{r} = \vec{b} - \dfrac{\vec{a}}{2}\)",
    r"\(= \dfrac{2\vec{b} - \vec{a}}{2} = \dfrac{3\hat{i} + \hat{k}}{2}\)",
    "Statement (I) is incorrect",
    r"\(\cos 2A + \cos 2B + \cos 2C \ge -\dfrac{3}{2}\)",
    r"\(2A + 2B + 2C = 2\pi\)",
    r"\(\cos 2A + \cos 2B + \cos 2C\)",
    r"\(= -1 - 4\cos A \cdot \cos B \cdot \cos C\)",
    r"\(\ge -1 - 4 \times \dfrac{1}{2} \times \dfrac{1}{2} \times \dfrac{1}{2} = -\dfrac{3}{2}\)",
    "Statement (II) is correct."))

at(30)

q(71, "Integrals",
  p(r"\(\displaystyle\lim_{x \to \frac{\pi}{2}} \left( \dfrac{\displaystyle\int_{x^3}^{(\pi/2)^3} \left(\sin(2t^{1/3}) + \cos(t^{1/3})\right) dt}{\left(x - \dfrac{\pi}{2}\right)^2} \right)\) is equal to :"),
  opts(r"\(\dfrac{9\pi^2}{8}\)", r"\(\dfrac{11\pi^2}{10}\)", r"\(\dfrac{3\pi^2}{2}\)", r"\(\dfrac{5\pi^2}{9}\)"),
  ["A"],
  p(r"\(\displaystyle\lim_{x \to \frac{\pi}{2}} \dfrac{0 - \{\sin(2x) + \cos(x)\} \cdot 3x^2}{2\left(x - \frac{\pi}{2}\right)}\)",
    r"\(= \displaystyle\lim_{x \to \frac{\pi}{2}} \dfrac{-\{2\sin x \cos x + \cos x\}\,3x^2}{2\left(x - \frac{\pi}{2}\right)}\)",
    r"\(= \displaystyle\lim_{x \to \frac{\pi}{2}} \left\{ \dfrac{2\sin x \sin\left(\frac{\pi}{2} - x\right)}{2\left(x - \frac{\pi}{2}\right)} + \dfrac{\sin\left(\frac{\pi}{2} - x\right)}{2\left(\frac{\pi}{2} - x\right)} \right\} 3x^2\)",
    r"\(= \left(1(1) + \dfrac{1}{2}\right) 3\left(\dfrac{\pi}{2}\right)^2 = \dfrac{9\pi^2}{8}\)"),
  note="The printed working has sign slips in the middle lines (the sin(2x) and sin x factors); the final answer 9π²/8 is correct and typed as printed.")

q(72, "Binomial Theorem",
  p(r"The sum of the coefficient of \(x^{2/3}\) and \(x^{-2/5}\) in the binomial expansion of \(\left(x^{2/3} + \dfrac{1}{2}x^{-2/5}\right)^9\) is :"),
  opts(r"\(21/4\)", r"\(69/16\)", r"\(63/16\)", r"\(19/4\)"),
  ["A"],
  p(r"\(T_{r+1} = {}^9C_r\,(x^{2/3})^{9 - r}\left(\dfrac{x^{-2/5}}{2}\right)^r\)",
    r"\(= {}^9C_r \left(\dfrac{1}{2}\right)^r (x)^{\left(6 - \frac{2r}{3} - \frac{2r}{5}\right)}\)",
    r"for coefficient of \(x^{2/3}\), put \(6 - \dfrac{2r}{3} - \dfrac{2r}{5} = \dfrac{2}{3}\)",
    r"\(\Rightarrow r = 5\)",
    r"\(\therefore\) Coefficient of \(x^{2/3}\) is \(= {}^9C_5 \left(\dfrac{1}{2}\right)^5\)",
    r"For coefficient of \(x^{-2/5}\), put \(6 - \dfrac{2r}{3} - \dfrac{2r}{5} = -\dfrac{2}{5}\)",
    r"\(\Rightarrow r = 6\)",
    r"Coefficient of \(x^{-2/5}\) is \({}^9C_6 \left(\dfrac{1}{2}\right)^6\)",
    r"Sum \(= {}^9C_5 \left(\dfrac{1}{2}\right)^5 + {}^9C_6 \left(\dfrac{1}{2}\right)^6 = \dfrac{21}{4}\)"),
  note="The printed working writes (1/5)^5 for the first coefficient; it is (1/2)^5 (corrected).")

at(31)

q(73, "Matrices",
  p(r"Let \(B = \begin{bmatrix} 1 & 3 \\ 1 & 5 \end{bmatrix}\) and A be a \(2 \times 2\) matrix such that \(AB^{-1} = A^{-1}\). If \(BCB^{-1} = A\) and \(C^4 + \alpha C^2 + \beta I = O\), then \(2\beta - \alpha\) is equal to :"),
  opts("16", "2", "8", "10"),
  ["D"],
  p(r"\(BCB^{-1} = A\)",
    r"\(\Rightarrow (BCB^{-1})(BCB^{-1}) = A \cdot A\)",
    r"\(\Rightarrow BCI\,CB^{-1} = A^2\)",
    r"\(\Rightarrow BC^2B^{-1} = A^2\)",
    r"\(\Rightarrow B^{-1}(BC^2B^{-1})B = B^{-1}(A \cdot A)B\)",
    "From equation (1)",
    r"\(C^2 = A^{-1} \cdot A \cdot B\)",
    r"\(C^2 = B\)",
    r"Also \(AB^{-1} = A^{-1}\)",
    r"\(\Rightarrow AB^{-1} \cdot A = A^{-1}A = I\)",
    r"\(\Rightarrow A^{-1}(AB^{-1}A) = A^{-1}I\)",
    r"\(B^{-1}A = A^{-1}\)",
    r"Now characteristic equation of \(C^2\) is",
    r"\(|C^2 - \lambda I| = 0\)",
    r"\(|B - \lambda I| = 0\)",
    r"\(\Rightarrow \begin{vmatrix} 1 - \lambda & 3 \\ 1 & 5 - \lambda \end{vmatrix} = 0\)",
    r"\(\Rightarrow (1 - \lambda)(5 - \lambda) - 3 = 0 \Rightarrow (\lambda^2 - 6\lambda + 5) - 3 = 0\)",
    r"\(\Rightarrow \lambda^2 - 6\lambda + 2 = 0\)",
    r"\(\Rightarrow B^2 - 6B + 2I = 0\)",
    r"\(\Rightarrow C^4 - 6C^2 + 2I = 0\)",
    r"\(\alpha = -6\)",
    r"\(\beta = 2\)",
    r"\(\therefore 2\beta - \alpha = 4 + 6 = 10\)"))

q(74, "Continuity and Differentiability",
  p(r"If \(\log_e y = 3\sin^{-1}x\), then \((1 - x)^2 y'' - xy'\) at \(x = \dfrac{1}{2}\) is equal to :"),
  opts(r"\(9e^{\pi/6}\)", r"\(3e^{\pi/6}\)", r"\(3e^{\pi/2}\)", r"\(9e^{\pi/2}\)"),
  ["D"],
  p(r"\(\ln y = 3\sin^{-1}x\)",
    r"\(\dfrac{1}{y}\,y' = 3\left(\dfrac{1}{\sqrt{1 - x^2}}\right)\)",
    r"\(\Rightarrow y' = \dfrac{3y}{\sqrt{1 - x^2}}\) at \(x = \dfrac{1}{2}\)",
    r"\(\Rightarrow y' = \dfrac{3e^{3\left(\frac{\pi}{6}\right)}}{\frac{\sqrt{3}}{2}} = 2\sqrt{3}\,e^{\frac{\pi}{2}}\)",
    r"\(\Rightarrow y'' = 3\left(\dfrac{\sqrt{1 - x^2}\,y' - y \cdot \frac{1}{2\sqrt{1 - x^2}}(-2x)}{(1 - x^2)}\right)\)",
    r"\(\Rightarrow (1 - x^2)\,y'' = 3\left(3y + \dfrac{xy}{\sqrt{1 - x^2}}\right)\)",
    r"at \(x = \dfrac{1}{2},\ y = e^{3\sin^{-1}\left(\frac{1}{2}\right)} = e^{3\left(\frac{\pi}{6}\right)} = e^{\frac{\pi}{2}}\)",
    r"\((1 - x^2)y''\big|_{\text{at } x = \frac{1}{2}} = 3\left(3e^{\frac{\pi}{2}} + \dfrac{\frac{1}{2}\left(e^{\frac{\pi}{2}}\right)}{\frac{\sqrt{3}}{2}}\right) = 3e^{\frac{\pi}{2}}\left(3 + \dfrac{1}{\sqrt{3}}\right)\)",
    r"\((1 - x^2)y'' - xy'\big|_{\text{at } x = \frac{1}{2}}\)",
    r"\(= 3e^{\frac{\pi}{2}}\left(3 + \dfrac{1}{\sqrt{3}}\right) - \dfrac{1}{2}\left(2\sqrt{3}\,e^{\frac{\pi}{2}}\right) = 9e^{\frac{\pi}{2}}\)"),
  note="The question prints (1 − x)² y″; read as (1 − x²) y″, which is what the printed solution uses.")

at(32)

q(75, "Integrals",
  p(r"The integral \(\displaystyle\int_{1/4}^{3/4} \cos\left(2\cot^{-1}\sqrt{\dfrac{1 - x}{1 + x}}\right) dx\) is equal to:"),
  opts(r"\(-1/2\)", r"\(1/4\)", r"\(1/2\)", r"\(-1/4\)"),
  ["D"],
  p(r"\(I = \displaystyle\int_{1/4}^{3/4} \cos\left(2\cot^{-1}\sqrt{\dfrac{1 - x}{1 + x}}\right) dx\)",
    r"\(\displaystyle\int_{1/4}^{3/4} \cos\left(2\tan^{-1}\sqrt{\dfrac{1 + x}{1 - x}}\right) dx\)",
    r"\(\displaystyle\int_{1/4}^{3/4} \dfrac{1 - \tan^2\left(\tan^{-1}\sqrt{\frac{1 + x}{1 - x}}\right)}{1 + \tan^2\left(\tan^{-1}\sqrt{\frac{1 + x}{1 - x}}\right)}\,dx\)",
    r"\(= \displaystyle\int_{1/4}^{3/4} \dfrac{1 - \left(\frac{1 + x}{1 - x}\right)}{1 + \left(\frac{1 + x}{1 - x}\right)}\,dx = \int_{1/4}^{3/4} \dfrac{-2x}{2}\,dx\)",
    r"\(= \displaystyle\int_{1/4}^{3/4} (-x)\,dx = -\left(\dfrac{x^2}{2}\right)_{1/4}^{3/4}\)",
    r"\(= -\dfrac{1}{2}\left[\dfrac{9}{16} - \dfrac{1}{16}\right]\)",
    r"\(= -\dfrac{1}{4}\)"))

at(33)

q(76, "Sequences and Series",
  p(r"Let \(a, ar, ar^2, \ldots\) be an infinite G.P. If \(\displaystyle\sum_{n=0}^{\infty} ar^n = 57\) and \(\displaystyle\sum_{n=0}^{\infty} a^3r^{3n} = 9747\), then \(a + 18r\) is equal to :"),
  opts("27", "46", "38", "31"),
  ["D"],
  p(r"\(\displaystyle\sum_{n=0}^{\infty} ar^n = 57\)",
    r"\(a + ar + ar^2 + \ldots = 57\)",
    r"\(\dfrac{a}{1 - r} = 57\) \(\ldots\)(I)",
    r"\(\displaystyle\sum_{n=0}^{\infty} a^3r^{3n} = 9747\)",
    r"\(a^3 + a^3 r^3 + a^3 r^6 + \ldots \infty = 9747\)",
    r"\(\dfrac{a^3}{1 - r^3} = 9747\) \(\ldots\)(II)",
    r"\(\dfrac{(\text{I})^3}{(\text{II})} \Rightarrow \dfrac{\frac{a^3}{(1 - r)^3}}{\frac{a^3}{1 - r^3}} = \dfrac{57^3}{9747} = 19\)",
    r"On solving, \(r = \dfrac{2}{3}\) and \(r = \dfrac{3}{2}\) (rejected)",
    r"\(a = 19\)",
    r"\(\therefore a + 18r = 19 + 18 \times \dfrac{2}{3} = 31\)"),
  note="The printed working has 9746 and 9717 where the question's 9747 is meant; corrected to 9747. The answer is unaffected.")

q(77, "Probability",
  p(r"If an unbiased dice is rolled thrice, then the probability of getting a greater number in the \(i^{\text{th}}\) roll than the number obtained in the \((i - 1)^{\text{th}}\) roll, \(i = 2, 3\), is equal to :"),
  opts(r"\(3/54\)", r"\(2/54\)", r"\(5/54\)", r"\(1/54\)"),
  ["C"],
  p(r"Favourable cases \(= {}^6C_3\)",
    r"Total outcomes \(= 6^3\)",
    r"Probability of getting greater number than previous one \(= \dfrac{{}^6C_3}{6^3} = \dfrac{20}{216} = \dfrac{5}{54}\)"),
  note="The printed working has r³ in the denominator; it is 6³ (corrected).")

at(34)

q(78, "Integrals",
  p(r"The value of the integral \(\displaystyle\int_{-1}^{2} \log_e\left(x + \sqrt{x^2 + 1}\right) dx\) is :"),
  opts(r"\(\sqrt{5} - \sqrt{2} + \log_e\left(\dfrac{9 + 4\sqrt{5}}{1 + \sqrt{2}}\right)\)",
       r"\(\sqrt{2} - \sqrt{5} + \log_e\left(\dfrac{9 + 4\sqrt{5}}{1 + \sqrt{2}}\right)\)",
       r"\(\sqrt{5} - \sqrt{2} + \log_e\left(\dfrac{7 + 4\sqrt{5}}{1 + \sqrt{2}}\right)\)",
       r"\(\sqrt{2} - \sqrt{5} + \log_e\left(\dfrac{7 + 4\sqrt{5}}{1 + \sqrt{2}}\right)\)"),
  ["B"],
  p(r"\(I = \displaystyle\int_{-1}^{2} 1 \cdot \log_e\left(x + \sqrt{x^2 + 1}\right) dx\)",
    r"\(= x\log_e\left(x + \sqrt{x^2 + 1}\right) - \displaystyle\int_{-1}^{2} \left(\dfrac{1 + \frac{x}{\sqrt{x^2 + 1}}}{x + \sqrt{x^2 + 1}}\right) x\,dx\)",
    r"\(= x\log_e\left(x + \sqrt{x^2 + 1}\right) - \displaystyle\int_{-1}^{2} \dfrac{x}{\sqrt{x^2 + 1}}\,dx\)",
    r"\(= \left[x\log_e\left(x + \sqrt{x^2 + 1}\right) - \sqrt{x^2 + 1}\right]_{-1}^{2}\)",
    r"\(= \left(2\log_e(2 + \sqrt{5}) - \sqrt{5}\right) - \left(-\log_e(-1 + \sqrt{2}) - \sqrt{2}\right)\)",
    r"\(= \log_e(2 + \sqrt{5})^2 - \sqrt{5} + \log_e(\sqrt{2} - 1) + \sqrt{2}\)",
    r"\(= \sqrt{2} - \sqrt{5} + \log_e\left(\dfrac{(2 + \sqrt{5})^2}{\sqrt{2} + 1}\right)\)",
    r"\(= \sqrt{2} - \sqrt{5} + \log_e\left(\dfrac{9 + 4\sqrt{5}}{\sqrt{2} + 1}\right)\)"),
  note="The printed working omits the factor x inside the integral on the second line (a slip, not carried further).")

q(79, "Complex Numbers and Quadratic Equations",
  p(r"Let \(\alpha, \beta;\ \alpha > \beta\), be the roots of the equation \(x^2 - \sqrt{2}\,x - \sqrt{3} = 0\). Let \(P_n = \alpha^n - \beta^n,\ n \in N\). Then \((11\sqrt{3} - 10\sqrt{2})P_{10} + (11\sqrt{2} + 10)P_{11} - 11P_{12}\) is equal to :"),
  opts(r"\(10\sqrt{2}\,P_9\)", r"\(10\sqrt{3}\,P_9\)", r"\(11\sqrt{2}\,P_9\)", r"\(11\sqrt{3}\,P_9\)"),
  ["B"],
  p(r"\(x^2 - \sqrt{2}x - \sqrt{3} = 0\) with roots \(\alpha, \beta\)",
    r"\(\alpha^{n+2} - \sqrt{2}\,\alpha^{n+1} - \sqrt{3}\,\alpha^n = 0\)",
    r"and \(\beta^{n+2} - \sqrt{2}\,\beta^{n+1} - \sqrt{3}\,\beta^n = 0\)",
    "Subtracting",
    r"\((\alpha^{n+2} - \beta^{n+2}) - \sqrt{2}(\alpha^{n+1} - \beta^{n+1}) - \sqrt{3}(\alpha^n - \beta^n) = 0\)",
    r"\(\Rightarrow P_{n+2} - \sqrt{2}\,P_{n+1} - \sqrt{3}\,P_n = 0\)",
    r"Put \(n = 10\)",
    r"\(P_{12} - \sqrt{2}\,P_{11} - \sqrt{3}\,P_{10} = 0\)",
    r"\(n = 9\)",
    r"\(P_{11} - \sqrt{2}\,P_{10} - \sqrt{3}\,P_9 = 0\)",
    r"\(11(\sqrt{3}\,P_{10} + \sqrt{2}\,P_{11} - P_{12}) - 10(\sqrt{2}\,P_{10} - P_{11})\)",
    r"\(= 0 - 10(-\sqrt{3}\,P_9) = 10\sqrt{3}\,P_9\)"))

at(35)

q(80, "Vector Algebra",
  p(r"Let \(\vec{a} = 2\hat{i} + \alpha\hat{j} + \hat{k},\ \vec{b} = -\hat{i} + \hat{k},\ \vec{c} = \beta\hat{j} - \hat{k}\), where \(\alpha\) and \(\beta\) are integers and \(\alpha\beta = -6\). Let the values of the ordered pair \((\alpha, \beta)\) for which the area of the parallelogram of diagonals \(\vec{a} + \vec{b}\) and \(\vec{b} + \vec{c}\) is \(\dfrac{\sqrt{21}}{2}\), be \((\alpha_1, \beta_1)\) and \((\alpha_2, \beta_2)\). Then \(\alpha_1^2 + \beta_1^2 - \alpha_2\beta_2\) is equal to"),
  opts("17", "24", "21", "19"),
  ["D"],
  p(r"Area of parallelogram \(= \dfrac{1}{2}|\vec{d}_1 \times \vec{d}_2|\)",
    r"\(A = \dfrac{1}{2}|(\vec{a} + \vec{b}) \times (\vec{b} + \vec{c})| = \dfrac{\sqrt{21}}{2}\)",
    r"So, \(\vec{a} + \vec{b} = \hat{i} + \alpha\hat{j} + 2\hat{k}\)",
    r"\(\vec{b} + \vec{c} = -\hat{i} + \beta\hat{j}\)",
    r"\((\vec{a} + \vec{b}) \times (\vec{b} + \vec{c}) = \begin{vmatrix} \hat{i} & \hat{j} & \hat{k} \\ 1 & \alpha & 2 \\ -1 & \beta & 0 \end{vmatrix}\)",
    r"\(= \hat{i}(-2\beta) - \hat{j}(2) + \hat{k}(\beta + \alpha)\)",
    r"\(|(\vec{a} + \vec{b}) \times (\vec{b} + \vec{c})| = \sqrt{4\beta^2 + 4 + (\alpha + \beta)^2} = \sqrt{21}\)",
    r"\(4\beta^2 + 4 + \alpha^2 + \beta^2 + 2\alpha\beta = 21\)",
    r"\(\alpha^2 + 5\beta^2 - 12 = 17\)",
    r"\(\alpha^2 + 5\beta^2 = 29\)",
    r"and \(\alpha\beta = -6\)",
    r"and given \(\alpha, \beta\) are integers",
    r"so, \(\alpha = -3,\ \beta = 2\) or \(\alpha = 3,\ \beta = -2\)",
    r"\((\alpha_1, \beta_1) = (-3, 2)\)",
    r"\((\alpha_2, \beta_2) = (3, -2)\)",
    r"\(\alpha_1^2 + \beta_1^2 - \alpha_2\beta_2 = 9 + 4 + 6 = 19\)"))

q(81, "Conic Sections",
  p(r"Consider the circle \(C : x^2 + y^2 = 4\) and the parabola \(P : y^2 = 8x\). If the set of all values of \(\alpha\), for which three chords of the circle C on three distinct lines passing through the point \((\alpha, 0)\) are bisected by the parabola P is the interval \((p, q)\), then \((2q - p)^2\) is equal to _____."),
  [],
  {"value": 80, "tolerance": 0},
  p(img(81, 36, (200, 160, 455, 410), "Circle centred at the origin and a parabola opening to the right; a chord of the circle from the point (alpha, 10) with the point (2t squared, 4t) on the parabola marked as the midpoint, and the point (x1, y1) on the circle"),
    r"\(T = S_1\)",
    r"\(xx_1 + yy_1 = x_1^2 + y_1^2\)",
    r"\(\alpha x_1 = x_1^2 + y_1^2\)",
    r"\(\alpha(2t^2) = 4t^4 + 16t^2\)",
    r"\(\alpha = 2t^2 + 8\)",
    r"\(\dfrac{\alpha - 8}{2} = t^2\)",
    r"Also, \(4t^4 + 16t^2 - 4 < 0\)",
    r"\(t^2 = -2 + \sqrt{5}\)",
    r"\(\alpha = 4 + 2\sqrt{5}\)",
    r"\(\therefore \alpha \in (8, 4 + 2\sqrt{5})\)",
    r"\(\therefore (2q - p)^2 = 80\)"),
  note="The printed figure labels the point (alpha, 10); the line passes through (alpha, 0), as the question says.")

at(36)

q(82, "Application of Derivatives",
  p(r"Let the set of all values of p, for which \(f(x) = (p^2 - 6p + 8)(\sin^2 2x - \cos^2 2x) + 2(2 - p)x + 7\) does not have any critical point, be the interval \((a, b)\). Then 16ab is equal to _____ ."),
  [],
  {"value": 252, "tolerance": 0},
  p(r"\(f(x) = -(p^2 - 6p + 8)\cos 4x + 2(2 - p)x + 7\)",
    r"\(f'(x) = 4(p^2 - 6p + 8)\sin 4x + (4 - 2p) \ne 0\)",
    r"\(\sin 4x \ne \dfrac{2p - 4}{4(p - 4)(p - 2)}\)",
    r"\(\sin 4x \ne \dfrac{2(p - 2)}{4(p - 4)(p - 2)}\)",
    r"\(p \ne 2\)",
    r"\(\sin 4x \ne \dfrac{1}{2(p - 4)}\)",
    r"\(\Rightarrow \left|\dfrac{1}{2(p - 4)}\right| > 1\)",
    "on solving we get",
    r"\(\therefore p \in \left(\dfrac{7}{2}, \dfrac{9}{2}\right)\)",
    r"Hence \(a = \dfrac{7}{2},\ b = \dfrac{9}{2}\)",
    r"\(\therefore 16ab = 252\)"))

at(37)

q(83, "Differential Equations",
  p(r"For a differentiable function \(f : \mathbb{R} \to \mathbb{R}\), suppose \(f'(x) = 3f(x) + \alpha\), where \(\alpha \in \mathbb{R}\), \(f(0) = 1\) and \(\displaystyle\lim_{x \to -\infty} f(x) = 7\). Then \(9f(-\log_e 3)\) is equal to ______."),
  [],
  {"value": 61, "tolerance": 0},
  p(r"\(\dfrac{dy}{dx} - 3y = \alpha\)",
    r"I.F. \(= e^{\int -3\,dx} = e^{-3x}\)",
    r"\(\therefore ye^{-3x} = \displaystyle\int e^{-3x} \cdot \alpha\,dx\)",
    r"\(ye^{-3x} = \dfrac{\alpha e^{-3x}}{-3} + c\)",
    r"\(y = \dfrac{\alpha}{-3} + C \cdot e^{3x}\)",
    r"on substituting \(x = 0,\ y = 1\)",
    r"\(x \to -\infty,\ y = 7\)",
    r"we get \(y = 7 - 6e^{3x}\)",
    r"\(9f(-\log_e 3) = 61\)"),
  note="The question prints the limit as x tends to infinity; the solution uses x tends to minus infinity (and only that gives 61), so read as minus infinity.")

q(84, "Permutations and Combinations",
  p("The number of integers, between 100 and 1000 having the sum of their digits equals to 14, is ______."),
  [],
  {"value": 70, "tolerance": 0},
  p(r"\(N = abc\)",
    r"(i) All distinct digits",
    r"\(a + b + c = 14\)",
    r"\(a \ge 1\)",
    r"\(b, c \in \{0 \text{ to } 9\}\)",
    r"by hit &amp; trial : 8 cases",
    r"\((6, 5, 3),\ (7, 6, 1),\ (7, 5, 2),\ (7, 4, 3),\ (8, 6, 0),\ (8, 5, 1),\ (8, 4, 2),\ (9, 5, 0),\ (9, 4, 1),\ (9, 3, 2)\)",
    r"(ii) 2 same, 1 different: \(a = b;\ c\)",
    r"\(2a + c = 14\)",
    r"by values : \((3, 8),\ (4, 6),\ (5, 4),\ (6, 2),\ (7, 0)\)",
    r"Total \(\dfrac{3!}{2!} \times 5 - 1\) \(= 14\) cases",
    r"(iii) all same : \(3a = 14\)",
    r"\(a = \dfrac{14}{3}\) \(\times\) rejected",
    "0 cases",
    r"Hence, Total cases : \(8 \times 3! + 2 \times (4) + 14\)",
    r"\(= 48 + 22\)",
    r"\(= 70\)"),
  note="The printed list of 'hit and trial' triples shows 10 triples under a heading of 8 cases; typed as printed. The working is loose but the answer 70 is correct.")

at(38)

q(85, "Relations and Functions",
  p(r"Let \(A = \{(x, y) : 2x + 3y = 23,\ x, y \in N\}\) and \(B = \{x : (x, y) \in A\}\). Then the number of one-one functions from A to B is equal to _____."),
  [],
  {"value": 24, "tolerance": 0},
  p(r"\(2x + 3y = 23\)",
    r"\(x = 1,\ y = 7\)",
    r"\(x = 4,\ y = 5\)",
    r"\(x = 7,\ y = 3\)",
    r"\(x = 10,\ y = 1\)",
    r"A: \((1, 7),\ (4, 5),\ (7, 3),\ (10, 1)\) and B: \(1,\ 4,\ 7,\ 10\)",
    r"The number of one-one functions from A to B is equal to \(4!\)"))

q(86, "Conic Sections",
  p(r"Let A, B and C be three points on the parabola \(y^2 = 6x\) and let the line segment AB meet the line L through C parallel to the x-axis at the point D. Let M and N respectively be the feet of the perpendiculars from A and B on L. Then \(\left(\dfrac{AM \cdot BN}{CD}\right)^2\) is equal to _______."),
  [],
  {"value": 36, "tolerance": 0},
  p(img(86, 38, (190, 672, 535, 962), "Parabola opening to the right with points A, B and C on it with parameters t1, t2, t3; the horizontal line L through C meets the line AB at D; M and N are the feet of the perpendiculars from A and B on L; A and C have coordinates (a t1 squared, 2a t1) and (a t3 squared, 2a t3)"),
    r"\(m_{AB} = m_{AD}\)",
    r"\(\Rightarrow \dfrac{2}{t_1 + t_2} = \dfrac{2a(t_1 - t_3)}{at_1^2 - \alpha}\)",
    r"\(\Rightarrow at_1^2 - \alpha = a\{t_1^2 - t_1t_3 + t_1t_2 - t_2t_3\}\)",
    r"\(\Rightarrow \alpha = a(t_1t_3 + t_2t_3 - t_1t_2)\)",
    r"\(AM = |2a(t_1 - t_3)|,\ BN = |2a(t_2 - t_3)|,\ CD = |at_3^2 - \alpha|\)",
    r"\(CD = |at_3^2 - a(t_1t_3 + t_2t_3 - t_1t_2)|\)",
    r"\(= a|t_3^2 - t_1t_3 - t_2t_3 + t_1t_2|\)",
    r"\(= a|t_3(t_3 - t_1) - t_2(t_3 - t_1)|\)",
    r"\(CD = a|(t_3 - t_2)(t_3 - t_1)|\)",
    r"\(\left(\dfrac{AM \cdot BN}{CD}\right)^2 = \left\{\dfrac{2a(t_1 - t_3) \cdot 2a(t_2 - t_3)}{a(t_3 - t_2)(t_3 - t_1)}\right\}^2\)",
    r"\(16a^2 = 16 \times \dfrac{9}{4} = 36\)"))

at(39)

q(87, "Three Dimensional Geometry",
  p(r"The square of the distance of the image of the point \((6, 1, 5)\) in the line \(\dfrac{x - 1}{3} = \dfrac{y}{2} = \dfrac{z - 2}{4}\), from the origin is ______."),
  [],
  {"value": 62, "tolerance": 0},
  p(img(87, 39, (195, 255, 555, 480), "The line L with direction vector b = 3i + 2j + 4k; the point A(6, 1, 5) below the line and its image I above it, joined by a segment that meets L perpendicularly at M, the midpoint of AI"),
    r"Let \(M(3\lambda + 1, 2\lambda, 4\lambda + 2)\)",
    r"\(\overrightarrow{AM} \cdot \vec{b} = 0\)",
    r"\(\Rightarrow 9\lambda - 15 + 4\lambda - 2 + 16\lambda - 12 = 0\)",
    r"\(\Rightarrow 29\lambda = 29\)",
    r"\(\Rightarrow \lambda = 1\)",
    r"\(M(4, 2, 6),\ I = (2, 3, 7)\)",
    r"Required Distance \(= \sqrt{4 + 9 + 49} = \sqrt{62}\)",
    "Ans. 62"),
  note="The printed working has a sign slip, written as the square root of (4 − 9 + 49); it is 4 + 9 + 49 (corrected).")

q(88, "Sequences and Series",
  p(r"If \(\left(\dfrac{1}{\alpha + 1} + \dfrac{1}{\alpha + 2} + \ldots + \dfrac{1}{\alpha + 1012}\right) - \left(\dfrac{1}{2 \cdot 1} + \dfrac{1}{4 \cdot 3} + \dfrac{1}{6 \cdot 5} + \ldots + \dfrac{1}{2024 \cdot 2023}\right) = \dfrac{1}{2024}\), then \(\alpha\) is equal to-"),
  [],
  {"value": 1011, "tolerance": 0},
  p(r"\(\left(\dfrac{1}{\alpha + 1} + \dfrac{1}{\alpha + 2} + \ldots + \dfrac{1}{\alpha + 1012}\right) - \left\{\left(\dfrac{1}{1} - \dfrac{1}{2}\right) + \left(\dfrac{1}{3} - \dfrac{1}{4}\right) + \ldots + \left(\dfrac{1}{2023} - \dfrac{1}{2024}\right)\right\} = \dfrac{1}{2024}\)",
    r"\(\Rightarrow \left(\dfrac{1}{\alpha + 1} + \dfrac{1}{\alpha + 2} + \ldots + \dfrac{1}{\alpha + 1012}\right) - \left\{\left(\dfrac{1}{1} + \dfrac{1}{2} + \dfrac{1}{3} + \dfrac{1}{4}\right) + \ldots + \dfrac{1}{2023} - \dfrac{1}{2024} - 2\left(\dfrac{1}{2} + \dfrac{1}{4} + \ldots + \dfrac{1}{2022}\right)\right\} = \dfrac{1}{2024}\)",
    r"\(\Rightarrow \left(\dfrac{1}{\alpha + 1} + \dfrac{1}{\alpha + 2} + \ldots + \dfrac{1}{\alpha + 1012}\right) - \left(\dfrac{1}{1} + \dfrac{1}{2} + \ldots + \dfrac{1}{2023}\right) + \dfrac{1}{2024} + \left(\dfrac{1}{1} + \dfrac{1}{2} + \ldots + \dfrac{1}{1011}\right) + \dfrac{1}{2024}\)",
    r"\(\Rightarrow \dfrac{1}{\alpha + 1} + \dfrac{1}{\alpha + 2} + \ldots + \dfrac{1}{\alpha + 1012} = \dfrac{1}{1012} + \dfrac{1}{1013} + \ldots + \dfrac{1}{2023}\)",
    r"\(\Rightarrow \alpha = 1011\)"),
  note="The printed working writes the last term of the first sum as 1/(α + 2012); the question has 1/(α + 1012), and that is what the working needs (corrected). The third line of the working is printed without its '= 1/2024' and is typed as printed.")

q(89, "Inverse Trigonometric Functions",
  p(r"Let the inverse trigonometric functions take principal values. The number of real solutions of the equation \(2\sin^{-1}x + 3\cos^{-1}x = \dfrac{2\pi}{5}\), is ______."),
  [],
  {"value": 0, "tolerance": 0},
  p(r"\(2\sin^{-1}x + 3\cos^{-1}x = \dfrac{2\pi}{5}\)",
    r"\(\Rightarrow \pi + \cos^{-1}x = \dfrac{2\pi}{5}\)",
    r"\(\Rightarrow \cos^{-1}x = \dfrac{-3\pi}{5}\)",
    "Not possible",
    "Ans. 0"))

at(40)

q(90, "Matrices",
  p(r"Consider the matrices : \(A = \begin{bmatrix} 2 & -5 \\ 3 & m \end{bmatrix}\), \(B = \begin{bmatrix} 20 \\ m \end{bmatrix}\) and \(X = \begin{bmatrix} x \\ y \end{bmatrix}\). Let the set of all m, for which the system of equations \(AX = B\) has a negative solution (i.e., \(x < 0\) and \(y < 0\)), be the interval \((a, b)\). Then \(8\displaystyle\int_a^b |A|\,dm\) is equal to ________."),
  [],
  {"value": 450, "tolerance": 0},
  p(r"\(A = \begin{pmatrix} 2 & -5 \\ 3 & m \end{pmatrix},\ B = \begin{pmatrix} 20 \\ m \end{pmatrix}\)",
    r"\(X = \begin{pmatrix} x \\ y \end{pmatrix}\)",
    r"\(2x - 5y = 20\) \(\ldots\)(1)",
    r"\(3x + my = m\) \(\ldots\)(2)",
    r"\(\Rightarrow y = \dfrac{2m - 60}{2m + 15}\)",
    r"\(y < 0 \Rightarrow m \in \left(\dfrac{-15}{2}, 30\right)\)",
    r"\(x = \dfrac{25m}{2m + 15}\)",
    r"\(x < 0 \Rightarrow m \in \left(\dfrac{-15}{2}, 0\right)\)",
    r"\(\Rightarrow m \in \left(\dfrac{-15}{2}, 0\right)\)",
    r"\(|A| = 2m + 15\)",
    "Now,",
    r"\(8\displaystyle\int_{-15/2}^{0} (2m + 15)\,dm = 8\left[m^2 + 15m\right]_{-15/2}^{0}\)",
    r"\(\Rightarrow 8\left[-\left(\dfrac{225}{4} - \dfrac{225}{2}\right)\right]\)",
    r"\(= 8 \times \dfrac{225}{4} = 450\)"))

paper.save()
