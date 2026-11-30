"""9 Jan 2020 Shift 1, Physics (Q1-Q25), from Career Point's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2020-01-09-s1-phy")
q, img, at = paper.q, paper.img, paper.at

at(1)

q(1, "Units and Measurement",
  p("If the screw on a screw-gauge is given six rotations, it moves by 3 mm on the main scale. If there are 50 divisions on the circular scale the least count of the screw gauge is-"),
  opts("0.001 cm", "0.02 mm", "0.01 cm", "0.001 mm"),
  ["A"],
  p(r"Pitch \(= \frac{3}{6}\) mm \(= 0.5\) mm",
    r"Least count \(= \frac{0.5}{50}\) mm",
    r"\(= 0.001\) cm"))

q(2, "Dual Nature of Radiation and Matter",
  p(r"Radiation, with wavelength 6561 Å falls on a metal surface to produce photoelectrons. The electrons are made to a uniform magnetic field of \(3 \times 10^{-4}\) T. If the radius of the largest circular path followed by the electrons is 10 mm, the work function of the metal is close to-"),
  opts("0.8 eV", "1.6 eV", "1.1 eV", "1.8 eV"),
  ["C"],
  p(r"\(h\nu - \phi = kE_{max}\) ; \(h\nu = \frac{12400}{6561} = 1.9\) eV",
    r"\(r = \frac{mv}{qB}\) ; \(p = mv = rqB\)",
    r"\(kE_{max} = \frac{p^2}{2m} = \frac{q^2r^2B^2}{2m}\) J \(= \frac{(1.6\times10^{-19})^2(10\times10^{-3})^2\times(3\times10^{-4})^2}{2\times9\times10^{-31}\times1.6\times10^{-19}}\) eV",
    r"\(\approx 0.8\) eV",
    r"\(\phi = h\nu - kE_{max} = 1.9 - 0.8 = 1.1\) eV"))

q(3, "Current Electricity",
  p("In the given circuit diagram, a wire is joining points B and D. The current in this wire is-",
    img(3, 1, (440, 1090, 780, 1335), "circuit: a 1 ohm resistor from A to B, a 2 ohm resistor from B to C, a 4 ohm resistor from A to D and a 3 ohm resistor from D to C; a wire joins B and D; a 20 V battery is connected between A and C")),
  opts("4 A", "0.4 A", "2 A", "zero"),
  ["C"],
  p(img(3, 2, (180, 140, 525, 380), "the same circuit with currents marked: 5I enters at A and splits into 4I through the 1 ohm resistor and I through the 4 ohm resistor; 3I flows through the 2 ohm resistor and 2I through the 3 ohm resistor; the current in the wire from B to D is I; the battery is 20 V"),
    r"\(20 - 4I - 6I = 0 \Rightarrow I = 2\) A"))

at(2)

q(4, "Work, Energy and Power",
  p(r"Two particals of equal mass m have respective initial velocities \(u\hat{i}\) and \(u\left(\frac{\hat{i}+\hat{j}}{2}\right)\). They collide completely inelastically. The energy lost in the process is-"),
  opts(r"\(\frac{3}{4}mu^2\)", r"\(\frac{1}{8}mu^2\)", r"\(\frac{1}{3}mu^2\)", r"\(\sqrt{\frac{2}{3}}\,mu^2\)"),
  ["B"],
  p(r"\(mu\hat{i} + m\left(\frac{u}{2}\hat{i} + \frac{u}{2}\hat{j}\right) = 2m\vec{v}\)",
    r"\(\vec{v} = \frac{3u}{4}\hat{i} + \frac{u}{4}\hat{j}\)",
    r"\(|\vec{v}|^2 = \frac{10u^2}{16}\)",
    r"\(\Delta KE = KE_f - KE_i\)",
    r"\(= \frac{1}{2}2m \times \frac{10u^2}{16} - \frac{1}{2}mu^2 - \frac{1}{2}m\frac{u^2}{2}\)",
    r"\(\Delta KE = \frac{-mu^2}{8}\)"))

q(5, "Moving Charges and Magnetism",
  p(r"A charged particle of mass 'm' and charge 'q' moving under the influence of uniform electric field \(E\hat{i}\) and a uniform magnetic field \(B\hat{k}\) follows a trajectory from point P to Q as shown in figure. The velocities at P and Q are respectively, \(v\hat{i}\) and \(-2v\hat{j}\). Then which of the following statements (A, B, C, D) are the correct ? (Trajectory shown in schematic and not to scale)",
    img(5, 2, (480, 1090, 760, 1370), "x-y axes with origin O; P is on the y axis at height a and Q is on the x axis at distance 2a; the particle moves from P with velocity v along +x, curves down and reaches Q moving along -y with speed 2v; the electric field E is marked at the top right and B is out of the page", level=235),
    r"(A) \(E = \frac{3}{4}\left(\frac{mv^2}{qa}\right)\)",
    r"(B) Rate of work done by the electric field at P is \(\frac{3}{4}\left(\frac{mv^3}{a}\right)\)",
    "(C) Rate of work done by both the fields at Q is zero",
    "(D) The difference between the magnitude of angular momentum of the particle at P and Q is 2 mav."),
  opts("B, C, D", "A, B, C", "A, B, C, D", "A, C, D"),
  ["B"],
  p("Work done by magnetic force = zero",
    "Thus",
    r"\(\Delta KE\) = Work done by electric field",
    r"\(\frac{1}{2}m(2v)^2 - \frac{1}{2}mv^2 = qE \times 2a\)",
    r"\(\Rightarrow E = \frac{3}{4}\frac{mv^2}{qa}\)",
    r"Rate of work done by electric field at p \(= qEv = \frac{3}{4}\frac{mv^3}{a}\)",
    r"Rate of work done by magnetic field at any point is zero since force \(\perp\) velocity, at Q \(\vec{E}\) is perpendicular to velocity thus rate of work done by it is zero."))

at(3)

q(6, "Gravitation",
  p(r"A body A of mass m is moving in a circular orbit of radius R about a planet. Another body B of mass \(\frac{m}{2}\) collides with A with a velocity which is half \(\left(\frac{\vec{v}}{2}\right)\) the instantaneous velocity \(\vec{v}\) of A. The collision is completely inelastic. Then, the combined body-"),
  opts("starts moving in an elliptical orbit around the planet", "continues to move in a circular orbit",
       "falls vertically downwards towards the planet", "escapes from the planet's gravitational field"),
  ["A"],
  p("Orbital speed for orbital of A is v",
    "After collision",
    r"\(mv + \frac{m}{2} \times \frac{v}{2} = \frac{3m}{2}v'\) ; \(v' = \frac{5}{6}v\)",
    r"\(\Rightarrow v' \lt v \Rightarrow\) path will be elliptical with center of earth at the near focus."))

at(4)

q(7, "Units and Measurement",
  p(r"A quantity f is given by \(f = \sqrt{\frac{hc^5}{G}}\) where c is speed of light, G universal gravitational constant of light and h is the Planck's constant. Dimension of f is that of-"),
  opts("area", "volume", "momentum", "energy"),
  ["D"],
  p(r"\(f = \sqrt{\frac{hc^2}{G}}\)",
    r"\([h] = [M^1L^2T^{-1}]\)",
    r"\([c] = [L^1T^{-1}]\)",
    r"\([G] = [M^{-1}L^3T^{-2}]\)",
    r"\([f] = \sqrt{\frac{[M^1L^2T^{-1}][L^5T^{-5}]}{[M^{-1}L^3T^{-2}]}} = [M^1L^2T^{-2}]\)",
    "[f] is equal to dimension of energy."))

q(8, "Moving Charges and Magnetism",
  p(r"A long, straight wire of radius a carries a current distributed uniformly over its cross-section. The ratio of the magnetic fields due to wire at distance \(\frac{a}{3}\) and 2a, respectively from the axis of the wire is-"),
  opts(r"\(\frac{1}{2}\)", "2", r"\(\frac{2}{3}\)", r"\(\frac{3}{2}\)"),
  ["C"],
  p(img(8, 4, (180, 730, 400, 950), "a long cylindrical wire with its axis dashed vertically; point P is at distance a/3 from the axis inside the wire and point Q is at distance 2a from the axis outside it"),
    "Let current density be J.",
    "For point P",
    r"\(\oint \vec{B}\cdot d\vec{\ell} = \mu_0 i\)",
    r"\(B_P 2\pi\frac{a}{3} = \mu_0 J\pi\frac{a^2}{9}\)",
    "For point Q",
    r"\(B_Q 2\pi(2a) = \mu_0 J\pi a^2\)",
    r"\(\frac{B_P\, 2\pi\frac{a}{3}}{B_Q\, 4\pi a} = \frac{\mu_0 J\pi\frac{a^2}{9}}{\mu_0 J\pi a^2}\)",
    r"\(\Rightarrow \frac{B_P}{B_Q} = \frac{2}{3}\)"))

at(5)

q(9, "Electric Charges and Fields",
  p(r"An electric dipole of moment \(\vec{p} = (-\hat{i} - 3\hat{j} + 2\hat{k}) \times 10^{-29}\) C.m is at the origin (0, 0, 0). The electric field due to this dipole at \(\vec{r} = +\hat{i} + 3\hat{j} + 5\hat{k}\) (note that \(\vec{r}\cdot\vec{p} = 0\) is parallel to-"),
  opts(r"\((+\hat{i} + 3\hat{j} - 2\hat{k})\)", r"\((+\hat{i} - 3\hat{j} - 2\hat{k})\)",
       r"\((-\hat{i} - 3\hat{j} + 2\hat{k})\)", r"\((-\hat{i} + 3\hat{j} - 2\hat{k})\)"),
  ["A"],
  p(r"Since \(\vec{r}\cdot\vec{p} = 0\)",
    r"\(\Rightarrow\) it is equatorial position",
    r"\(\Rightarrow \vec{E}\) will be antiparallel to \(\vec{p}\)"))

q(10, "Dual Nature of Radiation and Matter",
  p(r"A particle moving with kinetic energy E has de Broglie wavelength \(\lambda\). If energy \(\Delta E\) is added to its energy, the wavelength become \(\lambda/2\). Value of \(\Delta E\), is-"),
  opts("3E", "E", "4E", "2E"),
  ["A"],
  p(r"\(\lambda = \frac{h}{\sqrt{2mE}}\)",
    r"\(\lambda' = \frac{h}{\sqrt{2mE'}}\)",
    r"\(\lambda' = \frac{\lambda}{2} \Rightarrow E' = 4E\)",
    r"\(\Delta E = 4E - E = 3E\)"))

q(11, "Wave Optics",
  p(r"The aperture diameter of a telescope is 5 m. The separation between the moon and the earth is \(4 \times 10^5\) km. With light of wavelength of 5500 Å, the minimum separation between objects on the surface of moon, so that they are just resolved, is close to-"),
  opts("20 m", "200 m", "60 m", "600 m"),
  ["C"],
  p(r"\(\theta = 1.22\frac{\lambda}{a}\)",
    r"\(d_{min} = \theta D\)",
    r"\(= \frac{1.22\lambda D}{a}\)",
    r"\(\lambda = 5500 \times 10^{-10}\)",
    r"\(D = 4 \times 10^8\) m",
    "a = 5m",
    r"\(d_{min} = \frac{1.22\times5500\times10^{-10}\times4\times10^8}{5} = 53.6\) m",
    "Correct answer = 60 m"))

at(6)

q(12, "System of Particles and Rotational Motion",
  p(r"Three solid spheres each of mass m and diameter d are struck together such that the lines connecting the centres form an equilateral triangle of side of length d. The ratio \(I_0/I_A\) of moment of inertia \(I_0\) of the system about an axis passing the centroid and about center of any of the spheres \(I_A\) and perpendicular to the plane of the triangle is-",
    img(12, 6, (490, 220, 730, 390), "three touching solid spheres with centres A, B and C forming an equilateral triangle of side d; the centroid O of the triangle is marked, and the diameter d of a sphere is shown at the right", level=215)),
  opts(r"\(\frac{13}{15}\)", r"\(\frac{15}{13}\)", r"\(\frac{23}{13}\)", r"\(\frac{13}{23}\)"),
  ["D"],
  p(img(12, 6, (180, 500, 480, 735), "the three spheres A, B and C with their centres joined by dashed lines forming a triangle, the centroid O inside it, and the diameter d marked"),
    r"Distance ; \(AB = d\)",
    r"\(OA = \frac{d}{\sqrt{3}}\)",
    r"\(I_0 = 3\left[\frac{2}{5}m\left(\frac{d}{2}\right)^2 + m\left(\frac{d}{\sqrt{3}}\right)^2\right] = \frac{13\,md^2}{10}\)",
    r"\(I_A = \frac{2m}{5}\left(\frac{d}{2}\right)^2 + 2\left[\frac{2}{5}m\left(\frac{d}{2}\right)^2 + m(d)^2\right] = \frac{23\,md^2}{10}\)",
    r"\(\frac{I_0}{I_A} = \frac{13}{23}\)"))

q(13, "Kinetic Theory",
  p(r"Consider two identical diatomic gases A and B at some temperature T. Molecules of the gas A are rigid, and have a mass m. Molecules of the gas B have an additional vibrational mode, and have a mass \(\frac{m}{4}\). The ratio of the specific heats (\(C_V^A\) and \(C_V^B\)) of gas A and B, respectively is-"),
  opts("5 : 9", "7 : 9", "3 : 5", "5 : 7"),
  ["D"],
  p(r"\(f_A = 5\) &nbsp;&nbsp;&nbsp; \(f_B = 7\)",
    r"\(C_V^A = \frac{5R}{2}\) &nbsp;&nbsp;&nbsp; \(C_V^B = \frac{7R}{2}\)",
    r"Ratio \(= \frac{5}{7}\)"))

at(7)

q(14, "Ray Optics and Optical Instruments",
  p(r"A vessel of depth 2h is half filled with a liquid of refractive index \(2\sqrt{2}\) and the upper half with another liquid of refractive index \(\sqrt{2}\). The liquids are immiscible. The apparent depth of the inner surface of the bottom of vessel will be-"),
  opts(r"\(\frac{3}{4}h\sqrt{2}\)", r"\(\frac{h}{2(\sqrt{2}+1)}\)", r"\(\frac{h}{3\sqrt{2}}\)", r"\(\frac{h}{\sqrt{2}}\)"),
  ["A"],
  p(img(14, 7, (180, 300, 530, 530), "a vessel with two liquid layers each of depth h: the upper layer has refractive index root 2 and the lower layer has refractive index 2 root 2; an eye is shown above the vessel"),
    r"\(d = \frac{h}{2\sqrt{2}} + \frac{h}{\sqrt{2}} = \frac{3h}{2\sqrt{2}}\)",
    r"\(d = \frac{3\sqrt{2}\,h}{4}\)"))

q(15, "Thermodynamics",
  p(r"Which of the following is an equivalent cyclic process corresponding to the thermodynamics cyclic given in the figure ? Where, \(1 \rightarrow 2\) is adiabatic. (Graphs are schematic and are not to scale)",
    img(15, 7, (500, 735, 720, 912), "P-V diagram of a cycle: from 1 at high pressure the gas expands adiabatically along a curve to 2, then goes from 2 to 3 at constant pressure with volume decreasing, then from 3 back up to 1 at constant volume")),
  opts(img(15, 7, (230, 920, 430, 1076), "V-T diagram: a triangle with 3 and 1 on the T axis side and 2 at the top; 3 to 1 is a horizontal line (constant V) with T increasing, 1 to 2 rises as a straight line to the left, and 2 to 3 falls as a straight line to the left"),
       img(15, 7, (735, 920, 925, 1075), "V-T diagram: from 1 a curve goes up and to the left to 2, then 2 goes horizontally left to 3 at the same volume, and 3 returns to 1 along a curve below"),
       img(15, 7, (225, 1080, 430, 1250), "V-T diagram: from 3 a horizontal line goes right to 1, then a curve rises from 1 up and to the left to 2 at the top left, and 2 drops back down to 3"),
       img(15, 7, (735, 1090, 930, 1250), "V-T diagram: from 3 a horizontal line goes right to 1, then a curve rises from 1 up and to the left to the apex 2, and a straight line goes from 2 down to 3")),
  ["D"],
  p(r"For process \(1 \rightarrow 2\) &nbsp;&nbsp; \(TV^{\gamma-1} = \) const.",
    r"For process \(2 \rightarrow 3\) &nbsp;&nbsp; \(\frac{V}{T} = \) const.",
    r"For process \(3 \rightarrow 1\) &nbsp;&nbsp; \(V = \) const.",
    "Thus correct ans. is option 4"))

at(8)

q(16, "Work, Energy and Power",
  p(r"Consider a force \(\vec{F} = -x\hat{i} + y\hat{j}\). The work done by this force in moving a particle from point A(1, 0) to B(0, 1) along the line segment is (all quantities are in SI units)",
    img(16, 8, (510, 195, 720, 385), "x-y axes with origin (0, 0); point B (0, 1) on the y axis and point A (1, 0) on the x axis, joined by a straight line segment with an arrow pointing from A towards B")),
  opts("2", "1", r"\(\frac{1}{2}\)", r"\(\frac{3}{2}\)"),
  ["B"],
  p(r"\(\vec{F} = -x\hat{i} + y\hat{j}\)",
    r"\(W = \int \vec{F}\cdot d\vec{r} = \int_1^0 -x\,dx + \int_0^1 y\,dy\)",
    r"\(= \frac{1}{2} + \frac{1}{2}\)",
    r"\(W = 1\) J"))

q(17, "Electric Charges and Fields",
  p(r"Consider a sphere of radius R which carries a uniform charge density \(\rho\). If a sphere of radius \(\frac{R}{2}\) is carved out of it, as shown, the ratio \(\frac{|\vec{E}_A|}{|\vec{E}_B|}\) of magnitude of electric field \(\vec{E}_A\) and \(\vec{E}_B\), respectively, at points A and B due to the remaining portion is-",
    img(17, 8, (505, 975, 725, 1240), "a sphere of radius R with a smaller spherical cavity of radius R/2 carved out of its upper part so that the cavity touches the top of the sphere; the vertical dashed line passes through the centres, A is at the bottom of the cavity (the centre of the large sphere) and B is at the bottom of the large sphere")),
  opts(r"\(\frac{17}{54}\)", r"\(\frac{18}{54}\)", r"\(\frac{18}{34}\)", r"\(\frac{21}{34}\)"),
  ["C"],
  p(r"\(E_A = \frac{\rho R/2}{3\varepsilon_0} = \frac{\rho R}{6\varepsilon_0}\)",
    r"\(E_B = \frac{E\left(\rho\frac{4}{3}\pi R^3\right)}{R^2} - \frac{k\left(\rho\frac{4}{3}\pi\frac{R^3}{8}\right)}{\left(\frac{3R}{2}\right)^2} = \frac{17\rho R}{54\varepsilon_0}\)",
    r"\(\frac{E_A}{E_B} = \frac{\rho R/6\varepsilon_0}{\frac{17}{54}\frac{\rho R}{\varepsilon_0}} = \frac{9}{17}\)",
    r"Correct ans. is \(\frac{18}{34}\)"))

at(9)

q(18, "Waves",
  p(r"Three harmonic waves having equal frequency \(\nu\) and same intensity \(I_0\), have phase angles, 0, \(\frac{\pi}{4}\) and \(-\frac{\pi}{4}\) respectively. When they are superimposed the intensity of the resultant wave is close to-"),
  opts(r"\(3I_0\)", r"\(5.8I_0\)", r"\(I_0\)", r"\(0.2I_0\)"),
  ["B"],
  p(img(18, 9, (185, 520, 340, 680), "phasor diagram: three amplitude vectors A0 from a common point, one along the horizontal, one at pi/4 above it and one at pi/4 below it"),
    r"\(I_0 \propto A_0^2\)",
    "Resultant Amplitude",
    r"\(A = \sqrt{2}A_0 + A_0\)",
    r"\(I_0 \propto A^2\)",
    r"\(I_0 \propto (\sqrt{2}+1)^2A_0^2 \Rightarrow 5.8\,I_0\)"))

q(19, "Electromagnetic Waves",
  p(r"The electric fields of two plane electromagnetic plane waves in vacuum are given by",
    r"\(\vec{E}_1 = E_0\hat{j}\cos(\omega t - kx)\) and \(\vec{E}_2 = E_0\hat{k}\cos(\omega t - ky)\)",
    r"At t = 0, a particle of charge q is at origin with a velocity \(\vec{v} = 0.8c\hat{j}\) (c is the speed of light in vacuum). The instantaneous force experienced by the particle is-"),
  opts(r"\(E_0q(0.4\hat{i} - 3\hat{j} + 0.8\hat{k})\)", r"\(E_0q(-0.8\hat{i} + \hat{j} + \hat{k})\)",
       r"\(E_0q(0.8\hat{i} - \hat{j} + 0.4\hat{k})\)", r"\(E_0q(0.8\hat{i} + \hat{j} + 0.2\hat{k})\)"),
  ["D"],
  p(r"at \(x = 0,\ t = 0\)",
    r"\(\vec{E} = E_0\hat{j} + E_0\hat{k}\)",
    r"\(\vec{B} = \frac{E_0}{c}\hat{k} + \frac{E_0}{c}\hat{i}\) &nbsp;&nbsp; [Using \(B_0 = \frac{E_0}{c}\), \(\hat{E}\times\hat{B} = \hat{c}\)]",
    r"\(\vec{F} = q[\vec{E} + (\vec{v}\times\vec{B})]\)",
    r"\(\vec{F} = qE_0[0.8\hat{i} + \hat{j} + 0.2\hat{k}]\)"))

at(10)

q(20, "Mechanical Properties of Fluids",
  p(r"Water flows in a horizontal tube (see figure). The pressure of water changes by 700 \(\text{Nm}^{-2}\) between A and B where the area of cross section are 40 \(\text{cm}^2\) and 20 \(\text{cm}^2\), respectively. Find the rate of flow of water through the tube. (density of water = 1000 \(\text{kgm}^{-3}\))",
    img(20, 10, (470, 205, 745, 360), "a horizontal tube of water that narrows in the middle; A is a point in the wide part on the left and B a point in the narrow part")),
  opts(r"1810 \(\text{cm}^3\)/s", r"2720 \(\text{cm}^3\)/s", r"3020 \(\text{cm}^3\)/s", r"2420 \(\text{cm}^3\)/s"),
  ["B"],
  p(r"\(P_A + \frac{1}{2}\rho V_A^2 = P_B + \frac{1}{2}\rho V_B^2\) &nbsp;&nbsp; \(\{h_A = h_B\}\)",
    r"\(P_A - P_B = \frac{1}{2}\rho\left[V_B^2 - V_A^2\right]\) ; \(A_1V_1 = A_2V_2 \Rightarrow 2V_A = V_B\)",
    r"\(700 = \frac{1}{2}\times10^3\left[3V_A^2\right]\)",
    r"\(V_A^2 = \frac{14}{30} \Rightarrow V_A = \sqrt{\frac{14}{30}}\)",
    r"Flow rate \(= AV_A = 40\times10^{-4}\times\sqrt{\frac{14}{30}} \approx 2720\ \text{cm}^3/\text{s}\)"))

q(21, "Motion in a Straight Line",
  p(r"The distance x covered by a particle in one dimensional motion varies with time t as \(x^2 = at^2 + 2bt + c\). If the acceleration of the particle depends on x as \(x^{-n}\), where n is an integer, the value of n is ________"),
  [],
  {"value": 3, "tolerance": 0},
  p(r"\(x^2 = at^2 + 2bt + c\) ..... (i)",
    r"\(2xv = 2at + 2b\) .... (ii)",
    r"\(\Rightarrow v = \frac{at + b}{x}\)",
    "differentiating (ii) w.r.t. time",
    r"\(v + x\,a' = a\)",
    r"\(a' = \frac{a - v^2}{x}\)",
    r"\(a' = \frac{a - \frac{(at+b)^2}{x^2}}{x}\)",
    r"\(a' \propto \frac{1}{x^3}\)",
    "n = 3"))

at(11)

q(22, "Mechanical Properties of Solids",
  p(r"A body of mass m = 10 kg is attached to one end of a wire of length 0.3 m. The maximum angular speed (in \(\text{rad s}^{-1}\)) with which it can be rotated about its other end in space station is (Breaking stress of wire = \(4.8 \times 10^7\ \text{Nm}^{-2}\) and area of cross-section of the wire = \(10^{-2}\ \text{cm}^2\)) is-"),
  [],
  {"value": 4, "tolerance": 0},
  p(r"\(T = m\omega^2\ell\) ; \(\sigma = \frac{T}{A}\)",
    r"\(\sigma = \frac{m\omega^2\ell}{A}\)",
    r"\(\omega^2 = \frac{4.8\times10^7\times10^{-2}\times10^{-4}}{10\times0.3}\)",
    r"\(\omega^2 = 16\)",
    r"\(\omega = 4\) rad/s"))

q(23, "Electromagnetic Induction",
  p("In a fluorescent lamp choke (a small transformer) 100 V of reverse voltage is produced with the choke current changes uniformly from 0.25 A to 0 in a duration of 0.025 ms. The self-inductance of the choke (in mH) is estimated to be _________"),
  [],
  {"value": 10, "tolerance": 0},
  p(r"\(L\frac{di}{dt} = V\)",
    r"\(L \times \frac{0.25}{0.025\times10^{-3}} = 100\)",
    r"\(\Rightarrow L = 10^{-2}\) H",
    r"\(\Rightarrow L = 10\) mH"))

q(24, "System of Particles and Rotational Motion",
  p(r"One end of a straight uniform 1 m long bar is pivoted on horizontal table. It is released from rest when it makes an angle \(30^\circ\) from the horizontal (see figure). Its angular speed when it hits the table is given as \(\sqrt{n}\ \text{s}^{-1}\), where n is an integer. The value of n is _________",
    img(24, 11, (280, 1050, 450, 1180), "a bar pivoted at a point on the edge of a horizontal table, inclined at 30 degrees above the horizontal, with an arrow showing it rotating downwards towards the table")),
  [],
  {"value": 15, "tolerance": 0},
  p(img(24, 11, (215, 1225, 445, 1350), "a bar of length 1 m pivoted at the left end, making an angle of 30 degrees with the horizontal"),
    "By energy conservation",
    r"\(mgh = \frac{1}{2}I\omega^2\)",
    r"\(mg\frac{1}{2}\sin 30^\circ = \frac{1}{2}\frac{m\ell}{3}\omega^2\)",
    r"\(\omega^2 = 15 \Rightarrow \omega = \sqrt{15}\) rad/sec.",
    "n = 15"))

at(12)

q(25, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p(r"Both the diodes used in the circuit shown are assumed to be ideal and have negligible resistance when these are forward biased. Built in potential in each diode is 0.7 V. For the input voltages shown in the figure, the voltage (in Volts) at point A is __________",
    img(25, 12, (465, 465, 760, 615), "circuit: a diode from the left input (Vin = 12.7 V) to point A, a second diode between point A and the right input (4 V) pointing towards A, and a resistor from A to the bottom wire joining the two inputs")),
  [],
  {"value": 12, "tolerance": 0},
  p(img(25, 12, (180, 650, 525, 825), "the circuit redrawn with the 12.7 V source on the left, the left diode drop of 0.7 V marked, the right diode, and a 10 kilo-ohm resistor between A and B"),
    r"\(V_A = 12.7 - 0.7\)",
    r"\(V_A = 12\) V"))

paper.save()
