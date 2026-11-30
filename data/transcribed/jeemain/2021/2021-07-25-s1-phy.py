"""25 Jul 2021 Shift 1, Physics (Q1-Q30), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2021-07-25-s1-phy")
q, img, at = paper.q, paper.img, paper.at

NUM = "The PDF numbers the numerical-value section 1 to 10 again, repeating the numbers of the single-choice section; it is numbered 21 to 30 here."

at(2)

q(1, "Thermodynamics",
  p(r"A monoatomic ideal gas, initially at temperature \(T_1\) is enclosed in a cylinder fitted with a frictionless piston. The gas is allowed to expand adiabatically to temperature \(T_2\) by releasing the piston suddenly. If \(l_1\) and \(l_2\) are the lengths of the gas column, before and after the expansion respectively, then the value of \(\frac{T_1}{T_2}\) will be"),
  opts(r"\(\frac{l_2}{l_1}\)", r"\(\frac{l_1}{l_2}\)", r"\(\left(\frac{l_2}{l_1}\right)^{\frac{2}{3}}\)", r"\(\left(\frac{l_1}{l_2}\right)^{\frac{2}{3}}\)"),
  ["C"],
  p("For adiabatic process",
    r"\(\frac{T_1}{T_2} = \left(\frac{V_2}{V_1}\right)^{\gamma-1}\)",
    r"\(= \left(\frac{V_2}{V_1}\right)^{5/3-1} = \left(\frac{A\ell_2}{A\ell_1}\right)^{2/3} = \left(\frac{\ell_2}{\ell_1}\right)^{2/3}\)"))

q(2, "Nuclei",
  p(r"Some nuclei of a radioactive material are undergoing radioactive decay. The time gap between the instances when a quarter of the nuclei have decayed and when half of the nuclei have decayed is given as: (where \(\lambda\) is the decay constant)"),
  opts(r"\(\frac{\ln\frac{3}{2}}{\lambda}\)", r"\(\frac{1}{2}\frac{\ln 2}{\lambda}\)", r"\(\frac{\ln 2}{\lambda}\)", r"\(\frac{2\ln 2}{\lambda}\)"),
  ["A"],
  p(r"\(N = N_0 e^{-\lambda t}\)",
    r"\(\frac{3N_0}{4} = N_0 e^{-\lambda t_1}\)",
    r"\(t_1 = \frac{\ell n\left(\frac{4}{3}\right)}{\lambda}\)",
    r"\(t_2 = \frac{\ell n 2}{\lambda}\)",
    r"\(t_2 - t_1 = \frac{\ell n 2}{\lambda} - \frac{\ell n\left(\frac{4}{3}\right)}{\lambda} = \frac{\ell n\left(\frac{3}{2}\right)}{\lambda}\)"))

at(3)

q(3, "Motion in a Plane",
  p(r"Match List-I with List-II",
    img(3, 3, (528, 140, 715, 595), "List-II: four vector triangles (i) to (iv), each formed by the vectors A, B and C; in (i) A points up on the left, B runs along the lower side to the right and C along the top side to the right; in (ii) C and B are on the left and right sides and A along the base; in (iii) A points down on the left, C along the top and B along the lower side; in (iv) C points down on the left, A along the top and B along the lower side"),
    r"List-I: (a) \(\vec{C} - \vec{A} - \vec{B} = 0\); (b) \(\vec{A} - \vec{C} - \vec{B} = 0\); (c) \(\vec{B} - \vec{A} - \vec{C} = 0\); (d) \(\vec{A} + \vec{B} = -\vec{C}\)",
    "Choose the correct answer from the options given below"),
  opts(r"(a) \(\rightarrow\) (iii), (b) \(\rightarrow\) (ii), (c) \(\rightarrow\) (iv), (d) \(\rightarrow\) (i)",
       r"(a) \(\rightarrow\) (iv), (b) \(\rightarrow\) (iii), (c) \(\rightarrow\) (i), (d) \(\rightarrow\) (ii)",
       r"(a) \(\rightarrow\) (i), (b) \(\rightarrow\) (iv), (c) \(\rightarrow\) (ii), (d) \(\rightarrow\) (iii)",
       r"(a) \(\rightarrow\) (iv), (b) \(\rightarrow\) (i), (c) \(\rightarrow\) (iii), (d) \(\rightarrow\) (ii)"),
  ["B"],
  p(r"(I) \(\vec{A} + \vec{C} = \vec{B}\)",
    r"(II) \(\vec{A} + \vec{B} + \vec{C} = 0\)",
    r"(III) \(\vec{A} - \vec{B} - \vec{C} = 0\)",
    r"(IV) \(\vec{A} + \vec{B} - \vec{C} = 0\)"))

q(4, "Dual Nature of Radiation and Matter",
  p(r"A particle of mass 4M at rest disintegrates into two particles of mass M and 3M respectively having non zero velocities. The ratio of de-Broglie wavelength of particle of mass M to that of mass 3M will be"),
  opts(r"\(1 : \sqrt{3}\)", "3 : 1", "1 : 1", "1 : 3"),
  ["C"],
  p(r"\(\lambda = \frac{h}{P}\)",
    "here momentum is same for both",
    r"\(\frac{\lambda_{2m}}{\lambda_m} = \frac{1}{1}\)"))

q(5, "Ray Optics and Optical Instruments",
  p(r"A ray of laser of a wavelength 630 nm is incident at an angle of \(30^\circ\) at the diamond-air interface. It is going from diamond to air. The refractive index of diamond is 2.42 and that of air is 1. Choose the correct option."),
  opts(r"angle of refraction is \(30^\circ\)", r"angle of refraction is \(24.41^\circ\)", "refraction is not possible", r"angle of refraction is \(53.4^\circ\)"),
  ["C"],
  p(img(5, 4, (165, 145, 430, 320), "a ray inside diamond (mu = 2.42, below the horizontal interface) meeting the interface at 30 degrees to the dashed normal, with vacuum (mu = 1) above"),
    r"Critical angle \(C = \sin^{-1}\left(\frac{1}{2.42}\right) = 24.4^\circ\)",
    r"Given Incident angle \(30^\circ > C\)",
    "So there is TIR at interface",
    "ray will not get refrected"))

at(4)

q(6, "Electromagnetic Waves",
  p(r"In amplitude Modulation, the message signal",
    r"\(V_m(t) = 10\sin(2\pi \times 10^5 t)\) volts and",
    "Carrier signal",
    r"\(V_C(t) = 20\sin(2\pi \times 10^7 t)\) volts and",
    r"The modulated signal now contains the message signal with lower side band and upper side band frequency, therefore the bandwidth of modulated signal is \(\alpha\) kHz. The value of is \(\alpha\) is :"),
  opts("50 kHz", "200 kHz", "100 kHz", "0"),
  ["B"],
  p(r"Band width \(= 2f_m\)",
    r"\(= 2 \times 10^5\) Hz \(= 200\) kHz"))

q(7, "Nuclei",
  p(r"The half-life of \(^{198}\mathrm{Au}\) is 3 days. If atomic weight of \(^{198}\mathrm{Au}\) is 198 g/mol then the activity of 2 mg \(^{198}\mathrm{Au}\) is [in disintegration/second]"),
  opts(r"\(2.67 \times 10^{12}\)", r"\(6.06 \times 10^{18}\)", r"\(32.36 \times 10^{12}\)", r"\(16.18 \times 10^{12}\)"),
  ["D"],
  p(r"No. of Nuclei \(= \frac{m}{M} \cdot N_A = \frac{2\times 10^{-3}}{198} \times 6.02 \times 10^{23}\)",
    r"\(A_0 = \lambda N_0 = \frac{0.693}{3 \times 24 \times 60 \times 60} \times \frac{2\times 10^{-3}}{198} \times 6.02 \times 10^{23}\)",
    r"\(1618 \times 10^{-8} \times 10^{18} = 16.18 \times 10^{12}\)"))

q(8, "System of Particles and Rotational Motion",
  p(r"Given below are two statements : one is labelled as <b>Assertion A</b> and the other is labelled as <b>Reason R.</b>",
    r"<b>Assertion A:</b> Moment of inertia of a circular disc of mass 'M' and radius 'R' about X, Y axes (passing through its plane) and Z-axis which is perpendicular to its plane were found to be \(I_X\), \(I_Y\) &amp; \(I_Z\) respectively. The respective radii of gyration about all the three axes will be the same.",
    r"<b>Reason R :</b> A rigid body making rotational motion has fixed mass and shape.",
    "In the light of the above statements, choose the most appropriate answer from the options given below :"),
  opts("Both A and R are correct and R is the correct explanation of A.",
       "Both A and R are correct but R is NOT the correct explanation of A.",
       "A is not correct but R is correct.",
       "A is correct but R is not correct."),
  ["C"],
  None)

at(5)

q(9, "Electromagnetic Waves",
  p(r"A linearly polarized electromagnetic wave in vacuum is \(E = 3.1\cos[(1.8)z - (5.4 \times 10^6)t]\,\hat{i}\) N/C is incident normally on a perfectly reflecting wall at z = a. Choose the correct option"),
  opts(r"The frequency of electromagnetic wave is \(54 \times 10^4\) Hz",
       r"The reflected wave will be \(3.1\cos[(1.8)z + (5.4 \times 10^6)t]\,\hat{i}\) N/C",
       r"The transmitted wave will be \(3.1\cos[(1.8)z - (5.4 \times 10^6)t]\,\hat{i}\) N/C",
       "The wavelength is 5.4 m"),
  ["B"],
  p(r"\(\omega = 5.6 \times 10^3\)",
    r"\(2\pi f = 5.6 \times 10^3\)",
    r"\(f = \frac{5.6\times 10^3}{2\pi} = \frac{5.6\times 10^3}{2\times 3.14} = 891.7\) Hz",
    r"\(C = f\lambda\)",
    r"\(\lambda = \frac{c}{f} = \frac{3\times 10^8}{891.7} = 3.36 \times 10^5\) m",
    "Reflecting wave",
    r"\(E = 3.1\cos[(1.8)z + (5.4 \times 10^6)t]\,\hat{i}\) N/C"),
  note="The working uses \\(\\omega = 5.6 \\times 10^3\\), not the \\(5.4 \\times 10^6\\) of the question; it does not change the answer. Kept as printed.")

q(10, "Thermal Properties of Matter",
  p("Two different metal bodies A and B of equal mass are heated at a uniform rate under similar conditions. The variation of temperature of the bodies is graphically represented as shown in the figure. The ratio of specific heat capacities is:",
    img(10, 5, (395, 750, 795, 1010), "temperature (degrees C, marks at 30, 60, 90, 120, 150) against time t (s, marks 1 to 8); line A rises from the origin to 120 at t = 3 s and then stays flat to t = 5 s; line B rises from the origin to 90 at t = 6 s and then stays flat to t = 8 s")),
  opts(r"\(\frac{3}{4}\)", r"\(\frac{4}{3}\)", r"\(\frac{8}{3}\)", r"\(\frac{3}{8}\)"),
  ["D"],
  p(r"\(Q = nC\Delta T\)",
    r"\(\frac{dQ}{dt} = nC\frac{dT}{dt}\)",
    "Rate of heat is same for both gases",
    r"So, \(n_1 C_1\left(\frac{dT}{dt}\right)_1 = n_2 C_2\left(\frac{dT}{dt}\right)_2\)",
    r"\(\frac{C_1}{C_2} = \frac{\left(\frac{dT}{dt}\right)_2}{\left(\frac{dT}{dt}\right)_1} = \frac{\frac{90}{6}}{\frac{120}{3}} = \frac{90\times 3}{120 \times 6} = \frac{3}{8}\)"))

at(6)

q(11, "Mechanical Properties of Solids",
  p(r"Two wires of same length and radius are joined end to end and loaded. The Young's modulii of the materials of the two wires are \(Y_1\) and \(Y_2\). The combination behaves as a single wire then its Young's modulus is"),
  opts(r"\(Y = \frac{Y_1 Y_2}{Y_1 + Y_2}\)", r"\(Y = \frac{Y_1 Y_2}{2(Y_1 + Y_2)}\)", r"\(Y = \frac{2Y_1 Y_2}{3(Y_1 + Y_2)}\)", r"\(Y = \frac{2Y_1 Y_2}{Y_1 + Y_2}\)"),
  ["D"],
  p(img(11, 6, (165, 345, 810, 455), "two wires of equal length l joined end to end, of Young's moduli Y1 and Y2, replaced by a single wire of length 2l and Young's modulus Y"),
    r"\(K = \frac{K_1 K_2}{K_1 + K_2}\)",
    r"\(\frac{YA}{2\ell} = \frac{\frac{Y_1 A}{\ell} \times \frac{Y_2 A}{\ell}}{\frac{Y_1 A}{\ell} + \frac{Y_2 A}{\ell}}\)",
    r"\(Y = \frac{2Y_1 Y_2}{Y_1 + Y_2}\)"))

q(12, "Gravitation",
  p(r"The minimum and maximum distances of a planet revolving around the Sun are \(x_1\) and \(x_2\). If the minimum speed of the planet on its trajectory is \(v_0\) then its maximum speed will be:"),
  opts(r"\(\frac{v_0 x_2^2}{x_1^2}\)", r"\(\frac{v_0 x_2}{x_1}\)", r"\(\frac{v_0 x_1}{x_2}\)", r"\(\frac{v_0 x_1^2}{x_2^2}\)"),
  ["B"],
  p(img(12, 6, (210, 905, 530, 1045), "an elliptical orbit with the Sun at a focus; the planet at the far end of the major axis has speed V0 at distance x, and at the near end has speed V at distance y"),
    "By angular momentum conservation",
    r"\(mv_0 x_2 = mvx_1\)",
    r"\(v = \frac{v_0 x_2}{x_1}\)"))

q(13, "Thermodynamics",
  p(r"For a gas \(C_P - C_V = R\) in a state P and \(C_P - C_V = 1.10\,R\) in a state Q, \(T_P\) and \(T_Q\) are the temperature in two different state P and Q respectively. Then"),
  opts(r"\(T_P > T_Q\)", r"\(T_P = T_Q\)", r"\(T_P = 0.9\,T_Q\)", r"\(T_P \lt T_Q\)"),
  ["A"],
  p("At high temperature gas behaves has ideal gas."))

at(7)

q(14, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p("Identify the logic operation carried out",
    img(14, 7, (420, 140, 780, 269), "inputs A and B each go to a NAND gate (two NAND gates), and the outputs of the two NAND gates are the inputs of a NOR-type gate (OR gate with a bubble) whose output is Y")),
  opts("OR", "NOR", "NAND", "AND"),
  ["D"],
  None)

q(15, "Dual Nature of Radiation and Matter",
  p(r"What should be the order of arrangement of de-Broglie wavelength of electron (\(\lambda_e\)), an \(\alpha\)-particle (\(\lambda_\alpha\)) and proton (\(\lambda_p\)) given that all have the same kinetic energy ?"),
  opts(r"\(\lambda_e = \lambda_p > \lambda_\alpha\)", r"\(\lambda_e \lt \lambda_p \lt \lambda_\alpha\)", r"\(\lambda_e = \lambda_p = \lambda_\alpha\)", r"\(\lambda_e > \lambda_p > \lambda_\alpha\)"),
  ["D"],
  p(r"\(\lambda = \frac{h}{\sqrt{2m\,K.E.}} \Rightarrow \lambda \propto \frac{1}{\sqrt{m}}\)",
    r"\(m_\alpha > m_p > m_e\), so \(\lambda_e > \lambda_p > \lambda_\alpha\)"))

q(16, "Current Electricity",
  p(r"In the given figure, there is a circuit of potentiometer of length AB = 10 m. The resistance per unit length of 0.1\(\Omega\) per cm. Across AB, a battery of emf E and internal resistance r is connected. The maximum value of emf measured by this potentiometer is :",
    img(16, 7, (455, 635, 735, 835), "a potentiometer wire AB with a jockey J at 550 cm from A and 450 cm from B, joined through a galvanometer G to a cell E with internal resistance r; below, a 6 V battery in series with a 20 ohm resistor and a key K is connected across AB")),
  opts("2.25 V", "6 V", "5 V", "2.75V"),
  ["C"],
  p("At zero deflection",
    r"The maximum value of E that can be measured \(= V_{AB}\)",
    r"\(V_{AB} = \frac{6}{100 + 20} \times 100 = 5\) V"))

q(17, "Motion in a Straight Line",
  p(r"Water droplets are coming from an open tap at a particular rate. The spacing between a droplets observed at \(4^{th}\) second after its fall to the next droplet is 34.3 m. At what rate the droplets are coming from the tap ? (Take g = 9.8 m/s<sup>2</sup>)"),
  opts("1 drop/second", "1 drop/7seconds", "2 drops/second", "3 drops/2seconds"),
  ["A"],
  p(r"Let next drop after t sec distance travelled by \(I^{st}\) drop in 4 sec. is \(S_1 = \frac{1}{2}at^2 = 78.4\) m (t should be less then 4 sec) distance travelled by succeeding drop in \(4 - t\) sec",
    r"\(S_2 = \frac{1}{2}a(4 - t)^2\)",
    r"\(S_1 - S_2 = 34.3\)",
    r"\(78.4 - 4.9(4 - t)^2 = 34.3\)",
    r"\((4 - t)^2 = 9\); \(4 - t = 3\)",
    r"\(t = 1\) sec"))

at(8)

q(18, "Electrostatic Potential and Capacitance",
  p(r"A parallel plate capacitor with plate area 'A' and distance of separation d is filled with a dielectric. What is the capacity of the capacitor when permittivity of the dielectric varies as :",
    r"\(\varepsilon(x) = \varepsilon_0 + kx\), for \(\left(0 \lt x \leq \frac{d}{2}\right)\)",
    r"\(\varepsilon(x) = \varepsilon_0 + k(d - x)\), for \(\left(\frac{d}{2} \leq x \leq d\right)\)"),
  opts(r"\(\frac{kA}{2\ell n\left(\frac{2\varepsilon_0 + kd}{2\varepsilon_0}\right)}\)",
       r"\(\left(\varepsilon_0 + \frac{kd}{2}\right)^{2/kA}\)",
       r"\(\frac{kA}{2}\ell n\left(\frac{2\varepsilon_0}{2\varepsilon_0 - kd}\right)\)",
       "0"),
  ["A"],
  p(img(18, 8, (175, 520, 600, 825), "a parallel plate capacitor with plates a distance d apart, the midpoint marked so each half is d/2, and a thin strip of thickness dx at distance x from the left plate"),
    r"\(\frac{1}{C_{eq}} \Rightarrow \int \frac{dx}{A\varepsilon}\)",
    r"\(\Rightarrow \int_0^{d/2} \frac{dx}{A(\varepsilon_0 + kx)} + \int_{d/2}^{d} \frac{dx}{A[\varepsilon_0 + k(d - x)]}\)",
    r"\(\Rightarrow \frac{1}{A}\left\{\frac{1}{k}[\ell n(\varepsilon_0 + kx)]_0^{d/2} + \frac{1}{k}[\ell n(\varepsilon_0 + k(d - x))]_{d/2}^{d}\right\}\)",
    r"\(\Rightarrow \frac{1}{Ak} \times 2\ell n\frac{\varepsilon_0 + \frac{kd}{2}}{\varepsilon_0} \Rightarrow C_{eq} = \frac{kA}{2\ell n\left(\frac{2\varepsilon_0 + kd}{2\varepsilon_0}\right)}\)"))

at(9)

q(19, "Laws of Motion",
  p(r"Two billiard balls of equal mass 30 g strike a right wall with same speed of 108 kmph (as shown) but at different angles. If the balls get reflected with the same speed then the ratio of the magnitude of impulses imparted to ball 'a' and ball 'b' by the wall along 'X' direction is :",
    img(19, 9, (395, 250, 795, 420), "two balls approaching a vertical wall (axis XY with X perpendicular to it); ball (a) arrives along X'X with speed u and rebounds straight back; ball (b) arrives along X'X-direction at 45 degrees to the normal and is reflected at 45 degrees on the other side")),
  opts(r"\(\sqrt{2} : 1\)", r"\(1 : \sqrt{2}\)", "2 : 1", "1 : 1"),
  ["A"],
  p("ratio of impulse",
    r"\(\frac{J_1}{J_2} = \frac{\Delta P_1}{\Delta P_2} = \frac{m(u + u)}{m\left(\frac{u}{\sqrt{2}} + \frac{u}{\sqrt{2}}\right)} = \sqrt{2} : 1\)"))

q(20, "Wave Optics",
  p(r"In the Young's double slit experiment, the distance between the slits varies in time as \(d(t) = d_0 + a_0\sin\omega t\); where \(d_0\), \(\omega\) and \(a_0\) are constants. The difference between the largest fringe width and the smallest fringe width obtained over time is given as :"),
  opts(r"\(\frac{2\lambda D a_0}{(d_0^2 - a_0^2)}\)", r"\(\frac{2\lambda D(d_0)}{(d_0^2 - a_0^2)}\)", r"\(\frac{\lambda D}{d_0 + a_0}\)", r"\(\frac{\lambda D}{d_0^2}a_0\)"),
  ["A"],
  p(r"Fringe width \(= \frac{D\lambda}{d}\)",
    r"\(\beta = \frac{D\lambda}{(d_0 + a_0\sin\omega t)}\)",
    r"\(\beta_{max} - \beta_{sin}\)",
    r"\(\Rightarrow \frac{D\lambda}{d_0 - a_0} - \frac{D\lambda}{d_0 + a_0}\)",
    r"\(\Rightarrow D\lambda\left[\frac{d_0 + a_0 - d_0 + a_0}{d_0^2 + a_0^2}\right]\)",
    r"\(= \frac{2\lambda D a_0}{(d_0^2 - a_0^2)}\)"),
  note="The working prints \\(\\beta_{sin}\\) for \\(\\beta_{min}\\) and \\(d_0^2 + a_0^2\\) in the denominator before the final line, which has \\(d_0^2 - a_0^2\\); neither changes the answer. Kept as printed.")

at(10)

q(21, "Experimental Skills",
  p(r"Student A and student B used two screw gauges of equal pitch and 100 equal circular divisions to measure the radius of a given wire. The actual value of the radius of the wire is 0.322 cm. The absolute value of the difference between the final circular scale readings observed by the students A and B is _____. [Figures shows position of reference 'O' when jaws of screw gauge are closed] Given pitch = 0.1 cm.",
    img(21, 10, (428, 375, 762, 600), "two screw gauge circular scales with the reference mark O above; in screw gauge (A) the scale is marked 0, 5, 10 with the mark O at division 5; in screw gauge (B) the scale is marked 90, 92, 95 with the mark O at division 92")),
  [], {"value": 13, "tolerance": 0},
  p("The difference between the two student reading",
    "= difference between zero error.",
    r"\(= 5 - (-8) = 13\)"),
  note=NUM)

q(22, "Magnetism and Matter",
  p(r"The value of aluminum susceptibility is \(2.2 \times 10^{-5}\). The percentage increase in the magnetic field if space within a current carrying toroid is filled with aluminum is \(\frac{x}{10^4}\). Then the value of x is _____."),
  [], {"value": 22, "tolerance": 0},
  p(r"\(\mu_r = 1 + \chi\)",
    r"\(\Delta\mu_r = \Delta\chi\)",
    r"also \(B \propto \mu_r\)",
    r"\(B = k\mu_r\) (k = constant)",
    r"% change \(= \frac{\Delta B}{B} \times 100 = \frac{k(\Delta\mu_r)}{k\mu_r} \times 100 = \frac{2.2\times 10^{-5}}{1} \times 100 = 0.022\)",
    r"\(x = 22\)"),
  note=NUM + " The working prints the percentage as 0.022; it is 0.0022 (= 22/10^4). The answer 22 is right.")

q(23, "System of Particles and Rotational Motion",
  p(r"A body of mass 2 kg moving with a speed of 4 m/s, makes an elastic collision with another body at rest and continues to move in the original direction but with one fourth of its initial speed. The speed of the two body centre of mass is \(\frac{x}{10}\) m/s. Then the value of x is ______"),
  [], {"value": 25, "tolerance": 0},
  p("From linear momentum conservation",
    r"\(2 \times 4 + 0 = 2 \times 1 + m_2 v_2\)",
    "From the definition of elastic collision",
    r"\(v_2 - v_1 = e(u_1 - u_2)\)",
    r"\(v_2 - 1 = 1(4 - 0)\)",
    r"\(v_2 = 5\)",
    r"\(8 = 2 + m_2 \times 5\)",
    r"\(m_2 = 6/5\)",
    r"\(V_{cm} = \frac{m_1 v_1 + m_2 v_2}{m_1 + v_2} = \frac{2\times 4 + 0}{2 + \frac{6}{5}} = 2.5\) m/s",
    r"\(x = 25\)"),
  note=NUM)

q(24, "System of Particles and Rotational Motion",
  p(r"A particle of mass 'm' is moving in time 't' on a trajectory given by \(\vec{r} = 10\alpha t^2\hat{i} + 5\beta(t - 5)\hat{j}\) Where \(\alpha\) and \(\beta\) are dimensional constants.",
    "The angular momentum of the particle becomes the same as it was for t = 0 at time t = _____ seconds."),
  [], {"value": 10, "tolerance": 0},
  p(r"\(\vec{r} = 10\alpha t^2\hat{i} + 5\beta(t - 5)\hat{j}\)",
    r"\(\vec{v} = 20\alpha t\,\hat{i} + 5\beta\hat{j}\)",
    r"\(\vec{L} = m(\vec{r} \times \vec{v})\)",
    r"\(\vec{L} = m\left(10\alpha t^2\hat{i} + 5\beta(t - 5)\hat{j}\right) \times \left(20\alpha t\hat{i} + 5\beta\hat{j}\right)\)",
    r"at t = 0, \(\vec{L} = 0\)",
    "At any time t",
    r"\(\vec{L} = m\left(50\alpha\beta t\,\hat{k} - 100\alpha\beta(t - 5)\right)\hat{k}\)",
    r"\(0 = 50\,m\,\alpha\beta\,[t - 2(t - 5)]\,\hat{k}\)",
    r"\(\Rightarrow t - 2t + 10 = 0\)",
    r"\(\Rightarrow t = 10\) sec"),
  note=NUM + " The working drops a factor t in the cross product (it should read 50αβt² − 100αβt(t − 5), which gives the same t = 10 s) and the question prints 'a and b' for α and β; the answer is unaffected.")

q(25, "Electromagnetic Induction",
  p(r"An inductor of 10mH is connected to a 20V battery through a resistor of 10 k\(\Omega\) and a switch. After a long time, when maximum current is set up in the circuit, the current is switched off. The current in the circuit after 1 \(\mu\)s is \(\frac{x}{100}\) mA. Then x is equal to ____. (Take \(e^{-1} = 0.37\))"),
  [], {"value": 74, "tolerance": 0},
  p(r"\(i_0 = \frac{20}{10\times 10^{3}} = 2\) mA",
    r"\(i = i_0 e^{-Rt/L}\)",
    r"\(\frac{Rt}{L} = \frac{10\times 10^{3} \times 10^{-6}}{10\times 10^{-3}} = 1\)",
    r"\(i = 2 \times e^{-1} = 2 \times 0.37 = 0.74\) mA \(= \frac{74}{100}\) mA",
    r"\(x = 74\)"),
  key="Verified on review (printed key: 74)",
  note=NUM + " The source prints the time as 1 ms, which with R = 10 kOhm and L = 10 mH (time constant 1 microsecond) would leave almost no current; it was restored to 1 microsecond, the time constant. Then i = 2 mA x e^-1 = 0.74 mA = 74/100 mA, x = 74. The working, which used R = 10 ohm and amperes, was corrected.")

at(12)

q(26, "Work, Energy and Power",
  p(r"A pendulum bob has a speed of 3 m/s at its lowest position. The pendulum is 50 cm long. The speed of bob, when the length makes an angle of \(60^\circ\) to the vertical will be (g = 10 m/s<sup>2</sup>)____ m/s."),
  [], {"value": 2, "tolerance": 0},
  p(r"\(\frac{1}{2}mu^2 = \frac{1}{2}mv^2 + mg\ell(1 - \cos 60^\circ)\)",
    r"\(u^2 = v^2 + 2g\ell(1 - \cos 60^\circ)\)",
    r"\(9 = v^2 + 20 \times 1/2 \times 1/2\)",
    r"\(9 = v^2 + 5\)",
    r"\(v = 2\) m/s"),
  note=NUM)

q(27, "Electric Charges and Fields",
  p(r"A particle of mass 1 mg and charge q is lying at the mid-point of two stationary particle kept at a distance 2m when each is carrying same charge q. If the free charged particle is displaced from its equilibrium position through distance x (x &lt;&lt; 1m). The particle executes SHM. Its angular frequency of oscillation will be _____ \(\times 10^5\) rad/s if \(q^2 = 10\,\mathrm{C}^2\)"),
  [], {"value": 6000, "tolerance": 0},
  p(r"\(F_{net} = \frac{Kq^2}{(1 - x)^2} - \frac{Kq^2}{(1 + x)^2} = Kq^2\left[\frac{4x}{(1^2 - x^2)^2}\right]\)",
    r"\(a = \frac{4Kq^2 x}{m}\)",
    r"\(\omega = 2\sqrt{\frac{Kq^2}{m}} = 2 \times \sqrt{\frac{9\times 10^9 \times 10}{10^{-6}}} = 6000\)"),
  note=NUM + " The working ends with 6000 without the factor 10^5; the value is 6 \\(\\times 10^8\\) rad/s = 6000 \\(\\times 10^5\\) rad/s, so the answer 6000 is right.")

q(28, "Oscillations",
  p(r"In the reported figure, two bodies A and B of masses 200 g and 800 g are attached with the system of springs. Springs are kept in a stretched position with some extension when the system is released. The horizontal surface is assumed to be frictionless. The angular frequency will be ______ rad/s when k = 20 N/m.",
    img(28, 12, (315, 1000, 885, 1105), "block A of mass 200 g on the left and block B of mass 800 g on the right, joined by spring S1 of constant k and spring S2 of constant 4k in series, on a horizontal frictionless surface")),
  [], {"value": 10, "tolerance": 0},
  p(r"\(\mu = \frac{m_1 m_2}{m_1 + m_2} \Rightarrow \frac{200\times 800}{200 + 800} = 160\) g \(= 0.16\) kg",
    r"\(K_{eq} = \frac{k_1 k_2}{k_1 + k_2} = \frac{4k\times k}{4k + k} = \frac{4}{5}k = \frac{4}{5}\times 20 = 16\) N/m",
    r"\(\omega = \sqrt{\frac{K_{eq}}{\mu}} = \sqrt{\frac{16}{0.16}} = 10\)"),
  note=NUM)

at(13)

q(29, "Electromagnetic Induction",
  p(r"A circular conducting coil of radius 1m is being heated by the change of magnetic field \(\vec{B}\) passing perpendicular to the plane in which the coil is laid. The resistance of the coil is 2\(\mu\Omega\). The magnetic field is slowly switched off such that its magnitude changes in time as",
    r"\(B = \frac{4}{\pi}\times 10^{-3}\,\mathrm{T}\left(1 - \frac{t}{100}\right)\)",
    "The energy dessipated by the coil before the magnetic field is switched off completely is E = ____ mJ."),
  [], {"value": 80, "tolerance": 0},
  p(r"\(\varepsilon = \left|-A\frac{dB}{dt}\right|\)",
    r"\(\varepsilon = \pi(1)^2 \times \frac{4}{\pi}\times\frac{10^{-3}}{100}\)",
    r"\(\varepsilon = 4 \times 10^{-5}\) v",
    "When B = 0, t = 100",
    r"Energy \(= \frac{\varepsilon^2}{R}\times t = \frac{16\times 10^{-10}}{2\times 10^{-6}}\times 100 = 8\times 10^{-2} = 80\) mJ"),
  note=NUM)

q(30, "Current Electricity",
  p(r"An electric bulb rated as 200 W at 100 V is used in a circuit having 200 V supply. The resistance R that must be put in series with the bulb so that the bulb delivers the same power is ____\(\Omega\)."),
  [], {"value": 50, "tolerance": 0},
  p(r"\(P = \frac{V^2}{R}\)",
    r"\(200 = \frac{(100)^2}{R}\)",
    r"\(R = 50\,\Omega\)",
    img(30, 13, (175, 850, 480, 1105), "a series circuit: a 200 V battery, a resistor R_L and a bulb across which the voltage is 100 V"),
    "Current through bulb",
    r"\(i = \frac{100}{50} \Rightarrow 2\) A",
    r"\(V_L = 100\)",
    r"\(R_L = \frac{100}{2} = 50\,\Omega\)"),
  note=NUM)

paper.save()
