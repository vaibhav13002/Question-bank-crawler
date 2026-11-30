"""JEE Advanced 2019 Paper 2, Physics (Q1 - Q18 as printed), from the official question paper; worked solutions from Resonance's official-paper solutions PDF (matched by content)."""
from transcribe.kit import Paper, opts, p

paper = Paper("2019-p2-phy")
q, img, at = paper.q, paper.img, paper.at

at(1)

q(1, "System of Particles and Rotational Motion",
  p(r"A thin and uniform rod of mass \(M\) and length \(L\) is held vertical on a floor with large friction. The rod is released from rest so that it falls by rotating about its contact-point with the floor without slipping. Which of the following statement(s) is/are correct, when the rod makes an angle \(60^\circ\) with vertical?",
    r"[\(g\) is the acceleration due to gravity]"),
  opts(r"The angular speed of the rod will be \(\sqrt{\frac{3g}{2L}}\)",
       r"The angular acceleration of the rod will be \(\frac{2g}{L}\)",
       r"The radial acceleration of the rod's center of mass will be \(\frac{3g}{4}\)",
       r"The normal reaction force from the floor on the rod will be \(\frac{Mg}{16}\)"),
  ["A", "C", "D"],
  p(img(1, 7, (165, 130, 450, 350), "the rod inclined at 60 degrees to the vertical, hinged at the floor point O, with its centre of mass at L/2 along the rod and the tangential and radial accelerations a_t = alpha L/2 and a_r marked", src="sol"),
    r"\(\Delta K + \Delta U = 0\)",
    r"\(\frac{1}{2}I_0\omega^2 = -\Delta U\)",
    r"\(\frac{1}{2}\frac{mL^2}{3}\omega^2 = -\left(-mg\frac{L}{4}\right)\)",
    r"\(\omega = \sqrt{\frac{3g}{2L}}\)",
    r"\(a_{radial} = \omega^2\frac{L}{2} = \frac{3g}{2L}\frac{L}{2} = \frac{3g}{4}\)",
    r"\(\tau = I_0\alpha\)",
    r"\(\alpha = \frac{mg\frac{L}{2}\sin 60^\circ}{m\frac{L^2}{3}} = \frac{3\sqrt{3}g}{4L}\)",
    r"\(a_v = \left(\alpha\frac{L}{2}\right)\sin 60^\circ + \omega^2\frac{L}{2}\cos 60^\circ\)",
    r"\(a_v = \frac{3\sqrt{3}g}{8}\frac{\sqrt{3}}{2} + \frac{3g}{8} = \frac{9g}{16} + \frac{6g}{16}\)",
    r"\(mg - N = ma_v \Rightarrow N = \frac{mg}{16}\)"),
  multi=True)

at(2)

q(2, "Laws of Motion",
  p(r"A block of mass \(2M\) is attached to a massless spring with spring-constant \(k\). This block is connected to two other blocks of masses \(M\) and \(2M\) using two massless pulleys and strings. The accelerations of the blocks are \(a_1, a_2\) and \(a_3\) as shown in the figure. The system is released from rest with the spring in its unstretched state. The maximum extension of the spring is \(x_0\). Which of the following option(s) is/are correct?",
    r"[\(g\) is the acceleration due to gravity. Neglect friction]",
    img(2, 2, (430, 300, 830, 630), "a block 2M on a table joined to a wall by a spring and, over a pulley at the table edge, to a second pulley carrying a block M and a block 2M; the accelerations a_1 (2M on the table), a_2 (M) and a_3 (the hanging 2M) are marked")),
  opts(r"\(x_0 = \frac{4Mg}{k}\)",
       r"When spring achieves an extension of \(\frac{x_0}{2}\) for the first time, the speed of the block connected to the spring is \(3g\sqrt{\frac{M}{5k}}\)",
       r"At an extension of \(\frac{x_0}{4}\) of the spring, the magnitude of acceleration of the block connected to the spring is \(\frac{3g}{10}\)",
       r"\(a_2 - a_1 = a_1 - a_3\)"),
  ["D"],
  p(img(2, 13, (170, 130, 545, 400), "the block 2M on the table with its spring, the two pulleys, and the hanging blocks M and 2M with accelerations a_1, a_2, a_3", src="sol"),
    r"\(2a_1 = a_2 + a_3\)",
    r"\(a_1 - a_3 = a_2 - a_1\)",
    "for other options use m equivalent",
    img(2, 13, (190, 560, 480, 765), "a pulley with masses m and 2m on its two sides, replaced by a single equivalent mass m_eq", src="sol"),
    r"\(\frac{T}{g'} = \frac{2(2m)(m)}{2m + m} = \frac{4m}{3}\)",
    r"\(\frac{2T}{g'} = \frac{8m}{3}\)",
    r"\(m_{eq} = \frac{4m(2m)}{m + 2m} = \frac{8m}{3}\)",
    img(2, 13, (170, 980, 470, 1115), "the block 2m on the table joined to the spring and, over a pulley, to a hanging mass 8m/3", src="sol"),
    r"\(\frac{1}{2}kx_0^2 = \frac{8mg}{3}x_0\)",
    r"\(x_0 = \frac{16mg}{3k}\)",
    r"\(V_{\frac{x_0}{2}} = v_{max} = \frac{x_0}{2}\omega = \frac{x_0}{2}\sqrt{\frac{k}{2m + \frac{8m}{3}}} = \frac{x_0}{2}\sqrt{\frac{3k}{14m}} = g\sqrt{\frac{32}{21k}}\)",
    r"\(a_{\frac{x_0}{4}} = \frac{x_0}{4}\omega^2 = \frac{x_0}{4}\frac{3k}{14m} = \frac{3kx_0}{42m} = \frac{8g}{21}\)"),
  multi=True)

at(3)

q(3, "Work, Energy and Power",
  p(r"A small particle of mass \(m\) moving inside a heavy, hollow and straight tube along the tube axis undergoes elastic collision at two ends. The tube has no friction and it is closed at one end by a flat surface while the other end is fitted with a heavy movable flat piston as shown in figure. When the distance of the piston from closed end is \(L = L_0\) the particle speed is \(v = v_0\). The piston is moved inward at a very low speed \(V\) such that \(V \ll \frac{dL}{L}v_0\), where \(dL\) is the infinitesimal displacement of the piston. Which of the following statement(s) is/are correct?",
    img(3, 3, (350, 350, 920, 455), "a horizontal tube closed at the left end with a particle moving right at speed v and a movable piston at the right end, a distance L from the closed end")),
  opts(r"The rate at which the particle strikes the piston is \(v/L\)",
       r"After each collision with the piston, the particle speed increases by \(2V\)",
       r"If the piston moves inward by \(dL\), the particle speed increases by \(2v\frac{dL}{L}\)",
       r"The particle's kinetic energy increases by a factor of 4 when the piston is moved inward from \(L_0\) to \(\frac{1}{2}L_0\)"),
  ["B", "D"],
  p(img(3, 15, (195, 165, 530, 400), "the particle moving right at v = v_0 with the piston moving left at V before the collision, and moving left at v_0 + 2V after it", src="sol"),
    r"Therefore change in speed \(= (2V + v_0 - v_0) = 2V\)",
    "In every collision it acquires 2V",
    img(3, 15, (190, 510, 455, 660), "the particle at speed v + dv moving left and the piston moving left at V, a distance x from the closed end", src="sol"),
    r"Rate at which the particle strike the piston \(= f = \frac{v}{2x}\)",
    r"If x = L then \(f = \frac{v}{2L}\)",
    r"Rate of change of speed of particle \(= \frac{dv}{dt} = f \times 2V\)",
    r"\(dv = \frac{v}{2x}2V\,dt\)",
    r"\(dv = \frac{v}{2x}2(-dx)\)",
    r"\(\int_{v_0}^{v}\frac{dv}{v} = \int_{\ell}^{x}\frac{-dx}{x}\)",
    r"\(\Rightarrow \ln\frac{v}{v_0} = -\ln\frac{x}{\ell}\)",
    r"\(\Rightarrow v = \frac{v_0\ell}{x}\)",
    r"When \(x = \frac{L_0}{2}\), then \(v = \frac{v_0L_0 \times 2}{L_0} = 2v_0\)",
    r"KE at \(x = \frac{L_0}{2} = K_f = \frac{1}{2} \times m \times 4v_0^2\)",
    r"KE at \(x = L_0 = K_i = \frac{1}{2}mv_0^2\)",
    r"\(\therefore\ \frac{K_f}{K_i} = 4\)"),
  multi=True)

at(4)

q(4, "Electric Charges and Fields",
  p(r"An electric dipole with dipole moment \(\frac{p_0}{\sqrt{2}}(\hat{i} + \hat{j})\) is held fixed at the origin \(O\) in the presence of an uniform electric field of magnitude \(E_0\). If the potential is constant on a circle of radius \(R\) centered at the origin as shown in figure, then the correct statement(s) is/are: (\(\epsilon_0\) is permittivity of free space. \(R \gg\) dipole size)",
    img(4, 4, (440, 250, 810, 625), "a circle of radius R centred at the origin O with x and y axes; points A (upper right) and B (upper left) on the circle, each at 45 degrees from the y axis")),
  opts(r"\(R = \left(\frac{p_0}{4\pi\epsilon_0 E_0}\right)^{1/3}\)",
       r"Total electric field at point A is \(\vec{E}_A = \sqrt{2}E_0(\hat{i} + \hat{j})\)",
       r"Total electric field at point B is \(\vec{E}_B = 0\)",
       r"The magnitude of total electric field on any two points of the circle will be same."),
  ["A", "C"],
  p(r"\(R \gg\) dipole size",
    "circle is equipotential",
    r"So, \(E_{net}\) should be \(\perp\) to surface so \(\frac{kp_0}{r^3} = E_0 \Rightarrow r = \left(\frac{kp_0}{E_0}\right)^{1/3}\)",
    "At point B net electric field will be zero.",
    r"\(E_B = 0\)",
    r"\((E_A)_{Net} = \frac{2kp_0}{r^3} + E_0 = 3E_0\)",
    r"Electric field at point A \(\vec{E}_A = \frac{3}{\sqrt{2}}E_0[\hat{i} + \hat{j}]\)",
    r"\((E_B)_{Net} = 0\)",
    img(4, 6, (310, 225, 620, 450), "the circle with the dipole field at B (kp_0/R^3 pointing down-left) cancelling E_0, and at A the field 2kp_0/R^3 + E_0 pointing up-right", src="sol")),
  multi=True)

q(5, "Thermodynamics",
  p(r"A mixture of ideal gas containing 5 moles of monatomic gas and 1 mole of rigid diatomic gas is initially at pressure \(P_0\), volume \(V_0\), and temperature \(T_0\). If the gas mixture is adiabatically compressed to a volume \(V_0/4\), then the correct statement(s) is/are,",
    r"(Given \(2^{1.2} = 2.3\); \(2^{3.2} = 9.2\); \(R\) is gas constant)"),
  opts(r"The work \(|W|\) done during the process is \(13RT_0\)",
       r"The average kinetic energy of the gas mixture after compression is in between \(18RT_0\) and \(19RT_0\)",
       r"The final pressure of the gas mixture after compression is in between \(9P_0\) and \(10P_0\)",
       "Adiabatic constant of the gas mixture is 1.6"),
  ["A", "C", "D"],
  p(r"\(\gamma_{mix} = \frac{n_1 C_{P_1} + n_2 C_{P_2}}{n_1 C_{V_1} + n_2 C_{V_2}} = \frac{8}{5}\)",
    r"\(W = \frac{P_1V_1 - P_2V_2}{\gamma - 1}\)",
    r"\(P_0V_0^{8/5} = P_2\left(\frac{V_0}{4}\right)^{8/5}\)",
    r"\(P_2 = 9.2P_0\)",
    r"\(W = \frac{P_0V_0 - 9.2P_0\frac{V_0}{4}}{3/5} = -13RT_0\)",
    r"\(\therefore\ |W| = 13RT_0\)",
    r"(B) \(T_1V_1^{\gamma - 1} = T_2V_2^{\gamma - 1}\)",
    r"\(T_2 = T_1(2)^{6/5} = 2.3T_0\)",
    r"Average kinetic energy of gas mixture \(= nC_{V_{mix}}T_2\)",
    r"\(= 23RT_0\)"),
  multi=True)

at(5)

q(6, "Ray Optics and Optical Instruments",
  p(r"Three glass cylinders of equal height \(H = 30\) cm and same refractive index \(n = 1.5\) are placed on a horizontal surface as shown in figure. Cylinder I has a flat top, cylinder II has a convex top and cylinder III has a concave top. The radii of curvature of the two curved tops are same (\(R = 3\) m). If \(H_1\), \(H_2\), and \(H_3\) are the apparent depths of a point \(X\) on the bottom of the three cylinders, respectively, the correct statement(s) is/are:",
    img(6, 5, (380, 290, 880, 570), "three glass cylinders of height H standing side by side: I with a flat top, II with a convex top, III with a concave top, each with a point X at the centre of its base")),
  opts(r"\(H_2 > H_1\)", r"\(H_3 > H_1\)", r"\(H_2 > H_3\)", r"0.8 cm \(\lt (H_2 - H_1) \lt\) 0.9 cm"),
  ["A", "C"],
  p(r"Case-I :",
    img(6, 10, (585, 640, 730, 775), "cylinder I with flat top, height H, refractive index n, point X at the bottom", src="sol"),
    r"\(H = 30\) cm, \(n = 3/2\)",
    r"\(H_1 = H/n \Rightarrow \frac{30 \times 2}{3} = 20\) cm",
    "Case-II :",
    img(6, 10, (590, 810, 735, 950), "cylinder II with a convex top of radius R, height H, refractive index n, point X at the bottom", src="sol"),
    r"\(R = 300\) cm",
    r"\(\frac{n_2}{v} - \frac{n_1}{u} = \frac{n_2 - n_1}{R}\)",
    r"\(\frac{1}{-H_2} - \frac{3}{-2 \times 30} = \frac{1 - \frac{3}{2}}{-300}\)",
    r"\(H_2 = \frac{600}{29} = 20.684\) cm",
    "Case-III :",
    img(6, 10, (590, 1035, 735, 1175), "cylinder III with a concave top of radius R, height H, refractive index n, point X at the bottom", src="sol"),
    r"\(\frac{n_2}{v} - \frac{n_1}{u} = \frac{n_2 - n_1}{R}\); \(\frac{1}{-H_3} - \frac{3}{-2 \times 30} = \frac{1 - \frac{3}{2}}{300}\)",
    r"\(H_3 = \frac{600}{31} = 19.354\) cm"),
  multi=True)

at(6)

q(7, "Wave Optics",
  p(r"In a Young's double slit experiment, the slit separation \(d\) is 0.3 mm and the screen distance \(D\) is 1 m. A parallel beam of light of wavelength 600 nm is incident on the slits at angle \(\alpha\) as shown in figure. On the screen, the point \(O\) is equidistant from the slits and distance \(PO\) is 11.0 mm. Which of the following statement(s) is/are correct?",
    img(7, 6, (360, 255, 880, 540), "a parallel beam falling on two slits a distance d apart at angle alpha to the axis, and the screen a distance D away with point P at height 11 mm above the axial point O")),
  opts(r"For \(\alpha = \frac{0.36}{\pi}\) degree, there will be destructive interference at point \(O\).",
       r"For \(\alpha = 0\), there will be constructive interference at point \(P\).",
       r"For \(\alpha = \frac{0.36}{\pi}\) degree, there will be destructive interference at point \(P\).",
       r"Fringe spacing depends on \(\alpha\)."),
  ["C"],
  p(img(7, 9, (170, 170, 720, 440), "the two slits S1 and S2 a distance d apart, the incident beam at angle alpha with path difference d sin alpha, and the rays to P at angle theta with path difference d sin theta", src="sol"),
    r"\(\Delta x = d\sin\alpha + d\sin\theta\)",
    r"\(\theta, \alpha\): small angle \(\sin\theta \simeq \tan\theta = \frac{y}{D}\)",
    r"\(\Delta x = d\alpha + \frac{dy}{D}\)",
    r"(B) \(\alpha = 0 \quad \therefore\ \Delta x = dy/D = \frac{0.3 \times 11}{1000} = 33 \times 10^{-4}\) mm",
    r"\(\Delta x\) in terms of \(\lambda = \frac{33 \times 10^{-4}}{600 \times 10^{-6}}\lambda = \frac{11\lambda}{2}\)",
    r"as \(\Delta x = (2n - 1)\frac{\lambda}{2}\)",
    "There will be destructive interference.",
    r"(C) \(\Delta x = 0.3\text{ mm} \times \frac{0.36}{\pi} \times \frac{\pi}{180} + \frac{0.3\text{ mm} \times 11\text{ mm}}{1000} = 39 \times 10^{-4}\) mm",
    r"\(39 \times 10^{-4} = (2n - 1) \times \frac{600 \times 10^{-9} \times 10^3}{2}\)",
    r"\(n = 7\)",
    "There will be destructive interference",
    r"(A) \(\Delta x = 3\text{ mm} \times \frac{0.36}{\pi} \times \frac{\pi}{180} + 0 = 600\) nm",
    r"\(600\text{ nm} = n\lambda\)",
    r"\(n = 1\)",
    "Constructive interference",
    r"(D) Fringe width does not depend on \(\alpha\)."),
  multi=True)

q(8, "Atoms",
  p(r"A free hydrogen atom after absorbing a photon of wavelength \(\lambda_a\) gets excited from the state \(n = 1\) to the state \(n = 4\). Immediately after that the electron jumps to \(n = m\) state by emitting a photon of wavelength \(\lambda_e\). Let the change in momentum of atom due to the absorption and the emission are \(\Delta p_a\) and \(\Delta p_e\), respectively. If \(\lambda_a/\lambda_e = \frac{1}{5}\), which of the option(s) is/are correct?",
    r"[Use \(hc = 1242\) eV nm ; 1 nm = 10<sup>&minus;9</sup> m, \(h\) and \(c\) are Planck's constant and speed of light, respectively]"),
  opts(r"\(m = 2\)", r"\(\lambda_e = 418\) nm", r"\(\Delta p_a/\Delta p_e = \frac{1}{2}\)",
       r"The ratio of kinetic energy of the electron in the state \(n = m\) to the state \(n = 1\) is \(\frac{1}{4}\)"),
  ["A", "D"],
  p(r"\(\frac{\lambda_a}{\lambda_e} = \frac{E_4 - E_m}{E_4 - E_1} = \frac{\frac{1}{m^2} - \frac{1}{16}}{1 - \frac{1}{16}} = \frac{1}{5}\)",
    "on solving",
    r"\(m = 2\)",
    r"\(\lambda_e = \frac{1242 \times 16}{13.6 \times 3} \approx 487\) nm",
    r"\(\frac{K_2}{K_1} = \frac{1^2}{2^2} = \frac{1}{4}\) as kinetic energy is proportional to \(\frac{1}{n^2}\)"),
  multi=True)

at(7)

q(9, "Motion in a Plane",
  p(r"A ball is thrown from ground at an angle \(\theta\) with horizontal and with an initial speed \(u_0\). For the resulting projectile motion, the magnitude of average velocity of the ball up to the point when it hits the ground for the first time is \(V_1\). After hitting the ground, the ball rebounds at the same angle \(\theta\) but with a reduced speed of \(u_0/\alpha\). Its motion continues for a long time as shown in figure. If the magnitude of average velocity of the ball for entire duration of motion is \(0.8\,V_1\), the value of \(\alpha\) is ___________.",
    img(9, 7, (210, 790, 1040, 900), "a ball's path as a series of arches along the ground, each launched at the same angle theta, with launch speeds u_0, u_0/alpha, u_0/alpha^2 and so on up to u_0/alpha^m, each arch lower than the last")),
  [], {"value": 4, "tolerance": 0},
  p(r"For first projectile",
    r"\(\langle V \rangle = \frac{R}{T} = U_x = v_1\)",
    "For journey",
    r"\(\langle V \rangle_{1-n} = \frac{R_1 + R_2 + \cdots + R_n}{T_1 + T_2 + \cdots + T_n} = \frac{\frac{2u_{x_1}u_{y_1}}{g} + \frac{2u_{x_2}u_{y_2}}{g} + \cdots + \frac{2u_{x_n}u_{y_n}}{g}}{\frac{2u_{y_1}}{g} + \frac{2u_{y_2}}{g} + \cdots + \frac{2u_{y_n}}{g}}\)",
    r"\(U_x\left[\frac{1 + \frac{1}{\alpha^2} + \frac{1}{\alpha^4} + \cdots + \frac{1}{\alpha^{2n}}}{1 + \frac{1}{\alpha} + \frac{1}{\alpha^2} + \cdots + \frac{1}{\alpha^n}}\right] = 0.8v_1 \Rightarrow v_0\frac{\left[\frac{1}{1 - \frac{1}{\alpha^2}}\right]}{\left[\frac{1}{1 - \frac{1}{\alpha}}\right]} = 0.8v_1 \Rightarrow \frac{\alpha}{1 + \alpha} = 0.8 \Rightarrow \alpha = 4\)"))

at(8)

q(10, "Electromagnetic Induction",
  p(r"A 10 cm long perfectly conducting wire \(PQ\) is moving with a velocity 1 cm/s on a pair of horizontal rails of zero resistance. One side of the rails is connected to an inductor \(L = 1\) mH and a resistance \(R = 1\ \Omega\) as shown in figure. The horizontal rails, \(L\) and \(R\) lie in the same plane with a uniform magnetic field \(B = 1\) T perpendicular to the plane. If the key \(S\) is closed at certain instant, the current in the circuit after 1 millisecond is \(x \times 10^{-3}\) A, where the value of \(x\) is ______.",
    r"[Assume the velocity of wire \(PQ\) remains constant (1 cm/s) after key \(S\) is closed. Given: \(e^{-1} = 0.37\), where \(e\) is base of the natural logarithm]",
    img(10, 8, (370, 400, 880, 640), "a wire PQ moving right at 1 cm/s on two horizontal rails, with an inductor L, a resistor R and a key S joined across the left ends of the rails and a magnetic field B into the page")),
  [], {"value": 0.63, "tolerance": 0.01},
  p(r"\(\varepsilon = (\vec{v} \times \vec{B}) \cdot \vec{\ell} = Bv\ell = 10^{-2} \times 1 \times 10^{-1}\)",
    r"\(\varepsilon = 10^{-3}\) volt",
    r"\(i = \frac{\varepsilon}{R}\left(1 - e^{-\frac{Rt}{L}}\right) = \frac{10^{-3}}{1}(1 - e^{-1})\)",
    r"\(i = 10^{-3}(1 - 0.37)\)",
    r"\(I = 0.63\) mA"),
  key="JEE (Advanced) 2019 final answer key (answers from 0.62 to 0.64 were accepted)")

q(11, "Ray Optics and Optical Instruments",
  p(r"A monochromatic light is incident from air on a refracting surface of a prism of angle \(75^\circ\) and refractive index \(n_0 = \sqrt{3}\). The other refracting surface of the prism is coated by a thin film of material of refractive index \(n\) as shown in figure. The light suffers total internal reflection at the coated prism surface for an incidence angle of \(\theta \le 60^\circ\). The value of \(n^2\) is ______.",
    img(11, 8, (430, 990, 840, 1225), "a prism of apex angle 75 degrees and refractive index root 3 with a ray from air falling on its left face at angle theta, and the right face coated with a film of refractive index n")),
  [], {"value": 1.5, "tolerance": 0},
  p("For T.I.R at coating",
    r"\(\sin c = \frac{n}{\sqrt{3}}\)",
    "Applying Snell's law at first surface",
    r"\(\sin\theta = \sqrt{3}\sin(75 - c)\)",
    r"for limiting condition, at \(\theta = 60^\circ\)",
    r"\(\sin 60 = \sqrt{3}\sin(75 - c)\)",
    r"\(\frac{\sqrt{3}}{2} = \sqrt{3}\sin(75 - c)\)",
    r"\(\frac{1}{2} = \sin(75 - c) \Rightarrow \sin 30 = \sin(75 - c)\)",
    r"\(30 = 75 - c \Rightarrow c = 45^\circ\)",
    r"\(\frac{n}{\sqrt{3}} = \frac{1}{\sqrt{2}} \Rightarrow n^2 = \frac{3}{2} = 1.50\)",
    img(11, 18, (670, 750, 940, 930), "the prism with the ray refracted at the first face at angle 75 minus c to the normal of the coated face, where c is the critical angle at the coating", src="sol")),
  key="JEE (Advanced) 2019 final answer key")

at(9)

q(12, "Dual Nature of Radiation and Matter",
  p(r"A perfectly reflecting mirror of mass \(M\) mounted on a spring constitutes a spring-mass system of angular frequency \(\Omega\) such that \(\frac{4\pi M\Omega}{h} = 10^{24}\) m<sup>&minus;2</sup> with \(h\) as Planck's constant. \(N\) photons of wavelength \(\lambda = 8\pi \times 10^{-6}\) m strike the mirror simultaneously at normal incidence such that the mirror gets displaced by 1 \(\mu\)m. If the value of \(N\) is \(x \times 10^{12}\), then the value of \(x\) is ______.",
    "[Consider the spring as massless]",
    img(12, 9, (510, 310, 770, 560), "a mirror hanging against a spring fixed to a wall on its right, with light falling on it from the left")),
  [], {"value": 1, "tolerance": 0},
  p(r"Momentum transferred on mirror \(= \frac{2Nh}{\lambda}\)",
    r"\(\frac{2Nh}{\lambda} = MV_{(\text{mean position})}\)",
    r"\(V_{(\text{mean position})} = \Omega A\) (where \(A = 1\ \mu\)m)",
    r"\(\frac{2Nh}{\lambda} = M\Omega A\) (where \(\lambda = 8\pi \times 10^{-6}\))",
    r"\(N = \frac{M\Omega(10^{-6})\lambda}{2h} = \frac{M\Omega 8\pi \times 10^{-6} \times 10^{-6}}{2h}\)",
    r"\(N = \frac{4\pi M\Omega}{h} \times 10^{-12}\)",
    r"\(= 10^{24} \times 10^{-12}\)",
    r"\(N = 1 \times 10^{12}\)",
    r"\(x = 1\)"),
  key="JEE (Advanced) 2019 final answer key")

q(13, "Nuclei",
  p(r"Suppose a \(^{226}_{88}\mathrm{Ra}\) nucleus at rest and in ground state undergoes \(\alpha\)-decay to a \(^{222}_{86}\mathrm{Rn}\) nucleus in its excited state. The kinetic energy of the emitted \(\alpha\) particle is found to be 4.44 MeV. \(^{222}_{86}\mathrm{Rn}\) nucleus then goes to its ground state by \(\gamma\)-decay. The energy of the emitted \(\gamma\) photon is ____ keV.",
    r"[Given: atomic mass of \(^{226}_{88}\mathrm{Ra} = 226.005\) u, atomic mass of \(^{222}_{86}\mathrm{Rn} = 222.000\) u, atomic mass of \(\alpha\) particle = 4.000 u, 1 u = 931 MeV/c<sup>2</sup>, c is speed of the light]"),
  [], {"value": 135, "tolerance": 5},
  p(r"Mass defect \(\Delta m = 226.005 - 222.000 - 4.000 = 0.005\) amu",
    r"\(\therefore\) Q value \(= 0.005 \times 931.5 = 4.655\) MeV",
    r"Also \(\frac{K.E_\alpha}{K.E_{Rn}} = \frac{m_{Rn}}{m_\alpha}\)",
    r"\(\Rightarrow K.E_{Rn} = \frac{m_\alpha}{m_{Rn}} \cdot K.E_\alpha = \frac{4}{222} \times 4.44 = 0.08\) MeV",
    r"\(\therefore\) Energy of \(\gamma\)-Photon \(= 4.655 - (4.44 + 0.08) = 0.135\) MeV \(= 135\) keV"),
  key="JEE (Advanced) 2019 final answer key (answers from 130 to 140 were accepted)")

q(14, "Experimental Skills",
  p(r"An optical bench has 1.5 m long scale having four equal divisions in each cm. While measuring the focal length of a convex lens, the lens is kept at 75 cm mark of the scale and the object pin is kept at 45 cm mark. The image of the object pin on the other side of the lens overlaps with image pin that is kept at 135 cm mark. In this experiment, the percentage error in the measurement of the focal length of the lens is ______."),
  [], {"value": 1.4, "tolerance": 0.05},
  p(r"\(\frac{1}{v} - \frac{1}{u} = \frac{1}{f}\)",
    img(14, 16, (495, 970, 1030, 1175), "the object pin at the 45 cm mark, the lens at 75 cm (object distance 30 cm) and the image pin at 135 cm (image distance 60 cm)", src="sol"),
    r"\(-\frac{1}{v^2}\Delta v + \frac{1}{u^2}\Delta u = -\frac{1}{f^2}\Delta f\)",
    r"\(\left(\frac{\Delta f}{f^2}\right)_{max} = \frac{\Delta v}{v^2} + \frac{\Delta u}{u^2}\)",
    r"\(\frac{\Delta f}{(20)^2} = \frac{1}{4(60 \times 60)} + \frac{1}{4(30)(30)}\)",
    r"\(\Delta f = \frac{5}{36}\)",
    r"\(\frac{\Delta f}{f} = \frac{5}{36} \times \frac{1}{20}\)",
    r"\(\frac{\Delta f}{f} \times 100\% = \frac{5}{36} \times \frac{1}{20} \times 100\% = \frac{25}{36}\% = 0.69\%\)"),
  key="JEE (Advanced) 2019 final answer key (answers from 1.35 to 1.45 were accepted)",
  note="Resonance's answer: 0.69, and its solution (a reading error of 0.25 cm in each position) gives 0.69. The official key accepts 1.35 to 1.45, shown here as 1.40 with tolerance 0.05. The printed solution therefore does not reach the official answer (the official value takes the error as one full division, 0.5 cm, per reading): replace or drop the solution.", status="NEEDS_REVIEW")

STRINGS = [
  r"A musical instrument is made using four different metal strings, 1, 2, 3 and 4 with mass per unit length \(\mu\), \(2\mu\), \(3\mu\) and \(4\mu\) respectively. The instrument is played by vibrating the strings by varying the free length in between the range \(L_0\) and \(2L_0\). It is found that in string-1 (\(\mu\)) at free length \(L_0\) and tension \(T_0\) the fundamental mode frequency is \(f_0\).",
  "List-I gives the above four strings while list-II lists the magnitude of some quantity.",
  r"List-I: (I) String-1 (\(\mu\)); (II) String-2 (\(2\mu\)); (III) String-3 (\(3\mu\)); (IV) String-4 (\(4\mu\))",
  r"List-II: (P) 1; (Q) 1/2; (R) \(1/\sqrt{2}\); (S) \(1/\sqrt{3}\); (T) 3/16; (U) 1/16",
]

at(11)

q(15, "Waves",
  p(*STRINGS,
    r"If the tension in each string is \(T_0\), the correct match for the highest fundamental frequency in \(f_0\) units will be,"),
  opts(r"I &rarr; P, II &rarr; Q, III &rarr; T, IV &rarr; S",
       r"I &rarr; P, II &rarr; R, III &rarr; S, IV &rarr; Q",
       r"I &rarr; Q, II &rarr; S, III &rarr; R, IV &rarr; P",
       r"I &rarr; Q, II &rarr; P, III &rarr; R, IV &rarr; T"),
  ["B"],
  p(r"Fundamental frequency is maximum when length is minimum i.e. \(L_0\),",
    r"Case 1. \(L = L_0\), \(T = T_0\), \(f = f_0\); \(f_1 = \frac{1}{2L_0}\sqrt{\frac{T_0}{\mu}}\)",
    r"Case 2. \(f_2 = \frac{1}{L_0}\sqrt{\frac{T_2}{2\mu}} = \frac{f_0}{\sqrt{2}}\)",
    r"Case 3. \(f_3 = \frac{1}{L_0}\sqrt{\frac{T_2}{3\mu}} = \frac{f_0}{\sqrt{3}}\)",
    r"Case 4. \(f_4 = \frac{1}{L_0}\sqrt{\frac{T_2}{4\mu}} = \frac{f_0}{2}\)"))

q(16, "Waves",
  p(*STRINGS,
    r"The length of the strings 1, 2, 3 and 4 are kept fixed at \(L_0\), \(\frac{3L_0}{2}\), \(\frac{5L_0}{4}\), and \(\frac{7L_0}{4}\), respectively. Strings 1, 2, 3, and 4 are vibrated at their \(1^{st}\), \(3^{rd}\), \(5^{th}\), and \(14^{th}\) harmonics, respectively such that all the strings have same frequency. The correct match for the tension in the four strings in the units of \(T_0\) will be,"),
  opts(r"I &rarr; P, II &rarr; R, III &rarr; T, IV &rarr; U",
       r"I &rarr; P, II &rarr; Q, III &rarr; T, IV &rarr; U",
       r"I &rarr; P, II &rarr; Q, III &rarr; R, IV &rarr; T",
       r"I &rarr; T, II &rarr; Q, III &rarr; R, IV &rarr; U"),
  ["B"],
  p(r"Case 1. \(L = L_0\), \(T = T_0\), \(f = f_0\); \(f_1 = \frac{1}{2L_0}\sqrt{\frac{T_0}{\mu}}\)",
    r"Case 2. \(L = \frac{3L_0}{2}\)",
    r"\(f_2 = \frac{3}{2 \times \frac{3L_0}{2}}\sqrt{\frac{T_2}{2\mu}} = f_0 \Rightarrow f_0 = \frac{1}{\sqrt{2}L_0}\sqrt{\frac{T_2}{\mu}} \Rightarrow T_2 = \frac{T_0}{2}\)",
    r"Case 3. \(L = \frac{5L_0}{4}\)",
    r"\(f_3 = \frac{5}{2 \times \frac{5L_0}{4}}\sqrt{\frac{T_3}{3\mu}} = f_0 \Rightarrow f_0 = \frac{2}{\sqrt{3}L_0}\sqrt{\frac{T_3}{\mu}} \Rightarrow T_3 = \frac{3T_0}{16}\)",
    r"Case 4. \(L = \frac{7L_0}{4}\)",
    r"\(\Rightarrow f_4 = \frac{14}{2 \times \frac{7L_0}{4}}\sqrt{\frac{T_4}{4\mu}} = f_0 \Rightarrow f_0 = \frac{2}{L_0}\sqrt{\frac{T_4}{\mu}} \Rightarrow T_4 = \frac{T_0}{16}\)"))

THERMO = [
  r"In a thermodynamic process on an ideal monoatomic gas, the infinitesimal heat absorbed by the gas is given by \(T\Delta X\), where \(T\) is temperature of the system and \(\Delta X\) is the infinitesimal change in a thermodynamic quantity \(X\) of the system. For a mole of monatomic ideal gas \(X = \frac{3}{2}R\ln\left(\frac{T}{T_A}\right) + R\ln\left(\frac{V}{V_A}\right)\). Here, \(R\) is gas constant, \(V\) is volume of gas, \(T_A\) and \(V_A\) are constants.",
  "The List-I below gives some quantities involved in a process and List-II gives some possible values of these quantities.",
  r"List-I: (I) Work done by the system in process \(1 \rightarrow 2 \rightarrow 3\); (II) Change in internal energy in process \(1 \rightarrow 2 \rightarrow 3\); (III) Heat absorbed by the system in process \(1 \rightarrow 2 \rightarrow 3\); (IV) Heat absorbed by the system in process \(1 \rightarrow 2\)",
  r"List-II: (P) \(\frac{1}{3}RT_0\ln 2\); (Q) \(\frac{1}{3}RT_0\); (R) \(RT_0\); (S) \(\frac{4}{3}RT_0\); (T) \(\frac{1}{3}RT_0(3 + \ln 2)\); (U) \(\frac{5}{6}RT_0\)",
]

at(13)

q(17, "Thermodynamics",
  p(*THERMO,
    r"If the process carried out on one mole of monatomic ideal gas is as shown in figure in the \(PV\)-diagram with \(P_0V_0 = \frac{1}{3}RT_0\), the correct match is,",
    img(17, 13, (470, 225, 790, 435), "a P-V graph: from point 1 at volume V_0 and pressure P_0 a horizontal line to point 2 at volume 2V_0, then a vertical line up to point 3 at pressure 3P_0/2")),
  opts(r"I &rarr; Q, II &rarr; R, III &rarr; P, IV &rarr; U",
       r"I &rarr; Q, II &rarr; R, III &rarr; S, IV &rarr; U",
       r"I &rarr; S, II &rarr; R, III &rarr; Q, IV &rarr; T",
       r"I &rarr; Q, II &rarr; S, III &rarr; R, IV &rarr; U"),
  ["B"],
  p(r"(I) \(W_{1 \rightarrow 2 \rightarrow 3} = W_{1 \rightarrow 2} + W_{2 \rightarrow 3} = P_0[2V_0 - V_0] + 0 = P_0V_0 = \frac{RT_0}{3}\) (I &rarr; Q)",
    r"(II) \(U_{1 \rightarrow 2 \rightarrow 3} = \frac{3}{2}\left[\frac{3P_0}{2} \times 2V_0 - P_0V_0\right] = \frac{3}{2} \times 2P_0V_0 = 3P_0V_0 = RT_0\) (II &rarr; R)",
    r"(III) \(Q_{1 \rightarrow 2 \rightarrow 3} = U_{1 \rightarrow 2 \rightarrow 3} + W_{1 \rightarrow 2 \rightarrow 3} = RT_0 + \frac{RT_0}{3} = \frac{4RT_0}{3}\) (III &rarr; S)",
    r"(IV) \(Q_{1 \rightarrow 2} = nC_P\Delta T = n\frac{5}{2}R(T_2 - T_1) = \frac{5}{2}[P_02V_0 - P_0V_0] = \frac{5}{2}P_0V_0 = \frac{5}{2}\frac{RT_0}{3} = \frac{5}{6}RT_0\) (IV &rarr; U)"))

q(18, "Thermodynamics",
  p(*THERMO,
    r"If the process on one mole of monatomic ideal gas is as shown in the \(TV\)-diagram with \(P_0V_0 = \frac{1}{3}RT_0\), the correct match is,",
    img(18, 13, (470, 730, 790, 935), "a T-V graph: from point 1 at volume V_0 and temperature T_0/3 a horizontal line to point 2 at volume 2V_0, then a vertical line up to point 3 at temperature T_0")),
  opts(r"I &rarr; P, II &rarr; R, III &rarr; T, IV &rarr; S",
       r"I &rarr; P, II &rarr; T, III &rarr; Q, IV &rarr; T",
       r"I &rarr; P, II &rarr; R, III &rarr; T, IV &rarr; P",
       r"I &rarr; S, II &rarr; T, III &rarr; Q, IV &rarr; U"),
  ["C"],
  p(r"1-2 process is isothermal and 2-3 process is isochoric.",
    r"(I) \(W_{1 \rightarrow 2} = nRT\ln\frac{V_f}{V_i} = 1 \times R\frac{T_0}{3}\ln\frac{V_2}{V_1} = \frac{RT_0}{3}\ln\frac{2V_0}{V_0} = \frac{RT_0}{3}\ln 2\)",
    r"\(W_{2 \rightarrow 3} = 0\) (Isochoric process)",
    r"\(W_{1 \rightarrow 2 \rightarrow 3} = W_{1 \rightarrow 2} + W_{2 \rightarrow 3} = \frac{RT_0}{3}\ln 2\) (I &rarr; P)",
    r"(II) \(\Delta U = \frac{f}{2}nR(T_f - T_i)\)",
    r"\(\Delta U_{1 \rightarrow 2 \rightarrow 3} = \frac{3}{2}\left[1 \times R\left(T_0 - \frac{T_0}{3}\right)\right] = RT_0\) (II &rarr; R)",
    r"(III) \(Q_{1 \rightarrow 2 \rightarrow 3} = \Delta U_{1 \rightarrow 2 \rightarrow 3} + W_{1 \rightarrow 2 \rightarrow 3}\) (First law of thermodynamics)",
    r"\(= RT_0 + \frac{RT_0}{3}\ln 2 = \frac{RT_0}{3}[3 + \ln 2]\) (III &rarr; T)",
    r"(IV) \(Q_{1 \rightarrow 2} = \Delta U_{1 \rightarrow 2} + W_{1 \rightarrow 2} = 0 + \frac{RT_0}{3}\ln 2 = \frac{RT_0}{3}\ln 2\) (IV &rarr; P)"))

paper.save()
