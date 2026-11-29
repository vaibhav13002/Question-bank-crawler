"""27 Jun 2022 Shift 1, Physics (Q1-Q30 as printed), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2022-06-27-s1-phy")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(1, "Motion in a Plane",
  p(r"A projectile is launched at an angle '\(\alpha\)' with the horizontal with a velocity 20 ms<sup>&minus;1</sup>. After 10 s, its inclination with horizontal is '\(\beta\)'. The value of \(\tan\beta\) will be : (g = 10 ms<sup>&minus;2</sup>)."),
  opts(r"\(\tan\alpha + 5\sec\alpha\)", r"\(\tan\alpha - 5\sec\alpha\)", r"\(2\tan\alpha - 5\sec\alpha\)", r"\(2\tan\alpha + 5\sec\alpha\)"),
  ["B"],
  p(r"\(\tan\beta = v_y/v_x = \frac{20\sin\alpha - 100}{20\cos\alpha} = \tan\alpha - 5\sec\alpha\)"))

q(2, "Motion in a Plane",
  p(r"A girl standing on road holds her umbrella at 45&deg; with the vertical to keep the rain away. If she starts running without umbrella with a speed of \(15\sqrt{2}\) km h<sup>&minus;1</sup>, the rain drops hit her head vertically. The speed of rain drops with respect to the moving girl is :"),
  opts(r"30 km h<sup>&minus;1</sup>", r"\(\frac{25}{\sqrt{2}}\) km h<sup>&minus;1</sup>", r"\(\frac{30}{\sqrt{2}}\) km h<sup>&minus;1</sup>", r"25 km h<sup>&minus;1</sup>"),
  ["C"],
  p(img(2, 2, (185, 950, 530, 1225), "velocity diagrams: rain velocity relative to the ground V_rg inclined at 45 degrees to the vertical; the girl running with V_mg = 15 root 2 km/h to the right with the rain V_rm vertical; and the velocity triangle with V_rm vertical, V_rg at 45 degrees and V_mg horizontal"),
    r"\(V_{rm} = V_{rg}\cos 45^\circ\)",
    r"\(V_{mg} = V_{rg}\sin 45^\circ = 15\sqrt{2}\)",
    r"\(V_{rg} = 30\) km/hr",
    r"\(\therefore V_{rm} = \frac{30}{\sqrt{2}}\) km/hr"))

at(3)

q(3, "Units and Measurement",
  p(r"A silver wire has a mass \((0.6 \pm 0.006)\) g, radius \((0.5 \pm 0.005)\) mm and length \((4 \pm 0.04)\) cm. The maximum percentage error in the measurement of its density will be :"),
  opts("4 %", "3 %", "6 %", "7 %"),
  ["A"],
  p(r"\(M = \pi r^2 \ell \rho\)",
    r"\(\rho = \frac{m}{\pi r^2 \ell}\)",
    r"\(\frac{\Delta\rho}{\rho}\times 100 = \left|\frac{\Delta m}{m}\right|\times 100 + 2\left|\frac{\Delta r}{r}\right|\times 100 + \left|\frac{\Delta \ell}{\ell}\right|\times 100\)",
    r"\(= \frac{0.006}{0.6}\times 100 + 2\times\frac{0.005}{0.5}\times 100 + \frac{0.04}{4}\times 100\)",
    r"\(= 1 + 2 + 1 = 4\%\)"))

q(4, "Laws of Motion",
  p(r"A system of two blocks of masses m = 2 kg and M = 8 kg is placed on a smooth table as shown in figure. The coefficient of static friction between two blocks is 0.5. The maximum horizontal force F that can be applied to the block of mass M so that the blocks move together will be :",
    img(4, 3, (180, 855, 450, 1015), "a small block of mass m resting on a larger block of mass M, which stands on a smooth table; a horizontal force F acts to the right on the larger block")),
  opts("9.8 N", "39.2 N", "49 N", "78.4 N"),
  ["C"],
  p(r"Maximum acceleration of upper block \(= \mu g = 0.5 \times 9.8 = 4.9\)",
    r"\(F_{max.} = (2 + 8) \times 4.9 = 49\) N"))

at(4)

q(5, "System of Particles and Rotational Motion",
  p(r"Two blocks of masses 10 kg and 30 kg are placed on the same straight line with coordinates (0, 0) cm and \((x, 0)\) cm respectively. The block of 10 kg is moved on the same line through a distance of 6 cm towards the other block. The distance through which the block of 30 kg must be moved to keep the position of centre of mass of the system unchanged is :"),
  opts("4 cm towards the 10 kg block", "2 cm away from the 10 kg block", "2 cm towards the 10 kg block", "4 cm away from the 10 kg block"),
  ["C"],
  p(r"\(\frac{m_1\Delta x + m_2\Delta x_2}{m_1 + m_2} = \Delta x_{cm}\)",
    r"\(10\,(6) + 30\,(\Delta x_2) = 0\)",
    r"\(|\Delta x_2| = 2\) cm"))

q(6, "Moving Charges and Magnetism",
  p(r"A 72 \(\Omega\) galvanometer is shunted by a resistance of 8 \(\Omega\). The percentage of the total current which passes through the galvanometer is :"),
  opts("0.1%", "10%", "25%", "0.25%"),
  ["B"],
  p(img(6, 4, (195, 945, 480, 1060), "a galvanometer G in the main line carrying current i, with an 8 ohm shunt resistor in parallel; the galvanometer carries i1 and the shunt carries i2"),
    r"\(i_1 = \left(\frac{8}{8 + 72}\right) i = \frac{i}{10} \rightarrow \frac{i_1}{i}\times 100 = 10\%\)"))

q(7, "Gravitation",
  p("Given below are two statements :",
    "<b>Statement I :</b> The law of gravitation holds good for any pair of bodies in the universe.",
    "<b>Statement II :</b> The weight of any person becomes zero when the person is at the centre of the earth.",
    "In the light of the above statements, choose the <b>correct</b> answer from the options given below."),
  opts("Both <b>Statement I</b> and <b>Statement II</b> are true", "Both <b>Statement I</b> and <b>Statement II</b> are false",
       "<b>Statement I</b> is true but <b>Statement II</b> is false", "<b>Statement I</b> is false but <b>Statement II</b> is true"),
  ["A"],
  p("At centre g is zero."))

at(5)

q(8, "Work, Energy and Power",
  p("What percentage of kinetic energy of a moving particle is transferred to a stationary particle when it strikes the stationary particle of 5 times its mass ?",
    "(Assume the collision to be head-on elastic collision)"),
  opts("50.0%", "66.6%", "55.6%", "33.3%"),
  ["C"],
  p(img(8, 5, (180, 765, 580, 815), "before the collision a particle of mass m moves with speed u towards a stationary particle of mass 5m; after the collision they move with speeds v1 and v2 in the same direction"),
    r"\(mu + 0 = mv_1 + 5mv_2\)",
    r"\(v_1 + 5v_2 = u\) &hellip;&hellip;(1)",
    r"\(v_2 - v_1 = 1(u - 0)\) &hellip;&hellip;(2)",
    "add (1) &amp; (2)",
    r"\(6v_2 = 2u\)",
    r"\(v_2 = u/3\)",
    r"\(\frac{\frac{1}{2}(5m)v_2^2}{\frac{1}{2}mv^2}\times 100 = \frac{500}{9} = 55.6\)"))

at(6)

q(9, "Mechanical Properties of Fluids",
  p(r"The velocity of a small ball of mass 'm' and density \(d_1\), when dropped in a container filled with glycerine, becomes constant after some time. If the density of glycerine is \(d_2\), then the viscous force acting on the ball, will be :"),
  opts(r"\(mg\left(1 - \frac{d_1}{d_2}\right)\)", r"\(mg\left(1 - \frac{d_2}{d_1}\right)\)", r"\(mg\left(\frac{d_1}{d_2} - 1\right)\)", r"\(mg\left(\frac{d_2}{d_1} - 1\right)\)"),
  ["B"],
  p("At the time of terminal velocity ball is in equilibrium",
    r"i.e. \(F_g = F_b + F_v\)",
    r"\(\Rightarrow F_v = F_g - F_b\)",
    r"\(\Rightarrow F_v = Mg - d_2\frac{M}{d_1}g\)",
    r"\(\Rightarrow Mg\left(1 - \frac{d_2}{d_1}\right)\)"))

q(10, "Magnetism and Matter",
  p(r"The susceptibility of a paramagnetic material is 99. The permeability of the material in Wb/A-m, is :",
    r"[Permeability of free space \(\mu_0 = 4\pi \times 10^{-7}\) Wb/A-m]"),
  opts(r"\(4\pi \times 10^{-7}\)", r"\(4\pi \times 10^{-4}\)", r"\(4\pi \times 10^{-5}\)", r"\(4\pi \times 10^{-6}\)"),
  ["C"],
  p(r"\(\mu_r = 1 + \chi\)",
    r"\(= 1 + 99 = 100\)",
    r"\(\mu = \mu_r\mu_0 = 100 \times 4\pi \times 10^{-7}\)",
    r"\(\mu = 4\pi \times 10^{-5}\)"))

at(7)

q(11, "Alternating Current",
  p("The current flowing through an ac circuit is given by",
    r"\(I = 5\sin(120\pi t)\) A",
    "How long will the current take to reach the peak value starting from zero ?"),
  opts(r"\(\frac{1}{60}\) s", "60 s", r"\(\frac{1}{120}\) s", r"\(\frac{1}{240}\) s"),
  ["D"],
  p(r"\(T = \frac{2\pi}{\omega} = \frac{2\pi}{120\pi} = \frac{1}{60}\)",
    r"\(\frac{T}{4} = \frac{1}{240}\) sec"))

q(12, "Electromagnetic Waves",
  p("Match <b>List - I</b> with <b>List - II</b> :",
    "<b>List - I</b>: (a) Ultraviolet rays, (b) Microwaves, (c) Infrared waves, (d) X-rays",
    "<b>List - II</b>: (i) Study crystal structure, (ii) Greenhouse effect, (iii) Sterilizing surgical instrument, (iv) Radar system",
    "Choose the <b>correct</b> answer from the options given below :"),
  opts("(a)-(iii), (b)-(iv), (c)-(ii), (d)-(i)", "(a)-(iii), (b)-(i), (c)-(ii), (d)-(iv)",
       "(a)-(iv), (b)-(iii), (c)-(ii), (d)-(i)", "(a)-(iii), (b)-(iv), (c)-(i), (d)-(ii)"),
  ["A"],
  p("Theory based."))

at(8)

q(13, "Dual Nature of Radiation and Matter",
  p(r"An \(\alpha\) particle and a carbon 12 atom has same kinetic energy K. The ratio of their de-Broglie wavelengths \((\lambda_\alpha : \lambda_{C12})\) is :"),
  opts(r"\(1 : \sqrt{3}\)", r"\(\sqrt{3} : 1\)", r"\(3 : 1\)", r"\(2 : \sqrt{3}\)"),
  ["B"],
  p(r"\(\lambda = \frac{h}{\sqrt{2mK}}\)",
    r"\(\frac{\lambda_1}{\lambda_2} = \sqrt{\frac{m_2}{m_1}}\)",
    r"\(\frac{\lambda_1}{\lambda_2} = \sqrt{\frac{12}{4}}\)",
    r"\(\lambda_1 : \lambda_2 = \sqrt{3} : 1\)"))

q(14, "Electric Charges and Fields",
  p("A force of 10 N acts on a charged particle placed between two plates of a charged capacitor. If one plate of capacitor is removed, then the force acting on that particle will be."),
  opts("5 N", "10 N", "20 N", "Zero"),
  ["A"],
  p(r"Initially force is \(F = qE = q\left(\frac{q}{A\epsilon_0}\right) = \frac{q^2}{A\epsilon_0}\)",
    "after removing one plate force is",
    r"\(F' = qE' = q\left(\frac{q}{2A\epsilon_0}\right) = \left(\frac{q^2}{2A\epsilon_0}\right)\)",
    r"\(\Rightarrow F' = \frac{F}{2}\)",
    r"\(\Rightarrow F' = \frac{10}{2} = 5\) N"))

at(9)

q(15, "Oscillations",
  p("The displacement of simple harmonic oscillator after 3 seconds starting from its mean position is equal to half of its amplitude. The time period of harmonic motion is :"),
  opts("6 s", "8 s", "12 s", "36 s"),
  ["D"],
  p(r"\(X = A\sin\omega t\)",
    r"\(\frac{A}{2} = A\sin\omega t\)",
    r"\(\omega t = \frac{\pi}{6}\)",
    r"\(t = \frac{T}{12} = 3\) sec",
    r"\(T = 36\) sec."))

q(16, "Waves",
  p("An observer moves towards a stationary source of sound with a velocity equal to one-fifth of the velocity of sound. The percentage change in the frequency will be :"),
  opts("20%", "10%", "5%", "0%"),
  ["A"],
  p(img(16, 9, (180, 895, 570, 1015), "a stationary source and an observer moving towards it with speed C/5, where C is the speed of sound"),
    r"\(f' = \frac{V + V_0}{V} f\)",
    r"\(f' = \frac{C + C/5}{C} f\)",
    r"\(f' = \frac{6C}{5C} f\)",
    r"\(f' = \frac{6}{5} f\)",
    r"\(\frac{f'}{f} = \frac{6}{5}\)",
    r"\(\frac{f' - f}{f} = \frac{6 - 5}{5}\ ;\ \frac{\Delta f}{f} = \frac{1}{5}\)",
    r"\(\frac{\Delta f}{f}\times 100 = \frac{1}{5}\times 100 = 20\%\)"))

at(10)

q(17, "Ray Optics and Optical Instruments",
  p(r"Consider a light ray travelling in air is incident into a medium of refractive index \(\sqrt{2n}\). The incident angle is twice that of refracting angle. Then, the angle of incidence will be :"),
  opts(r"\(\sin^{-1}(\sqrt{n})\)", r"\(\cos^{-1}\left(\sqrt{\frac{n}{2}}\right)\)", r"\(\sin^{-1}(\sqrt{2n})\)", r"\(2\cos^{-1}\left(\sqrt{\frac{n}{2}}\right)\)"),
  ["D"],
  p(r"\(1\sin 2r = \sqrt{2n}\sin r\)",
    r"\(2\sin r\cos r = \sqrt{2n}\sin r\)",
    r"\(\cos r = \sqrt{\frac{n}{2}}\)",
    r"\(r = \cos^{-1}\sqrt{\frac{n}{2}}\ ;\ i = 2r = 2\cos^{-1}\sqrt{\frac{n}{2}}\)"))

q(18, "Atoms",
  p("A hydrogen atom in its ground state absorbs 10.2 eV of energy. The angular momentum of electron of the hydrogen atom will increase by the value of :",
    r"(Given, Planck's constant = \(6.6 \times 10^{-34}\) Js)."),
  opts(r"\(2.10 \times 10^{-34}\) Js", r"\(1.05 \times 10^{-34}\) Js", r"\(3.15 \times 10^{-34}\) Js", r"\(4.2 \times 10^{-34}\) Js"),
  ["B"],
  p(r"\(\Delta E = 13.6 \times \left(\frac{1}{n_1^2} - \frac{1}{n_2^2}\right)\)",
    r"\(10.2 = 13.6 \times \left[\frac{1}{n_1^2} - \frac{1}{n_2^2}\right]\)",
    r"\(n_1 = 1\) &amp; \(n_2 = 2\)",
    r"change in angular momentum \(\Delta L = \frac{n_2 h}{2\pi} - \frac{n_1 h}{2\pi} = \frac{h}{2\pi}\)",
    r"\(= 1.05 \times 10^{-34}\) J-s"))

at(11)

q(19, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p("Identify the correct Logic Gate for the following output (Y) of two inputs A and B.",
    img(19, 11, (180, 150, 600, 427), "timing diagram of two input waveforms A and B (square pulses) and the output waveform Y, which is high except for one interval where both A and B are high")),
  opts(img(19, 11, (200, 445, 460, 515), "an OR gate with inputs A and B followed by a NOT gate, output Y"),
       img(19, 11, (200, 530, 470, 600), "an AND gate with inputs A and B followed by a NOT gate, output Y"),
       img(19, 11, (200, 615, 460, 685), "an OR gate with inverted input A (bubble on the A input) and input B, followed by a NOT gate, output Y"),
       img(19, 11, (200, 700, 460, 770), "a NAND gate with input A and input B passing through a NOT gate first, output Y")),
  ["B"],
  p("Truth table",
    "<table><tr><th>A</th><th>B</th><th>Y</th></tr><tr><td>1</td><td>1</td><td>0</td></tr><tr><td>0</td><td>0</td><td>1</td></tr><tr><td>0</td><td>1</td><td>1</td></tr><tr><td>1</td><td>0</td><td>1</td></tr><tr><td>1</td><td>1</td><td>0</td></tr><tr><td>0</td><td>0</td><td>1</td></tr></table>",
    "This truth table is possible in option (B)."))

at(12)

q(20, "Kinetic Theory",
  p(r"A mixture of hydrogen and oxygen has volume 2000 cm<sup>3</sup>, temperature 300 K, pressure 100 kPa and mass 0.76 g. The ratio of number of moles of hydrogen to number of moles of oxygen in the mixture will be :",
    r"[Take gas constant R = 8.3 JK<sup>&minus;1</sup>mol<sup>&minus;1</sup>]"),
  opts(r"\(\frac{1}{3}\)", r"\(\frac{3}{1}\)", r"\(\frac{1}{16}\)", r"\(\frac{16}{1}\)"),
  ["B"],
  p(r"\(V = 2000\ \mathrm{cm^3}\)",
    r"\(P = 100\) kPa",
    r"\(T = 300\) K",
    r"Mass of gas mixture \(= 0.76\) g \((\mathrm{O_2} + \mathrm{H_2})\)",
    r"\(n = \frac{PV}{RT} = \frac{2\times 10^{-3}\times 100\times 10^3\times 3}{25\times 300}\)",
    r"\(n = \frac{2}{25}\)",
    r"\(n_2 = \frac{0.08(30 - 32 + 0.76)}{30}\)",
    r"\(\frac{n_1}{n_2} = \frac{0.08(32 - 0.76)}{0.08(30 - 32 + 0.76)} = \frac{32 - 0.76}{(-2 + 0.76)}\)",
    r"\(n_1(32) + n_2(2) = 0.76\)",
    r"\(n_2 + 16n_1 = 0.38\)",
    r"\(n_2 + n_1 = 0.08\)",
    r"\(15n_1 = 0.30\)",
    r"\(n_1 = \frac{0.30}{15} = 0.02\)",
    r"\(n_2 = 0.06\)",
    r"\(n_2/n_1 = 3\)"),
  note="The printed working has two stray lines (the n_2 expression and the n_1/n_2 ratio) that are not used; the working that follows (n_1 for oxygen, n_2 for hydrogen) gives the printed answer 3.")

at(13)

q(21, "Thermodynamics",
  p(r"In a carnot engine, the temperature of reservoir is 527&deg;C and that of sink is 200 K. If the workdone by the engine when it transfers heat from reservior to sink is 12000 kJ, the quantity of heat absorbed by the engine from reservoir is __________ \(\times 10^6\) J."),
  [], {"value": 16, "tolerance": 0},
  p(r"\(\frac{W}{Q_1} = 1 - \frac{T_2}{T_1}\)",
    r"\(\frac{12000}{Q_1} = 1 - \frac{200}{800}\)",
    r"\(Q_1 = 12000 \times 4/3 = 16000\) kJ"))

q(22, "Alternating Current",
  p(r"A 220 V, 50 Hz AC source is connected to a 25 V, 5 W lamp and an additional resistance R in series (as shown in figure) to run the lamp at its peak brightness, then the value of R (in ohm) will be __________.",
    img(22, 13, (180, 525, 530, 775), "a series circuit of a 25 V, 5 W lamp, a resistance R and a 220 V, 50 Hz AC source")),
  [], {"value": 975, "tolerance": 0},
  p(r"\(i_{rms} = \frac{5}{25} = \frac{220}{R_B + R}\)",
    r"\(R_B + R = 1100\)",
    r"\(R_B = \frac{25\times 25}{5} = 125\)",
    r"\(R = 1100 - 125 = 975\)"))

q(23, "Wave Optics",
  p(r"In Young's double slit experiment the two slits are 0.6 mm distance apart. Interference pattern is observed on a screen at a distance 80 cm from the slits. The first dark fringe is observed on the screen directly opposite to one of the slits. The wavelength of light will be __________ nm."),
  [], {"value": 450, "tolerance": 0},
  p("According to question",
    r"\(\frac{\beta}{2} = 0.3\) mm \(\Rightarrow \beta = 0.6\) mm",
    r"\(\Rightarrow \frac{\lambda D}{d} = 0.6 \Rightarrow \lambda = \frac{0.6d}{D} \Rightarrow \lambda = \frac{0.6\times 0.6}{800}\)",
    r"\(\Rightarrow \lambda = 4.5\times 10^{-4}\) mm = 450 nm"))

at(14)

q(24, "Atoms",
  p(r"A beam of monochromatic light is used to excite the electron in \(\mathrm{Li^{++}}\) from the first orbit to the third orbit. The wavelength of monochromatic light is found to be \(x \times 10^{-10}\) m. The value of \(x\) is __________.",
    "[Given hc = 1242 eV nm]"),
  [], {"value": 114, "tolerance": 0},
  p(r"\(\frac{hc}{\lambda} = 13.6z^2\left[\frac{1}{n_1^2} - \frac{1}{n_2^2}\right]\)",
    r"\(\frac{1242\times 10^{-9}}{\lambda} = 13.6\times 9\times\left[\frac{1}{1^2} - \frac{1}{3^2}\right]\)",
    r"\(\lambda = 114\times 10^{-10}\) m"))

q(25, "Current Electricity",
  p(r"A cell, shunted by a 8 \(\Omega\) resistance, is balanced across a potentiometer wire of length 3 m. The balancing length is 2 m when the cell is shunted by 4 \(\Omega\) resistance. The value of internal resistance of the cell will be __________ \(\Omega\)."),
  [], {"value": 8, "tolerance": 0},
  p(r"\(iR = x\ell\)",
    r"\(\Rightarrow \frac{\varepsilon}{R_1 + r}R_1 = x\ell_1\)",
    r"\(\Rightarrow \frac{\varepsilon}{1 + \frac{r}{R_1}} = x\ell_1\ \&\ \frac{\varepsilon}{1 + \frac{r}{R_2}} = x\ell_2\)",
    "Dividing the Equation,",
    r"\(\frac{1 + \frac{r}{R_1}}{1 + \frac{r}{R_2}} = \frac{\ell_2}{\ell_1} = \frac{2}{3} \Rightarrow 3 + \frac{3r}{8} = 2 + \frac{2r}{4} \Rightarrow \frac{r}{2} - \frac{3r}{8} = 1\)",
    r"\(\Rightarrow r = 8\ \Omega\)"))

q(26, "Current Electricity",
  p(r"The current density in a cylindrical wire of radius 4 mm is \(4\times 10^6\ \mathrm{Am^{-2}}\). The current through the outer portion of the wire between radial distances \(\frac{R}{2}\) and R is __________ \(\pi\) A."),
  [], {"value": 48, "tolerance": 0},
  p(r"\(i = J\times\pi\left(R^2 - \frac{R^2}{4}\right)\)",
    r"\(= 4\times 10^6\times\pi\times 16\times 10^{-6}\times \frac{3}{4}\)",
    r"\(= 48\pi\) Amp"))

q(27, "Electrostatic Potential and Capacitance",
  p("A capacitor of capacitance 50 pF is charged by 100 V source. It is then connected to another uncharged identical capacitor. Electrostatic energy loss in the process is __________ nJ."),
  [], {"value": 125, "tolerance": 0},
  p(r"Energy loss \(H = \frac{1}{2}\frac{C_1C_2}{C_1 + C_2}(V_1 - V_2)^2\)",
    r"\(\Rightarrow H = \frac{1}{2}\frac{C^2}{2C}(V - 0)^2\)",
    r"\(\Rightarrow H = \frac{1}{4}CV^2\)",
    r"\(\Rightarrow H = \frac{1}{4}\times 50\times 10^{-12}\times 100\times 100\)",
    r"\(\Rightarrow H = 1.25\times 10^{-7}\) J \(= 125\times 10^{-9}\) J"))

at(15)

q(28, "Electromagnetic Waves",
  p(r"The height of a transmitting antenna at the top of a tower is 25 m and that of receiving antenna is, 49 m. The maximum distance between them, for satisfactory communication in LOS (Line-Of-Sight) is \(K\sqrt{5}\times 10^2\) m. The value of K is __________.",
    r"(Assume radius of Earth is \(64\times 10^{5}\) m) [Calculate upto nearest integer value]"),
  [], {"value": 192, "tolerance": 0},
  p(r"\(d = \sqrt{2Rh_1} + \sqrt{2Rh_2}\)",
    r"\(= \sqrt{2R}\,(5 + 7)\)",
    r"\(= \sqrt{6400\times 2\times 10^3}\,(12)\)",
    r"\(= 12\sqrt{64\times 10^4\times 20}\)",
    r"\(= 12\times 800\times 2\sqrt{5} = 24\times 800\sqrt{5} = 19200\sqrt{5}\)",
    r"\(= 192\sqrt{5}\times 10^2\)",
    r"\(K = 192\)"))

q(29, "Mechanical Properties of Fluids",
  p(r"The area of cross-section of a large tank is 0.5 m<sup>2</sup>. It has a narrow opening near the bottom having area of cross-section 1 cm<sup>2</sup>. A load of 25 kg is applied on the water at the top in the tank. Neglecting the speed of water in the tank, the velocity of the water, coming out of the opening at the time when the height of water level in the tank is 40 cm above the bottom, will be __________ cms<sup>&minus;1</sup>. [Take g = 10 ms<sup>&minus;2</sup>]"),
  [], {"value": 300, "tolerance": 0},
  p("Apply Bernoulli equation at top and bottom",
    img(29, 16, (430, 138, 830, 353), "a tank with a 25 kg load on a piston of area 0.5 square metres at the top, water 40 cm deep, and a small opening of area 10 to the minus 4 square metres at the bottom; point (2) at the top and point (1) at the opening"),
    "Points (1) and (2)",
    r"\(P_0 + \frac{mg}{A} + 0 + \rho.g.h = P_0 + \frac{1}{2}\rho u^2 + 0\)",
    r"\(\frac{250}{0.5} + 10^3\times 10\times 0.4 = \frac{1}{2}\times 10^3\times u^2\)",
    r"\(v = 3\) m/s \(= 300\) cm/s"))

at(16)

q(30, "System of Particles and Rotational Motion",
  p(r"A pendulum of length 2 m consists of a wooden bob of mass 50 g. A bullet of mass 75 g is fired towards the stationary bob with a speed \(v\). The bullet emerges out of the bob with a speed \(\frac{v}{3}\) and the bob just completes the vertical circle. The value of \(v\) is __________ ms<sup>&minus;1</sup>. (if g = 10 m/s<sup>2</sup>)."),
  [], {"value": 10, "tolerance": 0},
  p("Pendulum length 2m",
    r"\(75V = 50\sqrt{5Rg} + 75(V/3)\)",
    r"\(75\left(\frac{2V}{3}\right) = 50\sqrt{5\times 2\times 10}\)",
    r"\(75\left(\frac{2V}{3}\right) = 50\times 10\)",
    r"\(V = \frac{500\times 3}{150} = \frac{500}{50} = 10\) m/s"))

paper.save()
