"""NEET (UG) 2023 (7 May 2023), Physics (Q1 - Q50 as printed, Sections A and B), from Resonance's paper with answers and solutions."""
from transcribe.kit import Paper, opts, p

paper = Paper("2023-cmain-phy")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(1, "Alternating Current",
  p(r"In a series LCR circuit, the inductance L is 10 mH, capacitance C is \(1\ \mu\)F and resistance R is \(100\ \Omega\). The frequency at which resonance occurs is :"),
  opts("15.9 kHz", "1.59 rad/s", "1.59 kHz", "15.9 rad/s"),
  ["C"],
  p(r"\(f = \frac{1}{2\pi\sqrt{LC}}\)",
    r"\(= \frac{1}{2 \times 3.14\sqrt{10 \times 10^{-3} \times 10^{-6}}}\)",
    r"\(= \frac{10^4}{6.28}\)",
    r"\(= \frac{10}{6.28} \times 10^3\)",
    "= 1.59 kHz"))

q(2, "Current Electricity",
  p("The magnitude and direction of the current in the following circuit is",
    img(2, 2, (165, 805, 470, 945), "a loop ABCD with a 2 ohm resistor and a 10 V and a 5 V cell in series along AB (the cells opposing), a 1 ohm resistor near B, and a 7 ohm resistor along DC")),
  opts("0.5 A from A to B through E", r"\(\frac{5}{9}\) A from A to B through E", "1.5 A from B to A through E", "0.2 A from B to A through E"),
  ["A"],
  p("Direction of current is from A to B",
    r"\(i = \frac{10 - 5}{2 + 7 + 1} = \frac{5}{10} = 0.5\) A"))

at(3)

q(3, "Current Electricity",
  p(r"If the galvanometer G does not show any deflection in the circuit shown, the value of R is given by:",
    img(3, 3, (165, 170, 530, 305), "a circuit with a 10 V cell and a 400 ohm resistor in series with R to the common line, and a galvanometer G in series with a 2 V cell across R")),
  opts(r"\(50\ \Omega\)", r"\(100\ \Omega\)", r"\(400\ \Omega\)", r"\(200\ \Omega\)"),
  ["B"],
  p(img(3, 3, (165, 445, 530, 610), "the same circuit with the potential 2 V at the junction above R and no current through G (IR = 0)"),
    r"\(I = \frac{10}{400 + R}\)",
    "IR = 2",
    r"\(\frac{10R}{400 + R} = 2\)",
    "10R = 800 + 2R",
    "8R = 800",
    r"\(R = 100\ \Omega\)"))

q(4, "Kinetic Theory",
  p(r"The temperature of a gas is \(-50^\circ\) C. To what temperature the gas should be heated so that the rms speed is increased by 3 times?"),
  opts(r"\(3295^\circ\)C", "3097 K", "223 K", r"\(669^\circ\)C"),
  ["A"],
  p(r"\(\frac{V_{rms_1}}{V_{rms_2}} = \sqrt{\frac{T_1}{T_2}}\)",
    r"\(\frac{1}{4} = \sqrt{\frac{T_1}{T_2}}\)",
    r"\(T_2 = 16\,T_1\)",
    r"\(= 16 \times (273 - 50)\) K",
    r"\(= 16 \times 223\) K",
    "= 3968 K",
    r"\(T_2 = 3968 - 273\)",
    r"\(= 3295^\circ\)C"),
  note="The printed working takes the final rms speed as 4 times the initial one (\"increased by 3 times\" meaning 3 times more), which gives option (1); this is the answer Resonance gives.")

at(4)

q(5, "System of Particles and Rotational Motion",
  p("The ratio of radius of gyration of a solid sphere of mass M and radius R about its own axis to the radius of gyration of thin hollow sphere of same mass and radius about its axis is :"),
  opts(r"\(\sqrt{5} : \sqrt{3}\)", r"\(\sqrt{2} : \sqrt{5}\)", r"\(\sqrt{5} : \sqrt{2}\)", r"\(\sqrt{3} : \sqrt{5}\)"),
  ["D"],
  p(r"\(MK_1^2 = \frac{2}{5}MR^2\)",
    r"\(MK_2^2 = \frac{2}{3}MR^2\)",
    r"\(\frac{K_1}{K_2} = \sqrt{\frac{3}{5}}\)"),
  note="The source prints the options without their square roots; restored (K1 : K2 = sqrt(3) : sqrt(5)).")

q(6, "Thermodynamics",
  p(r"A Carnot engine has an efficiency of 50% when its source is at temperature \(327^\circ\) C. The temperature of the sink is :"),
  opts(r"\(15^\circ\)C", r"\(100^\circ\) C", r"\(200^\circ\)C", r"\(27^\circ\)C"),
  ["D"],
  p(r"\(T_1 = 327 + 273 = 600\) K",
    r"\(\eta = \frac{1}{2} = 1 - \frac{T_2}{T_1}\)",
    r"\(\frac{1}{2} = \frac{T_2}{T_1}\)",
    r"\(T_2 = \frac{T_1}{2} = 300\) K",
    r"\(T_2 = 27^\circ\)C"))

q(7, "Motion in a Plane",
  p(r"A bullet is fired from a gun at the speed of 280 ms<sup>-1</sup> in the direction \(30^\circ\) above the horizontal. The maximum height attained by the bullet is (g = 9.8 ms<sup>-2</sup>, sin \(30^\circ\) = 0.5):"),
  opts("2000 m", "1000 m", "3000 m", "2800 m"),
  ["B"],
  p(r"\(H = \frac{u^2\sin^2\theta}{2g}\)",
    r"\(= \frac{(280)^2 \cdot \frac{1}{4}}{2(9.8)} = 1000\) m"))

at(5)

q(8, "Electric Charges and Fields",
  p(r"An electric dipole is placed at an angle of \(30^\circ\) with an electric field of intensity \(2 \times 10^5\) NC<sup>-1</sup>. It experiences a torque equal to 4 N m. Calculate the magnitude of charge on the dipole, if the dipole length is 2 cm."),
  opts("6 mC", "4 mC", "2 mC", "8 mC"),
  ["C"],
  None,
  note=r"Printed working (\(\tau = qlE\), \(q = 4\times10^{-5}/2\times10^{-2}\)) leaves out sin 30 degrees and is dropped; correct: \(q = \tau/(lE\sin 30^\circ) = 4/(2\times10^{-2}\times2\times10^5\times0.5) = 2\) mC.")

q(9, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p("Given below are two statements :",
    r"<b>Statement I :</b> Photovoltaic devices can convert optical radiation into electricity.",
    r"<b>Statement II :</b> Zener diode is designed to operate under reverse bias in breakdown region.",
    r"In the light of the above statements, choose the <b>most appropriate</b> answer from the options given below :"),
  opts(r"Both <b>Statement I</b> and <b>Statement II</b> are incorrect.",
       r"<b>Statement I</b> is correct but <b>Statement II</b> is incorrect.",
       r"<b>Statement I</b> is incorrect but <b>Statement II</b> is correct.",
       r"Both <b>Statement I</b> and <b>Statement II</b> are correct."),
  ["D"],
  None)

q(10, "Units and Measurement",
  p("The errors in the measurement which arise due to unpredictable fluctuations in temperature and voltage supply are :"),
  opts("Personal errors", "Lease count errors", "Random errors", "Instrumental errors"),
  ["C"],
  None)

q(11, "Waves",
  p("The ratio of frequencies of fundamental harmonic produced by an open pipe to that of closed pipe having the same length is :"),
  opts("2 : 1", "1 : 3", "3 : 1", "1 : 2"),
  ["A"],
  p(r"\(\frac{f_1}{f_2} = \frac{v/2\ell}{v/4\ell} = \frac{2}{1}\)"))

at(6)

q(12, "Magnetism and Matter",
  p("The net magnetic flux through any closed surface is :"),
  opts("Positive", "Infinity", "Negative", "Zero"),
  ["D"],
  p("As magnetic field lines form closed loops",
    r"\(\oint \vec{B}\cdot d\vec{s} = 0\) always"))

q(13, "Dual Nature of Radiation and Matter",
  p("The work functions of Caesium (Cs), Potassium (K) and Sodium (Na) are 2.14 eV, 2.30 eV and 2.75 eV respectively. If incident electromagnetic radiation has an incident energy of 2.20 eV, Which of these photosensitive surfaces may emit photoelectrons?"),
  opts("Both Na and K", "K only", "Na only", "Cs only"),
  ["D"],
  p("For Cs, work function is less than the energy of incident photon."))

q(14, "Dual Nature of Radiation and Matter",
  p("The minimum wavelength of X-rays produced by an electron accelerated through a potential difference of V volts is proportional to :"),
  opts(r"\(\frac{1}{V}\)", r"\(\frac{1}{\sqrt{V}}\)", r"\(V^2\)", r"\(\sqrt{V}\)"),
  ["A"],
  p(r"\(\frac{hc}{\lambda} = eV\)",
    r"\(\lambda = \frac{hc}{eV}\)"))

q(15, "Alternating Current",
  p("A 12 V, 60 W lamp is connected to the secondary of a step down transformer, whose primary is connected to ac mains of 220 V. Assuming the transformer to be ideal, what is the current in the primary winding ?"),
  opts("2.7 A", "3.7 A", "0.37 A", "0.27 A"),
  ["D"],
  p("For ideal transformer",
    r"\(e_s I_s = e_p I_p\)",
    r"\(60 = 220\,I_p\)",
    r"\(I_p = 0.27\) A"))

at(7)

q(16, "Ray Optics and Optical Instruments",
  p(r"Light travels a distance x in time \(t_1\) in air and 10x in time \(t_2\) in another denser medium. What is the critical angle for this medium?"),
  opts(r"\(\sin^{-1}\left(\frac{10t_2}{t_1}\right)\)", r"\(\sin^{-1}\left(\frac{t_1}{10t_2}\right)\)",
       r"\(\sin^{-1}\left(\frac{10t_1}{t_2}\right)\)", r"\(\sin^{-1}\left(\frac{t_2}{t_1}\right)\)"),
  ["C"],
  p(r"\(V_1 = \frac{x}{t_1}\) (rarer)",
    r"\(V_2 = \frac{10x}{t_2}\) (denser)",
    r"\(\sin c = \frac{1}{\left(\frac{n_D}{n_r}\right)} = \frac{n_r}{n_D} = \frac{V_D}{V_r}\), since \(\mu \propto \frac{1}{v}\)",
    r"\(\sin c = \frac{10x}{t_2} \times \frac{t_1}{x} = \frac{10t_1}{t_2}\)",
    r"\(c = \sin^{-1}\left(\frac{10t_1}{t_2}\right)\)"))

q(17, "Units and Measurement",
  p(r"A metal wire has mass \((0.4 \pm 0.002)\) g, radius \((0.3 \pm 0.001)\) mm and length \((5 \pm 0.02)\) cm. The maximum possible percentage error in the measurement of density will nearly be:"),
  opts("1.3 %", "1.6 %", "1.4 %", "1.2 %"),
  ["B"],
  p(r"\(d = \frac{m}{\pi r^2 \ell}\)",
    r"\(\frac{\Delta d}{d} = \pm\left[\frac{\Delta m}{m} + 2\frac{\Delta r}{r} + \frac{\Delta \ell}{\ell}\right]\)",
    r"\(\frac{\Delta d}{d} \times 100 = \left[\frac{.002}{.4} + \frac{2(0.001)}{0.3} + \frac{.02}{5}\right] \times 100\)",
    r"\(= \left[\frac{.02}{4} + \frac{.02}{3} + \frac{.02}{5}\right]100\%\)",
    r"\(= \frac{2}{4} + \frac{2}{3} + \frac{2}{5}\)",
    "= 0.50 + 0.67 + 0.40",
    "= 1.57",
    "= 1.6%"))

at(8)

q(18, "Wave Optics",
  p("For Young's double slit experiment, two statements are given below:",
    r"<b>Statement I :</b> If screen is moved away from the plane of slits, angular separation of the fringes remains constant.",
    r"<b>Statement II :</b> If the monochromatic source is replaced by another monochromatic source of larger wavelength, the angular separation of fringes decreases.",
    "In the light of the above statements, choose the correct answer from the options given below:"),
  opts(r"Both <b>Statement I</b> and <b>Statement II</b> are false.",
       r"<b>Statement I</b> true but <b>Statement II</b> is false.",
       r"<b>Statement I</b> is false but <b>Statement II</b> is true.",
       r"Both <b>Statement I</b> and <b>Statement II</b> are true."),
  ["B"],
  p(r"\(\beta = \frac{\lambda D}{d}\)",
    r"\(\theta = \frac{\beta}{D} = \frac{\lambda}{d}\)",
    "Statement I is True",
    "Statement II is False"))

q(19, "Nuclei",
  p(r"The half life of a radioactive substance is 20 Minutes. In How much time, the activity of substance drops to \(\left(\frac{1}{16}\right)^{th}\) of its initial value?"),
  opts("40 minutes", "60 minutes", "80 minutes", "20 minutes"),
  ["C"],
  p(r"\(A = \frac{A_0}{2^n}\)",
    r"\(\frac{A_0}{16} = \frac{A_0}{2^n}\)",
    "n = 4 half lives",
    r"\(= 4 \times 20\) = 80 minutes"))

at(9)

q(20, "Electrostatic Potential and Capacitance",
  p(r"The equivalent capacitance of the system shown in the following circuit is :",
    img(20, 9, (180, 165, 540, 335), "a 3 microfarad capacitor in series with a parallel pair of 3 microfarad capacitors")),
  opts(r"\(3\ \mu\)F", r"\(6\ \mu\)F", r"\(9\ \mu\)F", r"\(2\ \mu\)F"),
  ["D"],
  p(r"\(C_1 = 3 + 3 = 6\ \mu\)F",
    r"\(C_{eq} = \frac{3 \times 6}{3 + 6} = 2\ \mu\)F"))

q(21, "Current Electricity",
  p(r"Resistance of a carbon resistor determined from colour codes is \((22000 \pm 5\%)\ \Omega\). The colour of third band must be:"),
  opts("Green", "Orange", "Yellow", "Red"),
  ["B"],
  p(r"\(R = 22000 \pm 5\%\)",
    r"\(= 22 \times 10^3 \pm 5\ \%\)",
    r"\(R = AB \times 10^C \pm D\%\), C = 3 = orange"))

q(22, "Electromagnetic Waves",
  p("An ac source is connected to an capacitor C. Due to decrease in its operating frequency:"),
  opts("displacement current increases.", "displacement current decreases.",
       "capacitive reactance remains constant", "capacitive reactance decreases"),
  ["B"],
  p(r"\(q = CV_0\sin\omega t\)",
    r"\(i = \frac{dq}{dt} = CV_0\omega\cos\omega t\)",
    r"\(\frac{CV_0}{\left(\frac{1}{\omega}\right)}\cos\omega t\)",
    r"\(X_C = \frac{1}{C\omega}\)",
    r"\(\omega \downarrow,\ X_C \uparrow,\ i_d \downarrow\)"))

at(10)

q(23, "Motion in a Straight Line",
  p(r"A vehicle travels half the distance with speed \(\vartheta\) and the remaining distance with speed \(2\vartheta\). Its average speed is:"),
  opts(r"\(\frac{2\vartheta}{3}\)", r"\(\frac{4\vartheta}{3}\)", r"\(\frac{3\vartheta}{3}\)", r"\(\frac{3\vartheta}{3}\)"),
  ["B"],
  p(r"\(V_{av} = \frac{2(v)(2v)}{3v}\)",
    r"\(= \frac{4v}{3}\)"),
  note="Options (3) and (4) are printed identically in the source; the answer (2) is unaffected.")

q(24, "Mechanical Properties of Fluids",
  p(r"The amount of energy required to form a soap bubble of radius 2 cm from a soap solution is nearly: (surface tension of soap solution = 0.03 N m<sup>-1</sup>)"),
  opts(r"\(5.06 \times 10^{-4}\) J", r"\(3.01 \times 10^{-4}\) J", r"\(50.1 \times 10^{-4}\) J", r"\(30.16 \times 10^{-4}\) J"),
  ["B"],
  p(r"\(U = 2T(4\pi r^2)\)",
    r"\(= 2 \times 0.03 \times 4\pi(2 \times 10^{-2})^2\)",
    r"\(= 2 \times 4\pi \times 4 \times 3 \times 10^{-6}\)",
    r"\(= 96\pi \times 10^{-6}\) J",
    r"\(= 96 \times 3.14 \times 10^{-6}\) J",
    r"\(= 3.01 \times 10^{-4}\) J"))

q(25, "Mechanical Properties of Fluids",
  p("The venturi-meter works on:"),
  opts("Bernoulli's principle", "The principle of parallel axes", "The principle of perpendicular axes", "Huygen's principle"),
  ["A"],
  None)

at(11)

q(26, "Atoms",
  p(r"In hydrogen spectrum, the shortest wavelength in the Balmer series is \(\lambda\). The shortest wavelength in the Bracket series is :"),
  opts(r"\(4\lambda\)", r"\(9\lambda\)", r"\(16\lambda\)", r"\(2\lambda\)"),
  ["A"],
  p(r"\(\frac{1}{\lambda_{Balmer}} = R\left[\frac{1}{4} - \frac{1}{\infty}\right] = 1/\lambda\)",
    r"\(\frac{1}{\lambda_{Bracket}} = R\left[\frac{1}{16} - \frac{1}{\infty}\right]\)",
    r"\(\frac{\lambda_{Bracket}}{\lambda} = \frac{R/4}{R/16} = 4\)",
    r"\(\lambda_{Bracket} = 4\lambda\)"))

q(27, "Work, Energy and Power",
  p("The potential energy of a long spring when stretched by 2 cm is U. If the spring is stretched by 8 cm, potential energy stored in it will be:"),
  opts("4U", "8U", "16U", "2U"),
  ["C"],
  p(r"\(U = \frac{1}{2}kx^2\)",
    r"\(U = \frac{1}{2}k(2)^2\)",
    r"\(U' = \frac{1}{2}k(8)^2\)",
    r"\(\frac{U'}{U} = \frac{64}{4}\)",
    r"\(U' = 16U\)"))

q(28, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p("A full wave rectifier circuit consists of two p-n junctions diodes, a centre-tapped transformer, capacitor and a load resistance. Which of these components remove the ac ripple from the rectified output?"),
  opts("p-n junction diodes", "Capacitor", "Load resistance", "A centre-tapped transformer"),
  ["B"],
  None)

at(12)

q(29, "Electromagnetic Induction",
  p(r"The magnetic energy stored in an inductor of inductance 4 \(\mu\)H carrying a current of 2 A is:"),
  opts("4 mJ", "8 mJ", r"8 \(\mu\)J", r"4 \(\mu\)J"),
  ["C"],
  p(r"\(U = \frac{1}{2}LI^2\)",
    r"\(= \frac{1}{2} \times 4 \times 10^{-6}(2)^2\)",
    r"\(= 8\ \mu\)J"))

q(30, "Electric Charges and Fields",
  p(r"If \(\oint_S \vec{E}\cdot d\vec{s} = 0\) over a surface, then :"),
  opts("The magnitude of electric field on the surface is constant.",
       "All the charges must necessarily be inside the surface.",
       "The electric field inside the surface is necessarily uniform.",
       "The number of flux lines entering the surface must be equal to the number of flux lines leaving it."),
  ["D"],
  None)

q(31, "Laws of Motion",
  p("A football player is moving southward and suddenly turns eastward with the same speed to avoid an opponent. The force that acts on the player while turning is:"),
  opts("along northward", "along north-east", "along north-west", "along eastward"),
  ["B"],
  p(r"\(V_i\) = southward \((\hat{j})\)",
    r"\(V_f\) = eastward \((\hat{i})\)",
    r"\(a = \frac{V_f - V_i}{\Delta t} = \frac{\hat{i} + \hat{j}}{\Delta t}\)",
    r"\(\hat{i} + \hat{j}\) means northeast",
    "Means force acts on the player always North east."))

at(13)

q(32, "Mechanical Properties of Solids",
  p("Let a wire be suspended from the ceiling (rigid support) and stretched by a weight W attached at its free end. The longitudinal stress at any point of cross-sectional area A of the wire is :"),
  opts("W / A", "W / 2A", "Zero", "2W / A"),
  ["A"],
  p(r"Stress = \(\frac{W}{A}\)"))

q(33, "System of Particles and Rotational Motion",
  p("The angular acceleration of a body, moving along the circumference of a circle, is :"),
  opts("along the radius towards the centre", "along the tangent to its position",
       "along the axis of rotation", "along the radius, away from centre"),
  ["C"],
  None)

q(34, "Electromagnetic Waves",
  p(r"In a plane electromagnetic wave travelling in free space, the electric field component oscillates sinusoidally at a frequency of \(2.0 \times 10^{10}\) Hz and amplitude 48 V m<sup>-1</sup>. Then the amplitude of oscillating magnetic field is : (Speed of light in free space = \(3 \times 10^8\) m s<sup>-1</sup>)"),
  opts(r"\(1.6 \times 10^{-8}\) T", r"\(1.6 \times 10^{-7}\) T", r"\(1.6 \times 10^{-6}\) T", r"\(1.6 \times 10^{-9}\) T"),
  ["B"],
  p(r"\(C = \frac{E_0}{B_0}\)",
    r"\(B_0 = \frac{E_0}{C}\)",
    r"\(= \frac{48}{3 \times 10^8}\)",
    r"\(= 16 \times 10^{-8}\) T",
    r"\(= 1.6 \times 10^{-7}\) T"))

at(14)

q(35, "Gravitation",
  p("Two bodies of mass m and 9m are placed at a distance R. The gravitational potential on the line joining the bodies where the gravitational field equals zero, will be (G = gravitational constant) :"),
  opts(r"\(-\frac{12Gm}{R}\)", r"\(-\frac{16Gm}{R}\)", r"\(-\frac{20Gm}{R}\)", r"\(-\frac{8Gm}{R}\)"),
  ["B"],
  p(r"\(E_g = 0\)",
    r"\(\frac{Gm}{x^2} = \frac{G\,9m}{(R - x)^2}\)",
    r"\(\frac{1}{x} = \frac{3}{R - x}\)",
    "R - x = 3x",
    "4x = R",
    r"\(x = \frac{R}{4}\), \(R - x = \frac{3R}{4}\)",
    r"\(V_p = -\frac{Gm}{x} - \frac{G(9m)}{R - x}\)",
    r"\(= -\frac{4Gm}{R} - \frac{9Gm \cdot 4}{3R}\)",
    r"\(= -\frac{16Gm}{R}\)"))

q(36, "Ray Optics and Optical Instruments",
  p("In the figure shown here, what is the equivalent focal length of the combination of lenses (Assume that all layers are thin) ?",
    img(36, 14, (195, 975, 520, 1150), "a biconvex lens of refractive index 1.5 with R1 = R2 = 20 cm, with a medium of index n1 = 1.5 above it and n2 = 1.6 below it, the lens enclosed between two layers")),
  opts("-40 cm", "-100 cm", "-50 cm", "40 cm"),
  ["B"],
  p(r"\(\frac{1}{f_1} = (1.6)\left[\frac{1}{\infty} - \frac{1}{20}\right] = -0.6 \times \frac{1}{20}\)",
    r"\(\frac{1}{f_2} = (1.5 - 1)\left[\frac{1}{20} - \frac{1}{-20}\right] = 0.5 \times \frac{2}{20} = \frac{1}{20}\)",
    r"\(\frac{1}{f_3} = (1.6 - 1)\left[\frac{1}{-20} + \frac{1}{\infty}\right] = 0.6 \times \frac{1}{20}\)",
    r"\(\frac{1}{f} = \frac{1}{f_1} + \frac{1}{f_2} + \frac{1}{f_3}\)",
    r"\(= \frac{1}{20}[-0.6 + 1 - 0.6]\)",
    r"\(\frac{1}{f} = \frac{-0.2}{20}\)",
    r"\(f = \frac{-200}{2} = -100\)"))

at(15)

q(37, "Laws of Motion",
  p(r"Calculate the maximum acceleration of a moving car so that a body lying on the floor of the car remains stationary. The coefficient of static friction between the body and the floor is 0.15 (g = 10 m s<sup>-2</sup>)."),
  opts(r"150 m s<sup>-2</sup>", r"1.5 m s<sup>-2</sup>", r"50 m s<sup>-2</sup>", r"1.2 m s<sup>-2</sup>"),
  ["B"],
  p(r"\(ma = \mu mg\)",
    r"\(a = \mu g\)",
    r"\(= 0.15 \times 10\)",
    r"\(= 1.5\) m/s<sup>2</sup>"))

q(38, "Gravitation",
  p(r"A satellite is orbiting just above the surface of the earth with period T. If d is the density of the earth and G is the universal constant of gravitation, the quantity \(\frac{3\pi}{Gd}\) represents :"),
  opts(r"\(T^2\)", r"\(T^3\)", r"\(\sqrt{T}\)", "T"),
  ["A"],
  p(r"\(\frac{3\pi}{Gd} = \frac{3\pi}{\frac{FL^2}{M_1M_2} \times \frac{M}{L^3}} = \frac{ML}{F}\)",
    r"\(= \frac{M^1L^1}{M^1L^1T^{-2}} = T^2\)"))

at(16)

q(39, "Oscillations",
  p("The x-t graph of a particle performing simple harmonic motion is shown in the figure. The acceleration of the particle at t = 2 s is :",
    img(39, 16, (195, 180, 520, 405), "x-t graph (x in metres) of a sinusoid starting at the origin, reaching +1 at t = 2 s, zero at t = 4 s, -1 at t = 6 s and zero at t = 8 s")),
  opts(r"\(-\frac{\pi^2}{8}\) m s<sup>-2</sup>", r"\(\frac{\pi^2}{16}\) m s<sup>-2</sup>",
       r"\(-\frac{\pi^2}{16}\) m s<sup>-2</sup>", r"\(\frac{\pi^2}{8}\) m s<sup>-2</sup>"),
  ["C"],
  p("T = 8",
    r"\(\omega = \frac{2\pi}{8} = \frac{\pi}{4}\)",
    r"\(a = -\omega^2 A\)",
    r"\(= -\frac{\pi^2}{16} \times 1\) m/s<sup>2</sup>"))

q(40, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p("For the following logic circuit, the truth table is :",
    img(40, 16, (170, 790, 640, 930), "logic circuit: input A through a NOT gate and input B through a NOT gate, both feeding a NAND gate with output Y")),
  opts(r"A B Y: (0, 0, 0), (0, 1, 1), (1, 0, 1), (1, 1, 1)",
       r"A B Y: (0, 0, 1), (0, 1, 0), (1, 0, 1), (1, 1, 0)",
       r"A B Y: (0, 0, 1), (0, 1, 0), (1, 0, 0), (1, 1, 1)",
       r"A B Y: (0, 0, 1), (0, 1, 1), (1, 0, 1), (1, 1, 0)"),
  ["A"],
  p(r"\(Y = \overline{\bar{A}\cdot\bar{B}}\)",
    "<table><tr><th>A</th><th>B</th><th>\\(\\bar{A}\\)</th><th>\\(\\bar{B}\\)</th><th>\\(\\bar{A}\\cdot\\bar{B}\\)</th><th>Y</th></tr>"
    "<tr><td>0</td><td>0</td><td>1</td><td>1</td><td>1</td><td>0</td></tr>"
    "<tr><td>0</td><td>1</td><td>1</td><td>0</td><td>0</td><td>1</td></tr>"
    "<tr><td>1</td><td>0</td><td>0</td><td>1</td><td>0</td><td>1</td></tr>"
    "<tr><td>1</td><td>1</td><td>0</td><td>0</td><td>0</td><td>1</td></tr></table>"))

at(17)

q(41, "Motion in a Straight Line",
  p(r"A horizontal bridge is built across a river. A student standing on the bridge throws a small ball vertically upwards with a velocity 4 ms<sup>-1</sup>. The ball strikes the water surface after 4 s. The height of bridge above water surface is (Take g = 10 ms<sup>-2</sup>):"),
  opts("60 m", "64 m", "68 m", "56 m"),
  ["B"],
  p(r"\(-h = 4(4) + \frac{1}{2}(-10)(4)^2\)",
    "-h = +16 - 80",
    "h = 64 m"))

q(42, "Ray Optics and Optical Instruments",
  p("Two thin lenses are of same focal lengths (f), but one is convex and the other one is concave. When they are placed in contact with each other, the equivalent focal length of the combination will be:"),
  opts("f/4", "f/2", "Infinite", "Zero"),
  ["C"],
  p(r"\(\frac{1}{f_{eq}} = \frac{1}{f} - \frac{1}{f} = 0\)",
    r"\(f_{eq} = \infty\)"))

q(43, "Moving Charges and Magnetism",
  p(r"A wire carrying a current I along the positive x-axis has length L. It is kept in a magnetic field \(\vec{B} = (2\hat{i} + 3\hat{j} - 4\hat{k})\) T. The magnitude of the magnetic force acting on the wire is:"),
  opts(r"\(\sqrt{5}\,IL\)", "5 IL", r"\(\sqrt{3}\,IL\)", "3 IL"),
  ["B"],
  p(r"\(\vec{F} = i(\vec{L} \times \vec{B})\)",
    r"\(= I[L\hat{i} \times (2\hat{i} + 3\hat{j} - 4\hat{k})]\)",
    r"\(= IL(3\hat{k} + 4\hat{j})\)",
    r"\(|\vec{F}| = 5\,IL\)"))

q(44, "Work, Energy and Power",
  p(r"A bullet from a gun is fired on a rectangular wooden block with velocity u. When bullet travels 24 cm through the block along its length horizontally, velocity of bullet becomes \(\frac{u}{3}\). Then it further penetrates into the block in the same direction before coming to rest exactly at the other end of the block. The total length of the block is:"),
  opts("24 cm", "28 cm", "30 cm", "27 cm"),
  ["D"],
  p(r"\(\left(\frac{u}{3}\right)^2 = u^2 + 2a(24)\) ......(i)",
    r"\(0 = \left(\frac{u}{3}\right)^2 + 2a(S)\) ......(ii)",
    "from (i) & (ii)",
    r"\(2aS = -\frac{u^2}{9}\)",
    r"\(48a = -\frac{8u^2}{9}\)",
    r"\(\frac{S}{24} = \frac{1}{8}\)",
    "S = 3",
    "Total length = 27 cm"))

at(18)

q(45, "Current Electricity",
  p(r"The resistance of platinum wire at \(0^\circ\)C is \(2\ \Omega\) and \(6.8\ \Omega\) at \(80^\circ\)C. The temperature coefficient of resistance of the wire is:"),
  opts(r"\(3 \times 10^{-3}\ ^\circ\text{C}^{-1}\)", r"\(3 \times 10^{-2}\ ^\circ\text{C}^{-1}\)",
       r"\(3 \times 10^{-1}\ ^\circ\text{C}^{-1}\)", r"\(3 \times 10^{-4}\ ^\circ\text{C}^{-1}\)"),
  ["B"],
  p(r"\(\Delta R = R\alpha\,\Delta t\)",
    r"\(\alpha = \frac{\Delta R}{R\,\Delta t}\)",
    r"\(= \frac{6.8 - 2}{2(80)}\)",
    r"\(= \frac{4.8}{2 \times 80}\)",
    r"\(= \frac{2.4}{80} = \frac{0.3}{10}\)",
    r"\(= 0.03\) per \(^\circ\)C"))

q(46, "Electrostatic Potential and Capacitance",
  p("An electric dipole is placed as shown in the figure.",
    img(46, 18, (410, 925, 780, 1050), "a dipole with -q at 3 cm to the left and +q at 3 cm to the right of the origin O, and a point P at 5 cm from O along the line"),
    r"The electric potential (in \(10^2\) V) at point P due to the dipole is (\(\epsilon_0\) = permittivity of free space and \(\frac{1}{4\pi\epsilon_0}\) = K):"),
  opts(r"\(\left(\frac{5}{8}\right)qK\)", r"\(\left(\frac{8}{5}\right)qK\)", r"\(\left(\frac{8}{3}\right)qK\)", r"\(\left(\frac{3}{8}\right)qK\)"),
  ["D"],
  p(r"\(V_P = \frac{Kq}{.02} - \frac{Kq}{.08}\)",
    r"\(= Kq\left[\frac{.08 - .02}{.02 \times .08}\right]\)",
    r"\(= \frac{3}{8}qK \times 10^2\)"),
  note="The printed working adds the two potentials (a sign slip); with the minus sign for the -q charge it gives the printed result 3/8, option (4).")

at(19)

q(47, "Current Electricity",
  p("10 resistors, each of resistance R are connected in series to a battery of emf E and negligible internal resistance. Then those are connected in parallel to the same battery, the current is increased n times. The value of n is:"),
  opts("100", "1", "1000", "10"),
  ["A"],
  p(r"\(I_1 = \frac{E}{10R}\)",
    r"\(I_2 = \frac{E}{\left(\frac{R}{10}\right)} = \frac{10E}{R}\)",
    r"\(\frac{I_2}{I_1} = 100\)"))

q(48, "Moving Charges and Magnetism",
  p("A very long conducting wire is bent in a semi-circular shape from A to B as shown in figure. The magnetic field at point P for steady current configuration is given by:",
    img(48, 19, (440, 925, 740, 1060), "a long wire carrying current i from the left to A, bent into a semicircle of radius R from A to B with P at its centre, and continuing as a long wire from B back to the left")),
  opts(r"\(\frac{\mu_0 i}{4R}\) pointed away from the page", r"\(\frac{\mu_0 i}{4R}\left(1 - \frac{2}{\pi}\right)\) pointed away from page",
       r"\(\frac{\mu_0 i}{4R}\left(1 - \frac{2}{\pi}\right)\) pointed into the page", r"\(\frac{\mu_0 i}{4R}\) pointed into the page"),
  ["B"],
  p(img(48, 19, (170, 1230, 460, 1370), "the same wire with a dashed line from A to P, showing P at distance R from each straight wire"),
    "Pointed away from page."),
  note="The formula line of the printed working did not print; only the figure and the conclusion are given.")

at(20)

q(49, "Atoms",
  p(r"The radius of inner most orbit of hydrogen atom is \(5.3 \times 10^{-11}\) m. What is the radius of third allowed orbit of hydrogen atom?"),
  opts(r"1.06 \(\mathrm{\AA}\)", r"1.59 \(\mathrm{\AA}\)", r"4.77 \(\mathrm{\AA}\)", r"0.53 \(\mathrm{\AA}\)"),
  ["C"],
  p(r"\(R_3 = 5.3 \times 10^{-11} \times (9)\)",
    r"\(= 4.77 \times 10^{-10}\)",
    r"\(= 4.77\ \mathrm{\AA}\)"))

q(50, "Alternating Current",
  p("The net impedance of circuit (as shown in figure) will be:",
    img(50, 20, (195, 560, 480, 720), "a series circuit with an inductor of 50/pi mH, a capacitor of 10^3/pi microfarad and a 10 ohm resistor connected to a 220 V, 50 Hz source")),
  opts(r"\(15\ \Omega\)", r"\(5\sqrt{5}\ \Omega\)", r"\(25\ \Omega\)", r"\(10\sqrt{2}\ \Omega\)"),
  ["B"],
  p(r"\(X_L = L\omega\)",
    r"\(= \frac{50}{\pi} \times 2\pi \times 50 \times 10^{-3}\)",
    r"\(= 5\ \Omega\)",
    r"\(X_C = \frac{1}{C\omega} = \frac{\pi}{10^3 \times 2\pi \times 50 \times 10^{-6}} = 10\ \Omega\)",
    r"\(Z = \sqrt{10^2 + (10 - 5)^2}\)",
    r"\(= \sqrt{100 + 25}\)",
    r"\(= \sqrt{125}\)",
    r"\(= 5\sqrt{5}\)"))

paper.save()
