"""5 Apr 2024 Shift 2, Physics (Q1-Q30), from Career Point's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2024-04-05-s2-phy")
q, img, at = paper.q, paper.img, paper.at

at(1)

q(1, "Ray Optics and Optical Instruments",
  p("Given below are two statements :",
    "<b>Statement I</b> : When the white light passed through a prism, the red light bends lesser than yellow and violet.",
    "<b>Statement II</b> : The refractive indices are different for different wavelengths in dispersive medium.",
    "In the light of the above statements, choose the correct answer from the options given below :"),
  opts("Both Statement I and Statement II are true.", "Statement I is true but Statement II is false.",
       "Both Statement I and Statement II are false.", "Statement I is false but Statement II is true."),
  ["A"],
  p(r"As \(\lambda_{red} \gt \lambda_{yellow} \gt \lambda_{violet}\)",
    "Light ray with longer wavelength bends less."))

q(2, "Dual Nature of Radiation and Matter",
  p(r"Which of the following statement is not true about stopping potential (\(V_0\))?"),
  opts("It depends on the nature of emitter material.", "It depends upon frequency of the incident light.",
       "It increases with increase in intensity of the incident light.", r"It is \(1/e\) times the maximum kinetic energy of electrons emitted."),
  ["C"],
  p(r"\(KE_{max} = h\nu - \phi_0 = eV\)"))

q(3, "Atoms",
  p("The angular momentum of an electron in a hydrogen atom is proportional to : (Where r is the radius of orbit of electron)"),
  opts(r"\(\sqrt{r}\)", r"\(\frac{1}{r}\)", r"\(r\)", r"\(\frac{1}{\sqrt{r}}\)"),
  ["A"],
  p(r"\(F_C = \frac{mv^2}{r}\)",
    r"\(\frac{kq_1q_2}{r^2} = \frac{mv^2}{r}\)",
    r"\(mv^2r^2 = Kq_1q_2 r\)",
    r"\(\frac{L^2}{m} = Kq_1q_2 r\)",
    r"\(L \propto \sqrt{r}\)"))

at(2)

q(4, "Moving Charges and Magnetism",
  p(r"A galvanometer of resistance 100 \(\Omega\) when connected in series with 400 \(\Omega\) measures a voltage of upto 10 V. The value of resistance required to convert the galvanometer into ammeter to read upto 10 A is \(x \times 10^{-2}\ \Omega\). The value of x is :"),
  opts("2", "800", "20", "200"),
  ["C"],
  p(r"\(i_g = \frac{10}{400+100} = 20 \times 10^{-3}\) A",
    "For ammeter",
    "Let shunt resistance = S",
    r"\(i_g R = (i - i_g)S\)",
    r"\(20 \times 10^{-3} \times 100 = 10\,S\)",
    r"\(S = 20 \times 10^{-2}\ \Omega\)"))

q(5, "Electric Charges and Fields",
  p("The vehicles carrying inflammable fluids usually have metallic chains touching the ground :"),
  opts("To conduct excess charge due to air friction to ground and prevent sparking.", "To alert other vehicles.",
       "To protect tyres from catching dirt from ground.", "It is a custom."),
  ["A"],
  p("Static charge is developed due to air friction. This can result in combustion. So, metallic chains is used to discharge excess charge."))

q(6, "Kinetic Theory",
  p("If n is the number density and d is the diameter of the molecule, then the average distance covered by a molecule between two successive collisions (i.e. mean free path) is represented by :"),
  opts(r"\(\frac{1}{\sqrt{2n\pi d^2}}\)", r"\(\sqrt{2}\,n\pi d^2\)", r"\(\frac{1}{\sqrt{2}\,n\pi d^2}\)", r"\(\frac{1}{\sqrt{2}\,n^2\pi^2 d^2}\)"),
  ["C"],
  p("n = number of molecule per unit volume",
    "d = diameter of the molecule",
    r"\(\lambda = \frac{1}{\sqrt{2}\,n\pi d^2}\)  (By Theory)"))

q(7, "Laws of Motion",
  p(r"A particle moves in x-y plane under the influence of a force \(\vec{F}\) such that its linear momentum is \(\vec{P}(t) = \hat{i}\cos(kt) - \hat{j}\sin(kt)\). If k is constant, the angle between \(\vec{F}\) and \(\vec{P}\) will be :"),
  opts(r"\(\frac{\pi}{2}\)", r"\(\frac{\pi}{6}\)", r"\(\frac{\pi}{4}\)", r"\(\frac{\pi}{3}\)"),
  ["A"],
  p(r"\(\vec{P} = \cos(kt)\,\hat{i} - \sin(kt)\,\hat{j}\ ;\ |\vec{P}| = 1\)",
    r"\(\because \vec{P} = m\vec{v}\)",
    r"\(\therefore \hat{P} = \hat{v}\)",
    r"\(\Rightarrow \hat{v} = \cos(kt)\,\hat{i} - \sin(kt)\,\hat{j}\)",
    r"\(\hat{a} = \frac{-k\sin(kt)\,\hat{i} - k\cos(kt)\,\hat{j}}{k}\)",
    r"\(\hat{a} = -\sin kt\,\hat{i} - \cos kt\,\hat{j}\)",
    r"\(\therefore \hat{F} = \hat{a} = -\sin kt\,\hat{i} - \cos kt\,\hat{j}\)",
    r"\(\cos\theta = \frac{\hat{F}\cdot\hat{P}}{|\hat{F}||\hat{P}|} = \frac{-\sin kt\cos kt + \sin kt\cos kt}{1 \times 1} = 0\)",
    r"\(\Rightarrow \theta = \frac{\pi}{2}\)"))

at(3)

q(8, "Moving Charges and Magnetism",
  p(r"The electrostatic force (\(\vec{F}_1\)) and magnetic force (\(\vec{F}_2\)) acting on a charge q moving with velocity v can be written :"),
  opts(r"\(\vec{F}_1 = q\vec{V}\cdot\vec{E},\ \vec{F}_2 = q(\vec{B}\cdot\vec{V})\)", r"\(\vec{F}_1 = q\vec{B},\ \vec{F}_2 = q(\vec{B}\times\vec{V})\)",
       r"\(\vec{F}_1 = q\vec{E},\ \vec{F}_2 = q(\vec{V}\times\vec{B})\)", r"\(\vec{F}_1 = q\vec{E},\ \vec{F}_2 = q(\vec{B}\times\vec{V})\)"),
  ["C"],
  p(r"\(\vec{F}_1 = q\vec{E}\)  (Theory)",
    r"\(\vec{F}_2 = q(\vec{V}\times\vec{B})\)"))

q(9, "Motion in a Plane",
  p(r"A man carrying a monkey on his shoulder does cycling smoothly on a circular track of radius 9 m and completes 120 revolutions in 3 minutes. The magnitude of centripetal acceleration of monkey is (in \(\mathrm{m/s^2}\)):"),
  opts("zero", r"\(16\pi^2\ \mathrm{ms^{-2}}\)", r"\(4\pi^2\ \mathrm{ms^{-2}}\)", r"\(57600\,\pi^2\ \mathrm{ms^{-2}}\)"),
  ["B"],
  p("Given : R = 9 m,",
    "120 revolution in 3 min",
    r"\(\omega = \frac{120\ \mathrm{Rev.}}{3\ \mathrm{min.}} = \frac{120 \times 2\pi\ \mathrm{rad}}{3 \times 60\ \mathrm{sec}} = \frac{4\pi}{3}\) rad/s",
    r"\(a_{centripetal} = \omega^2 R = \left(\frac{4\pi}{3}\right)^2 \times 9 = 16\pi^2\ \mathrm{m/s^2}\)"))

q(10, "Alternating Current",
  p(r"A series LCR circuit is subjected to an AC signal of 200 V, 50 Hz. If the voltage across the inductor (L = 10 mH) is 31.4 V, then the current in this circuit is ________ :"),
  opts("68 A", "63 A", "10 A", "10 mA"),
  ["C"],
  p(r"Voltage across inductor \(V_L = IX_L\)",
    r"\(31.4 = I[L\omega]\)",
    r"\(31.4 = I[L(2\pi f)]\)",
    r"\(31.4 = I[10 \times 10^{-3}(2 \times 3.14) \times 50]\)",
    r"\(\Rightarrow I = 10\) A"))

q(11, "Units and Measurement",
  p(r"What is the dimensional formula of \(ab^{-1}\) in the equation \(\left(P + \frac{a}{V^2}\right)(V - b) = RT\), where letters have their usual meaning."),
  opts(r"\([M^0L^3T^{-2}]\)", r"\([ML^2T^{-2}]\)", r"\([M^{-1}L^5T^3]\)", r"\([M^6L^7T^4]\)"),
  ["B"],
  p(r"\(\because [V] = [b]\)",
    r"\(\therefore\) Dimension of b = \([L^3]\)",
    r"\(\&\ [P] = \left[\frac{a}{V^2}\right]\)",
    r"\([a] = [PV^2] = [ML^{-1}T^{-2}]\,[L^6]\)",
    r"Dimension of a = \([ML^5T^{-2}]\)",
    r"\(\therefore ab^{-1} = \frac{[ML^5T^{-2}]}{[L^3]} = [ML^2T^{-2}]\)"))

at(4)

q(12, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p("The output (Y) of logic circuit given below is 0 only when :",
    img(12, 4, (210, 150, 640, 295), "logic circuit: inputs A and B go to an OR gate; B and the constant input 1 go to an AND gate; the outputs of the OR gate and the AND gate feed a second OR gate whose output is Y")),
  opts(r"\(A = 1, B = 0\)", r"\(A = 0, B = 0\)", r"\(A = 1, B = 1\)", r"\(A = 0, B = 1\)"),
  ["B"],
  p(img(12, 4, (205, 370, 640, 560), "the same circuit with A = 0, B = 0: the first OR gate gives 0, the AND gate (inputs 0 and 1) gives 0, and the final OR gate gives Y = 0")))

q(13, "Work, Energy and Power",
  p("A body is moving unidirectionally under the influence of a constant power source. Its displacement in time t is proportional to :"),
  opts(r"\(t^2\)", r"\(t^{2/3}\)", r"\(t^{3/2}\)", r"\(t\)"),
  ["C"],
  p(r"P = constant \(\Rightarrow\) FV = constant",
    r"\(\Rightarrow m\frac{dV}{dt}V = \) constant",
    r"\(\int_0^v V\,dV = (C)\int_0^t dt\)",
    r"\(\left(\frac{V^2}{2}\right) = Ct\)",
    r"\(V \propto t^{1/2}\)",
    r"\(\frac{ds}{dt} \propto t^{1/2}\)",
    r"\(\int_0^s ds = K\int_0^t t^{1/2}\,dt\)",
    r"\(S = K \times \frac{2}{3}\,t^{3/2}\)",
    r"\(S \propto t^{3/2}\)",
    r"\(\therefore\) displacement is proportional to \((t)^{3/2}\)"))

q(14, "Electromagnetic Waves",
  p("Match List-I with List-II :-",
    img(14, 4, (195, 1235, 965, 1395), "table. List-I (EM-Wave): A Infra-red, B Ultraviolet, C X-rays, D Gamma rays. List-II (Wavelength Range): I less than 10^-3 nm, II 400 nm to 1 nm, III 1 mm to 700 nm, IV 1 nm to 10^-3 nm"),
    "Choose the correct answer from the options given below :"),
  opts("(A)-(II), (B)-(I), (C)-(IV), (D)-(III)", "(A)-(III), (B)-(II), (C)-(IV), (D)-(I)",
       "(A)-(IV), (B)-(III), (C)-(II), (D)-(I)", "(A)-(I), (B)-(III), (C)-(II), (D)-(IV)"),
  ["B"],
  p(r"Infrared is the least energetic thus having biggest wavelength (\(\lambda\)) &amp; gamma rays are most energetic thus having smallest wavelength (\(\lambda\))."))

at(5)

q(15, "Thermodynamics",
  p(r"During an adiabatic process, if the pressure of a gas is found to be proportional to the cube of its absolute temperature, then the ratio of \(\frac{C_p}{C_v}\) for the gas is :"),
  opts(r"\(\frac{5}{3}\)", r"\(\frac{9}{7}\)", r"\(\frac{3}{2}\)", r"\(\frac{7}{5}\)"),
  ["C"],
  p(r"\(P \propto T^3\)",
    r"\(PT^{-3} = \) constant",
    r"\(\because \frac{PV}{T} = nR = \) constant from ideal gas equation",
    r"\((P)(PV)^{-3} = \) constant",
    r"\(P^{-2}V^{-3} = \) constant  ....(1)",
    r"\(\because\) Process equation for adiabatic process is",
    r"\(PV^{\gamma} = \) constant  ...(2)",
    "Comparing equation (1) and (2)",
    r"\(\frac{C_p}{C_v} = \gamma = \frac{3}{2}\)"))

q(16, "Mechanical Properties of Solids",
  p("Match List-I with List-II :",
    img(16, 5, (195, 795, 1115, 1030), "table. List-I: A a force that restores an elastic body of unit area to its original state, B two equal and opposite forces parallel to opposite faces, C forces perpendicular everywhere to the surface per unit area same everywhere, D two equal and opposite forces perpendicular to opposite faces. List-II: I Bulk modulus, II Young's modulus, III Stress, IV Shear modulus"),
    "Choose the correct answer from the options given below :"),
  opts("(A)-(II), (B)-(IV), (C)-(I), (D)-(III)", "(A)-(IV), (B)-(II), (C)-(III), (D)-(I)",
       "(A)-(III), (B)-(IV), (C)-(I), (D)-(II)", "(A)-(III), (B)-(I), (C)-(II), (D)-(IV)"),
  ["C"],
  p(r"(A) stress = \(\frac{F_{restoring}}{A}\)",
    "If A = 1",
    r"Stress = \(F_{restoring}\)",
    "(A) &ndash;(III)",
    "(B) Two equal and opposite forces parallel to opposite faces of a block \\(\\Rightarrow\\) Shear stress",
    "(B) &ndash; (IV)",
    r"(C) Forces acting perpendicular to the surface everywhere on a sphere \(\Rightarrow\) Volumetric stress",
    "(C) &ndash; (I)",
    r"(D) Two equal and opposite forces perpendicular to opposite faces of a block \(\Rightarrow\) Longitudinal stress",
    "(D) &ndash; (II)"))

at(6)

q(17, "Experimental Skills",
  p(r"A vernier callipers has 20 divisions on the vernier scale, which coincides with 19<sup>th</sup> division on the main scale. The least count of the instrument is 0.1 mm. One main scale division is equal to ____ mm."),
  opts("1", "0.5", "2", "5"),
  ["C"],
  p("20 VSD = 19 MSD",
    r"1 VSD = \(\frac{19}{20}\) MSD",
    "L.C. = 1 MSD &ndash; 1 VSD",
    r"0.1 mm = 1 MSD &ndash; \(\frac{19}{20}\) MSD",
    r"0.1 = \(\frac{1}{20}\) MSD",
    "1 MSD = 2 mm"))

q(18, "Laws of Motion",
  p("A heavy box of mass 50 kg is moving on a horizontal surface. If co-efficient of kinetic friction between the box and horizontal surface is 0.3 then force of kinetic friction is :"),
  opts("14.7 N", "147 N", "1.47 N", "1470 N"),
  ["B"],
  p(r"Box of 50 kg moving with velocity v on a surface with \(\mu_k = 0.3\)",
    r"\(F_k = \mu_k N = 0.3 \times 50 \times 9.8 = 147\) N"))

q(19, "Gravitation",
  p(r"A satellite revolving around a planet in stationary orbit has time period 6 hours. The mass of planet is one fourth the mass of earth. The radius orbit of planet is : (Given = Radius of geo-stationary orbit for earth is \(4.2 \times 10^4\) km)"),
  opts(r"\(1.4 \times 10^4\) km", r"\(8.4 \times 10^4\) km", r"\(1.68 \times 10^5\) km", r"\(1.05 \times 10^4\) km"),
  ["D"],
  p(r"\(T = \frac{2\pi r^{3/2}}{\sqrt{GM}}\)",
    r"\(\frac{T_1}{T_2} = \left(\frac{r_1}{r_2}\right)^{3/2}\left(\frac{M_2}{M_1}\right)^{1/2}\)",
    r"\(\frac{6}{24} = \frac{(r_1)^{3/2}}{(4.2 \times 10^4)^{3/2}}\left(\frac{M}{M/4}\right)^{1/2}\)",
    r"\(r_1 = 1.05 \times 10^4\) km"))

at(7)

q(20, "Current Electricity",
  p(r"The ratio of heat dissipated per second through the resistance 5 \(\Omega\) and 10 \(\Omega\) in the circuit given below is :",
    img(20, 7, (200, 165, 470, 343), "circuit: a 10 V battery in series with a 20 ohm resistor, and a 5 ohm resistor in parallel with a 10 ohm resistor")),
  opts("1 : 2", "2 : 1", "4 : 1", "1 : 1"),
  ["B"],
  p(img(20, 7, (205, 420, 480, 630), "the same circuit with the current i1 marked through the 5 ohm resistor and i2 through the 10 ohm resistor"),
    r"\(\frac{i_1}{i_2} = \frac{10}{5} = \frac{2}{1}\)",
    r"\(\frac{P_1}{P_2} = \frac{i_1^2 R_1}{i_2^2 R_2} = \left(\frac{2}{1}\right)^2 \times \frac{5}{10} = \frac{2}{1}\)"))

q(21, "Moving Charges and Magnetism",
  p(r"A solenoid of length 0.5 m has a radius of 1 cm and is made up of 'm' number of turns. It carries a current of 5 A. If the magnitude of the magnetic field inside the solenoid is \(6.28 \times 10^{-3}\) T, then the value of m is :"),
  [],
  {"value": 500, "tolerance": 0},
  p(r"\(\mu_0 ni = B\)  n = number of turns per unit length",
    r"\(\mu_0\left(\frac{m}{\ell}\right)i = B\)",
    r"\(m = \frac{B\ell}{\mu_0 i} = \frac{6.28 \times 10^{-3} \times 0.5}{12.56 \times 10^{-7} \times 5}\)",
    "m = 500"))

q(22, "Atoms",
  p(r"The shortest wavelength of the spectral lines in the Lyman series of hydrogen spectrum is 915 Å. The longest wavelength of spectral lines in the Balmer series will be _______ Å."),
  [],
  {"value": 6588, "tolerance": 0},
  p("Lyman Series",
    r"Shortest, \(\frac{hc}{\lambda} = -13.6\left(\frac{1}{n_1^2} - \frac{1}{n_2^2}\right)\)",
    r"\(\lambda \downarrow\ E \uparrow\ ;\ \frac{hc}{\lambda_0} = -13.6\)  (1)",
    "Balmer Series:",
    r"\(\frac{hc}{\lambda_1} = -13.6\left(\frac{1}{2^2} - \frac{1}{3^2}\right)\)",
    r"\(\frac{hc}{\lambda_1} = -13.6\left(\frac{1}{4} - \frac{1}{9}\right)\)",
    r"\(\frac{hc}{\lambda_1} = -13.6 \times \left(\frac{5}{36}\right)\)",
    r"\(\Rightarrow \frac{-13.6\,\lambda_0}{\lambda} = -13.6 \times \frac{5}{36}\)",
    r"\(\lambda_1 = \frac{\lambda_0 \times 36}{5} = \frac{915 \times 36}{5} = 6588\)"))

at(8)

q(23, "Wave Optics",
  p(r"In a single slit experiment, a parallel beam of green light of wavelength 550 nm passes through a slit of width 0.20 mm. The transmitted light is collected on a screen 100 cm away. The distance of first order minima from the central maximum will be \(x \times 10^{-5}\) m. The value of x is :"),
  [],
  {"value": 275, "tolerance": 0},
  p(r"\(\lambda = 550\) nm, d = 0.2 mm, screen distance 100 cm",
    r"\(y = \frac{\lambda D}{d} = \frac{550 \times 10^{-9} \times 100 \times 10^{-2}}{0.2 \times 10^{-3}} = 275 \times 10^{-5}\) m"))

q(24, "Waves",
  p("A sonometer wire of resonating length 90 cm has a fundamental frequency of 400 Hz when kept under some tension. The resonating length of the wire with fundamental frequency of 600 Hz under same tension ________ cm."),
  [],
  {"value": 60, "tolerance": 0},
  p(r"\(f_0 = 400\) Hz ; \(v = \sqrt{\frac{T}{\mu}} = \) constant",
    r"\(\frac{\lambda}{2} = L\ ;\ v = f_0\lambda\)",
    r"\(\frac{v}{2f_0} = L \Rightarrow v = 2Lf_0\)",
    r"\(L' = \frac{v}{2f'} = \frac{2Lf_0}{2f'} = \frac{Lf_0}{f'} = \frac{90 \times 400}{600} = 60\)"))

at(9)

q(25, "System of Particles and Rotational Motion",
  p(r"A hollow sphere is rolling on a plane surface about its axis of symmetry. The ratio of rotational kinetic energy to its total kinetic energy is \(\frac{x}{5}\). The value of x is ___________."),
  [],
  {"value": 2, "tolerance": 0},
  p(r"\(\frac{\frac{1}{2}I\omega^2}{\frac{1}{2}I\omega^2 + \frac{1}{2}mv^2} = \frac{\left(\frac{1}{2}\right)\left(\frac{2}{3}mR^2\right)\omega^2}{\left(\frac{1}{2}\right)\left(\frac{2}{3}mR^2\right)\omega^2 + \frac{1}{2}m(R\omega)^2} = \frac{\frac{2}{3}}{\frac{2}{3}+1} = \frac{2}{5}\)",
    "x = 2"))

q(26, "Mechanical Properties of Fluids",
  p("A hydraulic press containing water has two arms with diameters as mentioned in the figure. A force of 10 N is applied on the surface of water in the thinner arm. The force required to be applied on the surface of water in the thicker arm to maintain equilibrium of water is ________ N.",
    img(26, 9, (205, 615, 560, 835), "U-shaped water-filled hydraulic press: the left (thicker) arm has diameter 14 cm and the right (thinner) arm has diameter 1.4 cm, with a downward force of 10 N applied on the surface in the thinner arm")),
  [],
  {"value": 1000, "tolerance": 0},
  p(r"\(\frac{F_1}{A_1} = \frac{F_2}{A_2}\)",
    r"\(\frac{F_1}{\pi(7)^2} = \frac{10}{\pi \times (0.7)^2}\)",
    r"\(F_1 = 1000\) N"))

q(27, "Electric Charges and Fields",
  p(r"The electric field at point p due to an electric dipole is E. The electric field at point R on equitorial line will be \(\frac{E}{x}\). The value of x :",
    img(27, 9, (210, 1165, 450, 1408), "dipole with charge -q at the left and +q at the right of the centre O on a horizontal axis; point p lies on the axis at distance r beyond +q; points Q and R lie on the vertical line through O (the equatorial line), at distances r and 2r above the axis")),
  [],
  {"value": 16, "tolerance": 0},
  p(r"\(E_p = \frac{2KP}{r^3} = E\)",
    r"\(E_R = \frac{KP}{(2r)^3} = \frac{E}{16}\)",
    "x = 16"))

at(10)

q(28, "Motion in a Plane",
  p("The maximum height reached by a projectile is 64 m. If the initial velocity is halved, the new maximum height of the projectile is ______ m."),
  [],
  {"value": 16, "tolerance": 0},
  p(r"\(H_{max} = \frac{u^2\sin^2\theta}{2g}\)",
    r"\(\frac{H_{1max}}{H_{2max}} = \frac{u_1^2}{u_2^2}\)",
    r"\(\frac{64}{H_{2max}} = \frac{u^2}{(u/2)^2}\)",
    r"\(H_{2max} = 16\) m"))

q(29, "Current Electricity",
  p(r"A wire of resistance 20 \(\Omega\) is divided into 10 equal parts. A combination of two parts are connected in parallel and so on. Now resulting pairs of parallel combination are connected in series. The equivalent resistance of final combination is _______ \(\Omega\)."),
  [],
  {"value": 5, "tolerance": 0},
  p(r"A wire of 20 \(\Omega\) \(\Rightarrow\) 10 equal part",
    r"Each part has resistance = 2 \(\Omega\)",
    r"2 parts are connected in parallel so, R = 1 \(\Omega\)",
    r"Now, there will be 5 parts each of resistance 1 \(\Omega\), they are connected in series.",
    r"\(R_{eq} = 5R,\ R_{eq} = 5\ \Omega\)"))

q(30, "Electromagnetic Induction",
  p("The current in an inductor is given by I = (3t + 8) where t is in second. The magnitude of induced emf produced in the inductor is 12 mV. The self-inductance of the inductor _______ mH."),
  [],
  {"value": 4, "tolerance": 0},
  p(r"\(I = 3t + 8\)",
    r"\(\varepsilon = 12\) mV",
    r"\(|\varepsilon| = L\left|\frac{dI}{dt}\right|\)",
    r"\(12 = L \times 3\)",
    "L = 4 mH"))

paper.save()
