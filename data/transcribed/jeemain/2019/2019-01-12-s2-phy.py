"""12 Jan 2019 Shift 2, Physics (Q1-Q30), from Career Point's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2019-01-12-s2-phy")
q, img, at = paper.q, paper.img, paper.at

at(1)

q(1, "Kinetic Theory",
  p(r"An ideal gas is enclosed in a cylinder at pressure of 2 atm and temperature 300 K. The mean time between two successive collisions is \(6 \times 10^{-8}\) s. If the pressure is doubled and temperature is increased to 500 K, the mean time between two successive collisions will be close to"),
  opts(r"\(0.5 \times 10^{-8}\) s", r"\(4 \times 10^{-8}\) s", r"\(3 \times 10^{-6}\) s", r"\(2 \times 10^{-7}\) s"),
  ["B"],
  p(r"\(t = \frac{1}{\sqrt{2}\,n\pi d^2 v_{avg}}\)",
    r"\(\tau \propto \frac{1}{n\,v_{avg}}\), where n = no. of molecules per unit volume",
    r"\(\tau \propto \frac{v}{\sqrt{T}}\) (using \(Pv = nRT\))",
    r"\(t \propto \frac{\sqrt{T}}{v}\), and \(v \propto \frac{T}{P}\)",
    r"\(\frac{\tau_1}{\tau_2} = \sqrt{\frac{T_1}{T_2}} \cdot \frac{P_2}{P_1}\)",
    r"\(\tau_2 = \frac{P_1}{P_2} \times \sqrt{\frac{T_2}{T_1}}\ \tau_1\)",
    r"\(= \frac{P}{2P}\sqrt{\frac{500}{300}} \cdot 6 \times 10^{-8}\)",
    r"\(= 3\sqrt{\frac{5}{3}} \times 6 \times 10^{-8}\)",
    r"\(= 4 \times 10^{-8}\) s"),
)

q(2, "System of Particles and Rotational Motion",
  p(r"A particle of mass 20 g is released with an initial velocity 5 m/s along the curve from the point A, as shown in the figure. The point A is at height h from point B. The particle slides along the frictionless surface. When the particle reaches point B, its angular momentum about O will be : (Take g = 10 m/s\(^2\))",
    img(2, 2, (370, 105, 860, 380), "a smooth curve like a shallow valley; the particle starts at point A on the left at the level of a dashed horizontal line, with its initial velocity along the curve, and slides down to the lowest point B, a height h = 10 m below A; the point O lies 10 m above the dashed line, vertically above B, so that O is 20 m above B")),
  opts(r"6 kg-m\(^2\)/s", r"8 kg-m\(^2\)/s", r"2 kg-m\(^2\)/s", r"3 kg-m\(^2\)/s"),
  ["A"],
  p("Conservation of energy:",
    r"\(k_i + v_i = k_f + v_f\)",
    r"\(\frac{1}{2}mv_i^2 + mg \cdot 10 = \frac{1}{2}mv^2\)",
    r"\(25 + 200 = v^2\)",
    r"\(\Rightarrow v = 15\) m/s",
    r"Angular momentum about O is \(L = mvr\)",
    r"\(= 20 \times 10^{-3} \times 15 \cdot 20\)",
    r"\(= 6\) kg-m\(^2\)/s"),
  note="The printed working's energy equation is garbled (it shows '1/2 m/s^2 + mg.10 = 1/2 mv^2 + 6'); typed as the intended 1/2 m v_i^2 + mg.10 = 1/2 m v^2. The solution's own sketch labels the distances in cm instead of m; the arithmetic uses metres.")

at(2)

q(3, "Moving Charges and Magnetism",
  p(r"A galvanometer, whose resistance is 50 ohm, has 25 divisions in it. When a current of \(4 \times 10^{-4}\) A passes through it, its needle (pointer) deflects by one division. To use this galvanometer as a voltmeter of range 2.5 V, it should be connected to a resistance of :"),
  opts(r"200 ohm", r"250 ohm", r"6200 ohm", r"6250 ohm"),
  ["A"],
  p(r"\(I_{full} = 25 \times 4 \times 10^{-4} = 0.01\) A",
    r"Let R be the resistance connected in series with the galvanometer (\(R_g = 50\ \Omega\)).",
    r"\(V = iR\)",
    r"\(2.5 = I_f(R_g + R) \Rightarrow R_g + R = \frac{2.50}{0.01}\)",
    r"\(\Rightarrow R = 200\ \Omega\)"))

at(3)

q(4, "Gravitation",
  p(r"Two satellites, A and B, have masses m and 2m respectively. A is in a circular orbit of radius R, and B is in a circular orbit of radius 2R around the earth. The ratio of their kinetic energies, \(T_A/T_B\), is ;"),
  opts(r"2", r"\(\frac{1}{2}\)", r"\(\sqrt{\frac{1}{2}}\)", r"1"),
  ["D"],
  p(r"\(K_1 = \frac{GMem}{2R}\)",
    r"\(K_2 = \frac{GMe(2m)}{2(2R)} = \frac{GMem}{2R}\)",
    r"\(\therefore \frac{K_1}{K_2} = \frac{1}{1}\)"))

q(5, "Units and Measurement",
  p(r"Let \(\ell\), r, c and v represent inductance, resistance, capacitance and voltage, respectively. The dimension of \(\frac{\ell}{rcv}\) in SI units will be :"),
  opts(r"\([A^{-1}]\)", r"\([LTA]\)", r"\([LA^{-2}]\)", r"\([LT^2]\)"),
  ["A"],
  p(r"\(\frac{\ell}{rcv} = \frac{\ell}{R c\, iR} = \frac{\ell}{R(Rc) \times i}\)",
    r"\(\frac{\ell}{R} = t\) (time)",
    r"\(Rc = t\) (time)",
    r"\(i\) = current",
    r"\(\therefore\) dimensional formula \(= \frac{[T]}{[T][A]} = [A^{-1}]\)"))

at(4)

q(6, "Oscillations",
  p(r"A simple harmonic motion is represented by :",
    r"\(y = 5(\sin 3\pi t + \sqrt{3}\cos 3\pi t)\) cm",
    "The amplitude and time period of the motion are :"),
  opts(r"10 cm, \(\frac{3}{2}\) s", r"5 cm, \(\frac{2}{3}\) s", r"5 cm, \(\frac{3}{2}\) s", r"10 cm, \(\frac{2}{3}\) s"),
  ["D"],
  p(r"\(y = 2 \times 5\left[\frac{\sin 3\pi t}{2} + \frac{\sqrt{3}\cos 3\pi t}{2}\right]\)",
    r"\(y = 10[\sin(3\pi t + \pi/3)]\)",
    r"\(\therefore\) Amplitude \(A' = 10\) cm.",
    r"\(\frac{2\pi}{T} = \omega = 3\pi\)",
    r"\(T = \frac{2}{3}\) s"))

q(7, "Laws of Motion",
  p(r"A block kept on a rough inclined plane, as shown in the figure, remains at rest up to a maximum force 2 N down the inclined plane. The maximum external force up the inclined plane that does not move the block is 10 N. The coefficient of static friction between the block and the plane is : [Take g = 10 m/s\(^2\)]",
    img(7, 4, (460, 960, 760, 1115), "a block on a rough plane inclined at 30 degrees to the horizontal, with a 10 N force acting up the incline and a 2 N force acting down the incline")),
  opts(r"\(\frac{\sqrt{3}}{4}\)", r"\(\frac{1}{2}\)", r"\(\frac{\sqrt{3}}{2}\)", r"\(\frac{2}{3}\)"),
  ["C"],
  p(r"When the 2 N force acts down the incline (friction \(f_r\) up the incline, \(\theta = 30°\)):",
    r"\(\therefore 2 + mg\sin\theta = f_r = \mu mg\cos\theta\) \(\ldots\)(i)",
    r"When the 10 N force acts up the incline (friction down the incline):",
    r"\(f_r + mg\sin\theta = 10\)",
    r"\(\mu mg\cos\theta + mg\sin\theta = 10\) \(\ldots\)(ii)",
    r"(i) + (ii):",
    r"\(2 + 2mg\sin\theta = 10\)",
    r"\(2mg \cdot \frac{1}{2} = 8\)",
    r"\(m \times 10 = 8\)",
    r"\(m = 0.8\) kg",
    "From (i):",
    r"\(2 + 0.8 \times 10 \times \frac{1}{2} = \mu \times 0.8 \times 10 \times \frac{\sqrt{3}}{2}\)",
    r"\(6 = \mu \times 4\sqrt{3}\)",
    r"\(\mu = \frac{\sqrt{3}}{2}\)"),
  note="The printed working writes '6 = mu x sqrt3' before 'mu = sqrt3/2'; the right side is 0.8 x 10 x (sqrt3/2) x mu = 4 sqrt3 mu, typed here so the step agrees with the answer.")

at(5)

q(8, "Ray Optics and Optical Instruments",
  p(r"A plano-convex lens (focal length \(f_2\), refractive index \(\mu_2\), radius of curvature R) fits exactly into a plano-concave lens (focal length \(f_1\), refractive index \(\mu_1\), radius of curvature R). Their plane surfaces are parallel to each other. Then, the focal length of the combination will be :"),
  opts(r"\(f_1 + f_2\)", r"\(f_1 - f_2\)", r"\(\frac{R}{\mu_2 - \mu_1}\)", r"\(\frac{2f_1f_2}{f_1 + f_2}\)"),
  ["C"],
  p(img(8, 5, (180, 1045, 290, 1205), "a rectangular block made of a plano-concave lens of index mu1 fitted into a plano-convex lens of index mu2; their curved surfaces of radius R coincide and the plane faces are parallel"),
    r"\(P = P_1 + P_2\)",
    r"\(\frac{1}{f} = \frac{1}{f_1} + \frac{1}{f_2}\)",
    r"\(= (\mu_2 - 1)\left[\frac{1}{\infty} - \frac{1}{-R}\right] + (\mu_1 - 1)\left[\frac{1}{-R} - \frac{1}{\infty}\right]\)",
    r"\(= (\mu_2 - 1)\frac{1}{R} - (\mu_1 - 1)\frac{1}{R}\)",
    r"\(\frac{1}{f} = \frac{\mu_2 - \mu_1}{R}\)",
    r"\(f = \frac{R}{\mu_2 - \mu_1}\)"))

at(6)

q(9, "System of Particles and Rotational Motion",
  p(r"The moment of inertia of a solid sphere, about an axis parallel to its diameter and at a distance of x from it, is 'I(x)'. Which one of the graphs represents the variation of I(x) with x correctly ?"),
  [{"label": "A", "body": img(9, 6, (215, 395, 395, 540), "graph of I(x) against x: a straight line rising from the origin O")},
   {"label": "B", "body": img(9, 6, (725, 395, 900, 540), "graph of I(x) against x: a straight line rising from a positive intercept on the I(x) axis")},
   {"label": "C", "body": img(9, 6, (215, 545, 395, 690), "graph of I(x) against x: a parabola-like curve starting at a positive intercept on the I(x) axis and rising ever more steeply")},
   {"label": "D", "body": img(9, 6, (725, 545, 900, 690), "graph of I(x) against x: a parabola-like curve starting at the origin O and rising ever more steeply")}],
  ["C"],
  p(r"\(I_{cm} = \frac{2}{5}mR^2\)",
    r"\(I_n = I_{cm} + mx^2\)",
    r"\(I_n = \frac{2}{5}mR^2 + mx^2\) [Parabola]",
    "The graph is a parabola with a positive intercept on the I axis, rising with x."),
  note="The printed working writes 'I_n = (2/8) mR^2 + mx^2'; it is I_cm = (2/5) mR^2 (as printed just above it), typed as 2/5.")

at(7)

q(10, "Current Electricity",
  p(r"In the given circuit diagram, the currents, \(I_1 = -0.3\) A, \(I_4 = 0.8\) A and \(I_5 = 0.4\) A, are flowing as shown. The currents \(I_2\), \(I_3\) and \(I_6\), respectively, are :",
    img(10, 7, (440, 165, 775, 375), "a circuit with nodes P, Q, R, S as the corners of a rectangle: a resistor carrying I6 from P to Q along the top, a diagonal resistor carrying I3 from S to Q, a resistor carrying I2 down from Q to R, a resistor carrying I1 down the right-hand side, a resistor carrying I4 from R towards S along the bottom, and a resistor carrying I5 up from S to P on the left")),
  opts(r"1.1 A, \(-0.4\) A, 0.4 A", r"\(-0.4\) A, 0.4 A, 1.1 A", r"0.4 A, 1.1 A, 0.4 A", r"1.1 A, 0.4 A, 0.4 A"),
  ["D"],
  p(r"\(I_1 = 0.3\) A (the actual direction is reverse), \(I_4 = 0.8\) A, \(I_5 = 0.4\) A",
    r"At node A by KCL: \(I_2 = I_4 + 0.3 = 0.8 + 0.3\)",
    r"\(I_2 = 1.1\) A",
    r"At node B by K.C.L.: \(I_4 = I_5 + I_3\)",
    r"\(0.8 = 0.4 + I_3\)",
    r"\(I_3 = 0.4\) A",
    r"At node C by K.C.L.: \(I_6 + I_3 + 0.3 = I_2\)",
    r"\(I_6 + 0.4 + 0.3 = 1.1\)",
    r"\(I_6 = 0.4\) A"),
  note="The printed working has typos (it shows I5 = 0.9 A, '0 - 8 = 0.4 + I3' and 'I2 = IQ + 0.3'); typed with the values from the question. The answer is unchanged.")

q(11, "Atoms",
  p("In a Frank-Hertz experiment, an electron of energy 5.6 eV passes through mercury vapour and emerges with an energy 0.7 eV. The minimum wavelength of photons emitted by mercury atoms is close to :"),
  opts("2020 nm", "250 nm", "1700 nm", "220 nm"),
  ["B"],
  p(r"\(\therefore\) Energy absorbed by Hg atom \(= 5.6 - 0.7 = 4.4\) eV.",
    r"\(\lambda_{min} = \frac{1240}{4.9}\) nm",
    r"\(\simeq 250\) nm"),
  note="The printed working computes the absorbed energy as 4.4 eV but then divides 1240 by 4.9 (4.4 eV would give about 282 nm). Printed as is; the source's answer is option 2 (250 nm).")

at(8)

q(12, "Mechanical Properties of Solids",
  p("A load of mass M kg is suspended from a steel wire of length 2m and radius 1.0 mm in Searle's apparatus experiment. The increase in length produced in the wire is 4.0 mm. Now the load is fully immersed in a liquid of relative density 2. The relative density of the material of load is 8.",
    "The new value of increase in length of the steel wire is:"),
  opts("5.0 mm", "zero", "3.0 mm", "4.0 mm"),
  ["C"],
  p(r"\(\therefore Y = \frac{\text{stress}}{\text{strain}}\)",
    r"\(\Rightarrow \frac{mg}{A} = Y \cdot \frac{\Delta\ell}{\ell}\)",
    r"\(\Rightarrow mg \propto \Delta\ell\) \(\ldots\)(1)",
    "If it is dipped in a liquid:",
    r"Stress \(= mg - B\)",
    r"Stress \(= mg - m'g\)",
    r"\(mg - m'g \propto \Delta\ell'\) \(\ldots\)(2)",
    "(2)/(1):",
    r"\(\frac{m - m'}{m} = \frac{\Delta\ell'}{\Delta\ell}\)",
    r"\(\Rightarrow \Delta\ell' = \Delta\ell\left(1 - \frac{m'}{m}\right)\)",
    r"\(= 4\ \text{mm}\left(1 - \frac{2}{8}\right)\)",
    r"\(\Delta\ell' = 3\) mm"))

at(9)

q(13, "Dual Nature of Radiation and Matter",
  p(r"When a certain photosensitive surface is illuminated with monochromatic light of frequency v, the stopping potential for the current is \(-V_0/2\). When the surface is illuminated by monochromatic light of frequency v/2, the stopping potential is \(-V_0\). The threshold frequency for photoelectric emission is :"),
  opts(r"2v", r"\(\frac{4}{3}\)v", r"\(\frac{3v}{2}\)", r"\(\frac{5v}{3}\)"),
  ["A", "B", "C", "D"],
  p("Question is not correct"),
  status="BONUS",
  key="Career Point answer key (Bonus: the source states the question is not correct)",
  note="The source marks the answer as Bonus ('Question is not correct'): a lower frequency cannot give a larger stopping potential. Recorded as BONUS with all four options accepted.")

q(14, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p(r"In the figure, given that \(V_{BB}\) supply can vary from 0 to 5.0 V, \(V_{CC} = 5\) V, \(\beta_{dc} = 200\), \(R_B = 100\ \text{k}\Omega\), \(R_C = 1\ \text{k}\Omega\) and \(V_{BE} = 1.0\) V. The minimum base current and the input voltage at which the transistor will go to saturation, will be respectively :",
    img(14, 9, (330, 445, 880, 700), "common-emitter transistor circuit: the input source v_i in series with a capacitor, a variable supply V_BB and the base resistor R_B feeds the base B; the collector C is connected through R_C to a variable supply V_CC and carries current I_C, with an output source v_0 coupled through a capacitor; the emitter E carries I_E to ground")),
  opts(r"20 \(\mu\)A and 2.8 V", r"25 \(\mu\)A and 2.8 V", r"20 \(\mu\)A and 3.5 V", r"25 \(\mu\)A and 3.5 V"),
  ["D"],
  p("For output loop:",
    r"\(V_{CC} - I_CR_C - V_{CE} = 0\)",
    r"For saturation \(V_{CE} \approx 0.2\) V",
    r"\(\therefore I_C = \frac{V_{CC} - V_{CE}}{R_C} = \frac{5 - 0.2}{1 \times 10^3} = 4.8\) mA",
    r"\(\therefore I_C = \beta I_B \Rightarrow I_B = \frac{I_C}{\beta} = \frac{4.8\ \text{mA}}{200} = 2.4 \times 10^{-5}\)",
    r"\(I_B = 24\ \mu\text{A} \approx 25\ \mu\text{A}\)",
    "For input loop:",
    r"\(v_i - i_BR_B - V_{BE} = 0\)",
    r"\(v_i = i_BR_B + V_{BE}\)",
    r"\(= 25 \times 10^{-6} \times 100 \times 10^3 + 1.0\)",
    r"\(= 2.5 + 1\)",
    r"\(v_i = 3.5\) V"),
  note="The printed working has sign slips in the last lines ('vi - iBRB + VBE', '= 2.5 - 11'); typed as v_i = i_B R_B + V_BE = 2.5 + 1 = 3.5 V, which is what the printed answer needs.")

q(15, "Electrostatic Potential and Capacitance",
  p(r"A parallel plate capacitor with plates of area 1 m\(^2\) each, are at a separation of 0.1 m. If the electric field between the plates is 100 N/C, the magnitude of charge on each plate is :",
    r"(Take \(\varepsilon_0 = 8.85 \times 10^{-12}\ \frac{\text{C}^2}{\text{N-m}^2}\))"),
  opts(r"\(9.85 \times 10^{-10}\) C", r"\(8.85 \times 10^{-10}\) C", r"\(6.85 \times 10^{-10}\) C", r"\(7.85 \times 10^{-10}\) C"),
  ["B"],
  p(r"The field between the plates is \(\frac{\sigma}{\varepsilon_0}\) (directed from the plate with charge Q to the plate with charge \(-Q\)).",
    r"\(\therefore \frac{\sigma}{\varepsilon_0} = 100\)",
    r"\(\frac{q}{A\varepsilon_0} = 100\)",
    r"\(q = (1\ \text{m}^2) \times (8.85 \times 10^{-12}) \times 100\)",
    r"\(q = 8.85 \times 10^{-10}\) C"))

at(10)

q(16, "Kinetic Theory",
  p(r"A vertical closed cylinder is separated into two parts by a frictionless piston of mass m and of negligible thickness. The piston is free to move along the length of the cylinder. The length of the cylinder above the piston is \(\ell_1\), and that below the piston is \(\ell_2\), such that \(\ell_1 \gt \ell_2\). Each part of the cylinder contains n moles of an ideal gas at equal temperature T. If the piston is stationary, its mass, m, will be given by :",
    "(R is universal gas constant and g is the acceleration due to gravity)"),
  opts(r"\(\frac{nRT}{g}\left[\frac{\ell_1 - \ell_2}{\ell_1\ell_2}\right]\)", r"\(\frac{RT}{g}\left[\frac{2\ell_1 + \ell_2}{\ell_1\ell_2}\right]\)",
       r"\(\frac{nRT}{g}\left[\frac{1}{\ell_2} + \frac{1}{\ell_1}\right]\)", r"\(\frac{RT}{ng}\left[\frac{\ell_1 - 3\ell_2}{\ell_1\ell_2}\right]\)"),
  ["A"],
  p(r"The gas above the piston exerts force \(F_1\) downwards, the gas below exerts \(F_2\) upwards, and the weight of the piston is mg.",
    r"\(Mg + F_1 = F_2\)",
    r"\(Mg + p_1A = p_2A\)",
    r"\(Mg = (p_2 - p_1)A\)",
    r"\(PV = nRT\)",
    r"\(= nRT\left[\frac{1}{\ell_2} - \frac{1}{\ell_1}\right]\)",
    r"\(\Rightarrow m = \frac{nRT}{g}\left[\frac{\ell_1 - \ell_2}{\ell_1\ell_2}\right]\)"))

at(11)

q(17, "Work, Energy and Power",
  p("An alpha-particle of mass m suffers 1-dimensional elastic collision with a nucleus at rest of unknown mass. It is scattered directly backwards losing 64% of its initial kinetic energy. The mass of the nucleus is :"),
  opts("2 m", "4 m", "1.5 m", "3.5 m"),
  ["B"],
  p(r"Initially the alpha particle (mass m, kinetic energy \(k_i = k_0\)) moves with \(v_i\) and the nucleus (mass M) is at rest. Finally the alpha particle has \(k_f = 0.36k_0\) (moving backwards, \(v_f\)) and the nucleus has \(k = 0.64k_0\) (moving with v).",
    "Conservation of momentum:",
    r"\(mv_i = MV - mv_f\)",
    r"\(k = \frac{1}{2}mv^2 \Rightarrow p = \sqrt{2km}\)",
    r"\(\Rightarrow \sqrt{2k_0m} = \sqrt{2(0.64k_0)M} - \sqrt{2(0.36k_0)m}\)",
    r"\(\Rightarrow \sqrt{m}\left(1 + \frac{6}{10}\right) = \frac{8}{10} \times \sqrt{M}\)",
    r"\(16 = 8\sqrt{\frac{M}{m}}\)",
    r"\(\Rightarrow M = 4m\)"),
  note="The printed working has the masses M and m interchanged in its last lines ('x sqrt m', '16 = 8 sqrt m'); typed with sqrt M and sqrt(M/m) so the steps give M = 4m.")

q(18, "Waves",
  p("A resonance tube is old and has jagged end. It is still used in the laboratory to determine velocity of sound in air. A tuning fork of frequency 512 Hz produces first resonance when the tube is filled with water to a mark 11 cm below a reference mark, near the open end of the tube. The experiment is repeated with another fork of frequency 256 Hz which produces first resonance when water reaches a mark 27 cm below the reference mark. The velocity of sound in air, obtained in the experiment, is close to :"),
  opts(r"335 ms\(^{-1}\)", r"328 ms\(^{-1}\)", r"341 ms\(^{-1}\)", r"322 ms\(^{-1}\)"),
  ["B"],
  p(r"Let e be the end correction (the jagged end), \(\ell_1\) and \(\ell_2\) the air-column lengths for the 512 Hz and 256 Hz forks.",
    r"\(\frac{\lambda}{4} = \ell_1 + e\), \(\frac{\lambda}{4} = \ell_2 + e\)",
    r"\(f_1 = \frac{v}{4(\ell_1 + e)}\), \(f_2 = \frac{v}{4(\ell_2 + e)}\)",
    r"\(\ell_1 + e = \frac{v}{4f_1}\) \(\ldots\)(i)",
    r"\(\ell_2 + e = \frac{v}{4f_2}\) \(\ldots\)(ii)",
    "(ii) – (i):",
    r"\(\ell_2 - \ell_1 = \frac{v}{4}\left[\frac{1}{f_2} - \frac{1}{f_1}\right]\)",
    r"\(0.16 = \frac{v}{4}\left[\frac{1}{256} - \frac{1}{512}\right]\)",
    r"\(\Rightarrow v = 328\) m/s"),
  note="The solution's line '\\(\\lambda = a(\\lambda + e)\\)' is a printing slip and is left out; its sketch of the two tubes is not reproduced.")

at(12)

q(19, "Electromagnetic Waves",
  p(r"The mean intensity of radiation on the surface of the Sun is about \(10^8\) W/m\(^2\). The rms value of the corresponding magnetic field is closest to :"),
  opts(r"\(10^2\) T", r"\(10^{-2}\) T", r"\(10^{-4}\) T", "1 T"),
  ["C"],
  p(r"\(I = \frac{B_0^2}{2\mu_0} \cdot c\)",
    r"\(B_0 = \sqrt{\frac{2\mu_0 I}{c}}\)",
    r"\(B_0 \approx 10^{-4}\) T"))

q(20, "Electrostatic Potential and Capacitance",
  p(r"In the circuit shown, find C if the effective capacitance of the whole circuit is to be 0.5 \(\mu\)F. All values in the circuit are in \(\mu\)F.",
    img(20, 12, (395, 755, 830, 995), "capacitor network between terminals A and B: capacitor C in series from A, then a junction from which a 2 capacitor goes down to a parallel pair of 2 and 2 capacitors joined back to B, and a 2 capacitor goes right to a group in which a 2 capacitor and a 1 capacitor are connected with another 2 capacitor between them, returning to B")),
  opts(r"\(\frac{6}{5}\ \mu\)F", r"\(\frac{7}{11}\ \mu\)F", r"4 \(\mu\)F", r"\(\frac{7}{10}\ \mu\)F"),
  ["B"],
  p(r"The network between the junction and B reduces to \(\frac{4}{3}\ \mu\)F in parallel with \(1\ \mu\)F, i.e. \(\frac{7}{3}\ \mu\)F, in series with C.",
    r"\(C_{AB} = 0.5\ \mu\)F \(= \frac{C \cdot \frac{7}{3}}{C + \frac{7}{3}}\)",
    r"\(\frac{1}{2} = \frac{7C}{3C + 7}\)",
    r"\(3C + 7 = 14C\)",
    r"\(C = \frac{7}{11}\ \mu\)F"),
  note="The printed working writes 'C_AB = 0.1 uF' once; it is 0.5 uF (as stated just above and as used in the next line), typed as 0.5. The intermediate reduction of the capacitor network is only shown in a sketch, summarised here in words.")

at(13)

q(21, "Electromagnetic Induction",
  p(r"A 10 m long horizontal wire extends from North East to South West. It is falling with a speed of 5.0 ms\(^{-1}\), at right angles to the horizontal component of the earth's magnetic field of \(0.3 \times 10^{-4}\) Wb/m\(^2\). The value of the induced emf in wire is :"),
  opts(r"\(0.3 \times 10^{-3}\) V", r"\(2.5 \times 10^{-3}\) V", r"\(1.5 \times 10^{-3}\) V", r"\(1.1 \times 10^{-3}\) V"),
  ["D"],
  p(r"The wire makes an angle of 45° with the horizontal component B of the earth's field.".replace(r"°", "°"),
    r"\(\text{Emf} = Bv\ell\sin 45°\)",
    r"\(= 0.3 \times 10^{-4} \times 5 \times 10 \times \frac{1}{\sqrt{2}}\)",
    r"\(= 1.07 \times 10^{-3}\) V",
    r"\(\text{Emf} \approx 1.1\) mV"))

q(22, "Mechanical Properties of Fluids",
  p("A soap bubble, blown by a mechanical pump at the mouth of a tube, increases in volume, with time, at a constant rate. The graph that correctly depicts the time dependence of pressure inside the bubble is given by :"),
  opts(r"Graph of P against \(\log(t)\): a straight line rising from a positive intercept on the P axis",
       r"Graph of P against \(1/t^3\): a straight line rising from a positive intercept on the P axis",
       r"Graph of P against \(1/t\): a straight line rising from a positive intercept on the P axis",
       r"Graph of P against t: a straight line rising from a positive intercept on the P axis"),
  ["C"],
  None,
  status="NEEDS_REVIEW",
  note="Check the option 2 axis label against the original NTA paper. Volume grows as t, so r ∝ t^(1/3) and P = P0 + 4T/r = P0 + k t^(-1/3): a straight line with positive intercept only against 1/t^(1/3). If option 2's axis is really 1/t^(1/3) (printed here as 1/t^3), the answer is option 2; if it is 1/t^3 as printed, no option is right (bonus). The printed key, option 3 (1/t), is wrong either way. Best answer: option 2 (currently recorded: option 3, the printed key, given without working).")

at(14)

q(23, "Mechanical Properties of Fluids",
  p("A long cylindrical vessel is half filled with a liquid. When the vessel is rotated about its own vertical axis, the liquid rises up near the wall. If the radius of vessel is 5 cm and its rotational speed is 2 rotations per second, then the difference in the heights between the centre and the sides, in cm, will be :"),
  opts("2.0", "1.2", "0.1", "0.4"),
  ["A"],
  p(r"Consider a thin element of liquid at distance x from the axis, between pressures P and \(P + dp\).",
    r"\(F_{net} = dF = dp \cdot A\)",
    r"\(dm\,x\omega^2 = dp\,A\)",
    r"\(x\rho A\,dx\,x\omega^2 = dp\,A\)",
    r"\(\Rightarrow \int_{p_0}^{p} dp = \rho\omega^2\int_0^x x\,dx\)",
    r"\(p - p_0 = \frac{\rho\omega^2x^2}{2}\)",
    r"\(\Rightarrow p = p_0 + \frac{\rho\omega^2x^2}{2}\)",
    r"But \(p = p_0 + h\rho g\), if h is the height raised",
    r"\(\therefore p_0 + h\rho g = p_0 + \frac{\rho\omega^2x^2}{2}\)",
    r"\(\Rightarrow\) at \(x = R\)",
    r"\(h\rho g = \frac{\rho\omega^2R^2}{2}\)",
    r"\(h = \frac{\omega^2R^2}{2g} = \frac{(2 \cdot 2\pi)^2 \times (5 \times 10^{-2})^2}{2 \cdot 10}\)",
    r"\(= \frac{16 \cdot \pi^2\, 25 \times 10^{-4}}{2 \cdot 10}\)",
    r"\(= \frac{4000 \times 10^{-4}}{2}\)",
    r"\(= 200 \times 10^{-4}\)",
    r"\(h = 2\) cm"))

at(15)

q(24, "Nuclei",
  p(r"In a radioactive decay chain, the initial nucleus is \(^{232}_{90}\text{Th}\). At the end there are 6 \(\alpha\)-particles and 4 \(\beta\)-particles which are emitted. If the end nucleus is \(^{A}_{Z}X\), A and Z are given by :"),
  opts(r"A = 208 ; Z = 80", r"A = 208 ; Z = 82", r"A = 200 ; Z = 81", r"A = 202 ; Z = 80"),
  ["B"],
  p(r"\(^{232}_{90}\text{Th} \xrightarrow{-6\alpha} {}^{208}_{78}\text{Y} \xrightarrow{-4\beta} {}^{208}_{82}\text{X}\)"))

q(25, "Current Electricity",
  p("The charge on a capacitor plate in a circuit, as a function of time, is shown in the figure :",
    img(25, 15, (420, 335, 810, 590), "graph of charge against time t in s: the charge rises linearly from 0 at t = 0 to 3 at t = 3, stays constant at 3 from t = 3 to t = 6 (dashed verticals at 3, 4 and 6), and then rises linearly again beyond t = 6"),
    r"What is the value of current at t = 4 s ?"),
  opts("zero", r"1.5 \(\mu\)A", r"2 \(\mu\)A", r"3 \(\mu\)A"),
  ["A"],
  p(r"\(i = \frac{dq}{dt}\); at \(t = 4\) s, \(\frac{dq}{dt} = 0\) (slope)",
    r"\(\therefore i = 0\)"))

q(26, "Alternating Current",
  p(r"In the above circuit, \(C = \frac{\sqrt{3}}{2}\ \mu\)F, \(R_2 = 20\ \Omega\), \(L = \frac{\sqrt{3}}{10}\) H and \(R_1 = 10\ \Omega\). Current in L-\(R_1\) path is \(I_1\) and in C-\(R_2\) path it is \(I_2\). The voltage of A.C. source is given by, \(V = 200\sqrt{2}\sin(100\,t)\) volts. The phase difference between \(I_1\) and \(I_2\) is :",
    img(26, 15, (460, 1105, 760, 1315), "an AC source connected across two parallel branches: the upper branch has a capacitor C in series with resistor R2 carrying current I2, and the lower branch has an inductor L in series with resistor R1 carrying current I1")),
  opts(r"60°", r"90°", r"30°", r"0°"),
  ["A", "B", "C", "D"],
  p("[Data not correct]",
    r"\(R_2\) is not given correctly. \(R_2\) should be \(20\ \text{k}\Omega\).",
    r"If \(R_2\) is \(20\ \text{k}\Omega\):",
    r"\(\tan\phi_1 = \frac{X_L}{R_1} = \frac{\omega L}{R_1} = \frac{100\sqrt{3}}{10 \times 10} = \sqrt{3}\)",
    r"\(\tan\phi_2 = \frac{X_C}{R_2} = \frac{1}{\omega CR_2} = \frac{1}{100 \times \frac{\sqrt{3}}{2} \times 10^{-6} \times 20} = \frac{1000}{\sqrt{3}}\)",
    "Further it can not be simplified."),
  status="BONUS",
  key="Career Point answer key (Bonus: the source says the data is not correct)",
  note="The source marks the answer as Bonus and says the data is not correct (R2 should be 20 kilo-ohm); even then its working does not give one of the printed angles. Recorded as BONUS with all four options accepted. The two phasor sketches in the working are not reproduced.")

at(16)

q(27, "Ray Optics and Optical Instruments",
  p("Formation of real image using a biconvex lens is shown below :",
    img(27, 16, (330, 960, 880, 1160), "ray diagram of a biconvex lens with marks 2f and f on each side of it: an upright object arrow stands to the left of the lens between f and 2f; one ray runs parallel to the axis and through the lens and the far focus, another passes through the lens centre, and they meet at an inverted real image on a screen placed beyond 2f on the right"),
    "If the whole set up is immersed in water without disturbing the object and the screen positions, what will one observe on the screen ?"),
  opts("Image disappears", "Magnified image", "Erect real image", "No change"),
  ["A"],
  p(r"In water: \(\frac{1}{f'} = \left(\frac{\mu_1}{\mu_2} - 1\right)\left[\frac{2}{R}\right]\)",
    r"In air: \(\frac{1}{f} = (\mu - 1)\left[\frac{2}{R}\right]\), \(\frac{1}{f} = \left(\frac{3}{2} - 1\right)\left(\frac{2}{R}\right)\), \(f = R\)",
    r"\(f' = \frac{\mu_2R}{2(\mu_1 - \mu_2)}\)",
    r"\(f' = \frac{\frac{4}{3}R}{2\left[\frac{3}{2} - \frac{4}{3}\right]}\)",
    r"\(f' = 4R = 4f \gt 2f\)",
    "The object lies between f and 2f, so in water it lies between the optical centre and f'.",
    r"\(\therefore\) image is virtual and would not be obtained on screen."),
  key="Verified on review (printed key: option 1)",
  note="For a glass lens (μ = 3/2), f = R in air and f' = 4R = 4f in water. The object, between f and 2f, is then inside the focal length, so the image is virtual and nothing forms on the screen: option 1. The printed working used μ = 4/3 for air and reached f' = 8f/3; those lines are corrected to f = R and f' = 4f.")

at(17)

q(28, "Motion in a Plane",
  p(r"Two particles A, B are moving on two concentric circles of radii \(R_1\) and \(R_2\) with equal angular speed \(\omega\). At t = 0, their positions and direction of motion are shown in the figure. :",
    img(28, 17, (480, 690, 750, 940), "two concentric circles about the origin of X-Y axes; particle A on the smaller circle of radius R1 is at the point on the positive x axis and moves in the +y direction, particle B on the larger circle of radius R2 is on the positive x axis further out and moves in the -y direction"),
    r"The relative velocity \(\vec{v}_A - \vec{v}_B\) at \(t = \frac{\pi}{2\omega}\) is given by :"),
  opts(r"\(-\omega(R_1 + R_2)\hat{i}\)", r"\(\omega(R_2 - R_1)\hat{i}\)", r"\(\omega(R_1 + R_2)\hat{i}\)", r"\(\omega(R_1 - R_2)\hat{i}\)"),
  ["B"],
  p(r"\(T = \frac{2\pi}{\omega}\)",
    r"\(\theta = \omega t = \omega \cdot \frac{\pi}{2\omega}\)",
    r"At \(t = \frac{\pi}{2\omega}\), \(\theta = \frac{\pi}{2}\): both particles have turned through \(\pi/2\) (A is on the +y axis moving in the \(-x\) direction, B is on the \(-y\) axis also moving in the \(-x\) direction).",
    r"\(\vec{V}_A = -R_1\omega\,\hat{i}\)",
    r"\(\vec{V}_B = -R_2\omega\,\hat{i}\)",
    r"\(\therefore \vec{V}_A - \vec{V}_B = \omega(R_2 - R_1)\hat{i}\)"),
  note="Option 4 is printed as 'omega (R1 - R1) i'; typed as (R1 - R2), the likely intended text. The printed working gives V_B = +R2 omega i, but its own figure shows V_B pointing in the -x direction; typed as -R2 omega i, which gives the printed final line and answer.")

at(18)

q(29, "Magnetism and Matter",
  p(r"A paramagnetic material has \(10^{28}\) atoms/m\(^3\). Its magnetic susceptibility at temperature 350 K is \(2.8 \times 10^{-4}\). Its susceptibility at 300 K is :"),
  opts(r"\(3.726 \times 10^{-4}\)", r"\(2.672 \times 10^{-4}\)", r"\(3.672 \times 10^{-4}\)", r"\(3.267 \times 10^{-4}\)"),
  ["D"],
  p(r"\(\chi_m \propto \frac{1}{T}\)",
    r"\(\therefore \chi_m = \frac{T_1}{T_2}\chi\)",
    r"\(\chi_m = \frac{350}{300} \times 2.8 \times 10^{-4}\)",
    r"\(\chi_m = 3.267 \times 10^{-4}\)"),
  note="The printed working shows 280/300; it is 350/300 (350 K is given and 350/300 x 2.8 = 3.267), typed as 350/300.")

q(30, "Electromagnetic Waves",
  p("To double the covering range of a TV transmission tower, its height should be multiplied by :"),
  opts("4", "2", r"\(\sqrt{2}\)", r"\(\frac{1}{\sqrt{2}}\)"),
  ["A"],
  p(r"\(d = \sqrt{2hR_e}\)",
    r"\(2d = \sqrt{2h'R_e}\)",
    r"\(\frac{1}{2} = \sqrt{\frac{h}{h'}}\)",
    r"\(h' = 4h\)"))

paper.save()
