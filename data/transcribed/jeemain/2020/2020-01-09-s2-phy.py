"""9 Jan 2020 Shift 2, Physics (Q1-Q25), from Career Point's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2020-01-09-s2-phy")
q, img, at = paper.q, paper.img, paper.at

at(1)

q(1, "Units and Measurement",
  p("For the four sets of three measured physical quantities as given below. Which of the following options is correct ?",
    r"(i) \(A_1 = 24.36,\ B_1 = 0.0724,\ C_1 = 256.2\)",
    r"(ii) \(A_2 = 24.44,\ B_2 = 16.082,\ C_2 = 240.2\)",
    r"(iii) \(A_3 = 25.2,\ B_3 = 19.2812,\ C_3 = 236.183\)",
    r"(iv) \(A_4 = 25,\ B_4 = 236.191,\ C_4 = 19.5\)"),
  opts(r"\(A_4 + B_4 + C_4 \lt A_1 + B_1 + C_1 = A_2 + B_2 + C_2 = A_3 + B_3 + C_3\)",
       r"\(A_1 + B_1 + C_1 = A_2 + B_2 + C_2 = A_3 + B_3 + C_3 = A_4 + B_4 + C_4\)",
       r"\(A_1 + B_1 + C_1 \lt A_3 + B_3 + C_3 \lt A_2 + B_2 + C_2 \lt A_4 + B_4 + C_4\)",
       r"\(A_4 + B_4 + C_4 \lt A_1 + B_1 + C_1 \lt A_3 + B_3 + C_3 \lt A_2 + B_2 + C_2\)"),
  ["A"],
  p("No option is matching."),
  status="BONUS",
  note="The PDF gives the answer as [Bonus] (NTA answer key is option 1) and its solution says no option is matching. Option A, NTA's answer, is entered.")

q(2, "Moving Charges and Magnetism",
  p("An electron gun is placed inside a long solenoid of radius R on its axis. The solenoid has n turns/length and carries a current I. The electron gun shoots an electron along the radius of the solenoid with speed v. If the electron does not hit the surface of the solenoid, maximum possible value of v is (all symbols have their standard meaning)",
    img(2, 1, (175, 930, 360, 1060), "a long solenoid of radius R with its axis along y and the magnetic field lines drawn along the axis; a small electron gun sits on the axis; x, y, z axes are marked beside it")),
  opts(r"\(\frac{e\mu_0 nIR}{4m}\)", r"\(\frac{e\mu_0 nIR}{2m}\)", r"\(\frac{e\mu_0 nIR}{m}\)", r"\(\frac{2e\mu_0 nIR}{m}\)"),
  ["B"],
  p(r"\(\frac{R}{2} = \frac{mV}{qB}\)",
    r"\(\Rightarrow \frac{R}{2} = \frac{mV}{q\mu_0 nI}\)",
    r"\(\Rightarrow V = \frac{e\mu_0 nIR}{2m}\)"))

at(2)

q(3, "Laws of Motion",
  p(r"A spring mass system (mass m, spring constant k and natural length \(\ell\)) rests in equilibrium on a horizontal disc. The free end of the spring is fixed at the centre of the disc. If the disc together with spring mass system, rotated about it's axis with an angular velocity \(\omega\), \((k \gt m\omega^2)\) the relative change in the length of the spring is best given by the option -"),
  opts(r"\(\frac{m\omega^2}{3k}\)", r"\(\frac{2m\omega^2}{k}\)", r"\(\frac{m\omega^2}{k}\)", r"\(\sqrt{\frac{2}{3}}\left(\frac{m\omega^2}{k}\right)\)"),
  ["C"],
  p(r"\(m\omega^2(\ell + x) = kx\)",
    r"\(\Rightarrow 1 + \frac{\ell}{x} = \frac{k}{m\omega^2}\)",
    r"\(\Rightarrow \frac{\ell}{x} = \frac{k}{m\omega^2} - 1\)",
    r"As \(\frac{k}{m\omega^2} \gg 1\)",
    r"\(\therefore \frac{\ell}{x} = \frac{k}{m\omega^2}\)",
    r"\(\Rightarrow \left[\frac{x}{\ell} = \frac{m\omega^2}{k}\right]\)"))

q(4, "Motion in a Plane",
  p(r"A particle starts from the origin at t = 0 with an initial velocity of 3.0 \(\hat{i}\) m/s and moves in the x-y plane with a constant acceleration \((6.0\hat{i} + 4.0\hat{j})\ \text{m/s}^2\). The x-coordinate of the particle at the instant when its y-coordinate is 32 m is D metres. The value of D is -"),
  opts("50", "60", "40", "32"),
  ["B"],
  p(r"\(\vec{u} = 3\hat{i}\)",
    r"\(\vec{a} = 6\hat{i} + 4\hat{j}\)",
    r"\(\vec{S} = \vec{u}t + \frac{1}{2}\vec{a}t^2\)",
    r"\(x = 3t + \frac{1}{2} \times 6t^2 = 3t + 3t^2\) .... (1)",
    r"\(y = \frac{1}{2} \times 4 \times t^2 = 2t^2 = 32\) (Given)",
    r"\(\therefore t = 4\) sec .... (2)",
    "From (1) & (2) :",
    r"\(x = 3 \times 4 + 3 \times 4^2 = 12 + 48 = 60\) m"))

at(3)

q(5, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p(r"The current I in the network is :",
    img(5, 3, (255, 138, 550, 395), "a circuit: a 9 V battery in series with a 5 ohm resistor feeds a bridge network; the bridge has 5 ohm and 10 ohm resistors in the upper-left and upper-right arms, a 5 ohm resistor in the middle, 10 ohm and 20 ohm in the lower arms, with a diode D in each of the upper-left and lower-right arms")),
  opts(r"0.3 A", r"0 A", r"0.6 A", r"0.2 A"),
  ["A"],
  p("Both the diodes are reverse-biased and hence they can be considered as open circuit.",
    img(5, 3, (180, 498, 520, 710), "the equivalent circuit with the diodes removed: the 9 V battery and 5 ohm resistor in series with 10 ohm, 5 ohm and 10 ohm resistors connected one after another"),
    r"\(i = \frac{9}{30} = 0.3\) A"))

q(6, "Kinetic Theory",
  p("Two gases-argon (atomic radius 0.07 nm, atomic weight 40) and xenon (atomic radius 0.1 nm, atomic weight 140) have the same number density and are at the same temperature. The ratio of their respective mean free times is closest to -"),
  opts("2.3", "4.67", "1.83", "3.67"),
  ["A", "B", "C", "D"],
  p(r"Mean free time \(= \frac{1}{\sqrt{2}\, n\pi V_{avg} d^2}\)",
    r"Where, \(V_{arg} = \sqrt{\frac{8RT}{\pi M}}\)",
    r"\(T \propto \frac{1}{V_{avg} d^2}\)",
    r"\(\propto \sqrt{\frac{M}{d^2}}\)",
    r"\(\frac{\tau_{Ar}}{\tau_{Xe}} = \sqrt{\frac{M_{Ar}}{M_{Xe}}} \cdot \frac{d_{Xe}^2}{d_{Ar}^2}\)",
    r"\(= \sqrt{\frac{40}{140}} \times \left(\frac{0.10}{0.07}\right)^2\)",
    r"\(= 0.534 \times 2.04 = 1.089\)",
    r"\(= 1.089\)",
    "Closest to 1.83"),
  status="BONUS",
  key="Bonus on review (Career Point: option (3); NTA's key as quoted by Career Point: option (4))",
  note="With τ = 1/(√2 nπd²v̅) and v̅ ∝ 1/√M, τ ∝ √M/d², so τ_Ar/τ_Xe = √(40/140) × (0.10/0.07)² ≈ 1.09 (and τ_Xe/τ_Ar ≈ 0.92), as Career Point's own working finds; neither is close to any option (2.3, 4.67, 1.83, 3.67), so all options are accepted.")

at(4)

q(7, "Dual Nature of Radiation and Matter",
  p(r"An electron of mass m and magnitude of charge \(|e|\) initially at rest gets accelerated by a constant electric field E. The rate of change of de-Broglie wavelength of this electron at time t ignoring relativistic effects is -"),
  opts(r"\(\frac{-h}{|e|Et^2}\)", r"\(-\frac{h}{|e|E\sqrt{t}}\)", r"\(\frac{|e|Et}{h}\)", r"\(-\frac{h}{|e|Et}\)"),
  ["A"],
  p(r"\(F = |e|E\)",
    r"\(a = \frac{F}{m} = \frac{|e|E}{m}\)",
    r"\(V = at = \frac{|e|E}{m}t\)",
    r"\(\lambda = \frac{h}{mV} = \frac{h}{|e|Et}\)",
    r"\(\frac{d\lambda}{dt} = \frac{-h}{|e|Et^2}\)"))

q(8, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p("Two identical capacitors A and B, charged to the same potential 5V are connected in two different circuits as shown below at time t = 0. If the charge on capacitors A and B at time t = CR is \\(Q_A\\) and \\(Q_B\\) respectively, then (Here e is the base of natural logarithm)",
    img(8, 4, (180, 634, 670, 810), "two circuits, each a charged capacitor (A on the left, B on the right, positive plate on the left) in series with a resistor R and a diode; the diode in circuit A points downward and the diode in circuit B points upward")),
  opts(r"\(Q_A = VC,\ Q_B = \frac{VC}{e}\)", r"\(Q_A = \frac{CV}{2},\ Q_B = \frac{VC}{e}\)",
       r"\(Q_A = VC,\ Q_B = CV\)", r"\(Q_A = \frac{VC}{e},\ Q_B = \frac{CV}{2}\)"),
  ["A"],
  p(img(8, 4, (180, 982, 770, 1375), "circuit A and circuit B each drawn with its equivalent: circuit A with its diode replaced by a gap (open circuit), Q = CV; circuit B with its diode replaced by a plain wire through R, Q = CV/e")))

at(5)

q(9, "Waves",
  p(r"A wire of length L and mass per unit length \(6.0 \times 10^{-3}\ \text{kg m}^{-1}\) is put under tension of 540 N. Two consecutive frequencies that it resonates at are : 420 Hz and 490 Hz. Then L in meters is -"),
  opts("2.1 m", "1.1 m", "8.1 m", "5.1 m"),
  ["A"],
  p(r"\(V = \sqrt{\frac{T}{\mu}} = \sqrt{\frac{540}{6 \times 10^{-3}}} = 300\) m/s",
    r"\(\frac{V}{2L} = 490 - 420\)",
    r"\(\Rightarrow L = \frac{V}{2 \times 70} = \frac{300}{2 \times 70} = 2.1\) m"))

q(10, "Atoms",
  p("The energy required to ionize a hydrogen like ion in its ground state is 9 Rydbergs. What is the wavelength of the radiation emitted when the electron in this ion jumps from the second excited state to the ground state ?"),
  opts("11.4 nm", "24.2 nm", "8.6 nm", "35.8 nm"),
  ["A"],
  p(r"\(E_n = 13.6\frac{z^2}{n^2}\) eV",
    r"For ground state : n = 1",
    r"\(E_1 = -13.6\,z^2 = -13.6 \times 9\)",
    r"\(Z = 3\)",
    "Energy of photon emitted",
    r"\(= 13.6z^2\left(\frac{1}{1^2} - \frac{1}{3^2}\right)\)",
    r"\(= 13.6 \times 3^2 \times \frac{8}{9}\)",
    r"\(= 108.8\) eV",
    r"\(\therefore \lambda = \frac{1240}{108.8}\) nm \(= 11.39\) nm \(\approx 11.4\) nm"))

q(11, "Alternating Current",
  p(r"In LC circuit the inductance L = 40 mH and capacitance C = 100 \(\mu\)F. If a voltage V(t) = 10 sin (314 t) is applied to the circuit, the current in the circuit is given as -"),
  opts(r"10 cos 314 t", r"0.52 sin 314 t", r"5.2 cos 314 t", r"0.52 cos 314 t"),
  ["D"],
  p(r"L = 40 mH",
    r"C = 100 \(\mu\)F",
    r"w = 314",
    r"\(X_c = \frac{1}{\omega c} = \frac{1}{314 \times 100 \times 10^{-6}}\)",
    r"\(= \frac{10000}{314} = 31.85\ \Omega\)",
    r"\(X_L = \omega L = 314 \times 40 \times 10^{-3} = 12.56\ \Omega\)",
    r"\(I_0 = \frac{V_0}{X_c - X_L} = \frac{10}{19.29} = 0.52\)",
    r"\(\therefore I = 0.52\sin(314t + \pi/2)\)",
    r"\(= 0.52\cos(314t)\)"))

at(6)

q(12, "Electromagnetic Waves",
  p(r"A plane electromagnetic wave is propagating along the direction \(\frac{\hat{i} + \hat{j}}{\sqrt{2}}\), with its polarization along the direction \(\hat{k}\). The correct form of the magnetic field of the wave would be (here \(B_0\) is an appropriate constant)"),
  opts(r"\(B_0\hat{k}\cos\left(\omega t - k\frac{\hat{i} + \hat{j}}{\sqrt{2}}\right)\)",
       r"\(B_0\frac{\hat{i} - \hat{j}}{\sqrt{2}}\cos\left(\omega t + k\frac{\hat{i} + \hat{j}}{\sqrt{2}}\right)\)",
       r"\(B_0\frac{\hat{i} + \hat{j}}{\sqrt{2}}\cos\left(\omega t - k\frac{\hat{i} + \hat{j}}{\sqrt{2}}\right)\)",
       r"\(B_0\frac{\hat{i} - \hat{j}}{\sqrt{2}}\cos\left(\omega t - k\frac{\hat{i} + \hat{j}}{\sqrt{2}}\right)\)"),
  ["D"],
  p(r"Wave propagates in the direction of \(\vec{E} \times \vec{B}\).",
    r"Given : \(\vec{E}\) is along \(\hat{k}\) and wave propagates along \(\left(\frac{\hat{i} + \hat{j}}{\sqrt{2}}\right)\)",
    r"Check : \(\hat{B} = \frac{\hat{i} - \hat{j}}{\sqrt{2}}\)",
    r"\(\hat{E} \times \hat{B} = \hat{k} \times \left(\frac{\hat{i} - \hat{j}}{\sqrt{2}}\right) = \frac{\hat{i} + \hat{j}}{\sqrt{2}}\)"))

q(13, "System of Particles and Rotational Motion",
  p(r"A uniformly thick wheel with moment of inertia I and radius R is free to rotate about its centre of mass (see fig.). A massless string is wrapped over its rim and two blocks of masses \(m_1\) and \(m_2\) \((m_1 \gt m_2)\) are attached to the ends of the string. The system is released from rest. The angular speed of the wheel when \(m_1\) descents by a distance h is -",
    img(13, 6, (550, 725, 680, 960), "a wheel hanging from a fixed support with a string over its rim; block m1 hangs lower on the left side and block m2 hangs higher on the right side")),
  opts(r"\(\left[\frac{2(m_1 - m_2)gh}{(m_1 + m_2)R^2 + I}\right]^{\frac{1}{2}}\)",
       r"\(\left[\frac{2(m_1 + m_2)gh}{(m_1 + m_2)R^2 + I}\right]^{\frac{1}{2}}\)",
       r"\(\left[\frac{m_1 + m_2}{(m_1 + m_2)R^2 + I}\right]^{\frac{1}{2}} gh\)",
       r"\(\left[\frac{(m_1 - m_2)}{(m_1 + m_2)R^2 + I}\right]^{\frac{1}{2}} gh\)"),
  ["A"],
  p(img(13, 6, (255, 1170, 420, 1405), "the wheel rotating with angular speed omega, block m1 moving down with speed v and block m2 moving up with speed v"),
    "By conservation of energy :",
    "Loss in energy = Gain in energy",
    r"\(m_1gh = m_2gh + \frac{1}{2}m_1V^2 + \frac{1}{2}m_2V^2 + \frac{1}{2}I\omega^2\)",
    r"\((m_1 - m_2)gh = \frac{1}{2}(m_1 + m_2)V^2 + \frac{1}{2}I\omega^2\)",
    r"\(= \frac{1}{2}(m_1 + m_2)R^2\omega^2 + \frac{1}{2}I\omega^2\)",
    r"\(= \frac{1}{2}\left[I + (m_1 + m_2)R^2\right]\omega^2\)",
    r"\(\omega^2 = \frac{2(m_1 - m_2)gh}{I + (m_1 + m_2)R^2}\)",
    r"\(\Rightarrow \omega = \left[\frac{2(m_1 - m_2)gh}{I + (m_1 + m_2)R^2}\right]^{1/2}\)"))

at(7)

q(14, "Moving Charges and Magnetism",
  p("A small circular loop of conducting wire has radius a and carries current I. It is placed in a uniform magnetic field B perpendicular to its plane such that when rotated slightly about its diameter and released, it starts performing simple harmonic motion of time period T. If the mass of the loop is m then -"),
  opts(r"\(T = \sqrt{\frac{2\pi m}{IB}}\)", r"\(T = \sqrt{\frac{2m}{IB}}\)", r"\(T = \sqrt{\frac{\pi m}{2IB}}\)", r"\(T = \sqrt{\frac{\pi m}{IB}}\)"),
  ["A"],
  p(r"\(\mu = I \cdot \pi a^2\)",
    r"\(\tau = \mu B\sin\theta\)",
    r"\(= I \cdot \pi a^2 B\sin\theta\)",
    r"\(\approx (I\pi a^2 B)\theta\)",
    r"Moment of inertia, \(I' = \frac{ma^2}{2}\)",
    r"\(\therefore T = 2\pi\sqrt{\frac{ma^2}{2I\pi a^2 B}}\)",
    r"\(T = \sqrt{\frac{2m\pi}{IB}}\)"))

q(15, "System of Particles and Rotational Motion",
  p(r"A particle of mass m is projected with a speed u from the ground at an angle \(\theta = \frac{\pi}{3}\) w.r.t. horizontal (x-axis). When it has reached its maximum height, it collides completely inelastically with another particle of the same mass and velocity \(u\hat{i}\). The horizontal distance covered by the combined mass before reaching the ground is -"),
  opts(r"\(\frac{3\sqrt{3}}{8}\frac{u^2}{g}\)", r"\(2\sqrt{2}\frac{u^2}{g}\)", r"\(\frac{5}{8}\frac{u^2}{g}\)", r"\(\frac{3\sqrt{2}}{4}\frac{u^2}{g}\)"),
  ["A"],
  p(r"\(mu + mu\cos\theta = 2mV\)",
    r"\(V = \frac{u + u\cos\theta}{2}\)",
    r"\(= \frac{u + u \times \frac{1}{2}}{2}\)",
    r"\(= \frac{3u}{4}\)",
    r"\(H_{max} = \frac{u^2\sin^2 60^\circ}{2g} = \frac{u^2 \times \frac{3}{4}}{2g} = \frac{3u^2}{8g}\)",
    r"Time taken \(= \sqrt{\frac{2H_{max}}{g}} = \sqrt{\frac{2}{g} \times \frac{3u^2}{8g}} = \frac{\sqrt{3}}{2}\frac{u}{g}\)",
    r"Horizontal distance traveled \(= \frac{3u}{4} \cdot \frac{\sqrt{3}}{2}\frac{u}{g} = \frac{3\sqrt{3}}{8}\frac{u^2}{g}\)"))

at(8)

q(16, "Mechanical Properties of Fluids",
  p(r"A small spherical droplet of density d is floating exactly half immersed in a liquid of density \(\rho\) and surface tension T. The radius of the droplet is (take note that the surface tension applies an upward force on the droplet)"),
  opts(r"\(r = \sqrt{\frac{T}{(d - \rho)g}}\)", r"\(r = \sqrt{\frac{3T}{(2d - \rho)g}}\)", r"\(r = \sqrt{\frac{T}{(d + \rho)g}}\)", r"\(r = \sqrt{\frac{2T}{3(d + \rho)g}}\)"),
  ["B"],
  p(img(16, 8, (180, 735, 505, 900), "a spherical droplet of density d floating half immersed in a liquid of density rho"),
    r"\(T \cdot 2\pi R + \frac{2}{3}\pi R^3\rho g = \frac{4}{3}\pi R^3 dg\)",
    r"\(\Rightarrow T + \frac{R^2\rho g}{3} = \frac{2R^2 dg}{3}\)",
    r"\(\Rightarrow T = \frac{R^2 g}{3}(2d - \rho)\)",
    r"\(\Rightarrow R = \sqrt{\frac{3T}{g(2d - \rho)}}\)"))

q(17, "Ray Optics and Optical Instruments",
  p(r"There is a small source of light at some depth below the surface of water (refractive index = \(\frac{4}{3}\)) in a tank of large cross sectional surface area. Neglecting any reflection from the bottom and absorption by water, percentage of light that emerges out of surface is (nearly) : [Use the fact that surface area of a spherical cap of height h and radius of curvature r is \(2\pi rh\)]"),
  opts("21 %", "34 %", "50 %", "17 %"),
  ["D"],
  p(img(17, 9, (180, 128, 430, 270), "a point source below the surface of water; two rays from it making the critical angle C with the vertical meet the surface, bounding a cone of light, with C marked on each"),
    r"\(\sin C = \frac{3}{4}\)",
    r"\(\cos C = \sqrt{1 - \frac{9}{16}} = \frac{\sqrt{7}}{4}\)",
    r"Surface area in solid angle \(d\Omega = 2\pi R^2(1 - \cos C) = 2\pi R^2\left(1 - \frac{\sqrt{7}}{4}\right)\)",
    r"Percentage of light \(= \frac{2\pi R^2}{4\pi R^2}\left(1 - \frac{\sqrt{7}}{4}\right) \times 100\ \%\)",
    r"\(= \frac{4 - \sqrt{7}}{8} \times 100\ \%\)",
    r"\(= 17\ \%\)"))

at(9)

q(18, "Gravitation",
  p(r"Planet A has mass M and radius R. Planet B has half the mass and half the radius of planet A. if the escape velocities from the Planets A and B are \(v_A\) and \(v_B\), respectively, then \(\frac{v_A}{v_B} = \frac{n}{4}\). The value of n is -"),
  opts("2", "3", "1", "4"),
  ["D"],
  p(r"\(V_0 = \sqrt{\frac{2GM}{R}}\)",
    r"\(V_A = \sqrt{\frac{2GM}{R}}\)",
    r"\(V_B = \sqrt{\frac{2G\frac{M}{2}}{\frac{R}{2}}} = \sqrt{\frac{2GM}{R}}\)",
    r"\(\frac{V_A}{V_B} = 1\)",
    r"\(\Rightarrow \frac{n}{4} = 1\)",
    r"\(\Rightarrow n = 4\)"))

q(19, "System of Particles and Rotational Motion",
  p(r"A rod of length L has non-uniform linear mass density given by \(\rho(x) = a + b\left(\frac{x}{L}\right)^2\), where a and b are constants and \(0 \le x \le L\). The value of x for the centre of mass of the rod is at -"),
  opts(r"\(\frac{4}{3}\left(\frac{a + b}{2a + 3b}\right)L\)", r"\(\frac{3}{2}\left(\frac{2a + b}{3a + b}\right)L\)",
       r"\(\frac{3}{2}\left(\frac{a + b}{2a + b}\right)L\)", r"\(\frac{3}{4}\left(\frac{2a + b}{3a + b}\right)L\)"),
  ["D"],
  p(r"\(\rho = a + b\left(\frac{x}{L}\right)^2\)",
    r"\(dm = \rho dx = \left(a + b\frac{x^2}{L^2}\right)dx\)",
    r"\(M = \int dm = \int_0^L\left(a + \frac{bx^2}{L^2}\right)dx\)",
    r"\(X_{com} = \frac{\int x\,dm}{\int dm} = \frac{3\ell}{4}\left(\frac{2a + b}{3a + b}\right)\)"))

at(10)

q(20, "Mechanical Properties of Solids",
  p("Two steel wires having same length are suspended from a ceiling under the same load. If the ratio of their energy stored per unit volume is 1 : 4, the ratio of their diameters is -"),
  opts(r"2 : 1", r"\(\sqrt{2} : 1\)", r"\(1 : \sqrt{2}\)", r"1 : 2"),
  ["B"],
  p(r"\(u = \frac{1}{2} \times \text{stress} \times \text{strain}\)",
    r"\(= \frac{(\text{stress})^2}{2y}\)",
    r"\(= \frac{(F/A)^2}{2y} \propto \frac{1}{A^2}\)",
    r"\(\frac{u_1}{u_2} = \frac{A_2^2}{A_1^2} = \frac{1}{4}\)",
    r"\(\Rightarrow A_1 = 2A_2\)",
    r"\(\Rightarrow d_1^2 = 2d_2^2\)",
    r"\(\Rightarrow \left[\frac{d_1}{d_2} = \sqrt{2} : 1\right]\)"))

q(21, "Wave Optics",
  p("In a Young's double slit experiment 15 fringes are observed on a small portion of the screen when light of wavelength 500 nm is used. Ten fringes are observed on the same section of the screen when another light source of wavelength \\(\\lambda\\) is used. Then the value of \\(\\lambda\\) is (in nm)."),
  [],
  {"value": 750, "tolerance": 0},
  p(r"\(15 \times 500\frac{D}{d} = 10 \times \lambda\frac{D}{d}\)",
    r"\(\lambda = \frac{15 \times 500}{10} = 750\) nm"))

q(22, "Thermodynamics",
  p(r"Starting at temperature 300 K, one mole of an ideal diatomic gas \((\gamma = 1.4)\) is first compressed adiabatically from volume \(V_1\) to \(V_2 = \frac{V_1}{16}\). It is then allowed to expand isobarically to volume \(2V_2\). If all the processes are the quasi-static then the final temperature of the gas (in \(^\circ\)K) is (to the nearest integer) ............. ."),
  [],
  {"value": 1819, "tolerance": 1},
  p(r"\(T_1V_1^{\gamma-1} = T_2V_2^{\gamma-1}\)",
    r"\(T_2 = 300\left(\frac{V_1}{V_2}\right)^{\gamma-1}\)",
    r"\(= 300\,(16)^{0.4}\)",
    r"\(T_{final} = \frac{P_2 \times 2V_2}{nR} = 2\left(\frac{P_2V_2}{nR}\right)\)",
    r"\(= 2T_2\)",
    r"\(= 600 \times (16)^{0.4}\)",
    r"\(= 1819\) K"),
  key="Verified on review (Career Point: 1819; NTA's answer as quoted by Career Point: 1818)",
  note="T2 = 300 × 16^0.4 = 909.4 K after the adiabatic compression, and doubling the volume at constant pressure doubles T, so T = 1818.9 K, which is 1819 to the nearest integer as in Career Point's working; the tolerance of 1 also accepts NTA's 1818.")

at(11)

q(23, "Current Electricity",
  p(r"In a meter bridge experiment S is a standard resistance. R is a reistance wire. It is found that balancing length is \(\ell = 25\) cm. If R is replaced by a wire of half length and half diameter that of R of same material, then the balancing distance \(\ell'\) (in cm) will now be .................. .",
    img(23, 11, (425, 465, 800, 640), "a meter bridge: the resistance wire R in the left gap and the standard resistance S in the right gap, a galvanometer G connected to the jockey, the balancing length marked on the wire, and a battery V below")),
  [],
  {"value": 40, "tolerance": 0},
  p(r"\(\frac{X}{R} = \frac{75}{25} = 3\)",
    r"\(R = \frac{\rho L}{A} = \frac{4\rho L}{\pi d^2}\)",
    r"\(R' = \frac{4\rho\left(\frac{\ell}{2}\right)}{\pi\left(\frac{d}{2}\right)^2} = 2R\)",
    r"Then, \(\frac{X}{R'} = \frac{100 - \ell}{\ell}\)",
    r"\(\Rightarrow \frac{100 - \ell}{\ell} = \frac{X}{2R} = \frac{3}{2}\)",
    r"\(\Rightarrow [\ell = 40\ \text{cm}]\)"))

q(24, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p(r"The circuit shown below is working as a 8V dc regulated voltage source. When 12 V is used as input, the power dissipated (in mW) in each diode is : (considering both zener diodes are identical) ................. .",
    img(24, 11, (480, 1105, 745, 1310), "a circuit with input Vin = 12 V: a 200 ohm resistor in series, then a 200 ohm resistor going down to the output V0 = 8 V, with two identical zener diodes in series from the output node to the return line")),
  [],
  {"value": 40, "tolerance": 0},
  p(r"\(I = \frac{12 - 8}{200 + 200} = 10^{-2}\) A",
    r"\(P = 4 \times 10^{-2} = 40\) mW"),
  key="Verified on review (Career Point: 40; NTA's answer as quoted by Career Point: 12)",
  note="In the printed circuit the two 200 Ω resistors are in series between the 12 V input and the 8 V output with no load, so I = (12 − 8)/400 = 10 mA flows through the two identical zeners, each holding 4 V; each dissipates 4 × 0.01 = 40 mW, as in Career Point's working. NTA's quoted 12 does not fit this circuit.")

at(12)

q(25, "Electric Charges and Fields",
  p(r"An electric field \(\vec{E} = 4x\hat{i} - (y^2 + 1)\hat{j}\) N/C passes through the box shown in figure. The flux of the electric field through surfaces ABCD and BCGF are marked as \(\phi_I\) and \(\phi_{II}\) respectively. The difference between \((\phi_I - \phi_{II})\) is (in \(\text{Nm}^2/\text{C}\)) .................. .",
    img(25, 12, (355, 220, 860, 490), "a rectangular box in x, y, z axes with corners A(0,0,2), B(3,0,2), C(3,2,2), D(0,2,2), E(0,0,0), F(3,0,0), G(3,2,0), H(0,2,0)")),
  [],
  {"value": -48, "tolerance": 0},
  p(r"\(\vec{E} = 4x\hat{i} - (y^2 + 1)\hat{j}\)",
    r"\(\phi_1 = \int\vec{E}\cdot d\vec{A} = 0\)",
    r"\(\phi_2 = \int\vec{E}\cdot d\vec{A} = \vec{E}\cdot\vec{A} = 16x = 16 \times 3 = 48\)",
    r"\(\phi_I - \phi_{II} = 0 - 48 = -48\ \frac{\text{N-m}^2}{\text{c}^2}\)"),
  key="Verified on review (Career Point: -48; NTA's answer as quoted by Career Point: 48)",
  note="ABCD is the face z = 2, where E has no z-component, so φ_I = 0; BCGF is the face x = 3 (area 4 m², outward normal +x), so φ_II = 4 × 3 × 4 = 48; φ_I − φ_II = −48, as in Career Point's working, not NTA's quoted 48.")

paper.save()
