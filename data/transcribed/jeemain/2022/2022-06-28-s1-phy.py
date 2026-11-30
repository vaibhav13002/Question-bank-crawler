"""28 Jun 2022 Shift 1, Physics (Q1-Q30 as printed), from Resonance's questions-and-solutions PDF (answers only, no worked solutions)."""
from transcribe.kit import Paper, opts, p

paper = Paper("2022-06-28-s1-phy")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(1, "Units and Measurement",
  p("Given below are two statements : One is labelled as <b>Assertion A</b> and the other is labelled as <b>Reason R</b>.",
    r"<u>Assertion A</u> : Product of Pressure (P) and time (t) has the same dimension as that of coeffcient of viscosity.",
    r"<u>Reason R</u> : Coefficient of viscosity = \(\frac{\text{Force}}{\text{Velocity gradient}}\)",
    "Choose the correct answer from the options given below :"),
  opts(r"Both <b>A</b> and <b>R</b> true, and <b>R</b> is correct explanation of <b>A</b>.",
       r"Both <b>A</b> and <b>R</b> are true but <b>R</b> is NOT the correct explanation of <b>A</b>.",
       r"<b>A</b> is true but <b>R</b> is false.",
       r"<b>A</b> is false but <b>R</b> is true."),
  ["C"], None)

q(2, "Work, Energy and Power",
  p(r"A particle of mass \(m\) is moving in a circular path of constant radius \(r\) such that its centripetal acceleration (\(a\)) is varying with time \(t\) as \(a = k^2 r t^2\), where \(k\) is a constant. The power delivered to the particle by the force acting on it is given as"),
  opts("zero", r"\(mk^2r^2t^2\)", r"\(mk^2r^2t\)", r"\(mk^2rt\)"),
  ["C"], None)

q(3, "Oscillations",
  p(r"Motion of a particle in \(x\)&ndash;\(y\) plane is described by a set of following equations \(x = 4\sin\left(\frac{\pi}{2} - \omega t\right)\) m and \(y = 4\sin(\omega t)\) m. The path of the particle will be :"),
  opts("circular", "helical", "parabolic", "elliptical"),
  ["A"], None)

at(3)

q(4, "System of Particles and Rotational Motion",
  p("Match List-I with List-II",
    "<table><tr><th></th><th>List - I</th><th></th><th>List - II</th></tr>"
    r"<tr><td>A.</td><td>Moment of inertia of solid sphere of radius R about any tangent.</td><td>I.</td><td>\(\frac{5}{3}MR^2\)</td></tr>"
    r"<tr><td>B.</td><td>Moment of inertia of hollow sphere of radius (R) about any tangent.</td><td>II.</td><td>\(\frac{7}{5}MR^2\)</td></tr>"
    r"<tr><td>C.</td><td>Moment of inertia of circular ring of radius (R) about its diameter.</td><td>III.</td><td>\(\frac{1}{4}MR^2\)</td></tr>"
    r"<tr><td>D.</td><td>Moment of inertia of circular disc of radius (R) about any diameter.</td><td>IV.</td><td>\(\frac{1}{2}MR^2\)</td></tr></table>",
    "Choose the correct answer from the options given below :"),
  opts("A-II, B-I, C-IV, D-III", "(option not printed in the source)", "(option not printed in the source)", "(option not printed in the source)"),
  ["A"], None,
  status="NEEDS_REVIEW",
  note="Options missing: the PDF prints the question and its answer (A) but not the options. The matching is verified: solid sphere about a tangent 2/5 + 1 = 7/5 MR^2 (II), hollow sphere 2/3 + 1 = 5/3 MR^2 (I), ring about a diameter 1/2 MR^2 (IV), disc about a diameter 1/4 MR^2 (III), i.e. A-II, B-I, C-IV, D-III. To finish: copy options B, C and D from the official paper (28 Jun 2022 Shift 1, Physics Q4) and check that A-II, B-I, C-IV, D-III is option A.")

q(5, "Gravitation",
  p(r"Two planets A and B of equal mass are having their period of revolutions \(T_A\) and \(T_B\) such that \(T_A = 2T_B\). These planets are revolving in the circular orbits of radii \(r_A\) and \(r_B\) respectively. Which out of the following would be the correct relationship of their orbits?"),
  opts(r"\(2r_A^2 = r_B^3\)", r"\(r_A^3 = 2r_B^3\)", r"\(r_A^3 = 4r_B^3\)",
       r"\(T_A^2 - T_B^2 = \frac{\pi^2}{GM}\left(r_B^3 - 4r_A^3\right)\)"),
  ["C"], None)

at(4)

q(6, "Mechanical Properties of Fluids",
  p(r"A water drop of diameter 2 cm is broken into 64 equal droplets. The surface tension of water is 0.075 N/m. In this process the gain in surface energy will be :"),
  opts(r"\(2.8 \times 10^{-4}\) J", r"\(1.5 \times 10^{-3}\) J", r"\(1.9 \times 10^{-4}\) J", r"\(9.4 \times 10^{-5}\) J"),
  ["A"], None)

q(7, "Thermodynamics",
  p("Given below are two statements :",
    r"<u>Statement &ndash; I</u> : When \(\mu\) amount of an ideal gas undergoes adiabatic change from state \((P_1, V_1, T_1)\) to state \((P_2, V_2, T_2)\), then work done is \(W = \frac{\mu R (T_2 - T_1)}{1 - \gamma}\), where \(\gamma = \frac{C_p}{C_V}\) and \(R\) = universal gas constant.",
    r"<u>Statement &ndash; II</u> : In the above case, when work is done on the gas, the temperature of the gas would rise.",
    "Choose the correct answer from the options given below :"),
  opts("Both statement-I and statement-II are true.", "Both statement-I and statement-II are false.",
       "Statement-I is true but statement-II is false.", "Statement-I is false but statement-II is true."),
  ["A"], None)

at(5)

q(8, "Electric Charges and Fields",
  p("Given below are two statements :",
    "Statement-I : A point charge is brought in an electric field. The value of electric field at a point near to the charge may increase if the charge is positive.",
    "Statement-II : An electric dipole is placed in a non-uniform electric field. The net electric force on the dipole will not be zero.",
    "Choose the correct answer from the options given below :"),
  opts("Both statement-I and statement-II are true.", "Both statement-I and statement-II are false.",
       "Statement-I is true but statement-II is false.", "Statement-I is false but statement-II is true."),
  ["A"], None)

q(9, "Electric Charges and Fields",
  p(r"The three charges \(q/2\), \(q\) and \(q/2\) are placed at the corners A, B and C of a square of side 'a' as shown in figure. The magnitude of electric field (E) at the corner D of the square, is :",
    img(9, 5, (180, 738, 365, 885), "a square ABCD with A at top left, D at top right, B at bottom left and C at bottom right; charge q/2 at A, charge q at B and charge q/2 at C", level=225)),
  opts(r"\(\frac{q}{4\pi\epsilon_0 a^2}\left(\frac{1}{\sqrt{2}} + \frac{1}{2}\right)\)",
       r"\(\frac{q}{4\pi\epsilon_0 a^2}\left(1 + \frac{1}{\sqrt{2}}\right)\)",
       r"\(\frac{q}{4\pi\epsilon_0 a^2}\left(1 - \frac{1}{\sqrt{2}}\right)\)",
       r"\(\frac{q}{4\pi\epsilon_0 a^2}\left(\frac{1}{\sqrt{2}} - \frac{1}{2}\right)\)"),
  ["A"], None)

at(6)

q(10, "Moving Charges and Magnetism",
  p("An infinitely long hollow conducting cylinder with radius R carries a uniform current along its surface.",
    "Choose the correct representation of magnetic field (B) as a function of radial distance (r) from the axis of cylinder."),
  opts(img(10, 6, (215, 265, 445, 410), "graph of B against r: B rises linearly from the origin up to r = R, then stays constant"),
       img(10, 6, (215, 430, 445, 565), "graph of B against r: B rises linearly from the origin to a peak at r = R, then falls off with r"),
       img(10, 6, (215, 595, 475, 755), "graph of B against r: B is constant from the origin up to r = R, then falls off with r"),
       img(10, 6, (225, 795, 470, 950), "graph of B against r: B is zero up to r = R, then jumps to a maximum at r = R and falls off with r")),
  ["D"], None)

at(7)

q(11, "Electromagnetic Waves",
  p(r"A radar sends an electromagnetic signal of electric field (\(E_o\)) = 2.25 V/m and magnetic field (\(B_o\)) = \(1.5 \times 10^{-8}\) T which strikes a target on line of sight at a distance of 3 km in a medium. After that, a part of signal (echo) reflects back towards the radar with same velocity and by same path. If the signal was transmitted at time t=0 from radar, then after how much time echo will reach to the radar?"),
  opts(r"\(2.0 \times 10^{-5}\) s", r"\(4.0 \times 10^{-5}\) s", r"\(1.0 \times 10^{-5}\) s", r"\(8.0 \times 10^{-5}\) s"),
  ["B"], None)

q(12, "Ray Optics and Optical Instruments",
  p(r"The refracting angle of a prism is A and refractive index of the material of the prism is \(\cot(A/2)\). Then the angle of minimum deviation will be -"),
  opts(r"\(180 - 2A\)", r"\(90 - A\)", r"\(180 + 2A\)", r"\(180 - 3A\)"),
  ["A"], None)

q(13, "Ray Optics and Optical Instruments",
  p(r"The aperture of the objective is 24.4 cm. The resolving power of this telescope, if a light of wavelength 2440 &Aring; is used to see the object will be :"),
  opts(r"\(8.1 \times 10^{6}\)", r"\(10.0 \times 10^{7}\)", r"\(8.2 \times 10^{5}\)", r"\(1.0 \times 10^{-8}\)"),
  ["C"], None)

at(8)

q(14, "Dual Nature of Radiation and Matter",
  p(r"The de Broglie wavelengths for an electron and a photon are \(\lambda_e\) and \(\lambda_p\) respectively. For the same kinetic energy of electron and photon, which of the following presents the correct relation between the de Broglie wavelengths of two ?"),
  opts(r"\(\lambda_p \propto \lambda_e^2\)", r"\(\lambda_p \propto \lambda_e\)", r"\(\lambda_p \propto \sqrt{\lambda_e}\)", r"\(\lambda_p \propto \sqrt{\frac{1}{\lambda_e}}\)"),
  ["A"], None)

q(15, "Nuclei",
  p(r"The Q-value of a nuclear reaction and kinetic energy of the projectile particle, \(K_p\) are related as :"),
  opts(r"\(Q = K_p\)", r"\((K_p + Q) \lt 0\)", r"\(Q \lt K_p\)", r"\((K_p + Q) \gt 0\)"),
  ["D"], None)

q(16, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p("In the following circuit, the correct relation between output (Y) and inputs A and B will be :",
    img(16, 8, (180, 905, 680, 1160), "a circuit with inputs A and B each through a diode (D1, D2) to a common point X, a resistor R from X to a 10 V battery whose other end is at V = 0, and X connected through a resistor to the base of an npn transistor whose emitter is at V = 0 and whose collector, with a resistor R_C and a 5 V battery, gives the output Y")),
  opts(r"\(Y = AB\)", r"\(Y = A + B\)", r"\(Y = \overline{AB}\)", r"\(Y = \overline{A + B}\)"),
  ["C"], None)

at(9)

q(17, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p("For using a multimeter to identify diode from electrical components, choose the correct statement out of the following about the diode :"),
  opts("It is two terminal device which conducts current in both directions.",
       "It is two terminal device which conducts current in one direction only",
       "It does not conduct current gives an initial deflection which decays to zero.",
       "It is three terminal device which conducts current in one direction only between central terminal and either of the remaining two terminals"),
  ["B"], None)

q(18, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p("Given below are two statements : One is labelled as <b>Assertion A</b> and the other is labelled as <b>Reason R</b>.",
    "<b>Assertion A</b> : n-p-n transistor permits more current than a p-n-p transistor.",
    "<b>Reason R</b> : Electrons have greater mobility as a charge carrier.",
    "Choose the correct answer from the options given below :"),
  opts(r"Both <b>A</b> and <b>R</b> true, and <b>R</b> is correct explanation of <b>A</b>.",
       r"Both <b>A</b> and <b>R</b> are true but <b>R</b> is NOT the correct explanation of <b>A</b>.",
       r"<b>A</b> is true but <b>R</b> is false.",
       r"<b>A</b> is false but <b>R</b> is true."),
  ["A"], None)

q(19, "Electromagnetic Waves",
  p("Match List-I with List-II",
    "<table><tr><th></th><th>List - I</th><th></th><th>List - II</th></tr>"
    "<tr><td>A.</td><td>Television signal</td><td>I.</td><td>03 KHz</td></tr>"
    "<tr><td>B.</td><td>Radio signal</td><td>II.</td><td>20 KHz</td></tr>"
    "<tr><td>C.</td><td>High Quality Music</td><td>III.</td><td>02 MHz</td></tr>"
    "<tr><td>D.</td><td>Human speech</td><td>IV.</td><td>06 MHz</td></tr></table>",
    "Choose the correct answer from the options given below :"),
  opts("A-I, B-II, C-III, D-IV", "A-IV, B-III, C-I, D-II", "A-IV, B-III, C-II, D-I", "A-I, B-II, C-IV, D-III"),
  ["C"], None)

at(10)

q(20, "Waves",
  p("The velocity of sound in a gas, in which two wavelengths 4.08m and 4.16m produce 40 beats in 12s, will be :"),
  opts(r"282.8 ms<sup>&minus;1</sup>", r"175.5 ms<sup>&minus;1</sup>", r"353.6 ms<sup>&minus;1</sup>", r"707.2 ms<sup>&minus;1</sup>"),
  ["D"], None)

q(21, "Work, Energy and Power",
  p(r"A pendulum is suspended by a string of length 250 cm. The mass of the bob of the pendulum is 200 g. The bob is pulled aside until the string is at \(60^\circ\) with vertical as shown in the figure. After releasing the bob, the maximum velocity attained by the bob will be ________ ms<sup>&minus;1</sup>. (if g = 10 m/s<sup>2</sup>)",
    img(21, 10, (185, 910, 440, 1150), "a pendulum of string length l = 250 cm hanging from a ceiling, with the bob pulled aside so the string makes 60 degrees with the vertical; the lowest position of the bob is shown")),
  [], {"value": 5, "tolerance": 0}, None)

at(11)

q(22, "Current Electricity",
  p(r"A meter bridge setup is shown in the figure. It is used to determine an unknown resistance R using a given resistor of 15 \(\Omega\). The galvanometer (G) shows null deflection when tapping key is at 43 cm mark from end A. If the end correction for end A is 2 cm, then the determined value of R will be ____________ \(\Omega\).",
    img(22, 11, (180, 235, 550, 455), "a meter bridge: a 5 V battery and key K across the wire AB, a galvanometer G joined to the jockey, the 15 ohm resistor in the left gap and the unknown resistor R in the right gap")),
  [], {"value": 19, "tolerance": 0}, None)

q(23, "Current Electricity",
  p(r"Current measured by the ammeter (A) in the reported circuit when no current flows through 10 \(\Omega\) resistance, will be __________ A.",
    img(23, 11, (185, 605, 415, 830), "a Wheatstone bridge with arms R and 4 ohm on top, 3 ohm and 6 ohm at the bottom and a 10 ohm resistor as the middle arm, joined to a 36 V battery in series with an ammeter")),
  [], {"value": 10, "tolerance": 0}, None)

q(24, "Alternating Current",
  p(r"An AC source is connected to an inductance of 100 mH, a capacitance of 100 \(\mu\)F and a resistance of 120 \(\Omega\) as shown in figure. The time in which the resistance having a thermal capacity 2 J/&deg;C will get heated by 16&deg;C is ___________ s.",
    img(24, 11, (180, 1050, 475, 1195), "a series circuit of a 100 mH inductor, a 100 microfarad capacitor and a 120 ohm resistor connected to an AC source V = 20 root 2 sin(100 t)")),
  [], {"value": 15, "tolerance": 0}, None)

at(12)

q(25, "System of Particles and Rotational Motion",
  p(r"The position vector of 1 kg object is \(\vec{r} = (3\hat{i} - \hat{j})\) m and its velocity \(\vec{v} = (3\hat{j} + \hat{k})\) ms<sup>&minus;1</sup>. The magnitude of its angular momentum is \(\sqrt{x}\) Nm where \(x\) is"),
  [], {"value": 91, "tolerance": 0}, None)

q(26, "System of Particles and Rotational Motion",
  p(r"A man of 60 kg is running on the road and suddenly jumps into a stationary trolly car of mass 120 kg. Then, the trolly car starts moving with velocity 2 ms<sup>&minus;1</sup>. The velocity of the running man was __________ ms<sup>&minus;1</sup>, when he jumps into the car."),
  [], {"value": 6, "tolerance": 0}, None)

q(27, "Laws of Motion",
  p(r"A hanging mass M is connected to a four times bigger mass by using a string-pulley arrangement, as shown in the figure. The bigger mass is placed on a horizontal ice-slab and being pulled by 2 Mg force. In this situation, tension in the string is \(\frac{x}{5}\)Mg for x = ________________. Neglect mass of the string and friction of the block (bigger mass) with ice slab.",
    "(Given g = acceleration due to gravity)",
    img(27, 12, (180, 790, 535, 940), "a block of mass 4M on a horizontal ice slab pulled to the left by a force 2Mg, joined by a string over a pulley at the right edge of the slab to a hanging mass M")),
  [], {"value": 6, "tolerance": 0}, None)

q(28, "Kinetic Theory",
  p(r"The total internal energy of two mole monoatomic ideal gas at temperature T = 300 K will be __________ J. (Given R = 8.31 J/mol.K)"),
  [], {"value": 7479, "tolerance": 0}, None)

q(29, "Moving Charges and Magnetism",
  p(r"A singly ionized magnesium atom (A=24) ion is accelerated to kinetic energy 5 keV, and is projected perpendicularly into a magnetic field B of the magnitude 0.5 T. The radius of path formed will be __________ cm."),
  [], {"value": 10, "tolerance": 0}, None)

at(13)

q(30, "Alternating Current",
  p(r"A telegraph line of length 100 km has a capacity of 0.01 \(\mu\)F/km and it carries an alternating current at 0.5 kilo cycle per second. If minimum impedance is required, then the value of the inductance that needs to be introduced in series is ______________ mH. (if \(\pi = \sqrt{10}\))"),
  [], {"value": 100, "tolerance": 0}, None)

paper.save()
