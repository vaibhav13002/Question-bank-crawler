"""6 Apr 2024 Shift 2, Physics (Q1-Q30), from Career Point's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2024-04-06-s2-phy")
q, img, at = paper.q, paper.img, paper.at

at(1)

q(1, "Atoms",
  p(r"The longest wavelength associated with Paschen series is : (Given \(R_H = 1.097 \times 10^7\) SI unit)"),
  opts(r"\(1.094 \times 10^{-6}\) m", r"\(2.973 \times 10^{-6}\) m", r"\(3.646 \times 10^{-6}\) m", r"\(1.876 \times 10^{-6}\) m"),
  ["D"],
  p("For longest wavelength in Paschen's series:",
    r"\(\frac{1}{\lambda} = R\left[\frac{1}{n_1^2} - \frac{1}{n_2^2}\right]\)",
    r"For longest \(n_1 = 3\)",
    r"\(n_2 = 4\)",
    r"\(\frac{1}{\lambda} = R\left[\frac{1}{(3)^2} - \frac{1}{(4)^2}\right]\)",
    r"\(\frac{1}{\lambda} = R\left[\frac{1}{9} - \frac{1}{16}\right]\)",
    r"\(\frac{1}{\lambda} = R\left[\frac{16-9}{16 \times 9}\right]\)",
    r"\(\Rightarrow \lambda = \frac{16 \times 9}{7R} = \frac{16 \times 9}{7 \times 1.097 \times 10^7}\)",
    r"\(\lambda = 1.876 \times 10^{-6}\) m"))

q(2, "Thermodynamics",
  p(r"A total of 48 J heat is given to one mole of helium kept in a cylinder. The temperature of helium increases by 2°C. The work done by the gas is :",
    r"(Given, \(R = 8.3\ \mathrm{J\,K^{-1}mol^{-1}}\).)"),
  opts("72.9 J", "24.9 J", "48 J", "23.1 J"),
  ["D"],
  p(r"1<sup>st</sup> law of thermodynamics \(\Delta Q = \Delta U + W\)",
    r"\(\Rightarrow +48 = nC_v\Delta T + W\)",
    r"\(\Rightarrow 48 = (1)\left(\frac{3R}{2}\right)(2) + W\)",
    r"\(\Rightarrow W = 48 - 3 \times R\)",
    r"\(\Rightarrow W = 48 - 3 \times (8.3)\)",
    r"\(\Rightarrow W = 23.1\) Joule"))

at(2)

q(3, "Experimental Skills",
  p("In finding out refractive index of glass slab the following observations were made through travelling microscope 50 vernier scale division = 49 MSD; 20 divisions on main scale in each cm. For mark on paper MSR = 8.45 cm, VC = 26. For mark on paper seen through slab MSR = 7.12 cm, VC = 41. For powder particle on the top surface of the glass slab MSR = 4.05 cm, VC = 1. (MSR = Main Scale Reading, VC = Vernier Coincidence) Refractive index of the glass slab is:"),
  opts("1.42", "1.52", "1.24", "1.35"),
  ["A"],
  p(r"\(1\ \mathrm{MSD} = \frac{1\ \mathrm{cm}}{20} = 0.05\) cm",
    r"\(1\ \mathrm{VSD} = \frac{49}{50}\ \mathrm{MSD} = \frac{49}{50} \times 0.05\) cm \(= 0.049\) cm",
    r"\(LC = 1\mathrm{MSD} - 1\mathrm{VSD} = 0.001\) cm",
    r"For mark on paper, \(L_1 = 8.45\ \mathrm{cm} + 26 \times 0.001\ \mathrm{cm} = 84.76\) mm",
    r"For mark on paper through slab, \(L_2 = 7.12\ \mathrm{cm} + 41 \times 0.001\ \mathrm{cm} = 71.61\) mm",
    r"For powder particle on top surface, \(ZE = 4.05\ \mathrm{cm} + 1 \times 0.001\ \mathrm{cm} = 40.51\) mm",
    r"\(\therefore\) actual \(L_1 = 84.76 - 40.51 = 44.25\) mm",
    r"actual \(L_2 = 71.61 - 40.51 = 31.10\) mm",
    r"\(L_2 = \frac{L_1}{\mu}\)",
    r"\(\Rightarrow \mu = \frac{L_1}{L_2} = \frac{44.25}{31.10} = 1.42\)"))

q(4, "Electromagnetic Waves",
  p(r"In the given electromagnetic wave \(E_y = 600\sin(\omega t - kx)\ \mathrm{Vm^{-1}}\), intensity of the associated light beam is (in \(\mathrm{W/m^2}\)); (Given \(\epsilon_0 = 9 \times 10^{-12}\ \mathrm{C^2N^{-1}m^{-2}}\))"),
  opts("486", "243", "729", "972"),
  ["A"],
  p(r"Intensity \(= \frac{1}{2}\epsilon_0 E_0^2 c\)",
    r"\(= \frac{1}{2} \times 9 \times 10^{-12} \times (600)^2 \times 3 \times 10^8\)",
    r"\(= \frac{9}{2} \times 36 \times 3 = 486\ \mathrm{W/m^2}\)"))

q(5, "Gravitation",
  p("Assuming the earth to be a sphere of uniform mass density, a body weighed 300 N on the surface of earth. How much it would weigh at R/4 depth under surface of earth ?"),
  opts("75 N", "375 N", "300 N", "225 N"),
  ["D"],
  p(r"At surface: \(mg = 300\) N",
    r"\(m = \frac{300}{g_s}\)",
    r"At Depth \(\frac{R}{4}\) : \(g_d = g_s\left[1 - \frac{d}{R}\right]\)",
    r"\(g_d = g_s\left[1 - \frac{R}{4R}\right]\)",
    r"\(g_d = \frac{3g_s}{4}\)",
    r"weight at depth \(= m \times g_d\)",
    r"\(= m \times \frac{3g_s}{4}\)",
    r"\(= \frac{3}{4} \times 300\)",
    "= 225 N"))

at(3)

q(6, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p("The acceptor level of a p-type semiconductor is 6 eV. The maximum wavelength of light which can create a hole would be : Given hc = 1242 eV nm."),
  opts("407 nm", "414 nm", "207 nm", "103.5 nm"),
  ["C"],
  p(r"Energy \(= \frac{hc}{\lambda}\);",
    r"\(E = \frac{1240}{\lambda(\mathrm{nm})}\) eV",
    r"\(6 = \frac{1240}{\lambda(\mathrm{nm})}\)",
    r"\(\lambda = \frac{1240}{6} = 207\) nm"))

q(7, "Laws of Motion",
  p(r"A car of 800 kg is taking turn on a banked road of radius 300 m and angle of banking 30°. If coefficient of static friction is 0.2 then the maximum speed with which car can negotiate the turn safely :",
    r"(\(g = 10\ \mathrm{m/s^2}\), \(\sqrt{3} = 1.73\))"),
  opts("70.4 m/s", "51.4 m/s", "264 m/s", "102.8 m/s"),
  ["B"],
  p(r"\(m = 800\) kg",
    r"\(r = 300\) m",
    r"\(\theta = 30°\)",
    r"\(\mu_s = 0.2\)",
    r"\(V_{max} = \sqrt{Rg\left[\frac{\tan\theta + \mu}{1 - \mu\tan\theta}\right]}\)",
    r"\(= \sqrt{300 \times g \times \left[\frac{\tan 30° + 0.2}{1 - 0.2 \times \tan 30°}\right]}\)",
    r"\(= \sqrt{300 \times 10 \times \left[\frac{0.57 + 0.2}{1 - 0.2 \times 0.57}\right]}\)",
    r"\(V_{max} = 51.4\) m/s"))

at(4)

q(8, "Electric Charges and Fields",
  p("Two identical conducting spheres P and S with charge Q on each, repel each other with a force 16 N. A third identical uncharged conducting sphere R is successively brought in contact with the two spheres. The new force of repulsion between P and S is :"),
  opts("4 N", "6 N", "1 N", "12 N"),
  ["B"],
  p(img(8, 4, (185, 250, 380, 322), "three spheres P, S, R with charges Q, Q and 0"),
    r"\(F_{PS} \propto Q^2\)",
    r"\(F_{PS} = 16\) N",
    "Now If P &amp; R are brought in contact then",
    img(8, 4, (185, 420, 380, 490), "three spheres P, S, R with charges Q/2, Q and Q/2"),
    "Now If S &amp; R are brought in contact then",
    img(8, 4, (185, 525, 380, 595), "three spheres P, S, R with charges Q/2, 3Q/4 and 3Q/4"),
    "New force between P &amp; S is :",
    r"\(F_{PS} \propto \frac{Q}{2} \times \frac{3Q}{4}\)",
    r"\(F_{PS} \propto \frac{3Q^2}{8} = \frac{3}{8} \times 16 = 6\) N"))

q(9, "Electromagnetic Induction",
  p(r"In a coil, the current changes from \(-2\) A to \(+2\) A in 0.2 s and induces an emf of 0.1 V. The self inductance of the coil is :"),
  opts("5 mH", "1 mH", "2.5 mH", "4 mH"),
  ["A"],
  p(r"\((\mathrm{Emf})_{induced} = -L\frac{di}{dt}\)",
    "In magnitude form,",
    r"\(|\mathrm{Emf}_{ind}| = \left|(-)L\frac{di}{dt}\right|\)",
    r"\(\Rightarrow 0.1 = \frac{(L)[+2-(-2)]}{0.2}\)",
    r"\(\Rightarrow L = \frac{0.1 \times 0.2}{4} = 5\) mH"))

q(10, "Ray Optics and Optical Instruments",
  p("For the thin convex lens, the radii of curvature are at 15 cm and 30 cm respectively. The focal length of the lens is 20 cm. The refractive index of the material is :"),
  opts("1.2", "1.4", "1.5", "1.8"),
  ["C"],
  p(r"\(\frac{1}{f} = \left(\frac{\mu_{lens}}{\mu_{air}} - 1\right)\left(\frac{1}{R_1} - \frac{1}{R_2}\right)\)",
    r"\(\Rightarrow \frac{1}{+20} = \left(\frac{\mu}{1} - 1\right)\left(\frac{1}{+15} - \frac{1}{(-30)}\right)\)",
    r"\(\Rightarrow \frac{1}{20} = (\mu - 1)\left(\frac{3}{30}\right)\)",
    r"\(\Rightarrow \mu - 1 = \frac{1}{2}\)",
    r"\(\Rightarrow \mu = 1 + \frac{1}{2} = \frac{3}{2} = 1.5\)"))

at(5)

q(11, "Kinetic Theory",
  p("Energy of 10 non rigid diatomic molecules at temperature T is :"),
  opts(r"\(\frac{7}{2}RT\)", r"\(70\,K_BT\)", r"\(35\,RT\)", r"\(35\,K_BT\)"),
  ["D"],
  p(r"Since it is non-rigid. So, vibrational degree of freedom will also be included, \(f = 7\)",
    r"Energy of one molecule \(= \frac{f}{2}K_BT\)",
    r"Energy of 10 molecule \(= 10\left(\frac{f}{2}K_BT\right) = 10\left(\frac{7}{2}K_BT\right) = 35K_BT\)"))

q(12, "Laws of Motion",
  p(r"A body of weight 200 N is suspended from a tree branch through a chain of mass 10 kg. The branch pulls the chain by a force equal to (if \(g = 10\ \mathrm{m/s^2}\)):"),
  opts("150 N", "300 N", "200 N", "100 N"),
  ["B"],
  p(img(12, 5, (195, 835, 600, 1050), "a chain hangs from a ceiling with a block at its lower end, circled with the label total weight = 200 + 10 x 10 = 300 N; beside it a free-body diagram with tension T upward and forces 10 x 10 and 200 N downward"),
    "Chain block system is in equilibrium so",
    r"\(T = 200 + 100 = 300\) N."))

q(13, "Dual Nature of Radiation and Matter",
  p("When UV light of wavelength 300 nm is incident on the metal surface having work function 2.13 eV, electron emission takes place. The stopping potential is : (Given hc = 1240 eV nm)"),
  opts("4 V", "4.1 V", "2 V", "1.5 V"),
  ["C"],
  p(r"\(\frac{hc}{\lambda} - \phi = e \cdot V_s\)",
    r"\(\Rightarrow \frac{1240}{300}\) eV \(- 2.13\) eV \(= eV_s\)",
    r"\(\Rightarrow 4.13\) eV \(- 2.13\) eV \(= eV_s\)",
    r"\(\Rightarrow\) So, \(V_s = 2\) volt"))

at(6)

q(14, "Current Electricity",
  p("The number of electrons flowing per second in the filament of a 110 W bulb operating at 220 V is :",
    r"(Given \(e = 1.6 \times 10^{-19}\) C)"),
  opts(r"\(31.25 \times 10^{17}\)", r"\(6.25 \times 10^{18}\)", r"\(6.25 \times 10^{17}\)", r"\(1.25 \times 10^{19}\)"),
  ["A"],
  p(r"Power \((P) = V.I\)",
    r"\(\Rightarrow 110 = (220)(I)\)",
    r"\(\Rightarrow I = 0.5\) A",
    r"Now, \(I = \frac{n \cdot e}{t}\)",
    r"\(\Rightarrow 0.5 = \left(\frac{n}{t}\right)(1.6 \times 10^{-19})\)",
    r"\(\Rightarrow \frac{n}{t} = \frac{0.5}{1.6 \times 10^{-19}}\)",
    r"\(\Rightarrow \frac{n}{t} = 31.25 \times 10^{17}\)"))

q(15, "Work, Energy and Power",
  p("When kinetic energy of a body becomes 36 times of its original value, the percentage increase in the momentum of the body will be :"),
  opts("500%", "600%", "6%", "60%"),
  ["A"],
  p(r"Kinetic energy \((K) = \frac{P^2}{2m}\)",
    r"\(\Rightarrow P = \sqrt{2mK}\)",
    r"If \(K_f = 36K_i\)",
    r"So, \(P_f = 6P_i\)",
    r"% increase in momentum \(= \frac{P_f - P_i}{P_i} \times 100\%\)",
    r"\(= \frac{6P_i - P_i}{P_i} \times 100\%\)",
    r"\(= 500\%\)"))

q(16, "Mechanical Properties of Fluids",
  p("Pressure inside a soap bubble is greater than the pressure outside by an amount :",
    "(given : R = Radius of bubble, S = Surface tension of bubble)"),
  opts("4S/R", "4R/S", "S/R", "2S/R"),
  ["A"],
  p("There are two liquid-air surfaces in bubble so",
    r"\(\Delta P = 2\left(\frac{2S}{R}\right) = \frac{4S}{R}\)"))

at(7)

q(17, "Magnetism and Matter",
  p("Match List-I with List-II",
    img(17, 7, (183, 138, 923, 663), "table. List-I (Y vs X): (A) Y = magnetic susceptibility, X = magnetising field; (B) Y = magnetic field, X = distance from centre of a current carrying wire for x less than a (a = radius of wire); (C) Y = magnetic field, X = distance from centre of a current carrying wire for x greater than a; (D) Y = magnetic field inside solenoid, X = distance from center. List-II (shape of graph): (I) straight line rising from the origin; (II) horizontal flat curve that drops sharply near the right end; (III) horizontal straight line; (IV) hyperbola-like curve falling from the top left towards the X axis"),
    "Choose the correct answer from the options given below :"),
  opts("(A)-(III), (B)-(I), (C)-(IV), (D)-(II)", "(A)-(I), (B)-(III), (C)-(II), (D)-(IV)",
       "(A)-(IV), (B)-(I), (C)-(III), (D)-(II)", "(A)-(III), (B)-(IV), (C)-(I), (D)-(II)"),
  ["A"],
  p("(A) Graph between Magnetic susceptibility and magnetising field is :",
    img(17, 7, (545, 835, 680, 960), "graph of Y against X: a horizontal straight line"),
    r"(B) magnetic field due to a current carrying wire for \(x \lt a\) :",
    r"\(B = \frac{\mu_0 i r}{2\pi a^2}\)",
    img(17, 7, (545, 1060, 680, 1190), "graph of Y against X: a straight line rising from the origin"),
    r"(C) magnetic field due to a current carrying wire for \(x \gt a\) :",
    r"\(B = \frac{\mu_0 i}{2\pi a}\)",
    img(17, 7, (550, 1290, 680, 1410), "graph of Y against X: a curve falling steeply then flattening towards the X axis"),
    "(D) magnetic field inside solenoid varies as:",
    img(17, 8, (400, 138, 525, 262), "graph of Y against X: a flat curve that drops sharply near the right end")))

at(8)

q(18, "Experimental Skills",
  p("In a vernier calliper, when both jaws touch each other, zero of the vernier scale shifts towards left and its 4th division coincides exactly with a certain division on main scale. If 50 vernier scale divisions equal to 49 main scale divisions and zero error in the instrument is 0.04 mm then how many main scale divisions are there in 1 cm ?"),
  opts("40", "5", "20", "10"),
  ["C"],
  p(r"\(0.04 = 4(L.C)\)",
    r"\(LC = \frac{1}{100} = 0.01\)",
    r"\(L.C = 1\ \mathrm{MSD} - 1\ \mathrm{VSD}\)",
    r"\(0.01 = 1\ \mathrm{MSD} - \frac{49}{50}\mathrm{MSD}\)",
    r"\(0.01 = \frac{1}{50}\mathrm{MSD}\)",
    "1 MSD = 0.5 mm",
    "So, No. of main scale division in 1 cm",
    r"\(= \frac{10\ \mathrm{mm}}{0.5\ \mathrm{mm}} = 20\) division"))

q(19, "Units and Measurement",
  p("Given below are two statements :",
    r"<b>Statement (I)</b> : Dimensions of specific heat is \([L^2T^{-2}K^{-1}]\)",
    r"<b>Statement (II)</b> : Dimensions of gas constant is \([M\,L^2T^{-1}K^{-1}]\)"),
  opts("Statement (I) is incorrect but statement (II) is correct", "Both statement (I) and statement (II) are incorrect",
       "Statement (I) is correct but statement (II) is incorrect", "Both statement (I) and statement (II) are correct"),
  ["C"],
  p(r"\(\Delta Q = mS\Delta T\)",
    r"\(s = \frac{\Delta Q}{m\Delta T}\)",
    r"\([s] = \left[\frac{ML^2T^{-2}}{MK}\right]\)",
    r"\([s] = [L^2T^{-2}K^{-1}]\)",
    "Statement-(I) is correct",
    r"\(PV = nRT \Rightarrow R = \frac{PV}{nT}\)",
    r"\([R] = \frac{[ML^{-1}T^{-2}][L^3]}{[\mathrm{mol}][K]}\)",
    r"\([R] = [ML^2T^{-2}\mathrm{mol}^{-1}K^{-1}]\)",
    "Statement-II is incorrect"))

at(9)

q(20, "Motion in a Straight Line",
  p(r"A body projected vertically upwards with a certain speed from the top of a tower reaches the ground in \(t_1\). If it is projected vertically downwards from the same point with the same speed, it reaches the ground in \(t_2\). Time required to reach the ground, if it is dropped from the top of the tower, is :"),
  opts(r"\(\sqrt{t_1t_2}\)", r"\(\sqrt{t_1 - t_2}\)", r"\(\sqrt{\frac{t_1}{t_2}}\)", r"\(\sqrt{t_1 + t_2}\)"),
  ["A"],
  p(r"\(t_1 = \frac{u + \sqrt{u^2 + 2gh}}{g}\)",
    r"\(t_2 = \frac{-u + \sqrt{u^2 + 2gh}}{g}\)",
    r"\(t = \frac{\sqrt{2gh}}{g}\)",
    r"\(t_1t_2 = \frac{(u^2 + 2gh) - u^2}{g^2} = \frac{2gh}{g^2} = t^2\)",
    r"\(\Rightarrow t = \sqrt{t_1t_2}\)"))

q(21, "Atoms",
  p(r"In Franck-Hertz experiment, the first dip in the current-voltage graph for hydrogen is observed at 10.2 V. The wavelength of light emitted by hydrogen atom when excited to the first excitation level is ______ nm. (Given hc = 1245 eV nm, \(e = 1.6 \times 10^{-19}\) C)."),
  [],
  {"value": 122, "tolerance": 0},
  p(r"\(10.2\ \mathrm{eV} = \frac{hc}{\lambda}\)",
    r"\(\lambda = \frac{1245\ \mathrm{eV\text{-}nm}}{10.2\ \mathrm{eV}} = 122.06\) nm"))

q(22, "Alternating Current",
  p(r"For a given series LCR circuit it is found that maximum current is drawn when value of variable capacitance is 2.5 nF. If resistance of 200 \(\Omega\) and 100 mH inductor is being used in the given circuit. The frequency of ac source is _____ \(\times 10^3\) Hz. (given \(\pi^2 = 10\))"),
  [],
  {"value": 10, "tolerance": 0},
  p("for maximum current, circuit must be in resonance.",
    r"\(f_0 = \frac{1}{2\pi\sqrt{L \times C}}\)",
    r"\(f_0 = \frac{1}{2\pi\sqrt{100 \times 10^{-3} \times 2.5 \times 10^{-9}}}\)",
    r"\(= \frac{1}{2\pi\sqrt{25 \times 10^{-11}}}\)",
    r"\(= \frac{1}{2\pi \times 5} \times 10^5 \times \sqrt{10}\) Hz",
    r"\(= \frac{100}{10} \times 10^3\) Hz",
    r"\(f_0 = 10 \times 10^3\) Hz"))

at(10)

q(23, "Motion in a Straight Line",
  p(r"A particle moves in a straight line so that its displacement x at any time t is given by \(x^2 = 1 + t^2\). Its acceleration at any time t is \(x^{-n}\) where n = _____."),
  [],
  {"value": 3, "tolerance": 0},
  p(r"\(x^2 = 1 + t^2\)",
    r"\(2x\frac{dx}{dt} = 2t\)",
    r"\(xv = t\)",
    r"\(x\frac{dv}{dt} + v\frac{dx}{dt} = 1\)",
    r"\(x \cdot a + v^2 = 1\)",
    r"\(a = \frac{1 - v^2}{x} = \frac{1 - t^2/x^2}{x}\)",
    r"\(a = \frac{1}{x^3} = x^{-3}\)"))

q(24, "System of Particles and Rotational Motion",
  p("Three balls of masses 2 kg, 4 kg and 6 kg respectively are arranged at centre of the edges of an equilateral triangle of side 2 m. The moment of inertia of the system about an axis through the centroid and perpendicular to the plane of triangle, will be ______ kg m<sup>2</sup>."),
  [],
  {"value": 4, "tolerance": 0},
  p(img(24, 10, (190, 606, 440, 765), "equilateral triangle with the 2 kg, 4 kg and 6 kg balls at the midpoints of its sides and centroid C; each midpoint is at distance r = 1/sqrt(3) from C"),
    "Moment of inertia about C and perpendicular to the plane is :",
    r"\(I = r^2[2 + 4 + 6]\)",
    r"\(= \frac{1}{3} \times 12\)",
    r"\(I = 4\ \mathrm{kg\text{-}m^2}\)"))

q(25, "Moving Charges and Magnetism",
  p(r"A coil having 100 turns, area of \(5 \times 10^{-3}\ \mathrm{m^2}\), carrying current of 1 mA is placed in uniform magnetic field of 0.20 T such a way that plane of coil is perpendicular to the magnetic field. The work done in turning the coil through 90° is ______ \(\mu\)J."),
  [],
  {"value": 100, "tolerance": 0},
  p(r"\(W = \Delta U = U_f - U_i\)",
    r"\(W = (-\vec{\mu}\cdot\vec{B})_f - (-\vec{\mu}\cdot\vec{B})_i\)",
    r"\(= 0 + (\vec{\mu}\cdot\vec{B})_i\)",
    r"\(= (100 \times 5 \times 10^{-3} \times 1 \times 10^{-3}) \times 0.2\) J",
    r"\(= 1 \times 10^{-4}\) J \(= 100\ \mu\)J"))

q(26, "Current Electricity",
  p(r"In the given figure an ammeter A consists of a 240 \(\Omega\) coil connected in parallel to a 10 \(\Omega\) shunt. The reading of the ammeter is ____ mA.",
    img(26, 10, (495, 1225, 735, 1395), "circuit: a 140.4 ohm resistor in series with a 24 V battery and an ammeter A in one loop")),
  [],
  {"value": 160, "tolerance": 0},
  p(img(26, 11, (560, 125, 810, 300), "circuit: 140.4 ohm resistor in series with a 24 V battery and the ammeter, drawn as a parallel combination of 240 ohm and 10 ohm; current I"),
    r"\(R_{eq} = 140.4 + \frac{240 \times 10}{240 + 10}\)",
    r"\(R_{eq} = 140.4 + \frac{2400}{250}\)",
    r"\(R_{eq} = 150\ \Omega\)",
    r"\(\therefore\) Current in ammeter \(= \frac{24}{150} = 160\) mA"))

at(11)

q(27, "Mechanical Properties of Solids",
  p(r"A wire of cross sectional area A, modulus of elasticity \(2 \times 10^{11}\ \mathrm{Nm^{-2}}\) and length 2 m is stretched between two vertical rigid supports. When a mass of 2 kg is suspended at the middle it sags lower from its original position making angle \(\theta = \frac{1}{100}\) radian on the points of support. The value of A is ______ \(\times 10^{-4}\ \mathrm{m^2}\) (consider \(x \ll L\)). (given : \(g = 10\ \mathrm{m/s^2}\))",
    img(27, 11, (495, 480, 730, 640), "wire of length 2L stretched between two rigid supports with a 2 kg mass hanging at its middle; the middle sags by x and the wire makes angle theta with the horizontal at the support")),
  [],
  {"value": 1, "tolerance": 0},
  p(img(27, 11, (185, 668, 460, 822), "wire of length 2L between two supports sagging by x at the middle with tension T in each half at angle theta to the horizontal and 20 N weight acting downward"),
    "In vertical direction",
    r"\(2T\sin\theta = 20\)",
    r"using small angle approximation \(\sin\theta = \theta\)",
    r"\(\theta = \frac{1}{100}\)",
    r"\(\because T = \frac{10}{\theta}\)",
    r"\(T = 1000\) N",
    r"Change in length \(\Delta L = 2\sqrt{x^2 + L^2} - 2L\)",
    r"\(= 2L\left[1 + \frac{x^2}{2L^2} - 1\right]\)",
    r"\(\Delta L = \frac{x^2}{L}\)",
    r"\(\therefore\) Modulus of elasticity \(= \frac{\mathrm{stress}}{\mathrm{strain}}\)",
    r"\(2 \times 10^{11} = \frac{10^3}{A \times \frac{x^2}{L}} \times 2L\)",
    r"\(\therefore A = 1 \times 10^{-4}\ \mathrm{m^2}\)"))

at(12)

q(28, "Wave Optics",
  p(r"Two coherent monochromatic light beams of intensities I and 4I are superimposed. The difference between maximum and minimum possible intensities in the resulting beam is xI. The value of x is______."),
  [],
  {"value": 8, "tolerance": 0},
  p(r"\(I_{max} = \left(\sqrt{I} + \sqrt{4I}\right)^2 = 9I\)",
    r"\(I_{min} = \left(\sqrt{4I} - \sqrt{I}\right)^2 = I\)",
    r"\(\therefore I_{max} - I_{min} = 8I\)"))

q(29, "Waves",
  p("Two open organ pipes of length 60 cm and 90 cm resonate at 6th and 5th harmonics respectively. The difference of frequencies for the given modes is _____ Hz.",
    "(Velocity of sound in air = 333 m/s)"),
  [],
  {"value": 740, "tolerance": 0},
  p("The difference in frequency in open organ pipe =",
    r"\(f = \frac{nv}{2L}\)",
    r"\(\Delta f = \frac{6v}{2 \times 0.6} - \frac{5v}{2 \times 0.9}\)",
    r"\(v = 333\) m/s",
    r"\(\Delta f = 740\) Hz"))

q(30, "Electrostatic Potential and Capacitance",
  p(r"A capacitor of 10 \(\mu\)F capacitance whose plates are separated by 10 mm through air and each plate has area 4 cm<sup>2</sup> is now filled equally with two dielectric media of \(K_1 = 2\), \(K_2 = 3\) respectively as shown in figure. If new force between the plates is 8 N. The supply voltage is _____ V.",
    img(30, 12, (440, 685, 795, 775), "parallel plate capacitor of plate separation d, filled in the left half with dielectric K1 = 2 and in the right half with dielectric K2 = 3 side by side")),
  [],
  {"value": 80, "tolerance": 0},
  p(img(30, 12, (195, 816, 485, 965), "capacitor of plate separation d with the left half (area A/2) filled with K1 = 2 and the right half (area A/2) filled with K2 = 3", level=225),
    r"\(C_1 = \frac{k_1\epsilon_0 A/2}{d}\)",
    r"\(C_2 = \frac{k_2\epsilon_0 A/2}{d}\)",
    r"\(C_{eq} = C_1 + C_2 = \frac{\epsilon_0 A}{2d}[k_1 + k_2]\)",
    r"\(= \frac{\epsilon_0 A}{2d}[2 + 3] \Rightarrow = \frac{5\epsilon_0 A}{2d}\)",
    r"\(C_{eq} = \frac{5}{2} \times 10 = 25\ \mu\)F",
    r"\(F = \frac{CV^2}{2d} = 8\) N",
    r"\(V^2 = \frac{8 \times 2 \times 10^{-2}}{25 \times 10^{-6}}\)",
    "V = 80 Volt"))

paper.save()
