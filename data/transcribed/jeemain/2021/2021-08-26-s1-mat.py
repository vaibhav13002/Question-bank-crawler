"""26 Aug 2021 Shift 1, Maths (Q1-Q30), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2021-08-26-s1-mat")
q, img, at = paper.q, paper.img, paper.at

NUM_NOTE = "The paper prints its numerical-value questions as 1-10; they are numbered 21-30 here so that they do not clash with Q1-Q10 of the multiple-choice section. This is printed number {n}."

at(2)

q(1, "Trigonometric Functions",
  p(r"The sum of solutions of the equation \(\frac{\cos x}{1 + \sin x} = |\tan 2x|\), \(x \in \left(-\frac{\pi}{2}, \frac{\pi}{2}\right) - \left\{\frac{\pi}{4}, -\frac{\pi}{4}\right\}\) is :"),
  opts(r"\(\frac{\pi}{10}\)", r"\(-\frac{7\pi}{30}\)", r"\(-\frac{\pi}{15}\)", r"\(-\frac{11\pi}{30}\)"),
  ["D"],
  p(r"\(\frac{\cos x}{1 + \sin x} = |\tan 2x|\), \(x \in \left(\frac{-\pi}{2}, \frac{\pi}{2}\right) - \left\{\frac{\pi}{4}, \frac{-\pi}{4}\right\}\)",
    r"<strong>Case-I</strong> \(0 \le x \lt \frac{\pi}{4}\) &amp; \(-\frac{\pi}{2} \lt x \lt \frac{-\pi}{4}\)",
    r"\(\Rightarrow \frac{\cos x}{1 + \sin x} = \frac{2\sin x\cos x}{\cos^2 x - \sin^2 x} \Rightarrow \cos x\,(-4\sin^2 x - 2\sin x + 1) = 0\)",
    r"\(\cos x = 0\) &amp; \(4\sin^2 x + 2\sin x - 1 = 0\)",
    r"\(\sin x = \frac{-2 \pm 2\sqrt{5}}{8} = \frac{-1 \pm 2\sqrt{5}}{4} = \frac{-1 \pm \sqrt{5}}{4}\)",
    r"\(x = \frac{\pi}{10}, \frac{-3\pi}{10}\)",
    r"<strong>Case-II</strong> \(x \in \left(\frac{\pi}{4}, \frac{\pi}{2}\right)\) &amp; \(x \in \left(\frac{-\pi}{4} \lt x \lt 0\right)\)",
    r"\(\Rightarrow \frac{\cos x}{1 + \sin x} = \frac{-2\sin x\cos x}{\cos^2 x - \sin^2 x} \Rightarrow \cos x(1 + 2\sin x) = 0\)",
    r"\(\cos x = 0\) &amp; \(\sin x = \frac{-1}{2} \Rightarrow x = \frac{-\pi}{6}\)",
    r"sum of solutions \(= \frac{\pi}{10} - \frac{3\pi}{10} - \frac{\pi}{6} = \frac{-11\pi}{30}\)"))

q(2, "Sets",
  p(r"Out of all the patients in a hospital 89% are found to be suffering from heart ailment and 98% are suffering from lungs infection. If K% of them are suffering from both ailments, then K can not belong to the set :"),
  opts(r"\(\{80, 83, 86, 89\}\)", r"\(\{84, 87, 90, 93\}\)", r"\(\{79, 81, 83, 85\}\)", r"\(\{84, 86, 88, 90\}\)"),
  ["C"],
  p(r"Let H and L is set of people suffered from heart ailment and lungs infections respectively.",
    r"\(n(H) = 89\%\)",
    r"\(n(L) = 98\%\)",
    r"\(n(H \cap L) = x\%\)",
    r"\(\max\{0,\ n(H) + n(L) - n(H \cup L)\} \le n(H \cap L) \le \min\{n(H),\ n(L)\}\)",
    r"So, \(87\% \le x \le 89\%\)"))

at(3)

q(3, "Vector Algebra",
  p(r"Let \(\vec{a} = \hat{i} + \hat{j} + \hat{k}\) and \(\vec{b} = \hat{j} - \hat{k}\). If \(\vec{c}\) is a vector such that \(\vec{a} \times \vec{c} = \vec{b}\) and \(\vec{a} \cdot \vec{c} = 3\), then \(\vec{a} \cdot (\vec{b} \times \vec{c})\) is equal to :"),
  opts("-6", "6", "-2", "2"),
  ["C"],
  p(r"\([\vec{a}\ \vec{b}\ \vec{c}] = [\vec{c}\ \vec{a}\ \vec{b}] \Rightarrow (\vec{c} \times \vec{a}) \cdot \vec{b} = -\vec{b} \cdot \vec{b} = -2\)"))

q(4, "Straight Lines",
  p(r"Let ABC be a triangle with A(-3, 1) and \(\angle ACB = \theta\), \(0 \lt \theta \lt \frac{\pi}{2}\). If the equation of the median through B is \(2x + y - 3 = 0\) and the equation of angle bisector of C is \(7x - 4y - 1 = 0\), then \(\tan\theta\) is equal to :"),
  opts("2", r"\(\frac{1}{2}\)", r"\(\frac{3}{4}\)", r"\(\frac{4}{3}\)"),
  ["D"],
  p(img(4, 3, (165, 645, 580, 905), "Triangle ABC with A(-3, 1) at the top, B at the bottom left and C at the bottom right; the median from B meets AC at its midpoint m((alpha - 3)/2, (7 alpha + 3)/8), the bisector of angle C is the line 7x - 4y - 1 = 0 with the angle theta marked at C, and C has coordinates (alpha, (7 alpha - 1)/4)"),
    r"Let \(C\left(\alpha, \frac{7\alpha - 1}{4}\right)\) \(\because\) (C lies on \(7x - 4y - 1 = 0\))",
    r"mid point of AC is m \(M\left(\frac{\alpha - 3}{2}, \frac{7\alpha + 3}{8}\right)\)",
    r"now M lies on \(2x + y - 3 = 0\)",
    r"So, C(3, 5)",
    r"slope of AC is \(\frac{2}{3}\) and slope of \(7x - 4y - 1 = 0 \Rightarrow\) Slope \(\Rightarrow \frac{7}{4}\)",
    r"\(\therefore\ \tan\frac{\theta}{2} = \frac{\frac{7}{4} - \frac{2}{3}}{1 + \frac{7}{4} \times \frac{2}{3}} = \frac{1}{2}\)",
    r"\(\Rightarrow \tan\theta = \frac{2 \cdot \frac{1}{2}}{1 - \frac{1}{4}} = \frac{4}{3} \Rightarrow \tan\theta = \frac{4}{3}\)"))

at(4)

q(5, "Inverse Trigonometric Functions",
  p(r"Let \(f(x) = \cos\left(2\tan^{-1}\sin\left(\cot^{-1}\sqrt{\frac{1 - x}{x}}\right)\right)\), \(0 \lt x \lt 1\). Then :"),
  opts(r"\((1 - x)^2 f'(x) + 2(f(x))^2 = 0\)", r"\((1 - x)^2 f'(x) - 2(f(x))^2 = 0\)",
       r"\((1 + x)^2 f'(x) + 2(f(x))^2 = 0\)", r"\((1 + x)^2 f'(x) - 2(f(x))^2 = 0\)"),
  ["A"],
  p(r"Put \(x = \sin^2\theta\), \(0 \lt x \lt 1\)",
    r"\(\sin\theta = \sqrt{x}\)",
    r"\(\Rightarrow f(x) = \cos\left(2\tan^{-1}\sin\left(\cot^{-1}\sqrt{\frac{1 - \sin^2\theta}{\sin^2\theta}}\right)\right)\)",
    r"\(\Rightarrow f(x) = \cos(2\tan^{-1}(\sin\theta))\)",
    r"\(\Rightarrow f(x) = \cos(2\tan^{-1}\sqrt{x})\)",
    r"\(= \frac{1 - \tan^2(\tan^{-1}\sqrt{x})}{1 + \tan^2(\tan^{-1}\sqrt{x})}\)",
    r"\(\Rightarrow f(x) = \frac{1 - x}{1 + x}\)",
    r"\(\Rightarrow f'(x) = \frac{(1 + x)(-1) - (1 - x) \cdot 1}{(1 + x)^2} = \frac{-2}{(1 + x)^2}\)",
    r"\((1 - x)^2 f'(x) + 2f(x)^2 = 0\) option (1) satisfied"))

q(6, "Sequences and Series",
  p(r"The sum of the series \(\frac{1}{x + 1} + \frac{2}{x^2 + 1} + \frac{2^2}{x^4 + 1} + \ldots + \frac{2^{100}}{x^{2^{100}} + 1}\) when \(x = 2\) is :"),
  opts(r"\(1 + \frac{2^{101}}{4^{101} - 1}\)", r"\(1 - \frac{2^{100}}{4^{100} - 1}\)", r"\(1 - \frac{2^{101}}{4^{101} - 1}\)", r"\(1 + \frac{2^{100}}{4^{101} - 1}\)"),
  ["A", "B", "C", "D"],
  p(r"Adding and subtracting \(\frac{1}{x - 1}\)",
    r"\(S = \frac{1}{x - 1} - \frac{1}{x - 1} + \frac{1}{x + 1} + \frac{2}{x^2 + 1} + \frac{2^2}{x^4 + 1} + \ldots + \frac{2^{100}}{x^{2^{100}} + 1}\)",
    r"\(S = \frac{1}{x - 1} + \frac{-2}{x^2 - 1} + \frac{2}{x^2 + 1} + \frac{2^2}{x^4 + 1} + \ldots + \frac{2^{100}}{x^{2^{100}} + 1}\)",
    r"\(S = \frac{1}{x - 1} - \frac{2^{101}}{x^{2^{101}} - 1}\)",
    r"For \(x = 2 \Rightarrow S = 1 - \frac{2^{101}}{2^{2^{101}} - 1}\)"),
  status="BONUS",
  note="The PDF gives the answer as \"Bonus\": the working gives S = 1 - 2^101 / (2^(2^101) - 1), which is not among the options.")

at(5)

q(7, "Integrals",
  p(r"The value of \(\lim_{n \to \infty} \frac{1}{n}\sum_{r=0}^{2n-1}\frac{n^2}{n^2 + 4r^2}\) is :"),
  opts(r"\(\frac{1}{2}\tan^{-1}(4)\)", r"\(\frac{1}{4}\tan^{-1}(4)\)", r"\(\tan^{-1}(4)\)", r"\(\frac{1}{2}\tan^{-1}(2)\)"),
  ["A"],
  p(r"\(I = \lim_{n \to \infty}\frac{1}{n}\sum_{r=0}^{2n-1}\frac{n^2}{n^2 + 4r^2} \Rightarrow I = \lim_{n \to \infty}\sum_{r=0}^{2n-1}\frac{1}{n}\,\frac{1}{1 + 4\left(\frac{r}{n}\right)^2} \Rightarrow I = \int_0^2 \frac{1}{1 + 4x^2}dx\)",
    r"\(= \frac{1}{4}\int_0^2 \frac{1}{\frac{1}{4} + x^2}dx = \frac{1}{4}\,2\left[\tan^{-1}2x\right]_0^2 = \frac{1}{2}\tan^{-1}(4)\)"))

q(8, "Complex Numbers and Quadratic Equations",
  p(r"The equation \(\arg\left(\frac{z - 1}{z + 1}\right) = \frac{\pi}{4}\) represents a circle with :"),
  opts(r"centre at \((0, 0)\) and radius \(\sqrt{2}\)", r"centre at \((0, 1)\) and radius \(\sqrt{2}\)",
       r"centre at \((0, -1)\) and radius \(\sqrt{2}\)", r"centre at \((0, 1)\) and radius 2"),
  ["B"],
  p(img(8, 5, (175, 940, 375, 1125), "A triangle with base from (-1, 0) on the left to (1, 0) on the right and the point Z at the top, where the angle at Z is marked pi/4; a point Z0 lies inside the triangle with a right angle marked there"),
    r"\(\text{Arg}\left(\frac{z_0 - 1}{z_0 + 1}\right) = \frac{\pi}{2}\)",
    r"\(\Rightarrow \left(\frac{z_0 - 1}{z_0 + 1}\right) = \frac{|z_0 - 1|}{|z_0 + 1|}e^{i\frac{\pi}{2}} \Rightarrow \frac{z_0 - 1}{z_0 + 1} = i \Rightarrow z_0 = \left(\frac{1 + i}{1 - i}\right)\)",
    r"\(\Rightarrow z_0 = \frac{(1 + i)^2}{2}\)",
    r"\(\Rightarrow Z_0 = i\)",
    r"\(\Rightarrow\) Centre \((0, 1)\) &amp; radius \(= \sqrt{2}\)"),
  note="The working in the source uses Arg = pi/2 (for the point Z0) although the question and the figure have pi/4; the answer is not affected.")

at(6)

q(9, "Conic Sections",
  p(r"If a line along a chord of the circle \(4x^2 + 4y^2 + 120x + 675 = 0\), passes through the point \((-30, 0)\) and is tangent to the parabola \(y^2 = 30x\), then the length of this chord is :"),
  opts(r"\(3\sqrt{5}\)", r"\(5\sqrt{3}\)", "7", "5"),
  ["A"],
  p(img(9, 6, (240, 385, 515, 520), "A circle with centre O(-15, 0) and the line from P(-30, 0) cutting the circle at A and C, touching the parabola on the right; B is the foot of the perpendicular from O to the chord, with a right angle marked at B, OB = 3 root 5 and the radius = 15/2 marked"),
    r"Equation of tangent to parabola \(y^2 = 30x\) is",
    r"\(y = mx + \frac{30}{4m}\) (which passes through \((-30, 0)\))",
    r"\(0 = -30m + \frac{30}{4m}\)",
    r"\(4m^2 = 1\)",
    r"\(m = \pm\frac{1}{2}\)",
    r"for \(m = \frac{1}{2}\)",
    r"\(y = \frac{x}{2} + 15\)",
    r"\(x - 2y + 30 = 0\)",
    r"Length of OB \(= \frac{-15 + 0 + 30}{\sqrt{5}} = 3\sqrt{5}\), radius of circle \(= \frac{15}{2}\)",
    r"Length of BC \(= \sqrt{\frac{225}{4} - 45} \Rightarrow BC = \frac{3\sqrt{5}}{2}\)",
    r"Length of chord AC \(= 2 \times \frac{3\sqrt{5}}{2} = 3\sqrt{5}\)",
    r"similarly for \(m = -\frac{1}{2}\) length of chord AC \(= 3\sqrt{5}\)"))

q(10, "Three Dimensional Geometry",
  p(r"A plane P contains the line \(x + 2y + 3z + 1 = 0 = x - y - z - 6\), and is perpendicular to the plane \(-2x + y + z + 8 = 0\). Then which of the following point lies on P ?"),
  opts("(1, 0, 1)", "(0, 1, 1)", "(-1, 1, 2)", "(2, -1, 1)"),
  ["B"],
  p(r"A plane which containing the line \(x + 2y + 3z + 1 = 0 = x - y - z - 6\) is",
    r"\((x + 2y + 3z + 1) + k(x - y - z - 6) = 0\)",
    r"\(\Rightarrow (1 + k)x + (2 - k)y + (3 - k)z + 1 - 6k = 0\)",
    r"This plane is perpendicular to the plane \(-2x + y + z + 8 = 0\) then",
    r"\(-2(1 + k) + 1(2 - k) + 1(3 - k) = 0 \Rightarrow k = \frac{3}{4}\)",
    r"Equation of plane is \(\frac{7}{4}x + \frac{5}{4}y + \frac{9}{4}z = \frac{14}{4} \Rightarrow 7x + 5y + 9z = 14\)",
    r"\((0, 1, 1)\) lies on the plane"))

at(7)

q(11, "Integrals",
  p(r"The value of \(\int_{\frac{-1}{\sqrt{2}}}^{\frac{1}{\sqrt{2}}}\left(\left(\frac{x + 1}{x - 1}\right)^2 + \left(\frac{x - 1}{x + 1}\right)^2 - 2\right)^{\frac{1}{2}}dx\) is :"),
  opts(r"\(\log_e 4\)", r"\(\log_e 16\)", r"\(2\log_e 16\)", r"\(4\log_e\left(3 + 2\sqrt{2}\right)\)"),
  ["B"],
  p(r"\(= \int_{\frac{-1}{\sqrt{2}}}^{\frac{1}{\sqrt{2}}}\sqrt{\left[\frac{x - 1}{x + 1} - \frac{x + 1}{x - 1}\right]^2}dx\)",
    r"\(= \int_{\frac{-1}{\sqrt{2}}}^{\frac{1}{\sqrt{2}}}\sqrt{\left(\frac{-4x}{x^2 - 1}\right)^2}dx\)",
    r"\(= \int_{\frac{-1}{\sqrt{2}}}^{\frac{1}{\sqrt{2}}}\sqrt{\frac{16x^2}{(1 - x^2)^2}}dx\)",
    r"\(= \int_{\frac{-1}{\sqrt{2}}}^{\frac{1}{\sqrt{2}}}\frac{4|x|}{(1 - x^2)}dx\)",
    r"\(= 8\int_0^{\frac{1}{\sqrt{2}}}\frac{x}{1 - x^2}dx = -4\ell n\left|1 - x^2\right|\Big|_0^{\frac{1}{\sqrt{2}}} = \log_e 16\)"))

at(8)

q(12, "Probability",
  p(r"Let A and B be independent events such that \(P(A) = p\), \(P(B) = 2p\). The largest value of p, for which P(exactly one of A, B occurs) \(= \frac{5}{9}\) is :"),
  opts(r"\(\frac{5}{12}\)", r"\(\frac{1}{3}\)", r"\(\frac{4}{9}\)", r"\(\frac{2}{9}\)"),
  ["A"],
  p(r"Probability (exactly one of A and B) \(= \frac{5}{9}\)",
    r"\(P(A) + P(B) - 2P(A)P(B) = \frac{5}{9}\)",
    r"\(p + 2p - 4p^2 = \frac{5}{9}\)",
    r"\(36p^2 - 27p + 5 = 0\)",
    r"\(\Rightarrow (12p - 5)(3p - 1) = 0\)",
    r"\(p = \frac{1}{3}\) or \(\frac{5}{12}\)"))

q(13, "Binomial Theorem",
  p(r"If \({}^{20}C_r\) is the co-efficient of \(x^r\) in the expansion of \((1 + x)^{20}\), then the value of \(\sum_{r=0}^{20} r^2\,{}^{20}C_r\) is equal to"),
  opts(r"\(420 \times 2^{18}\)", r"\(380 \times 2^{19}\)", r"\(380 \times 2^{18}\)", r"\(420 \times 2^{19}\)"),
  ["A"],
  p(r"\(\sum_{r=0}^{20} r^2\,{}^{20}C_r = \sum r\left(r \cdot {}^{20}C_r\right) = \sum_{r=1}^{20} r \cdot 20 \cdot {}^{19}C_{r-1}\)",
    r"\(\Rightarrow 20\sum_{r=1}^{20}(r - 1 + 1)\,{}^{19}C_{r-1} = 20\left(\sum_{r=1}^{20}(r - 1) \cdot {}^{19}C_{r-1} + \sum_{r=1}^{20}{}^{19}C_{r-1}\right)\)",
    r"\(\Rightarrow 20\left(19\sum_{r=2}^{20}{}^{18}C_{r-2} + \sum_{r=1}^{20}{}^{19}C_{r-1}\right)\)",
    r"\(\Rightarrow (380)2^{18} + 20 \cdot 2^{19} \Rightarrow 2^{20} \cdot (95 + 10) = (105)2^{20} = 420 \times 2^{18}\)"))

at(9)

q(14, "Conic Sections",
  p(r"On the ellipse \(\frac{x^2}{8} + \frac{y^2}{4} = 1\) let P be a point in the second quadrant such that the tangent at P to the ellipse is perpendicular to the line \(x + 2y = 0\). Let S and S' be the foci of the ellipse and e be its eccentricity. If A is the area of the triangle SPS' then, the value of \((5 - e^2) \cdot A\) is"),
  opts("12", "6", "14", "24"),
  ["B"],
  p(r"\(P(\sqrt{8}\cos\theta, 2\sin\theta)\)",
    img(14, 9, (170, 505, 450, 675), "An ellipse centred at the origin of the coordinate axes with the foci S' on the left and S on the right of the centre on the x-axis, and the point P on the ellipse in the upper left, joined to S' and S"),
    r"Equation of tangent at point P",
    r"\(\frac{x}{\sqrt{8}}\cos\theta + \frac{y}{2}\sin\theta - 1 = 0\)",
    r"Slope \(= \frac{-1}{\sqrt{2}}\cot\theta = 2\)",
    r"\(\cot\theta = -2\sqrt{2} \Rightarrow \cos\theta = \frac{-2\sqrt{2}}{3},\ \sin\theta = \frac{1}{3}\)",
    r"So, point \(P\left(\frac{-8}{3}, \frac{2}{3}\right)\)",
    r"\(A = \frac{1}{2} \times 2ae \times \frac{2}{3} = \frac{4}{3}\ \left(e = \frac{1}{\sqrt{2}}\right)\)",
    r"So, \((5 - e^2)A = \left(5 - \frac{1}{2}\right) \times \frac{4}{3} = 6\)"))

q(15, "Determinants",
  p(r"Let \(\theta \in \left(0, \frac{\pi}{2}\right)\). If the system of linear equations.",
    r"\((1 + \cos^2\theta)x + \sin^2\theta\,y + 4\sin 3\theta\,z = 0\)",
    r"\(\cos^2\theta\,x + (1 + \sin^2\theta)y + 4\sin 3\theta\,z = 0\)",
    r"\(\cos^2\theta\,x + \sin^2\theta\,y + (1 + 4\sin 3\theta)z = 0\)",
    r"has a non-trivial solution, then the value of \(\theta\) is :"),
  opts(r"\(\frac{\pi}{18}\)", r"\(\frac{5\pi}{18}\)", r"\(\frac{4\pi}{9}\)", r"\(\frac{7\pi}{18}\)"),
  ["D"],
  p(r"\(\begin{vmatrix} 1 + \cos^2\theta & \sin^2\theta & 4\sin 3\theta \\ \cos^2\theta & 1 + \sin^2\theta & 4\sin 3\theta \\ \cos^2\theta & \sin^2\theta & 1 + 4\sin 3\theta \end{vmatrix} = 0\)",
    r"\(R_3 \to R_3 - R_2\)",
    r"\(\begin{vmatrix} 1 + \cos^2\theta & \sin^2\theta & 4\sin 3\theta \\ \cos^2\theta & 1 + \sin^2\theta & 4\sin 3\theta \\ 0 & -1 & 1 \end{vmatrix}\)",
    r"\(C_2 \to C_2 + C_3\)",
    r"\(\begin{vmatrix} 1 + \cos^2\theta & \sin^2\theta + 4\sin 3\theta & 4\sin 3\theta \\ \cos^2\theta & 1 + \sin^2\theta + 4\sin 3\theta & 4\sin 3\theta \\ 0 & 0 & 1 \end{vmatrix} = 0\)",
    r"\(\Rightarrow 2(1 + 2\sin 3\theta) = 0 \Rightarrow 2\sin 3\theta = -1\)",
    r"\(\sin 3\theta = \frac{-1}{2} \Rightarrow \theta = \frac{7\pi}{18}\)"))

at(10)

q(16, "Statistics",
  p(r"The mean and standard deviation of 20 observations were calculated as 10 and 2.5 respectively. It was found that by mistake one data value was taken as 25 instead of 35. If \(\alpha\) and \(\sqrt{\beta}\) are the mean and standard respectively for correct data, then \((\alpha, \beta)\) is"),
  opts("(10.5, 26)", "(10.5, 25)", "(11, 25)", "(11, 26)"),
  ["A"],
  p(r"\(x_1 + x_2 + x_3 + \ldots + x_{19} + 25 = 200\)",
    r"\(\Rightarrow x_1 + x_2 + x_3 + \ldots + x_{19} = 175\)",
    r"New mean \(= \frac{x_1 + x_2 + x_3 + \ldots + x_{19} + 35}{20} = \frac{175 + 35}{20} = 10.5\)",
    r"S.D. \(= \sqrt{\frac{x_1^2 + x_2^2 + x_3^2 + \ldots + x_{19}^2 + (25)^2}{20} - (10)^2}\)",
    r"\(\Rightarrow 2.5 = \sqrt{\frac{x_1^2 + x_2^2 + x_3^2 + \ldots + x_{19}^2 + (25)^2}{20} - (10)^2}\)",
    r"\(\Rightarrow x_1^2 + x_2^2 + x_3^2 + \ldots + x_{19}^2 = 1500\)",
    r"New S.D. \(= \sqrt{\frac{x_1^2 + x_2^2 + x_3^2 + \ldots + x_{19}^2 + (35)^2}{20} - (10.5)^2}\)",
    r"\(= \sqrt{\frac{1500 + (35)^2}{20} - (110.25)}\)",
    r"\(= \sqrt{26}\)",
    r"\((\alpha, \beta) = (10.5, 26)\)"))

at(11)

q(17, "Sequences and Series",
  p(r"If the sum of an infinite GP \(a, ar, ar^2, ar^3, \ldots\) is 15 and the sum of the squares its each term is 150, then the sum of \(ar^2, ar^4, ar^6, \ldots\) is :"),
  opts(r"\(\frac{25}{2}\)", r"\(\frac{9}{2}\)", r"\(\frac{5}{2}\)", r"\(\frac{1}{2}\)"),
  ["D"],
  p(r"Given \(\frac{a}{1 - r} = 15\) .........(1)",
    r"and \(\frac{a^2}{1 - r^2} = 150 \Rightarrow \left(\frac{a}{1 + r}\right)\left(\frac{a}{1 - r}\right) = 150 \Rightarrow \frac{a}{(1 + r)} = 10\) .........(2)",
    r"solving equation (1) and (2)",
    r"\(r = \frac{1}{5}\) \(\therefore\ a = 12\) from equation (1)",
    r"Now, \(ar^2 + ar^4 + ar^6 + \ldots \infty\)",
    r"\(\Rightarrow \frac{ar^2}{1 - r^2} = \frac{12 \times \frac{1}{25}}{1 - \frac{1}{25}} = \frac{1}{2}\)"))

at(12)

q(18, "Matrices",
  p(r"If \(A = \begin{bmatrix} \frac{1}{\sqrt{5}} & \frac{2}{\sqrt{5}} \\ \frac{-2}{\sqrt{5}} & \frac{1}{\sqrt{5}} \end{bmatrix}\), \(B = \begin{pmatrix} 1 & 0 \\ i & 1 \end{pmatrix}\), \(i = \sqrt{-1}\), and \(Q = A^T B A\), then the inverse of the matrix \(A Q^{2021} A^T\) is equal to :"),
  opts(r"\(\begin{pmatrix} 1 & -2021i \\ 0 & 1 \end{pmatrix}\)", r"\(\begin{pmatrix} 1 & 0 \\ 2021i & 1 \end{pmatrix}\)",
       r"\(\begin{bmatrix} \frac{1}{\sqrt{5}} & -2021 \\ 2021 & \frac{1}{\sqrt{5}} \end{bmatrix}\)", r"\(\begin{pmatrix} 1 & 0 \\ -2021i & 1 \end{pmatrix}\)"),
  ["D"],
  p(r"\(AA^T = \begin{bmatrix} \frac{1}{\sqrt{5}} & \frac{2}{\sqrt{5}} \\ \frac{-2}{\sqrt{5}} & \frac{1}{\sqrt{5}} \end{bmatrix}\begin{bmatrix} \frac{1}{\sqrt{5}} & \frac{-2}{\sqrt{5}} \\ \frac{2}{\sqrt{5}} & \frac{1}{\sqrt{5}} \end{bmatrix} = \begin{bmatrix} 1 & 0 \\ 0 & 1 \end{bmatrix} = I\)",
    r"\(Q = A^T B A\)",
    r"\(\Rightarrow Q^2 = (A^T B A)(A^T B A) = A^T B^2 A\)",
    r"\(\Rightarrow Q^3 = A^T B^3 A\)",
    r"\(\Rightarrow Q^{2021} = A^T B^{2021} A\)",
    r"Now let \(P = AQ^{2021}A^T\)",
    r"\(P = A(A^T B^{2021} A)A^T\)",
    r"given \(AA^T = I\)",
    r"\(P = B^{2021}\)",
    r"\(B^2 = \begin{bmatrix} 1 & 0 \\ i & 1 \end{bmatrix}\begin{bmatrix} 1 & 0 \\ i & 1 \end{bmatrix} = \begin{bmatrix} 1 & 0 \\ 2i & 1 \end{bmatrix}\)",
    r"\(B^3 = \begin{bmatrix} 1 & 0 \\ 2i & 1 \end{bmatrix}\begin{bmatrix} 1 & 0 \\ i & 1 \end{bmatrix} = \begin{bmatrix} 1 & 0 \\ 3i & 1 \end{bmatrix}\)",
    r"\(\ldots\)",
    r"\(B^{2021} = \begin{bmatrix} 1 & 0 \\ 2021i & 1 \end{bmatrix}\)",
    r"inverse of \(P = (P^{-1}) = (B^{2021})^{-1} = \begin{pmatrix} 1 & 0 \\ -2021i & 1 \end{pmatrix}\)"))

at(13)

q(19, "Sets",
  p(r"If the truth value of the Boolean expression \(((p \vee q) \wedge (q \to r) \wedge (\sim r)) \to (p \wedge q)\) is false, then the truth value of the statements p, q, r respectively can be :"),
  opts("T F T", "T F F", "F F T", "F T F"),
  ["B"],
  p(r"<table><tr><th>\(p\)</th><th>\(q\)</th><th>\(r\)</th><th>\(p \vee q\)</th><th>\(q \to r\)</th><th>\(\sim r\)</th><th>\((p \vee q) \wedge (q \to r) \wedge \sim r\)</th><th>\(p \wedge q\)</th><th>\(((p \vee q) \wedge (q \to r) \wedge \sim r) \to p \wedge q\)</th></tr>"
    "<tr><td>T</td><td>T</td><td>T</td><td>T</td><td>T</td><td>F</td><td>F</td><td>T</td><td>T</td></tr>"
    "<tr><td>T</td><td>T</td><td>F</td><td>T</td><td>F</td><td>T</td><td>F</td><td>T</td><td>T</td></tr>"
    "<tr><td>T</td><td>F</td><td>T</td><td>T</td><td>T</td><td>F</td><td>F</td><td>F</td><td>T</td></tr>"
    "<tr><td>T</td><td>F</td><td>F</td><td>T</td><td>T</td><td>T</td><td>T</td><td>F</td><td>F</td></tr>"
    "<tr><td>F</td><td>T</td><td>T</td><td>T</td><td>T</td><td>F</td><td>F</td><td>F</td><td>T</td></tr>"
    "<tr><td>F</td><td>T</td><td>F</td><td>T</td><td>F</td><td>T</td><td>F</td><td>F</td><td>T</td></tr>"
    "<tr><td>F</td><td>F</td><td>T</td><td>F</td><td>T</td><td>F</td><td>F</td><td>F</td><td>T</td></tr>"
    "<tr><td>F</td><td>F</td><td>F</td><td>F</td><td>T</td><td>T</td><td>F</td><td>F</td><td>T</td></tr></table>"))

q(20, "Differential Equations",
  p(r"Let \(y = y(x)\) be a solution curve of the differential equation \((y + 1)\tan^2 x\,dx + \tan x\,dy + y\,dx = 0\), \(x \in \left(0, \frac{\pi}{2}\right)\). If \(\lim_{x \to 0^+} xy(x) = 1\), then the value of \(y\left(\frac{\pi}{4}\right)\) is :"),
  opts(r"\(\frac{\pi}{4} + 1\)", r"\(\frac{\pi}{4} - 1\)", r"\(\frac{\pi}{4}\)", r"\(-\frac{\pi}{4}\)"),
  ["C"],
  p(r"\(\frac{dy}{dx} + (1 + y)\tan x = -y\cot x\)",
    r"\(\frac{dy}{dx} + y(\tan x + \cot x) = -\tan x\)",
    r"I.F. \(= e^{\int(\tan x + \cot x)dx}\)",
    r"\(= e^{\int\frac{\tan^2 x + 1}{\tan x}dx}\)",
    r"\(= \tan x\)",
    r"\(y\cdot\tan x = \int -\tan^2 x\,dx + c\)",
    r"\(y\cdot\tan x = \int(1 - \sec^2 x)\,dx + c\)",
    r"\(y\cdot\tan x = x - \tan x + c\)",
    r"\(\lim_{x \to 0^+} xy = 1 \Rightarrow \lim_{x \to 0^+}\left(\frac{x}{\tan x}\right)(x - \tan x + c) = 1 \Rightarrow 1(0 - 0 + c) = 1 \Rightarrow c = 1\)",
    r"Then the function is \(y\cdot\tan x = x - \tan x + 1\)",
    r"\(y\left(\frac{\pi}{4}\right) \Rightarrow y \cdot 1 = \frac{\pi}{4} - 1 + 1\) \(\quad y = \frac{\pi}{4}\)"))

at(14)

q(21, "Application of Derivatives",
  p(r"A wire of length 36m is cut into two pieces, one of the pieces is bent to form a square and the other is bent to form a circle, If the sum of the areas of the two figures is minimum, and the circumference of the circle is k (meter), then \(\left(\frac{4}{\pi} + 1\right)k\) is equal to ________."),
  [],
  {"value": 36, "tolerance": 0},
  p(img(21, 14, (165, 600, 540, 765), "A square of side x on the left and a circle of radius y on the right"),
    r"\(4x + 2\pi y = 36\) (given)",
    r"Area \(= x^2 + \pi y^2\)",
    r"\(A = x^2 + \frac{1}{\pi}(18 - 2x)^2\)",
    r"\(\frac{dA}{dx} = 2x + \frac{2}{\pi}(18 - 2x)(-2)\)",
    r"\(\frac{dA}{dx} = \frac{2\pi x + (36 - 4x)(-2)}{\pi}\)",
    r"\(\frac{dA}{dx} = 0 \Rightarrow 2\pi x - 72 + 8x = 0 \Rightarrow x = \frac{36}{\pi + 4} \Rightarrow \frac{d^2 A}{dx^2} \gt 0\)",
    r"\(\Rightarrow y = \frac{18}{\pi + 4}\)",
    r"K[circumference of circle] \(= 2\pi y \Rightarrow K = \frac{36\pi}{(\pi + 4)}\)",
    r"Value of \(\left(\frac{4 + \pi}{\pi}\right) \times k = 36\)"),
  note=NUM_NOTE.format(n=1))

at(15)

q(22, "Continuity and Differentiability",
  p(r"Let \(a, b \in R, b \ne 0\). Define a function \(f(x) = \begin{cases} a\sin\frac{\pi}{2}(x - 1), & \text{for } x \le 0 \\ \frac{\tan 2x - \sin 2x}{bx^3}, & \text{for } x \gt 0. \end{cases}\)",
    r"If f is continuous at \(x = 0\), then \(10 - ab\) is equal to ......."),
  [],
  {"value": 14, "tolerance": 0},
  p(r"If function is continuous at \(x = 0\) then,",
    r"L.H.L. = R.H.L. = f(0)",
    r"L.H.L. \(= -a\)",
    r"R.H.L. \(= \lim_{x \to 0}\frac{\tan 2x - \sin 2x}{bx^3}\)",
    r"\(\therefore\ \sin x = x - \frac{x^3}{3!} + \frac{x^5}{5!} + \ldots\ldots\)",
    r"\(\tan x = x + \frac{x^3}{3} + \frac{2x^5}{15} + \ldots\ldots\)",
    r"\(= \lim_{x \to 0^+}\frac{\frac{(2x)^3}{3} + \frac{(2x)^3}{6}}{bx^3} = \frac{\frac{8}{3} + \frac{8}{6}}{b} = \frac{4}{b}\)",
    r"\(f(0) = a\sin\left[\frac{\pi}{2}(0 - 1)\right] = a\sin\left(-\frac{\pi}{2}\right) = -a\)",
    r"\(\Rightarrow\) L.H.L. = R.H.L. = f(0) \(\Rightarrow \frac{4}{b} = -a \Rightarrow -ab = 4 \Rightarrow 10 - ab = 14\)"),
  note=NUM_NOTE.format(n=2))

q(23, "Application of Integrals",
  p(r"The area of the region \(S = \{(x, y) : 3x^2 \le 4y \le 6x + 24\}\) is ..........."),
  [],
  {"value": 27, "tolerance": 0},
  p(r"\(S = \{(x, y) : 3x^2 \le 4y \le 6x + 24\}\)",
    r"\(y = \frac{3x^2}{4}\) \(\quad 4y = 6x + 24\)",
    r"area of the region",
    img(23, 15, (170, 1165, 540, 1390), "The parabola y = 3x squared / 4 opening upward from the origin and the straight line 4y = 6x + 24 rising to the right; the region between them is shaded, between the dashed vertical lines x = -2 and x = 4"),
    r"\(A = \int_{-2}^{4}\left(\frac{6x + 24}{4} - \frac{3x^2}{4}\right)dx\)",
    r"\(A = \left(\frac{3}{4}x^2 + 6x - \frac{x^3}{4}\right)_{-2}^{4}\)",
    r"\(A = 20 - (-7) = 27\) square unit"),
  note=NUM_NOTE.format(n=3))

at(16)

q(24, "Complex Numbers and Quadratic Equations",
  p(r"The sum of all integral values of k (\(k \ne 0\)) for which the equation \(\frac{2}{x - 1} - \frac{1}{x - 2} = \frac{2}{k}\) in x has no real roots, is"),
  [],
  {"value": 66, "tolerance": 0},
  p(r"\(\frac{2}{x - 1} - \frac{1}{x - 2} = \frac{2}{k} \Rightarrow \frac{2x - 4 - x + 1}{(x - 1)(x - 2)} = \frac{2}{k} \Rightarrow 2x^2 - (6 + k)x + 3k + 4 = 0\)",
    r"for no real roots \(D \lt 0\)",
    r"\(\Rightarrow (6 + k)^2 - 8(3k + 4) \lt 0 \Rightarrow k^2 + 12k + 36 - 24k - 32 \lt 0 \Rightarrow (k - 6)^2 - 32 \lt 0\)",
    r"Integral value of \(k = 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11\)",
    r"Sum \(= 66\)"),
  note=NUM_NOTE.format(n=4))

q(25, "Three Dimensional Geometry",
  p(r"Let the line L be the projection of the line \(\frac{x - 1}{2} = \frac{y - 3}{1} = \frac{z - 4}{2}\) in the plane \(x - 2y - z = 3\). If d is the distance of the point (0, 0, 6) from L, then \(d^2\) is equal to ......."),
  [],
  {"value": 26, "tolerance": 0},
  p(r"Any point on the line \(P(2r + 1, r + 3, 2r + 4)\)",
    r"foot of perpendicular on the plane",
    r"\(\frac{x - (2r + 1)}{1} = \frac{y - (r + 3)}{-2} = \frac{z - (2r + 4)}{-1} = \frac{r + 6}{3}\)",
    r"\(\Rightarrow x = \frac{7r + 9}{3};\ y = \frac{r - 3}{3};\ z = \frac{5r + 6}{3}\)",
    r"\(\Rightarrow\) Projection line L : \(\frac{x - 3}{7} = \frac{y + 1}{1} = \frac{z - 2}{5}\) ......(i)",
    img(25, 16, (230, 1090, 600, 1330), "The point A(0, 0, 6) at the top joined by a vertical segment to the horizontal line L below it, meeting L at the point C(7 lambda + 3, lambda - 1, 5 lambda + 2)"),
    r"Direction ratio of AC are \(7\lambda + 3,\ \lambda - 1,\ 5\lambda - 4\)",
    r"Now AC is perpendicular to the projection line (i) So, \(\lambda = 0 \Rightarrow C(3, -1, 2) \Rightarrow d^2 = AC^2 = 26\)"),
  note=NUM_NOTE.format(n=5))

at(17)

q(26, "Permutations and Combinations",
  p(r"The number of three-digit even numbers, formed by the digits 0, 1, 3, 4, 6, 7 if the repetition of digits is not allowed, is ......"),
  [],
  {"value": 52, "tolerance": 0},
  p(r"0, 1, 3, 4, 6, 7",
    r"The number of three-digit even numbers ending with \(0 = 5 \times 4 = 20\)",
    r"The number of three-digit even numbers ending with \(4 = 4 \times 4 = 16\)",
    r"The number of three-digit even numbers ending with \(6 = 4 \times 4 = 16\)",
    r"Total three digits even numbers \(= 20 + 16 + 16 = 52\)"),
  note=NUM_NOTE.format(n=6))

q(27, "Application of Derivatives",
  p(r"If \(y = y(x)\) is an implicit function of x such that \(\log_e(x + y) = 4xy\), then \(\frac{d^2 y}{dx^2}\) at \(x = 0\) is equal to"),
  [],
  {"value": 40, "tolerance": 0},
  p(r"when \(x = 0\) then \(y = 1\)",
    r"\(\ell n(x + y) = 4xy\)",
    r"\(\Rightarrow x + y = e^{4xy}\)",
    r"Now differentiate",
    r"\(\Rightarrow 1 + y' = e^{4xy}(4y + 4xy')\) ........ (i)",
    r"at \((0, 1) \Rightarrow y'(0) + 1 = 4 \Rightarrow y'(0) = 3\)",
    r"Now, again differentiate equation (i)",
    r"\(\Rightarrow y'' = e^{4xy}(4y + 4xy')^2 + e^{4xy}(4y' + 4y' + 4xy'')\)",
    r"at \((0, 1)\)",
    r"\(\Rightarrow y''(0) = 1(4 \times 1 + 0)^2 + 1(4 \times 3 + 4 \times 3 + 0)\)",
    r"\(\Rightarrow y''(0) = 16 + 24 = 40\)",
    r"\(\Rightarrow y''(0) = 40\)"),
  note=NUM_NOTE.format(n=7))

q(28, "Complex Numbers and Quadratic Equations",
  p(r"Let \(z = \frac{1 - i\sqrt{3}}{2}\), \(i = \sqrt{-1}\). Then the value of \(21 + \left(z + \frac{1}{z}\right)^3 + \left(z^2 + \frac{1}{z^2}\right)^3 + \left(z^3 + \frac{1}{z^3}\right)^3 + \ldots + \left(z^{21} + \frac{1}{z^{21}}\right)^3\) is ........"),
  [],
  {"value": 13, "tolerance": 0},
  p(r"\(z = -\omega\)",
    r"Let \(k = \left(z + \frac{1}{z}\right)^3 + \left(z^2 + \frac{1}{z^2}\right)^3 + \left(z^3 + \frac{1}{z^3}\right)^3 + \ldots + \left(z^{21} + \frac{1}{z^{21}}\right)^3\)",
    r"\(k = \left(-\omega - \frac{1}{\omega}\right)^3 + \left(\omega^2 + \frac{1}{\omega^2}\right)^3 + \left(-\omega^3 - \frac{1}{\omega^3}\right)^3 + \ldots + \left(-\omega^{21} - \frac{1}{\omega^{21}}\right)^3\)",
    r"\(k = -8\)",
    r"\(\Rightarrow 21 + k = 21 - 8\)",
    r"\(= 13\)"),
  note=NUM_NOTE.format(n=8))

at(18)

q(29, "Permutations and Combinations",
  p(r"If \({}^1P_1 + 2 \cdot {}^2P_2 + 3 \cdot {}^3P_3 + \ldots + 15 \cdot {}^{15}P_{15} = {}^qP_r - s\), \(0 \le s \le 1\), then \({}^{q+s}C_{r-s}\) is equal to ......"),
  [],
  {"value": 136, "tolerance": 0},
  p(r"\({}^1P_1 + 2 \cdot {}^2P_2 + 3 \cdot {}^3P_3 + \ldots + 15 \cdot {}^{15}P_{15}\)",
    r"\(= 1! + 2 \cdot 2! + 3 \cdot 3! + \ldots + 15 \cdot 15!\) \(= 1! + (3! - 2!) + (4! - 3!) + \ldots + (16! - 15!)\)",
    r"\(= 16! - 1! = {}^qP_r - s \Rightarrow q = r = 16\) and \(s = 1\)",
    r"So, \({}^{q+s}C_{r-s} = {}^{17}C_{15} = \frac{17 \times 16}{2} = 136\)"),
  note=NUM_NOTE.format(n=9))

q(30, "Conic Sections",
  p(r"The locus of a point, which moves such that the sum of squares of its distance from the points (0, 0), (1, 0), (0, 1), (1, 1) is 18 units, is a circle of diameter d. Then \(d^2\) is equal to ....."),
  [],
  {"value": 16, "tolerance": 0},
  p(r"Let \(P(x, y)\)",
    r"\(x^2 + y^2 + (x - 0)^2 + (y - 1)^2 + (x - 1)^2 + (y - 0)^2 + (x - 1)^2 + (y - 1)^2 = 18\)",
    r"\(4x^2 + 4y^2 - 4x - 4y + 4 = 18\)",
    r"\(x^2 + y^2 - x - y - \frac{14}{4} = 0\)",
    r"Centre \(\left(\frac{1}{2}, \frac{1}{2}\right)\) \(\quad r = \sqrt{\frac{1}{4} + \frac{1}{4} + \frac{14}{4}} = 2\)",
    r"\(d = 2r = 2 \times 2 = 4\)",
    r"So, \(d^2 = 16\)"),
  note=NUM_NOTE.format(n=10))

paper.save()
