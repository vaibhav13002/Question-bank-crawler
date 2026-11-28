"""8 Apr 2023 Shift 1, Physics (Q31-Q60 as printed), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2023-04-08-s1-phy")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(31, "Electromagnetic Waves",
  p(r"A TV transmitting antenna is 98 m high and the receiving antenna is at the ground level. If the radius of the earth is 6400 km, the surface area covered by the transmitting antenna is approximately:"),
  opts(r"1240 km<sup>2</sup>", r"3942 km<sup>2</sup>", r"4868 km<sup>2</sup>", r"1549 km<sup>2</sup>"),
  ["B"],
  p(r"\(d = \sqrt{2Rh}\)",
    r"\(A = \pi d^2 = \pi(2Rh) = 2\pi Rh\)",
    r"\(= 2\pi \times 6400 \times 10^3 \times 98\)",
    r"\(= 2 \times 22/7 \times 64 \times 98 \times 10^5\)",
    r"\(= 39424 \times 10^5 = 3942.4 \times 10^6\ \mathrm{m^2} = 3942\ \mathrm{km^2}\)"))

q(32, "Waves",
  p(r"The engine of a train moving with speed 10 ms<sup>&minus;1</sup> towards a platform sounds a whistle at frequency 400 Hz. The frequency heard by a passenger inside the train is: (neglect air speed. Speed of sound in air = 330 ms<sup>&minus;1</sup>)"),
  opts("412 Hz", "388 Hz", "400 Hz", "200 Hz"),
  ["C"],
  p(r"\(f' = \frac{(V + V_W)}{(V + V_W) - V_S} \cdot f\)",
    r"\(= \frac{330 + 10}{330 + 10 - 120} \times 300 = \frac{340}{220} \times 300 = \frac{17}{11} \times 300 = \frac{5100}{11} = 464\) Hz"),
  status="NEEDS_REVIEW",
  note="The printed working uses a source speed of 120 and a frequency of 300 Hz, which are not in the question, and ends at 464 Hz, which is not the keyed answer. The passenger is moving with the source, so the heard frequency is 400 Hz (option 3), as keyed by NTA and Resonance. Answer kept as printed; the solution does not match the question.")

q(33, "Electric Charges and Fields",
  p(r"Graphical variation of electric field due to a uniformly charged insulating solid sphere of radius R, with distance r from the centre O is represented by:",
    img(33, 2, (460, 815, 565, 910), "sphere with centre O and radius R drawn from O to the surface")),
  opts(img(33, 2, (200, 915, 410, 1075), "graph of E against r: E rises as a curve up to r = R and then falls as a straight line"),
       img(33, 2, (635, 915, 825, 1085), "graph of E against r: E rises as a curve up to r = R and then stays constant"),
       img(33, 2, (200, 1090, 415, 1265), "graph of E against r: E is constant up to r = R and then falls as a curve"),
       img(33, 2, (635, 1100, 830, 1265), "graph of E against r: E rises as a straight line up to r = R and then falls as a curve")),
  ["D"],
  p(r"\(E \propto r\) \(\rightarrow\) Inside",
    r"\(E \propto \frac{1}{r^2}\) outside"))

at(3)

q(34, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p(r"For the logic circuit shown, the output waveform at Y is :",
    img(34, 3, (190, 150, 920, 355), "input waveforms A (low until t = 2, then high) and B (high between t = 1 and 2, low from 2 to 3, high from 3 to 4), and a circuit in which A and B each go through a NAND gate whose outputs feed a third NAND gate with output Y")),
  opts(img(34, 3, (200, 360, 470, 465), "waveform: high from t = 0 to 1 and then low"),
       img(34, 3, (630, 362, 910, 465), "waveform: high throughout"),
       img(34, 3, (195, 475, 470, 560), "waveform: low until t = 1 and then high"),
       img(34, 3, (630, 475, 910, 560), "waveform: low throughout")),
  ["C"],
  p(img(34, 3, (130, 650, 700, 870), "NAND gates with both inputs joined give A-bar and B-bar, which feed a NAND gate with output equal to A + B"),
    r"\(\overline{\overline{A} \cdot \overline{B}} = A + B\)"))

q(35, "Laws of Motion",
  p(r"At any instant the velocity of a particle of mass 500 g is \((2t\hat{i} + 3t^2\hat{j})\) ms<sup>&minus;1</sup>. If the force acting on the particle at t = 1 s is \((\hat{i} + x\hat{j})\) N. Then the value of x will be:"),
  opts("6", "3", "4", "2"),
  ["B"],
  p(r"\(\vec{v} = 2t\hat{i} + 3t^2\hat{j}\)",
    "Acceleration of the particle at time t",
    r"\(\vec{a} = \frac{d\vec{v}}{dt} = 2\hat{i} + 6t\,\hat{j}\)",
    r"at time t = 1 sec. \(\vec{a} = 2\hat{i} + 6\hat{j}\)",
    "So Force on the particle will be",
    r"\(\vec{F} = m\vec{a}\)",
    r"\(\Rightarrow \vec{F} = 0.5\,(2\hat{i} + 6\hat{j})\) \(\Rightarrow \vec{F} = \frac{1}{2}(2\hat{i} + 6\hat{j})\) \(\Rightarrow \vec{F} = \hat{i} + 3\hat{j}\)",
    "So value of x is 3."))

at(4)

q(36, "Units and Measurement",
  p(r"Dimension of \(\frac{1}{\mu_0 \epsilon_0}\) should be equal to"),
  opts(r"\(T^2/L^2\)", r"\(T/L\)", r"\(L/T\)", r"\(L^2/T^2\)"),
  ["D"],
  p(r"Speed \(= \frac{1}{\sqrt{\mu_0\varepsilon_0}}\)",
    r"\(\Rightarrow \frac{1}{\mu_0\varepsilon_0} = (\text{Speed})^2\) &amp; \(\frac{1}{\mu_0\varepsilon_0} = [LT^{-1}]^2 = L^2T^{-2}\)"))

q(37, "Ray Optics and Optical Instruments",
  p("In a reflecting telescope, a secondary mirror is used to:"),
  opts("reduce the problem of mechanical support", "remove spherical aberration", "make chromatic aberration zero",
       "move the eyepiece outside the telescopic tube"),
  ["D"],
  p(img(37, 4, (190, 642, 436, 772), "reflecting telescope: incident rays strike the objective mirror, reflect to a convex secondary mirror and pass through a hole in the objective mirror to the eyepiece outside the tube", level=245),
    "Telescopes with mirror objectives are called reflecting telescopes. They have several advantages. First, there is no chromatic aberration in a mirror. Second, if a parabolic reflecting surface is chosen, spherical aberration is also removed. Mechanical support is much less of a problem since a mirror weighs much less than a lens of equivalent optical quality, and can be supported over its entire back surface, not just over its rim. One obvious problem with a reflecting telescope is that the objective mirror focusses light inside the telescope tube. One must have an eyepiece and the observer right there, obstructing some light (depending on the size of the observer cage). This is what is done in the very large 200 inch (5.08 m) diameters, Mt. Palomar telescope, California. The viewer sits near the focal point of the mirror, in a small cage. Another solution to the problem is to deflect the light being focussed by another mirror. One such arrangement using a convex secondary mirror to focus the incident light, which now passes through a hole in the objective primary mirror, is shown"))

q(38, "Moving Charges and Magnetism",
  p("A charge particle moving in magnetic field B, has the components of velocity along B as well as perpendicular to B. The path of the charge particle will be :"),
  opts("Circular path", "Helical path with the axis perpendicular to the direction of magnetic field B",
       "Helical path with the axis along magnetic field B", "Straight along the direction of magnetic field B"),
  ["C"],
  p(img(38, 5, (190, 140, 540, 390), "velocity V at angle theta to the field B resolved into a component V parallel to B and a component V perpendicular to B, and a helical path wound around the direction of B")))

at(5)

q(39, "Electromagnetic Induction",
  p("Certain galvanometers have a fixed core made of non-magnetic metallic material. The function of this metallic material is"),
  opts("to bring the coil to rest quickly", "to make the magnetic field radial",
       "to produce large deflecting torque on the coil", "to oscillate the coil in magnetic field for longer period of time"),
  ["A"],
  p(r"Time varying \(\vec{B}\) \(\Rightarrow\) Induced \(\vec{E}\) \(\Rightarrow\) eddy current produced \(\Rightarrow\) energy loss \(\Rightarrow\) stop"))

q(40, "Units and Measurement",
  p(r"A cylindrical wire of mass (0.4 \(\pm\) 0.01) g has length (8 \(\pm\) 0.04) cm and radius (6 \(\pm\) 0.03) mm. The maximum error in its density will be:"),
  opts(r"4 %", r"1 %", r"3.5%", r"5%"),
  ["A"],
  p(r"\(\frac{\Delta\rho}{\rho} = \pm\left[\frac{\Delta m}{m} + 2\frac{\Delta r}{r} + \frac{\Delta\ell}{\ell}\right] \times 100\)",
    r"\(= \pm\left[\frac{0.003}{0.3} + 2\frac{(0.005)}{0.5} + \frac{0.006}{0.6}\right] \times 100 = \pm[1 + 2 + 1]\% = 4\%\)"),
  note="The printed working substitutes values (0.3, 0.5, 0.6 with errors 0.003, 0.005, 0.006) that are not those in the question, but the ratios are the same (1%, 0.5%, 0.5%), so the result of 4% is unaffected.")

q(41, "Current Electricity",
  p(r"In this figure the resistance of the coil of galvanometer G is 2 \(\Omega\). The emf of the cell is 4 V. The ratio of potential difference across \(C_1\) and \(C_2\) is:",
    img(41, 5, (480, 1060, 745, 1290), "bridge circuit with a 4 V cell: junctions A, B, C, D; 6 ohm resistor between A and B, capacitor C2 between B and D, capacitor C1 between A and C, 8 ohm resistor between C and D, and galvanometer G between B and C")),
  opts("1", r"\(\frac{3}{4}\)", r"\(\frac{5}{4}\)", r"\(\frac{4}{5}\)"),
  ["D"],
  p(r"\(V_{C_1} = i\,(6 + 2) = 8\,i\)",
    r"\(V_{C_2} = i\,(2 + 8) = 10i\)",
    r"So, \(\frac{V_{C_1}}{V_{C_2}} = \frac{8i}{10i} = \frac{8}{10} = \frac{4}{5}\)"))

at(6)

q(42, "Motion in a Plane",
  p("Two forces having magnitude A and A/2 are perpendicular to each other. The magnitude of their resultant is:"),
  opts(r"\(\frac{\sqrt{5}A}{4}\)", r"\(\frac{\sqrt{5}A^2}{2}\)", r"\(\frac{\sqrt{5}A}{2}\)", r"\(\frac{5A}{2}\)"),
  ["C"],
  p(img(42, 6, (180, 575, 420, 760), "two perpendicular forces, A/2 along the vertical axis and A along the horizontal axis, with the resultant F between them"),
    r"Net force \(F = \sqrt{A^2 + \left(\frac{A}{2}\right)^2} = \sqrt{A^2 + \frac{A^2}{4}} = A\sqrt{1 + \frac{1}{4}} = \frac{\sqrt{5}}{2}A\)"))

q(43, "Thermodynamics",
  p("Given below are two statements:",
    "<strong>Statement I:</strong> If heat is added to a system, its temperature must increase.",
    "<strong>Statement II:</strong> If positive work is done by a system in a thermodynamic process, its volume must increase.",
    "In the light of the above statements, choose the correct answer from the options given below"),
  opts("Statement I is false but Statement II is true", "Both Statement I and Statement II are false",
       "Both Statement I and Statement II are true", "Statement I is true but Statement II is false"),
  ["A"],
  p("Statement -I is false",
    r"\(W = P\,dv\)",
    r"\(\Rightarrow\) w = +ive \(\Rightarrow\) So dv = + ive"))

at(7)

q(44, "Nuclei",
  p(r"For a nucleus \({}^{A}_{Z}X\) having mass number A and atomic number Z",
    r"(A) The surface energy per nucleon (\(b_s\)) \(= -a_1 A^{2/3}\)",
    r"(B) The Coulomb contribution to the binding energy \(b_c = -a_2\,\frac{Z(Z-1)}{A^{4/3}}\)",
    r"(C) The volume \(b_v = a_3 A\)",
    "(D) Decrease in the binding energy is proportional to surface area.",
    r"(E) While estimating the surface energy, it is assumed that each nucleon interacts with 12 nucleons. (\(a_1\), \(a_2\) and \(a_3\) are constants)",
    "Choose the most appropriate answer from the options given below:"),
  opts("C, D only", "A, B, C, D only", "B, C only", "B, C, E only"),
  ["A"],
  p(r"(A) Surface Energy per nucleon \(b_s = -a_2\,\frac{A^{2/3}}{A} = -a_2 \times A^{-1/3}\)",
    r"(B) Coulomb contribution in BE \(\Rightarrow b_c = -a_3\,\frac{z(z-1)}{A^{1/3}}\)",
    r"(C) Volume energy \(\Rightarrow b_v = a_1 A\)",
    r"(D) Surface energy \(b_s = -a_2 A^{2/3}\)",
    r"\(b_s \propto\) surface area",
    r"\(b_s \propto R^2\)",
    r"\(R = R_0 A^{1/3}\)",
    r"\(b_s \propto A^{2/3}\)",
    "(E) In volume energy each nucleus interact with 12 nucleons, but in surface energy it in proportional to area."),
  note="The printed working names the constants differently from the question (it writes the surface term with a2, the Coulomb term with a3 and the volume term with a1, and uses A^{1/3} for the Coulomb term). The keyed answer (C, D only) is unaffected.")

q(45, "Dual Nature of Radiation and Matter",
  p(r"Proton (P) and electron (e) will have same de-Broglie wavelength when the ratio of their momentum is (assume, \(m_p = 1849\,m_e\)) :"),
  opts("43:1", "1 :1849", "1 : 43", "1 : 1"),
  ["D"],
  p(r"\(\lambda = \frac{h}{P}\)",
    r"\(\lambda \rightarrow\) same So P will also be same",
    r"So \(P_P : P_e = 1 : 1\)"))

q(46, "Gravitation",
  p("The weight of a body on the earth is 400 N. Then weight of the body when taken to a depth half of the radius of the earth will be:"),
  opts("Zero", "200 N", "300 N", "100 N"),
  ["B"],
  p(r"At a depth h \(g^1 = g\left(1 - \frac{h}{R}\right) = g\left(1 - \frac{R/2}{R}\right) = \frac{g}{2}\)",
    r"\(\Rightarrow mg^1 = \frac{mg}{2} = \frac{400}{2} = 200\) N"))

at(8)

q(47, "Mechanical Properties of Solids",
  p(r"An aluminium rod with Young's modulus \(Y = 7.0 \times 10^{10}\ \mathrm{N/m^2}\) undergoes elastic strain of 0.04%. The energy per unit volume stored in the rod in SI unit is:"),
  opts("5600", "8400", "11200", "2800"),
  ["A"],
  p(r"PE per unit volume \(= \frac{1}{2}\) stress \(\times\) strain",
    r"\(= \frac{1}{2}\,y\,(\text{strain})^2\)",
    r"\(= \frac{1}{2} \times 1.6 \times 10^7 \times (.0004)^2 = \frac{1}{2} \times 1.6 \times 10^7 \times 4 \times 4 \times 10^{-8} = 1.6 \times 8 \times 10^{-1} = 1.28\ \mathrm{J/m^3}\)"),
  status="NEEDS_REVIEW",
  note="The printed working uses Y = 1.6 x 10^7 instead of the 7.0 x 10^10 given in the question and ends at 1.28 J/m^3, which is not any option. With Y = 7.0 x 10^10 the energy density is 5600 J/m^3 (option 1), as keyed by NTA and Resonance. Answer kept as printed; the solution does not match the question.")

q(48, "Gravitation",
  p("Given below are two statements:",
    "<strong>Statement I :</strong> If E be the total energy of a satellite moving around the earth, then its potential energy will be E/2",
    "<strong>Statement II:</strong> The kinetic energy of a satellite revolving in an orbit is equal to the half the magnitude of total energy E.",
    "In the light of the above statements, choose the most appropriate answer from the options given below"),
  opts("Statement I is incorrect but Statement II is correct", "Statement I is correct but Statement II is incorrect",
       "Both Statement I and Statement II are correct", "Both Statement I and Statement II are incorrect"),
  ["D"],
  p(r"\(KE = -(M.E.) = -\frac{P.E.}{2}\)"))

q(49, "Motion in a Plane",
  p(r"Two projectiles A and B are thrown with initial velocities of 40 m/s and 60 m/s at angles \(30^\circ\) and \(60^\circ\) with the horizontal respectively. The ratio of their ranges respectively is (g = 10 m/s<sup>2</sup>)"),
  opts(r"\(2 : \sqrt{3}\)", "4 : 9", "1 : 1", r"\(\sqrt{3} : 2\)"),
  ["B"],
  p(r"For I<sup>st</sup> projectile \(R_1 = \frac{2u_xu_y}{g}\)",
    r"\(\Rightarrow R_1 = \frac{2 \times 20 \times 20\sqrt{3}}{10}\)",
    "For 2<sup>nd</sup> projectile",
    r"\(R_2 = \frac{2 \times 30 \times 30\sqrt{3}}{10}\)",
    r"So \(\frac{R_1}{R_2} = \frac{4}{9}\)"))

at(9)

q(50, "Kinetic Theory",
  p(r"An air bubble of volume 1 cm<sup>3</sup> rises from the bottom of a lake 40 m deep to the surface at a temperature of 12\(^\circ\)C. The atmospheric pressure is \(1 \times 10^5\) Pa, the density of water is 1000 kg/m<sup>3</sup> and g = 10 m/s<sup>2</sup>. There is no difference of the temperature of water at the depth of 40 m and on the surface. The volume of air bubble when it reaches the surface will be:"),
  opts(r"4 cm<sup>3</sup>", r"3 cm<sup>3</sup>", r"2 cm<sup>3</sup>", r"5 cm<sup>3</sup>"),
  ["D"],
  p(r"\(P_1V_1 = P_2V_2\)",
    r"\((P_0 + h\rho g) \times V_1 = P_0V_2\)",
    "after putting values",
    r"\(V_2 = 5\ \mathrm{cm^3}\)"))

q(51, "Waves",
  p("An organ pipe 40 cm long is open at both ends. The speed of sound in air is 360 ms<sup>&minus;1</sup>. The frequency of the second harmonic is ____ Hz."),
  [],
  {"value": 900, "tolerance": 0},
  p(r"\(F = \left(\frac{V}{2L}\right)2 = \frac{V}{L} = \frac{360}{40 \times 10^{-2}}\)",
    r"\(F = 900\) Hz"))

q(52, "Ray Optics and Optical Instruments",
  p(r"Two vertical parallel mirrors A and B are separated by 10 cm. A point object O is placed at a distance of 2 cm from mirror A. The distance of the second nearest image behind mirror A from the mirror A is ____ cm",
    img(52, 9, (520, 905, 650, 1135), "two vertical parallel mirrors A and B 10 cm apart with a point object O placed 2 cm from mirror A")),
  [],
  {"value": 18, "tolerance": 0},
  p(img(52, 9, (170, 1225, 360, 1385), "table of successive images between mirrors A and B at distances 2 and 8 (I), 18 and 12 (II), 22 and 28 (III), with arrows showing each reflection across a mirror 10 cm away")))

at(10)

q(53, "Magnetism and Matter",
  p(r"The magnetic intensity at the center of a long current carrying solenoid is found to be \(1.6 \times 10^3\ \mathrm{Am^{-1}}\). If the number of turns is 8 per cm, then the current flowing through the solenoid is ______ A."),
  [],
  {"value": 5, "tolerance": 0},
  p(r"\(B = \mu_0 nI\)",
    r"\(nI = B/\mu_0 = H\)",
    r"\(I = H/n = \frac{4}{8 \times 10^2} = 5.0\) mA"),
  status="NEEDS_REVIEW",
  note="The question data (H = 1.6 x 10^3 A/m, n = 8 per cm = 800 per m) give I = 2 A, not 5. The printed working substitutes H = 4 and gets 5.0 mA. Answer kept as printed (NTA and Resonance both 5); the question, working and key do not agree.")

q(54, "Work, Energy and Power",
  p(r"The momentum of a body is increased by 50%. The percentage increase in the kinetic energy of the body is ____ %"),
  [],
  {"value": 125, "tolerance": 0},
  p(r"\(KE = \frac{p^2}{2m}\)",
    r"\(KE' = \frac{(1.5p)^2}{2m} = 2.25\,\frac{p^2}{2m}\); % change in KE \(= \frac{2.25 - 1}{1} \times 100 = 125\%\)"))

q(55, "Alternating Current",
  p(r"An oscillating LC circuit consists of a 75 mH inductor and a 1.2 \(\mu\)F capacitor. If the maximum charge to the capacitor is 2.7 \(\mu\)C. The maximum current in the circuit will be _____mA"),
  [],
  {"value": 9, "tolerance": 0},
  p(r"\(I_0 = \frac{Q}{\sqrt{LC}} = \frac{2.7 \times 10^{-6}}{\sqrt{75 \times 10^{-3} \times 1.2 \times 10^{-6}}} = 9 \times 10^{-3} = 9\) mA"))

q(56, "Electrostatic Potential and Capacitance",
  p(r"An electric dipole of dipole moment is \(6.0 \times 10^{-6}\) Cm placed in a uniform electric field of \(1.5 \times 10^3\ \mathrm{NC^{-1}}\) in such a way that dipole moment is along electric field. The work done in rotating dipole by \(180^\circ\) in this field will be______mJ."),
  [],
  {"value": 18, "tolerance": 0},
  p(r"\(\theta_1 = 0^\circ\)",
    r"\(\theta_2 = 180^\circ\)",
    r"\(W = U_f - U_i = (-PE\cos 180^\circ) - (-PE\cos 0^\circ)\)",
    r"\(= 2PE\)",
    r"\(= 2 \times 6 \times 10^{-6} \times 3/2 \times 10^{+3}\)",
    r"\(= 18 \times 10^{-3}\) J \(= 18\) mJ"))

at(11)

q(57, "Current Electricity",
  p(r"A current of 2 A flows through a wire of cross-sectional area 25.0 mm<sup>2</sup>. The number of free electrons in a cubic meter are \(2.0 \times 10^{28}\). The drift velocity of the electrons is _______ \(\times 10^{-6}\ \mathrm{ms^{-1}}\) (given, charge on electron = \(1.6 \times 10^{-19}\) C)."),
  [],
  {"value": 25, "tolerance": 0},
  p(r"\(I = neAV_d\)",
    r"\(V_d = \frac{I}{neA} = \frac{2}{2 \times 10^{28} \times 1.6 \times 10^{-19} \times 25 \times 10^{-6}}\)",
    r"\(= 25 \times 10^{-6}\) m/s"))

q(58, "Nuclei",
  p("A nucleus with mass number 242 and binding energy per nucleon as 7.6 MeV breaks into two fragment each with mass number 121. If each fragment nucleus has binding energy per nucleon as 8.1 MeV, the total gain in binding energy is _____ MeV"),
  [],
  {"value": 121, "tolerance": 0},
  p(r"Gain in binding energy \(= 242\,(8.1 - 7.6)\) MeV",
    r"\(= 242 \times 0.5 = 121\) MeV"))

q(59, "System of Particles and Rotational Motion",
  p(r"The moment of inertia of a semi-circular ring about an axis, passing through the centre and perpendicular to the plane of ring, is \(\frac{1}{x}MR^2\), where R is the radius and M is the mass of the semi-circular ring. The value of x will be ____ ."),
  [],
  {"value": 1, "tolerance": 0},
  p(img(59, 11, (190, 810, 410, 955), "semi-circular ring of radius R with an element dm on it, and the axis through the centre perpendicular to the plane of the ring"),
    r"\(I = \int dm\,R^2\)  \(\Rightarrow I = R^2\int dm\)  \(\Rightarrow I = mR^2\)"))

q(60, "Mechanical Properties of Fluids",
  p(r"An air bubble of diameter 6 mm rises steadily through a solution of density 1750 kg/m<sup>3</sup> at the rate of 0.35 cm/s. The co-efficient of viscosity of the solution (neglect density of air) is _____Pas (given, g = 10 ms<sup>&minus;2</sup>)."),
  [],
  {"value": 10, "tolerance": 0},
  p("Viscous force = Buoyancy force",
    r"\(6\pi\eta rv = \rho Vg\)",
    r"\(\eta = \frac{\rho vg}{6\pi rv}\)",
    r"\(\eta = \frac{\rho(4/3\pi r^3) \times g}{6\pi rv}\)",
    r"after putting values \(\eta = 10\) pas"))

paper.save()
