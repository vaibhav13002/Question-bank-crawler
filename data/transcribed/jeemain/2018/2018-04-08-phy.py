"""8 Apr 2018 (offline), Physics (Q1-Q30), from Career Point's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2018-04-08-phy")
q, img, at = paper.q, paper.img, paper.at

at(1)

q(1, "Units and Measurement",
  p("The density of a material in the shape of a cube is determined by measuring three sides of the cube and its mass. If the relative errors in measuring the mass and length are respectively 1.5 % and 1%, the maximum error in determining the density is -"),
  opts("2.5 %", "3.5 %", "4.5 %", "6 %"),
  ["C"],
  p(r"\(\rho = \frac{m}{V}\)",
    r"\(\rho = \frac{m}{a^3}\)",
    r"\(\frac{d\rho}{\rho} = \frac{dm}{m} + \frac{3da}{a}\)",
    r"\(\% = 1.5 + 3 \times 1\)",
    r"\(= 4.5\ \%\)"))

at(2)

q(2, "Motion in a Straight Line",
  p("All the graphs below are intended to represent the same motion. One of them does it incorrectly. Pick it up -"),
  opts(img(2, 2, (215, 190, 470, 380), "graph of velocity against position: two mirror-image curves, one above and one below the position axis, starting at equal and opposite velocities on the velocity axis and meeting at a point on the position axis"),
       img(2, 2, (215, 395, 470, 585), "graph of distance against time: a curve starting at the origin, rising slowly, then steeply, then flattening out"),
       img(2, 2, (215, 600, 470, 790), "graph of position against time: a curve starting at the origin, rising to a maximum and falling back to zero"),
       img(2, 2, (215, 810, 470, 1000), "graph of velocity against time: a straight line starting at a positive velocity and falling with constant slope through zero to negative values")),
  ["B"],
  p(r"\(s = at - bt^2\) shows (3)",
    r"\(v = a - 2bt\) shows (4)",
    "(1) is also correct because velocity at middle is zero.",
    r"(2) \(\rightarrow\) incorrect."))

at(3)

q(3, "Laws of Motion",
  p(r"Two masses \(m_1 = 5\) kg and \(m_2 = 10\) kg, connected by an inextensible string over a frictionless pulley, are moving as shown in the figure. The coefficient of friction of horizontal surface is 0.15. The minimum weight \(m\) that should be put on top of \(m_2\) to stop the motion is -",
    img(3, 3, (470, 195, 800, 420), "mass m2 on a horizontal table with a block of mass m on top of it, joined by a string (tension T) over a pulley at the table edge to a hanging mass m1 (weight m1 g downward, tension T upward)")),
  opts("18.3 kg", "27.3 kg", "43.3 kg", "10.3 kg"),
  ["B"],
  p(r"\(m_1 g = \mu (m_2 + m)\)",
    r"\(5 = .15\,(10 + m)\)",
    r"\(\frac{500}{15} = 10 + m\)",
    r"\(m = \frac{350}{15} = 23.3\)",
    "so answer will be (2)."))

q(4, "Work, Energy and Power",
  p(r"A particle is moving in a circular path of radius \(a\) under the action of an attractive potential \(U = -\frac{k}{2r^2}\). Its total energy is -"),
  opts(r"\(-\frac{k}{4a^2}\)", r"\(\frac{k}{2a^2}\)", "zero", r"\(-\frac{3}{2}\frac{k}{a^2}\)"),
  ["C"],
  p(r"\(F = -\frac{dU}{dr} = -\frac{k}{2}(-2)\, r^{-2-1}\)",
    r"\(= \frac{k}{r^3}\)",
    r"\(\frac{k}{r^3} = \frac{mv^2}{r}\)",
    r"\(mv^2 = \frac{k}{r^2}\)",
    r"\(KE = K = \frac{k}{2r^2}\)",
    r"\(TE = \frac{-k}{2r^2} + \frac{k}{2r^2} = 0\)"))

at(4)

q(5, "Work, Energy and Power",
  p(r"In a collinear collision, a particle with an initial speed \(v_0\) strikes a stationary particle of the same mass. If the final total kinetic energy is 50 % grater than the original kinetic energy, the magnitude of the relative velocity between the two particles, after collision, is -"),
  opts(r"\(\frac{v_0}{4}\)", r"\(\sqrt{2}\,v_0\)", r"\(\frac{v_0}{2}\)", r"\(\frac{v_0}{\sqrt{2}}\)"),
  ["B"],
  p(r"\(mv_0 = mv_1 + mv_2\) ....(1)",
    "(momentum conservation)",
    r"\(KE_f = KE_i + 0.5\,KE_i\)",
    r"\(KE_f = 1.5\,KE_i\)",
    r"\(\frac{1}{2}m(v_1^2 + v_2^2) = \frac{1}{2}mv_0^2 \times 1.5\) ....(2)",
    r"From (1) \(v_1 + v_2 = v_0\)",
    r"From (2) \(v_1^2 + v_2^2 = 1.5\,v_0^2\)",
    r"\(v_1 - v_2 = \sqrt{(v_1 + v_2)^2 - 4v_1v_2}\)",
    r"\((v_1 + v_2)^2 = v_1^2 + v_2^2 + 2v_1v_2\)",
    r"\(v_0^2 = 1.5\,v_0^2 + 2v_1v_2\)",
    r"\(2v_1v_2 = -0.5\,v_0^2\)",
    r"\(v_1 - v_2 = \sqrt{v_0^2 - 2(-0.5v_0^2)}\)",
    r"\(= \sqrt{2}\,v_0\)"))

at(5)

q(6, "System of Particles and Rotational Motion",
  p(r"Seven identical circular planar disks, each of mass \(M\) and radius \(R\) are welded symmetrically as shown. The moment of inertia of the arrangement about the axis normal to the plane and passing through the point \(P\) is -",
    img(6, 5, (510, 215, 745, 445), "seven identical circular disks welded together: one central disk with centre O and six disks around it in a hexagon; a dashed line runs from O through the centre of one outer disk to the point P on its rim")),
  opts(r"\(\frac{19}{2}MR^2\)", r"\(\frac{55}{2}MR^2\)", r"\(\frac{73}{2}MR^2\)", r"\(\frac{181}{2}MR^2\)"),
  ["D"],
  p(r"\(I_{about\ O} = \frac{MR^2}{2} + \left[\frac{MR^2}{2} + M\,4R^2\right] \times 6\)",
    r"\(= \frac{MR^2}{2} + \frac{9MR^2}{2} \times 6\)",
    r"\(= \frac{55}{2}MR^2\)",
    r"\(I_{about\ P} = \frac{55MR^2}{2} + 7M\,(9R^2)\)",
    r"\(= \left(\frac{55 + 63 \times 2}{2}\right)MR^2\)",
    r"\(= \frac{181MR^2}{2}\)"))

at(6)

q(7, "System of Particles and Rotational Motion",
  p(r"From a uniform circular disc of radius \(R\) and mass \(9M\), a small disc of radius \(\frac{R}{3}\) is removed as shown in the figure. The moment of inertia of the remaining disc about an axis perpendicular to the plane of the disc and passing through centre of disc is -",
    img(7, 6, (530, 225, 730, 420), "a circular disc of radius R with its centre at the crossing of two axes; a small circular hole of radius R/3 is cut near the top, its centre at distance 2R/3 above the centre of the disc")),
  opts(r"\(4\,MR^2\)", r"\(\frac{40}{9}MR^2\)", r"\(10\,MR^2\)", r"\(\frac{37}{9}MR^2\)"),
  ["A"],
  p(r"\(I_{at\ centre} = I_{big\ disc} - I_{small\ disc}\)",
    r"\(= \frac{9MR^2}{2} - \left[M\left(\frac{R}{3}\right)^2\frac{1}{2} + M\left(\frac{2R}{3}\right)^2\right]\)",
    r"\(= \frac{9MR^2}{2} - \left[\frac{MR^2}{18} + \frac{M \times 4R^2}{9}\right]\)",
    r"\(= \frac{9MR^2}{2} - \frac{MR^2}{2}\)",
    r"\(= 4\,MR^2\)"))

q(8, "Gravitation",
  p(r"A particle is moving with a uniform speed in a circular orbit of radius \(R\) in a central force inversely proportional to the \(n^{\text{th}}\) power of \(R\). If the period of rotation of the particle is \(T\), then -"),
  opts(r"\(T \propto R^{3/2}\) for any \(n\)", r"\(T \propto R^{\frac{n}{2}+1}\)", r"\(T \propto R^{(n+1)/2}\)", r"\(T \propto R^{n/2}\)"),
  ["C"],
  p(r"\(F \propto \frac{1}{R^n}\)",
    r"\(F = \frac{C}{R^n}\)",
    r"\(\frac{mv^2}{R} = \frac{C}{R^n}\)",
    r"\(v^2 = \frac{C}{m}R^{1-n}\)",
    r"\(v = \sqrt{\frac{C}{m}}\,R^{\frac{1-n}{2}}\)",
    r"\(T = \frac{2\pi R}{v}\)",
    r"\(T = \frac{2\pi R}{\sqrt{\frac{C}{m}}\,R^{\frac{1-n}{2}}}\)",
    r"\(T \propto R^{1 - \frac{(1-n)}{2}}\)",
    r"\(\propto R^{\frac{2-1+n}{2}}\)",
    r"\(\propto R^{\frac{n+1}{2}}\)"))

at(7)

q(9, "Mechanical Properties of Solids",
  p(r"A solid sphere of radius \(r\) made of a soft material of bulk modulus \(K\) is surrounded by a liquid in a cylindrical container. A massless piston of area \(a\) floats on the surface of the liquid, covering entire cross section of cylindrical container. When a mass \(m\) is placed on the surface of the piston to compress the liquid, the fractional decrement in the radius of the sphere, \(\left(\frac{dr}{r}\right)\), is -"),
  opts(r"\(\frac{Ka}{mg}\)", r"\(\frac{Ka}{3mg}\)", r"\(\frac{mg}{3Ka}\)", r"\(\frac{mg}{Ka}\)"),
  ["C"],
  p(r"Increase in pressure \(= \frac{mg}{Area} = \frac{mg}{a}\)",
    r"\(B = -\frac{dP}{\frac{dV}{V}}\)",
    r"\(\frac{dV}{V} = -\frac{dP}{B}\)",
    r"\(\frac{dV}{V} = -\frac{mg}{Ka}\)",
    r"\(v = \frac{4}{3}\pi R^3\)",
    r"\(\frac{dV}{V} = \frac{3dR}{R}\)",
    r"\(3\,\frac{dR}{R} = -\frac{mg}{Ka}\)",
    r"\(\left|\frac{dR}{R}\right| = \frac{mg}{3Ka}\)"))

at(8)

q(10, "Thermodynamics",
  p(r"Two moles of an ideal monoatomic gas occupies a volume \(V\) at \(27^\circ\)C. The gas expands adiabatically to a volume \(2V\). Calculate (a) the final temperature of the gas and (b) change in its internal energy -"),
  opts("(a) 189 K (b) 2.7 kJ", "(a) 195 K (b) – 2.7 kJ", "(a) 189 K (b) –2.7 kJ", "(a) 195 K (b) 2.7 kJ"),
  ["C"],
  p(r"\(T_i = 273 + 27 = 300\)",
    r"\(PV^\gamma = C\)",
    r"\(TV^{\gamma-1} = C\)",
    r"\(300\,V^{\gamma-1} = T(2V)^{\gamma-1}\)",
    r"\(T = \frac{300}{2^{\gamma-1}}\)",
    r"\(\gamma = 1 + \frac{2}{3}\)",
    r"\(T = \frac{300}{2^{2/3}} = \frac{300}{4^{1/3}}\)",
    r"\(T = 189\ K\)",
    r"\(\Delta U = \frac{f}{2}nR\Delta T\)",
    r"\(= \frac{3}{2} \times 2 \times 8.314\,(189 - 300)\)",
    r"\(= -2.7\ \text{kJ}\)"))

at(9)

q(11, "Kinetic Theory",
  p(r"The mass of a hydrogen molecule is \(3.32 \times 10^{-27}\) kg. If \(10^{23}\) hydrogen molecules strike, per second, a fixed wall of area \(2\ \text{cm}^2\) at an angle of \(45^\circ\) to the normal, and rebound elastically with a speed of \(10^3\) m/s, then the pressure on the wall is nearly :"),
  opts(r"\(2.35 \times 10^3\ \text{N/m}^2\)", r"\(4.70 \times 10^3\ \text{N/m}^2\)", r"\(2.35 \times 10^2\ \text{N/m}^2\)", r"\(4.70 \times 10^2\ \text{N/m}^2\)"),
  ["A"],
  p(img(11, 9, (545, 755, 700, 945), "a molecule with speed v strikes a vertical wall at an angle of 45 degrees to the horizontal normal (dashed) and rebounds with speed v at the same angle on the other side of the normal"),
    r"\(\Delta p\) of one particle \(= mv\cos 45^\circ \times 2\)",
    r"Force \(= \dot{N}\Delta p\)",
    r"\(= 10^{23} \times \frac{mv}{\sqrt{2}} \times 2\)",
    r"\(= 10^{23}\, mv\sqrt{2}\)",
    r"Pressure \(= \frac{10^{23} \times 3.32 \times 10^{-27} \times 10^3\sqrt{2}}{2 \times 10^{-4}}\)",
    r"\(= \frac{10^{23} \times 3.32 \times \sqrt{2}}{2}\)",
    r"\(= \frac{10^3 \times 4.7}{2}\)",
    r"\(= 2.35 \times 10^3\ \text{N/m}^2\)"))

at(10)

q(12, "Oscillations",
  p(r"A silver atom in a solid oscillates in simple harmonic motion in some direction with a frequency of \(10^{12}\)/sec. What is the force constant of the bonds connecting one atom with the other ? ( Mole wt. of silver = 108 and Avogadro number = \(6.02 \times 10^{23}\) gm mole\(^{-1}\))"),
  opts("6.4 N/m", "7.1 N/m", "2.2 N/m", "5.5 N/m"),
  ["B"],
  p(img(12, 10, (180, 515, 365, 570), "two equal masses m joined by a spring of force constant k"),
    r"\(T = 2\pi\sqrt{\frac{\mu}{k}}\)",
    r"\(T = 2\pi\sqrt{\frac{m}{2k}}\)",
    r"\(\frac{1}{10^{12}} = 2 \times 3.14\sqrt{\frac{108}{6.02 \times 10^{23}\,k \times 1000}}\)",
    r"\(\frac{1}{10^{24}} = \frac{4 \times (3.14)^2 \times 108}{6.02 \times 10^{23}\,k \times 1000}\)",
    r"\(k = \frac{4 \times (3.14)^2 \times 108 \times 10}{6.02 \times 1000}\)",
    r"\(k = 7.1\ \text{N/m}\)"))

q(13, "Waves",
  p(r"A granite rod of 60 cm length is clamped at its middle point and is set into longitudinal vibrations. The density of granite is \(2.7 \times 10^3\ \text{kg/m}^3\) and its Young's modules is \(9.27 \times 10^{10}\) Pa. What will be the fundamental frequency of the longitudinal vibrations ?"),
  opts("5 kHz", "2.5 kHz", "10 kHz", "7.5 kHz"),
  ["A"],
  p(img(13, 11, (180, 135, 410, 240), "a horizontal rod clamped at its middle point, vibrating longitudinally with a node at the clamp and antinodes at the ends; the distance from the clamp to an end is marked lambda/4"),
    r"\(\frac{\lambda}{4} = 0.3\)",
    r"\(\lambda = 1.2\ \text{m}\)",
    r"\(v = n\lambda\)",
    r"\(n = \frac{v}{\lambda} = \frac{1}{1.2}\sqrt{\frac{Y}{d}}\)",
    r"\(= \frac{1}{1.2}\sqrt{\frac{9.27 \times 10^{10}}{2.7 \times 10^{3}}} = 4.8\ \text{kHz} \approx 5\ \text{kHz}\)"))

at(11)

q(14, "Electrostatic Potential and Capacitance",
  p(r"Three concentric metal shells A, B and C of respective radii \(a\), \(b\) and \(c\) (\(a \lt b \lt c\)) have surface charge densities \(+\sigma\), \(-\sigma\) and \(+\sigma\) respectively. The potential of shell B is :"),
  opts(r"\(\frac{\sigma}{\varepsilon_0}\left[\frac{a^2 - b^2}{a} + c\right]\)", r"\(\frac{\sigma}{\varepsilon_0}\left[\frac{a^2 - b^2}{b} + c\right]\)",
       r"\(\frac{\sigma}{\varepsilon_0}\left[\frac{b^2 - c^2}{b} + a\right]\)", r"\(\frac{\sigma}{\varepsilon_0}\left[\frac{b^2 - c^2}{c} + a\right]\)"),
  ["B"],
  p(img(14, 11, (520, 985, 790, 1205), "three concentric circles: shell A of radius a innermost, shell B of radius b, shell C of radius c outermost, with radius arrows marked a, b and c and the charges 4 sigma pi a squared on A, minus 4 sigma pi b squared on B and 4 sigma pi c squared on C"),
    r"\(V_B = \frac{kq_A}{b} + \frac{kq_B}{b} + \frac{kq_C}{c}\)",
    r"\(= \frac{1}{4\pi\varepsilon_0}\frac{\sigma \cdot 4\pi a^2}{b} + \frac{1}{4\pi\varepsilon_0}\frac{(-\sigma)4\pi b^2}{b} + \frac{1}{4\pi\varepsilon_0}\frac{\sigma \times 4\pi c^2}{c}\)",
    r"\(= \frac{\sigma}{\varepsilon_0}\left(\frac{a^2 - b^2}{b} + c\right)\)"))

at(12)

q(15, "Electrostatic Potential and Capacitance",
  p(r"A parallel plate capacitor of capacitance 90 pF is connected to a battery of emf 20 V. If a dielectric material of dielectric constant \(K = \frac{5}{3}\) is inserted between the plates, the magnitude of the induced charge will be :"),
  opts("1.2 n C", "0.3 n C", "2.4 n C", "0.9 n C"),
  ["A"],
  p(r"\(q_{induced} = q\left[1 - \frac{1}{K}\right]\)",
    r"Where \(q = KCV = KCV\)",
    r"\(q = \frac{5}{3} \times 90 \times 10^{-9} \times 20\)",
    r"\(q = 3000 \times 10^{-9}\)",
    r"\(q_{induced} = q\left[1 - \frac{1}{5} \times 3\right]\)",
    r"\(= \frac{q \times 2}{5}\)",
    r"\(= 3 \times 10^{-6} \times \frac{2}{5}\)",
    r"\(= 1.2\ \text{n C}\)"),
  note="The working in the source misplaces powers of ten (90 pF written as 90 x 10^-9 F, giving 3 x 10^-6 C); it is printed as is. The answer, 1.2 nC, is correct.")

q(16, "Alternating Current",
  p("In an a.c. circuit, the instantaneous e.m.f. and current are given by",
    r"\(e = 100\sin 30t\)",
    r"\(i = 20\sin\left(30t - \frac{\pi}{4}\right)\)",
    "In one cycle of a.c., the average power consumed by the circuit and the wattless current are, respectively :"),
  opts("50, 10", r"\(\frac{1000}{\sqrt{2}}\), 10", r"\(\frac{50}{\sqrt{2}}\), 0", "50, 0"),
  ["B"],
  p(r"\(e = 100\sin 30t\)",
    r"\(i = 20\sin\left(30t - \frac{\pi}{4}\right)\)",
    r"\(P = \frac{e_0 i_0\cos\phi}{2}\)",
    r"\(= \frac{100 \times 20}{2} \times \cos\frac{\pi}{4}\)",
    r"\(P = \frac{1000}{\sqrt{2}}\ \text{watt}\)",
    "Wattless current",
    r"\(I = \frac{I_0\sin\phi}{\sqrt{2}}\)",
    r"\(= \frac{20}{2} = 10\ \text{A}\)"))

at(13)

q(17, "Current Electricity",
  p(r"Two batteries with e.m.f. 12 V and 13 V are connected in parallel across a load resistor of 10 \(\Omega\). The internal resistances of the two batteries are 1 \(\Omega\) and 2 \(\Omega\) respectively. The voltage across the load lies between :"),
  opts("11.6 V and 11.7 V", "11.5 V and 11.6 V", "11.4 V and 11.5 V", "11.7 V and 11.8 V"),
  ["B"],
  p(img(17, 13, (180, 880, 350, 1125), "three parallel branches: a 12 V battery in series with 1 ohm, a 13 V battery in series with 2 ohm, and a 10 ohm load resistor, with the common lower node at 0 V"),
    r"\(V_{Load} = \frac{\frac{12}{1} + \frac{13}{2}}{\frac{1}{1} + \frac{1}{2} + \frac{1}{10}}\)",
    r"\(= \frac{\frac{37}{2}}{\frac{10 + 5 + 1}{10}} = \frac{37}{2} \times \frac{10}{16}\)",
    r"\(\approx 11.56\ \text{volt}\)"))

at(14)

q(18, "Moving Charges and Magnetism",
  p(r"An electron, a proton and an alpha particle having the same kinetic energy are moving in circular orbits of radii \(r_e, r_p, r_\alpha\) respectively in a uniform magnetic field \(B\). The relation between \(r_e, r_p, r_\alpha\) is :"),
  opts(r"\(r_e \gt r_p = r_\alpha\)", r"\(r_e \lt r_p = r_\alpha\)", r"\(r_e \lt r_p \lt r_\alpha\)", r"\(r_e \lt r_\alpha \lt r_p\)"),
  ["B"],
  p(r"\(e^-, p^+, \alpha\)",
    r"\(r = \frac{\sqrt{2mKE}}{qB}\)",
    r"\(r \propto \frac{\sqrt{m}}{q}\)",
    r"For electron \(\frac{\sqrt{m}}{q} = \frac{\sqrt{m_e}}{1e}\)",
    r"For proton \(\frac{\sqrt{m}}{q} = \frac{\sqrt{m_p}}{1e}\)",
    r"For \(\alpha\) \(\frac{\sqrt{m}}{q} = \frac{\sqrt{4u}}{2e}\)",
    r"\(= \frac{2\sqrt{1u}}{2e}\)",
    r"\(r_e \lt r_p = r_\alpha\)"))

q(19, "Moving Charges and Magnetism",
  p(r"The dipole moment of a circular loop carrying a current \(I\), is \(m\) and the magnetic field at the centre of the loop is \(B_1\). When the dipole moment is doubled by keeping the current constant, the magnetic field at the centre of the loop is \(B_2\). The ratio \(\frac{B_1}{B_2}\) is :"),
  opts("2", r"\(\sqrt{3}\)", r"\(\sqrt{2}\)", r"\(\frac{1}{\sqrt{2}}\)"),
  ["C"],
  p(img(19, 14, (250, 1235, 405, 1400), "a circular current loop carrying current I with dipole moment m; the magnetic field B1 at its centre points out of the page"),
    r"\(\because B = \frac{\mu_0 I(N)}{2r}\)",
    r"\(\therefore M = NIA\)",
    r"\(= NI(\pi r^2)\)",
    r"\(r = \sqrt{\frac{M}{NI\pi}}\)",
    r"\(B = \frac{\mu_0 IN}{2\sqrt{\frac{M}{NI\pi}}}\)",
    r"\(\Rightarrow B \propto \frac{1}{\sqrt{M}}\)",
    r"\(\Rightarrow \frac{B_1}{B_2} = \sqrt{2}\)"))

at(15)

q(20, "Alternating Current",
  p(r"For an RLC circuit driven with voltage of amplitude \(v_m\) and frequency \(\omega_0 = \frac{1}{\sqrt{LC}}\) the current exhibits resonance. The quality factor, Q is given by :"),
  opts(r"\(\frac{\omega_0 L}{R}\)", r"\(\frac{\omega_0 R}{L}\)", r"\(\frac{R}{(\omega_0 C)}\)", r"\(\frac{CR}{\omega_0}\)"),
  ["A"],
  p(r"\(\therefore \omega_0 = \frac{1}{\sqrt{LC}}\)",
    r"\(Q = \frac{X_L}{R}\)",
    r"\(= \frac{\omega_0 L}{R}\)"))

at(16)

q(21, "Electromagnetic Waves",
  p(r"An EM wave from air enters a medium. The electric fields are \(\vec{E}_1 = E_{01}\hat{x}\cos\left[2\pi\nu\left(\frac{z}{c} - t\right)\right]\) in air and \(\vec{E}_2 = E_{02}\hat{x}\cos[k(2z - ct)]\) in medium, where the wave number \(k\) and frequency \(\nu\) refer to their values in air. The medium is non-magnetic. If \(\epsilon_{r_1}\) and \(\epsilon_{r_2}\) refer to relative permittivities of air and medium respectively, which of the following options is correct ?"),
  opts(r"\(\frac{\epsilon_{r_1}}{\epsilon_{r_2}} = 4\)", r"\(\frac{\epsilon_{r_1}}{\epsilon_{r_2}} = 2\)", r"\(\frac{\epsilon_{r_1}}{\epsilon_{r_2}} = \frac{1}{4}\)", r"\(\frac{\epsilon_{r_1}}{\epsilon_{r_2}} = \frac{1}{2}\)"),
  ["C"],
  p(r"\(\vec{E}_1 = E_{01}\hat{x}\cos\left[2\pi\nu\left(\frac{z}{c} - t\right)\right]\)",
    r"\(\vec{E}_2 = E_{02}\hat{x}\cos[k(2z - ct)]\)",
    "In Air",
    r"\(v_1 = \frac{2\pi\nu}{2\pi\nu/c} = c = \frac{1}{\sqrt{\mu_0\epsilon_{r_1}}}\) ...... (1)",
    "In medium",
    r"\(v_2 = \frac{kc}{2k} = \frac{c}{2} = \frac{1}{\sqrt{\mu_0\epsilon_{r_2}}}\) ...... (2)",
    "by (1) &amp; (2)",
    r"\(\frac{\epsilon_{r_1}}{\epsilon_{r_2}} = \frac{1}{4}\)"))

at(17)

q(22, "Wave Optics",
  p(r"Unpolarized light of intensity \(I\) passes through an ideal polarizer \(A\). Another identical polarizer \(B\) is placed behind \(A\). The intensity of light beyond \(B\) is found to be \(\frac{I}{2}\). Now another identical polarizer \(C\) is placed between \(A\) and \(B\). The intensity beyond \(B\) is now found to be \(\frac{I}{8}\). The angle between polarizer \(A\) and \(C\) is"),
  opts(r"\(0^\circ\)", r"\(30^\circ\)", r"\(45^\circ\)", r"\(60^\circ\)"),
  ["C"],
  p(img(22, 17, (185, 590, 675, 705), "unpolarized light of intensity I passes through a first polarizer giving I/2, then through a second polarizer at angle theta giving (I/2)cos^2 theta, then through a third polarizer giving ((I/2)cos^2 theta)cos^2 theta"),
    r"\(\frac{I}{2}\cos^4\theta = \frac{I}{8}\)",
    r"\(\cos^4\theta = \frac{1}{4}\)",
    r"\(\cos\theta = \frac{1}{\sqrt{2}}\)",
    r"\(\theta = 45^\circ\)"))

q(23, "Wave Optics",
  p(r"The angular width of the central maximum in a single slit diffraction pattern is \(60^\circ\). The width of the slit is 1 \(\mu\)m. The slit is illuminated by monochromatic plane waves. If another slit of same width is made near it, Young's fringes can be observed on a screen placed at a distance 50 cm from the slits. If the observed fringe width is 1 cm, what is slit separation distance ? (i.e. distance between the centres of each slit.)"),
  opts(r"25 \(\mu\)m", r"50 \(\mu\)m", r"75 \(\mu\)m", r"100 \(\mu\)m"),
  ["A"],
  p(r"For I<sup>st</sup> minima",
    r"\(\theta = 30\)",
    r"\(\sin\theta = \frac{n\lambda}{a}\)",
    r"\(\frac{1}{2} = \frac{1 \times \lambda}{1\,\mu\text{m}}\)",
    r"\(\lambda = 0.5\ \mu\text{m}\)",
    r"\(D = 0.5\ \text{m}\)",
    r"\(\beta = 1 \times 10^{-2}\ \text{m}\)",
    r"\(d = ?\)",
    r"\(\beta = \frac{D\lambda}{d}\)",
    r"\(10^{-2} = \frac{1 \times 0.5 \times 10^{-6}}{2d}\)",
    r"\(d = \frac{0.25 \times 10^{-6}}{10^{-2}}\)",
    r"\(d = 0.25 \times 10^{-4}\ \text{m}\)",
    r"\(d = 25 \times 10^{-6}\ \text{m}\)",
    r"\(d = 25\ \mu\text{m}\)"))

at(18)

q(24, "Atoms",
  p(r"An electron from various excited states of hydrogen atom emit radiation to come to the ground state. Let \(\lambda_n, \lambda_g\) be the de Broglie wavelength of the electron in the \(n^{\text{th}}\) state and the ground state respectively. Let \(\Lambda_n\) be the wavelength of the emitted photon in the transition from the \(n^{\text{th}}\) state to the ground state. For large \(n\), (\(A, B\) are constants)"),
  opts(r"\(\Lambda_n \approx A + \frac{B}{\lambda_n^2}\)", r"\(\Lambda_n \approx A + B\lambda_n\)", r"\(\Lambda_n^2 \approx A + B\lambda_n^2\)", r"\(\Lambda_n^2 \approx \lambda\)"),
  ["A"],
  p(r"\(E \Rightarrow -\frac{1}{n^2}(13.6\ \text{eV})\)",
    r"\(E_n \Rightarrow -\frac{(137)^2 h^2 (13.6\ \text{eV})}{m^2 c^2 \lambda_n^2}\), \(\lambda = \frac{h}{mv} = \frac{hn \times 137}{mc}\), \(n = \frac{mc\lambda}{137h}\)",
    r"\(E_n - E_1 \Rightarrow \frac{hc}{\lambda_n}\)",
    r"\(\frac{hc}{\lambda_n} = \frac{(137)^2 h^2 (13.6\ \text{eV})}{m^2 c^2}\left(\frac{1}{\lambda_g^2} - \frac{1}{\lambda_n^2}\right)\)",
    r"\(\frac{1}{\lambda_n} = \frac{(137)^2 h (13.6\ \text{eV})}{m^2 c^3}\left(\frac{1}{\lambda_g^2} - \frac{1}{\lambda_n^2}\right)\)",
    r"So, \(\lambda_n = \frac{m^2 c^3}{(137)^2 h (13.6\ \text{eV})}\left(\frac{1}{\lambda_g^2} - \frac{1}{\lambda_n^2}\right)^{-1}\)",
    "using binomial approximation",
    r"\(\lambda_n = \frac{m^2 c^3}{(137)^2 h (13.6\ \text{eV})}\left(\frac{1}{\lambda_g^2} + \frac{1}{\lambda_n^2}\right)\)",
    r"Let \(\frac{m^2 c^3}{(137)^2 h (13.6\ \text{eV})}\) be a constant. Let it be \(B\)",
    r"then \(\lambda_n = \left(\frac{B}{\lambda_g^2} + \frac{B}{\lambda_n^2}\right)\)",
    r"\(\lambda_g^2\) is also constant hence \(\frac{B}{\lambda_g^2}\) is another constant, let called it \(A\), then",
    r"\(\lambda_n = \left(A + \frac{B}{\lambda_n^2}\right)\)"),
  note="In the source's working, the symbol lambda_n is used both for the de Broglie wavelength of the electron and for the emitted photon's wavelength (called capital Lambda_n in the question); it is printed as is.")

at(19)

q(25, "Atoms",
  p(r"If the series limit frequency of the Lyman series is \(\nu_L\), then the series limit frequency of the Pfund series is :"),
  opts(r"\(25\,\nu_L\)", r"\(16\,\nu_L\)", r"\(\nu_L/16\)", r"\(\nu_L/25\)"),
  ["D"],
  p(r"\(Z = 1\)",
    r"\(n \to \infty\) to \(n = 1\)",
    r"\(\nu = RcZ^2\left(\frac{1}{n_1^2} - \frac{1}{n_2^2}\right)\)",
    r"\(\nu_L = Rc\left(\frac{1}{1^2} - \frac{1}{\infty}\right)\)",
    r"\(\nu_L = Rc\)",
    r"\(n \to \infty\) to \(n = 5\)",
    r"\(\nu_P = Rc\left(\frac{1}{5^2} - \frac{1}{\infty}\right)\)",
    r"\(\nu_P = \frac{Rc}{25}\)",
    r"\(\nu_P = \frac{\nu_L}{25}\)"))

at(20)

q(26, "Work, Energy and Power",
  p(r"It is found that if a neutron suffers an elastic collinear collision with deuterium at rest, fractional loss of its energy is \(p_d\) ; while for its similar collision with carbon nucleus at rest, fractional loss of energy is \(p_c\). The value of \(p_d\) and \(p_c\) are respectively :"),
  opts("(0.89, 0.28)", "(0.28, 0.89)", "(0, 0)", "(0, 1)"),
  ["A"],
  p(img(26, 20, (180, 695, 585, 760), "mass m1 moving with velocity u1 strikes mass m2 at rest (u2 = 0); afterwards m1 moves with velocity v1 and m2 with velocity v2"),
    r"\(v_1 = \left(\frac{m_1 - m_2}{m_1 + m_2}\right)u_1\)",
    "fractional loss of energy",
    r"\(= \frac{\frac{1}{2}m_1u_1^2 - \frac{1}{2}m_1\left(\frac{m_1 - m_2}{m_1 + m_2}\right)^2 u_1^2}{\frac{1}{2}m_1u_1^2}\)",
    r"\(= 1 - \left(\frac{m_1 - m_2}{m_1 + m_2}\right)^2\)",
    r"<u>For neutron deutron collision</u> : \(m_1 = m\) and \(m_2 = 2m\)",
    r"\(p_d = 1 - \left(\frac{m - 2m}{m + 2m}\right)^2 = 1 - \frac{1}{9} = \frac{8}{9} = 0.89\)",
    r"<u>For neutron &ndash; carbon collision</u> : \(m_1 = m\) and \(m_2 = 12m\)",
    r"\(p_c = 1 - \left(\frac{m - 12m}{m + 12m}\right)^2 = 1 - \frac{121}{169} = 0.28\)"))

at(21)

q(27, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p("The reading of the ammeter for a silicon diode in the given circuit is",
    img(27, 21, (280, 135, 575, 335), "a circuit loop with a 3 V battery, a forward-biased diode, a 200 ohm resistor and an ammeter in series")),
  opts("0", "15 mA", "11.5 mA", "13.5 mA"),
  ["C"],
  p(img(27, 21, (180, 570, 490, 820), "the same series circuit with the voltage drops marked: 0.7 V across the diode and 2.3 V across the 200 ohm resistor, with the 3 V battery"),
    r"\(i = \frac{2.3}{200}\,A = \frac{2300}{200}\,mA\)",
    r"\(i = 11.5\ mA\)"))

q(28, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p("A telephonic communication service is working at carrier frequency of 10 GHz. Only 10 % of it is utilized for transmission. How many telephonic channels can be transmitted simultaneously if each channel requires a bandwidth of 5 kHz ?"),
  opts(r"\(2 \times 10^3\)", r"\(2 \times 10^4\)", r"\(2 \times 10^5\)", r"\(2 \times 10^6\)"),
  ["C"],
  p("Working frequency range",
    r"\(= \frac{10}{100} \times 10 \times 10^9 = 10^9\ \text{Hz}\)",
    r"Band width of each channel \(= 5 \times 10^3\ \text{Hz}\)",
    r"No. of channels \(= \frac{10^9}{5 \times 10^3} = 2 \times 10^5\)"))

at(22)

q(29, "Current Electricity",
  p(r"In a potentiometer experiment, it is found that no current passes through the galvanometer when the terminals of the cell are connected across 52 cm of the potentiometer wire. If the cell is shunted by a resistance of 5 \(\Omega\), a balance is found when the cell is connected across 40 cm of the wire. Find the internal resistance of the cell."),
  opts(r"1 \(\Omega\)", r"1.5 \(\Omega\)", r"2 \(\Omega\)", r"2.5 \(\Omega\)"),
  ["B"],
  p(img(29, 22, (185, 500, 975, 835), "two potentiometer circuits: on the left, a driver cell of emf epsilon-0 across the wire and the test cell (emf epsilon, internal resistance r) with a galvanometer showing i = 0 at balance length l1 = 52 cm; on the right, the same cell shunted by R = 5 ohm with balance length l2 = 40 cm"),
    r"\(r = R\left(\frac{\ell_1}{\ell_2} - 1\right)\)",
    r"\(r = 5\left(\frac{52}{40} - 1\right)\)",
    r"\(r = \frac{52}{8} - 5 = 1.5\ \Omega\)"))

q(30, "Current Electricity",
  p(r"On interchanging the resistances, the balance point of a meter bridge shifts to the left by 10 cm. The resistance of their series combination is 1 k\(\Omega\). How much was the resistance on the left slot before interchanging the resistances ?"),
  opts(r"990 \(\Omega\)", r"505 \(\Omega\)", r"550 \(\Omega\)", r"910 \(\Omega\)"),
  ["C"],
  p("As on interchanging resistors balance point move towards left by 10 cm.",
    img(30, 23, (185, 150, 960, 310), "two meter bridge arrangements: on the left, resistances P and Q in the gaps with the balance point leaving 55 cm on the left and 45 cm on the right; on the right, the resistances interchanged (Q then P) with 45 cm on the left and 55 cm on the right"),
    r"\(\frac{P}{Q} = \frac{55}{45}\)",
    r"\(\frac{P}{Q} = \frac{11}{9} \Rightarrow 9P = 11Q\)",
    r"\(P + Q = 1000\)",
    r"\(\frac{11Q}{9} + Q = 1000\)",
    r"\(\frac{20Q}{9} = 1000\)",
    r"\(Q = 50 \times 9 = 450\ \Omega\)",
    r"\(\therefore P = 550\ \Omega\)"))

paper.save()
