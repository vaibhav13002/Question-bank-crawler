"""10 Apr 2023 Shift 2, Physics (Q31-Q60 as printed), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2023-04-10-s2-phy")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(31, "Current Electricity",
  p("In a metallic conductor, under the effect of applied electric field, the free electrons of the conductor"),
  opts("move in the straight line path in the same direction", "drift from higher potential to lower potential.",
       "move in the curved paths from lower potential to higher potential",
       "move with the uniform velocity throughout from lower potential to higher potential"),
  ["C"],
  p("Motion of electron is random as well as drift opposite to field i.e. from low potential to high potential."))

q(32, "Units and Measurement",
  p(r"In an experiment with vernier calipers of least count 0.1 mm, when two jaws are joined together the zero of vernier scale lies right to the zero of the main scale and 6th division of vernier scale coincides with the main scale division. While measuring the diameter of a spherical bob, the zero of vernier scale lies in between 3.2 cm and 3.3 cm marks, and 4th division of vernier scale coincides with the main scale division. The diameter of bob is measured as"),
  opts("3.22", "3.25", "3.18", "3.26"),
  ["C"],
  p(r"Zero error \(= 0 + 0.01 \times 6 = 0.06\) cm",
    r"Reading \(= 3.2 + 0.01 \times 4 = 3.24\) cm",
    r"Diameter \(= 3.24 - 0.06 = 3.18\) cm"))

q(33, "Electrostatic Potential and Capacitance",
  p(r"The distance between two plates of a capacitor is d and its capacitance is \(C_1\), when air is the medium between the plates. If a metal sheet of thickness \(\frac{2d}{3}\) and of the same area as plate is introduced between the plates, the capacitance of the capacitor becomes \(C_2\). The ratio \(\frac{C_2}{C_1}\) is"),
  opts("4:1", "2:1", "3:1", "1:1"),
  ["C"],
  p(r"\(C_1 = \frac{A\varepsilon_0}{d}\)",
    r"\(C_2 = \frac{A\varepsilon_0}{(d - t) + \frac{t}{K}} = \frac{A\varepsilon_0}{\left(d - \frac{2d}{3}\right) + \frac{2d}{3(\infty)}} = \frac{3A\varepsilon_0}{d}\)",
    r"\(\therefore \frac{C_2}{C_1} = 3\)"))

at(3)

q(34, "Dual Nature of Radiation and Matter",
  p(r"The variation of stopping potential (\(V_0\)) as a function of frequency (\(\nu\)) of the incident light for a metal is shown in figure. The work function of the surface is",
    img(34, 3, (405, 205, 800, 520), "graph of stopping potential V_0 in volt (vertical axis, marks 1 to 3) against frequency in units of 10^14 Hz (horizontal axis, marks 1 to 10); the straight line starts on the frequency axis at 5 x 10^14 Hz and rises to about 2.5 V at about 11 x 10^14 Hz")),
  opts("2.98 eV", "1.36 eV", "2.07 eV", "18.6 eV"),
  ["C"],
  p(r"\(W = \frac{6.63 \times 10^{-34} \times 5 \times 10^{14}}{1.6 \times 10^{-19}}\) eV",
    r"\(= 2.07\) eV"))

q(35, "Nuclei",
  p(r"The half life of a radioactive substance is T. The time taken, for disintegrating \(\frac{7}{8}\)th part of its original mass will be"),
  opts("T", "3T", "8T", "2T"),
  ["B"],
  p(r"\(\frac{1}{8}\)th part will remain so 3 half life i.e. 3T time taken."))

q(36, "Electromagnetic Waves",
  p(r"The amplitude of magnetic field in an electromagnetic wave propagating along y-axis is \(6.0 \times 10^{-7}\) T. The maximum value of electric field in the electromagnetic wave is"),
  opts(r"\(180\ \mathrm{Vm^{-1}}\)", r"\(2 \times 10^{15}\ \mathrm{Vm^{-1}}\)", r"\(5 \times 10^{14}\ \mathrm{Vm^{-1}}\)", r"\(6.0 \times 10^{-7}\ \mathrm{Vm^{-1}}\)"),
  ["A"],
  p(r"\(E = CB\)",
    r"\(= 3 \times 10^8 \times 6 \times 10^{-7}\)",
    r"\(= 180\) V/m"))

at(4)

q(37, "Motion in a Plane",
  p(r"Two projectiles are projected at \(30^\circ\) and \(60^\circ\) with the horizontal with the same speed. The ratio of the maximum height attained by the two projectiles respectively is :"),
  opts(r"\(1 : \sqrt{3}\)", "1 : 3", r"\(2 : \sqrt{3}\)", r"\(\sqrt{3} : 1\)"),
  ["B"],
  p(r"\(\frac{h_1}{h_2} = \frac{\frac{u^2\sin^2 30^\circ}{2g}}{\frac{u^2\sin^2 60^\circ}{2g}} = \frac{1}{3}\)"))

q(38, "Mechanical Properties of Solids",
  p(r"Young's moduli of the material of wires A and B are in the ratio of 1:4, while its area of cross section are in the ratio of 1:3. If the same amount of load is applied to both the wires, the amount of elongation produced in the wires A and B will in the ratio of",
    "[Assume length of wires A and B are same]"),
  opts("36: 1", "1: 36", "1:12", "12: 1"),
  ["D"],
  p(r"\(\frac{F}{A} = y\left(\frac{\Delta L}{L}\right)\)",
    r"\(\frac{\Delta L_1}{\Delta L_2} = \frac{A_2}{A_1} \times \frac{y_2}{y_1} = \frac{3}{1} \times \frac{4}{1} = 12\)"))

q(39, "Magnetism and Matter",
  p("Given below are two statements :",
    r"<strong>Statement I</strong> : For diamagnetic substance, \(-1 \le \chi \lt 0\), where \(\chi\) is the magnetic susceptibility.",
    "<strong>Statement II</strong> : Diamagnetic substances when placed in an external magnetic field, tend to move from stronger to weaker part of the field.",
    "In the light of the above statements, choose the correct answer from the options given below"),
  opts("Statement I is incorrect but Statement II is true", "Statement I is correct but Statement II is false",
       "Both Statement I and Statement II are False", "Both Statement I and Statement II are true"),
  ["D"],
  p("For diamagnetic substance, susceptibility is small and negative so they tend to move from stronger to weaker part of field when placed in external magnetic field."))

at(5)

q(40, "Motion in a Straight Line",
  p(r"A person travels x distance with velocity \(v_1\) and then x distance with velocity \(v_2\) in the same direction. The average velocity of the person is v, then the relation between v, \(v_1\) and \(v_2\) will be"),
  opts(r"\(\frac{2}{v} = \frac{1}{v_1} + \frac{1}{v_2}\)", r"\(\frac{1}{v} = \frac{1}{v_1} + \frac{1}{v_2}\)", r"\(v = v_1 + v_2\)", r"\(v = \frac{v_1 + v_2}{2}\)"),
  ["A"],
  p(r"\(v_{avg} = \frac{2x}{\frac{x}{v_1} + \frac{x}{v_2}} = \frac{2v_1v_2}{v_1 + v_2} \Rightarrow \frac{2}{v_{avg}} = \frac{1}{v_1} + \frac{1}{v_2}\)"))

q(41, "Electromagnetic Induction",
  p("A bar magnet is released from rest along the axis of a very long vertical copper tube. After some time the magnet will"),
  opts("move down with an acceleration equal to g", "oscillate inside the tube", "move down with almost constant speed",
       "move down with an acceleration greater than g"),
  ["C"],
  p("Because of negligible net force, bar magnet will move with almost constant speed as weight will almost balance with large magnetic force due to induction."))

q(42, "Kinetic Theory",
  p("A gas mixture consists of 2 moles of oxygen and 4 moles of neon at temperature T. Neglecting all vibrational modes, the total internal energy of the system will be,"),
  opts("11 RT", "4RT", "8RT", "16RT"),
  ["A"],
  p(r"\(U = \frac{5}{2} \times 2 \times RT + \frac{3}{2} \times 4 \times RT = 11RT\)"))

q(43, "Wave Optics",
  p(r"The ratio of intensities at two points P and Q on the screen in a Young's double slit experiment where phase difference between two waves of same amplitude are \(\frac{\pi}{3}\) and \(\frac{\pi}{2}\) respectively are"),
  opts("3:1", "1:3", "3:2", "2: 3"),
  ["C"],
  p(r"We know \(I_R = I_1 + I_2 + 2\sqrt{I_1 I_2}\cos\phi\)",
    r"\(I_A = I + I + 2I\cos 60^\circ = 3I\)",
    r"Similarly \(I_B = I + I + 2I\cos 90^\circ = 2I\)",
    r"\(\therefore \frac{I_A}{I_B} = \frac{3}{2}\)"))

at(6)

q(44, "Thermodynamics",
  p("A gas is compressed adiabatically, which one of the following statement is NOT true."),
  opts("The change in the internal energy is equal to the work done on the gas", "The temperature of the gas increases",
       "There is no heat supplied to the system", "There is no change in the internal energy"),
  ["D"],
  p(r"\(\Delta Q = \Delta U + \Delta W\)",
    r"\(\Delta Q = 0\)",
    r"\(\Delta U = -\Delta W\)",
    r"gas is compressed so \(\Delta W\) is negative",
    r"and \(\Delta U\) will be positive so \(\Delta T\) will also be positive"))

q(45, "Gravitation",
  p("Given below are two statement:",
    "<strong>statement I</strong> : Rotation of the earth shows effect on the value of acceleration due to gravity (g)",
    "<strong>statement II</strong> : The effect of rotation of the earth on the value of 'g' at the equator is minimum and that at the pole is maximum.",
    "In the light of the above statements, choose the correct answer from the options given below"),
  opts("Both statement I and statement II are false", "statement I and true but statement II is false",
       "Both statement I and statement II are true", "statement I is false but statement II is true"),
  ["B"],
  p(img(45, 6, (185, 1112, 380, 1325), "the earth as a circle of radius R rotating with angular velocity omega about the vertical axis; a point P on its surface is at latitude angle theta above the horizontal equatorial line through the centre"),
    r"\(g_p = g_0\left[1 - \omega^2 R\cos^2\theta\right]\)"),
  note="Option (2) is printed 'statement I and true but statement II is false' (read as 'statement I is true'); it is kept as printed. The printed working has g_0 outside the bracket in the formula as written, which is kept.")

at(7)

q(46, "Oscillations",
  p(r"For a periodic motion represented by the equation",
    r"\(y = \sin\omega t + \cos\omega t\)",
    "the amplitude of the motion is"),
  opts(r"\(\sqrt{2}\)", "1", "2", "0.5"),
  ["A"],
  p(img(46, 7, (180, 390, 450, 590), "phasor diagram: a horizontal phasor of length 1 and a vertical phasor of length 1 drawn from the same point, with a right-angle mark between them; their resultant of magnitude A = root 2 makes an angle pi/4 with the horizontal and its tip is joined to the tips of both by dashed lines"),
    r"Phasor diagram",
    r"\(y = \sin\omega t + \sin\left(\omega t + \frac{\pi}{2}\right) = \sqrt{2}\sin\left[\omega t + \frac{\pi}{4}\right]\)"))

q(47, "Laws of Motion",
  p("Given below are two statements: one is labelled as Assertion A and the other is labelled as Reason R",
    "<strong>Assertion A</strong> : An electric fan continues to rotate for some time after the current is switched off.",
    "<strong>Reason R</strong> : Fan continues to rotate due to inertia of motion.",
    "In the light of above statements, choose the most appropriate answer from the options given below."),
  opts("Both A and R are correct but R is NOT the correct explanation of A", "A is correct but R is not correct",
       "Both A and R are correct and R is the correct explanation of A", "A is not correct but R is correct"),
  ["C"],
  p("Fan will retard after current is switched off and stop after some time"))

q(48, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p("A message signal of frequency 3kHz is used to modulate a carrier signal of frequency 1.5 MHz. The bandwidth of the amplitude modulated wave is"),
  opts("6 MHz", "6 kHz", "3 MHz", "3 kHz"),
  ["B"],
  p(r"band width \(= 2f_m = 2 \times 3 = 6\) kHz"))

at(8)

q(49, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p(r"If each diode has a forward bias resistance of 25 \(\Omega\) in the below circuit,",
    img(49, 8, (415, 180, 780, 470), "a 5 V battery in series with a 25 ohm resistor feeds three parallel branches, each a diode in series with a 125 ohm resistor: D1 and D3 point forward in the direction of the current, D2 points the opposite way; the currents are I_1 from the battery, I_2 in the lowest branch (D3), I_3 in the middle branch (D2) and I_4 in the top branch (D1)"),
    "which of the following options is correct:"),
  opts(r"\(\frac{I_2}{I_3} = 1\)", r"\(\frac{I_1}{I_2} = 1\)", r"\(\frac{I_3}{I_4} = 1\)", r"\(\frac{I_1}{I_2} = 2\)"),
  ["D"],
  p(img(49, 8, (260, 710, 615, 1020), "the equivalent circuit: the top branch (125 ohm) carries i_4 = i/2, the middle branch is open because its diode is reverse biased so i_3 = 0, the lower branch (125 ohm) carries i_2 = i/2, and the battery branch with the 25 ohm resistor carries i_1 = i"),
    r"\(i_3 = 0\)",
    r"\(i_1 = i\)",
    r"\(i_2 = i_4 = i/2\)",
    r"\(\therefore \frac{i_1}{i_2} = \frac{i}{i/2} = 2\)"))

at(9)

q(50, "Gravitation",
  p(r"The time period of a satellite revolving above earth's surface at a height equal to R will be (given \(g = \pi^2\ \mathrm{m/s^2}\), R = radius of earth)"),
  opts(r"\(\sqrt{4R}\)", r"\(\sqrt{2R}\)", r"\(\sqrt{8R}\)", r"\(\sqrt{32R}\)"),
  ["D"],
  p(r"\(\therefore V = \sqrt{\frac{GM}{R + h}} = \sqrt{\frac{GM}{R + R}} = \sqrt{\frac{GM}{2R}}\)",
    r"\(\therefore T = \frac{2\pi[2R]}{V_0} = \frac{4\pi R}{\sqrt{GM}} \times \sqrt{2R} = \left(\frac{4\sqrt{2}\pi}{\sqrt{GM}}\right) \times R^{3/2} = \frac{4\sqrt{2}\pi}{\sqrt{gR^2}}R^{3/2}\)",
    r"\(T = \sqrt{32R}\)"))

q(51, "Electromagnetic Induction",
  p(r"A square loop of side 2.0 cm is placed inside a long solenoid that has 50 turns per centimetre and carries a sinusoidally varying current of amplitude 2.5A and angular frequency 700 rad \(\mathrm{s^{-1}}\). The central axes of the loop and solenoid coincide. The amplitude of the emf induced in the loop is \(x \times 10^{-4}\) V. The value of x is (Take, \(\pi = \frac{22}{7}\))"),
  [],
  {"value": 44, "tolerance": 0},
  p(r"\(\phi = BA = \mu_0 niA = \mu_0 nAi_0\sin\omega t\)",
    r"\(\varepsilon = \mu_0 ni_0\omega A\cos\omega t\)",
    r"\(\varepsilon_0 = \mu_0 ni_0\omega A = 4 \times \frac{22}{7} \times 10^{-7} \times \frac{50}{10^{-2}} \times 2.5 \times 700 \times 4 \times 10^{-4} = 44 \times 10^{-4}\)"))

q(52, "Oscillations",
  p("A rectangular block of mass 5 kg attached to an horizontal spiral spring executes simple harmonic motion of amplitude 1 m and time period 3.14s. The maximum force exerted by spring on block is ______ N."),
  [],
  {"value": 20, "tolerance": 0},
  p(r"\(F_{max} = m\omega^2 A\)",
    r"\(= 5 \times \frac{4\pi^2}{T^2} \times A = 20\) N"))

at(10)

q(53, "Electric Charges and Fields",
  p(r"An electron revolves around an infinite cylindrical wire having uniform linear charge density \(2 \times 10^{-8}\ \mathrm{Cm^{-1}}\) in circular path under the influence of attractive electrostatic field as shown in the figure. The velocity of electron with which it is revolving is ______ \(\times 10^6\ \mathrm{ms^{-1}}\). Given mass of electron \(= 9 \times 10^{-31}\) kg",
    img(53, 10, (460, 250, 630, 465), "a long vertical charged cylindrical wire with an electron moving in a circular path (an ellipse in perspective) around it in a horizontal plane, the velocity of the electron marked by an arrow", level=225)),
  [],
  {"value": 8, "tolerance": 0},
  p(r"\(\frac{mv^2}{r} = e \times \frac{2k\lambda}{r}\)",
    r"\(v = \sqrt{\frac{2ek\lambda}{m}} = 8 \times 10^6\) m/s"))

q(54, "Mechanical Properties of Fluids",
  p(r"Figure below shows a liquid being pushed out of the tube by a piston having area of cross section 2.0 \(\mathrm{cm^2}\). The area of cross section at the oulet is 10 \(\mathrm{mm^2}\). If the piston is pushed at a speed of 4 \(\mathrm{cm\,s^{-1}}\), the speed of outgoing fluid is ______ \(\mathrm{cm\,s^{-1}}\)",
    img(54, 10, (335, 832, 855, 955), "a horizontal tube with a piston at the left end, narrowing to a thin nozzle at the right end from which the liquid emerges as a spray; dashed lines show the flow along the tube")),
  [],
  {"value": 80, "tolerance": 0},
  p(r"\(A_1V_1 = A_2V_2\)",
    r"\(2 \times 4 = (10 \times 10^{-2})V_2\)",
    r"\(V_2 = 80\) cm/sec."))

q(55, "Work, Energy and Power",
  p(r"If the maximum load carried by an elevator is 1400 kg (600 kg - Passengers + 800 kg- elevator), which is moving up with a uniform speed of 3 \(\mathrm{ms^{-1}}\) and the frictional force acting on it is 2000 N, then the maximum power used by the motor is ____ kW (g=10 \(\mathrm{m/s^2}\))"),
  [],
  {"value": 48, "tolerance": 0},
  p(r"\(F = Mg + f\)",
    r"\(= 14000 + 2000\)",
    r"\(= 16000\)",
    r"Power \(= FV\)",
    r"\(= 48\) KW"))

at(11)

q(56, "System of Particles and Rotational Motion",
  p(r"A force of \(-P\,\hat{k}\) acts on the origin of the coordinate system. The torque about the point (2,\(-\)3) is \(P(a\hat{i} + b\hat{j})\). The ratio of \(\frac{a}{b}\) is \(\frac{x}{2}\). The value of x is-"),
  [],
  {"value": 3, "tolerance": 0},
  p(r"\(\vec{\tau} = \vec{r} \times \vec{F}\)",
    r"\(= (2\hat{i} - 3\hat{j}) \times [-p\hat{k}] = [2\hat{j} + 3\hat{i}]\,p\)",
    r"Comparing with \(p[a\hat{i} + b\hat{j}]\)",
    r"\(a = 3\) & \(b = 2\)",
    r"\(\therefore \frac{a}{b} = \frac{3}{2} = \frac{x}{2}\ \ \therefore x = 3\)"))

q(57, "Ray Optics and Optical Instruments",
  p(r"A point object, 'O' is placed in front of two thin symmetrical coaxial convex lenses \(L_1\) and \(L_2\) with focal length 24 cm and 9 cm respectively. The distance between two lenses is 10 cm and the object is placed 6 cm away from lens \(L_1\) as shown in the figure. The distance between the object and the image formed by the system of two lenses is _____ cm.",
    img(57, 11, (400, 930, 790, 1100), "point object O on the axis 6 cm to the left of convex lens L_1; a second convex lens L_2 stands 10 cm to the right of L_1")),
  [],
  {"value": 34, "tolerance": 0},
  p(r"\(\frac{1}{v_1} - \frac{1}{-6} = \frac{1}{24} \Rightarrow v_1 = -8\)",
    r"\(\frac{1}{v_2} - \frac{1}{-18} = \frac{1}{9} \Rightarrow v_2 = 18\)",
    "So distance between object and image is 34."))

at(12)

q(58, "Moving Charges and Magnetism",
  p(r"A straight wire carrying of 14 A is bent into a semi-circular arc of radius 2.2 cm as shown in the figure. The magnetic field produced by the current at the centre (O) of the arc is ____ \(\times 10^{-4}\) T",
    img(58, 12, (395, 210, 785, 340), "a straight wire carrying current to the right that bends into a semicircular arc above point O and then continues straight to the right; O is marked with a dot below the centre of the arc")),
  [],
  {"value": 2, "tolerance": 0},
  p(r"\(B = \frac{\mu_0 i}{4R} = 4 \times \frac{22}{7} \times 10^{-7} \times 14\)",
    r"\(B = \frac{\mu_0 i}{4R} = \frac{4 \times \frac{22}{7} \times 10^{-7} \times 14}{4 \times 2.2 \times 10^{-2}}\)",
    r"\(= 2 \times 10^{-4}\) T"),
  note="The printed working has a stray first line ('B = mu_0 i/4R = 4 x 22/7 x 10^-7 x 14') before the full calculation; the final answer 2 is unaffected.")

q(59, "Atoms",
  p(r"If 917 \(\mathrm{\AA}\) be the lowest wavelength of Lyman series then the lowest wavelength of Balmer series will be ________ \(\mathrm{\AA}\)"),
  [],
  {"value": 3668, "tolerance": 0},
  p(r"\(\frac{1}{917} = RZ^2\left[\frac{1}{1^2} - \frac{1}{\infty^2}\right]\)",
    r"\(\frac{1}{\lambda} = RZ^2\left[\frac{1}{2^2} - \frac{1}{\infty^2}\right]\)",
    r"Solving \(\lambda = 3668\ \mathrm{\AA}\)"))

q(60, "Current Electricity",
  p(r"A rectangular parallelopiped is measured as 1 cm \(\times\) 1 cm \(\times\) 100 cm. If its specific resistance is \(3 \times 10^{-7}\ \Omega\) m then the resistance between its two opposite rectangular faces will be ______ \(\times 10^{-7}\ \Omega\)"),
  [],
  {"value": 3, "tolerance": 0},
  p(r"\(R = \frac{\rho\ell}{A} = \frac{3 \times 10^{-7} \times 1 \times 10^{-2}}{100 \times 1 \times 10^{-4}}\)",
    r"\(= 3 \times 10^{-7}\)"))

paper.save()
