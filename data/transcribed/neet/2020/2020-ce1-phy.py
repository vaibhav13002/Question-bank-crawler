"""NEET (UG) 2020, booklet code E1, Physics (Q136 - Q180 as printed), from the NTA test booklet with the NTA answer key (page 24)."""
from transcribe.kit import Paper, opts, p

paper = Paper("2020-ce1-phy")
q, img, at = paper.q, paper.img, paper.at

at(19)

q(136, "Atoms",
  p(r"For which one of the following, Bohr model is <b>not</b> valid ?"),
  opts("Hydrogen atom", r"Singly ionised helium atom (\(\mathrm{He^+}\))", "Deuteron atom", r"Singly ionised neon atom (\(\mathrm{Ne^+}\))"),
  ["D"], None)

q(137, "Electromagnetic Waves",
  p(r"The ratio of contributions made by the electric field and magnetic field components to the intensity of an electromagnetic wave is : (c = speed of electromagnetic waves)"),
  opts(r"c : 1", r"1 : 1", r"1 : c", r"1 : \(c^2\)"),
  ["B"], None)

q(138, "Wave Optics",
  p(r"The Brewsters angle \(i_b\) for an interface should be :"),
  opts(r"\(0^\circ < i_b < 30^\circ\)", r"\(30^\circ < i_b < 45^\circ\)", r"\(45^\circ < i_b < 90^\circ\)", r"\(i_b = 90^\circ\)"),
  ["C"], None)

q(139, "Kinetic Theory",
  p(r"A cylinder contains hydrogen gas at pressure of 249 kPa and temperature \(27^\circ\)C.",
    r"Its density is : (R = 8.3 J mol<sup>-1</sup> K<sup>-1</sup>)"),
  opts(r"0.5 kg/m<sup>3</sup>", r"0.2 kg/m<sup>3</sup>", r"0.1 kg/m<sup>3</sup>", r"0.02 kg/m<sup>3</sup>"),
  ["B"], None)

q(140, "Ray Optics and Optical Instruments",
  p(r"A ray is incident at an angle of incidence i on one surface of a small angle prism (with angle of prism A) and emerges normally from the opposite surface. If the refractive index of the material of the prism is \(\mu\), then the angle of incidence is nearly equal to :"),
  opts(r"\(\frac{A}{2\mu}\)", r"\(\frac{2A}{\mu}\)", r"\(\mu A\)", r"\(\frac{\mu A}{2}\)"),
  ["C"], None)

q(141, "Thermodynamics",
  p("Two cylinders A and B of equal capacity are connected to each other via a stop cock. A contains an ideal gas at standard temperature and pressure. B is completely evacuated. The entire system is thermally insulated. The stop cock is suddenly opened. The process is :"),
  opts("isothermal", "adiabatic", "isochoric", "isobaric"),
  ["B"], None)

q(142, "Nuclei",
  p("The energy equivalent of 0.5 g of a substance is :"),
  opts(r"\(4.5 \times 10^{16}\) J", r"\(4.5 \times 10^{13}\) J", r"\(1.5 \times 10^{13}\) J", r"\(0.5 \times 10^{13}\) J"),
  ["B"], None)

q(143, "Gravitation",
  p("A body weighs 72 N on the surface of the earth. What is the gravitational force on it, at a height equal to half the radius of the earth ?"),
  opts("48 N", "32 N", "30 N", "24 N"),
  ["B"], None)

at(20)

q(144, "Current Electricity",
  p("The solids which have the negative temperature coefficient of resistance are :"),
  opts("metals", "insulators only", "semiconductors only", "insulators and semiconductors"),
  ["D"], None)

q(145, "Oscillations",
  p("The phase difference between displacement and acceleration of a particle in a simple harmonic motion is :"),
  opts(r"\(\pi\) rad", r"\(\frac{3\pi}{2}\) rad", r"\(\frac{\pi}{2}\) rad", "zero"),
  ["A"], None)

q(146, "Experimental Skills",
  p("A screw gauge has least count of 0.01 mm and there are 50 divisions in its circular scale.",
    "The pitch of the screw gauge is :"),
  opts("0.01 mm", "0.25 mm", "0.5 mm", "1.0 mm"),
  ["C"], None)

q(147, "Waves",
  p("In a guitar, two strings A and B made of same material are slightly out of tune and produce beats of frequency 6 Hz. When tension in B is slightly decreased, the beat frequency increases to 7 Hz. If the frequency of A is 530 Hz, the original frequency of B will be :"),
  opts("523 Hz", "524 Hz", "536 Hz", "537 Hz"),
  ["B"], None)

q(148, "System of Particles and Rotational Motion",
  p("Two particles of mass 5 kg and 10 kg respectively are attached to the two ends of a rigid rod of length 1 m with negligible mass.",
    "The centre of mass of the system from the 5 kg particle is nearly at a distance of :"),
  opts("33 cm", "50 cm", "67 cm", "80 cm"),
  ["C"], None)

q(149, "System of Particles and Rotational Motion",
  p(r"Find the torque about the origin when a force of \(3\hat{j}\) N acts on a particle whose position vector is \(2\hat{k}\) m."),
  opts(r"\(6\hat{i}\) N m", r"\(6\hat{j}\) N m", r"\(-6\hat{i}\) N m", r"\(6\hat{k}\) N m"),
  ["C"], None)

q(150, "Electromagnetic Waves",
  p(r"Light with an average flux of 20 W/cm<sup>2</sup> falls on a non-reflecting surface at normal incidence having surface area 20 cm<sup>2</sup>. The energy received by the surface during time span of 1 minute is :"),
  opts(r"\(10 \times 10^3\) J", r"\(12 \times 10^3\) J", r"\(24 \times 10^3\) J", r"\(48 \times 10^3\) J"),
  ["C"], None)

q(151, "Electric Charges and Fields",
  p(r"A spherical conductor of radius 10 cm has a charge of \(3.2 \times 10^{-7}\) C distributed uniformly. What is the magnitude of electric field at a point 15 cm from the centre of the sphere ?",
    r"\(\left(\frac{1}{4\pi\epsilon_0} = 9 \times 10^9\ \mathrm{N\,m^2/C^2}\right)\)"),
  opts(r"\(1.28 \times 10^4\) N/C", r"\(1.28 \times 10^5\) N/C", r"\(1.28 \times 10^6\) N/C", r"\(1.28 \times 10^7\) N/C"),
  ["B"], None)

q(152, "Electrostatic Potential and Capacitance",
  p(r"In a certain region of space with volume 0.2 m<sup>3</sup>, the electric potential is found to be 5 V throughout. The magnitude of electric field in this region is :"),
  opts("zero", "0.5 N/C", "1 N/C", "5 N/C"),
  ["A"], None)

q(153, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p("The increase in the width of the depletion region in a p-n junction diode is due to :"),
  opts("forward bias only", "reverse bias only", "both forward bias and reverse bias", "increase in forward current"),
  ["B"], None)

at(21)

q(154, "Alternating Current",
  p(r"A 40 \(\mu\)F capacitor is connected to a 200 V, 50 Hz ac supply. The rms value of the current in the circuit is, nearly :"),
  opts("1.7 A", "2.05 A", "2.5 A", "25.1 A"),
  ["C"], None)

q(155, "Kinetic Theory",
  p("The mean free path for a gas, with molecular diameter d and number density n can be expressed as :"),
  opts(r"\(\frac{1}{\sqrt{2}\,n\pi d}\)", r"\(\frac{1}{\sqrt{2}\,n\pi d^2}\)", r"\(\frac{1}{\sqrt{2}\,n^2\pi d^2}\)", r"\(\frac{1}{\sqrt{2}\,n^2\pi^2 d^2}\)"),
  ["B"], None)

q(156, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p("For transistor action, which of the following statements is <b>correct</b> ?"),
  opts("Base, emitter and collector regions should have same doping concentrations.",
       "Base, emitter and collector regions should have same size.",
       "Both emitter junction as well as the collector junction are forward biased.",
       "The base region must be very thin and lightly doped."),
  ["D"], None)

q(157, "Dual Nature of Radiation and Matter",
  p("Light of frequency 1.5 times the threshold frequency is incident on a photosensitive material. What will be the photoelectric current if the frequency is halved and intensity is doubled ?"),
  opts("doubled", "four times", "one-fourth", "zero"),
  ["D"], None)

q(158, "Nuclei",
  p(r"When a uranium isotope \({}^{235}_{92}\mathrm{U}\) is bombarded with a neutron, it generates \({}^{89}_{36}\mathrm{Kr}\), three neutrons and :"),
  opts(r"\({}^{144}_{56}\mathrm{Ba}\)", r"\({}^{91}_{40}\mathrm{Zr}\)", r"\({}^{101}_{36}\mathrm{Kr}\)", r"\({}^{103}_{36}\mathrm{Kr}\)"),
  ["A"], None)

q(159, "Units and Measurement",
  p(r"The energy required to break one bond in DNA is \(10^{-20}\) J. This value in eV is nearly :"),
  opts("6", "0.6", "0.06", "0.006"),
  ["C"], None)

q(160, "Laws of Motion",
  p("Two bodies of mass 4 kg and 6 kg are tied to the ends of a massless string. The string passes over a pulley which is frictionless (see figure). The acceleration of the system in terms of acceleration due to gravity (g) is :",
    img(160, 21, (655, 525, 860, 705), "a frictionless pulley with a 4 kg block hanging on the left and a 6 kg block hanging on the right")),
  opts("g", "g/2", "g/5", "g/10"),
  ["C"], None)

q(161, "Mechanical Properties of Solids",
  p(r"A wire of length L, area of cross section A is hanging from a fixed support. The length of the wire changes to \(L_1\) when mass M is suspended from its free end. The expression for Young's modulus is :"),
  opts(r"\(\frac{MgL_1}{AL}\)", r"\(\frac{Mg(L_1 - L)}{AL}\)", r"\(\frac{MgL}{AL_1}\)", r"\(\frac{MgL}{A(L_1 - L)}\)"),
  ["D"], None)

q(162, "Kinetic Theory",
  p(r"The average thermal energy for a mono-atomic gas is : (\(k_B\) is Boltzmann constant and T, absolute temperature)"),
  opts(r"\(\frac{1}{2}k_BT\)", r"\(\frac{3}{2}k_BT\)", r"\(\frac{5}{2}k_BT\)", r"\(\frac{7}{2}k_BT\)"),
  ["B"], None)

at(22)

q(163, "Current Electricity",
  p(r"Which of the following graph represents the variation of resistivity (\(\rho\)) with temperature (T) for copper ?"),
  opts(img(163, 22, (190, 280, 345, 415), "option 1: resistivity against temperature, a straight line rising from a non-zero intercept"),
       img(163, 22, (190, 425, 345, 555), "option 2: resistivity against temperature, a curve falling and flattening"),
       img(163, 22, (190, 565, 345, 700), "option 3: resistivity against temperature, a curve rising and bending upward, starting flat"),
       img(163, 22, (190, 705, 345, 845), "option 4: resistivity against temperature, a curve starting flat and bending downward")),
  ["C"], None)

q(164, "Current Electricity",
  p("The color code of a resistance is given below :",
    img(164, 22, (140, 915, 580, 1045), "a resistor with four colour bands: Yellow, Violet, Brown, Gold"),
    "The values of resistance and tolerance, respectively, are :"),
  opts(r"470 k\(\Omega\), 5%", r"47 k\(\Omega\), 10%", r"4.7 k\(\Omega\), 5%", r"470 \(\Omega\), 5%"),
  ["D"], None)

q(165, "Wave Optics",
  p("In Young's double slit experiment, if the separation between coherent sources is halved and the distance of the screen from the coherent sources is doubled, then the fringe width becomes :"),
  opts("double", "half", "four times", "one-fourth"),
  ["C"], None)

q(166, "Electrostatic Potential and Capacitance",
  p(r"The capacitance of a parallel plate capacitor with air as medium is 6 \(\mu\)F. With the introduction of a dielectric medium, the capacitance becomes 30 \(\mu\)F. The permittivity of the medium is :",
    r"(\(\epsilon_0 = 8.85 \times 10^{-12}\) C<sup>2</sup> N<sup>-1</sup> m<sup>-2</sup>)"),
  opts(r"\(0.44 \times 10^{-13}\) C<sup>2</sup> N<sup>-1</sup> m<sup>-2</sup>", r"\(1.77 \times 10^{-12}\) C<sup>2</sup> N<sup>-1</sup> m<sup>-2</sup>",
       r"\(0.44 \times 10^{-10}\) C<sup>2</sup> N<sup>-1</sup> m<sup>-2</sup>", r"5.00 C<sup>2</sup> N<sup>-1</sup> m<sup>-2</sup>"),
  ["C"], None)

q(167, "Units and Measurement",
  p("Dimensions of stress are :"),
  opts(r"[MLT<sup>-2</sup>]", r"[ML<sup>2</sup>T<sup>-2</sup>]", r"[ML<sup>0</sup>T<sup>-2</sup>]", r"[ML<sup>-1</sup>T<sup>-2</sup>]"),
  ["D"], None)

q(168, "Wave Optics",
  p("Assume that light of wavelength 600 nm is coming from a star. The limit of resolution of telescope whose objective has a diameter of 2 m is :"),
  opts(r"\(3.66 \times 10^{-7}\) rad", r"\(1.83 \times 10^{-7}\) rad", r"\(7.32 \times 10^{-7}\) rad", r"\(6.00 \times 10^{-7}\) rad"),
  ["A"], None)

q(169, "Alternating Current",
  p(r"A series LCR circuit is connected to an ac voltage source. When L is removed from the circuit, the phase difference between current and voltage is \(\frac{\pi}{3}\). If instead C is removed from the circuit, the phase difference is again \(\frac{\pi}{3}\) between current and voltage. The power factor of the circuit is :"),
  opts("zero", "0.5", "1.0", "-1.0"),
  ["C"], None)

q(170, "Electrostatic Potential and Capacitance",
  p(r"A short electric dipole has a dipole moment of \(16 \times 10^{-9}\) C m. The electric potential due to the dipole at a point at a distance of 0.6 m from the centre of the dipole, situated on a line making an angle of \(60^\circ\) with the dipole axis is :",
    r"\(\left(\frac{1}{4\pi\epsilon_0} = 9 \times 10^9\ \mathrm{N\,m^2/C^2}\right)\)"),
  opts("50 V", "200 V", "400 V", "zero"),
  ["B"], None)

at(23)

q(171, "Magnetism and Matter",
  p(r"An iron rod of susceptibility 599 is subjected to a magnetising field of 1200 A m<sup>-1</sup>. The permeability of the material of the rod is :",
    r"(\(\mu_0 = 4\pi \times 10^{-7}\) T m A<sup>-1</sup>)"),
  opts(r"\(2.4\pi \times 10^{-4}\) T m A<sup>-1</sup>", r"\(8.0 \times 10^{-5}\) T m A<sup>-1</sup>",
       r"\(2.4\pi \times 10^{-5}\) T m A<sup>-1</sup>", r"\(2.4\pi \times 10^{-7}\) T m A<sup>-1</sup>"),
  ["A"], None)

q(172, "Moving Charges and Magnetism",
  p(r"A long solenoid of 50 cm length having 100 turns carries a current of 2.5 A. The magnetic field at the centre of the solenoid is :",
    r"(\(\mu_0 = 4\pi \times 10^{-7}\) T m A<sup>-1</sup>)"),
  opts(r"\(6.28 \times 10^{-4}\) T", r"\(3.14 \times 10^{-4}\) T", r"\(6.28 \times 10^{-5}\) T", r"\(3.14 \times 10^{-5}\) T"),
  ["A"], None)

q(173, "Current Electricity",
  p(r"A charged particle having drift velocity of \(7.5 \times 10^{-4}\) m s<sup>-1</sup> in an electric field of \(3 \times 10^{-10}\) V m<sup>-1</sup>, has a mobility in m<sup>2</sup> V<sup>-1</sup> s<sup>-1</sup> of :"),
  opts(r"\(2.25 \times 10^{15}\)", r"\(2.5 \times 10^{6}\)", r"\(2.5 \times 10^{-6}\)", r"\(2.25 \times 10^{-15}\)"),
  ["B"], None)

q(174, "Thermal Properties of Matter",
  p(r"The quantities of heat required to raise the temperature of two solid copper spheres of radii \(r_1\) and \(r_2\) (\(r_1 = 1.5\,r_2\)) through 1 K are in the ratio :"),
  opts(r"\(\frac{27}{8}\)", r"\(\frac{9}{4}\)", r"\(\frac{3}{2}\)", r"\(\frac{5}{3}\)"),
  ["A"], None)

q(175, "Dual Nature of Radiation and Matter",
  p(r"An electron is accelerated from rest through a potential difference of V volt. If the de Broglie wavelength of the electron is \(1.227 \times 10^{-2}\) nm, the potential difference is :"),
  opts("10 V", r"10<sup>2</sup> V", r"10<sup>3</sup> V", r"10<sup>4</sup> V"),
  ["D"], None)

q(176, "Units and Measurement",
  p("Taking into account of the significant figures, what is the value of 9.99 m - 0.0099 m ?"),
  opts("9.9801 m", "9.98 m", "9.980 m", "9.9 m"),
  ["B"], None)

q(177, "Motion in a Straight Line",
  p(r"A ball is thrown vertically downward with a velocity of 20 m/s from the top of a tower. It hits the ground after some time with a velocity of 80 m/s. The height of the tower is : (g = 10 m/s<sup>2</sup>)"),
  opts("360 m", "340 m", "320 m", "300 m"),
  ["D"], None)

q(178, "Mechanical Properties of Fluids",
  p("A capillary tube of radius r is immersed in water and water rises in it to a height h. The mass of the water in the capillary is 5 g. Another capillary tube of radius 2r is immersed in water. The mass of water that will rise in this tube is :"),
  opts("2.5 g", "5.0 g", "10.0 g", "20.0 g"),
  ["C"], None)

q(179, "Current Electricity",
  p(r"A resistance wire connected in the left gap of a metre bridge balances a 10 \(\Omega\) resistance in the right gap at a point which divides the bridge wire in the ratio 3 : 2. If the length of the resistance wire is 1.5 m, then the length of 1 \(\Omega\) of the resistance wire is :"),
  opts(r"\(1.0 \times 10^{-2}\) m", r"\(1.0 \times 10^{-1}\) m", r"\(1.5 \times 10^{-1}\) m", r"\(1.5 \times 10^{-2}\) m"),
  ["B"], None)

def tt(rows):
    body = "".join(f"<tr><td>{a}</td><td>{b}</td><td>{y}</td></tr>" for a, b, y in rows)
    return "<table><tr><th>A</th><th>B</th><th>Y</th></tr>" + body + "</table>"

q(180, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p("For the logic circuit shown, the truth table is :",
    img(180, 23, (660, 895, 1010, 1015), "logic circuit: inputs A and B each pass through a NOT gate and the two outputs feed a NOR gate (an OR gate with an inverted output) giving Y")),
  opts(tt([(0, 0, 0), (0, 1, 0), (1, 0, 0), (1, 1, 1)]),
       tt([(0, 0, 0), (0, 1, 1), (1, 0, 1), (1, 1, 1)]),
       tt([(0, 0, 1), (0, 1, 1), (1, 0, 1), (1, 1, 0)]),
       tt([(0, 0, 1), (0, 1, 0), (1, 0, 0), (1, 1, 0)])),
  ["A"], None)

paper.save()
