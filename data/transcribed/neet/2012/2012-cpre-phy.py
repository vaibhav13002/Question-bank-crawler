"""AIPMT 2012 (Preliminary, 1 April 2012, code D), Physics (Q1 - Q50 as printed), from Resonance's paper with answers and solutions."""
from transcribe.kit import Paper, opts, p

paper = Paper("2012-cpre-phy")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(1, "Atoms",
  p("Electron in hydrogen atom first jumps from third excited state to second excited state and then from second excited to the first excited state. The ratio of the wavelength \\(\\lambda_1 : \\lambda_2\\) emitted in the two cases is"),
  opts("7/5", "27/20", "27/5", "20/7"),
  ["D"],
  p(img(1, 2, (170, 310, 480, 530), "energy levels n = 4, 3 and 2 with the transition n = 4 to 3 emitting E1 = hc/lambda1 and n = 3 to 2 emitting E2 = hc/lambda2"),
    r"\(E_1 = \frac{hc}{\lambda_1} = 13.6\left[\frac{1}{(3)^2} - \frac{1}{(4)^2}\right]\)",
    r"\(E_2 = \frac{hc}{\lambda_2} = 13.6\left[\frac{1}{(2)^2} - \frac{1}{(3)^2}\right]\)",
    r"dividing \(\frac{2}{1}\)",
    r"\(\frac{\lambda_1}{\lambda_2} = \frac{\frac{1}{4} - \frac{1}{9}}{\frac{1}{9} - \frac{1}{16}} = \frac{20}{7}\)"),
  note="Answer: the paper prints (3) and Resonance's code D key gives (2), but the printed working gives lambda1 : lambda2 = 20/7, which is option (4); (4) is correct because lambda is proportional to 1/(1/n1^2 - 1/n2^2), so lambda1/lambda2 = (1/4 - 1/9)/(1/9 - 1/16) = 20/7.")

q(2, "Waves",
  p(r"When a string is divided into three segments of length \(\ell_1, \ell_2\) and \(\ell_3\) the fundamental frequencies of these three segments are \(\nu_1, \nu_2\) and \(\nu_3\) respectively. The original fundamental frequency (\(\nu\)) of the string is"),
  opts(r"\(\sqrt{\nu} = \sqrt{\nu_1} + \sqrt{\nu_2} + \sqrt{\nu_3}\)",
       r"\(\nu = \nu_1 + \nu_2 + \nu_3\)",
       r"\(\frac{1}{\nu} = \frac{1}{\nu_1} + \frac{1}{\nu_2} + \frac{1}{\nu_3}\)",
       r"\(\frac{1}{\sqrt{\nu}} = \frac{1}{\sqrt{\nu_1}} + \frac{1}{\sqrt{\nu_2}} + \frac{1}{\sqrt{\nu_3}}\)"),
  ["C"],
  p("Fundamental frequency is given by",
    r"\(\nu = \frac{1}{2\ell}\sqrt{\frac{T}{\mu}} \Rightarrow \nu \propto \frac{1}{\ell}\)",
    r"Here \(\ell = \ell_1 + \ell_2 + \ell_3\) so \(\frac{1}{\nu} = \frac{1}{\nu_1} + \frac{1}{\nu_2} + \frac{1}{\nu_3}\)"))

at(3)

q(3, "Dual Nature of Radiation and Matter",
  p(r"A 200 W sodium street lamp emits yellow light of wavelength 0.6 \(\mu\)m. Assuming it to be 25% efficient in converting electrical energy to light, the number of photons of yellow light it emits per second is."),
  opts(r"\(1.5 \times 10^{20}\)", r"\(6 \times 10^{18}\)", r"\(62 \times 10^{20}\)", r"\(3 \times 10^{19}\)"),
  ["A"],
  p("Given that",
    r"\(\left(\frac{hc}{\lambda}\right) \times N = 200 \times \frac{25}{100}\)",
    r"\(N = \frac{200 \times 25}{100} \times \frac{\lambda}{hc} = \frac{200 \times 25 \times 0.6 \times 10^{-6}}{100 \times 6.2 \times 10^{-34} \times 3 \times 10^8}\)",
    r"\(= 1.5 \times 10^{20}\)"))

q(4, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p("Two ideal diodes are connected to a battery as shown in the circuit. The current supplied by the battery is :",
    img(4, 3, (385, 700, 560, 870), "a 5 V battery in a loop with two parallel branches: diode D1 forward biased in series with a 10 ohm resistor, and diode D2 reverse biased in series with a 20 ohm resistor")),
  opts("0.75 A", "zero", "0.25 A", "0.5 A"),
  ["D"],
  p(r"Here \(D_1\) is in forward bias and \(D_2\) is in reverse bias so",
    r"\(I = \frac{V}{R} = \frac{5}{10} = \frac{1}{2}\) Amp."))

q(5, "System of Particles and Rotational Motion",
  p("When a mass is rotating in a plane about a fixed point, its angular momentum is directed along :"),
  opts("a line perpendicular to the plane of rotation",
       r"the line making an angle of \(45^\circ\) to the plane of rotation.",
       "the radius",
       "the tangent to the orbit."),
  ["A"],
  p("It's always in axial direction"))

at(4)

q(6, "Electric Charges and Fields",
  p(r"An electric dipole of moment \(p\) is placed in an electric field of intensity \(E\). The dipole acquires a position such that the axis of the dipole makes an angle \(\theta\) with the direction of the field. Assuming that the potential energy of the dipole to be zero when \(\theta = 90^\circ\), the torque and the potential energy of the dipole will respectively be :"),
  opts(r"\(pE\sin\theta, -pE\cos\theta\)", r"\(pE\sin\theta, -2pE\cos\theta\)", r"\(pE\sin\theta, 2pE\cos\theta\)", r"\(pE\cos\theta, -pE\cos\theta\)"),
  ["A"],
  p(r"\(\tau = PE\sin\theta\)", r"\(U = -PE\cos\theta\)"))

q(7, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p(r"In a CE transistor amplifier, the audio signal voltage across the collector resistance of 2 k\(\Omega\) is 2 V. If the base resistance is 1 k\(\Omega\) and the current amplification of the transistor is 100, the input signal voltage is :"),
  opts("0.1 V", "1.0 V", "1 mV", "10 mV"),
  ["D"],
  p(img(7, 4, (170, 600, 720, 880), "a common-emitter transistor circuit with input across the base resistance R_B and the output across the collector resistance R_C, O/P = 2 volt"),
    r"\(V_0 = I_C R_C = 2\)",
    r"\(I_C = \frac{2}{2 \times 10^3} = 10^{-3}\) Amp",
    r"Current gain \(= \frac{I_C}{I_B} = 100\)",
    r"\(I_B = \frac{I_C}{100} = \frac{10^{-3}}{100} = 10^{-5}\) Amp",
    r"\(V_i = R_B I_B = 1 \times 10^3 \times 10^{-5} = 10^{-2}\) Volt \(= 10\) mV"))

at(5)

q(8, "Electromagnetic Induction",
  p(r"A coil of resistance 400 \(\Omega\) is placed in a magnetic field. If the magnetic flux \(\phi\) (wb) linked with the coil varies with time t (sec) as \(\phi = 50t^2 + 4\). The current in the coil at t = 2 sec is :"),
  opts("0.5 A", "0.1 A", "2 A", "1 A"),
  ["A"],
  p(r"Induced e.m.f. \(\varepsilon = -\frac{d\phi}{dt} = -(100t)\)",
    r"induced current i at t = 2 sec. \(= \left|\frac{\varepsilon}{R}\right| = +\frac{100 \times 2}{400} = +0.5\) Amp"))

q(9, "Thermodynamics",
  p("A thermodynamic system is taken through the cycle ABCD as shown in figure. Heat rejected by the gas during the cycle is :",
    img(9, 5, (450, 585, 670, 790), "a rectangular P-V cycle A to B to C to D: A at (V, P), B at (3V, P), C at (3V, 2P), D at (V, 2P), traversed A to B, B to C, C to D, D to A")),
  opts("2 PV", "4 PV", r"\(\frac{1}{2}\)PV", "PV"),
  ["A"],
  p(r"In cyclic process \(\Delta U = 0\)",
    "So heat absorbed",
    r"\(\Delta Q = W\) = Area under the curve \(= -(2V)(P) = -2PV\)",
    "so heat rejected = 2PV"))

q(10, "Nuclei",
  p(r"If the nuclear radius of <sup>27</sup>Al is 3.6 Fermi, the approximate nuclear radius of <sup>64</sup>Cu in Fermi is :"),
  opts("2.4", "1.2", "4.8", "3.6"),
  ["C"],
  p(r"\(R = R_0 (A)^{1/3}\)",
    r"\(\frac{R_2}{R_1} = \left(\frac{A_2}{A_1}\right)^{1/3} = \left(\frac{64}{27}\right)^{1/3} = \frac{4}{3}\)",
    r"\(R_2 = 3.6 \times \frac{4}{3} = 4.8\) Fermi"))

at(6)

q(11, "Moving Charges and Magnetism",
  p(r"Two similar coils of radius R are lying concentrically with their planes at right angles to each other. The currents flowing in them are I and 2I, respectively. The resultant magnetic field induction at the centre will be:"),
  opts(r"\(\frac{\sqrt{5}\mu_0 I}{2R}\)", r"\(\frac{3\mu_0 I}{2R}\)", r"\(\frac{\mu_0 I}{2R}\)", r"\(\frac{\mu_0 I}{R}\)"),
  ["A"],
  p(img(11, 6, (170, 255, 490, 590), "two concentric circular coils in perpendicular planes with the field B1 of one directed horizontally and B2 of the other directed vertically at the centre"),
    r"\(B_1 = \frac{\mu_0 I}{2R}\)",
    r"\(B_2 = \frac{\mu_0 (2I)}{2R}\)",
    r"\(B_{net} = \sqrt{B_1^2 + B_2^2} = \frac{\mu_0 (2I)}{2R}\sqrt{1 + 4}\) ... \(= \frac{\sqrt{5}\mu_0 I}{2R}\)"))

q(12, "Work, Energy and Power",
  p(r"The potential energy of particle in a force field is \(U = \frac{A}{r^2} - \frac{B}{r}\), where A and B are positive constants and r is the distance of particle from the centre of the field. For stable equilibrium, the distance of the particle is :"),
  opts(r"\(B/2A\)", r"\(2A/B\)", r"\(A/B\)", r"\(B/A\)"),
  ["B"],
  p(r"for equilibrium \(\frac{dU}{dr} = 0 \Rightarrow \frac{-2A}{r^3} + \frac{B}{r^2} = 0\)",
    r"\(r = \frac{2A}{B}\)",
    r"for stable equilibrium \(\frac{d^2U}{dr^2}\) should be positive for the value of r.",
    r"here \(\frac{d^2U}{dr^2} = \frac{6A}{r^4} - \frac{2B}{r^3}\) is +ve value for \(r = \frac{2A}{B}\)"))

at(7)

q(13, "Ray Optics and Optical Instruments",
  p("When a biconvex lens of glass having refractive index 1.47 is dipped in a liquid, it acts as a plane sheet of glass. This implies that the liquid must have refractive index."),
  opts("equal to that of glass", "less then one", "greater than that of glass", "less then that of glass"),
  ["A"],
  p(r"\(\frac{1}{f} = \left(\frac{\mu_g}{\mu_m} - 1\right)\left(\frac{1}{R_1} - \frac{1}{R_2}\right)\)",
    r"here \(f = \infty\) so \(\frac{1}{f} = 0\) so \(\mu_g = \mu_m\)"))

q(14, "Motion in a Plane",
  p("The horizontal range and the maximum height of a projectile are equal. The angle of projection of the projectile is :"),
  opts(r"\(\theta = \tan^{-1}\left(\frac{1}{4}\right)\)", r"\(\theta = \tan^{-1}(4)\)", r"\(\theta = \tan^{-1}(2)\)", r"\(\theta = 45^\circ\)"),
  ["B"],
  p("Horizontal range",
    r"\(R = \frac{u^2\sin 2\theta}{g}\) ......(1)",
    "maximum height",
    r"\(H = \frac{u^2\sin^2\theta}{2g}\) ......(2)",
    "here (1) = (2)",
    r"\(\frac{u^2\sin 2\theta}{g} = \frac{u^2\sin^2\theta}{2g}\)",
    r"\(2\sin\theta = \frac{\sin\theta}{2}\) ... i.e. \(4\cos\theta = \sin\theta\)",
    r"\(\theta = \tan^{-1}(4)\)"))

at(8)

q(15, "Alternating Current",
  p(r"In an electrical circuit R, L, C and an a.c. voltage source are all connected in series. When L is removed from the circuit, the phase difference between the voltage the current in the circuit is \(\pi/3\). If instead, C is removed from the circuit, the phase difference is again \(\pi/3\). The power factor of the circuit is :"),
  opts(r"\(1/2\)", r"\(1/\sqrt{2}\)", "1", r"\(\sqrt{3}/2\)"),
  ["C"],
  p(r"\(\frac{X_C}{R} = \tan\frac{\pi}{3}\), so \(X_C = R\tan\frac{\pi}{3}\) ......(1)",
    r"\(\frac{X_L}{R} = \tan\frac{\pi}{3}\), so \(X_L = R\tan\frac{\pi}{3}\) ......(2)",
    r"net impedance \(Z = \sqrt{R^2 + (X_L - X_C)^2} = R\)",
    r"power factor \(\cos\phi = \frac{R}{Z} = 1\)"))

q(16, "Thermal Properties of Matter",
  p("If the radius of a star is R and it acts as a black body, what would be the temperature of the star, in which the rate of energy production is Q ?",
    r"(\(\sigma\) stands for Stefan's constant)"),
  opts(r"\(Q/4\pi R^2\sigma\)", r"\((Q/4\pi R^2\sigma)^{-1/2}\)", r"\((4\pi R^2 Q/\sigma)^{1/4}\)", r"\((Q/4\pi R^2\sigma)^{1/4}\)"),
  ["D"],
  p(r"\(Q = \sigma e A T^4\)",
    r"\(T = \left[\frac{Q}{\sigma(4\pi R^2)}\right]^{1/4}\)",
    r"Here \(e = 1\), \(A = 4\pi R^2\)"))

at(9)

q(17, "Electromagnetic Induction",
  p("The current (I) in the inductance is varying with time according to the plot shown in figure.",
    img(17, 9, (240, 145, 480, 260), "graph of current I against t rising linearly from zero to a peak at T/2 and falling linearly back to zero at T"),
    "Which one of the following is the correct variation of voltage with time in the coil ?"),
  opts(img(17, 9, (170, 350, 390, 470), "option 1: voltage V against t as a triangular wave, rising to a peak at T/4 and falling to a negative trough at 3T/4"),
       img(17, 9, (600, 350, 790, 470), "option 2: voltage V against t as a single triangle peaking at T/2 and returning to zero at T"),
       img(17, 9, (170, 540, 390, 640), "option 3: voltage V against t as a sinusoid-like half arch above the axis for T/2 and a half arch below for the next T/2"),
       img(17, 9, (600, 530, 830, 660), "option 4: voltage V against t as a constant positive value for T/2 followed by a constant negative value for the next T/2")),
  ["D"],
  p(r"\(V = -L\frac{di}{dt}\)",
    r"Here \(\frac{di}{dt}\) is +ve for \(\frac{T}{2}\) time and \(\frac{di}{dt}\) is -ve for next \(\frac{T}{2}\) time so"))

q(18, "Moving Charges and Magnetism",
  p("A milli voltmeter of 25 milli volt range is to be converted into an ammeter of 25 ampere range. The value (in ohm) of necessary shunt will be :"),
  opts("0.001", "0.01", "1", "0.05"),
  ["A"],
  p(img(18, 9, (170, 1120, 500, 1280), "a galvanometer G in the main line with a shunt resistance S connected in parallel across it, total current I"),
    r"\(\frac{GS}{G + S} = \frac{V_G}{I} = \frac{25 \times 10^{-3}}{25}\)",
    r"\(\frac{GS}{G + S} = 0.001\ \Omega\)",
    r"Here \(S \ll G\) so \(S = 0.001\ \Omega\)"))

at(10)

q(19, "System of Particles and Rotational Motion",
  p("Two persons of masses 55 kg and 65 kg respectively, are at the opposite ends of a boat. The length of the boat is 3.0 m and weighs 100 kg. The 55 kg man walks up to the 65 kg man and sits with him. If the boat is in still water the centre of mass of the system shifts by :"),
  opts("3.0 m", "2.3 m", "zero", "0.75 m"),
  ["C"],
  p(img(19, 10, (170, 285, 490, 465), "a boat of mass 100 kg and length 3 m with a 55 kg man at the left end and a 65 kg man at the right end"),
    "There is no external force so com will not shift"))

q(20, "Nuclei",
  p("A mixture consists of two radioactive materials \\(A_1\\) and \\(A_2\\) with half lives of 20 s and 10 s respectively. Initially the mixture has 40 g of \\(A_1\\) and 160 g of \\(A_2\\). The amount of the two in the mixture will become equal after :"),
  opts("60 s", "80 s", "20 s", "40 s"),
  ["D"],
  p(r"\(N_1 = \frac{N_{01}}{(2)^{t/20}}\)",
    r"\(N_2 = \frac{N_{02}}{(2)^{t/10}}\)",
    r"\(N_1 = N_2\): \(\frac{40}{(2)^{t/20}} = \frac{160}{(2)^{t/10}}\)",
    r"\(2^{t/20} = 2^{\left(\frac{t}{10} - 2\right)}\)",
    r"\(\frac{t}{20} = \frac{t}{10} - 2\)",
    r"\(\frac{t}{20} = 2\)",
    "t = 40"))

at(11)

q(21, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p("C and Si both have same lattice structure, having 4 bonding electrons in each. However, C is insulator where as Si is intrinsic semiconductor. This is because :"),
  opts("In case of C the valence band is not completely filled at absolute zero temperature.",
       "In case of C the conduction band is partly filled even at absolute zero temperature.",
       "The four bonding electrons in the case of C lie in the second orbit, whereas in the case of Si they lie in the third.",
       "The four bonding electrons in the case of C lie in the third orbit, whereas for Si they lie in the fourth orbit."),
  ["C"],
  p(r"\(^6\)C = 1S<sup>2</sup>, 2S<sup>2</sup> 2P<sup>2</sup>",
    r"\(^{14}\)Si = 1S<sup>2</sup>, 2S<sup>2</sup> 2P<sup>6</sup>, 3S<sup>2</sup> 3P<sup>2</sup>",
    "As they are away from Nucleus, so effect of nucleus is low for Si even for Sn and Pb are almost metallic."))

q(22, "Gravitation",
  p("The height at which the weight of a body becomes 1/16<sup>th</sup>, its weight on the surface of earth (radius R), is :"),
  opts("5R", "15R", "3R", "4R"),
  ["C"],
  p(r"\(g' = \frac{g}{\left(1 + \frac{h}{R}\right)^2}\)",
    r"\(\frac{g}{16} = \frac{g}{\left(1 + \frac{h}{R}\right)^2}\)",
    r"\(\left(1 + \frac{h}{R}\right)^2 = 16\)",
    r"\(1 + \frac{h}{R} = 4\)",
    r"\(\frac{h}{R} = 3\), \(h = 3R\)"),
  note="No answer printed in the source; (3) 3R follows from the printed working.")

at(12)

q(23, "Atoms",
  p("An electron of a stationary hydrogen atom passes from the fifth energy level to the ground level. The velocity that the atom acquired as a result of photon emission will be :",
    "(m is the mass of the electron, R, Rydberg constant and h Planck's constant)"),
  opts(r"\(\frac{24hR}{25m}\)", r"\(\frac{25hR}{24m}\)", r"\(\frac{25m}{24hR}\)", r"\(\frac{24m}{25hR}\)"),
  ["A"],
  p("For emission",
    r"\(\frac{1}{\lambda} = Rz^2\left(\frac{1}{n_1^2} - \frac{1}{n_2^2}\right) = R\left(\frac{1}{1^2} - \frac{1}{5^2}\right) = R\left(1 - \frac{1}{25}\right)\)",
    r"\(\frac{1}{\lambda} = R\frac{24}{25}\)",
    "linear momentum",
    r"\(P = \frac{h}{\lambda} = h \times R \times \frac{24}{25} = mv = \frac{24hR}{25}\)",
    r"\(V = \frac{24hR}{25m}\)"),
  note="No answer printed in the source; (1) follows from the printed working.")

q(24, "Magnetism and Matter",
  p("A compass needle which is allowed to move in a horizontal plane is taken to a geomagnetic pole. It :"),
  opts("will become rigid showing no movement", "will stay in any position", "will stay in north-south direction only", "will stay in east-west direction only"),
  ["B"],
  p("Since magnetic field is in vertical direction and Needle is free to rotate in horizontal plane only so magnetic force can not rotate the needle in horizontal plane so needle can stay in any position."),
  note="No answer printed in the source; (2) follows from the printed working.")

at(13)

q(25, "Current Electricity",
  p(r"In the circuit shown the cells A and B have negligible resistances. For \(V_A\) = 12 V, \(R_1\) = 500 \(\Omega\) and R = 100 \(\Omega\) the galvanometer (G) shows no deflection. The value of \(V_B\) is :",
    img(25, 13, (385, 175, 750, 345), "a loop with cell V_A and resistor R_1 in the left branch, resistor R in the middle branch, and a galvanometer G in series with cell V_B in the right branch")),
  opts("4 V", "2 V", "12 V", "6 V"),
  ["B"],
  p(img(25, 13, (170, 450, 600, 670), "the same circuit with the current from V_A flowing through R_1 and down through R, none through the galvanometer branch"),
    "Since deflection in galvanometer is zero so current will flow as shown in the above diagram.",
    r"current \(I = \frac{V_A}{R_1 + R} = \frac{12}{500 + 100} = \frac{12}{600}\)",
    r"so \(V_B = IR = \frac{12}{600} \times 100 = 2\) V"),
  note="No answer printed in the source; (2) 2 V follows from the printed working.")

q(26, "Electrostatic Potential and Capacitance",
  p("Four point charges \\(-Q, -q, 2q\\) and \\(2Q\\) are placed, one at each corner of the square. The relation between Q and q for which the potential at the centre of the square is zero is :"),
  opts(r"\(Q = -q\)", r"\(Q = -\frac{1}{q}\)", r"\(Q = q\)", r"\(Q = \frac{1}{q}\)"),
  ["A"],
  p(img(26, 13, (815, 1225, 1090, 1465), "a square with charges -Q at the top left, -q at the top right, 2Q at the bottom left and 2q at the bottom right, centre O"),
    "Let the side length of square be 'a' then potential at centre O is",
    r"\(V = \frac{k(-Q)}{a/\sqrt{2}} + \frac{k(-q)}{a/\sqrt{2}} + \frac{k(2q)}{a/\sqrt{2}} + \frac{k(2Q)}{a/\sqrt{2}} = 0\)",
    r"\(-Q - q + 2q + 2Q = 0\)",
    r"\(Q + q = 0\), \(Q = -q\)"))

at(14)

q(27, "Laws of Motion",
  p("A car of mass 1000 kg negotiates a banked curve of radius 90 m on a frictionless road. If the banking angle is \\(45^\\circ\\), the speed of the car is :"),
  opts(r"20 ms<sup>-1</sup>", r"30 ms<sup>-1</sup>", r"5 ms<sup>-1</sup>", r"10 ms<sup>-1</sup>"),
  ["B"],
  p(r"For banking \(\tan\theta = \frac{V^2}{Rg}\)",
    r"\(\tan 45^\circ = \frac{V^2}{90 \times 10} = 1\)",
    r"\(V = 30\) m/s"),
  note="Answer: the paper prints (3) and Resonance's code D key gives (3), but the working gives V = 30 m/s, which is option (2); (2) is correct because tan 45 = v^2/(Rg) gives v^2 = 900.")

q(28, "System of Particles and Rotational Motion",
  p(r"A solid cylinder of mass 3 kg is rolling on a horizontal surface with velocity 4 ms<sup>-1</sup>. It collides with a horizontal spring of force constant 200 Nm<sup>-1</sup>. The maximum compression produced in the spring will be :"),
  opts("0.5 m", "0.6 m", "0.7 m", "0.2 m"),
  ["B"],
  p("at maximum compression the solid cylinder will stop so loss in K.E. of cylinder = gain in P.E. of spring",
    r"\(\frac{1}{2}mv^2 + \frac{1}{2}I\omega^2 = \frac{1}{2}kx^2\)",
    r"\(\frac{1}{2}mv^2 + \frac{1}{2}\cdot\frac{mR^2}{2}\left(\frac{V}{R}\right)^2 = \frac{1}{2}kx^2\)",
    r"\(\frac{3}{4}mv^2 = \frac{1}{2}kx^2\)",
    r"\(\frac{3}{4} \times 3 \times (4)^2 = \frac{1}{2} \times 200\,x^2\)",
    r"\(\frac{36}{100} = x^2 \Rightarrow x = 0.6\) m"))

at(15)

q(29, "Thermodynamics",
  p("One mole of an ideal gas goes from an initial state A to final state B via two processes : It first undergoes isothermal expansion from volume V to 3V and then its volume is reduced from 3V to V at constant pressure. The correct P-V diagram representing the two processes is :"),
  opts(img(29, 15, (170, 195, 440, 400), "option 1: P-V diagram with A at volume V on a horizontal line to 3V, then a curve back up to B at volume V above A"),
       img(29, 15, (600, 195, 880, 400), "option 2: P-V diagram with an isothermal curve from A at volume V down to 3V, then a sloping straight line back to B at volume V below A"),
       img(29, 15, (170, 435, 440, 640), "option 3: P-V diagram with a straight sloping line from A at volume V down to 3V, then a horizontal line back to B at volume V"),
       img(29, 15, (600, 435, 880, 640), "option 4: P-V diagram with an isothermal curve from A at volume V down to 3V, then a horizontal line back to B at volume V")),
  ["D"],
  p("1st process is isothermal expansion which is only correct shown in option (4)",
    "2nd process is isobaric compression which is correctly shown in option (4)"))

q(30, "Work, Energy and Power",
  p(r"Two spheres A and B of masses \(m_1\) and \(m_2\) respectively collide. A is at rest initially and B is moving with velocity v along x-axis. After collision B has a velocity \(\frac{v}{2}\) in a direction perpendicular to the original direction.",
    "The mass A moves after collision in the direction."),
  opts("same as that of B", "Opposite to that of B", r"\(\theta = \tan^{-1}(1/2)\) to the x-axis", r"\(\theta = \tan^{-1}(-1/2)\) to the x-axis"),
  ["D"],
  p(r"conservation of linear momentum along x direction",
    r"\(m_2 v = m_1 v_x \Rightarrow \frac{m_2 v}{m_1} = v_x\)",
    "along y direction",
    r"\(m_2 \times \frac{v}{2} = m_1 v_y\)",
    r"\(\tan\theta = \frac{1}{2}\)"))

at(16)

q(31, "Thermal Properties of Matter",
  p("Liquid oxygen at 50 K is heated to 300 K at constant pressure of 1 atm. The rate of heating is constant. Which one of the following graphs represents the variation of temperature with time ?"),
  opts(img(31, 16, (170, 195, 400, 350), "option 1: temperature against time rising, then a flat portion, then rising again"),
       img(31, 16, (570, 195, 800, 350), "option 2: temperature against time rising, a nearly flat slowly rising portion, then curving steeply upward"),
       img(31, 16, (170, 425, 400, 590), "option 3: temperature against time as one straight rising line"),
       img(31, 16, (560, 425, 760, 590), "option 4: temperature against time as a curve starting flat and bending steadily upward")),
  ["A"],
  p("Initially liquid oxygen will gain the temp. up to its boiling temprature then it change its state to gas. After this again its temprature will increase, so corresponding graph will be (1)."))

q(32, "Moving Charges and Magnetism",
  p(r"An alternating electric field, of frequency \(\nu\), is applied across the dees (radius = R) of a cyclotron that is being used to accelerate protons (mass = m). The operating magnetic field (B) used in the cyclotron and the kinetic energy (K) of the proton beam, produced by it, are given by :"),
  opts(r"\(B = \frac{m\nu}{e}\) and \(K = 2m\pi^2\nu^2R^2\)",
       r"\(B = \frac{2\pi m\nu}{e}\) and \(K = m^2\pi\nu R^2\)",
       r"\(B = \frac{2\pi m\nu}{e}\) and \(K = 2m\pi^2\nu^2R^2\)",
       r"\(B = \frac{m\nu}{e}\) and \(K = m^2\pi\nu R^2\)"),
  ["C"],
  p("Time period of cyclotron is",
    r"\(T = \frac{1}{\nu} = \frac{2\pi m}{eB}\)",
    r"\(B = \frac{2\pi m}{e}\nu\)",
    r"\(R = \frac{mv}{eB} = \frac{p}{eB} \Rightarrow P = eBR = e \times \frac{2\pi m\nu}{e}R = 2\pi m\nu R\)",
    r"K.E. \(= \frac{p^2}{2m} = \frac{(2\pi m\nu R)^2}{2m} = 2\pi^2 m\nu^2 R^2\)"))

at(17)

q(33, "Gravitation",
  p(r"A spherical planet has a mass \(M_P\) and diameter \(D_P\). A particle of mass m falling freely near the surface of this planet will experience an acceleration due to gravity, equal to :"),
  opts(r"\(4GM_P/D_P^2\)", r"\(GM_Pm/D_P^2\)", r"\(GM_P/D_P^2\)", r"\(4GM_Pm/D_P^2\)"),
  ["A"],
  p(r"Gravitational attraction force on particle \(F_g = \frac{GM_Pm}{(D_P/2)^2}\)",
    r"Acceleration of particle due to gravity \(a = \frac{F_g}{m} = \frac{4GM_P}{D_P^2}\)"))

q(34, "Ray Optics and Optical Instruments",
  p(r"A ray of light is incident at an angle of incidence, i, on one face of prism of angle A (assumed to be small) and emerges normally from the opposite face. If the refractive index of the prism is \(\mu\), the angle of incidence i, is nearly equal to :"),
  opts(r"\(\mu A\)", r"\(\frac{\mu A}{2}\)", r"\(A/\mu\)", r"\(A/2\mu\)"),
  ["A"],
  p("For normally emerge e = 0",
    r"Therefore \(r_2 = 0\) and \(r_1 = A\)",
    "Snell's Law for Incident ray's",
    r"\(1\sin i = \mu\sin r_1 = \mu\sin A\)",
    "For small angle",
    r"\(i = \mu A\)"))

q(35, "Oscillations",
  p("The damping force on an oscillator is directly proportional to the velocity. The units of the constant of proportionality are :"),
  opts(r"kgms<sup>-1</sup>", r"kgms<sup>-2</sup>", r"kgs<sup>-1</sup>", "kgs"),
  ["C"],
  p(r"\(F \propto v \Rightarrow F = kV\)",
    r"\(k = \frac{F}{v} \Rightarrow [k] = \frac{[\mathrm{kgms^{-2}}]}{[\mathrm{ms^{-1}}]} = \mathrm{kg\,s^{-1}}\)"))

q(36, "Ray Optics and Optical Instruments",
  p(r"A concave mirror of focal length \(f_1\) is placed at a distance of \(d\) from a convex lens of focal length \(f_2\). A beam of light coming from infinity and falling on this convex lens - concave mirror combination returns to infinity. The distance \(d\) must equal :"),
  opts(r"\(f_1 + f_2\)", r"\(-f_1 + f_2\)", r"\(2f_1 + f_2\)", r"\(-2f_1 + f_2\)"),
  ["C"],
  None,
  note="Printed solution is dropped: it labels the lens focal length f1 and the mirror f2 (d = f1 + 2f2), the reverse of the question. The printed answer (3) is correct: the lens focuses the beam at distance f2, and this point must be at the centre of curvature of the mirror (2f1 from it) so that the rays return through the lens as a parallel beam.")

at(18)

q(37, "Gravitation",
  p("A geostationary satellite is orbiting the earth at a height of 5R above that surface of the earth, R being the radius of the earth. The time period of another satellite in hours at a height of 2R from the surface of the earth is :"),
  opts("5", "10", r"\(6\sqrt{2}\)", r"\(\frac{6}{\sqrt{2}}\)"),
  ["C"],
  p(r"\(\frac{T_1^2}{T_2^2} = \frac{R_1^3}{R_2^3} = \frac{(6R)^3}{(3R)^3} = 8\)",
    r"\(\frac{24 \times 24}{T_2^2} = 8\)",
    r"\(T_2^2 = \frac{24 \times 24}{8} = 72 = 36 \times 2\)",
    r"\(T_2 = 6\sqrt{2}\)"))

q(38, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p(r"Transfer characteristics [output voltage (\(V_0\)) vs input voltage (\(V_i\))] for a base biased transistor in CE configuration is as shown in the figure. For using transistor as a switch, it is used :",
    img(38, 18, (440, 830, 670, 975), "graph of V_0 against V_i falling from a high value, with three vertical regions marked I, II and III from left to right")),
  opts("in region III", "both in region (I) and (III)", "in region II", "in region I"),
  ["B"],
  p(r"I \(\rightarrow\) ON", r"III \(\rightarrow\) off", "In II<sup>nd</sup> state it is used as a amplifier it is active region."))

q(39, "Current Electricity",
  p("If voltage across a bulb rated 220 Volt - 100 Watt drops by 2.5 % of its rated value, the percentage of the rated value by which the power would decrease is :"),
  opts("20 %", "2.5 %", "5 %", "10 %"),
  ["C"],
  p("Resistance of bulb is constant",
    r"\(P = \frac{v^2}{R} \Rightarrow \frac{\Delta p}{p} = \frac{2\Delta v}{v} + \frac{\Delta R}{R}\)",
    r"\(\frac{\Delta p}{p} = 2 \times 2.5 + 0 = 5\%\)"))

at(19)

q(40, "Motion in a Plane",
  p(r"A particle has initial velocity \((2\vec{i} + 3\vec{j})\) and acceleration \((0.3\vec{i} + 0.2\vec{j})\). The magnitude of velocity after 10 seconds will be :"),
  opts(r"\(9\sqrt{2}\) units", r"\(5\sqrt{2}\) units", "5 units", "9 units"),
  ["B"],
  p(r"\(\vec{v} = \vec{u} + \vec{a}t\)",
    r"\(v = (2\hat{i} + 3\hat{j}) + (0.3\hat{i} + 0.2\hat{j}) \times 10 = 5\hat{i} + 5\hat{j}\)",
    r"\(|\vec{v}| = 5\sqrt{2}\)"),
  note="No answer printed in the source; (2) follows from the printed working.")

q(41, "Dual Nature of Radiation and Matter",
  p("Monochromatic radiation emitted when electron on hydrogen atom jumps from first excited to the ground state irradiates a photosensitive material. The stopping potential is measured to be 3.57 V. The threshold frequency of the materials is :"),
  opts(r"\(4 \times 10^{15}\) Hz", r"\(5 \times 10^{15}\) Hz", r"\(1.6 \times 10^{15}\) Hz", r"\(2.5 \times 10^{15}\) Hz"),
  ["C"],
  p(r"\(n \rightarrow 2 - 1\), \(E = 10.2\) eV",
    r"\(KE = E - \phi\)",
    r"\(3.57 = 10.20 - \phi\)",
    r"\(h\nu_0 = 6.63\) eV",
    r"\(\nu_0 = \frac{6.63 \times 1.6 \times 10^{-19}}{6.67 \times 10^{-34}} = 1.6 \times 10^{15}\)"))

q(42, "System of Particles and Rotational Motion",
  p(r"ABC is an equilateral triangle with O as its centre. \(\vec{F}_1, \vec{F}_2\) and \(\vec{F}_3\) represent three forces acting along the sides AB, BC and AC respectively. If the total torque about O is zero the magnitude of \(\vec{F}_3\) is :",
    img(42, 19, (300, 1050, 700, 1280), "equilateral triangle ABC with centre O, force F1 along AB directed away from B, F2 along BC directed from B towards C, and F3 along AC directed from A towards C")),
  opts(r"\(F_1 + F_2\)", r"\(F_1 - F_2\)", r"\(\frac{F_1 + F_2}{2}\)", r"\(2(F_1 + F_2)\)"),
  ["A"],
  p(r"\(F_1 x + F_2 x = F_3 x\)", r"\(F_3 = F_1 + F_2\)"),
  note="No answer printed in the source; (1) follows from the printed working.")

at(20)

q(43, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p("The figure shows a logic circuit with two inputs A and B and the output C. The voltage wave forms across A, B and C are as given. The logic circuit gate is :",
    img(43, 20, (240, 235, 590, 530), "voltage waveforms of inputs A and B and output C against time with instants t1 to t6 marked: C is high whenever A or B is high")),
  opts("OR gate", "NOR gate", "AND gate", "NAND gate"),
  ["A"],
  "<table><tr><th>A</th><td>0</td><td>1</td><td>1</td><td>0</td></tr><tr><th>B</th><td>0</td><td>0</td><td>1</td><td>1</td></tr><tr><th>C</th><td>1</td><td>1</td><td>1</td><td>1</td></tr></table>"
  + p("OR gate"))

q(44, "Electric Charges and Fields",
  p("What is the flux through a cube of side 'a' if a point charge of q is at one of its corner :"),
  opts(r"\(\frac{2q}{\varepsilon_0}\)", r"\(\frac{q}{8\varepsilon_0}\)", r"\(\frac{q}{\varepsilon_0}\)", r"\(\frac{q}{2\varepsilon_0}6a^2\)"),
  ["B"],
  p("Eight identical cubes are required to arrange so that this charge is at centre of the cube formed so flux.",
    r"\(\phi = \frac{q}{8\varepsilon_0}\)",
    img(44, 20, (170, 1190, 880, 1490), "a single cube of side a with the charge q at one corner, and eight such cubes stacked into a cube of side 2a with the charge at its centre")),
  note="No answer printed in the source; (2) follows from the printed working.")

at(21)

q(45, "Dual Nature of Radiation and Matter",
  p(r"An \(\alpha\)-particle moves in a circular path of radius 0.83 cm in the presence of a magnetic field of 0.25 Wb/m<sup>2</sup>. The de Broglie wavelength associated with the particle will be :"),
  opts(r"1 \(\mathrm{\AA}\)", r"0.1 \(\mathrm{\AA}\)", r"10 \(\mathrm{\AA}\)", r"0.01 \(\mathrm{\AA}\)"),
  ["D"],
  p(r"\(\lambda = \frac{h}{p} = \frac{h}{mv}\)",
    r"\(r = \frac{mv}{qB} \Rightarrow mv = qrB = (2e)(0.83 \times 10^{-2})\left(\frac{1}{4}\right)\)",
    r"\(\lambda = \frac{6.6 \times 10^{-34} \times 4}{2 \times 1.6 \times 10^{-19} \times 0.83 \times 10^{-2}}\)"),
  note="No answer printed in the source; (4) follows from the printed working (lambda is about 1e-12 m = 0.01 angstrom).")

q(46, "Electromagnetic Waves",
  p(r"The electric field associated with an e.m. wave in vacuum is given by \(\vec{E} = \hat{i}\,40\cos(kz - 6 \times 10^8 t)\), where E, z and t are in volt/m, meter and seconds respectively. The value of wave vector k is :"),
  opts(r"2 m<sup>-1</sup>", r"0.5 m<sup>-1</sup>", r"6 m<sup>-1</sup>", r"3 m<sup>-1</sup>"),
  ["A"],
  p(r"\(\omega = 6 \times 10^8\)",
    r"\(k = \frac{\omega}{v} = \frac{6 \times 10^8}{3 \times 10^8} = 2\ \mathrm{m^{-1}}\)"))

q(47, "Motion in a Straight Line",
  p("The motion of a particle along a straight line is described by equation :",
    r"\(x = 8 + 12t - t^3\)",
    "where x is in metre and t in second. The retardation of the particle when its velocity becomes zero, is :"),
  opts(r"24 ms<sup>-2</sup>", "zero", r"6 ms<sup>-2</sup>", r"12 ms<sup>-2</sup>"),
  ["D"],
  p(r"\(x = 8 + 12t - t^3\)",
    r"\(V = 0 + 12 - 3t^2 = 0\)",
    r"\(3t^2 = 12\), \(t = 2\) sec",
    r"\(a = \frac{dv}{dt} = 0 - 6t\)",
    r"a [t = 2] = \(-12\) m/s<sup>2</sup>",
    r"retardation = 12 m/s<sup>2</sup>"))

q(48, "Ray Optics and Optical Instruments",
  p("The magnifying power of a telescope is 9. When it is adjusted for parallel rays the distance between the objective and eyepiece is 20 cm. The focal length of lenses are :"),
  opts("10 cm, 10 cm", "15 cm, 5 cm", "18 cm, 2 cm", "11 cm, 9 cm"),
  ["C"],
  p(r"M.P. \(= g = \frac{f_0}{f_e}\) .........(2)",
    r"\(f_0 + f_e = 20\) .........(1)",
    r"on solving \(f_0 = 18\) cm, \(f_e = 2\) cm"))

at(22)

q(49, "Waves",
  p(r"Two sources of sound placed close to each other are emitting progressive waves given by \(y_1 = 4\sin 600\pi t\) and \(y_2 = 5\sin 608\pi t\). An observer located near these two sources of sound will hear :"),
  opts("4 beats per second with intensity ratio 25 : 16 between waxing and waning.",
       "8 beats per second with intensity ratio 25 : 16 between waxing and waning",
       "8 beats per second with intensity ratio 81 : 1 between waxing and waning",
       "4 beats per second with intensity ratio 81 : 1 between waxing and waning"),
  ["D"],
  p(r"\(2\pi f_1 = 600\pi\), \(f_1 = 300\) ............(1)",
    r"\(2\pi f_2 = 608\pi\), \(f_2 = 304\) ............(2)",
    r"\(|f_1 - f_2| = 4\) beats",
    r"\(\frac{I_{max}}{I_{min}} = \frac{(A_1 + A_2)^2}{(A_1 - A_2)^2} = \frac{(5 + 4)^2}{(5 - 4)^2} = \frac{81}{1}\)"))

q(50, "Current Electricity",
  p(r"A ring is made of a wire having a resistance \(R_0 = 12\ \Omega\). Find the points A and B as shown in the figure, at which a current carrying conductor should be connected so that the resistance R of the sub circuit between these points is equal to \(\frac{8}{3}\Omega\).",
    img(50, 22, (380, 735, 730, 985), "a circular ring of wire with a conductor connected at point A on the upper left and point B on the upper right, the short arc between them of length l1 and the long arc of length l2")),
  opts(r"\(\frac{\ell_1}{\ell_2} = \frac{5}{8}\)", r"\(\frac{\ell_1}{\ell_2} = \frac{1}{3}\)", r"\(\frac{\ell_1}{\ell_2} = \frac{3}{8}\)", r"\(\frac{\ell_1}{\ell_2} = \frac{1}{2}\)"),
  ["D"],
  p(r"Let x be the resistance per unit length, then \(R_1 = x\ell_1\), \(R_2 = x\ell_2\) are in parallel between A and B.",
    r"equivalent resistance \(R = \frac{R_1R_2}{R_1 + R_2}\), so \(\frac{8}{3} = x\frac{\ell_1\ell_2}{\ell_1 + \ell_2}\)",
    r"also \(R_0 = x\ell_1 + x\ell_2\), \(12 = x(\ell_1 + \ell_2)\)",
    r"Dividing, with \(y = \frac{\ell_1}{\ell_2}\): \(\left(\frac{\ell_1}{\ell_2} + 1\right)^2 \times \frac{8}{36} = \frac{\ell_1}{\ell_2}\), i.e. \((y^2 + 1 + 2y) \times \frac{8}{36} = y\)",
    r"\(8y^2 - 20y + 8 = 0 \Rightarrow 2y^2 - 5y + 2 = 0 \Rightarrow (2y - 1)(y - 2) = 0\)",
    r"\(y = \frac{\ell_1}{\ell_2} = \frac{1}{2}\) or 2"))

paper.save()
