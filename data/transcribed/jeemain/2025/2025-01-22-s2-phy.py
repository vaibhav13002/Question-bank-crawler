"""22 Jan 2025 Shift 2, Physics (Q26-Q50), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2025-01-22-s2-phy")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(26, "Units and Measurement",
  p(r"The maximum percentage error in the measurement of density of a wire is [Given, mass of wire \(= (0.60 \pm 0.003)\) g, radius of wire \(= (0.50 \pm 0.01)\) cm, length of wire \(= (10.00 \pm 0.05)\) cm]"),
  opts("8", "4", "7", "5"),
  ["D"],
  p(r"\(\rho = \frac{m}{V} = \frac{m}{\pi r^2 \ell}\)",
    r"\(\frac{\Delta\rho}{\rho} = \left|\frac{\Delta m}{m}\right| + \left|\frac{2\Delta r}{r}\right| + \left|\frac{\Delta\ell}{\ell}\right| = \frac{0.003}{0.6} + \frac{2 \times 0.01}{0.5} + \frac{0.05}{10}\)",
    r"\(= 0.005 + 0.04 + 0.005\)",
    r"\(\frac{\Delta\rho}{\rho} = 0.05\)",
    r"% error \(= 5\%\)"))

q(27, "Mechanical Properties of Fluids",
  p(img(27, 2, (165, 605, 535, 765), "tapering tube with water entering at end 1 and leaving at end 2"),
    r"A tube of length L is shown in the figure. The radius of cross section at the point (1) is 2 cm and at the point (2) is 1 cm, respectively. If the velocity of water entering at point (1) is 2 m/s, then velocity of water leaving the point (2) will be"),
  opts("6 m/s", "8 m/s", "2 m/s", "4 m/s"),
  ["B"],
  p("From continuity equation",
    r"\(A_1 V_1 = A_2 V_2\)",
    r"\(\pi (2R)^2 \times 2 = \pi (R)^2 \times V\)",
    r"\(V = 8\) m/s"))

q(28, "Alternating Current",
  p(r"A series LCR circuit is connected to an alternating source of emf E. The current amplitude at resonant frequency is \(I_0\). If the value of resistance R becomes twice of its initial value then amplitude of current at resonance will be"),
  opts(r"\(2I_0\)", r"\(\frac{I_0}{\sqrt{2}}\)", r"\(I_0\)", r"\(\frac{I_0}{2}\)"),
  ["D"],
  p(r"At resonance \(i = \frac{V}{R} = i_0\)",
    r"Now if R becomes 2R, then \(i = \frac{V}{2R} = \frac{i_0}{2}\)"))

at(3)

q(29, "Ray Optics and Optical Instruments",
  p("A symmetric thin biconvex lens is cut into four equal parts by two planes AB and CD as shown in figure. If the power of original lens is 4D then the power of a part of the divided lens is",
    img(29, 3, (505, 165, 680, 330), "biconvex lens cut by the horizontal plane AB and the vertical plane CD")),
  opts("D", "8D", "2D", "4D"),
  ["C"],
  p(r"\(p = \frac{1}{f} = 4\)D",
    r"Now focal length of each part will be 2f so power of each part will be \(p' = \frac{1}{2f} = \frac{4}{2} = 2\)D"))

q(30, "Work, Energy and Power",
  p(r"A ball of mass 100 g is projected with velocity 20 m/s at \(60^\circ\) with horizontal. The decrease in kinetic energy of the ball during the motion from point of projection to highest point is"),
  opts("15 J", "5 J", "Zero", "20 J"),
  ["A"],
  p(r"\(u_y = 20\sin 60^\circ = 10\sqrt{3}\)",
    r"Max. height \(H = \frac{u_y^2}{2g} = \frac{10\sqrt{3} \times 10\sqrt{3}}{2 \times 10} = 15\) m",
    r"So loss in K.E. \(= mgh = \frac{100}{1000} \times 10 \times 15 = 15\) J"))

q(31, "Work, Energy and Power",
  p("A body of mass 100 g is moving in circular path of radius 2 m on vertical plane as shown in figure. The velocity of the body at point A is 10 m/s. The ratio of its kinetic energies at point B and C is",
    img(31, 3, (505, 1078, 670, 1268), "vertical circle with A at the bottom, B at 30° from OA and C at 90° from OB"),
    r"(Take acceleration due to gravity as 10 m/s\(^2\))"),
  opts(r"\(\frac{2+\sqrt{3}}{3}\)", r"\(\frac{3+\sqrt{3}}{2}\)", r"\(\frac{2+\sqrt{2}}{3}\)", r"\(\frac{3-\sqrt{2}}{2}\)"),
  ["B"],
  p(r"Kinetic energy at B: \(K_B = K_A - mg(R - R\cos 30^\circ) = K_A - mgR\left(\frac{2-\sqrt{3}}{2}\right)\)",
    r"Kinetic energy at C: \(K_C = K_B - mg\sqrt{2}R = K_A - mgR\left(\frac{2-\sqrt{3}}{2}\right) - mg\sqrt{2}R\)",
    r"So \(\frac{K_B}{K_C} = \frac{K_A - mgR\left(\frac{2-\sqrt{3}}{2}\right)}{K_A - mgR\left(\frac{2-\sqrt{3}}{2}\right) - mg\sqrt{2}R}\)",
    r"but \(K_A = \frac{1}{2} \times 0.1 \times 10^2 = 5\)",
    r"So solving we get \(\frac{K_B}{K_C} = \frac{3+\sqrt{3}}{2}\)"),
  note="The source's working takes the rise from B to C as √2 R (K_C = K_B − mg√2R), which does not give its own result; the rise is R(1 + cos 60°) − R(1 − cos 30°). With the correct rise, K_C = K_A − (3/2)mgR = 2 J and K_B/K_C = (3+√3)/2, so the answer is right.")

at(4)

q(32, "Wave Optics",
  p("A transparent film of refractive index, 2.0 is coated on glass slab of refractive index, 1.45. What is the minimum thickness of transparent film to be coated for the maximum transmission of green light of wavelength 550 nm. [Assume that the light is incident nearly perpendicular to the glass surface.]"),
  opts("94.8 nm", "275 nm", "68.7 nm", "137.5 nm"),
  ["D"],
  p(img(32, 4, (180, 810, 530, 1035), "film of n = 2 and thickness t on glass of n = 1.45 with rays at normal incidence"),
    "For strong transmission",
    r"\(2\mu t = \lambda \Rightarrow t = \frac{\lambda}{2\mu} = \frac{550}{2 \times 2} = 137.5\) nm"))

at(5)

q(33, "Electromagnetic Induction",
  p(r"A rectangular metallic loop is moving out of a uniform magnetic field region to field free region with a constant speed. When the loop is partially inside the magnetic field, the plot of magnitude of induced emf \((\varepsilon)\) with time (t) is given by"),
  opts(img(33, 5, (195, 190, 390, 335), "emf constant with time"),
       img(33, 5, (420, 190, 615, 335), "emf increasing with time, curving upward"),
       img(33, 5, (645, 190, 840, 335), "emf increasing linearly with time from zero"),
       img(33, 5, (865, 190, 1065, 335), "emf decreasing with time, curving down")),
  ["A"],
  p(img(33, 5, (180, 395, 420, 635), "loop partly inside a field region of crosses"),
    r"\(\varepsilon = B\ell V =\) Constant"))

q(34, "Units and Measurement",
  p("Which one of the following is the correct dimensional formula for the capacitance in F? M, L, T and C stand for unit of mass, length, time and charge,"),
  opts(r"\([F] = [\mathrm{CM^{-1}L^{-2}T^{2}}]\)", r"\([F] = [\mathrm{C^{2}M^{-2}L^{2}T^{2}}]\)",
       r"\([F] = [\mathrm{CM^{-2}L^{-2}T^{-2}}]\)", r"\([F] = [\mathrm{C^{2}M^{-1}L^{-2}T^{2}}]\)"),
  ["D"],
  p(r"\(U = \frac{Q^2}{2C}\)",
    r"\(C = \frac{Q^2}{2U} = \frac{C^2}{\mathrm{M^{1}L^{2}T^{-2}}}\)",
    r"\(C = [\mathrm{M^{-1}L^{-2}T^{2}C^{2}}]\)"))

q(35, "Kinetic Theory",
  p(r"For a diatomic gas, if \(\gamma_1 = \left(\frac{C_P}{C_v}\right)\) for rigid molecules and \(\gamma_2 = \left(\frac{C_P}{C_v}\right)\) for another diatomic molecules, but also having vibrational modes. Then, which one of the following options is correct? (\(C_P\) and \(C_v\) are specific heats of the gas at constant pressure and volume)"),
  opts(r"\(\gamma_2 < \gamma_1\)", r"\(\gamma_2 = \gamma_1\)", r"\(2\gamma_2 = \gamma_1\)", r"\(\gamma_2 > \gamma_1\)"),
  ["A"],
  p(r"\(f_1 = 5\), \(\gamma_1 = 1 + \frac{2}{f} = \frac{7}{5}\)",
    r"\(f_2 = 5 +\) vibration modes \(= 7\), \(\gamma_2 = \frac{9}{7}\)",
    r"\(\gamma_1 > \gamma_2\)"))

at(6)

q(36, "Gravitation",
  p("Given below are two statements. One is labelled as <strong>Assertion (A)</strong> and the other is labelled as <strong>Reason (R)</strong>.",
    "<strong>Assertion (A):</strong> A simple pendulum is taken to planet of mass and radius, 4 times and 2 times, respectively, than the Earth. The time period of the pendulum remains same on earth and the planet.",
    "<strong>Reason (R):</strong> The mass of the pendulum remains unchanged at Earth and the other planet.",
    "In the light of above statements, choose the correct answer from the options given below:"),
  opts("Both (A) and (R) are true and (R) is the correct explanation of (A)", "(A) is false but (R) is true",
       "Both (A) and (R) are true but (R) is NOT the correct explanation of (A)", "(A) is true but (R) is false"),
  ["C"],
  p(r"\(T_E = 2\pi\sqrt{\frac{\ell}{g_E}}\), \(T_p = 2\pi\sqrt{\frac{\ell}{g_p}}\)",
    r"\(\frac{T_p}{T_E} = \sqrt{\frac{g_E}{g_p}} = \sqrt{\frac{GM_E}{R_E^2} \times \frac{(2R_E)^2}{G \times 4M_E}} = 1\)"))

q(37, "System of Particles and Rotational Motion",
  p(r"The torque due to the force \((2\hat{i} + \hat{j} + 2\hat{k})\) about the origin, acting on a particle whose position vector is \((\hat{i} + \hat{j} + \hat{k})\), would be"),
  opts(r"\(\hat{i} - \hat{k}\)", r"\(\hat{i} - \hat{j} + \hat{k}\)", r"\(\hat{j} + \hat{k}\)", r"\(\hat{i} + \hat{k}\)"),
  ["A"],
  p(r"\[\vec{\tau} = \vec{r} \times \vec{F} = \begin{vmatrix} \hat{i} & \hat{j} & \hat{k} \\ 1 & 1 & 1 \\ 2 & 1 & 2 \end{vmatrix}\]",
    r"\(= \hat{i}(2-1) - \hat{j}(2-2) + \hat{k}(1-2) = \hat{i} - \hat{k}\)"))

q(38, "Atoms",
  p("An electron projected perpendicular to uniform magnetic field B moves in a circle. If Bohr's quantization is applicable, then the radius of the electronic orbit in the first excited state is:"),
  opts(r"\(\sqrt{\frac{2h}{\pi eB}}\)", r"\(\sqrt{\frac{h}{2\pi eB}}\)", r"\(\sqrt{\frac{4h}{\pi eB}}\)", r"\(\sqrt{\frac{h}{\pi eB}}\)"),
  ["D"],
  p(r"\(mvr = \frac{nh}{2\pi}\), but \(r = \frac{mv}{qB}\)",
    r"\(\Rightarrow r^2 = \frac{nh}{2\pi eB} \Rightarrow r = \sqrt{\frac{nh}{2\pi eB}}\)",
    r"For first excited state \(n = 2\)",
    r"So, \(r = \sqrt{\frac{h}{\pi eB}}\)"))

at(7)

q(39, "Dual Nature of Radiation and Matter",
  p(r"A light source of wavelength \(\lambda\) illuminates a metal surface and electrons are ejected with maximum kinetic energy of 2 eV. If the same surface is illuminated by a light source of wavelength \(\frac{\lambda}{2}\), then the maximum kinetic energy of ejected electrons will be (The work function of metal is 1 eV)"),
  opts("6 eV", "3 eV", "5 eV", "2 eV"),
  ["C"],
  p(r"\(E = K_m + W = 2\ \text{eV} + 1\ \text{eV} \Rightarrow E = 3\ \text{eV}\)",
    r"When wavelength is \(\frac{\lambda}{2}\) then \(E' = 2E = 6\ \text{eV}\)",
    r"\(E' = K'_m + W \Rightarrow 6\ \text{eV} = K'_m + 1\ \text{eV} \Rightarrow K'_m = 5\ \text{eV}\)"))

q(40, "Electrostatic Potential and Capacitance",
  p(r"For a short dipole placed at origin O, the dipole moment P is along x-axis, as shown in the figure. If the electric potential and electric field at A are \(V_0\) and \(E_0\), respectively, then the correct combination of the electric potential and electric field, respectively, at point B on the y-axis given by",
    img(40, 7, (470, 560, 710, 760), "dipole P at the origin along x, A on the x-axis at distance r, B on the y-axis at distance 2r")),
  opts(r"Zero and \(\frac{E_0}{8}\)", r"Zero and \(\frac{E_0}{16}\)", r"\(V_0\) and \(\frac{E_0}{4}\)", r"\(\frac{V_0}{2}\) and \(\frac{E_0}{16}\)"),
  ["B"],
  p(r"\(E_A = E_0 = \frac{2kp}{r^3}\)",
    r"\(E_B = \frac{kp}{(2r)^3} = \frac{kp}{8r^3} = \frac{1}{16}\left(\frac{2kp}{r^3}\right)\), so \(E_B = \frac{E_0}{16}\)",
    r"and potential will be zero at point B.",
    r"\((E_B, V_B) = \left(\frac{E_0}{16}, 0\right)\)"))

q(41, "Thermodynamics",
  p("Given are statements for certain thermodynamic variables,",
    "(A) Internal energy, volume (V) and mass (M) are extensive variables.",
    r"(B) Pressure (P), temperature (T) and density (\(\rho\)) are intensive variables.",
    r"(C) Volume (V), temperature (T) and density (\(\rho\)) are intensive variables.",
    "(D) Mass (M), temperature (T) and internal energy are extensive variables.",
    "Choose the correct answer from the options given below:"),
  opts("(C) and (D) Only", "(D) and (A) Only", "(B) and (C) Only", "(A) and (B) Only"),
  ["D"],
  p("Informative"))

at(8)

q(42, "Wave Optics",
  p("Given below are two statements. One is labelled as Assertion (A) and the other is labelled as Reason (R).",
    "<strong>Assertion (A):</strong> In Young's double slit experiment, the fringes produced by red light are closer as compared to those produced by blue light.",
    "<strong>Reason (R):</strong> The fringe width is directly proportional to the wavelength of light.",
    "In the light of the above statements, choose the correct answer from the options given below:"),
  opts("Both (A) and (R) are true and (R) is the correct explanation of (A)", "(A) is true but (R) is false",
       "(A) is false but (R) is true", "Both (A) and (R) are true but (R) is NOT the correct explanation of (A)"),
  ["C"],
  p(r"\(\beta = \frac{\lambda D}{d}\)", r"\(\lambda_R > \lambda_B\)", r"So, \(\beta_R > \beta_B\)"))

q(43, "Mechanical Properties of Fluids",
  p("A small rigid spherical ball of mass M is dropped in a long vertical tube containing glycerine. The velocity of the ball becomes constant after some time. If the density of glycerine is half of the density of the ball, then the viscous force acting on the ball will be (consider g as acceleration due to gravity)"),
  opts("2Mg", r"\(\frac{Mg}{2}\)", "Mg", r"\(\frac{3}{2}Mg\)"),
  ["B"],
  p(img(43, 8, (190, 690, 370, 885), "ball with weight mg down, buoyancy mg/2 and viscous force Fv up"),
    r"\(F_b = \rho_\ell V g = \rho_\ell \frac{m}{2\rho_\ell} g = \frac{mg}{2}\)",
    r"So \(F_V = \frac{mg}{2}\)"))

q(44, "Work, Energy and Power",
  p(r"A force \(\vec{F} = 2\hat{i} + b\hat{j} + \hat{k}\) is applied on a particle and it undergoes a displacement \(\hat{i} - 2\hat{j} - \hat{k}\), what will be the value of b, if work done on the particle is zero."),
  opts("0", r"\(\frac{1}{2}\)", "2", r"\(\frac{1}{3}\)"),
  ["B"],
  p(r"\(W = \vec{F} \cdot \vec{S} = (2\hat{i} + b\hat{j} + \hat{k}) \cdot (\hat{i} - 2\hat{j} - \hat{k})\)",
    r"\(= 2 - 2b - 1 = 0 \Rightarrow 2b = 1 \Rightarrow b = \frac{1}{2}\)"))

at(9)

q(45, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p(img(45, 9, (165, 320, 665, 435), "A and B feed two AND gates through NOT gates; their outputs go to gate G with output Y"),
    "<table><tr><th>A</th><th>B</th><th>Y</th></tr><tr><td>0</td><td>0</td><td>1</td></tr><tr><td>0</td><td>1</td><td>0</td></tr><tr><td>1</td><td>0</td><td>0</td></tr><tr><td>1</td><td>1</td><td>1</td></tr></table>",
    "To obtain the given truth table, following logic gate should be placed at G:"),
  opts("OR Gate", "NOR Gate", "NAND Gate", "AND Gate"),
  ["B"],
  p(img(45, 9, (165, 720, 665, 870), "the same circuit with the AND gate outputs labelled"),
    r"For NOR gate: \(\overline{A\overline{B}} = \overline{A} + B\)",
    r"\(\therefore\) Truth table",
    "<table><tr><th>A</th><th>B</th><th>Y</th></tr><tr><td>0</td><td>0</td><td>1</td></tr><tr><td>0</td><td>1</td><td>1</td></tr><tr><td>1</td><td>0</td><td>0</td></tr><tr><td>1</td><td>1</td><td>1</td></tr></table>",
    r"\(\therefore\) Bonus"),
  status="NEEDS_REVIEW", key="NTA answer as quoted by Resonance (Resonance's own answer: Bonus)",
  note="Resonance says no gate gives the table (its NOR working gives Y = 1 for A = 0, B = 1); NTA's key is option 2.")

q(46, "Moving Charges and Magnetism",
  p(r"A proton is moving undeflected in a region of crossed electric and magnetic fields at a constant speed of \(2 \times 10^{5}\ \text{m s}^{-1}\). When the electric field is switched off, the proton moves along a circular path of radius 2 cm. The magnitude of electric field is \(x \times 10^{4}\) N/C. The value of x is ______. Take the mass of the proton \(= 1.6 \times 10^{-27}\) kg."),
  [], {"value": 2, "tolerance": 0},
  p(r"\(r = \frac{mv}{qB} \Rightarrow B = \frac{mv}{qr} = \frac{1.6 \times 10^{-27} \times 2 \times 10^{5}}{1.6 \times 10^{-19} \times 2 \times 10^{-2}} = \frac{1}{10}\)",
    r"But \(E = vB = 2 \times 10^{5} \times \frac{1}{10} = 2 \times 10^{4}\) V/m",
    r"So \(x = 2\)"))

at(10)

q(47, "System of Particles and Rotational Motion",
  p(r"A tube of length 1 m is filled completely with an ideal liquid of mass 2M, and closed at both ends. The tube is rotated uniformly in horizontal plane about one of its ends. If the force exerted by the liquid at the other end is F then angular velocity of the tube is \(\sqrt{\frac{F}{\alpha M}}\) in SI unit. The value of \(\alpha\) is ______."),
  [], {"value": 1, "tolerance": 0},
  p(img(47, 10, (170, 690, 425, 840), "liquid-filled tube rotating about one end with force F at the far end"),
    r"For liquid: \(F = 2M\omega^2 \frac{\ell}{2}\) \(\{\ell = 1\}\)",
    r"\(\Rightarrow F = M\omega^2 \Rightarrow \omega = \sqrt{\frac{F}{M}}\), so \(\alpha = 1\)"))

q(48, "Moving Charges and Magnetism",
  p(r"Two long parallel wires X and Y, separated by a distance of 6 cm, carry currents of 5 A and 4 A, respectively, in opposite directions as shown in the figure. Magnitude of the resultant magnetic field at point P at a distance of 4 cm from wire Y is \(x \times 10^{-5}\) T. The value of x is ______. Take permeability of free space as \(\mu_0 = 4\pi \times 10^{-7}\) SI units",
    img(48, 10, (480, 1125, 720, 1365), "wire X with 5 A upward and wire Y with 4 A downward, 6 cm apart; P is 4 cm beyond Y")),
  [], {"value": 1, "tolerance": 0},
  p(r"\(B = \frac{\mu_0}{2\pi}\left[\frac{4}{4 \times 10^{-2}} - \frac{5}{10 \times 10^{-2}}\right] = \frac{\mu_0}{2\pi \times 10^{-2}} \times \frac{1}{2} = \frac{4\pi \times 10^{-7}}{4\pi \times 10^{-2}} = 1 \times 10^{-5}\) T"))

at(11)

q(49, "Current Electricity",
  p("The net current flowing in the given circuit is ______ A.",
    img(49, 11, (355, 385, 830, 550), "2 V cell with a resistor network of 2, 2.5, 1, 4, 3, 6, 5, 8 and 4 ohm and a 1 µF capacitor")),
  [], {"value": 1, "tolerance": 0},
  p(r"Current through resistances 2.5 Ω, 1 Ω, 4 Ω, 8 Ω and 5 Ω is zero so equivalent resistance is \(R_{eq} = 2\ \Omega\)",
    r"So current \(i = \frac{2}{2} = 1\) A"))

q(50, "Electromagnetic Waves",
  p(r"A parallel plate capacitor of area \(A = 16\ \text{cm}^2\) and separation between the plates 10 cm, is charged by a DC current. Consider a hypothetical plane surface of area \(A_0 = 3.2\ \text{cm}^2\) inside the capacitor and parallel to the plates. At an instant, the current through the circuit is 6 A. At the same instant the displacement current through \(A_0\) is ______ mA."),
  [], {"value": 1200, "tolerance": 0},
  p(r"\(I_d = \varepsilon_0 A \frac{dE}{dt}\), so \(I_d \propto A\)",
    r"\(\Rightarrow \frac{I_d}{6} = \frac{3.2}{16} \Rightarrow I_d = \frac{12}{10}\) A \(= 1.2\) A \(= 1200\) mA"))


paper.save()
