"""25 Jul 2021 Shift 2, Physics (Q1-Q30), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2021-07-25-s2-phy")
q, img, at = paper.q, paper.img, paper.at

NUM = "The PDF numbers the numerical-value section 1 to 10 again, repeating the numbers of the single-choice section; it is numbered 21 to 30 here."

at(2)

q(1, "Thermodynamics",
  p(r"A heat engine has an efficiency of \(\frac{1}{6}\). When the temperature of sink is reduced by 62&deg;C, its efficiency get doubled. The temperature of the source is :"),
  opts(r"99&deg;C", r"124&deg;C", r"62&deg;C", r"37&deg;C"),
  ["A"],
  p(r"\(\eta = \left(1 - \frac{T_2}{T_1}\right)\)",
    r"\(\frac{T_2}{T_1} = 1 - \eta = 1 - \frac{1}{6}\) .....(1)",
    r"\(\frac{T_2 - 62}{T_1} = 1 - \frac{1}{3}\) .....(2)",
    r"Equation \(\frac{(1)}{(2)}\) :",
    r"\(\Rightarrow \frac{T_2}{T_2 - 62} = \frac{5}{6} \times \frac{3}{2} = \frac{5}{4}\)",
    r"\(\Rightarrow T_2 = 5 \times 62\)",
    "From eq. (1)",
    r"\(T_1 = \frac{T_2}{1 - \eta} = \frac{5 \times 62}{1 - \frac{1}{6}} = 5 \times 62 \times \frac{6}{5} = 372\) K ; \(T_1 = 372 - 273 = 99^\circ\)C"))

q(2, "Gravitation",
  p(r"Consider a planet in some solar system which has a mass double the mass of earth and density equal to the average density of earth. If the weight of an object on earth is W, the weight of the same object on that planet will be:"),
  opts("2 W", r"\(\sqrt{2}\) W", "W", r"\(2^{\frac{1}{3}}\) W"),
  ["D"],
  p(r"\(2M_E = M_P\)",
    r"\(2\rho \times \frac{4}{3}\pi R_E^3 = \rho \times \frac{4}{3}\pi R_P^3\) (same density)",
    r"\(R_P = 2^{1/3} R_E\)",
    r"\(g_P = \frac{GM_P}{R_P^2}\) (acceleration due to gravity)",
    r"\(g_P = \frac{G 2M_E}{(2^{1/3}R_E)^2} = \frac{G 2M_E}{2^{2/3}R_E^2}\)",
    r"\(g_P = 2^{1/3} g_e\)",
    r"Weight on planet \(= 2^{1/3}\) weight on earth",
    r"\(W_P = 2^{1/3}\) W"))

at(3)

q(3, "Dual Nature of Radiation and Matter",
  p(r"An electron moving with speed v and a photon moving with speed c, have same D-Broglie wavelength. The ratio of kinetic energy of electron to that of photon is:"),
  opts(r"\(\frac{v}{3c}\)", r"\(\frac{3c}{v}\)", r"\(\frac{v}{2c}\)", r"\(\frac{2c}{v}\)"),
  ["C"],
  p(r"De-Broglie wavelength is given by \(\lambda = \frac{h}{p}\)",
    r"\(KE_{pn} = mc^2 = pc\) ...(1)",
    r"\(KE_e = \frac{1}{2}mv^2 = \frac{pv}{2}\) ...(2)",
    r"\(\frac{KE_e}{KE_{pn}} = \frac{pv/2}{pc} = \frac{v}{2c}\)"))

q(4, "Motion in a Plane",
  p(r"Two vectors \(\vec{X}\) and \(\vec{Y}\) have equal magnitude. The magnitude of \((\vec{X} - \vec{Y})\) is n times the magnitude of \((\vec{X} + \vec{Y})\). The angle between \(\vec{X}\) and \(\vec{Y}\) is:"),
  opts(r"\(\cos^{-1}\left(\frac{n^2 + 1}{-n^2 - 1}\right)\)",
       r"\(\cos^{-1}\left(\frac{n^2 - 1}{-n^2 - 1}\right)\)",
       r"\(\cos^{-1}\left(\frac{-n^2 - 1}{n^2 - 1}\right)\)",
       r"\(\cos^{-1}\left(\frac{n^2 + 1}{n^2 - 1}\right)\)"),
  ["B"],
  p(r"\(|\vec{X} - \vec{Y}| = n|\vec{X} + \vec{Y}|\)",
    r"\(|\vec{X}|^2 + |\vec{Y}|^2 - 2|\vec{X}||\vec{Y}|\cos\theta = n^2\left[|\vec{X}|^2 + |\vec{Y}|^2 + 2|\vec{X}||\vec{Y}|\cos\theta\right]\)",
    r"As \(|\vec{X}| = |\vec{Y}|\)",
    r"\(2|\vec{X}|^2 - 2|\vec{X}|^2\cos\theta = 2n^2|\vec{X}|^2 + 2n^2|\vec{X}|^2\cos\theta\)",
    r"\(1 - \cos\theta = n^2 + n^2\cos\theta\)",
    r"\(\cos\theta = \frac{1 - n^2}{1 + n^2}\)",
    r"\(\theta = \cos^{-1}\frac{1 - n^2}{1 + n^2}\)"))

at(4)

q(5, "Electric Charges and Fields",
  p(r"Two ideal electric dipoles A and B, having their dipole moment \(p_1\) and \(p_2\) respectively are placed on a plane with their centres at O as shown in the figure. At point C on the axis of dipole A, the resultant electric field is making an angle of 37&deg; with the axis.",
    r"The ratio of the dipole moment of A and B, \(\frac{P_1}{P_2}\) is : (take \(\sin 37^\circ = \frac{3}{5}\))",
    img(5, 4, (425, 830, 765, 972), "dipole A lies along a horizontal axis through O with its minus end on the left (near the label A) and its plus end on the right, and point C is far to the right on this axis; dipole B lies along the vertical line through O with its minus end at the top and its plus end at the bottom")),
  opts(r"\(\frac{3}{2}\)", r"\(\frac{2}{3}\)", r"\(\frac{3}{8}\)", r"\(\frac{4}{3}\)"),
  ["B"],
  p(img(5, 4, (190, 1125, 735, 1395), "dipole P1 along the horizontal axis (minus on the left, plus to the right of the centre) and dipole P2 along the vertical (minus at the top, plus at the bottom); at the point S on the axis, a distance r from the centre, the resultant field E points up and to the right making 37 degrees with the axis"),
    r"Electric field due to \(\vec{P}_1\) at axis point S",
    r"\(E_{axis} = \frac{2KP_1}{r^3}\)",
    r"\(\Rightarrow E\cos 37^\circ = \frac{2KP_1}{r^3}\) ...(1)",
    r"Electric field due to \(\vec{P}_2\) at perpendicular bisector at point S.",
    r"\(E_{\perp} = \frac{KP_2}{r^3}\)",
    r"\(\Rightarrow E\sin 37^\circ = \frac{KP_2}{r^3}\) ....(2)",
    r"\(\therefore \frac{\frac{2KP_1}{r^3}}{\frac{KP_2}{r^3}} = \frac{E\cos 37^\circ}{E\sin 37^\circ} \Rightarrow \frac{2P_1}{P_2} = \frac{4}{3} \Rightarrow \frac{P_1}{P_2} = \frac{2}{3}\)"))

at(5)

q(6, "Ray Optics and Optical Instruments",
  p(r"A prism of refractive index \(\mu\) and angle of prism A is placed in the position of minimum angle of deviation. If minimum angle of deviation is also A, then in terms of refractive index value of A is:"),
  opts(r"\(\sin^{-1}\left(\sqrt{\frac{\mu - 1}{2}}\right)\)", r"\(\sin^{-1}\left(\frac{\mu}{2}\right)\)",
       r"\(\cos^{-1}\left(\frac{\mu}{2}\right)\)", r"\(2\cos^{-1}\left(\frac{\mu}{2}\right)\)"),
  ["D"],
  p(r"\(\mu = \frac{\sin\left(\frac{A + \delta_m}{2}\right)}{\sin\left(\frac{A}{2}\right)}\)",
    r"\(\mu = \frac{\sin A}{\sin A/2}\)",
    r"\(\mu = 2\cos\frac{A}{2}\)",
    r"\(A = 2\cos^{-1}\left(\frac{\mu}{2}\right)\)"))

at(6)

q(7, "Mechanical Properties of Fluids",
  p(r"Two spherical soap bubbles of radii \(r_1\) and \(r_2\) in vacuum combine under isothermal conditions. The resulting bubble has a radius equal to:"),
  opts(r"\(\frac{r_1 + r_2}{2}\)", r"\(\sqrt{r_1 r_2}\)", r"\(\sqrt{r_1^2 + r_2^2}\)", r"\(\frac{r_1 r_2}{r_1 + r_2}\)"),
  ["C"],
  p(img(7, 6, (165, 415, 895, 620), "two soap bubbles of radii r1 and r2 combining (plus sign between them) into one larger bubble of radius r"),
    "By surface energy conservation",
    r"\(\sigma A_1 + \sigma A_2 = \sigma A\)",
    r"\(\sigma[2 \times 4\pi r_1^2] + \sigma[2 \times 4\pi r_2^2] = \sigma[2 \times 4\pi r^2]\)",
    r"\(r_1^2 + r_2^2 = r^2\)",
    r"\(r = \sqrt{r_1^2 + r_2^2}\)"))

q(8, "Current Electricity",
  p(r"The given potentiometer has its wire of resistance 10 \(\Omega\). When the sliding contact is in the middle of the potentiometer wire, the potential drop across 2 \(\Omega\) resistor is:",
    img(8, 6, (455, 1030, 740, 1225), "a 20 V battery connected across the ends A and B of the potentiometer wire; the sliding contact on the wire is joined through a 2 ohm resistor back to end A")),
  opts(r"\(\frac{40}{9}\) V", "5 V", r"\(\frac{40}{11}\) V", "10 V"),
  ["A"],
  p(img(8, 7, (165, 145, 880, 385), "left: the 20 V battery across A to B, with the wire split by the contact D into two 5 ohm halves and the 2 ohm resistor joined from A to D; right: the equivalent circuit with 10/7 ohm (the 2 ohm in parallel with the 5 ohm half) in series with the other 5 ohm across the 20 V"),
    r"\(V_{2\Omega} = \frac{20}{\frac{10}{7} + 5} \times \frac{10}{7}\)",
    r"\(V_{2\Omega} = \frac{40}{9}\) V"))

at(7)

q(9, "Ray Optics and Optical Instruments",
  p(r"A ray of light entering from air into a denser medium of refractive index \(\frac{4}{3}\), as shown in figure. The light ray suffers total internal reflection at the adjacent surface as shown. The maximum value of angle \(\theta\) should be equal to:",
    img(9, 7, (505, 735, 690, 925), "a block of refractive index 4/3 with a ray entering the top face at angle theta to the normal, refracting at angle theta', then striking the left vertical face at angle theta'' and reflecting totally")),
  opts(r"\(\sin^{-1}\frac{\sqrt{5}}{4}\)", r"\(\sin^{-1}\frac{\sqrt{7}}{4}\)", r"\(\sin^{-1}\frac{\sqrt{7}}{3}\)", r"\(\sin^{-1}\frac{\sqrt{5}}{3}\)"),
  ["C"],
  p(r"\(1 \times \sin\theta = \frac{4}{3}\sin(90 - C)\)",
    r"\(\sin\theta = \frac{4}{3}\cos C\)",
    r"but \(\sin C = \frac{1}{\mu} = \frac{5}{4}\)",
    r"\(\cos C = \frac{\sqrt{7}}{4}\)",
    r"\(\sin\theta = \frac{4}{3} \times \frac{\sqrt{7}}{4} = \frac{\sqrt{7}}{3}\)",
    r"For T.I.R. \(\sin\theta \le \frac{\sqrt{7}}{3}\) ; \(\theta = \sin^{-1}\frac{\sqrt{7}}{3}\)"),
  note=r"The working prints \(\sin C = \frac{1}{\mu} = \frac{5}{4}\); it is \(\frac{3}{4}\) (the next line, \(\cos C = \frac{\sqrt{7}}{4}\), uses \(\frac{3}{4}\)). The answer is unaffected. Kept as printed.")

at(8)

q(10, "Electrostatic Potential and Capacitance",
  p(r"If \(q_f\) is the free charge on the capacitor plates and \(q_b\) is the bound charge on the dielectric slab of dielectric constant k placed between the capacitor plates, then bound charge \(q_b\) can be expressed as:"),
  opts(r"\(q_b = q_f\left(1 + \frac{1}{k}\right)\)", r"\(q_b = q_f\left(1 - \frac{1}{\sqrt{k}}\right)\)",
       r"\(q_b = q_f\left(1 + \frac{1}{\sqrt{k}}\right)\)", r"\(q_b = q_f\left(1 - \frac{1}{k}\right)\)"),
  ["D"],
  p(r"\(\sigma_b = \sigma_f\left(1 - \frac{1}{K}\right)\)",
    r"\(q_b = q_f\left(1 - \frac{1}{k}\right)\)"))

q(11, "Motion in a Straight Line",
  p(r"The relation between time t and distance x for a moving body is given as \(t = mx^2 + nx\), where m and n are constants. The retardation of the motion is: (Where v stands for velocity)"),
  opts(r"\(2mnv^3\)", r"\(2nv^3\)", r"\(2mv^3\)", r"\(2n^2v^3\)"),
  ["C"],
  p(r"\(t = mx^2 + nx\)",
    "Differentiating w.r.t. t",
    r"\(1 = 2mxv + nv\)",
    r"\(1 = v(2mx + n)\)",
    "Again differentiating w.r.t. t",
    r"\(\frac{dv}{dt} \times (2mx + n) + 2mv^2 = 0\) ; \(a = -2mv^3\)"))

q(12, "Motion in a Straight Line",
  p(r"The instantaneous velocity of a particle moving in a straight line is given as \(v = \alpha t + \beta t^2\), where \(\alpha\) and \(\beta\) are constants. The distance travelled by the particle between 1 s and 2 s is:"),
  opts(r"\(\frac{\alpha}{2} + \frac{\beta}{3}\)", r"\(\frac{3}{2}\alpha + \frac{7}{3}\beta\)", r"\(\frac{3}{2}\alpha + \frac{7}{2}\beta\)", r"\(3\alpha + 7\beta\)"),
  ["B"],
  p(r"\(dx = v\,dt\)",
    r"\(x = \int_1^2 \alpha t\,dt + \int_1^2 \beta t^2\,dt\)",
    r"\(x = \left[\frac{\alpha t^2}{2}\right]_1^2 + \left[\frac{\beta t^3}{3}\right]_1^2\) ; \(x = \frac{3}{2}\alpha + \frac{7}{3}\beta\)"))

at(9)

q(13, "Units and Measurement",
  p(r"The force is given in terms of time t and displacement x by the equation",
    r"\(F = A\cos Bx + C\sin Dt\)",
    r"The dimensional formula of \(\frac{AD}{B}\) is:"),
  opts(r"\([M L^2 T^{-3}]\)", r"\([M^2 L^2 T^{-3}]\)", r"\([M^0 L T^{-1}]\)", r"\([M^1 L^1 T^{-2}]\)"),
  ["A"],
  p(r"Dimension of \(A = MLT^{-2}\), \(B = L^{-1}\), \(D = T^{-1}\)",
    r"Dimension \(= \frac{AD}{B} = \frac{MLT^{-2}T^{-1}}{L^{-1}} = ML^2T^{-3}\)"))

q(14, "Moving Charges and Magnetism",
  p("Two ions having same mass have charge in the ratio 1 : 2. They are projected normally in a uniform magnetic field with their speeds in the ratio 2 : 3. The ratio of the radii of their circular trajectories is:"),
  opts("1 : 4", "2 : 3", "4 : 3", "3 : 1"),
  ["C"],
  p(r"Given \(\frac{Q_1}{Q_2} = \frac{1}{2}\) &amp; \(\frac{V_1}{V_2} = \frac{2}{3}\)",
    r"\(R = \frac{mv}{qB}\) ; \(\frac{R_1}{R_2} = \frac{V_1}{V_2} \times \frac{Q_2}{Q_1} = \frac{2}{3} \times \frac{2}{1} = \frac{4}{3}\)"))

q(15, "Current Electricity",
  p(r"In the given potentiometer circuit arrangement, the balancing length AC is measured to be 250 cm. When the galvanometer connection is shifted from point (1) to point (2) in the given diagram, the balancing length becomes 400 cm. The ratio of the emf of two cells, \(\frac{\varepsilon_1}{\varepsilon_2}\) is:",
    img(15, 9, (485, 1065, 725, 1243), "a potentiometer wire AB with a key K, a battery V and a rheostat across it; a galvanometer G connects the sliding contact C to a switch with points (1) and (2), with cells of emf epsilon 1 and epsilon 2 joined between the common terminal and points (1) and (2)")),
  opts(r"\(\frac{4}{3}\)", r"\(\frac{5}{3}\)", r"\(\frac{8}{5}\)", r"\(\frac{3}{2}\)"),
  ["B"],
  p(r"\(\frac{\varepsilon_1}{\varepsilon_1 + \varepsilon_2} = \frac{\lambda \times 250}{\lambda \times 400}\)",
    r"\(8\varepsilon_1 = 5\varepsilon_1 + 5\varepsilon_2\)",
    r"\(3\varepsilon_1 = 5\varepsilon_2\)",
    r"\(\frac{\varepsilon_1}{\varepsilon_2} = \frac{5}{3}\)"))

at(10)

q(16, "Laws of Motion",
  p(r"A force \(\vec{F} = (40\hat{i} + 10\hat{j})\) N acts on a body of mass 5 kg. If the body starts from rest, its position vector \(\vec{r}\) at time t = 10 s, will be:"),
  opts(r"\((100\hat{i} + 100\hat{j})\) m", r"\((400\hat{i} + 400\hat{j})\) m", r"\((100\hat{i} + 400\hat{j})\)", r"\((400\hat{i} + 100\hat{j})\) m"),
  ["D"],
  p(r"\(\vec{a} = 8\hat{i} + 2\hat{j}\)",
    r"\(\vec{s} = \vec{u}t + \frac{1}{2}\vec{a}t^2\)",
    r"\(\vec{s} = \frac{1}{2}(8\hat{i} + 2\hat{j}) \times 100\)",
    r"\(\vec{s} = 400\hat{i} + 100\hat{j}\)"))

q(17, "Motion in a Straight Line",
  p("A balloon was moving upwards with a uniform velocity of 10 m/s. An object of finite mass is dropped from the balloon when it was at a height of 75 m from the ground level. The height of the balloon from the ground when object strikes the ground was around. (Take the value of g as 10 m/s<sup>2</sup>)"),
  opts("125 m", "200 m", "300 m", "250 m"),
  ["A"],
  p(img(17, 10, (590, 1118, 935, 1345), "a balloon moving up at v = 10 m/s at a height of 75 m above the ground, and the dropped object, which starts with the same upward velocity of 10 m/s and has acceleration g = 10 m/s squared downwards"),
    "For stone",
    r"\(75 = -10t + \frac{1}{2}gt^2\)",
    r"\(75 = -10t + 5t^2\)",
    r"\(t^2 - 2t - 15 = 0\)",
    r"\(t = 5\) sec.",
    "Height of balloon",
    r"\(H = vt + 75\)",
    r"\(H = 10 \times 5 + 75 = 125\) m."))

at(11)

q(18, "Dual Nature of Radiation and Matter",
  p(r"When radiation of wavelength \(\lambda\) is incident on a metallic surface, the stopping potential of ejected photoelectrons is 4.8 V. If the same surface is illuminated by radiation of double the previous wavelength, then the stopping potential becomes 1.6 V. The threshold wavelength of the metal is:"),
  opts(r"\(8\lambda\)", r"\(4\lambda\)", r"\(2\lambda\)", r"\(6\lambda\)"),
  ["B"],
  p(r"\(KE = h\nu - W\)",
    r"\(eV = \frac{hc}{\lambda} - W\)",
    "For first case",
    r"\(4.8 = \frac{hc}{\lambda_0} - W\) ...(i)",
    "For second case",
    r"\(1.6 = \frac{hc}{2\lambda_0} - W\) ...(ii)",
    "From equation (i) and (ii)",
    r"\(W = \frac{hc}{4\lambda_0}\)",
    r"For \(\lambda_{th}\)",
    r"\(W = \frac{hc}{\lambda_{th}}\)",
    r"\(\Rightarrow \frac{hc}{4\lambda_0} = \frac{hc}{\lambda_{th}} \Rightarrow \lambda_{th} = 4\lambda_0\)"),
  note=r"The question calls the first wavelength \(\lambda\); the working calls it \(\lambda_0\). The answer 4\(\lambda\) is the same. Kept as printed.")

q(19, "Alternating Current",
  p(r"A 10 \(\Omega\) resistance is connected across 220 V &ndash; 50 Hz AC supply. The time taken by the current to change from its maximum value to the rms value is:"),
  opts("3.0 ms", "1.5 ms", "4.5 ms", "2.5 ms"),
  ["D"],
  p(img(19, 12, (175, 165, 445, 435), "a phasor circle with the vertical axis V and horizontal axis T, centre O; the phasor of length 200 makes angle theta with the vertical, with its tip at height 200 over root 2, marked by a dashed horizontal line"),
    r"\(\omega = 2\pi f\)",
    r"\(= 100\pi\) rad/s.",
    r"\(V = V_0\sin\left(\omega t + \frac{\pi}{2}\right)\) ; \(\cos\omega t = \frac{1}{\sqrt{2}}\)",
    r"\(\omega t = \frac{\pi}{4}\) ; thus \(t = \frac{\pi/4}{100\pi} = \frac{1}{400}\) s \(= \frac{1000}{400}\) ms = 2.5 ms"))

at(12)

q(20, "Oscillations",
  p("In a simple harmonic oscillation, what fraction of total mechanical energy is in the form of kinetic energy, when the particle is midway between mean and extreme position."),
  opts(r"\(\frac{3}{4}\)", r"\(\frac{1}{4}\)", r"\(\frac{1}{2}\)", r"\(\frac{1}{3}\)"),
  ["A"],
  p(r"\(V_{A/2} = \omega\sqrt{A^2 - x^2}\)",
    r"\(= \omega\sqrt{A^2 - \left(\frac{A}{2}\right)^2} = \omega\left(\frac{\sqrt{3}}{2}A\right) = \frac{\sqrt{3}}{2}V_{max}\)",
    r"\(KE = \frac{1}{2}m\left(\frac{\sqrt{3}}{2}V_{max}\right)^2\)",
    r"\(TE = \frac{1}{2}m(V_{max})^2\)",
    r"\(\frac{KE}{TE} = \frac{3}{4}\) Ans."))

at(13)

q(21, "Kinetic Theory",
  p(r"A system consists of two types of gas molecules A and B having same number density \(2 \times 10^{25}\) /m<sup>3</sup>. The diameter of A and B are 10 &Aring; and 5 &Aring; respectively. They suffer collision at room temperature. The ratio of average distance covered by the molecule A to that of B between two successive collision is _____ \(\times 10^{-2}\)."),
  [], {"value": 25, "tolerance": 0},
  p(r"Mean free path \(= \frac{1}{\sqrt{2}d^2 n}\)",
    r"\(\frac{x_1}{x_2} = \left(\frac{d_2}{d_1}\right)^2\)",
    r"\(\left(\frac{1}{2}\right)^2 = 0.25 = 25 \times 10^{-2}\)"),
  note=NUM)

q(22, "Dual Nature of Radiation and Matter",
  p(r"A light beam of wavelength 500 nm is incident on a metal having work function of 1.25 eV, placed in a magnetic field of intensity B. The electrons emitted perpendicular to the magnetic field B, with maximum kinetic energy are bent into circular are of radius 30 cm. The value of B is _____ \(\times 10^{-7}\) T.",
    r"Given \(hc = 20 \times 10^{-26}\) J-m, mass of electron \(= 9 \times 10^{-31}\) kg"),
  [], {"value": 125, "tolerance": 0},
  p(r"\(\frac{hc}{\lambda} = \phi + KE_{max}\)",
    r"\(\frac{1240}{500} = 1.25 + KE_{max}\)",
    r"\(KE_{max} = 1.23\) eV",
    r"Now \(R = \frac{mv}{qB} = \frac{\sqrt{2mKE}}{qB}\)",
    r"\(B = \frac{\sqrt{2mKE}}{qR}\)",
    r"\(B = \frac{\sqrt{2 \times 9.1 \times 10^{-31} \times 1.23 \times 1.6 \times 10^{-19}}}{1.6 \times 10^{-19} \times 30 \times 10^{-2}}\)",
    r"\(B = 0.125 \times 10^{-4}\)",
    r"\(B = 125 \times 10^{-7}\)"),
  note=NUM + r" The working uses \(hc = 1240\) eV nm and a mass of \(9.1 \times 10^{-31}\) kg, not the values given; the answer 125 is unaffected.")

at(14)

q(23, "System of Particles and Rotational Motion",
  p(r"A solid disc of radius 20 cm and mass 10 kg is rotating with an angular velocity of 600 rpm, about an axis normal to its circular plane and passing through its centre of mass. The retarding torque required to bring the disc at rest in 10 s is _____\(\pi \times 10^{-1}\) Nm."),
  [], {"value": 4, "tolerance": 0},
  p(r"\(\omega = \frac{600 \times 2\pi}{60} = 20\pi\) rad/s",
    r"\(\omega_f = \omega_i + \alpha t\)",
    r"\(0 = 20\pi - \alpha(10)\)",
    r"\(\alpha = 2\pi\) rad/s<sup>2</sup>",
    r"\(\tau = I \times \alpha = \frac{mR^2}{2} \times 2\pi = \frac{10 \times 0.04}{2} \times 2\pi = 4 \times 10^{-1}\pi\)",
    r"\(x = 4\)"),
  note=NUM)

q(24, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p(r"In a semiconductor, the number density of intrinsic charge carriers at 27&deg;C is \(1.5 \times 10^{16}\)/m<sup>3</sup>. If the semiconductor is doped with impurity atom, the hole density increases to \(4.5 \times 10^{22}\)/m<sup>3</sup>. The electron density in the doped semiconductor is _____\(10^9\)/m<sup>3</sup>."),
  [], {"value": 5, "tolerance": 0},
  p("For a doped semi-conductor in thermal equilibrium",
    r"\(n_e n_h = n_i^2\)",
    r"\(\Rightarrow n_e = \frac{n_i^2}{n_h} = \frac{(1.5 \times 10^{16})^2}{4.5 \times 10^{22}} = 5 \times 10^9\) m<sup>&minus;3</sup>"),
  note=NUM)

at(15)

q(25, "Alternating Current",
  p(r"Two circuits are shown in the figure (a) and (b). At a frequency of _____ rad/s the average power dissipated in one cycle will be same in both the circuits.",
    img(25, 15, (338, 300, 855, 495), "figure (a): a 5 ohm resistor R connected to a 220 V AC source; figure (b): a 40 microfarad capacitor C, a 5 ohm resistor R and a 0.1 H inductor L in series, connected to a 220 V AC source")),
  [], {"value": 500, "tolerance": 0},
  p(r"\(P_1 = P_2\)",
    r"\(\left(\frac{V^2}{R}\right)_1 = \left(\frac{V^2}{Z}\right)_2 \Rightarrow R = Z\)",
    r"\(R = \sqrt{\left(\omega L - \frac{1}{\omega C}\right)^2 + R^2} \Rightarrow 5 = \sqrt{\left(\omega L - \frac{1}{\omega C}\right)^2 + R^2}\)",
    r"\(25 = \left[\omega(0.1) - \frac{1}{\omega(40 \times 10^{-6})}\right]^2 + 25\) ; \(\omega^2(0.1) = \frac{1}{40 \times 10^{-6}}\)",
    r"\(\omega^2 = \frac{1}{4} \times 10^6\) ; \(\omega = 500\)"),
  note=NUM)

q(26, "Current Electricity",
  p(r"A 16 \(\Omega\) wire is bend to from a square loop. A 9 V supply having internal resistance of 1 \(\Omega\) is connected across one of its sides. The potential drop across the diagonals of the square loop is _____ \(\times 10^{-1}\) V."),
  [], {"value": 45, "tolerance": 0},
  p(img(26, 15, (175, 1120, 550, 1390), "a square loop of four 4 ohm sides with corners A (bottom left) and B (top right); the 9 V cell with 1 ohm internal resistance is connected across the bottom side, the current i splitting at A into i1 along the bottom side and i2 up the left side"),
    r"\(V_{AB} = ??\)",
    r"\(R_{eq} = \frac{12 \times 4}{12 + 4} = 3\)",
    img(26, 16, (175, 205, 520, 390), "the loop replaced by a single 3 ohm resistor in series with the 9 V cell and its 1 ohm internal resistance, carrying current i"),
    r"\(i = \frac{9}{3 + 1} = \frac{9}{4}\) A",
    r"\(i_2 = \frac{r_2}{r_2 + r_1}i = \frac{1}{4} \times \frac{9}{4} = \frac{9}{16}\) ; \(V_{AB} = \frac{9}{2} = 4.5\) V"),
  note=NUM)

at(16)

q(27, "Nuclei",
  p(r"From the given data, the amount of energy required to break the nucleus of aluminium \(^{27}_{13}\mathrm{Al}\) is _____\(x \times 10^{-3}\) J.",
    "Mass of neutron = 1.00866 u",
    "Mass of proton = 1.00726 u",
    "Mass of Aluminium nucleus = 27.18846 u",
    "(Assume 1 u corresponds to x J of energy)",
    "(Round off to the nearest integer)"),
  [], {"value": 27, "tolerance": 0},
  p(r"Binding Energy \(= \Delta mC^2\)",
    r"\(\Delta m = [13 \times 1.00726 + 14 \times 1.00866 - 27.18846]\)",
    r"\(= 0.02716 = 27.16 \times 10^{-3}\) u \(\approx 27\) u",
    r"Binding Energy \(= 27 \times 10^{-3}\) J"),
  note=NUM)

at(17)

q(28, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p("A message signal of frequency 20 kHz and peak voltage of 20 volt is used to modulate a carrier wave of frequency 1 MHz and peak voltage of 20 volt. The modulation index will be _____."),
  [], {"value": 1, "tolerance": 0},
  p(r"\(\mu = \frac{A_m}{A_c} = \frac{20}{20} = 1\)"),
  note=NUM)

q(29, "Nuclei",
  p(r"The nuclear activity of a radioactive element becomes \(\left(\frac{1}{8}\right)^{th}\) of its initial value in 30 years. The half-life of radioactive element is _____ years."),
  [], {"value": 10, "tolerance": 0},
  p(r"\(A = A_0 e^{-\lambda t}\)",
    "For half life",
    r"\(A/2 = A e^{-\lambda t_{1/2}}\)",
    r"\(\frac{1}{2} = e^{-\lambda t_{1/2}}\) .....(1)",
    r"Given \(1/8 = e^{-\lambda 30}\) .....(2)",
    "Solving (1) and (2)",
    r"\(e^{-3\lambda t_{1/2}} = e^{-\lambda 30}\)",
    r"\(T_{1/2} = 10\) Yrs."),
  note=NUM)

q(30, "Work, Energy and Power",
  p(r"A force of \(F = (5y + 20)\ \hat{j}\) N acts on a particle. The work done by this force when the particle is moved from y = 10 m to y = 10 m is _______"),
  [], {"value": 450, "tolerance": 0},
  p(r"\(W = \int F\,dy\)",
    r"\(W = \int_0^{10}(5y + 20)\,dy = \left[\frac{5y^2}{2} + 20y\right]_0^{10} \Rightarrow \frac{5 \times 100}{2} + 200 = 450\) J"),
  status="NEEDS_REVIEW",
  note=NUM + " The question prints the limits as 'from y = 10 m to y = 10 m', which would give zero work; the working integrates from y = 0 to y = 10 m and gives 450 J. The limits look like a misprint (probably y = 0 to y = 10 m); the key 450 is kept.")

paper.save()
