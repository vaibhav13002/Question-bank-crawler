"""JEE Advanced 2010 Paper 2, Physics (Q39 - Q57 as printed), from the archived official paper with printed answers.

Skipped (matrix-match grid, no options): Q56, Q57.
"""
from transcribe.kit import Paper, opts, p

paper = Paper("2010-p2-phy")
q, img, at = paper.q, paper.img, paper.at

at(15)

q(39, "Units and Measurement",
  p("A Vernier calipers has 1 mm marks on the main scale. It has 20 equal divisions on the Vernier scale which match with 16 main scale divisions. For this Vernier calipers, the least count is"),
  opts("0.02 mm", "0.05 mm", "0.1 mm", "0.2 mm"),
  ["D"], None)

q(40, "Waves",
  p(r"A hollow pipe of length 0.8 m is closed at one end. At its open end a 0.5 m long uniform string is vibrating in its second harmonic and it resonates with the fundamental frequency of the pipe. If the tension in the wire is 50 N and the speed of sound is 320 ms<sup>&minus;1</sup>, the mass of the string is"),
  opts("5 grams", "10 grams", "20 grams", "40 grams"),
  ["B"], None)

q(41, "Ray Optics and Optical Instruments",
  p("A biconvex lens of focal length 15 cm is in front of a plane mirror. The distance between the lens and the mirror is 10 cm. A small object is kept at a distance of 30 cm from the lens. The final image is"),
  opts("virtual and at a distance of 16 cm from the mirror", "real and at a distance of 16 cm from the mirror",
       "virtual and at a distance of 20 cm from the mirror", "real and at a distance of 20 cm from the mirror"),
  ["B"], None)

at(16)

q(42, "Work, Energy and Power",
  p(r"A block of mass 2 kg is free to move along the x-axis. It is at rest and from \(t = 0\) onwards it is subjected to a time-dependent force \(F(t)\) in the x direction. The force \(F(t)\) varies with \(t\) as shown in the figure. The kinetic energy of the block after 4.5 seconds is",
    img(42, 16, (440, 315, 860, 545), "graph of F(t) against t: F falls linearly from 4 N at t = 0 to zero at t = 3 s and continues to a negative value at t = 4.5 s")),
  opts("4.50 J", "7.50 J", "5.06 J", "14.06 J"),
  ["C"], None)

q(43, "Electric Charges and Fields",
  p(r"A tiny spherical oil drop carrying a net charge \(q\) is balanced in still air with a vertical uniform electric field of strength \(\frac{81\pi}{7}\times10^{5}\) Vm<sup>&minus;1</sup>. When the field is switched off, the drop is observed to fall with terminal velocity \(2\times10^{-3}\) m s<sup>&minus;1</sup>. Given \(g = 9.8\) m s<sup>&minus;2</sup>, viscosity of the air \(= 1.8\times10^{-5}\) Ns m<sup>&minus;2</sup> and the density of oil \(= 900\) kg m<sup>&minus;3</sup>, the magnitude of \(q\) is"),
  opts(r"\(1.6\times10^{-19}\) C", r"\(3.2\times10^{-19}\) C", r"\(4.8\times10^{-19}\) C", r"\(8.0\times10^{-19}\) C"),
  ["D"], None)

at(17)

q(44, "Electric Charges and Fields",
  p(r"A uniformly charged thin spherical shell of radius \(R\) carries uniform surface charge density of \(\sigma\) per unit area. It is made of two hemispherical shells, held together by pressing them with force \(F\) (see figure). \(F\) is proportional to",
    img(44, 17, (300, 185, 870, 395), "a spherical shell split along a vertical dashed line into two hemispheres, pressed together by equal and opposite horizontal forces F")),
  opts(r"\(\frac{1}{\varepsilon_0}\sigma^2R^2\)", r"\(\frac{1}{\varepsilon_0}\sigma^2R\)", r"\(\frac{1}{\varepsilon_0}\frac{\sigma^2}{R}\)", r"\(\frac{1}{\varepsilon_0}\frac{\sigma^2}{R^2}\)"),
  ["A"], None)

q(45, "Thermodynamics",
  p(r"A diatomic ideal gas is compressed adiabatically to \(\frac{1}{32}\) of its initial volume. In the initial temperature of the gas is \(T_i\) (in Kelvin) and the final temperature is \(aT_i\), the value of \(a\) is"),
  [], {"value": 4, "tolerance": 0}, None)

q(46, "Current Electricity",
  p(r"At time \(t = 0\), a battery of 10 V is connected across points A and B in the given circuit. If the capacitors have no charge initially, at what time (in seconds) does the voltage across them become 4 V ?",
    img(46, 17, (800, 920, 1130, 1075), "points A and B; two 2 M&Omega; resistors in parallel between A and a node, then two 2 &mu;F capacitors in parallel from that node to B"),
    r"[Take : \(\ln 5 = 1.6\), \(\ln 3 = 1.1\)]"),
  [], {"value": 2, "tolerance": 0}, None)

q(47, "Ray Optics and Optical Instruments",
  p(r"Image of an object approaching a convex mirror of radius of curvature 20 m along its optical axis is observed to move from \(\frac{25}{3}\) m to \(\frac{50}{7}\) m in 30 seconds. What is the speed of the object in km per hour ?"),
  [], {"value": 3, "tolerance": 0}, None)

at(18)

q(48, "Ray Optics and Optical Instruments",
  p(r"A large glass slab (\(\mu = 5/3\)) of thickness 8 cm is placed over a point source of light on a plane surface. It is seen that light emerges out of the top surface of the slab from a circular area of radius \(R\) cm. What is the value of \(R\) ?"),
  [], {"value": 6, "tolerance": 0}, None)

q(49, "Nuclei",
  p(r"To determine the half life of a radioactive element, a student plots a graph of \(\ln\left|\frac{dN(t)}{dt}\right|\) versus \(t\). Here \(\frac{dN(t)}{dt}\) is the rate of radioactive decay at time \(t\). If the number of radioactive nuclei of this element decreases by a factor of \(p\) after 4.16 years, the value of \(p\) is",
    img(49, 18, (660, 340, 1130, 610), "graph of ln|dN/dt| against t in years: a straight line falling from about 4.5 at t = 3 to about 2.3 at t = 7.7")),
  [], {"value": 8, "tolerance": 0}, None)

PARA1 = (r"Paragraph for questions 50 to 52.",
          r"When liquid medicine of density \(\rho\) is to be put in the eye, it is done with the help of a dropper. As the bulb on the top of the dropper is pressed, a drop forms at the opening of the dropper. We wish to estimate the size of the drop. We first assume that the drop formed at the opening is spherical because that requires a minimum increase in its surface energy. To determine the size, we calculate the net vertical force due to the surface tension \(T\) when the radius of the drop is \(R\). When this force becomes smaller than the weight of the drop, the drop gets detached from the dropper.")

q(50, "Mechanical Properties of Fluids",
  p(*PARA1, r"If the radius of the opening of the dropper is \(r\), the vertical force due to the surface tension on the drop of radius \(R\) (assuming \(r \lt\lt R\)) is"),
  opts(r"\(2\pi rT\)", r"\(2\pi RT\)", r"\(\frac{2\pi r^2T}{R}\)", r"\(\frac{2\pi R^2T}{r}\)"),
  ["C"], None)

at(19)

q(51, "Mechanical Properties of Fluids",
  p(*PARA1, r"If \(r = 5\times10^{-4}\) m, \(\rho = 10^3\) kgm<sup>&minus;3</sup>, \(g = 10\) ms<sup>&minus;2</sup>, \(T = 0.11\) Nm<sup>&minus;1</sup>, the radius of the drop when it detaches from the dropper is approximately"),
  opts(r"\(1.4\times10^{-3}\) m", r"\(3.3\times10^{-3}\) m", r"\(2.0\times10^{-3}\) m", r"\(4.1\times10^{-3}\) m"),
  ["A"], None)

q(52, "Mechanical Properties of Fluids",
  p(*PARA1, "After the drop detaches, its surface energy is"),
  opts(r"\(1.4\times10^{-6}\) J", r"\(2.7\times10^{-6}\) J", r"\(5.4\times10^{-6}\) J", r"\(8.1\times10^{-6}\) J"),
  ["B"], None)

PARA2 = (r"Paragraph for questions 53 to 55.",
          r"The key feature of Bohr's theory of spectrum of hydrogen atom is the quantization of angular momentum when an electron is revolving around a proton. We will extend this to a general rotational motion to find quantized rotational energy of a diatomic molecule assuming it to be rigid. The rule to be applied is Bohr's quantization condition.")

q(53, "Atoms",
  p(*PARA2, r"A diatomic molecule has moment of inertia \(I\). By Bohr's quantization condition its rotational energy in the \(n^{\text{th}}\) level (\(n = 0\) is not allowed) is"),
  opts(r"\(\frac{1}{n^2}\left(\frac{h^2}{8\pi^2I}\right)\)", r"\(\frac{1}{n}\left(\frac{h^2}{8\pi^2I}\right)\)", r"\(n\left(\frac{h^2}{8\pi^2I}\right)\)", r"\(n^2\left(\frac{h^2}{8\pi^2I}\right)\)"),
  ["D"], None)

at(20)

q(54, "Atoms",
  p(*PARA2, r"It is found that the excitation frequency from ground to the first excited state of rotation for the CO molecule is close to \(\frac{4}{\pi}\times10^{11}\) Hz. Then the moment of inertia of CO molecule about its center of mass is close to (Take \(h = 2\pi\times10^{-34}\) J s)"),
  opts(r"\(2.76\times10^{-46}\) kg m<sup>2</sup>", r"\(1.87\times10^{-46}\) kg m<sup>2</sup>", r"\(4.67\times10^{-47}\) kg m<sup>2</sup>", r"\(1.17\times10^{-47}\) kg m<sup>2</sup>"),
  ["B"], None)

q(55, "Atoms",
  p(*PARA2, r"In a CO molecule, the distance between C (mass = 12 a.m.u.) and O (mass = 16 a.m.u.), where 1 a.m.u. \(= \frac{5}{3}\times10^{-27}\) kg, is close to"),
  opts(r"\(2.4\times10^{-10}\) m", r"\(1.9\times10^{-10}\) m", r"\(1.3\times10^{-10}\) m", r"\(4.4\times10^{-11}\) m"),
  ["C"], None)

paper.save()
