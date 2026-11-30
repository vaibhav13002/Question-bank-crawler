"""8 Jan 2020 Shift 2, Physics (Q1-Q25), from Career Point's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2020-01-08-s2-phy")
q, img, at = paper.q, paper.img, paper.at

at(1)

q(1, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p("In the given circuit, value of Y is :",
    img(1, 1, (490, 475, 740, 660), "a logic circuit: input 1 goes through a NOT gate to both inputs of a NAND gate; the NOT output also goes through a second NOT gate into a second NAND gate whose other input comes from a third NAND gate with inputs 0 and the output Y fed back; the outputs of the first and second NAND gates join to give Y", level=235)),
  opts("will not execute", "toggles between 0 and 1", "1", "0"),
  ["D"],
  p("NAND Gate",
    r"\(x\) NAND \(y\): (0, 0) gives 1; (0, 1) gives 1; (1, 0) gives 1; (1, 1) gives 0.",
    img(1, 1, (410, 1055, 820, 1335), "the same logic circuit with the logic value marked at every point: the first NOT gate gives 0, the first NAND gate gives 1, the second NOT gate gives 1, the lower NAND gate gives 1 and the output y is 0"),
    r"\(y = 0\)"))

q(2, "Thermodynamics",
  p(r"A Carnot engine having an efficiency of \(\frac{1}{10}\) is being used as a refrigerator. If the work done on the refrigerator is 10 J, the amount of heat absorbed from the reservoir at lower temperature is :"),
  opts("1 J", "90 J", "100 J", "99 J"),
  ["B"],
  p(r"\(\eta = 1 - \frac{T_C}{T_H} = \frac{1}{10}\)",
    r"\(\therefore \frac{T_C}{T_H} = 1 - \frac{1}{10} = \frac{9}{10}\)",
    r"\(\therefore \frac{Q_C}{Q_H} = \frac{9}{10}\)",
    r"\(\Rightarrow Q_H = \frac{10}{9}Q_C\)",
    r"Given : \(Q_C + W = Q_H\)",
    r"\(\Rightarrow Q_C + 10 = \frac{10}{9}Q_C\)",
    r"\(\Rightarrow \frac{Q_C}{9} = 10\)",
    r"\(\Rightarrow Q_C = 90\)"))

q(3, "System of Particles and Rotational Motion",
  p("A uniform sphere of mass 500 g rolls without slipping on a plane horizontal surface with its centre moving at a speed of 5.00 cm/s. Its kinetic energy is :"),
  opts(r"\(1.13 \times 10^{-3}\ \text{J}\)", r"\(8.75 \times 10^{-3}\ \text{J}\)",
       r"\(6.25 \times 10^{-4}\ \text{J}\)", r"\(8.75 \times 10^{-4}\ \text{J}\)"),
  ["D"],
  p(r"\(K.E. = \frac{1}{2}mV^2 + \frac{1}{2}I_{cm}\omega^2\)",
    r"\(= \frac{1}{2}mV^2 + \frac{1}{2}\cdot\frac{2}{5}mR^2\cdot\frac{V^2}{R^2}\)",
    r"\(= \frac{1}{2}mV^2 + \frac{1}{5}mV^2\)",
    r"\(= \frac{7}{10}mV^2\)",
    r"\(= \frac{7}{10} \times 0.5 \times 25 \times 10^{-4}\)",
    r"\(= \frac{35}{4} \times 10^{-4}\)",
    r"\(= 8.75 \times 10^{-4}\ \text{J}\)"))

at(3)

q(4, "System of Particles and Rotational Motion",
  p("As shown in fig. when a spherical cavity (centred at O) of radius 1 is cut of a uniform sphere of radius R (centred at C), the centre of mass of remaining (shaded part of sphere) is at G, i.e. on the surface of the cavity. R can be determined by the equation :",
    img(4, 3, (545, 175, 680, 300), "a sphere of radius R centred at C with a shaded body and a spherical cavity of radius 1 centred at O; the points G, C and O lie in a line, with G on the surface of the cavity")),
  opts(r"\((R^2 - R + 1)(2 - R) = 1\)", r"\((R^2 + R + 1)(2 - R) = 1\)",
       r"\((R^2 - R - 1)(2 - R) = 1\)", r"\((R^2 + R - 1)(2 - R) = 1\)"),
  ["B"],
  p(r"\(M_1 = \frac{4}{3}\pi R^3 \cdot \rho\)",
    r"\(M_2 = \frac{4}{3}\pi (1^3) \times (-\rho)\)",
    r"\(X_G = \frac{M_1 X_C + M_2 X_O}{M_1 + M_2}\)",
    r"\(OC = R - 1\)",
    r"\(CG = OG - OC = 1 - (R - 1) = 2 - R\)",
    r"\(\Rightarrow -(2 - R) = \frac{M_1 \times 0 - \frac{4}{3}\pi\rho\cdot(R - 1)}{\frac{4}{3}\pi R^3\cdot\rho - \frac{4}{3}\pi\rho}\)",
    r"\(\Rightarrow -(2 - R) = \frac{-\rho(R - 1)}{\rho(R^3 - 1)}\)",
    r"\(\Rightarrow (R^2 + R + 1)(2 - R) = 1\)"))

q(5, "Electric Charges and Fields",
  p("A particle of mass m and charge q is released from rest in a uniform electric field. If there is no other force on the particle the dependence of its speed v on the distance x travelled by it is correctly given by (graphs are schematic and not drawn to scale)"),
  opts(img(5, 3, (215, 800, 390, 930), "graph of v against x: a straight line rising from the origin"),
       img(5, 3, (428, 800, 600, 930), "graph of v against x: an S-shaped curve, rising slowly at first, then steeply, then flattening"),
       img(5, 3, (638, 800, 810, 930), "graph of v against x: a curve from the origin rising steeply at first and then flattening"),
       img(5, 3, (860, 800, 1035, 930), "graph of v against x: a curve from near the origin rising slowly at first and then more and more steeply")),
  ["C"],
  p(r"\(F = qE\)",
    r"\(a = \frac{F}{m} = \frac{qE}{m}\)",
    r"\(\frac{v\,dv}{dx} = \frac{qE}{m}\)",
    r"\(\int_0^v v\,dv = \int_0^x \frac{qE}{m}\,dx\)",
    r"\(\frac{v^2}{2} = \frac{qE}{m}x\)",
    r"\(v = \sqrt{\frac{2qE}{m}}\sqrt{x}\)",
    img(5, 3, (185, 1280, 340, 1395), "graph of v against x: a curve from the origin rising steeply at first and then flattening")))

at(4)

q(6, "Moving Charges and Magnetism",
  p("A very long wire ABDMNDC is shown in figure carrying current I. AB and BC parts are straight, long and at right angle. At D wire forms a circular turn DMND of radius R. AB, BC parts are tangential to circular turn at N and D. Magnetic field at the centre of circle is :",
    img(6, 4, (530, 195, 700, 420), "a long wire going up from A to B, turning at a right angle through B and D towards C, with a circular turn DMND of radius R touching the straight parts at N and D", level=235)),
  opts(r"\(\frac{\mu_0 I}{2\pi R}\left(\pi - \frac{1}{\sqrt{2}}\right)\)", r"\(\frac{\mu_0 I}{2\pi R}(\pi + 1)\)",
       r"\(\frac{\mu_0 I}{2\pi R}\left(\pi + \frac{1}{\sqrt{2}}\right)\)", r"\(\frac{\mu_0 I}{2R}\)"),
  ["C"],
  p(img(6, 4, (180, 575, 390, 825), "the wire with the circular loop: the current I goes up the vertical wire and then right along the horizontal wire, the circle touches both; dashed lines from the corner and from the centre of the circle make angles of 45 degrees"),
    img(6, 4, (180, 855, 340, 1060), "a straight wire carrying current I with dashed lines from its ends meeting at the point where the field is found, the angles alpha and beta marked on either side of the perpendicular"),
    r"\(B = \frac{\mu_0 I}{4\pi d}(\sin\alpha + \sin\beta)\)",
    r"\(\vec{B} = \frac{\mu_0 I}{4\pi R}(\sin 90^\circ - \sin 45^\circ) \otimes\)",
    r"\(+ \frac{\mu_0 I}{2R} \odot\)",
    r"\(+ \frac{\mu_0 I}{4\pi R}(\sin 90^\circ + \sin 45^\circ) \odot\)",
    r"\(= \frac{\mu_0 I}{2\pi R}\left(\frac{1}{\sqrt{2}} + \pi\right) \odot\)"))

at(5)

q(7, "Electrostatic Potential and Capacitance",
  p(r"Consider two charged metallic spheres \(S_1\) and \(S_2\) of radii \(R_1\) and \(R_2\), respectively. The electric fields \(E_1\) (on \(S_1\)) and \(E_2\) (on \(S_2\)) on their surfaces are such that \(E_1/E_2 = R_1/R_2\). Then the ratio \(V_1\)(on \(S_1\))/ \(V_2\)(on \(S_2\)) of electrostatic potentials on each sphere is :"),
  opts(r"\(\left(\frac{R_2}{R_1}\right)\)", r"\(\left(\frac{R_1}{R_2}\right)^3\)",
       r"\(\left(\frac{R_1}{R_2}\right)^2\)", r"\(\frac{R_1}{R_2}\)"),
  ["C"],
  p(r"\(\frac{E_1}{E_2} = \frac{R_1}{R_2}\)",
    r"\(\frac{V_1}{V_2} = \frac{E_1 R_1}{E_2 R_2} = \left(\frac{R_1}{R_2}\right)^2\)"))

q(8, "Kinetic Theory",
  p(r"Consider a mixture of a n moles of helium gas and 2n moles of oxygen gas (molecules taken to be rigid) as an ideal gas. Its \(\frac{C_P}{C_V}\) value will be :"),
  opts(r"\(\frac{19}{13}\)", r"\(\frac{23}{15}\)", r"\(\frac{40}{27}\)", r"\(\frac{67}{45}\)"),
  ["A"],
  p(r"For He: \(C_V = \frac{3R}{2}\), \(C_P = \frac{5R}{2}\), amount \(n\)",
    r"For \(\mathrm{O_2}\): \(C_V = \frac{5R}{2}\), \(C_P = \frac{7R}{2}\), amount \(2n\)",
    r"\(\frac{C_P}{C_V} = \frac{n_1 C_{P_1} + n_2 C_{P_2}}{n_1 C_{V_1} + n_2 C_{V_2}}\)",
    r"\(= \frac{n \times \frac{5R}{2} + 2n \times \frac{7R}{2}}{n \times \frac{3R}{2} + 2n \times \frac{5R}{2}}\)",
    r"\(= \frac{5 + 14}{3 + 10} = \frac{19}{13}\)"))

q(9, "Motion in a Plane",
  p(r"A particle moves such that its position vector \(\vec{r}(t) = \cos\omega t\,\hat{i} + \sin\omega t\,\hat{j}\) where \(\omega\) is a constant and t is time. Then which of the following statements is true for the velocity \(\vec{v}(t)\) and acceleration \(\vec{a}(t)\) of the particle :"),
  opts(r"\(\vec{v}\) and \(\vec{a}\) both are perpendicular to \(\vec{r}\)",
       r"\(\vec{v}\) is perpendicular to \(\vec{r}\) and \(\vec{a}\) is directed towards the origin",
       r"\(\vec{v}\) and \(\vec{a}\) both are parallel to \(\vec{r}\)",
       r"\(\vec{v}\) is perpendicular to \(\vec{r}\) and \(\vec{a}\) is directed away from the origin"),
  ["B"],
  p(r"\(\vec{r} = \cos\omega t\,\hat{i} + \sin\omega t\,\hat{j}\)",
    r"\(\vec{v} = \frac{d\vec{r}}{dt} = -\omega\sin\omega t\,\hat{i} + \omega\cos\omega t\,\hat{j}\)",
    r"\(\vec{a} = \frac{d\vec{v}}{dt} = -\omega^2\cos\omega t\,\hat{i} - \omega^2\sin\omega t\,\hat{j}\)",
    r"\(= -\omega^2(\cos\omega t\,\hat{i} + \sin\omega t\,\hat{j})\)",
    r"\(= -\omega^2\vec{r}\)",
    r"\(\vec{v}\cdot\vec{r} = 0 \Rightarrow \vec{v} \perp \vec{r}\)",
    r"Since \(\vec{a} = -\omega^2\vec{r}\), it is towards the origin"))

at(6)

q(10, "Electrostatic Potential and Capacitance",
  p(r"A capacitor is made of two square plates each of side 'a' making a very small angles \(\alpha\) between them, as shown in figure. The capacitance will be close to :",
    img(10, 6, (465, 500, 790, 670), "two square plates seen from the side: the lower plate is horizontal, the upper plate is inclined at a small angle alpha to the horizontal; the gap at the left end is d, the plate length is a, and the potentials V1 (upper) and V2 (lower) are marked")),
  opts(r"\(\frac{\epsilon_0 a^2}{d}\left(1 - \frac{\alpha a}{2d}\right)\)", r"\(\frac{\epsilon_0 a^2}{d}\left(1 + \frac{\alpha a}{d}\right)\)",
       r"\(\frac{\epsilon_0 a^2}{d}\left(1 - \frac{\alpha a}{4d}\right)\)", r"\(\frac{\epsilon_0 a^2}{d}\left(1 - \frac{3\alpha a}{2d}\right)\)"),
  ["A"],
  p(img(10, 6, (450, 775, 770, 915), "an element of the capacitor at distance x from the left end, of width dx, where the gap is d plus alpha x"),
    r"\(dC = \frac{\epsilon_0 a\,dx}{d + \alpha x}\)",
    r"\(C = \int dC = \frac{\epsilon_0 a}{\alpha}\left[\ln(\alpha x + d)\right]_0^a\)",
    r"\(= \frac{\epsilon_0 a}{\alpha}\ln\left(\frac{\alpha a + d}{d}\right) = \frac{\epsilon_0 a}{\alpha}\ln\left(1 + \frac{\alpha a}{d}\right)\)",
    r"\(\approx \frac{\epsilon_0 a}{\alpha}\left[\frac{\alpha a}{d} - \frac{\alpha^2 a^2}{2d^2}\right]\)",
    r"\(= \frac{\epsilon_0 a^2}{d}\left[1 - \frac{\alpha a}{2d}\right]\)"))

q(11, "Dual Nature of Radiation and Matter",
  p(r"An electron (mass m) with initial velocity \(\vec{v} = v_0\hat{i} + v_0\hat{j}\) is in an electric field \(\vec{E} = -E_0\hat{k}\). If \(\lambda_0\) is initial de-Broglie wavelength of electron, its de-Broglie wave length at time t is given by :"),
  opts(r"\(\frac{\lambda_0\sqrt{2}}{\sqrt{1 + \frac{e^2E^2t^2}{m^2v_0^2}}}\)",
       r"\(\frac{\lambda_0}{\sqrt{1 + \frac{e^2E^2t^2}{2m^2v_0^2}}}\)",
       r"\(\frac{\lambda_0}{\sqrt{1 + \frac{e^2E_0^2t^2}{m^2v_0^2}}}\)",
       r"\(\frac{\lambda_0}{\sqrt{2 + \frac{e^2E^2t^2}{m^2v_0^2}}}\)"),
  ["B"],
  p(r"\(\vec{v} = v_0\hat{i} + v_0\hat{j}\)",
    r"\(\vec{E} = -E_0\hat{k}\)",
    r"\(\vec{F} = q\vec{E} = (-e)(-E_0\hat{k}) = eE_0\hat{k}\)",
    r"\(\therefore \vec{a} = \frac{\vec{F}}{m} = \frac{eE_0}{m}\hat{k}\)",
    r"\(\vec{v}\) at time \(t = \vec{v} + \vec{a}t = v_0\hat{i} + v_0\hat{j} + \frac{eE_0}{m}t\hat{k}\)",
    r"\(|\vec{v}| = \sqrt{v_0^2 + v_0^2 + \left(\frac{eE_0 t}{m}\right)^2} = \sqrt{2v_0^2 + \frac{e^2E_0^2}{m^2}t^2}\)",
    r"\(\lambda = \frac{h}{mv} = \frac{h}{m\sqrt{2v_0^2 + \frac{e^2E_0^2}{m^2}t^2}}\)",
    r"\(= \frac{h}{\sqrt{2}\,mv_0\sqrt{1 + \frac{e^2E_0^2}{2m^2v_0^2}t^2}}\)",
    r"\(= \frac{\lambda_0}{\sqrt{1 + \frac{e^2E_0^2}{2m^2V_0^2}t^2}}\)"),
  key='Verified on review (Career Point: option (1))',
  note='Career Point prints answer (1), but the speed at time t is √(2v0² + e²E0²t²/m²), so λ = λ0/√(1 + e²E0²t²/(2m²v0²)), option (2), as its own working ends (option (1) gives √2λ0 at t = 0). Options (1), (2) and (4) print E without the subscript 0.')

at(7)

q(12, "Mechanical Properties of Fluids",
  p(r"Two liquids of densities \(\rho_1\) and \(\rho_2\) (\(\rho_2 = 2\rho_1\)) are filled up behind a square wall of side 10 m as shown in figure. Each liquid has a height of 5m. The ratio of the forces due to these liquids exerted on upper part MN to that at the lower part NO is (Assume that the liquids are not mixing) :",
    img(12, 7, (495, 915, 730, 1130), "a vertical wall MO with the lighter liquid in the upper half MN (5 m) and the denser liquid in the lower half NO (5 m), both held behind the wall")),
  opts(r"\(\frac{1}{2}\)", r"\(\frac{1}{3}\)", r"\(\frac{2}{3}\)", r"\(\frac{1}{4}\)"),
  ["D"],
  p(r"\(F_{MN} = \frac{\rho_1 g h}{2} \times a \times h\)",
    r"\(F_{NO} = \left(\rho_1 gh + \frac{\rho_2 gh}{2}\right) \times a \times h\)",
    r"\(\frac{F_{MN}}{F_{NO}} = \frac{\frac{\rho_1}{2}}{\rho_1 + \frac{\rho_2}{2}} = \frac{\rho_1}{2\rho_1 + \rho_2}\)",
    r"\(= \frac{\rho_1}{2\rho_1 + 2\rho_1}\)",
    r"\(= \frac{1}{4}\)"))

at(8)

q(13, "Experimental Skills",
  p("A simple pendulum is being used to determine the value of gravitational acceleration g at a certain place. The length of the pendulum is 25.0 cm and a stop watch with 1 s resolution measures the time taken for 40 oscillations to be 50 s. The accuracy in g is :"),
  opts(r"\(5.40\ \%\)", r"\(2.40\ \%\)", r"\(3.40\ \%\)", r"\(4.40\ \%\)"),
  ["D"],
  p(r"\(T = 2\pi\sqrt{\frac{L}{g}}\)",
    r"\(\Rightarrow T^2 = 4\pi^2\frac{L}{g}\)",
    r"\(\Rightarrow g = 4\pi^2\frac{L}{T^2}\)",
    r"\(\frac{\Delta g}{g} = \frac{\Delta L}{L} + \frac{2\Delta T}{T}\)",
    r"\(= \frac{0.1}{25.0} + 2 \times \frac{1}{50}\)",
    r"\(= \frac{1}{250} + \frac{1}{25}\)",
    r"\(= \frac{1 + 10}{250} = \frac{11}{250}\)",
    r"\(\therefore\) % age accuracy \(= \frac{11}{250} \times 100\ \% = 4.40\ \%\)"),
  key="Verified on review (Career Point: option (4); NTA's key as quoted by Career Point: option (1))",
  note="NTA's key is quoted as (1) 5.40 %, but Δg/g = ΔL/L + 2Δt/t = 0.1/25.0 + 2 × 1/50 = 0.004 + 0.04 = 4.40 %, option (4), as in Career Point's answer and working. The stop watch resolution is printed as '1 resolution' (read as 1 s).")

q(14, "Ray Optics and Optical Instruments",
  p("An object is gradually moving away from the focal point of a concave mirror along the axis of the mirror. The graphical representation of the magnitude of linear magnification (m) versus distance of the object from the mirror (x) is correctly given by (Graphs are drawn schematically and are not to scale)"),
  opts(img(14, 8, (215, 1215, 380, 1355), "graph of m against x with f and 2f marked on the x axis and 1 on the m axis: a curve rising from the origin and steepening upwards", level=235),
       img(14, 8, (432, 1215, 600, 1355), "graph of m against x with f and 2f marked on the x axis and 1 on the m axis: a curve falling from a very large value just beyond f, passing m = 1 at 2f (dotted lines) and continuing to fall", level=235),
       img(14, 8, (650, 1215, 810, 1355), "graph of m against x with f and 2f marked on the x axis and 1 on the m axis: a curve falling from a large value, crossing m = 1 before 2f and flattening below 1", level=235),
       img(14, 8, (855, 1215, 1015, 1355), "graph of m against x with f and 2f marked on the x axis and 1 on the m axis: a curve rising from the origin steeply and then flattening near m = 1", level=235)),
  ["B"],
  p(r"\(\frac{1}{v} + \frac{1}{u} = \frac{1}{f}\)",
    r"\(\Rightarrow \frac{1}{v} = \frac{1}{f} - \frac{1}{u}\)",
    r"\(= \frac{u - f}{uf}\)",
    r"\(\Rightarrow v = \frac{uf}{u - f}\)",
    r"\(m = \frac{-v}{u} = \frac{-f}{u - f} = \frac{f}{f - u}\)",
    r"as u approaches f, m approaches infinity",
    r"at \(u = 2f\), \(m = -1\)",
    r"\(\Rightarrow |m| = 1\)"))

at(9)

q(15, "Work, Energy and Power",
  p(r"A particle of mass m is dropped from a height h above the ground. At the same time another particle of the same mass is thrown vertically upwards from the ground with a speed of \(\sqrt{2gh}\). If they collide head-on completely inelastically, the time taken for the combined mass to reach the ground, in units of \(\sqrt{\frac{h}{g}}\) is :"),
  opts(r"\(\frac{1}{2}\)", r"\(\sqrt{\frac{3}{2}}\)", r"\(\sqrt{\frac{1}{2}}\)", r"\(\sqrt{\frac{3}{4}}\)"),
  ["B"],
  p(r"Collision takes place at time \(= t_1 = \frac{h}{\sqrt{2gh}}\)",
    img(15, 9, (180, 810, 390, 1050), "particle A at the top, a height h above particle B on the ground, which is thrown upwards with speed root(2gh)"),
    r"At \(t = t_1\)",
    r"\(V_A = u_A + a_A t_1 = 0 + g \times \frac{h}{\sqrt{2gh}} = \sqrt{\frac{gh}{2}}\)",
    r"\(V_B = \sqrt{2gh} - g \times \frac{h}{\sqrt{2gh}} = \sqrt{2gh} - \sqrt{\frac{gh}{2}}\)",
    r"\(= \sqrt{gh}\left[\sqrt{2} - \frac{1}{\sqrt{2}}\right] = \sqrt{\frac{gh}{2}}\)",
    "conserving linear momentum just before and just after collision",
    r"\(m\sqrt{\frac{gh}{2}} - m\sqrt{\frac{gh}{2}} = 2mV\)",
    r"\([V = 0]\)",
    r"height from ground where collision takes place \(= h_1 = h - \frac{1}{2}gt_1^2\)",
    r"\(= h - \frac{1}{2}g\cdot\frac{h}{2g} = \frac{3h}{4}\)",
    r"time taken \(= \sqrt{\frac{2h_1}{g}} = \sqrt{\frac{2}{g}\cdot\frac{3h}{4}} = \sqrt{\frac{3h}{2g}}\)"))

at(10)

q(16, "Waves",
  p(r"A transverse wave travels on a taut steel wire with a velocity of v when tension in it is \(2.06 \times 10^4\) N. When the tension is changed to T, the velocity changed to v/2. The value of T is closed to :"),
  opts(r"\(30.5 \times 10^4\ \text{N}\)", r"\(5.15 \times 10^3\ \text{N}\)",
       r"\(2.50 \times 10^4\ \text{N}\)", r"\(10.2 \times 10^2\ \text{N}\)"),
  ["B"],
  p(r"\(V \propto \sqrt{\text{Tension}}\)",
    r"\(\Rightarrow \frac{V}{V/2} = \sqrt{\frac{2.06 \times 10^4}{T}}\)",
    r"\(\Rightarrow 2 = \sqrt{\frac{2.06 \times 10^4}{T}}\)",
    r"\(\Rightarrow 4 = \frac{2.06 \times 10^4}{T}\)",
    r"\(\Rightarrow T = \frac{2.06}{4} \times 10^4\)",
    r"\(\Rightarrow T = \frac{20.6}{4} \times 10^3\)",
    r"\(= 5.15 \times 10^3\ \text{N}\)"))

q(17, "Moving Charges and Magnetism",
  p(r"A galvanometer having a coil resistance 100 \(\Omega\) gives a full scale deflection when a current of 1 mA is passed through it. What is the value of the resistance which can convert this galvanometer into a voltmeter giving full scale deflection for a potential difference of 10 V ?"),
  opts(r"\(8.9\ \text{k}\Omega\)", r"\(7.9\ \text{k}\Omega\)", r"\(9.9\ \text{k}\Omega\)", r"\(10\ \text{k}\Omega\)"),
  ["C"],
  p(img(17, 10, (185, 1240, 415, 1330), "a galvanometer G of resistance Rg in series with a resistance Rs, with 10 V across the combination"),
    r"\(10 = (1\ \text{mA}) \times (100 + R_s)\)",
    r"\(\Rightarrow 10{,}000 = 100 + R_s\)",
    r"\(\Rightarrow R_s = 9.9\ \text{k}\Omega\)"))

at(11)

q(18, "Electromagnetic Induction",
  p(r"As shown in the figure, a battery of emf \(\epsilon\) is connected to an inductor L and resistance R in series. The switch is closed at t = 0. The total charge that flows from battery between t = 0 and \(t = t_C\) (\(t_C\) is the time constant of the circuit) is :",
    img(18, 11, (490, 185, 735, 335), "a series circuit of a battery of emf epsilon, a switch S, an inductor L and a resistor R")),
  opts(r"\(\frac{\epsilon R}{eL^2}\)", r"\(\frac{\epsilon L}{eR^2}\)", r"\(\frac{\epsilon L}{R^2}\)", r"\(\frac{\epsilon L}{R^2}\left(1 - \frac{1}{e}\right)\)"),
  ["B"],
  p(r"\(i = \frac{\epsilon}{R}\left(1 - e^{-t/t_c}\right)\)",
    r"\(\int_0^Q dq = \int_0^{t_c}\frac{\epsilon}{R}\left(1 - e^{-t/t_c}\right)dt\)",
    r"\(Q = \frac{\epsilon}{R}\left[t - \frac{e^{-t/t_c}}{\left(\frac{-1}{t_c}\right)}\right]_0^{t_c}\)",
    r"\(= \frac{\epsilon}{R}\left[(t_c + t_c e^{-1}) - (0 + t_c)\right]\)",
    r"\(= \frac{\epsilon}{R}t_c\cdot\frac{1}{e}\)",
    r"\(= \frac{\epsilon}{R}\cdot\frac{L}{R}\cdot\frac{1}{e}\)",
    r"\(= \frac{\epsilon L}{eR^2}\)"))

q(19, "Wave Optics",
  p(r"In a double-slit experiment, at a certain point on the screen the path difference between the two interfering waves is \(\frac{1}{8}\)th of a wavelength. The ratio of the intensity of light at that point to that at the centre of a bright fringe is :"),
  opts("0.568", "0.853", "0.672", "0.760"),
  ["B"],
  p(r"\(\Delta X = \frac{\lambda}{8}\)",
    r"\(\Delta\phi = \frac{2\pi}{\lambda}\Delta X = \frac{2\pi}{\lambda}\cdot\frac{\lambda}{8} = \frac{\pi}{4}\)",
    r"\(I = 4I_0\cos^2\left(\frac{\Delta\phi}{2}\right)\)",
    r"\(= 4I_0\cos^2\left(\frac{\pi}{8}\right)\)",
    r"\(\frac{I}{I_{centre}} = \cos^2\left(\frac{\pi}{8}\right) = 0.853\)"))

at(12)

q(20, "Electromagnetic Waves",
  p(r"A plane electromagnetic wave of frequency 25 GHz is propagating in vacuum along the z-direction. At a particular point in space and time, the magnetic field is given by \(\vec{B} = 5 \times 10^{-8}\hat{j}\) T. The corresponding electric field \(\vec{E}\) is (speed of light \(c = 3 \times 10^8\ \text{ms}^{-1}\))"),
  opts(r"\(1.66 \times 10^{-16}\hat{i}\ \text{V/m}\)", r"\(15\hat{i}\ \text{V/m}\)",
       r"\(-1.66 \times 10^{-16}\hat{i}\ \text{V/m}\)", r"\(-15\hat{i}\ \text{V/m}\)"),
  ["B"],
  p(r"\(\vec{B} = 5 \times 10^{-8}\hat{j}\)",
    r"wave propagates in the direction of \(\vec{E} \times \vec{B}\)",
    r"\(\therefore \vec{E}\) is in positive X-direction",
    r"\(E = cB\)",
    r"\(= 3 \times 10^8 \times 5 \times 10^{-8}\)",
    r"\(= 15\)"))

q(21, "Thermal Properties of Matter",
  p("Three containers C<sub>1</sub>, C<sub>2</sub> and C<sub>3</sub> have water at different temperatures. The table below shows the final temperature T when different amounts of water (given in liters) are taken from each container and mixed (assume no loss of heat during the process)",
    img(21, 12, (185, 638, 578, 858), "table of the water taken from containers C1, C2 and C3 and the final temperature T: row 1: 1 l from C1 and 2 l from C2 give 60 degrees C; row 2: 1 l from C2 and 2 l from C3 give 30 degrees C; row 3: 2 l from C1 and 1 l from C3 give 60 degrees; row 4: 1 l from each of C1, C2 and C3 give theta"),
    r"The value of \(\theta\) (in \(^\circ\)C to the nearest integer) is ______"),
  [],
  {"value": 50, "tolerance": 0},
  p(r"Let containers \(C_1, C_2, C_3\) contain water at \(\theta_1, \theta_2\) and \(\theta_3\) temperatures respectively.",
    r"(i) \(1 \times (\theta_1 - 60) + 2(\theta_2 - 60) = 0\)",
    r"\(\Rightarrow \theta_1 + 2\theta_2 = 180\) ... (1)",
    r"(ii) \(1(\theta_2 - 30) + 2(\theta_3 - 30) = 0\)",
    r"\(\Rightarrow \theta_2 + 2\theta_3 = 90\) ... (2)",
    r"(iii) \(2(\theta_1 - 60) + 1 \times (\theta_3 - 60) = 0\)",
    r"\(\Rightarrow 2\theta_1 + \theta_3 = 180\) ... (3)",
    r"from (1), (2), (3): \(\theta_1 = 80^\circ\text{C}\), \(\theta_2 = 50^\circ\text{C}\), \(\theta_3 = 20^\circ\text{C}\)",
    r"(iv) \(1 \times (\theta_1 - \theta) + 1 \times (\theta_2 - \theta) + 1(\theta_3 - \theta) = 0\)",
    r"\(\theta_1 + \theta_2 + \theta_3 = 3\theta\)",
    r"\(\theta = \frac{\theta_1 + \theta_2 + \theta_3}{3} = 50^\circ\text{C}\)"))

at(13)

q(22, "Current Electricity",
  p(r"The series combination of two batteries, both of the same emf 10 V, but different internal resistance of 20 \(\Omega\) and 5 \(\Omega\), is connected to the parallel combination of two resistors 30 \(\Omega\) and R \(\Omega\). The voltage difference across the battery of internal resistance 20 \(\Omega\) is zero, the value of R (in \(\Omega\)) is ______"),
  [],
  {"value": 30, "tolerance": 0},
  p(img(22, 13, (460, 250, 760, 445), "two 10 V batteries with internal resistances 20 ohm and 5 ohm in series, connected across the parallel combination of a 30 ohm resistor and a resistor R; the current I is marked"),
    r"\(10 - I \times 20 = 0 \Rightarrow I = 0.5\ \text{A}\)",
    "also,",
    r"\(I = \frac{20}{20 + 5 + \frac{30R}{30 + R}} = \frac{1}{2}\)",
    r"\(\Rightarrow 40 = 25 + \frac{30R}{30 + R}\)",
    r"\(\Rightarrow 15 = \frac{30R}{30 + R}\)",
    r"\(\Rightarrow 30 + R = 2R\)",
    r"\(\Rightarrow R = 30\ \Omega\)"))

q(23, "Motion in a Straight Line",
  p(r"A ball is dropped from the top of a 100 m high tower on a planet. In the last \(\frac{1}{2}\) s before hitting the ground, it covers a distance of 19 m. Acceleration due to gravity (in \(\text{ms}^{-2}\)) near the surface on that planet is ______."),
  [],
  {"value": 8, "tolerance": 0},
  p(r"Let, the time taken by ball to hit the ground be 't'",
    r"\(h = 100 = \frac{1}{2}gt^2\) ... (1)",
    r"\(19 = \frac{1}{2}gt^2 - \frac{1}{2}g\left(t - \frac{1}{2}\right)^2\)",
    r"\(= \frac{1}{2}g\left(2t - \frac{1}{2}\right) \times \frac{1}{2}\) ... (2)",
    r"from (2) \(152 = g(4t - 1)\)",
    r"\(\Rightarrow t = \frac{1}{4}\left(1 + \frac{152}{g}\right)\)",
    "putting into (1)",
    r"\(100 = \frac{1}{2}g\cdot\frac{1}{16}\left(1 + \frac{152}{g}\right)^2\)",
    "solving this equation, we get",
    r"\(g = 8\ \text{m/s}^2\)"))

at(14)

q(24, "Gravitation",
  p(r"An asteroid is moving directly towards the centre of the earth. When at a distance of 10 R (R is the radius of the earth) from the earths centre, it has a speed of 12 km/s. Neglecting the effect of earths atmosphere, what will be the speed of the asteroid when it hits the surface of the earth (escape velocity from the earth is 11.2 km/s) ? Give your answer to the nearest integer in kilometer /s ______"),
  [],
  {"value": 16, "tolerance": 0},
  p(r"\(U_1 + K_1 = U_2 + K_2\)",
    r"\(\Rightarrow \frac{-GMm}{10R} + \frac{1}{2}mV_1^2 = \frac{-GMm}{R} + \frac{1}{2}mV_2^2\)",
    r"\(\Rightarrow \frac{1}{2}V_2^2 = \frac{1}{2}V_1^2 + \frac{GM}{R} - \frac{GM}{10R}\)",
    r"\(\Rightarrow V_2^2 = V_1^2 + \frac{9}{5}\frac{GM}{R}\)",
    r"\(= 144 + \frac{9}{5}\frac{GM}{R}\) ... (1)",
    r"Given: \(V_e = 11.2\ \text{km/s}\)",
    r"\(\Rightarrow \sqrt{\frac{2GM}{R}} = 11.2\)",
    r"\(\Rightarrow \frac{GM}{R} = \frac{(11.2)^2}{2}\) ... (2)",
    "from (1) & (2)",
    r"\(V_2 = 16.028\ \text{km/s}\)",
    r"\(\approx 16\ \text{km/s}\)"))

q(25, "Atoms",
  p(r"The first member of the Balmer series of hydrogen atom has a wavelength of the 6561 \(\mathrm{\AA}\). The wavelength of the second member of the Balmer series (in nm) is ___________."),
  [],
  {"value": 486, "tolerance": 0},
  p(r"\(\frac{1}{\lambda_1} = RZ^2\left(\frac{1}{2^2} - \frac{1}{3^2}\right) = \frac{5}{36}RZ^2\)",
    r"\(\frac{1}{\lambda_2} = RZ^2\left(\frac{1}{2^2} - \frac{1}{4^2}\right) = \frac{12}{64}RZ^2\)",
    r"\(\Rightarrow \frac{\lambda_2}{\lambda_1} = \frac{5}{36} \times \frac{64}{12} = \frac{20}{27}\)",
    r"\(\Rightarrow \lambda_2 = \frac{20}{27}\lambda_1\)",
    r"\(= \frac{20}{27} \times 6561\ \mathrm{\AA}\)",
    r"\(= 486\ \text{nm}\)"))

paper.save()
