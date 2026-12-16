"""AIPMT 2011 Mains (15 May 2011), code C, Physics (Q61 - Q90 as printed), from the easybiologyclass paper with answers and solutions."""
from transcribe.kit import Paper, opts, p

paper = Paper("2011-cmain-phy")
q, img, at = paper.q, paper.img, paper.at

at(11)

q(61, "Current Electricity",
  p(r"A galvanometer of resistance, \(G\) is shunted by a resistance \(S\) ohm. To keep the main current in the circuit unchanged, the resistance to be put in series with the galvanometer is"),
  opts(r"\(\frac{G^2}{(S+G)}\)", r"\(\frac{G}{(S+G)}\)", r"\(\frac{S^2}{(S+G)}\)", r"\(\frac{SG}{(S+G)}\)"),
  ["A"],
  p(r"\(G = \frac{GS}{G+S} + R\)", r"\(\therefore R = \frac{G^2}{S+G}\)"))

q(62, "Motion in a Straight Line",
  p(r"A particle covers half of its total distance with speed \(v_1\) and the rest half distance with speed \(v_2\). Its average speed during the complete journey is"),
  opts(r"\(\frac{v_1^2 v_2^2}{v_1^2 + v_2^2}\)", r"\(\frac{v_1 + v_2}{2}\)", r"\(\frac{v_1 v_2}{v_1 + v_2}\)", r"\(\frac{2v_1 v_2}{v_1 + v_2}\)"),
  ["D"],
  p(r"\(\frac{2S}{\frac{S}{V_1} + \frac{S}{V_2}} = \frac{2V_1 V_2}{V_1 + V_2}\)"))

q(63, "Current Electricity",
  p(r"A thermocouple of negligible resistance produces an e.m.f. of 40 \(\mu\)V/\(^\circ\)C in the linear range of temperature. A galvanometer of resistance 10 ohm whose sensitivity is 1 \(\mu\)A/div, is employed with the thermocouple. The smallest value of temperature difference that can be detected by the system will be"),
  opts(r"\(0.1^\circ\)C", r"\(0.25^\circ\)C", r"\(0.5^\circ\)C", r"\(1^\circ\)C"),
  ["B"],
  p(r"\(\frac{\frac{1\,\mu A}{\text{div}} \times 10\ \text{ohm}}{40\ \mu V/^\circ C} = 0.25^\circ\)C"))

q(64, "System of Particles and Rotational Motion",
  p(r"A mass \(m\) moving horizontally (along the \(x\)-axis) with velocity \(v\) collides and sticks to a mass of \(3m\) moving vertically upward (along the \(y\)-axis) with velocity \(2v\). The final velocity of the combination is"),
  opts(r"\(\frac{2}{3}v\hat{i} + \frac{1}{3}v\hat{j}\)", r"\(\frac{3}{2}v\hat{i} + \frac{1}{4}v\hat{j}\)", r"\(\frac{1}{4}v\hat{i} + \frac{3}{2}v\hat{j}\)", r"\(\frac{1}{3}v\hat{i} + \frac{2}{3}v\hat{j}\)"),
  ["C"],
  p(r"\(\frac{mv\hat{i} + 3m\,2v\hat{j}}{m + 3m}\)", r"\(= \frac{v}{4}\hat{i} + \frac{3v}{2}\hat{j}\)"))

at(12)

q(65, "Ray Optics and Optical Instruments",
  p("A converging beam of rays is incident on a diverging lens. Having passed through the lens the rays intersect at a point 15 cm from the lens on the opposite side. If the lens is removed the point where the rays meet will move 5 cm closer to the lens. The focal length of the lens is"),
  opts("-30 cm", "5 cm", "-10 cm", "20 cm"),
  ["A"],
  p(r"\(v = +15\)", r"\(u = +10\)", r"\(\frac{1}{v} - \frac{1}{u} = \frac{1}{f}\)", r"\(\therefore f = -30\) cm"))

q(66, "Dual Nature of Radiation and Matter",
  p(r"The threshold frequency for a photosensitive metal is \(3.3 \times 10^{14}\) Hz. If light of frequency \(8.2 \times 10^{14}\) Hz is incident on this metal, the cut-off voltage for the photoelectric emission is nearly"),
  opts("5 V", "1 V", "2 V", "3 V"),
  ["C"],
  p(r"\(V = \frac{(8.2 - 3.3) \times 10^{14} \times 6.628 \times 10^{-34}}{1.6 \times 10^{-19}} = 2\) V"))

q(67, "Atoms",
  p(r"An electron in the hydrogen atom jumps from excited state \(n\) to the ground state. The wavelength so emitted illuminates a photosensitive material having work function 2.75 eV. If the stopping potential of the photoelectron is 10 V, then the value of \(n\) is"),
  opts("5", "2", "3", "4"),
  ["D"],
  p(r"\(-13.6 + 10 + 2.75 = -0.85 = \frac{-13.6}{n^2}\)", r"\(\therefore n = 4\)"))

q(68, "Alternating Current",
  p(r"The r.m.s. value of potential difference \(V\) shown in the figure is",
    img(68, 12, (295, 1255, 565, 1440), "graph of potential difference V against time t: V equals V0 from 0 to T/2 and zero from T/2 to T, then V0 again, repeating")),
  opts(r"\(\frac{V_0}{2}\)", r"\(\frac{V_0}{\sqrt{3}}\)", r"\(V_0\)", r"\(\frac{V_0}{\sqrt{2}}\)"),
  ["D"],
  p(r"\(\sqrt{\frac{V_0^2 \cdot \frac{T}{2}}{T}} = \frac{V_0}{\sqrt{2}}\)"))

q(69, "Gravitation",
  p(r"A particle of mass \(M\) is situated at the centre of a spherical shell of same mass and radius \(a\). The magnitude of the gravitational potential at a point situated at \(\frac{a}{2}\) distance from the centre, will be"),
  opts(r"\(\frac{4GM}{a}\)", r"\(\frac{GM}{a}\)", r"\(\frac{2GM}{a}\)", r"\(\frac{3GM}{a}\)"),
  ["D"],
  p(r"\(\frac{GM}{a/2} + \frac{GM}{a} = \frac{3GM}{a}\)"))

q(70, "Oscillations",
  p("Two particles are oscillating along two close parallel straight lines side by side, with the same frequency and amplitudes. They pass each other, moving in opposite directions when their displacement is half of the amplitude. The mean positions of the two particles lie on a straight line perpendicular to the paths of the two particles. The phase difference is"),
  opts(r"\(\pi\)", r"\(\frac{\pi}{6}\)", "0", r"\(\frac{2\pi}{3}\)"),
  ["D"],
  p(r"\(X = A\sin\theta\)", r"\(\frac{A}{2} = A\sin\theta\)", r"\(\therefore \theta = 30^\circ, 150^\circ\)",
    r"\(\therefore\) Difference \(= 150^\circ - 30^\circ = 120^\circ = \frac{2\pi}{3}\)"))

q(71, "Current Electricity",
  p("In the circuit shown in the figure, if the potential at point A is taken to be zero, the potential at point B is",
    img(71, 12, (710, 1205, 1010, 1400), "a circuit with resistors R1 and R2, a 2 ohm resistor, a 2 V battery between D and B, a 1 V battery between A and C, and currents 1 A, 2 A and 1 A marked")),
  opts("-2 V", "+1 V", "-1 V", "+2 V"),
  ["B"],
  p(r"\(0 + 1 + 2 - 2 = V_B\)", r"\(\therefore V_B = 1\) volt"))

at(13)

q(72, "Laws of Motion",
  p(r"A conveyor belt is moving at a constant speed of 2 m/s. A box is gently dropped on it. The coefficient of friction between them is \(\mu = 0.5\). The distance that the box will move relative to belt before coming to rest on it, taking \(g = 10\ \mathrm{ms^{-2}}\), is"),
  opts("Zero", "0.4 m", "1.2 m", "0.6 m"),
  ["B"],
  p(r"\(u = 2\) m/s", r"\(a = -g\mu = -10 \times 0.5 = -5\) m/s\(^2\)", r"\(v^2 = u^2 + 2as\) \((v = 0)\)", r"\(\therefore s = \frac{2^2}{2 \times 5} = 0.4\) m"))

q(73, "Thermodynamics",
  p(r"A mass of diatomic gas (\(\gamma = 1.4\)) at a pressure of 2 atmospheres is compressed adiabatically so that its temperature rises from \(27^\circ\)C to \(927^\circ\)C. The pressure of the gas in the final state is"),
  opts("256 atm", "8 atm", "28 atm", "68.7 atm"),
  ["A"],
  p(r"\(P = 2\left(\frac{1200}{300}\right)^{7/2} = 256\) atm"))

q(74, "Moving Charges and Magnetism",
  p(r"Charge \(q\) is uniformly spread on a thin ring of radius \(R\). The ring rotates about its axis with a uniform frequency \(f\) Hz. The magnitude of magnetic induction at the center of the ring is :"),
  opts(r"\(\frac{\mu_0 q}{2\pi f R}\)", r"\(\frac{\mu_0 q f}{2\pi R}\)", r"\(\frac{\mu_0 q f}{2R}\)", r"\(\frac{\mu_0 q}{2 f R}\)"),
  ["C"],
  p(r"\(B = \frac{\mu_0 I}{2R} = \frac{\mu_0 q f}{2R}\)"))

q(75, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p("A zener diode, having breakdown voltage equal to 15 V is used in a voltage regulator circuit shown in figure. The current through the diode is :",
    img(75, 13, (340, 1255, 570, 1360), "a voltage regulator circuit: a 20 V supply with a 250 ohm series resistor, a 15 V zener diode in parallel with a 1 kilo-ohm load")),
  opts("20 mA", "5 mA", "10 mA", "15 mA"),
  ["B"],
  p(r"\(\frac{20 - 15}{250} - \frac{15}{1000} = 5\) mA"))

q(76, "Atoms",
  p("Out of the following which one is not a possible energy for a photon to be emitted by hydrogen atom according to Bohr's atomic model?"),
  opts("13.6 eV", "0.65 eV", "1.9 eV", "11.1 eV"),
  ["D"],
  p(r"Energy values are \(-13.6\) eV, \(-3.4\) eV, \(-1.51\) eV, \(-0.85\) eV etc. See the difference by hit and trial."))

q(77, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p("In the following figure, the diodes which are forward biased are",
    img(77, 13, (650, 365, 1000, 1000), "four circuits (a) to (d) each with a diode and a resistor R between two voltage points: (a) +5 V and +10 V, (b) -10 V and earth, (c) -12 V and -5 V, (d) earth and +5 V")),
  opts("(b) and (d)", "(a), (b) and (d)", "(c) only", "(c) and (a)"),
  ["D"],
  p(r"\(P\) should be at higher voltage than \(N\)."))

q(78, "Nuclei",
  p(r"Two radioactive nuclei \(P\) and \(Q\) in a given sample decay into a stable nucleus \(R\). At time \(t = 0\), number of \(P\) species are \(4N_0\) and that of \(Q\) are \(N_0\). Half-life of \(P\) (for conversion to \(R\)) is 1 minute whereas that of \(Q\) is 2 minutes. Initially there are no nuclei of \(R\) present in the sample. When number of nuclei of \(P\) and \(Q\) are equal the number of nuclei of \(R\) present in the sample would be :"),
  opts(r"\(\frac{5N_0}{2}\)", r"\(2N_0\)", r"\(3N_0\)", r"\(\frac{9N_0}{2}\)"),
  ["D"],
  p(r"\(4N_0 e^{-2\lambda t} = N_0 e^{-\lambda t}\)", r"\(4 = e^{\lambda t}\)", r"\(2\ln 2 = \frac{\ln 2}{2} \cdot t\) \(\therefore t = 4\) min",
    r"\(\therefore R = \left(4N_0 - \frac{N_0}{4}\right) + \left(N_0 - \frac{N_0}{4}\right) = \frac{9N_0}{2}\)"))

at(14)

q(79, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p(r"Pure Si at 500 K has equal number of electron (\(n_e\)) and hole (\(n_h\)) concentrations of \(1.5 \times 10^{16}\ \mathrm{m^{-3}}\). Doping by indium increases \(n_h\) to \(4.5 \times 10^{22}\ \mathrm{m^{-3}}\). The doped semiconductor is of :"),
  opts(r"\(n\)-type with electron concentration \(n_e = 2.5 \times 10^{23}\ \mathrm{m^{-3}}\)",
       r"\(p\)-type having electron concentrations \(n_e = 5 \times 10^{9}\ \mathrm{m^{-3}}\)",
       r"\(n\)-type with electron concentration \(n_e = 2.5 \times 10^{22}\ \mathrm{m^{-3}}\)",
       r"\(p\)-type with electron concentration \(n_e = 2.5 \times 10^{10}\ \mathrm{m^{-3}}\)"),
  ["B"],
  p(r"\(\frac{(1.5 \times 10^{16})^2}{4.5 \times 10^{22}} = n_e = 5 \times 10^{9}\ \mathrm{m^{-3}}\)"))

q(80, "Ray Optics and Optical Instruments",
  p(r"A thin prism of angle \(15^\circ\) made of glass of refractive index \(\mu_1 = 1.5\) is combined with another prism of glass of refractive index \(\mu_2 = 1.75\). The combination of the prisms produces dispersion without deviation. The angle of the second prism should be"),
  opts(r"\(12^\circ\)", r"\(5^\circ\)", r"\(7^\circ\)", r"\(10^\circ\)"),
  ["D"],
  p(r"\((1.5 - 1)(15^\circ) = (1.75 - 1)A\)", r"\(\therefore A = 10^\circ\)"))

q(81, "Waves",
  p(r"Two identical piano wires, kept under the same tension \(T\) have a fundamental frequency of 600 Hz. The fractional increase in the tension of one of the wires which will lead to occurrence of 6 beats /s when both the wires oscillate together would be"),
  opts("0.04", "0.01", "0.02", "0.03"),
  ["C"],
  p(r"\(\frac{\Delta f}{f} = \frac{1}{2}\frac{\Delta T}{T}\)", r"\(\therefore \frac{\Delta T}{T} = \frac{1}{50} = 0.02\)"))

q(82, "System of Particles and Rotational Motion",
  p("A small mass attached to a string rotates on a frictionless table top as shown. If the tension in the string is increased by pulling the string causing the radius of the circular motion to decrease by a factor of 2, the kinetic energy of the mass will",
    img(82, 14, (765, 215, 965, 330), "a small mass on a string moving in a circle of radius r on a table top, the string passing through the centre")),
  opts("Increase by a factor of 4", "Decrease by a factor of 2", "Remain constant", "Increase by a factor of 2"),
  ["A"],
  p(r"\(mvr = \) constant", r"\(mvr = mv' \cdot \frac{r}{2}\) \(\therefore v' = 2v\)", r"\(\therefore KE' = \frac{1}{2}m(2v)^2 = 4\,(KE)\)"))

q(83, "Electrostatic Potential and Capacitance",
  p(r"The electric potential \(V\) at any point \((x, y, z)\), in meters in space is given by \(V = 4x^2\) volt. The electric field at the point (1, 0, 2) in volt/meter, is"),
  opts("16 along positive X-axis", "8 along negative X-axis", "8 along positive X-axis", "16 along negative X-axis"),
  ["B"],
  p(r"\(E = \frac{-\partial V}{\partial x} = -8x = -8\) V/m"))

q(84, "Electrostatic Potential and Capacitance",
  p(r"Three charges, each \(+q\), are placed at the corners of an isosceles triangle \(ABC\) of sides \(BC\) and \(AC\), \(2a\). \(D\) and \(E\) are the mid points of \(BC\) and \(CA\). The work done in taking a charge \(Q\) from \(D\) to \(E\) is",
    img(84, 14, (790, 1125, 940, 1270), "isosceles triangle ABC with D the mid point of BC and E the mid point of CA")),
  opts("Zero", r"\(\frac{3qQ}{4\pi\epsilon_0 a}\)", r"\(\frac{3qQ}{8\pi\epsilon_0 a}\)", r"\(\frac{qQ}{4\pi\epsilon_0 a}\)"),
  ["A"],
  p(r"Both \(D\) and \(E\) are at same potential."))

at(15)

q(85, "Gravitation",
  p(r"A particle of mass \(m\) is thrown upwards from the surface of the earth, with a velocity \(u\). The mass and the radius of the earth are, respectively, \(M\) and \(R\). \(G\) is gravitational constant and \(g\) is acceleration due to gravity on the surface of the earth. The minimum value of \(u\) so that the particle does not return back to earth, is"),
  opts(r"\(\sqrt{2gR^2}\)", r"\(\sqrt{\frac{2GM}{R^2}}\)", r"\(\sqrt{\frac{2GM}{R}}\)", r"\(\sqrt{\frac{2gM}{R^2}}\)"),
  ["C"],
  p("Escape velocity = u"))

q(86, "Magnetism and Matter",
  p(r"A short bar magnet of magnetic moment 0.4 \(\mathrm{JT^{-1}}\) is placed in a uniform magnetic field of 0.16 T. The magnet is in stable equilibrium when the potential energy is"),
  opts("-0.082 J", "0.064 J", "-0.064 J", "Zero"),
  ["C"],
  p(r"\(-\mu B\cos\theta = -0.4 \times 0.16 \cdot \cos 0^\circ = -0.064\) J"))

q(87, "Moving Charges and Magnetism",
  p(r"A square loop, carrying a steady current \(I\), is placed in a horizontal plane near a long straight conductor carrying a steady current \(I_1\) at a distance \(d\) from the conductor as shown in figure. The loop will experience",
    img(87, 15, (220, 805, 440, 965), "a square loop carrying current I placed at distance d below a long straight horizontal conductor carrying current I1")),
  opts("A net torque acting downward normal to the horizontal plane", "A net attractive force towards the conductor", "A net repulsive force away from the conductor", "A net torque acting upward perpendicular to the horizontal plane"),
  ["B"],
  p("Adjacent wires carry current in the same direction so there will be attraction."))

q(88, "Motion in a Plane",
  p(r"A projectile is fired at an angle of \(45^\circ\) with the horizontal. Elevation angle of the projectile at its highest point as seen from the point of projection is"),
  opts(r"\(\tan^{-1}\left(\frac{\sqrt{3}}{2}\right)\)", r"\(45^\circ\)", r"\(60^\circ\)", r"\(\tan^{-1}\frac{1}{2}\)"),
  ["D"],
  p(r"\(\tan\phi + \tan\phi = \tan\theta\)", r"\(\therefore \tan\phi = \frac{\tan 45^\circ}{2}\)"))

q(89, "Alternating Current",
  p("A coil has resistances 30 ohm and inductive reactance 20 Ohm at 50 Hz frequency. If an ac source, of 200 volt, 100 Hz is connected across the coil, the current in the coil will be"),
  opts(r"\(\frac{20}{\sqrt{13}}\) A", "2.0 A", "4.0 A", "8.0 A"),
  ["C"],
  p(r"\(Z = \sqrt{30^2 + (20 \times 2)^2} = 50\ \Omega\)", r"\(I = \frac{200}{50} = 4\) A"))

q(90, "Units and Measurement",
  p(r"The density of a material in CGS system of units is 4 g/cm\(^3\). In a system of units in which unit of length is 10 cm and unit of mass is 100 g, the value of density of material will be"),
  opts("400", "0.04", "0.4", "40"),
  ["D"],
  p(r"\(\frac{4\,\text{g}}{\text{cm}^3} = \frac{x \times 100\,\text{g}}{(10\,\text{cm})^3}\)", r"\(\therefore x = 40\)"))

paper.save()
