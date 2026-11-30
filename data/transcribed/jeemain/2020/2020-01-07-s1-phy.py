"""7 Jan 2020 Shift 1, Physics (Q1-Q25), from Career Point's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2020-01-07-s1-phy")
q, img, at = paper.q, paper.img, paper.at

at(1)

q(1, "System of Particles and Rotational Motion",
  p("Three point particles of masses 1.0 kg, 1.5 kg and 2.5 kg are placed at three corners of a right angle triangle of sides 4.0 cm, 3.0 cm and 5.0 cm as shown in the figure. The center of mass of the system is at a point -",
    img(1, 1, (440, 490, 780, 700), "right-angled triangle with the 2.5 kg mass at the top corner, the 1.0 kg mass at the bottom left corner and the 1.5 kg mass at the bottom right corner; the vertical side is 4 cm, the base 3 cm and the hypotenuse 5 cm")),
  opts("1.5 cm right and 1.2 cm above 1 kg mass", "2.0 cm right and 0.9 cm above 1 kg mass",
       "0.9 cm right and 2.0 cm above 1 kg mass", "0.6 cm right and 2.0 cm above 1 kg mass"),
  ["C"],
  p(img(1, 1, (180, 900, 500, 1150), "the same triangle with axes: the origin at the 1.0 kg mass at the bottom left, the x-axis along the 3 cm base through the 1.5 kg mass and the y-axis along the 4 cm side through the 2.5 kg mass"),
    r"\(x_{cm} = \frac{2.5 \times 0 + 1.5 \times 3 + 1 \times 0}{2.5 + 1 + 1.5}\)",
    r"\(x_{cm} = 0.9\ \text{cm}\)",
    r"\(y_{cm} = \frac{2.5 \times 4 + 1 \times 0 + 1.5 \times 0}{5}\)",
    r"\(y_{cm} = 2.0\ \text{cm}\)"))

at(2)

q(2, "Wave Optics",
  p(r"Visible light of wavelength \(6000 \times 10^{-8}\) cm falls normally on a single slit and produces a diffraction pattern. It is found that the second diffraction minimum is at \(60^\circ\) from the central maximum. If the first minimum is produced at \(\theta_1\), then \(\theta_1\) is close to -"),
  opts(r"\(45^\circ\)", r"\(20^\circ\)", r"\(30^\circ\)", r"\(25^\circ\)"),
  ["D"],
  p(r"For 2nd minima",
    r"\(d \sin\theta = 2\lambda\)",
    r"\(d \sin 60^\circ = 2\lambda\)",
    r"\(\Rightarrow \frac{\lambda}{d} = \frac{\sqrt{3}}{4}\)",
    r"For 1st minima",
    r"\(\Rightarrow d \sin\theta = \lambda\)",
    r"\(\sin\theta = \frac{\lambda}{d} = \frac{\sqrt{3}}{4}\)",
    r"\(\theta \approx 25^\circ\)"))

q(3, "Atoms",
  p(r"The time period of revolution of electron in its ground state orbit in a hydrogen atom is \(1.6 \times 10^{-16}\) s. The frequency of revolution of the electron in its first excited state (in \(\text{s}^{-1}\)) is -"),
  opts(r"\(1.6 \times 10^{14}\)", r"\(5.6 \times 10^{12}\)", r"\(6.2 \times 10^{15}\)", r"\(7.8 \times 10^{14}\)"),
  ["D"],
  p(r"\(\frac{2\pi r}{v} \propto \frac{n^2/z}{z/n}\)",
    r"\(\frac{r}{v} \propto \frac{n^3}{z^2}\)",
    r"\(\frac{1}{f} \propto \frac{n^3}{z^2}\)",
    r"\(f \propto \frac{z^2}{n^3}\)",
    r"\(f_2 = \frac{1}{8} f_1\)",
    r"\(= \frac{1}{8} \times \frac{1}{1.6 \times 10^{-16}}\)",
    r"\(f_2 = 7.8 \times 10^{14}\)"))

q(4, "Thermodynamics",
  p(r"A litre of dry air at STP expands adiabatically to volume of 3 litres. If \(\gamma = 1.40\), the work done by air is : (\(3^{1.4} = 4.6555\)) [Take air to be an ideal gas]"),
  opts("100.8 J", "48 J", "90.5 J", "60.7 J"),
  ["C"],
  p(r"\(P_i V_i^\gamma = P_f V_f^\gamma\)",
    r"\(P_f = \frac{P_i}{3^\gamma} = \frac{10^5}{3^{1.4}}\)",
    r"\(\Delta w = \frac{P_f V_f - P_i V_i}{1 - \gamma}\)",
    r"\(= \frac{\frac{10^5}{3^{1.4}} \times 3 \times 10^{-3} - 10^5 \times 10^{-3}}{1 - 1.4}\)",
    r"\(\Delta w \approx 90.5\ \text{J}\)"))

at(3)

q(5, "Electromagnetic Induction",
  p(r"A long solenoid of radius R carries a time (t) - dependent current \(I(t) = I_0 t(1 - t)\). A ring of radius 2R is placed coaxially near its middle. During the time interval \(0 \leq t \leq 1\), the induced current (\(I_R\)) and the induced EMF(\(V_R\)) in the ring change as -"),
  opts(r"Direction of \(I_R\) remains unchanged and \(V_R\) is maximum at t = 0.5",
       r"At t = 0.25 direction of \(I_R\) reverses and \(V_R\) is maximum",
       r"Direction of \(I_R\) remains unchanged and \(V_R\) is zero at t = 0.25",
       r"At t = 0.5 direction of \(I_R\) reverses and \(V_R\) is zero"),
  ["D"],
  p(r"\(I = I_0 t(1 - t) = I_0 t - I_0 t^2\)",
    r"\(\phi = \mu_0 n I A\)",
    r"\(V_R = -\frac{d\varphi}{dt} = \mu_0 n A (I_0 - 2 I_0 t)\)",
    r"\(V_R = 0\) at t = 0.5",
    r"\(I_R = \frac{V_R}{\text{Resistance}} = \frac{\mu_0 n A (I_0 - 2 I_0 t)}{\text{Resistance}}\)",
    r"after t = 0.5 \(I_R\) reverses its direction"))

q(6, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p("Which of the following gives a reversible operation ?"),
  opts(img(6, 3, (215, 1070, 345, 1140), "logic gate with two inputs and a bubble at the output, shaped like an OR gate (NOR gate)"),
       img(6, 3, (430, 1070, 560, 1140), "logic gate with two inputs, shaped like an OR gate without an output bubble (OR gate)"),
       img(6, 3, (645, 1070, 775, 1140), "logic gate with two inputs and a bubble at the output, shaped like an AND gate (NAND gate)"),
       img(6, 3, (860, 1070, 990, 1140), "NOR gate (OR shape with an output bubble) with its two inputs joined into a single input")),
  ["D"],
  p(img(6, 3, (255, 1210, 410, 1375), "gate with the two inputs joined as A and output B, with its truth table: A = 0 gives B = 1 and A = 1 gives B = 0"),
    "It will behave as a NOT gate. Hence gives reversible operation."))

at(4)

q(7, "System of Particles and Rotational Motion",
  p(img(7, 4, (185, 140, 330, 285), "a flywheel (disc) of mass m and radius r mounted on a wall with a string wound on it; the string hangs vertically down and carries a bob of mass m at its end"),
    "As shown in the figure, a bob of mass m is tied by massless string whose other end portion is wound on a fly wheel (disc) of radius r and mass m. When released from rest the bob starts falling vertically. When it has covered a distance of h, the angular speed of the wheel will be -"),
  opts(r"\(r\sqrt{\frac{3}{2gh}}\)", r"\(\frac{1}{r}\sqrt{\frac{4gh}{3}}\)", r"\(r\sqrt{\frac{3}{4gh}}\)", r"\(\frac{1}{r}\sqrt{\frac{2gh}{3}}\)"),
  ["B"],
  p(img(7, 4, (185, 535, 330, 760), "the disc of mass m and radius r with the string and the bob of mass m, which falls through a distance h shown by a vertical arrow"),
    "Energy conservation",
    r"\(mgh = \frac{1}{2}mv^2 + \frac{1}{2}I\omega^2\) ....(1)",
    r"\(\omega = \frac{v}{r}\) ....(2)",
    "Solving (1) &amp; (2), we get",
    r"\(\omega = \frac{1}{r}\sqrt{\frac{4gh}{3}}\)"))

q(8, "Electric Charges and Fields",
  p(r"Two infinite planes each with uniform surface charge density \(+\sigma\) are kept in such a way that the angle between them is \(30^\circ\). The electric field in the region shown between them is given by -",
    img(8, 4, (180, 1125, 440, 1225), "two planes seen edge-on, both with charge density +sigma, meeting at an angle of 30 degrees, one along the x-axis and the other inclined above it; x and y axes are drawn to the right")),
  opts(r"\(\frac{\sigma}{2\epsilon_0}\left[(1 + \sqrt{3})\hat{y} + \frac{\hat{x}}{2}\right]\)",
       r"\(\frac{\sigma}{\epsilon_0}\left[\left(1 + \frac{\sqrt{3}}{2}\right)\hat{y} + \frac{\hat{x}}{2}\right]\)",
       r"\(\frac{\sigma}{2\epsilon_0}\left[(1 + \sqrt{3})\hat{y} - \frac{\hat{x}}{2}\right]\)",
       r"\(\frac{\sigma}{2\epsilon_0}\left[\left(1 - \frac{\sqrt{3}}{2}\right)\hat{y} - \frac{\hat{x}}{2}\right]\)"),
  ["D"],
  p(img(8, 5, (180, 170, 440, 310), "the two planes with a point P between them; the field from the horizontal plane points up and the field from the inclined plane points away from it, down and to the left"),
    img(8, 5, (180, 335, 380, 520), "the two field vectors at P, each of magnitude sigma over 2 epsilon-0: one vertical upward and one pointing down-left at 30 degrees to the vertical"),
    img(8, 5, (170, 530, 470, 735), "the resultant components at P: vertical upward sigma over 2 epsilon-0 times (1 minus root 3 over 2), and horizontal leftward sigma over 2 epsilon-0 times 1/2"),
    r"\(= \frac{\sigma}{2\epsilon_0}\left[\left(1 - \frac{\sqrt{3}}{2}\right)\hat{y} - \frac{\hat{x}}{2}\right]\)"))

at(5)

q(9, "Wave Optics",
  p(r"A polarizer-analyser set is adjusted such that the intensity of light coming out of the analyser is just 10 % of the original intensity. Assuming that the polarizer-analyser set does not absorb any light, the angle by which the analyser need to be rotated further to reduce the output intensity to be zero, is -"),
  opts(r"\(90^\circ\)", r"\(45^\circ\)", r"\(18.4^\circ\)", r"\(71.6^\circ\)"),
  ["C"],
  p(r"\(I = I_0 \cos^2\theta\)",
    r"\(\frac{I_0}{10} = I_0 \cos^2\theta\)",
    r"\(\cos\theta = \frac{1}{\sqrt{10}}\)",
    r"\(\theta \approx 71.6\)",
    r"Hence, further \(18.4^\circ\) rotation reduce output intensity to be zero."))

at(6)

q(10, "Electrostatic Potential and Capacitance",
  p(img(10, 6, (170, 130, 305, 300), "a parallel plate capacitor drawn as two vertical plates with the space between them hatched, showing a dielectric filling it"),
    r"A parallel plate capacitor has plates of area A separted by distance 'd' between them. It is filled with a dielectric which has a dielectric constant that varies as \(k(x) = K(1 + \alpha x)\) where 'x' is the distance measured from one of the plates. If \((\alpha d) \ll 1\), the total capacitance of the system is best given by the expression :"),
  opts(r"\(\frac{AK\epsilon_0}{d}(1 + \alpha d)\)", r"\(\frac{A\epsilon_0 K}{d}\left(1 + \frac{\alpha^2 d^2}{2}\right)\)",
       r"\(\frac{AK\epsilon_0}{d}\left(1 + \frac{\alpha d}{2}\right)\)", r"\(\frac{A\epsilon_0 K}{d}\left(1 + \left(\frac{\alpha d}{2}\right)^2\right)\)"),
  ["C"],
  p(r"\(k(x) = K(1 + \alpha x)\)",
    img(10, 6, (185, 560, 385, 770), "the capacitor of plate area A and separation d, with a thin slab of thickness dx marked at distance x from the left plate"),
    r"\(dC_1 = \frac{K\epsilon_0 A}{dx}\)",
    r"\(dC_1 = \frac{K(1 + \alpha x)A\epsilon_0}{dx}\)",
    r"\(\frac{1}{C_{eq}} = \int \frac{1}{dC_1}\)",
    r"\(= \int_0^d \frac{dx}{KA(1 + \alpha x)\epsilon_0}\)",
    r"\(\frac{1}{C_{eq}} = \frac{1}{\epsilon_0 KA\alpha}\ell n\,(1 + \alpha d)\)",
    r"Using expansion of \(\ell n\,(1 + x)\) keeping \(x \ll 1\)",
    r"\(\frac{1}{C_{eq}} = \frac{1}{\epsilon_0 KA\alpha}\left(\alpha d - \frac{\alpha^2 d^2}{2}\right)\)",
    r"\(C_{eq} = \frac{\epsilon_0 KA}{d}\left(1 - \frac{\alpha d}{2}\right)^{-1} = \frac{\epsilon_0 KA}{d}\left(1 + \frac{\alpha d}{2}\right)\)"))

at(7)

q(11, "Gravitation",
  p(r"A satellite of mass m is launched vertically upwards with an initial speed u from the surface of the earth. After it reaches height R(R = radius of the earth), it ejects a rocket of mass \(\frac{m}{10}\) so that subsequently the satellite moves in a circular orbit. The kinetic energy of the rocket is (G is the gravitational constant; M is the mass of the earth) :"),
  opts(r"\(5m\left(u^2 - \frac{119}{200}\frac{GM}{R}\right)\)", r"\(\frac{m}{20}\left(u - \sqrt{\frac{2GM}{3R}}\right)^2\)",
       r"\(\frac{3m}{8}\left(u + \sqrt{\frac{5GM}{6R}}\right)^2\)", r"\(\frac{m}{20}\left(u^2 + \frac{113}{200}\frac{GM}{R}\right)\)"),
  ["A"],
  p(img(11, 7, (185, 370, 400, 540), "a satellite of mass m just above the surface of the earth (mass M, radius R) moving upward with speed u"),
    "Using energy conservation",
    r"\(\frac{1}{2}mu^2 - \frac{GMm}{R} = -\frac{GMm}{2R} + \frac{1}{2}mv^2\)",
    r"\(u^2 - \frac{2GM}{R} = -\frac{GM}{R} + v^2\)",
    r"\(u^2 - \frac{GM}{R} = v^2\)",
    "Again after ejecting rocket",
    r"\(\vec{P}_i = \vec{P}_f\)",
    img(11, 7, (185, 805, 450, 925), "momentum diagram: the satellite of mass m moving up with speed square root of GM over 2R splits into a mass 9m/10 moving to the left and a rocket of mass m/10 with velocity components v1 upward and v2 to the right"),
    r"\(\frac{9m}{10}\sqrt{\frac{GM}{2R}} = \frac{m}{10}v_2\) (\(\vec{p}\) conservation along tangent)",
    r"\(v_2 = 9\sqrt{\frac{GM}{2R}}\)",
    r"\(mv = \frac{m}{10}v_1\) (\(\vec{p}\) conservation along radius)",
    r"\(v_1 = 10v\)",
    r"K.E. of rocket \(= \frac{1}{2}\frac{m}{10}(v_1^2 + v_2^2)\)",
    r"\(= \frac{1}{2}\frac{m}{10}\left(100\left(u^2 - \frac{GM}{R}\right) + 81\frac{GM}{2R}\right)\)",
    r"\(= \frac{m}{20}\left(100u^2 - \frac{100GM}{R} + \frac{81GM}{2R}\right)\)",
    r"K.E. \(= 5m\left(u^2 - \frac{119}{200}\frac{GM}{R}\right)\)"))

at(8)

q(12, "Alternating Current",
  p("A LCR circuit behaves like a damped harmonic oscillator. Comparing it with a physical spring-mass damped oscillator having damping constant 'b', the correct equivalence would be -"),
  opts(r"\(L \leftrightarrow k,\ C \leftrightarrow b,\ R \leftrightarrow m\)", r"\(L \leftrightarrow m,\ C \leftrightarrow k,\ R \leftrightarrow b\)",
       r"\(L \leftrightarrow m,\ C \leftrightarrow \frac{1}{k},\ R \leftrightarrow b\)", r"\(L \leftrightarrow \frac{1}{b},\ C \leftrightarrow \frac{1}{m},\ R \leftrightarrow \frac{1}{k}\)"),
  ["C"],
  p("Spring mass damped oscillator",
    r"\(\frac{d^2x}{dt^2} + \frac{b}{m}\frac{dx}{dt} + \frac{k}{m}x = 0\) ....(1)",
    "For LC oscillations",
    r"\(L\frac{di}{dt} + iR + \frac{q}{C} = 0\)",
    r"\(\frac{d^2q}{dt^2} + \frac{R}{L}\frac{dq}{dt} + \frac{q}{LC} = 0\) ....(2)",
    "Comparing (1) &amp; (2)",
    r"\(b \leftrightarrow R\)",
    r"\(L \leftrightarrow m\)",
    r"\(\frac{1}{C} \leftrightarrow K\)"))

q(13, "Magnetism and Matter",
  p(r"Consider a circular coil of wire carrying constant current I, forming a magnetic dipole. The magnetic flux through an infinite plane that contains the circular coil and excluding the circular coil area is given by \(\phi_i\). The magnetic flux through the area of the circular coil area is given by \(\phi_0\). Which of the following option is correct ?"),
  opts(r"\(\phi_i \lt \phi_0\)", r"\(\phi_i \gt \phi_0\)", r"\(\phi_i = \phi_0\)", r"\(\phi_i = -\phi_0\)"),
  ["D"],
  p(img(13, 8, (185, 1120, 270, 1290), "a circular coil drawn in the middle of a large plane, shown as a tilted rectangle around the circle"),
    r"As, magnetic field lines forms a closed loop, hence each line from circular area will pass through outer area in opposite direction hence \(\phi_i = -\phi_0\)."))

at(9)

q(14, "Current Electricity",
  p(r"The current \(I_1\) (in A) flowing through \(1\Omega\) resistor in the following circuit is -",
    img(14, 9, (255, 140, 590, 405), "circuit with a 1 V cell: two 1 ohm resistors in parallel (current I1 in the upper one) in series with a 2 ohm resistor, and this branch in parallel with another 2 ohm resistor, both across the cell")),
  opts("0.2", "0.4", "0.25", "0.5"),
  ["A"],
  p(img(14, 9, (185, 515, 520, 770), "the same circuit with the current i1 marked in the upper 1 ohm resistor"),
    img(14, 9, (190, 815, 525, 1030), "equivalent circuit: a 2.5 ohm resistor and a 2 ohm resistor in parallel across the 1 V cell, with the total current 0.9 A marked"),
    r"\(I = \frac{V}{R_{eq}} = 1\left(\frac{2}{5} + \frac{1}{2}\right)\)",
    r"\(I = 0.9\ \text{A}\)",
    r"\(i_1 = \frac{I}{4.5} \times 2\)",
    img(14, 9, (185, 1215, 470, 1380), "the current i1 entering the two parallel 1 ohm resistors and splitting into i1/2 in each"),
    r"\(i = \frac{I}{4.5} = 0.2\ \text{A}\)"))

at(10)

q(15, "Waves",
  p(r"Speed of a transverse wave on a straight wire (mass 6.0 g, length 60 cm and area of cross-section \(1.0\ \text{mm}^2\)) is \(90\ \text{ms}^{-1}\). If the Young's modulus of wire is \(16 \times 10^{11}\ \text{Nm}^{-2}\), the extension of wire over its natural length is -"),
  opts("0.01 mm", "0.04 mm", "0.02 mm", "0.03 mm"),
  ["D"],
  p(r"\(v = \sqrt{\frac{T}{\mu}} = \sqrt{\frac{TA}{A\mu}}\)",
    r"Stress \(= \frac{T}{A} = Y \times \text{Strain} = \frac{Y\Delta L}{L}\)",
    r"\(\Rightarrow v = \sqrt{\frac{Y\Delta L}{L}\frac{A}{m/L}}\) (\(\because \mu = \frac{m}{L}\))",
    r"\(v = \sqrt{\frac{Y\Delta L A}{m}}\)",
    r"\(\Delta L = \frac{v^2 m}{YA}\)",
    r"\(= \frac{90 \times 90 \times 6 \times 10^{-3}}{16 \times 10^{11} \times 1 \times 10^{-6}}\)",
    r"\(\Delta L \approx 0.03\ \text{mm}\)"))

q(16, "Electromagnetic Waves",
  p(r"If the magnetic field in a plane electromagnetic wave is given by \(\vec{B} = 3 \times 10^{-8}\sin(1.6 \times 10^3 x + 48 \times 10^{10} t)\hat{j}\ \text{T}\), then what will be expression for electric field ?"),
  opts(r"\(\vec{E} = [9\sin(1.6 \times 10^3 x + 48 \times 10^{10} t)\hat{k}\ \text{V/m}]\)",
       r"\(\vec{E} = [60\sin(1.6 \times 10^3 x + 48 \times 10^{10} t)\hat{k}\ \text{V/m}]\)",
       r"\(\vec{E} = [3 \times 10^{-8}\sin(1.6 \times 10^3 x + 48 \times 10^{10} t)\hat{i}\ \text{V/m}]\)",
       r"\(\vec{E} = [3 \times 10^{-8}\sin(1.6 \times 10^3 x + 48 \times 10^{10} t)\hat{j}\ \text{V/m}]\)"),
  ["A"],
  p(r"\(E_0 = B_0 c\)",
    r"\(= (3 \times 10^{-8})(3 \times 10^8)\sin(\omega t + kx)\)",
    r"\(E_0 = 9\sin(1.6 \times 10^3 x + 48 \times 10^{10} t)\)"))

q(17, "Ray Optics and Optical Instruments",
  p("If we need a magnification of 375 from a compound microscope of tube length 150 mm and an objective of focal length 5 mm, the focal length of the eye-piece, should be close to -"),
  opts("12 mm", "33 mm", "22 mm", "2 mm"),
  ["C"],
  p(r"M.P. = 375",
    r"\(f_0 = 5\ \text{mm}\)",
    "Case-I",
    "If final image is at infinity",
    r"M.P. \(= \frac{1}{f_0}\left(\frac{D}{f_e}\right)\)",
    r"\(375 = \frac{150}{5}\left(\frac{250}{f_e}\right)\)",
    r"\(f_e = 20\)",
    "Case-2",
    "Near - point adjustment",
    r"M.P. \(= \frac{L_0}{f_0}\left(1 + \frac{D}{f_e}\right)\)",
    r"\(375 = \frac{150}{5}\left(1 + \frac{250}{f_e}\right)\)",
    r"\(f_e \approx 22\ \text{mm}\)"))

at(11)

q(18, "Work, Energy and Power",
  p(r"A 60 HP electric motor lifts an elevator having a maximum total load capacity of 2000 kg. If the frictional force on the elevator is 4000 N, the speed of the elevator at full load is close to : (1 HP = 746 W, g = \(10\ \text{ms}^{-2}\))"),
  opts(r"\(1.7\ \text{ms}^{-1}\)", r"\(1.9\ \text{ms}^{-1}\)", r"\(2.0\ \text{ms}^{-1}\)", r"\(1.5\ \text{ms}^{-1}\)"),
  ["B"],
  p(r"\(P = Fv + Mgv\)",
    r"Applied power \(= 4000 \times v + 20000\,v\)",
    r"\(60 \times 746 = 4000\,v + 20000\,v\)",
    r"\(v = 1.865\)",
    r"\(v \approx 1.9\ \text{m/s}\)"),
  note="The printed solution has 60 × 246 instead of 60 × 746; corrected to 746 W per HP as stated in the question.")

q(19, "System of Particles and Rotational Motion",
  p(r"The radius of gyration of a uniform rod of length \(\ell\), about an axis passing through a point \(\frac{\ell}{4}\) away from the centre of the rod, and perpendicular to it, is -"),
  opts(r"\(\sqrt{\frac{3}{8}}\ell\)", r"\(\frac{1}{8}\ell\)", r"\(\sqrt{\frac{7}{48}}\ell\)", r"\(\frac{1}{4}\ell\)"),
  ["C"],
  p("Radius of gyration",
    img(19, 11, (185, 985, 520, 1160), "a uniform rod drawn horizontally with its centre marked by a dot and a vertical axis through a point a distance l/4 to the left of the centre"),
    r"\(I = \frac{M\ell^2}{12} + M\left(\frac{\ell}{4}\right)^2\)",
    r"\(I = \frac{7}{48}M\ell^2\)",
    r"\(Mk^2 = \frac{7}{48}M\ell^2\)",
    r"\(k = \ell\sqrt{\frac{7}{48}}\)"))

at(12)

q(20, "Kinetic Theory",
  p(r"Two moles of an ideal gas with \(\frac{C_P}{C_V} = \frac{5}{3}\) are mixed with 3 moles of another ideal gas with \(\frac{C_P}{C_V} = \frac{4}{3}\). The value of \(\frac{C_P}{C_V}\) for the mixture is -"),
  opts("1.50", "1.42", "1.47", "1.45"),
  ["B"],
  p(r"\(\gamma_{mix} = \frac{n_1 C_{p_1} + n_2 C_{p_2}}{n_1 C_{v_1} + n_2 C_{v_2}}\)",
    r"\(C_p = \left(\frac{\gamma}{\gamma - 1}\right)R\)",
    r"\(C_v = \frac{R}{\gamma - 1}\)",
    r"\(\gamma_{mix} = \frac{n_1\frac{\gamma_1}{\gamma_1 - 1} + n_2\frac{\gamma_2}{\gamma_2 - 1}}{\frac{n_1}{\gamma_1 - 1} + \frac{n_2}{\gamma_2 - 1}}\)",
    r"\(n_1 = 2,\ \gamma_1 = \frac{5}{3},\ n_2 = 3,\ \gamma_2 = \frac{4}{3}\)",
    "We get",
    r"\(\gamma_{mix} = 1.42\)"))

q(21, "Dual Nature of Radiation and Matter",
  p(r"A beam of electromagnetic radiation of intensity \(6.4 \times 10^{-5}\ \text{W/cm}^2\) is comprised of wavelength, \(\lambda = 310\) nm. It falls normally on a metal (work function \(\phi = 2\text{eV}\)) of surface area of \(1\ \text{cm}^2\). If one in \(10^3\) photons ejects an electron, total number of electrons ejected in 1 s is \(10^x\). (hc = 1240 eVnm, \(1\text{eV} = 1.6 \times 10^{-19}\) J), then x is ........."),
  [],
  {"value": 11, "tolerance": 0},
  p(r"Energy of photon \(= \frac{1240}{310} = 4\text{eV}\)",
    "Energy is greater than work function",
    r"No. of photons \(= \frac{\text{Intensity}}{\text{Energy of one photon}}\)",
    r"\(= \frac{6.4 \times 10^{-5}}{4 \times 1.6 \times 10^{-19}} = 10^{14}\)",
    r"Total no. of electron \(= \frac{10^{14}}{10^3} = 10^{11}\)"))

at(13)

q(22, "Electromagnetic Induction",
  p(r"A loop ABCDEFA of straight edges has six corner points A(0, 0, 0), B(5, 0, 0), C(5, 5, 0), D(0, 5, 0), E(0, 5, 5) and F(0, 0, 5). The magnetic field in this region is \(\vec{B} = (3\hat{i} + 4\hat{k})\) T. The quantity of flux through the loop ABCDEFA (in Wb) is ..................."),
  [],
  {"value": 175, "tolerance": 0},
  p(img(22, 13, (185, 295, 430, 490), "three-dimensional axes with x to the right, y up and z toward the viewer, and two perpendicular square faces of the loop meeting along the y-axis; the field component 3i points through one face and 4k through the other"),
    "Area of plane = 25",
    r"\(\phi = (3 \times 25) + 4 \times 25 = 175\) weber"))

q(23, "Thermal Properties of Matter",
  p(r"A non-isotropic solid metal cube has coefficients of linear expansion as : \(5 \times 10^{-5}/^\circ\text{C}\) along the x-axis and \(5 \times 10^{-6}/^\circ\text{C}\) along the y and the z-axis. If the coefficient of volume expansion of the solid is \(C \times 10^{-6}/^\circ\text{C}\) then the value of C is ..................."),
  [],
  {"value": 60, "tolerance": 0},
  p("For non-isotropic",
    r"\(\gamma = \alpha_x + \alpha_y + \alpha_z\)",
    r"\(= 5 \times 10^{-5} + 5 \times 10^{-6} + 5 \times 10^{-6}\)",
    r"\(= 60 \times 10^{-6}\)",
    "Comparing, we get",
    r"C = 60"))

q(24, "Thermodynamics",
  p("A Carnot engine operates between two reservoirs of temperatures 900 K and 300 K. The engine performs 1200 J of work per cycle. The heat energy (in J) delivered by the engine to the low temperature reservoir, in a cycle, is ..................."),
  [],
  {"value": 600, "tolerance": 0},
  p(r"\(\eta = 1 - \frac{T_L}{T_H}\)",
    r"\(= 1 - \frac{300}{900}\)",
    r"\(\frac{w}{Q_s} = \frac{2}{3}\)",
    r"\(Q_s = \frac{3}{2}w\)",
    r"\(= \frac{3}{2} \times 1200\)",
    r"\(Q_s = 1800\ \text{J}\)",
    r"Rejected \(= Q_s - w = 1800 - 1200 = 600\ \text{J}\)"))

at(14)

q(25, "Work, Energy and Power",
  p(r"A particle (m = 1 kg) slides down a frictionless track (AOC) starting from rest at a point A (height 2 m). After reaching C, the particle continues to move freely in air as a projectile. When it reaching its highest point P (height 1 m), the kinetic energy of the particle (in J) is : (Figure drawn is schematic and not to scale; take \(g = 10\ \text{ms}^{-2}\)) ...................",
    img(25, 14, (185, 250, 465, 450), "a curved frictionless track with its lowest point O on the height axis; the particle starts at A, 2 m above O on the left, slides down and up the right side to C, then moves as a projectile along a dashed path to its highest point P")),
  [],
  {"value": 10, "tolerance": 0},
  p(img(25, 14, (185, 530, 420, 665), "the track with a horizontal dashed line at the starting height and another 1 m below it at the height of the highest point P"),
    r"K.E. \(= \Delta\)P.E.",
    r"\(= mgh\)",
    r"\(= 1 \times 10 \times 1 = 10\) Joule."))

paper.save()
