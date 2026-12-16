"""AIPMT 2014 (4 May 2014), booklet code Q, Physics (Q136 - Q180 as printed), from the candidate's copy of the question booklet with printed answers."""
from transcribe.kit import Paper, opts, p

paper = Paper("2014-c1-phy")
q, img, at = paper.q, paper.img, paper.at

at(15)

q(136, "Electrostatic Potential and Capacitance",
  p(r"A conducting sphere of radius R is given a charge Q. The electric potential and the electric field at the centre of the sphere respectively are:"),
  opts(r"\(\frac{Q}{4\pi\varepsilon_0 R}\) and Zero",
       r"\(\frac{Q}{4\pi\varepsilon_0 R}\) and \(\frac{Q}{4\pi\varepsilon_0 R^2}\)",
       "Both are zero",
       r"Zero and \(\frac{Q}{4\pi\varepsilon_0 R^2}\)"),
  ["A"], None)

at(16)

q(137, "Waves",
  p(r"If \(n_1\), \(n_2\) and \(n_3\) are the fundamental frequencies of three segments into which a string is divided, then the original fundamental frequency n of the string is given by:"),
  opts(r"\(\frac{1}{\sqrt{n}} = \frac{1}{\sqrt{n_1}} + \frac{1}{\sqrt{n_2}} + \frac{1}{\sqrt{n_3}}\)",
       r"\(\sqrt{n} = \sqrt{n_1} + \sqrt{n_2} + \sqrt{n_3}\)",
       r"\(n = n_1 + n_2 + n_3\)",
       r"\(\frac{1}{n} = \frac{1}{n_1} + \frac{1}{n_2} + \frac{1}{n_3}\)"),
  ["D"], None)

q(138, "Mechanical Properties of Solids",
  p(r"Copper of fixed volume 'V' is drawn into wire of length 'l'. When this wire is subjected to a constant force 'F', the extension produced in the wire is '\(\Delta l\)'. Which of the following graphs is a straight line?"),
  opts(r"\(\Delta l\) versus \(l^2\)", r"\(\Delta l\) versus \(1/l^2\)", r"\(\Delta l\) versus \(l\)", r"\(\Delta l\) versus \(1/l\)"),
  ["A"], None)

q(139, "Thermodynamics",
  p("A thermodynamic system undergoes cyclic process ABCDA as shown in Fig. The work done by the system in the cycle is:",
    img(139, 16, (165, 1085, 370, 1280), "P-V diagram of the cycle ABCDA: A at (V0, P0), B at (2V0, 3P0), C at (V0, 3P0), D at (2V0, P0), with the paths AB and CD drawn as crossing diagonals")),
  opts(r"\(2P_0V_0\)", r"\(\frac{P_0V_0}{2}\)", "Zero", r"\(P_0V_0\)"),
  ["C"], None)

q(140, "Electrostatic Potential and Capacitance",
  p(r"Two thin dielectric slabs of dielectric constants \(K_1\) and \(K_2\) (\(K_1 \lt K_2\)) are inserted between plates of a parallel plate capacitor, as shown in the figure. The variation of electric field 'E' between the plates with distance 'd' as measured from plate P is correctly shown by:",
    img(140, 16, (785, 305, 955, 462), "parallel plate capacitor with positive plate P and negative plate Q, and dielectric slabs K1 and K2 placed between them with air gaps")),
  opts(img(140, 16, (774, 480, 940, 588), "graph of E against d: E steps down over the K1 region, back up, then steps up above the first level over the K2 region"),
       img(140, 16, (765, 610, 940, 712), "graph of E against d: E dips over the K1 region, returns to its first level, dips lower over the K2 region and returns"),
       img(140, 16, (765, 745, 940, 852), "graph of E against d: E drops to nearly zero over both slab regions and is high in the gaps"),
       img(140, 16, (765, 875, 940, 982), "graph of E against d: E rises in the slab regions above its level in the gaps")),
  ["B"], None)

q(141, "Current Electricity",
  p(r"The resistances in the two arms of the meter bridge are \(5\ \Omega\) and \(R\ \Omega\), respectively. When the resistance R is shunted with an equal resistance, the new balance point is at \(1.6\,l_1\). The resistance 'R', is:",
    img(141, 16, (690, 1150, 925, 1380), "meter bridge with a 5 ohm resistance and R ohm resistance in the gaps, a galvanometer G and jockey, and the wire AB divided into lengths l1 and 100 minus l1")),
  opts(r"\(15\ \Omega\)", r"\(20\ \Omega\)", r"\(25\ \Omega\)", r"\(10\ \Omega\)"),
  ["A"], None)

at(17)

q(142, "Electromagnetic Induction",
  p(r"A thin semicircular conducting ring (PQR) of radius 'r' is falling with its plane vertical in a horizontal magnetic field B, as shown in figure. The potential difference developed across the ring when its speed is v, is:",
    img(142, 17, (165, 340, 365, 490), "a semicircular ring PQR of radius r falling in a uniform magnetic field B directed into the page")),
  opts(r"\(Bv\pi r^2/2\) and P is at higher potential",
       r"\(\pi rBv\) and R is at higher potential",
       r"\(2rBv\) and R is at higher potential",
       "Zero"),
  ["C"], None)

q(143, "Motion in a Plane",
  p(r"A particle is moving such that its position coordinates (x, y) are (2 m, 3 m) at time t = 0, (6 m, 7 m) at time t = 2 s and (13 m, 14 m) at time t = 5 s.",
    r"Average velocity vector \((\vec{V}_{av})\) from t = 0 to t = 5 s is:"),
  opts(r"\(\frac{7}{3}(\hat{i} + \hat{j})\)", r"\(2(\hat{i} + \hat{j})\)", r"\(\frac{11}{5}(\hat{i} + \hat{j})\)", r"\(\frac{1}{5}(13\hat{i} + 14\hat{j})\)"),
  ["C"], None)

q(144, "Moving Charges and Magnetism",
  p(r"Two identical long conducting wires AOB and COD are placed at right angle to each other, with one above other such that 'O' is their common point for the two. The wires carry \(I_1\) and \(I_2\) currents, respectively. Point 'P' is lying at distance 'd' from 'O' along a direction perpendicular to the plane containing the wires. The magnetic field at the point 'P' will be:"),
  opts(r"\(\frac{\mu_0}{2\pi d}(I_1 + I_2)\)",
       r"\(\frac{\mu_0}{2\pi d}(I_1^2 - I_2^2)\)",
       r"\(\frac{\mu_0}{2\pi d}(I_1^2 + I_2^2)^{1/2}\)",
       r"\(\frac{\mu_0}{2\pi d}\left(\frac{I_1}{I_2}\right)\)"),
  ["C"],
  p(r"Each wire gives a field \(\frac{\mu_0 I}{2\pi d}\) at P; the two fields are perpendicular to each other, so \(B = \frac{\mu_0}{2\pi d}\sqrt{I_1^2 + I_2^2}\)."),
  note="Answer: the printed key gives (1), but (3) is correct because the fields of the two perpendicular wires at P are mutually perpendicular and add as a vector sum, B = (mu0/2 pi d) sqrt(I1^2 + I2^2). The booklet is code Q; Resonance's key is for code P (different question order), so it could not be matched.")

q(145, "Laws of Motion",
  p(r"A system consists of three masses \(m_1\), \(m_2\) and \(m_3\) connected by a string passing over a pulley P. The mass \(m_1\) hangs freely and \(m_2\) and \(m_3\) are on a rough horizontal table (the coefficient of friction = \(\mu\)). The pulley is frictionless and of negligible mass. The downward acceleration of mass \(m_1\) is: (Assume \(m_1 = m_2 = m_3 = m\))",
    img(145, 17, (745, 470, 945, 618), "mass m1 hanging from a string over pulley P, with m2 and m3 on a horizontal table connected by the string")),
  opts(r"\(\frac{2g\mu}{3}\)", r"\(\frac{g(1 - 2\mu)}{3}\)", r"\(\frac{g(1 - 2\mu)}{2}\)", r"\(\frac{g(1 - g\mu)}{9}\)"),
  ["B"], None)

q(146, "Moving Charges and Magnetism",
  p("In an ammeter 0.2% of main current passes through the galvanometer. If resistance of galvanometer is G, the resistance of ammeter will be:"),
  opts(r"\(\frac{499}{500}G\)", r"\(\frac{1}{500}G\)", r"\(\frac{500}{499}G\)", r"\(\frac{1}{499}G\)"),
  ["B"], None)

at(18)

q(147, "Magnetism and Matter",
  p(r"Following figures show the arrangement of bar magnets in different configurations. Each magnet has magnetic dipole moment \(\vec{m}\). Which configuration has highest net magnetic dipole moment?",
    img(147, 18, (145, 380, 575, 665), "four arrangements of bar magnets: (a) two magnets at right angles forming an L, (b) two parallel magnets side by side with opposite poles, (c) two magnets meeting at 30 degrees, (d) two magnets meeting at 60 degrees")),
  opts("(b)", "(c)", "(d)", "(a)"),
  ["B"], None)

q(148, "Ray Optics and Optical Instruments",
  p("If the focal length of objective lens is increased then magnifying power of:"),
  opts("microscope and telescope both will increase.",
       "microscope and telescope both will decrease.",
       "microscope will decrease but that of telescope will increase.",
       "microscope will increase but that of telescope decrease."),
  ["C"], None)

q(149, "Ray Optics and Optical Instruments",
  p(r"The angle of a prism is 'A'. One of its refracting surfaces is silvered. Light rays falling at an angle of incidence 2A on the first surface returns back through the same path after suffering reflection at the silvered surface. The refractive index '\(\mu\)', of the prism is:"),
  opts(r"\(2\cos A\)", r"\(\frac{1}{2}\cos A\)", r"\(\tan A\)", r"\(2\sin A\)"),
  ["A"], None)

q(150, "Oscillations",
  p("The oscillation of a body on a smooth horizontal surface is represented by the equation,",
    r"\(X = A\cos(\omega t)\)",
    "where X = displacement at time t, \\(\\omega\\) = frequency of oscillation",
    "Which one of the following graphs shows correctly the variation 'a' with 't'?",
    "Here a = acceleration at time t, T = time period"),
  opts(img(150, 18, (725, 425, 940, 520), "graph of a against t over one period: a dips below zero, rises above zero and returns to zero at T"),
       img(150, 18, (725, 540, 940, 635), "graph of a against t over one period: a starts negative, rises to a positive maximum at T/2 and returns to a negative value at T"),
       img(150, 18, (725, 665, 940, 755), "graph of a against t over one period: a starts positive, falls below zero and returns to zero at T"),
       img(150, 18, (773, 797, 940, 875), "graph of a against t over one period: a starts at zero, dips negative, rises positive and returns to zero at T")),
  ["B"], None)

q(151, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p("The given graph represents V - I characteristic for a semiconductor device.",
    img(151, 18, (715, 1060, 850, 1195), "V-I characteristic curve passing through point A on the voltage axis and point B on the current axis, in the fourth quadrant"),
    "Which of the following statement is correct?"),
  opts("It is for a solar cell and points A and B represent open circuit voltage and current, respectively.",
       "It is for a photodiode and points A and B represent open circuit voltage and current, respectively.",
       "It is for a LED and points A and B represent open circuit voltage and short circuit current, respectively.",
       "It is V - I characteristic for solar cell where point A represents open circuit voltage and point B short circuit current."),
  ["D"], None)

at(19)

q(152, "Gravitation",
  p("Dependence of intensity of gravitational field (E) of earth with distance (r) from centre of earth is correctly represented by:"),
  opts(img(152, 19, (130, 240, 310, 342), "graph of E against r: E rises linearly up to r = R and then falls off as 1/r squared, positive"),
       img(152, 19, (120, 345, 310, 442), "graph of E against r: E is negative, dipping to a minimum at r = R with a curved shape, then rising towards zero"),
       img(152, 19, (138, 455, 310, 540), "graph of E against r: E rises linearly up to r = R and then falls off as 1/r squared, positive"),
       img(152, 19, (120, 570, 310, 680), "graph of E against r: E is negative, decreasing linearly to a minimum at r = R and then rising towards zero")),
  ["D"], None)

q(153, "Waves",
  p(r"The number of possible natural oscillations of air column in a pipe closed at one end of length 85 cm whose frequencies lie below 1250 Hz are: (velocity of sound = 340 ms<sup>-1</sup>)"),
  opts("5", "7", "6", "4"),
  ["C"], None)

q(154, "Current Electricity",
  p(r"Two cities are 150 km apart. Electric power is sent from one city to another city through copper wires. The fall of potential per km is 8 volt and the average resistance per km is \(0.5\ \Omega\). The power loss in the wire is:"),
  opts("19.2 kW", "19.2 J", "12.2 kW", "19.2 W"),
  ["A"], None)

q(155, "Wave Optics",
  p(r"A beam of light of \(\lambda\) = 600 nm from a distant source falls on a single slit 1 mm wide and the resulting diffraction pattern is observed on a screen 2 m away. The distance between first dark fringes on either side of the central bright fringe is:"),
  opts("1.2 mm", "2.4 cm", "2.4 mm", "1.2 cm"),
  ["C"], None)

q(156, "Units and Measurement",
  p("If force (F), velocity (V) and time (T) are taken as fundamental units, then the dimensions of mass are:"),
  opts(r"\([F\,V\,T^{-2}]\)", r"\([F\,V^{-1}\,T^{-1}]\)", r"\([F\,V^{-1}\,T]\)", r"\([F\,V\,T^{-1}]\)"),
  ["C"], None)

q(157, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p("The barrier potential of a p-n junction depends on:",
    "(a) type of semi conductor material",
    "(b) amount of doping",
    "(c) temperature",
    "Which one of the following is correct?"),
  opts("(b) only", "(b) and (c) only", "(a), (b) and (c)", "(a) and (b) only"),
  ["C"], None)

q(158, "Nuclei",
  p(r"The Binding energy per nucleon of \(^7_3\mathrm{Li}\) and \(^4_2\mathrm{He}\) nuclei are 5.60 MeV and 7.06 MeV, respectively. In the nuclear reaction \(^7_3\mathrm{Li} + {}^1_1\mathrm{H} \rightarrow {}^4_2\mathrm{He} + {}^4_2\mathrm{He} + Q\), the value of energy Q released is:"),
  opts("-2.4 MeV", "8.4 MeV", "17.3 MeV", "19.6 MeV"),
  ["C"], None)

q(159, "Dual Nature of Radiation and Matter",
  p("If the kinetic energy of the particle is increased to 16 times its previous value, the percentage change in the de-Broglie wavelength of the particle is:"),
  opts("75", "60", "50", "25"),
  ["A"], None)

q(160, "Electromagnetic Waves",
  p(r"Light with an energy flux of \(25 \times 10^4\ \mathrm{Wm^{-2}}\) falls on a perfectly reflecting surface at normal incidence. If the surface area is 15 cm<sup>2</sup>, the average force exerted on the surface is:"),
  opts(r"\(2.50 \times 10^{-6}\) N", r"\(1.20 \times 10^{-6}\) N", r"\(3.0 \times 10^{-6}\) N", r"\(1.25 \times 10^{-6}\) N"),
  ["A"], None)

q(161, "Electrostatic Potential and Capacitance",
  p(r"In a region, the potential is represented by V(x, y, z) = 6x - 8xy - 8y + 6yz, where V is in volts and x, y, z are in meters. The electric force experienced by a charge of 2 coulomb situated at point (1, 1, 1) is:"),
  opts("30 N", "24 N", r"\(4\sqrt{35}\) N", r"\(6\sqrt{5}\) N"),
  ["C"], None)

q(162, "Waves",
  p("A speeding motorcyclist sees traffic jam ahead of him. He slows down to 36 km/hour. He finds that traffic has eased and a car moving ahead of him at 18 km/hour is honking at a frequency of 1392 Hz. If the speed of sound is 343 m/s, the frequency of the honk as heard by him will be:"),
  opts("1372 Hz", "1412 Hz", "1454 Hz", "1332 Hz"),
  ["B"], None)

at(20)

q(163, "System of Particles and Rotational Motion",
  p(r"The ratio of the accelerations for a solid sphere (mass 'm' and radius 'R') rolling down an incline of angle '\(\theta\)' without slipping and slipping down the incline without rolling is:"),
  opts("2 : 3", "2 : 5", "7 : 5", "5 : 7"),
  ["D"], None)

q(164, "Laws of Motion",
  p("The force 'F' acting on a particle of mass 'm' is indicated by the force-time graph shown below. The change in momentum of the particle over the time interval from zero to 8 s is:",
    img(164, 20, (170, 545, 455, 725), "force-time graph: F rises linearly from 0 to 6 N over 0 to 2 s, is -3 N from 2 s to 4 s, and is +3 N from 4 s to 8 s")),
  opts("20 Ns", "12 Ns", "6 Ns", "24 Ns"),
  ["B"], None)

q(165, "Wave Optics",
  p(r"In the Young's double-slit experiment, the intensity of light at a point on the screen where the path difference is \(\lambda\) is K, (\(\lambda\) being the wave length of light used). The intensity at a point where the path difference is \(\lambda/4\), will be:"),
  opts("K/4", "K/2", "Zero", "K"),
  ["B"], None)

q(166, "Laws of Motion",
  p(r"A balloon with mass 'm' is descending down with an acceleration 'a' (where a &lt; g). How much mass should be removed from it so that it starts moving up with an acceleration 'a'?"),
  opts(r"\(\frac{2ma}{g - a}\)", r"\(\frac{ma}{g + a}\)", r"\(\frac{ma}{g - a}\)", r"\(\frac{2ma}{g + a}\)"),
  ["D"], None)

q(167, "Current Electricity",
  p(r"A potentiometer circuit has been set up for finding the internal resistance of a given cell. The main battery, used across the potentiometer wire, has an emf of 2.0 V and a negligible internal resistance. The potentiometer wire itself is 4 m long. When the resistance, R, connected across the given cell, has values of:",
    r"(i) infinity",
    r"(ii) \(9.5\ \Omega\),",
    "the 'balancing lengths', on the potentiometer wire are found to be 3 m and 2.85 m, respectively.",
    "The value of internal resistance of the cell is:"),
  opts(r"\(0.95\ \Omega\)", r"\(0.5\ \Omega\)", r"\(0.75\ \Omega\)", r"\(0.25\ \Omega\)"),
  ["B"], None)

q(168, "Thermodynamics",
  p(r"A monoatomic gas at a pressure P, having a volume V expands isothermally to a volume 2V and then adiabatically to a volume 16V. The final pressure of the gas is: (take \(\gamma = 5/3\))"),
  opts("32P", "P/64", "16P", "64P"),
  ["B"], None)

q(169, "Mechanical Properties of Fluids",
  p("A certain number of spherical drops of a liquid of radius 'r' coalesce to form a single drop of radius 'R' and volume 'V'. If 'T' is the surface tension of the liquid, then:"),
  opts(r"energy = \(3VT\left(\frac{1}{r} + \frac{1}{R}\right)\) is absorbed.",
       r"energy = \(3VT\left(\frac{1}{r} - \frac{1}{R}\right)\) is released.",
       "energy is neither released nor absorbed.",
       r"energy = \(4VT\left(\frac{1}{r} - \frac{1}{R}\right)\) is released."),
  ["B"], None)

q(170, "System of Particles and Rotational Motion",
  p("A body of mass (4m) is lying in x-y plane at rest. It suddenly explodes into three pieces. Two pieces, each of mass (m) move perpendicular to each other with equal speeds (v). The total kinetic energy generated due to explosion is:"),
  opts(r"\(\frac{3}{2}mv^2\)", r"\(2mv^2\)", r"\(4mv^2\)", r"\(mv^2\)"),
  ["A"], None)

at(21)

q(171, "Atoms",
  p(r"Hydrogen atom in ground state is excited by a monochromatic radiation of \(\lambda\) = 975 Å. Number of spectral lines in the resulting spectrum emitted will be:"),
  opts("2", "6", "10", "3"),
  ["B"], None)

q(172, "Gravitation",
  p(r"A black hole is an object whose gravitational field is so strong that even light cannot escape from it. To what approximate radius would earth (mass = \(5.98 \times 10^{24}\) kg) have to be compressed to be a black hole?"),
  opts(r"\(10^{-6}\) m", r"\(10^{-2}\) m", "100 m", r"\(10^{-9}\) m"),
  ["B"], None)

q(173, "Motion in a Plane",
  p(r"A projectile is fired from the surface of the earth with a velocity of 5 ms<sup>-1</sup> and angle \(\theta\) with the horizontal. Another projectile fired from another planet with a velocity of 3 ms<sup>-1</sup> at the same angle follows a trajectory which is identical with the trajectory of the projectile fired from the earth. The value of the acceleration due to gravity on the planet is (in ms<sup>-2</sup>) is: (given g = 9.8 ms<sup>-2</sup>)"),
  opts("5.9", "16.3", "110.8", "3.5"),
  ["D"], None)

q(174, "Thermal Properties of Matter",
  p(r"Certain quantity of water cools from \(70^\circ\)C to \(60^\circ\)C in the first 5 minutes and to \(54^\circ\)C in the next 5 minutes. The temperature of the surroundings is:"),
  opts(r"\(20^\circ\)C", r"\(42^\circ\)C", r"\(10^\circ\)C", r"\(45^\circ\)C"),
  ["D"], None)

q(175, "System of Particles and Rotational Motion",
  p(r"A solid cylinder of mass 50 kg and radius 0.5 m is free to rotate about the horizontal axis. A massless string is wound round the cylinder with one end attached to it and other hanging freely. Tension in the string required to produce an angular acceleration of 2 revolutions s<sup>-2</sup> is:"),
  opts("50 N", "78.5 N", "157 N", "25 N"),
  ["C"], None)

q(176, "Thermal Properties of Matter",
  p(r"Steam at \(100^\circ\)C is passed into 20 g of water at \(10^\circ\)C. When water acquires a temperature of \(80^\circ\)C, the mass of water present will be: [Take specific heat of water = 1 cal g<sup>-1</sup> \(^\circ\)C<sup>-1</sup> and latent heat of steam = 540 cal g<sup>-1</sup>]"),
  opts("31.5 g", "42.5 g", "22.5 g", "24 g"),
  ["C"], None)

q(177, "Nuclei",
  p(r"A radio isotope 'X' with a half life \(1.4 \times 10^9\) years decays to 'Y' which is stable. A sample of the rock from a cave was found to contain 'X' and 'Y' in the ratio 1 : 7. The age of the rock is:"),
  opts(r"\(3.92 \times 10^9\) years", r"\(4.20 \times 10^9\) years", r"\(8.40 \times 10^9\) years", r"\(1.96 \times 10^9\) years"),
  ["B"], None)

q(178, "Alternating Current",
  p("A transformer having efficiency of 90% is working on 200 V and 3 kW power supply. If the current in the secondary coil is 6 A, the voltage across the secondary coil and the current in the primary coil respectively are:"),
  opts("450 V, 15 A", "450 V, 13.5 A", "600 V, 15 A", "300 V, 15 A"),
  ["A"], None)

q(179, "Dual Nature of Radiation and Matter",
  p(r"When the energy of the incident radiation is increased by 20%, the kinetic energy of the photoelectrons emitted from a metal surface increased from 0.5 eV to 0.8 eV. The work function of the metal is:"),
  opts("1.0 eV", "1.3 eV", "1.5 eV", "0.65 eV"),
  ["A"], None)

q(180, "Kinetic Theory",
  p("The mean free path of molecules of a gas, (radius 'r') is inversely proportional to:"),
  opts(r"\(r^2\)", r"\(r\)", r"\(\sqrt{r}\)", r"\(r^3\)"),
  ["A"], None)

paper.save()
