"""29 Jan 2024 Shift 2, Physics (Q1-Q30), from Career Point's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2024-01-29-s2-phy")
q, img, at = paper.q, paper.img, paper.at

TT = '<table><tr><th>A</th><th>B</th><th>Y</th></tr><tr><td>0</td><td>0</td><td>{}</td></tr><tr><td>0</td><td>1</td><td>{}</td></tr><tr><td>1</td><td>0</td><td>{}</td></tr><tr><td>1</td><td>1</td><td>{}</td></tr></table>'

at(1)

q(1, "Laws of Motion",
  p(r"A stone of mass 900 g is tied to a string and moved in a vertical circle of radius 1 m making 10 rpm. The tension in the string, when the stone is at the lowest point is (if \(\pi^2 = 9.8\) and g = 9.8 m/s<sup>2</sup>)"),
  opts("9.8 N", "8.82 N", "97 N", "17.8 N"),
  ["A"],
  p(r"\(\omega = 10\) rpm \(= 10 \times \frac{\pi}{30} = \frac{\pi}{3}\) rad/s",
    r"\(T - mg = m\omega^2 r\), m = 0.9 kg, r = 1 m",
    r"\(T - 0.9 \times 9.8 = 0.9 \times \frac{\pi^2}{9} \times 1\)",
    r"\(T = 0.9 \times 9.8 \left\lbrace 1 + \frac{1}{9} \right\rbrace\)",
    r"\(= 0.9 \times 9.8 \times \frac{10}{9}\)",
    r"= 9.8 N"))

q(2, "Kinetic Theory",
  p(r"The temperature of a gas having \(2.0 \times 10^{25}\) molecules per cubic meter at 1.38 atm (Given, \(k = 1.38 \times 10^{-23}\ \text{JK}^{-1}\)) is"),
  opts("300 K", "200 K", "500 K", "100 K"),
  ["C"],
  p(r"\(PV = NkT\)",
    r"\(\Rightarrow P = \frac{N}{V}kT = nkT\)",
    r"\(\Rightarrow 1.38 \times 101325 = 2 \times 10^{25} \times 1.38 \times 10^{-23}\ T\)",
    r"\(\Rightarrow T = \frac{101325}{200} \approx 500\) K"))

q(3, "Ray Optics and Optical Instruments",
  p("If the distance between object and its two times magnified virtual image produced by a curved mirror is 15 cm, the focal length of the mirror must be"),
  opts("– 12 cm", r"\(\frac{10}{3}\) cm", "– 10 cm", "15 cm"),
  ["C"],
  p(r"Let |u| = x",
    r"\(\frac{1}{v} + \frac{1}{u} = \frac{1}{f}\), \(m = -\frac{v}{u}\)",
    r"\(2 = \frac{-v}{-x} \Rightarrow v = 2x\)",
    r"\(\frac{1}{2x} - \frac{1}{x} = \frac{1}{f}\)",
    r"\(-\frac{1}{2x} = \frac{1}{f}\)",
    r"\(f = -2x\)",
    r"Also \(3x = 15 \Rightarrow x = 5\) cm",
    r"f = – 10 cm"))

at(2)

q(4, "Work, Energy and Power",
  p(r"A bob of mass ‘m’ is suspended by a light string of length ‘L’. It is imparted a minimum horizontal velocity at the lowest point A such that it just completes half circle reaching the top most position B. The ratio of kinetic energies \(\frac{(\text{K.E})_A}{(\text{K.E})_B}\) is",
    img(4, 2, (405, 512, 672, 800), "vertical circle of radius L about O with lowest point A (velocity V_L), side point C (velocity V_m) and topmost point B (velocity V_H), weight mg shown at A and B")),
  opts("3 : 2", "2 : 5", "5 : 1", "1 : 5"),
  ["C"],
  p(r"\(V_L = \sqrt{5gL}\) (A lowest)",
    r"\(V_H = \sqrt{gL}\) (B topmost)",
    r"\(\frac{K_A}{K_B} = \frac{\frac{1}{2}m5gL}{\frac{1}{2}mgL} = \frac{5}{1}\)"))

q(5, "Motion in a Straight Line",
  p(r"A particle is moving in a straight line. The variation of position ‘x’ as a function of time ‘t’ is given as \(x = (t^3 - 6t^2 + 20t + 15)\) m. The velocity of the body when its acceleration becomes zero is"),
  opts("6 m/s", "10 m/s", "8 m/s", "4 m/s"),
  ["C"],
  p(r"\(x = t^3 - 6t^2 + 20t + 15\)",
    r"\(\Rightarrow v = 3t^2 - 12t + 20\)",
    r"\(\Rightarrow a = 6t - 12\)",
    r"For \(a = 0 \Rightarrow t = 2\)",
    r"and \(v_2 = 3 \times 2^2 - 12 \times 2 + 20 = 12 - 24 + 20 = 8\) m/s"))

at(3)

q(6, "Current Electricity",
  p(r"In the given circuit, the current in resistance \(R_3\) is :",
    img(6, 3, (215, 135, 572, 355), "R1 = 2 Ω in series with the parallel combination of R2 = 4 Ω and R3 = 4 Ω, then R4 = 1 Ω, connected across a 10 V battery")),
  opts("1.5 A", "1 A", "2.5 A", "2 A"),
  ["B"],
  p(img(6, 3, (180, 445, 420, 585), "equivalent circuit: three 2 Ω resistors in series with the 10 V battery, current i"),
    r"\(i = \frac{10}{5} = 2\) A",
    r"\(\Rightarrow i_3 = \frac{i}{2} = 1\) A"))

q(7, "Dual Nature of Radiation and Matter",
  p("Two sources of light emit with a power of 200 W. The ratio of number of photons of visible light emitted by each source having wavelengths 300 nm and 500 nm respectively, will be :"),
  opts("1 : 5", "3 : 5", "5 : 3", "1 : 3"),
  ["B"],
  p(r"\(P = \frac{\Delta n}{\Delta t}E_{Ph}\) and \(E_{Ph} \propto \frac{1}{\lambda}\)",
    r"\(\Rightarrow \frac{\Delta n_1}{\Delta t} \times \frac{1}{300} = \frac{\Delta n_2}{\Delta t} \times \frac{1}{500}\)",
    r"\(\Rightarrow \frac{\Delta n_1}{\Delta n_2} = \frac{3}{5}\)"))

q(8, "Electromagnetic Waves",
  p(r"A plane electromagnetic wave of frequency 35 MHz travels in free space along the X-direction. At a particular point (in space and time) \(\vec{E} = 9.6\hat{j}\) V/m. The value of magnetic field at this point is :"),
  opts(r"\(9.6\hat{j}\) T", r"\(9.6 \times 10^{-8}\hat{k}\) T", r"\(3.2 \times 10^{-8}\hat{i}\) T", r"\(3.2 \times 10^{-8}\hat{k}\) T"),
  ["D"],
  p(r"\(E = cB\)",
    r"\(\Rightarrow B = \frac{9.6}{3 \times 10^8} = 3.2 \times 10^{-8}\) T"))

q(9, "Kinetic Theory",
  p("N moles of a polyatomic gas (f = 6) must be mixed with two moles of a monoatomic gas so that the mixture behaves as a diatomic gas. The value of N is :"),
  opts("6", "4", "3", "2"),
  ["B"],
  p(r"\(\langle f \rangle = \frac{N_1f_1 + N_2f_2}{N_1 + N_2}\)",
    r"\(\Rightarrow 5 = \frac{6N + 2 \times 3}{N + 2}\)",
    r"\(\Rightarrow 5N + 10 = 6N + 6\)",
    r"\(\Rightarrow N = 4\)"))

at(4)

q(10, "Work, Energy and Power",
  p(r"The bob of a pendulum was released from a horizontal position. The length of the pendulum is 10 m. If it dissipates 10% of its initial energy against air resistance, the speed with which the bob arrives at the lowest point is [Use, g : 10 ms<sup>–2</sup>]"),
  opts(r"\(6\sqrt{5}\) ms<sup>–1</sup>", r"\(5\sqrt{5}\) ms<sup>–1</sup>", r"\(2\sqrt{5}\) ms<sup>–1</sup>", r"\(5\sqrt{6}\) ms<sup>–1</sup>"),
  ["A"],
  p(r"\(\frac{9}{10}mgl = \frac{1}{2}mv^2\)",
    r"\(\Rightarrow v = \sqrt{1.8gl} = \sqrt{180} = 6\sqrt{5}\) m/s"))

q(11, "Electric Charges and Fields",
  p(r"An electric field is given by \((6\hat{i} + 5\hat{j} + 3\hat{k})\) N/C. The electric flux through a surface area \(30\hat{i}\) m<sup>2</sup> lying in YZ-plane (in SI unit) is :"),
  opts("180", "60", "150", "90"),
  ["A"],
  p(r"\(\phi_E = \vec{E} \cdot \vec{A}\)",
    r"\(\Rightarrow \phi_E = 180\) SI unit"))

q(12, "Gravitation",
  p("A planet takes 200 days to complete one revolution around the Sun. If the distance of the planet from Sun is reduced to one fourth of the original distance, how many days will it take to complete one revolution"),
  opts("20", "25", "50", "100"),
  ["B"],
  p(r"\(T^2 \propto R^3\)",
    r"\(\Rightarrow \frac{T_1}{T_2} = \frac{R^{3/2}}{\left(\frac{R}{4}\right)^{3/2}}\)",
    r"\(\Rightarrow T_2 = \frac{200}{8} = 25\)"))

at(5)

q(13, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p("The truth table for this given circuit is :",
    img(13, 5, (230, 135, 612, 302), "A and B feed an AND gate; NOT A and B feed a second AND gate; both AND outputs feed an OR gate giving Y")),
  opts(TT.format(1, 1, 1, 0), TT.format(1, 0, 1, 0), TT.format(0, 0, 0, 1), TT.format(0, 1, 0, 1)),
  ["D"],
  p(r"\(Y = A \cdot B + \overline{A} \cdot B\)",
    r"\(= (A + \overline{A})B = B\)"))

q(14, "Alternating Current",
  p("In an a.c. circuit voltage and current are given by :",
    r"V = 100 sin (100 t) V and",
    r"\(I = 100 \sin\left(100t + \frac{\pi}{3}\right)\) mA respectively.",
    "The average power dissipated in one cycle is :"),
  opts("25 W", "2.5 W", "10 W", "5W"),
  ["B"],
  p(r"\(P = V_{rms} I_{rms} \cos\phi\)",
    r"\(= \frac{100}{\sqrt{2}} \times \frac{100}{\sqrt{2}} \cos\frac{\pi}{3} \times 10^{-3}\)",
    "= 2.5 W"))

q(15, "Units and Measurement",
  p(r"A physical quantity Q is found to depend on quantities a, b, c by the relation \(Q = \frac{a^4b^3}{c^2}\). The percentage error in a, b and c are 3 %, 4% and 5 % respectively.",
    "Then, the percentage error in Q is :"),
  opts("14 %", "34 %", "66 %", "43 %"),
  ["B"],
  p(r"\(\frac{\Delta Q}{Q} = \frac{4\Delta a}{a} + \frac{3\Delta b}{b} + \frac{2\Delta c}{c}\)",
    r"% error = 4 × 3 % + 3 × 4 % + 2 × 5 %",
    r"= (12 + 12 + 10) %",
    r"= 34 %"))

q(16, "Mechanical Properties of Fluids",
  p("A small liquid drop of radius R is divided into 27 identical liquid drops. If the surface tension is T , then the work done in the process will be :"),
  opts(r"\(\frac{1}{8}\pi R^2T\)", r"\(8\pi R^2T\)", r"\(4\pi R^2T\)", r"\(3\pi R^2T\)"),
  ["B"],
  p(r"\(27 \times \frac{4}{3}\pi r^3 = \frac{4}{3}\pi R^3\)",
    r"\(\Rightarrow R = 3r\)",
    r"\(\therefore W = \Delta U = 27 \times T \times 4\pi\left(\frac{R}{3}\right)^2 - T \times 4\pi R^2 = T4\pi R^2 \times 2\)",
    r"\(W = 8\pi R^2T\)"))

at(6)

q(17, "Mechanical Properties of Solids",
  p(r"A wire of length L and radius r is clamped at one end. If its other end is pulled by a force F, its length increases by \(\ell\). If the radius of the wire and the applied force both are reduced to half of their original values keeping original length constant, the increase in length will become:"),
  opts("3 times", r"\(\frac{3}{2}\) times", "2 times", "4 times"),
  ["C"],
  p(r"\(\Delta\ell = \frac{F\ell}{YA}\)",
    r"\(\frac{\Delta\ell_1}{\Delta\ell_2} = \frac{F_1}{A_1}\frac{A_2}{F_2}\)",
    r"\(= \frac{2}{4} = \frac{1}{2}\)"))

q(18, "Moving Charges and Magnetism",
  p(r"Two particles X and Y having equal charges are being accelerated through the same potential difference. Thereafter they enter normally in a region of uniform magnetic field and describes circular paths of radii \(R_1\) and \(R_2\) respectively. The mass ratio of X and Y is :"),
  opts(r"\(\left(\frac{R_1}{R_2}\right)^2\)", r"\(\left(\frac{R_2}{R_1}\right)\)", r"\(\left(\frac{R_1}{R_2}\right)\)", r"\(\left(\frac{R_2}{R_1}\right)^2\)"),
  ["A"],
  p(r"\(qV = K\)",
    r"and, \(r = \frac{\sqrt{2mK}}{qB}\)",
    r"\(\Rightarrow \frac{r_1}{r_2} = \frac{\sqrt{m_1}}{\sqrt{m_2}} = \frac{R_1}{R_2}\)",
    r"\(\Rightarrow \left(\frac{R_1}{R_2}\right)^2 = \frac{m_1}{m_2}\)"))

q(19, "Wave Optics",
  p(r"In Young’s double slit experiment, light from two identical sources are superimposing on a screen. The path difference between the two lights reaching at a point on the screen is \(\frac{7\lambda}{4}\). The ratio of intensity of fringe at this point with respect to the maximum intensity of the fringe is :"),
  opts(r"\(\frac{1}{3}\)", r"\(\frac{1}{4}\)", r"\(\frac{3}{4}\)", r"\(\frac{1}{2}\)"),
  ["D"],
  p(r"\(I = I_0\cos^2\left(\frac{\Delta\phi}{2}\right)\)",
    r"\(\Delta\phi = \frac{2\pi}{\lambda} \times \frac{7\lambda}{4} = \frac{7}{2}\pi \equiv \frac{3}{2}\pi\)",
    r"\(\Rightarrow \frac{I}{I_0} = \cos^2\frac{3}{4}\pi = \frac{1}{2}\)"))

at(7)

q(20, "Atoms",
  p("Given below are two statements :",
    "<strong>Statement I:</strong> Most of the mass of the atom and all its positive charge are concentrated in a tiny nucleus and the electrons revolve around it, is Rutherford’s model.",
    "<strong>Statement II:</strong> An atom is a spherical cloud of positive charges with electrons embedded in it, is a special case of Rutherford’s model.",
    "In the light of the above statements, choose the most appropriate from the options given below"),
  opts("Both statement I and statement II are false",
       "Both statement I and statement II are true",
       "Statement I is true but statement II is false",
       "Statement I is false but statement II is true"),
  ["C"],
  p("Rutherford model gave the planetary model of atom.",
    "Statement I is correct and statement II is incorrect."))

q(21, "Moving Charges and Magnetism",
  p(r"A charge of 4.0 μC is moving with a velocity of \(4.0 \times 10^6\) ms<sup>–1</sup> along the positive y-axis under a magnetic field \(\vec{B}\) of strength \((2\hat{k})\) T. The force acting on the charge is \(x\hat{i}\) N. The value of x is _______."),
  [],
  {"value": 32, "tolerance": 0},
  p(r"\(F = \left|q(\vec{v} \times \vec{B})\right|\)",
    r"\(= 4 \times 10^{-6} \times 4 \times 10^6 \times 2\)",
    "= 32"))

q(22, "Electrostatic Potential and Capacitance",
  p("In the given figure, the charge stored in 6 μF capacitor, when point A and B are joined by a connecting wire is ________ μC.",
    img(22, 7, (210, 1070, 482, 1372), "9 V terminal feeding two branches to ground: left branch 6 Ω to point A then 3 μF; right branch 6 μF to point B then 3 Ω")),
  [],
  {"value": 36, "tolerance": 0},
  p(img(22, 8, (230, 130, 600, 437), "with A and B joined, 1 A flows through 6 Ω and 3 Ω, the junction is at 3 V and the 6 μF capacitor has |ΔV| = 6 V"),
    r"\(q = 6 \times 6\) μC = 36 μC"))

at(8)

q(23, "Atoms",
  p(r"Hydrogen atom is bombarded with electrons accelerated through a potential difference of V, which causes excitation of hydrogen atoms. If the experiment is being performed at T = 0 K, the minimum potential difference needed to observe any Balmer series lines in the emission spectra will be \(\frac{\alpha}{10}\) V, where \(\alpha\) = ________"),
  [],
  {"value": 121, "tolerance": 0},
  p(img(23, 8, (180, 660, 480, 765), "energy levels K (1), L (2), M (3) with a Balmer transition from 3 to 2"),
    r"\(|\Delta E| = 13.6\left\lbrace 1 - \frac{1}{9} \right\rbrace\)",
    r"\(= 12.08 = \frac{\alpha}{10}\)",
    r"\(\alpha = 121\)"))

q(24, "Electromagnetic Induction",
  p(r"A horizontal straight wire 5 m long extending from east to west falling freely at right angle to horizontal component of earths magnetic field \(0.60 \times 10^{-4}\) Wbm<sup>–2</sup>. The instantaneous value of emf induced in the wire when its velocity is 10 ms<sup>–1</sup> is ________ \(\times 10^{-3}\) V."),
  [],
  {"value": 3, "tolerance": 0},
  p(r"\(e = B\ell v\)",
    r"\(= 0.6 \times 10^{-4} \times 5 \times 10\)",
    r"\(E = 3 \times 10^{-3}\) V"))

q(25, "Mechanical Properties of Solids",
  p(r"Two metallic wires P and Q have same volume and are made up of same material. If their area of cross sections are in the ratio 4 : 1 and force \(F_1\) is applied to P, an extension of \(\Delta\ell\) is produced. The force which is required to produce same extension in Q is \(F_2\).",
    r"The value of \(\frac{F_1}{F_2}\) is __________."),
  [],
  {"value": 16, "tolerance": 0},
  p(r"\(\Delta\ell = \frac{F\ell}{YA} = \frac{FV}{YA^2}\)",
    r"\(\frac{\Delta\ell_1}{\Delta\ell_2} = \frac{F_1}{A_1^2}\frac{A_2^2}{F_2}\)",
    r"\(\frac{F_1}{16F_2} = \frac{\Delta\ell}{\Delta\ell}\)",
    r"\(\frac{F_1}{F_2} = 16\)"))

at(9)

q(26, "Oscillations",
  p(r"A simple harmonic oscillator has an amplitude A and time period \(6\pi\) second. Assuming the oscillation starts from its mean position, the time required by it to travel from x = A to \(x = \frac{\sqrt{3}}{2}A\) will be \(\frac{\pi}{x}\) s, where x = _________."),
  [],
  {"value": 2, "tolerance": 0},
  p(r"\(x = A\); \(x = \frac{\sqrt{3}}{2}A\)",
    r"\(\Rightarrow \theta = 30^\circ\)",
    r"\(t = \frac{T}{12} = \frac{6\pi}{12} = \frac{\pi}{2} = \frac{\pi}{x} \Rightarrow x = 2\)"))

q(27, "Motion in a Plane",
  p(r"A particle is moving in a circle of radius 50 cm in such a way that at any instant the normal and tangential components of it’s acceleration are equal. If its speed at t = 0 is 4 m/s, the time taken to complete the first revolution will be \(\frac{1}{\alpha}\left[1 - e^{-2\pi}\right]\) s, where \(\alpha\) = ________."),
  [],
  {"value": 8, "tolerance": 0},
  p(r"\(\frac{v^2}{r} = \left|\frac{dv}{dt}\right| \Rightarrow \frac{dt}{r} = \left|\frac{dv}{v^2}\right| \Rightarrow \frac{t}{r} = \left|\frac{1}{v_0} - \frac{1}{v}\right|\)",
    r"\(\frac{v^2}{r} = \left|\frac{v\,dv}{dx}\right| \Rightarrow \left|\frac{dv}{v}\right| = \frac{dx}{r} \Rightarrow \left|\ln\frac{v}{v_0}\right| = \frac{s}{r} = \frac{2\pi r}{r}\)",
    r"\(\Rightarrow \frac{v}{v_0} = e^{\pm 2\pi}\)",
    r"\(v = v_0e^{\pm 2\pi}\)",
    r"\(\frac{t}{r} = \left|\frac{1}{v_0} - \frac{1}{v_0e^{\pm 2\pi}}\right|\)",
    r"\(\Rightarrow t = \frac{1}{8}\left[1 - e^{-2\pi}\right] = \frac{1}{\alpha}\left[1 - e^{-2\pi}\right] \Rightarrow \alpha = 8\)"))

q(28, "Current Electricity",
  p(r"In the given circuit, the current flowing through the resistance 20 Ω is 0.3 A, while the ammeter reads 0.9 A. The value of \(R_1\) is ______________Ω.",
    img(28, 9, (190, 1177, 492, 1402), "R1, 20 Ω and 15 Ω connected in parallel, with an ammeter A in the main line")),
  [],
  {"value": 30, "tolerance": 0},
  p(r"\(V_{R_1} = V_{20} = V_{15} = 0.3 \times 20 = 6\) V",
    img(28, 10, (195, 168, 437, 398), "parallel resistors with 0.3 A through the 20 Ω resistor and 0.4 A through the 15 Ω resistor"),
    r"\(\Rightarrow i_1 = 0.2\) A",
    r"\(R_1 = \frac{6}{0.2} = 30\ \Omega\)"))

at(10)

q(29, "System of Particles and Rotational Motion",
  p(r"A body of mass 5 kg moving with a uniform speed \(3\sqrt{2}\) ms<sup>–1</sup> in X-Y plane along the line y = x + 4. The angular momentum of the particle about the origin will be ____________kg m<sup>2</sup>s<sup>–1</sup>."),
  [],
  {"value": 60, "tolerance": 0},
  p(img(29, 10, (190, 628, 447, 850), "line y = x + 4 making 45° with the x-axis, crossing the y-axis at 4, velocity u = 3√2 along it"),
    r"\(L = mvr_\perp\)",
    r"\(= 5 \times 3\sqrt{2} \times \frac{4}{\sqrt{2}} = 60\) SI unit"))

q(30, "Wave Optics",
  p(r"In a single slit diffraction pattern, a light of wavelength 6000 Å is used. The distance between the first and third minima in the diffraction pattern is found to be 3 mm when the screen in placed 50 cm away from slits. The width of the slit is _____________ \(\times 10^{-4}\) m."),
  [],
  {"value": 2, "tolerance": 0},
  p(r"\(d\sin\theta = n\lambda\) for minima",
    img(30, 10, (200, 1093, 397, 1357), "single slit intensity pattern with minima 1, 2, 3 marked and angle θ to the first minimum"),
    r"\(\theta_1 = \frac{\lambda}{d}\)",
    r"\(\theta_3 = \frac{3\lambda}{d}\)",
    r"\(\Delta\theta = \frac{2\lambda}{d}\)",
    r"\(D\Delta\theta = \frac{2\lambda}{d}D = 3\text{ mm} = \frac{2 \times 6000 \times 10^{-10}}{d} \times \frac{1}{2}\)",
    r"\(\Rightarrow d = \frac{6 \times 10^{-7}}{3 \times 10^{-3}} = 2 \times 10^{-4}\) m"))

paper.save()
