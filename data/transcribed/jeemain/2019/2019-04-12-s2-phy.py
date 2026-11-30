"""12 Apr 2019 Shift 2, Physics (Q1-Q30), from Career Point's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2019-04-12-s2-phy")
q, img, at = paper.q, paper.img, paper.at

at(1)

q(1, "Electrostatic Potential and Capacitance",
  p(r"In the given circuit, the charge on \(4\ \mu\text{F}\) capacitor will be :",
    img(1, 1, (535, 435, 725, 630), "a circuit: a 4 microfarad capacitor in series with a parallel pair of 1 microfarad and 5 microfarad capacitors, this branch in parallel with a 3 microfarad capacitor, all in series with a 10 V battery")),
  opts(r"\(5.4\ \mu\text{C}\)", r"\(9.6\ \mu\text{C}\)", r"\(13.4\ \mu\text{C}\)", r"\(24\ \mu\text{C}\)"),
  ["D"],
  p(img(1, 1, (180, 725, 620, 920), "the circuit redrawn: the 1 microfarad and 5 microfarad capacitors in parallel and in series with 4 microfarad, this branch parallel to 3 microfarad, equivalent to a 4 microfarad and a 6 microfarad capacitor in series with the 10 V battery, each carrying charge Q"),
    r"\(10 = \frac{Q}{4} + \frac{Q}{6}\)",
    r"\(10 = \frac{Q}{2}\left(\frac{1}{2} + \frac{1}{3}\right) \Rightarrow 10 = \frac{Q}{2}\left(\frac{5}{6}\right) \Rightarrow Q = 24\ \mu\text{C}\)"))

q(2, "Motion in a Straight Line",
  p(r"A particle is moving with speed \(v = b\sqrt{x}\) along positive x-axis. Calculate the speed of the particle at time \(t = \tau\) (assume that the particle is at origin \(t = 0\))"),
  opts(r"\(\frac{b^2\tau}{\sqrt{2}}\)", r"\(b^2\tau\)", r"\(\frac{b^2\tau}{2}\)", r"\(\frac{b^2\tau}{4}\)"),
  ["C"],
  p(r"\(v = b\sqrt{x}\)",
    r"\(\frac{dx}{dt} = bx^{1/2} \Rightarrow \int_0^x x^{-1/2}\,dx = \int_0^\tau b\,dt\)",
    r"\(\Rightarrow 2\sqrt{x_\tau} = b\tau \Rightarrow \sqrt{x_\tau} = \frac{b\tau}{2}\)",
    r"\(v_\tau = b\,\frac{b\tau}{2} = \frac{b^2\tau}{2}\)",
    r"\(v_\tau = \frac{b^2\tau}{2}\)"))

at(2)

q(3, "Ray Optics and Optical Instruments",
  p(r"A transparent cube of side, made of a material of refractive index \(\mu_2\), is immersed in a liquid of refractive index \(\mu_1\) (\(\mu_1 \lt \mu_2\)). A ray is incident on the face AB at an angle \(\theta\) (shown in the figure). Total internal reflection takes place at point E on the face BC.",
    img(3, 2, (500, 430, 730, 635), "a square cube ABCD with B top left, C top right, A bottom left, D bottom right, of index mu2, in liquid of index mu1; a ray enters face AB at an angle theta to the horizontal dashed normal, travels up to point E on face BC and reflects down to the right"),
    r"Then \(\theta\) must satisfy :"),
  opts(r"\(\theta \gt \sin^{-1}\sqrt{\frac{\mu_2^2}{\mu_1^2} - 1}\)", r"\(\theta \lt \sin^{-1}\sqrt{\frac{\mu_2^2}{\mu_1^2} - 1}\)",
       r"\(\theta \lt \sin^{-1}\frac{\mu_1}{\mu_2}\)", r"\(\theta \gt \sin^{-1}\frac{\mu_1}{\mu_2}\)"),
  ["B"],
  p(img(3, 2, (180, 815, 400, 995), "the same cube with the refracted ray inside making angle alpha with the horizontal normal at the face AB, and angle 90 degrees minus alpha with the vertical normal at point E on the top face"),
    "By snell's law",
    r"\(\mu_1\sin\theta = \mu_2\sin\alpha\) ... (1)",
    "For TIR",
    r"\(\mu_2\sin(90 - \alpha) \gt \mu_1\)",
    "From eq. (1)",
    r"\(\sin\alpha = \frac{\mu_1}{\mu_2}\sin\theta\)",
    r"\(\cos\alpha = \sqrt{\frac{\mu_2^2 - \mu_1^2\sin^2\theta}{\mu_2^2}}\)",
    r"\(\cos\alpha = \sqrt{\frac{\mu_2^2}{\mu_2^2} - \frac{\mu_1^2\sin^2\theta}{\mu_2^2}}\)",
    r"\(\cos\alpha = \sqrt{1 - \frac{\mu_1^2}{\mu_2^2}\sin^2\theta}\) ... (2)",
    r"\(\sin(90 - \alpha) \gt \frac{\mu_1}{\mu_2}\)",
    r"\(\cos\alpha \gt \frac{\mu_1}{\mu_2}\)",
    "using eq. (2)",
    r"\(\sqrt{1 - \frac{\mu_1^2}{\mu_2^2}\sin^2\theta} \gt \frac{\mu_1}{\mu_2}\)",
    r"\(1 - \frac{\mu_1^2}{\mu_2^2}\sin^2\theta \gt \frac{\mu_1^2}{\mu_2^2}\)",
    r"\(\frac{\mu_1^2}{\mu_2^2}\sin^2\theta \lt \left(1 - \frac{\mu_1^2}{\mu_2^2}\right)\)",
    r"\(\Rightarrow \sin^2\theta \lt \left(\frac{\mu_2^2}{\mu_1^2} - 1\right) \Rightarrow \theta \lt \sin^{-1}\left(\sqrt{\frac{\mu_2^2}{\mu_1^2} - 1}\right)\)"))

at(3)

q(4, "Electric Charges and Fields",
  p(r"Let a total charge 2 Q be distributed in a sphere of radius R, with the charge density given by \(\rho(r) = kr\), where r is the distance from the centre. Two charges A and B, of \(-Q\) each, are placed on diametrically opposite points, at equal distance, a from the centre. If A and B do not experience any force, then :"),
  opts(r"\(a = 8^{-1/4}R\)", r"\(a = 2^{-1/4}R\)", r"\(a = \frac{3R}{2^{1/4}}\)", r"\(a = R/\sqrt{3}\)"),
  ["A"],
  p(img(4, 3, (180, 975, 575, 1115), "left: a sphere with charges A and B on a diameter, each at distance a from the centre; right: the same sphere with a thin spherical shell of radius r and thickness dr, and charge B at distance a from the centre"),
    r"Total charge = 2 Q",
    r"Charge density \(\rho = kr\)",
    r"Radius = R",
    r"\(d(\text{vol.}) = 4\pi r^2\,dr\), \(dq = \rho\,(d(\text{vol.}))\)",
    r"Force on charge at B will be due to charge at A and due to force applied by the charge in sphere",
    r"\(\int dq = \int_0^R Kr\,4\pi r^2\,dr\)",
    r"\(2Q = K4\pi\int_0^R r^3\,dr\)",
    r"\(2Q = \frac{K4\pi R^4}{4}\)",
    r"\(K = \frac{2Q}{\pi R^4}\) ...(1)",
    r"\(F_{BA} = F_{sphere}\)",
    r"Force on charge B due to element \(dF = \frac{k(dq)Q}{a^2} = \frac{k(K4\pi r^3)Q\,dr}{a^2}\)",
    r"\(F = \frac{kQK4\pi}{a^2}\int_0^a r^3\,dr = \frac{kQK4\pi a^2}{4}\)",
    r"\(F = kQK\pi a^2\)",
    r"\(F_{BA} = F_{sphere}\)",
    r"\(\Rightarrow \frac{kQ^2}{(2a)^2} = kQK\pi a^2\) \(\Rightarrow\) by replacing the value of K from (1)",
    r"\(\frac{Q^2}{4a^2} = \frac{2Q^2}{\pi R^4}\pi a^2\)",
    r"\(\Rightarrow a^4 = \frac{R^4}{8}\)",
    r"\(\Rightarrow a = R\,8^{-1/4}\)"))

at(4)

q(5, "Thermodynamics",
  p(r"A Carnot engine has an efficiency of 1/6. When the temperature of the sink is reduced by 62\(^\circ\)C, its efficiency is doubled. The temperatures of the source and the sink are, respectively,"),
  opts(r"99\(^\circ\)C, 37\(^\circ\)C", r"124\(^\circ\)C, 62\(^\circ\)C", r"37\(^\circ\)C, 99\(^\circ\)C", r"62\(^\circ\)C, 124\(^\circ\)C"),
  ["A"],
  p(r"\(\eta = \frac{1}{6}\)",
    r"\(\frac{1}{6} = 1 - \frac{T_L}{T_H}\) ... (1)",
    r"\(\frac{1}{3} = 1 - \frac{(T_L - 62)}{T_H}\) ... (2)",
    r"Solving eq. (1): \(\frac{1}{6} = \frac{T_H - T_L}{T_H} \Rightarrow T_H = 6T_H - 6T_L\)",
    r"\(6T_L = 5T_H\), \(T_H = \frac{6T_L}{5}\)",
    r"Solving eq. (2): \(\frac{1}{3} = \frac{T_H - (T_L - 62)}{T_H} \Rightarrow T_H = 3T_H - 3T_L + 186\)",
    r"\(\Rightarrow 2T_H = 3T_L - 186\)",
    r"\(2 \times \frac{6T_L}{5} = 3T_L - 186\)",
    r"\(\Rightarrow 12T_L = 15T_L - 930 \Rightarrow 3T_L = 930\)",
    r"\(T_L = 310\ \text{K}\)",
    r"\(T_L = 310 - 273 = 37\,^\circ\text{C}\)",
    "Source temp. is higher &amp; sink temp. is lower",
    r"\(T_H = \frac{6T_L}{5} = \frac{6 \times 310}{5} = 372\ \text{K} = 99\,^\circ\text{C}\)"),
  key="Verified on review (Career Point key: option 3; its own working gives option 1)",
  note="The source key is option 3 (37 C, 99 C), but the source must be the hotter reservoir: the working gives sink 310 K = 37 C and source 372 K = 99 C, which is option 1. Check: 1 - 310/372 = 1/6 and 1 - 248/372 = 1/3.")

at(5)

q(6, "Laws of Motion",
  p(r"A smooth wire of length \(2\pi r\) is bent into a circle and kept in a vertical plane. A bead can slide smoothly on the wire. When the circle is rotating with angular speed \(\omega\) about the vertical diameter AB, as shown in figure, the bead is at rest with respect to the circular ring at position P as shown. Then the value of \(\omega^2\) is equal to -",
    img(6, 5, (520, 215, 700, 470), "a circle of radius r, centre O, rotating with angular speed omega about its vertical diameter AB (A top, B bottom); a bead at point P on the right of the lower part of the ring, at horizontal distance r/2 from the axis")),
  opts(r"\((g\sqrt{3})/r\)", r"\(2g/r\)", r"\(\frac{\sqrt{3}g}{2r}\)", r"\(2g/(r\sqrt{3})\)"),
  ["D"],
  p(img(6, 5, (180, 615, 420, 860), "the circle with the bead at P at horizontal distance r/2 from the axis; the radius OP makes angle theta with the horizontal; the bead's weight components mg sin theta along the ring and mg cos theta are marked"),
    img(6, 5, (455, 640, 700, 800), "free-body diagram of the bead: normal reaction N, m omega squared r/2 times sin theta, m omega squared r/2 horizontally, mg sin theta plus m omega squared r/2 times cos theta along the ring, and mg cos theta"),
    r"\(m\omega^2\frac{r}{2}\sin\theta = mg\cos\theta\)",
    r"\(\omega^2 = \frac{2g}{r\tan\theta}\)",
    r"\(\tan\theta = \frac{\sqrt{r^2 - r^2/4}}{r/2} = \frac{\frac{\sqrt{3}r}{2}}{\frac{r}{2}} = \sqrt{3} \Rightarrow \omega^2 = \frac{2g}{\sqrt{3}r}\)"))

q(7, "Electromagnetic Waves",
  p(r"A plane electromagnetic wave having a frequency \(\nu = 23.9\) GHz propagates along the positive z-direction in free space. The peak value of the Electric Field is 60 V/m. Which among the following is the acceptable magnetic field component in the electromagnetic wave ?"),
  opts(r"\(\vec{B} = 2 \times 10^{-7}\sin(1.5 \times 10^2 x + 0.5 \times 10^{11}t)\hat{j}\)",
       r"\(\vec{B} = 60\sin(0.5 \times 10^3 x + 1.5 \times 10^{11}t)\hat{k}\)",
       r"\(\vec{B} = 2 \times 10^{-7}\sin(0.5 \times 10^3 z + 1.5 \times 10^{11}t)\hat{i}\)",
       r"\(\vec{B} = 2 \times 10^{-7}\sin(0.5 \times 10^3 z - 1.5 \times 10^{11}t)\hat{i}\)"),
  ["D"],
  p(r"\(\nu = 23.9\) GHz",
    r"\(E_0 = 60\) V/m",
    r"\(\because \frac{E_0}{B_0} = C \Rightarrow B_0 = \frac{E_0}{C} = \frac{60}{3 \times 10^8} = 2 \times 10^{-7}\)",
    "Since the wave is propagating in positive z-direction",
    "So acceptable magnetic field component will be",
    r"\(\vec{B} = 2 \times 10^{-7}\sin(0.5 \times 10^3 z - 1.5 \times 10^{11}t)\hat{i}\)"))

at(6)

q(8, "Electromagnetic Induction",
  p(r"Consider the LR circuit shown in the figure. If the switch S is closed at \(t = 0\) then the amount of charge that passes through the battery between \(t = 0\) and \(t = \frac{L}{R}\) is :",
    img(8, 6, (470, 500, 760, 660), "a series circuit of an inductor L, a resistor R, a battery E and a switch S, with the current i marked going up the left side")),
  opts(r"\(\frac{7.3\,EL}{R^2}\)", r"\(\frac{2.7\,EL}{R^2}\)", r"\(\frac{EL}{7.3\,R^2}\)", r"\(\frac{EL}{2.7\,R^2}\)"),
  ["D"],
  p(r"\(I = I_{max.}\left(1 - e^{-\frac{Rt}{L}}\right)\), \(I_{max.} = \frac{E}{R}\)",
    r"\(\frac{dq}{dt} = \frac{E}{R}\left(1 - e^{-R\frac{t}{L}}\right)\)",
    r"\(\int_0^{L/R} dq = \frac{E}{R}\int_0^{L/R}\left(1 - e^{-R\frac{t}{L}}\right)dt\)",
    r"\(Q = \frac{E}{R}\left[t + \frac{L}{R}e^{-R\frac{t}{L}}\right]_0^{L/R}\)",
    r"\(= \frac{E}{R}\left[\frac{L}{R} + \frac{L}{R}e^{-1} - \frac{L}{R}\right]\)",
    r"\(Q = \frac{EL}{R^2 e} \Rightarrow Q = \frac{EL}{2.7R^2}\)"))

q(9, "Thermal Properties of Matter",
  p(r"One kg of water, at 20\(^\circ\)C, heated in an electric kettle whose heating element has a mean (temperature averaged) resistance of \(20\ \Omega\). The rms voltage in the mains is 200 V. Ignoring heat loss from the kettle, time taken for water to evaporate fully, is close to :",
    r"[Specific heat of water = 4200 J/(kg \(^\circ\)C), Latent heat of water = 2260 kJ/kg]"),
  opts("10 minutes", "22 minutes", "3 minutes", "16 minutes"),
  ["B"],
  p(r"\(R = 20\ \Omega\), \(P = \frac{V^2}{R} = \frac{200 \times 200}{20} = 2000\) watt",
    r"\(V = 200\) V",
    r"1 kg water \(20^\circ\text{C} \to\) 1 kg water \(100^\circ\text{C}\)",
    r"Heat required \(Q_1 = ms\Delta T = (1)(4200)(80) = 336000\)",
    r"1 kg water \(100^\circ\text{C} \to\) 1 kg vapour",
    r"Heat required \(Q_2 = mL = (1)\,2260 \times 1000 = 2260000\)",
    "(power) (time) = total heat required",
    r"\(\Rightarrow 2000 \times \text{time} = 2260000 + 336000\)",
    "time = 1298 sec.",
    r"time = 21.63 mint. \(\simeq\) 22 minute"))

at(7)

q(10, "Atoms",
  p(r"Consider an electron in a hydrogen atom revolving in its second excited state (having radius 4.65 Å). The de-Broglie wavelength of this electron is :"),
  opts(r"6.6 Å", r"3.5 Å", r"9.7 Å", r"12.9 Å"),
  ["C"],
  p(r"\(n = 3\) (second excited state)",
    r"\(2\pi r_n = n\lambda_{dB}\)",
    r"\(\Rightarrow \lambda_{dB} = \frac{2\pi r_3}{n} = \frac{2 \times 3.14 \times 4.65}{3} \simeq 9.7\) Å"))

q(11, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p(r"In an amplitude modulator circuit, the carrier wave is given by, \(C(t) = 4\sin(20000\,\pi t)\) while modulating signal is given by, \(m(t) = 2\sin(2000\,\pi t)\). The values of modulation index and lower side band frequency are :"),
  opts("0.3 and 9 kHz", "0.5 and 10 kHz", "0.4 and 10 kHz", "0.5 and 9 kHz"),
  ["D"],
  p(r"\(C(t) = 4\sin(20000\,\pi t)\), \(A_c = 4\), \(\nu_c = 10{,}000\)",
    r"\(m(t) = 2\sin(2000\pi t)\), \(A_m = 2\), \(\nu_m = 1000\)",
    r"Modulation index \(\mu = \frac{A_m}{A_c} = \frac{2}{4} = \frac{1}{2} = 0.5\)",
    r"Lower side band frequency \(= \nu_L - \nu_m\)",
    r"\(= 10{,}000 - 1000\)",
    r"\(= 9000\)",
    r"\(= 9\) kHz"))

q(12, "Atoms",
  p(r"The electron in a hydrogen atom first jumps from the third excited state to the second excited state and subsequently to the first excited state. The ratio of the respective wavelengths, \(\lambda_1/\lambda_2\), of the photons emitted in this process is :"),
  opts("22/5", "7/5", "9/7", "20/7"),
  ["D"],
  p(img(12, 8, (180, 165, 730, 360), "an energy level diagram with levels n = 1 to 7 as horizontal lines; the electron jumps from n = 4 to n = 3 emitting wavelength lambda 1, then from n = 3 to n = 2 emitting wavelength lambda 2"),
    r"\(\frac{hc}{\lambda_1} = 13.6\left(\frac{1}{9} - \frac{1}{16}\right)\)",
    r"\(\frac{hc}{\lambda_2} = 13.6\left(\frac{1}{4} - \frac{1}{9}\right)\)",
    r"\(\frac{\lambda_2}{\lambda_1} = \frac{\left(\frac{7}{9 \times 16}\right)}{\left(\frac{5}{9 \times 4}\right)}\)",
    r"\(\frac{\lambda_2}{\lambda_1} = \frac{7}{9 \times 16} \times \frac{9 \times 4}{5} = \frac{\lambda_2}{\lambda_1} = \frac{7}{20}\)",
    r"\(\frac{\lambda_1}{\lambda_2} = \frac{20}{7}\)"))

at(8)

q(13, "Wave Optics",
  p(r"A system of three polarizers \(P_1, P_2, P_3\) is set up such that the pass axis of \(P_3\) is crossed with respect to that of \(P_1\). The pass axis of \(P_2\) is inclined at \(60^\circ\) to the pass axis of \(P_3\). When a beam of unpolarized light of intensity \(I_0\) is incident on \(P_1\), the intensity of light transmitted by the three polarizers is I. The ratio \((I_0/I)\) equals (nearly):"),
  opts("10.67", "5.33", "16.00", "1.80"),
  ["A"],
  p(r"When unpolarized light of intensity \(I_0\) passes through \(P_1\), \(P_2\) and \(P_3\), let the emergent light from \(P_1\), \(P_2\) and \(P_3\) be \(I_1\), \(I_2\) &amp; \(I_3\). Then from Malus law",
    r"\(I = I_0\cos^2\theta\)",
    r"\(I_0\) = Incident Intensity",
    r"\(\theta\) = Angle between pass axes and incident light",
    r"So \(I_1 = \frac{I_0}{2}\) \(\because \langle\cos^2\theta\rangle = \frac{1}{2}\)",
    r"\(I_2 = \frac{I_0}{2}\cos^2 30^\circ = \frac{3I_0}{8}\)",
    r"\(I_3 = \frac{3I_0}{8}\cos^2 60^\circ = \frac{3I_0}{32}\)",
    r"So \(I = \frac{3I_0}{32}\)",
    r"\(\frac{I_0}{I} = \frac{32}{3} = 10.67\)"))

q(14, "Thermodynamics",
  p("A diatomic gas with rigid molecules does 10 J of work when expanded at constant pressure. What would be the heat energy absorbed by the gas, in this process ?"),
  opts("35 J", "40 J", "25 J", "30 J"),
  ["A"],
  p(r"\(W = 10\) J at constant pressure",
    r"\(W = P(V_2 - V_1) = PV_2 - PV_1\)",
    r"\(10 = nR(T_2 - T_1) = nR\Delta T\)",
    r"\(\Delta Q = \Delta W + \Delta U\)",
    r"\(= 10\ \text{J} + \frac{nf}{2}R\Delta T\)",
    r"\(= 10\ \text{J} + \frac{5}{2}(10\ \text{J})\)",
    r"\(\Delta Q = 35\) J"))

at(9)

q(15, "Laws of Motion",
  p(r"A block of mass 5 kg is (i) pushed in case (A) and (ii) pulled in case (B), by a force \(F = 20\) N, making an angle of \(30^\circ\) with the horizontal, as shown in the figures. The coefficient of friction between the block and floor is \(\mu = 0.2\). The difference between the accelerations of the blocks, in case (B) and case (A) will be : (\(g = 10\ \text{ms}^{-2}\))",
    img(15, 9, (420, 620, 810, 770), "two blocks on a floor: in case (A) the force F = 20 N pushes the block down and to the right at 30 degrees below the horizontal; in case (B) the force F = 20 N pulls the block up and to the right at 30 degrees above the horizontal")),
  opts(r"\(3.2\ \text{ms}^{-2}\)", r"\(0.8\ \text{ms}^{-2}\)", r"\(0\ \text{ms}^{-2}\)", r"\(0.4\ \text{ms}^{-2}\)"),
  ["B"],
  p(img(15, 9, (190, 870, 490, 1080), "Case A free-body diagram: normal N1 up, weight mg down, force 20 N at 30 degrees below the horizontal with components 20 cos 30 = 10 root 3 horizontal and 20 sin 30 = 10 vertical; mu = 0.2"),
    img(15, 9, (595, 870, 860, 1045), "Case B free-body diagram: normal N2 up, 10 up, weight mg down, force 20 at 30 degrees above the horizontal with horizontal component 10 root 3"),
    r"Case-A: \(N_1 = mg + 10\), \((f_s)_{max} = 0.2 \times (60) = 12\) N",
    r"Case-B: \(N_2 = mg - 10 = 50 - 10 = 40\) N, \((f_s)_{max.} = 0.2 \times 40 = 8\) N",
    r"\(a_A = \frac{10\sqrt{3} - 12}{5} = \frac{17.32 - 12}{5} = \frac{5.32}{5}\)",
    r"\(a_B = \frac{10\sqrt{3} - 8}{5} = \frac{17.32 - 8}{5} = \frac{9.32}{5}\)",
    r"difference between acceleration \(a_B - a_A = \frac{1}{5}(9.32 - 5.32) = \frac{4}{5}\)",
    r"\(\Delta a = 0.8\ \text{m/s}^2\)"))

at(10)

q(16, "Moving Charges and Magnetism",
  p(r"A moving coil galvanometer, having a resistance G, produces full scale deflection when a current \(I_g\) flows through it. This galvanometer can be converted into (i) an ammeter of range 0 to \(I_0\) (\(I_0 \gt I_g\)) by connecting a shunt resistance \(R_A\) to it and (ii) into a voltmeter of range 0 to V (\(V = GI_0\)) by connecting a series resistance \(R_V\) to it. Then,"),
  opts(r"\(R_AR_V = G^2\) and \(\frac{R_A}{R_V} = \frac{I_g}{(I_0 - I_g)}\)",
       r"\(R_AR_V = G^2\left(\frac{I_g}{I_0 - I_g}\right)\) and \(\frac{R_A}{R_V} = \left(\frac{I_0 - I_g}{I_g}\right)^2\)",
       r"\(R_AR_V = G^2\left(\frac{I_0 - I_g}{I_g}\right)\) and \(\frac{R_A}{R_V} = \left(\frac{I_g}{(I_0 - I_g)}\right)^2\)",
       r"\(R_AR_V = G^2\) and \(\frac{R_A}{R_V} = \left(\frac{I_g}{I_0 - I_g}\right)^2\)"),
  ["D"],
  p("Galvanometer is converted into ammeter of range 0 to \\(I_0\\).",
    img(16, 10, (180, 560, 450, 697), "the galvanometer G carrying current I_g in parallel with a shunt resistor S = R_A carrying I_0 - I_g, with total current I_0 entering"),
    r"\(I_gG = (I_0 - I_g)R_A\)",
    r"\(R_A = \frac{I_gG}{(I_0 - I_g)}\) ... (1)",
    "Galvanometer is converted into voltmeter of range 0 to V",
    img(16, 10, (180, 805, 440, 910), "the galvanometer G in series with a resistor R_V, both carrying current I_g, inside a dashed box"),
    r"\(V = I_g(G + R_V)\)",
    r"\(GI_0 = I_g(G + R_V)\)",
    r"\(R_V = \frac{GI_0}{I_g} - G\)",
    r"\(R_V = \frac{G(I_0 - I_g)}{I_g}\) ... (2)",
    r"So from (1) &amp; (2)",
    r"\(R_AR_V = G^2\)",
    r"\(\frac{R_A}{R_V} = \left(\frac{I_g}{I_0 - I_g}\right)^2\)"))

q(17, "Mechanical Properties of Fluids",
  p(r"A solid sphere, of radius R acquires a terminal velocity \(v_1\) when falling (due to gravity) through a viscous fluid having a coefficient of viscosity \(\eta\). The sphere is broken into 27 identical solid spheres. If each of these spheres acquires a terminal velocity, \(v_2\), when falling through the same fluid, the ratio \((v_1/v_2)\) equals :"),
  opts("1/9", "1/27", "9", "27"),
  ["C"],
  p(r"\(\frac{4}{3}\pi R^3 = 27 \times \frac{4}{3}\pi r^3\)",
    r"\(\Rightarrow r^3 = \frac{R^3}{3^3} \Rightarrow r = \frac{R}{3}\)",
    r"\(V_1 = \frac{(\rho_0 - \rho_{liq.})\frac{4}{3}\pi R^3 g}{6\pi\eta R}\)",
    r"\(V_2 = \frac{(\rho_0 - \rho_{liq.})\frac{4}{3}\pi\left(\frac{R}{3}\right)^3 g}{6\pi\eta\left(\frac{R}{3}\right)} = \frac{(\rho_0 - \rho_{liq.})\frac{4}{3}\pi R^3 g \times \frac{1}{27}}{6\pi\eta R \times \frac{1}{3}}\)",
    r"\(V_2 = \frac{V_1}{9}\)"))

at(11)

q(18, "Waves",
  p(r"Two sources of sound \(S_1\) and \(S_2\) produce sound waves of same frequency 660 Hz. A listener is moving from source \(S_1\) towards \(S_2\) with a constant speed u m/s and he hears 10 beats/s. The velocity of sound is 330 m/s. Then, u equals :"),
  opts("10.0 m/s", "5.5 m/s", "15.0 m/s", "2.5 m/s"),
  ["D"],
  p(r"Source \(S_1\), observer O moving with speed u towards \(S_2\), and source \(S_2\).",
    r"As observer goes away from source \(S_1\) so apparent frequency",
    r"\(\nu_1 = \frac{(v - v_0)}{v}\nu\)  (v = speed of sound, \(v_0\) = speed of observer)",
    r"\(= \left(\frac{330 - u}{330}\right) \times 660\)",
    r"\(\nu_1 = 2 \times 330 - 2u\) ... (1)",
    r"As observer goes towards source \(S_2\) so apparent frequency",
    r"\(\nu_2 = \frac{(v + v_0)}{v}\nu\)",
    r"\(= \left(\frac{330 + u}{330}\right) \times 660\)",
    r"\(\nu_2 = 2 \times 330 + 2u\) ... (2)",
    "According to question",
    r"\(\nu_2 - \nu_1 = 10\)",
    r"\(4u = 10\)",
    r"\(u = 2.5\) m/s"))

at(12)

q(19, "Moving Charges and Magnetism",
  p(r"An electron, moving along the x-axis with an initial energy of 100 eV, enters a region of magnetic field \(\vec{B} = (1.5 \times 10^{-3}\ \text{T})\,\hat{k}\) at S (See figure). The field extends between x = 0 and x = 2 cm. The electron is detected at the point Q on a screen placed 8 cm away from the point S. The distance d between P and Q (on the screen) is :",
    r"(electron's charge = \(1.6 \times 10^{-19}\) C, mass of electron = \(9.1 \times 10^{-31}\) kg)",
    img(19, 12, (470, 305, 760, 625), "an electron starts at S on the left edge of a 2 cm wide region of out-of-page magnetic field (dots); undeviated it would travel along the horizontal line to P on a screen 8 cm from S, but it is deflected upward and reaches point Q on the screen, a distance d above P")),
  opts("2.25 cm", "12.87 cm", "1.22 cm", "11.65 cm"),
  ["B"],
  p(r"\(R = \frac{\sqrt{2mk}}{qB}\)",
    r"\(= \frac{\sqrt{2 \times 9.1 \times 10^{-31} \times 100 \times 1.6 \times 10^{-19}}}{1.6 \times 10^{-19} \times 1.5 \times 10^{-3}}\)",
    r"\(R = 2.24\) cm",
    img(19, 12, (180, 870, 590, 1160), "the electron's path: a circular arc of radius R through the field region of width x, leaving at angle theta to the horizontal, then a straight line over 6 cm to the screen, rising a height h there; the vertical offset of the arc is R(1 - cos theta)"),
    r"\(\sin\theta = \frac{x}{R} = \frac{2}{2.24} = 0.89\)",
    r"\(\tan\theta = \frac{0.89}{0.45} \simeq 1.97 = \frac{h}{6}\)",
    r"\(h = 11.82\) cm",
    r"\(\cos\theta = 0.45\)",
    r"\(d = h + 2(1 - 0.45) = 11.82 + 2(1 - 0.45) \simeq 12.9\) cm"))

at(13)

q(20, "Nuclei",
  p(r"Half lives of two radioactive nuclei A and B are 10 minutes and 20 minutes, respectively, If initially a sample has equal number of nuclei, then after 60 minutes, the ratio of decayed numbers of nuclei A and B will be :"),
  opts("9 : 8", "1 : 8", "8 : 1", "3 : 8"),
  ["A"],
  p(r"\(A_1 = \frac{A_0}{2^{60/10}} = \frac{A_0}{2^6} = \frac{A_0}{64}\)",
    r"\(A_2 = \frac{A_0}{2^{60/20}} = \frac{A_0}{2^3} = \frac{A_0}{8}\)",
    r"No. of decayed nuclei \(A_1' = A_0 - \frac{A_0}{64} = \frac{63}{64}\)",
    r"\(A_2' = A_0 - \frac{A_0}{8} = \frac{7}{8}\)",
    r"Ratio \(= \frac{63}{64} \times \frac{8}{7} = \frac{9}{8}\)"))

q(21, "Waves",
  p(r"A tuning fork of frequency 480 Hz is used in an experiment for measuring speed of sound (v) in air by resonance tube method. Resonance is observed to occur at two successive lengths of the air column, \(l_1 = 30\) cm and \(l_2 = 70\) cm. Then, v is equal to -"),
  opts(r"\(338\ \text{ms}^{-1}\)", r"\(384\ \text{ms}^{-1}\)", r"\(379\ \text{ms}^{-1}\)", r"\(332\ \text{ms}^{-1}\)"),
  ["B"],
  p(r"\(l_1 = 30\) cm",
    r"\(l_2 = 70\) cm, \(\nu = 480\)",
    r"\(v = 2(l_2 - l_1)\nu\)",
    r"\(= 2(70 - 30) \times 10^{-2} \times 480\)",
    r"\(= 2 \times 40 \times 10^{-2} \times 480\)",
    r"\(= 384\) m/sec"))

q(22, "Kinetic Theory",
  p(r"The number density of molecules of a gas depends on their distance r from the origin as, \(n(r) = n_0e^{-\alpha r^4}\). Then the total number of molecules is proportional to :"),
  opts(r"\(n_0\alpha^{-3/4}\)", r"\(\sqrt{n_0}\,\alpha^{1/2}\)", r"\(n_0\alpha^{1/4}\)", r"\(n_0\alpha^{-3}\)"),
  ["A", "B", "C", "D"],
  p(r"\(n = n_0e^{-\alpha r^4}\)",
    img(22, 13, (180, 1030, 360, 1160), "a sphere with a thin shell of radius r and thickness dr marked"),
    "taken an element hollow sphere of thickness dr",
    r"Vol. of element \(dV = (4\pi r^2)dr\)",
    r"no. of molecules in elementary volume \(= n_0e^{-\alpha r^4}\,4\pi r^2\,dr\)",
    r"total no. of molecules \(= n_0\,4\pi\int_0^\infty r^2e^{-\alpha r^4}\,dr = ?\)",
    r"<b>Note :</b> This equation can't be solved so it should be bonus and full marks should given to students."),
  status="BONUS",
  key="Career Point answer key (Bonus: the source says the integral cannot be solved by the expected method)",
  note="The source marks the answer as Bonus. Its note says the integral cannot be solved so full marks should be given. Recorded as BONUS with all four options accepted. (Substituting u = alpha r^4 gives N proportional to n_0 alpha^(-3/4), which is option (1).)")

at(14)

q(23, "Waves",
  p(r"A small speaker delivers 2 W of audio output. At what distance from the speaker will one detect 120 dB intensity sound ? [Given reference intensity of sound as \(10^{-12}\ \text{W/m}^2\)]"),
  opts("20 cm", "10 cm", "40 cm", "30 cm"),
  ["C"],
  p(r"\(L = 10\log\frac{I}{I_0}\)",
    r"\(120 = 10\log\frac{I}{I_0}\)",
    r"\(12 = \log_{10}\frac{I}{10^{-12}}\)",
    r"\(\frac{I}{10^{-12}} = 10^{12}\)",
    r"\(I = 1 = \frac{P}{4\pi r^2}\)",
    r"\(r^2 = \frac{2}{4\pi \times 1}\)",
    r"\(r = \sqrt{\frac{2}{4\pi}}\ \text{m} = 100 \times \sqrt{\frac{1}{2\pi}} = 100 \times 0.399 \simeq 39.9 \simeq 40\) cm"))

q(24, "Mechanical Properties of Solids",
  p(r"A uniform cylindrical rod of length L and radius r, is made from a material whose Young's modulus of Elasticity equals Y. When this rod is heated by temperature T and simultaneously subjected to a net longitudinal compressional force F, its length remains unchanged. The coefficient of volume expansion, of the material of the rod, is (nearly) equal to :"),
  opts(r"\(3F/(\pi r^2YT)\)", r"\(6F/(\pi r^2YT)\)", r"\(F/(3\pi r^2YT)\)", r"\(9F/(\pi r^2YT)\)"),
  ["A"],
  p(r"\(Y = \frac{\frac{F}{\pi r^2}}{\frac{\Delta\ell}{\ell}} \Rightarrow Y = \frac{F}{\pi r^2} \times \frac{\ell}{\Delta\ell}\)",
    r"\(\Delta\ell = \frac{F\ell}{\pi r^2Y}\)",
    "change in length due to temperature change",
    r"\(\Delta\ell = \ell\alpha\Delta T\)",
    r"\(\ell\alpha T = \frac{F\cdot\ell}{\pi r^2Y}\)",
    r"\(\Rightarrow \alpha = \frac{F}{\pi r^2YT}\)",
    r"\(\gamma = 3\alpha = \frac{3F}{\pi r^2YT}\)"))

at(15)

q(25, "Moving Charges and Magnetism",
  p(r"Find the magnetic field at point P due to a straight line segment AB of length 6 cm carrying a current of 5A. (See figure) (\(\mu_0 = 4\pi \times 10^{-7}\ \text{N-A}^{-2}\))",
    img(25, 15, (495, 160, 730, 462), "a triangle with the base AB of length 6 cm (current directed from A to B) and the apex P above the base's midpoint, with the two sloping sides each 5 cm long; a dashed vertical line from P meets the base")),
  opts(r"\(1.5 \times 10^{-5}\ \text{T}\)", r"\(3.0 \times 10^{-5}\ \text{T}\)", r"\(2.0 \times 10^{-5}\ \text{T}\)", r"\(2.5 \times 10^{-5}\ \text{T}\)"),
  ["A"],
  p(img(25, 15, (180, 528, 380, 730), "the triangle with P at the top, the perpendicular of 4 cm from P to the base, half-base of 3 cm, slant side of 5 cm and angle theta_1 at P between the perpendicular and the slant side"),
    r"\(B = \frac{\mu_0 i}{4\pi d}(\sin\theta_1 + \sin\theta_2)\)",
    r"\(= \frac{5}{4 \times 10^{-2}}\left(\frac{3}{5} + \frac{3}{5}\right) \times 10^{-7}\)  \(4\ \text{cm} = 4 \times 10^{-2}\) m",
    r"\(= \frac{5}{4} \times 2\,\frac{3 \times 10^{-7}}{5 \times 10^{-2}}\)",
    r"\(B = 1.5 \times 10^{-5}\) T"))

q(26, "Oscillations",
  p(r"A spring whose unstretched length is \(l\) has a force constant k. The spring is cut into two pieces of unstretched lengths \(l_1\) and \(l_2\) where, \(l_1 = nl_2\) and n is an integer. The ratio \(k_1/k_2\) of the corresponding force constant, \(k_1\) and \(k_2\) will be ;"),
  opts(r"\(\frac{1}{n^2}\)", r"\(\frac{1}{n}\)", r"\(n^2\)", r"\(n\)"),
  ["B"],
  p(r"\(l, k\) = \(l_1, k_1\) + \(l_2, k_2\) (the two pieces joined end to end)",
    r"given \(l_1 = nl_2\)",
    r"\(k_1 = \frac{1/l_1}{1/l} \times k = \frac{k\,l}{l_1}\)",
    r"\(k_2 = \frac{1/l_2}{1/l} \times k = \frac{k\,l}{l_2}\)",
    r"\(\frac{k_1}{k_2} = \frac{l_2}{l_1} \Rightarrow \frac{k_1}{k_2} = \frac{1}{n}\)"))

at(16)

q(27, "Gravitation",
  p(r"The ratio of the weights of a body on the Earth's surface to that on the surface of a planets is 9 : 4. The mass of the planet is \(\frac{1}{9}\)th of that of the Earth. If 'R' is the radius of the Earth, what is the radius of the planet ? (Take the planets to have the same mass density)"),
  opts(r"\(\frac{R}{9}\)", r"\(\frac{R}{2}\)", r"\(\frac{R}{3}\)", r"\(\frac{R}{4}\)"),
  ["B"],
  p(r"\(\frac{W_e}{W_p} = \frac{9}{4}\), \(M_p = \frac{1}{9}M_e\)",
    r"\(W_e = m\frac{GM_e}{R^2}\)",
    r"\(W_p = m\frac{GM_p}{R'^2}\)",
    r"\(\frac{W_e}{W_p} = \frac{mGM_e}{R^2} \times \frac{R'^2}{mGM_p}\)",
    r"\(\frac{W_e}{W_p} = \frac{9R'^2}{R^2}\)",
    r"\(\frac{9}{4} = \frac{9R'^2}{R^2} \Rightarrow R'^2 = \frac{R^2}{4}\)",
    r"\(R' = \frac{R}{2}\)"))

q(28, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p(r"Figure shows a DC voltage regulator circuit, with a Zener diode of breakdown voltage = 6V. If the unregulated input voltage varies between 10 V to 16 V, then what is maximum Zener current ?",
    img(28, 16, (465, 725, 780, 1030), "a voltage regulator circuit: input current I_S flows through a series resistor R_S = 2 kilohm, then splits into the Zener diode current I_Z (through a Zener diode to ground) and the load current I_L through the load resistor R_L = 4 kilohm in parallel with the diode")),
  opts("3.5 mA", "1.5 mA", "2.5 mA", "7.5 mA"),
  ["A"],
  p(img(28, 16, (465, 1115, 780, 1420), "the same circuit labelled: input voltage V across the whole circuit, V_1 across R_S = 2 kilohm carrying current I, which splits into I_1 through the Zener diode and I_2 through the 4 kilohm resistor with voltage V_2 across it"),
    r"<b>Case - I :</b> \(V = 16\) volt",
    r"\(V_2 = 6\) V then \(V_1 = 10\) V",
    r"\(I = \frac{10}{2\text{k}\Omega} = 5 \times 10^{-3}\) amp.",
    r"\(I_2 = \frac{6}{4 \times 1000} = 1.5 \times 10^{-3}\) Amp.",
    r"\(I_1 = (5 - 1.5) \times 10^{-3}\) Amp. \(= 3.5 \times 10^{-3}\) Amp.",
    r"<b>Case - II :</b> \(V = 10\) volt",
    r"\(V_2 = 6\) V &amp; \(V_1 = 4\) V",
    r"\(I = \frac{4}{2 \times 1000} = 2 \times 10^{-3}\) Amp.",
    r"\(I_2 = \frac{4}{4 \times 1000} = 10^{-3}\) Amp.",
    r"\(I_1 = (2 - 1) \times 10^{-3} = 10^{-3}\) Amp.",
    r"Maximum Zener current is in Case-I that is \(3.5 \times 10^{-3}\) Amp."))

at(17)

q(29, "System of Particles and Rotational Motion",
  p(r"Three particles of masses 50 g, 100 g and 150 g are placed at the vertices of an equilateral triangle of side 1 m (as shown in the figure). The (x, y) coordinates of the centre of mass will be :",
    img(29, 17, (440, 615, 800, 845), "an equilateral triangle of side 1 m on x-y axes: mass m1 = 50 g at the origin O, mass m2 = 100 g on the x-axis at x = 1.0 m, and mass m3 = 150 g at the apex above x = 0.5 m, with the angle 60 degrees at O")),
  opts(r"\(\left(\frac{\sqrt{3}}{8}\text{m}, \frac{7}{12}\text{m}\right)\)", r"\(\left(\frac{\sqrt{3}}{4}\text{m}, \frac{5}{12}\text{m}\right)\)",
       r"\(\left(\frac{7}{12}\text{m}, \frac{\sqrt{3}}{8}\text{m}\right)\)", r"\(\left(\frac{7}{12}\text{m}, \frac{\sqrt{3}}{4}\text{m}\right)\)"),
  ["D"],
  p(r"\(m_1 = 50\) g, \(m_2 = 100\) g, \(m_3 = 150\) g",
    r"\(x_1 = 0\), \(x_2 = 1\) m, \(x_3 = 0.5\) m",
    r"\(y_1 = 0\), \(y_2 = 0\), \(y_3 = \frac{\sqrt{3}}{2}\)",
    r"\(x_{COM} = \frac{m_1x_1 + m_2x_2 + m_3x_3}{m_1 + m_2 + m_3} = \frac{0 + (100)(1) + (150)(0.5)}{300}\)",
    r"\(x_{COM} = \frac{100 + 75}{300} = \frac{175}{300} = \frac{7}{12}\) m.",
    r"\(y_{COM} = \frac{m_1y_1 + m_2y_2 + m_3y_3}{m_1 + m_2 + m_3} = \frac{0 + (100)(0) + (150)\frac{\sqrt{3}}{2}}{300}\)",
    r"\(y_{COM} = \frac{75\sqrt{3}}{300} = \frac{3\sqrt{3}}{12} = \frac{\sqrt{3}}{4}\) m",
    r"\((x_{COM}, y_{COM}) = \left(\frac{7}{12}, \frac{\sqrt{3}}{4}\right)\)"))

at(18)

q(30, "Motion in a Plane",
  p(r"Two particles are projected from the same point with the same speed u such that they have the same range R, but different maximum heights, \(h_1\) and \(h_2\). Which of the following is correct ?"),
  opts(r"\(R^2 = h_1h_2\)", r"\(R^2 = 16\,h_1h_2\)", r"\(R^2 = 4\,h_1h_2\)", r"\(R_2 = 2h_1h_2\)"),
  ["B"],
  p(img(30, 18, (180, 250, 380, 330), "two projectile trajectories from the same point to the same landing point, one higher than the other"),
    r"Angle of projections must be \(\theta\), \((90 - \theta)\)",
    r"\(h_1 = \frac{u^2\sin^2\theta}{2g}\), \(h_2 = \frac{u^2\cos^2\theta}{2g}\)",
    r"\(R = \frac{2u^2\sin\theta\cos\theta}{g}\)",
    r"\(h_1h_2 = \frac{u^4\sin^2\theta\cos^2\theta}{4g^2}\)",
    r"\(R^2 = \frac{4u^4\sin^2\theta\cos^2\theta}{g^2}\)",
    r"\(R^2 = 16h_1h_2\)"))

paper.save()
