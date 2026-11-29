"""26 Jun 2022 Shift 1, Physics (Q1-Q30 as printed), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2022-06-26-s1-phy")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(1, "Units and Measurement",
  p(r"An expression for a dimensionless quantity P is given by \(P = \frac{\alpha}{\beta}\log_e\left(\frac{kt}{\beta x}\right)\); where \(\alpha\) and \(\beta\) are constants, \(x\) is distance; k is Boltzmann constant and t is the temperature. Then the dimensions of \(\alpha\) will be :"),
  opts(r"\([M^0 L^{-1} T^0]\)", r"\([M L^0 T^{-2}]\)", r"\([M L T^{-2}]\)", r"\([M L^2 T^{-2}]\)"),
  ["C"],
  p(r"\(\left[\frac{kt}{\beta x}\right] = [M^0L^0T^0]\) ; \(\left[\frac{ML^2T^{-2}}{\beta \times L}\right] = [M^0L^0T^0]\)",
    r"\([\beta] = [MLT^{-2}]\)",
    r"But as P is dimensionless",
    r"\(\therefore\ [\alpha] = [\beta] = [M.L.T^{-2}]\)"))

q(2, "Laws of Motion",
  p("A person is standing in an elevator. In which situation, he experiences weight loss ?"),
  opts("When the elevator moves upward with constant acceleration",
       "When the elevator moves downward with constant acceleration",
       "When the elevator moves upward with uniform velocity",
       "When the elevator moves downward with uniform velocity"),
  ["B"],
  p(r"\(W_{app} = m.g_{eff}\)"))

q(3, "Motion in a Straight Line",
  p("An object is thrown vertically upwards. At its maximum height, which of the following quantity becomes zero ?"),
  opts("Momentum", "Potential Energy", "Acceleration", "Force"),
  ["A"],
  None)

at(3)

q(4, "Laws of Motion",
  p(r"A ball is released from rest from point P of a smooth semi-spherical vessel as shown in figure. The ratio of the centripetal force and normal reaction on the ball at point Q is A while angular position of point Q is \(\alpha\) with respect to point P. Which of the following graphs represent the correct relation between A and \(\alpha\) when ball goes from Q to R ?",
    img(4, 3, (170, 285, 420, 440), "a semicircular bowl with centre O on its horizontal rim; the ball is released at P on the left end of the rim; Q is a point on the bowl at angle alpha below OP, and R is a further point lower down on the bowl, joined to O by a dashed line")),
  opts(img(4, 3, (200, 455, 375, 620), "graph of A against alpha: a curve starting high on the A axis and decreasing steadily towards the alpha axis"),
       img(4, 3, (200, 655, 375, 815), "graph of A against alpha: a curve rising from the origin and flattening out"),
       img(4, 3, (200, 815, 375, 975), "graph of A against alpha: a horizontal straight line, A constant"),
       img(4, 3, (200, 980, 375, 1130), "graph of A against alpha: a curve starting at a maximum on the A axis and falling more and more steeply to zero")),
  ["C"],
  p(r"\(V = \sqrt{2gh} = \sqrt{2gR\sin\theta}\) , \(F_C = \frac{mv^2}{R} = 2mg\sin\theta\)",
    r"\(N = mg\sin\theta + \frac{mv^2}{R} = 3mg\sin\theta\), \(\frac{F_C}{N} = \frac{2}{3} = \) const."))

at(4)

q(5, "System of Particles and Rotational Motion",
  p(r"A thin circular ring of mass M and radius R is rotating with a constant angular velocity \(2\ \mathrm{rad\,s^{-1}}\) in a horizontal plane about an axis vertical to its plane and passing through the center of the ring. If two objects each of mass m be attached gently to the opposite ends of a diameter of ring, the ring will then rotate with an angular velocity (in \(\mathrm{rad\,s^{-1}}\))."),
  opts(r"\(\frac{M}{(M+m)}\)", r"\(\frac{(M+2m)}{2M}\)", r"\(\frac{2M}{(M+2m)}\)", r"\(\frac{2(M+2m)}{M}\)"),
  ["C"],
  p("Conservation of angular momentum gives",
    r"\(\Rightarrow\ MR^2\omega_1 = (M+2m)R^2\omega_2\)",
    r"\(\therefore\ \omega_2 = \left(\frac{M}{M+2m}\right)\omega_1\)"))

q(6, "Gravitation",
  p(r"The variation of acceleration due to gravity (g) with distance (r) from the center of the earth is correctly represented by :",
    "(Given R = radius of earth)"),
  opts(img(6, 4, (195, 810, 360, 935), "graph of g against r: a straight line rising from the origin to a peak at r = R, then falling as a curve for r greater than R"),
       img(6, 4, (195, 945, 360, 1070), "graph of g against r: a horizontal line from r = 0 to r = R, then falling as a curve for r greater than R"),
       img(6, 4, (195, 1075, 360, 1200), "graph of g against r: a single curve falling steadily from very high values near r = 0, with no peak"),
       img(6, 4, (195, 1205, 360, 1330), "graph of g against r: a curve rising from the origin to a peak at r = R, then falling as a curve for r greater than R")),
  ["A"],
  p(r"\(g = \left(\frac{GM}{R^3}\right) r\) for \(r \lt R\)",
    r"\(g = \frac{GM}{r^2}\) for \(r > R\)"))

at(5)

q(7, "Thermodynamics",
  p(r"The efficiency of a Carnot's engine, working between steam point and ice point, will be :"),
  opts("26.81%", "37.81%", "47.81%", "57.81%"),
  ["A"],
  p(r"\(\eta = 1 - \frac{T_{less}}{T_{more}} = 1 - \frac{273}{373} = 26.8\ \%\)"))

q(8, "Oscillations",
  p(r"Time period of a simple pendulum in a stationary lift is 'T'. If the lift accelerates with \(\frac{g}{6}\) vertically upwards then the time period will be :",
    "(Where g = acceleration due to gravity)"),
  opts(r"\(\sqrt{\frac{6}{5}}\,T\)", r"\(\sqrt{\frac{5}{6}}\,T\)", r"\(\sqrt{\frac{6}{7}}\,T\)", r"\(\sqrt{\frac{7}{6}}\,T\)"),
  ["C"],
  p(r"\(T = 2\pi\sqrt{\frac{L}{g}}\)",
    r"\(T^1 = 2\pi\sqrt{\frac{L}{g + \frac{g}{6}}} = 2\pi\sqrt{\frac{6L}{7g}}\)",
    r"\(\frac{T^1}{T} = \sqrt{\frac{6}{7}}\)"))

at(6)

q(9, "Kinetic Theory",
  p(r"A thermally insulated vessel contains an ideal gas of molecular mass M and ratio of specific heats 1.4. Vessel is moving with speed \(v\) and is suddenly brought to rest. Assuming no heat is lost to the surrounding and vessel temperature of the gas increases by :",
    "(R = universal gas constant)"),
  opts(r"\(\frac{Mv^2}{7R}\)", r"\(\frac{Mv^2}{5R}\)", r"\(2\,\frac{Mv^2}{7R}\)", r"\(7\,\frac{Mv^2}{5R}\)"),
  ["B"],
  p(r"\(\frac{1}{2}MV^2 = n\left(\frac{f}{2}R\right)\Delta T\) ; \(\frac{1}{2}(nM_0)V^2 = n\frac{5}{2}R\Delta T\) ; \(\Delta T = \frac{M_0V^2}{5R}\)"))

q(10, "Electrostatic Potential and Capacitance",
  p(r"Two capacitors having capacitance \(C_1\) and \(C_2\) respectively are connected as shown in figure. Initially, capacitor \(C_1\) is charged to a potential difference V volt by a battery. The battery is then removed and the charged capacitor \(C_1\) is now connected to uncharged capacitor \(C_2\) by closing the switch S. The amount of charge on the capacitor \(C_2\), after equilibrium, is :",
    img(10, 6, (190, 780, 470, 920), "a rectangular loop containing capacitor C1 on the left side, a switch S in the top wire and capacitor C2 on the right side")),
  opts(r"\(\frac{C_1C_2}{(C_1+C_2)}V\)", r"\(\frac{(C_1+C_2)}{C_1C_2}V\)", r"\((C_1+C_2)V\)", r"\((C_1-C_2)V\)"),
  ["A"],
  p(r"common potential \(V' = \frac{V_1C_1}{C_1+C_2}\)",
    r"So, charge on capacitor \(C_2\)",
    r"\(Q_2 = C_2V' = C_2\left(\frac{V_1C_1}{C_1+C_2}\right)\)"))

at(7)

q(11, "Electric Charges and Fields",
  p("Given below two statements : One is labelled as Assertion (A) and other is labelled as Reason (R).",
    "<b>Assertion (A) :</b> Non-polar materials do not have any permanent dipole moment.",
    r"<b>Reason (R) :</b> When a non-polar material is placed in an electric field, the centre of the positive charge distribution of it's individual atom or molecule coincides with the centre of the negative charge distribution.",
    "In the light of above statements, choose the most appropriate answer from the options given below."),
  opts("Both (A) and (R) are correct and (R) is the correct explanation of (A).",
       "Both (A) and (R) are correct and (R) is not the correct explanation of (A).",
       "(A) is correct but (R) is not correct.",
       "(A) is not correct but (R) is correct."),
  ["C"],
  None)

q(12, "Electromagnetic Induction",
  p(r"The magnetic flux through a coil perpendicular to its plane is varying according to the relation \(\phi = (5t^3 + 4t^2 + 2t - 5)\) Weber. If the resistance of the coil is 5 ohm, then the induced current through the coil at t = 2 s will be,"),
  opts("15.6 A", "16.6 A", "17.6 A", "18.6 A"),
  ["A"],
  p(r"\(|\varepsilon| = \frac{d\phi}{dt} = \frac{d}{dt}[5t^3 + 4t^2 + 2t - 5] = 15t^2 + 8t + 2\)",
    r"at t = 2s \(|\varepsilon| = 15 \times 2^2 + 8 \times 2 + 2 = 78\) V",
    r"\(\therefore\ I = \frac{|\varepsilon|}{R} = \frac{78}{5} = 15.6\) A"))

at(8)

q(13, "Current Electricity",
  p("An aluminium wire is stretched to make its length, 0.4% larger. The percentage change in resistance is :"),
  opts("0.4%", "0.2%", "0.8%", "0.6%"),
  ["C"],
  p(r"\(R = \rho\frac{L}{A}\) but volume LA = constant so \(A \propto \frac{1}{L}\)",
    r"so \(R \propto L^2\)",
    r"\(\frac{\Delta R}{R} \times 100 = 2\left(\frac{\Delta L}{L} \times 100\right) = 2 \times (0.4) = 0.8\%\)"))

q(14, "Moving Charges and Magnetism",
  p("A proton and an alpha particle of the same velocity enter in a uniform magnetic field which is acting perpendicular to their direction of motion. The ratio of the radii of the circular paths described by the alpha particle and proton is :"),
  opts("1 : 4", "4 : 1", "2 : 1", "1 : 2"),
  ["C"],
  p("For circular path in magnetic field.",
    r"\(r = \frac{mV}{qB}\)",
    "So,",
    r"<table><tr><td></td><td>\(\alpha\)</td><td>p</td></tr><tr><td>m</td><td>4</td><td>1</td></tr><tr><td>q</td><td>\(2e\)</td><td>\(e\)</td></tr></table>",
    r"\(r_1 : r_2 = \frac{4}{2e} : \frac{1}{e} = \frac{2}{1} = 2 : 1\)"))

at(9)

q(15, "Electromagnetic Waves",
  p(r"If Electric field intensity of a uniform plane electro magnetic wave is given as",
    r"\(E = -301.6\ \sin(kz - \omega t)\,\hat{a}_x + 452.4\ \sin(kz - \omega t)\,\hat{a}_y\ \frac{V}{m}\).",
    r"Then, magnetic intensity 'H' of this wave in \(\mathrm{Am^{-1}}\) will be :",
    r"[Given : Speed of light in vacuum \(c = 3 \times 10^8\ \mathrm{ms^{-1}}\), Permeability of vacuum \(\mu_0 = 4\pi \times 10^{-7}\ \mathrm{NA^{-2}}\)]"),
  opts(r"\(+0.8\ \sin(kz-\omega t)\,\hat{a}_y + 0.8\ \sin(kz-\omega t)\,\hat{a}_x\).",
       r"\(+1.0 \times 10^{-6}\ \sin(kz-\omega t)\,\hat{a}_y + 1.5 \times 10^{-6}\ \sin(kz-\omega t)\,\hat{a}_x\)",
       r"\(-0.8\ \sin(kz-\omega t)\,\hat{a}_y - 1.2\ \sin(kz-\omega t)\,\hat{a}_x\)",
       r"\(-1.0 \times 10^{-6}\ \sin(kz-\omega t)\,\hat{a}_y - 1.5 \times 10^{-6}\ \sin(kz-\omega t)\,\hat{a}_x\)"),
  ["C"],
  p(r"\(\vec{B}\) is perpendicular to \(\vec{E}\) and",
    r"\(B_0 = \frac{E_0}{c}\)",
    r"also \(H = \frac{B}{\mu}\)"))

q(16, "Electromagnetic Waves",
  p(r"In free space, an electromagnetic wave of 3 GHz frequency strikes over the edge of an object of size \(\frac{\lambda}{100}\), where \(\lambda\) is the wavelength of the wave in free space. The phenomenon, which happens there will be :"),
  opts("Reflection", "Refraction", "Diffraction", "Scattering"),
  ["D"],
  None)

at(10)

q(17, "Dual Nature of Radiation and Matter",
  p(r"An electron with speed \(v\) and a photon with speed c have the same de-Broglie wavelength. If the kinetic energy and momentum of electron are \(E_e\) and \(p_e\) and that of photon are \(E_{ph}\) and \(p_{ph}\) respectively. Which of the following is correct ?"),
  opts(r"\(\frac{E_e}{E_{ph}} = \frac{2c}{v}\)", r"\(\frac{E_e}{E_{ph}} = \frac{v}{2c}\)",
       r"\(\frac{p_e}{p_{ph}} = \frac{2c}{v}\)", r"\(\frac{p_e}{p_{ph}} = \frac{v}{2c}\)"),
  ["B"],
  p("For both",
    r"\(\lambda = \frac{h}{P} \Rightarrow P = \frac{h}{\lambda}\)",
    "So P will be same for e &amp; photon",
    r"\(KE_e = \frac{1}{2}mv^2 = \frac{PV}{2}\)",
    r"\(KE_{Ph} = mC^2 = PC\)",
    r"\(\frac{KE_e}{KE_{ph}} = \frac{V}{2C}\)"))

q(18, "Nuclei",
  p(r"How many alpha and beta particles are emitted when Uranium \(_{92}\mathrm{U}^{238}\) decays to lead \(_{82}\mathrm{Pb}^{206}\) ?"),
  opts("3 alpha particles and 5 beta particles", "6 alpha particles and 4 beta particles",
       "4 alpha particles and 5 beta particles", "8 alpha particles and 6 beta particles"),
  ["D"],
  p(r"\(_{92}\mathrm{U}^{238} \longrightarrow\ _{82}\mathrm{Pb}^{206} + n_1\left(_2\mathrm{He}^4\right) + n_2\left(_{-1}\beta^0\right)\)",
    r"\(238 = 206 + 4n_1 + n_2(0) \Rightarrow n_1 = 8\)",
    r"\(92 = 82 + (n_1)(2) + (n_2)(-1) \Rightarrow n_2 = 6\)"))

at(11)

q(19, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p(r"The I-V characteristics of a p-n junction diode in forward bias is shown in the figure. The ratio of dynamic resistance, corresponding to forward bias voltage of 2 V and 4 V respectively is :",
    img(19, 11, (200, 225, 620, 490), "graph of I (mA) against V (volt) for a forward-biased diode: a curve rising slowly from the origin and then steeply; dotted lines mark I = 5 mA at V = 2 V, I = 10 mA at V = 2.1 V, I = 200 mA at V = 4 V and I = 250 mA at V = 4.2 V")),
  opts("1 : 2", "5 : 1", "1 : 40", "20 : 1"),
  ["B"],
  p(r"\(R = \frac{\Delta V}{\Delta i}\)"))

q(20, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p("Choose the correct statement for amplitude modulation :"),
  opts("Amplitude of modulating signal is varied in accordance with the information signal.",
       "Amplitude of modulated signal is varied in accordance with the information signal.",
       "Amplitude of carrier signal is varied in accordance with the information signal.",
       "Amplitude of modulated signal is varied in accordance with the modulating signal."),
  ["C"],
  None)

q(21, "Motion in a Plane",
  p(r"A fighter jet is flying horizontally at a certain altitude with a speed of \(200\ \mathrm{ms^{-1}}\). When it passes directly overhead an anti-aircraft gun, a bullet is fired from the gun, at an angle \(\theta\) with the horizontal, to hit the jet. If the bullet speed is 400 m/s, the value of \(\theta\) will be ______\(^\circ\)."),
  [],
  {"value": 60, "tolerance": 0},
  p(img(21, 12, (170, 119, 780, 270), "a jet flying horizontally with u = 200 m/s directly above the gun, and the bullet leaving the gun at angle theta to the horizontal with speed 400 m/s; x and y axes shown on the right"),
    r"To hit \(400\cos\theta = 200\)",
    r"{\(\therefore\) Both travel equal distance along horizontal, of their start and coordinates an x axis are same}",
    r"\(\Rightarrow\ \theta = 60^\circ\)"))

at(12)

q(22, "Motion in a Straight Line",
  p(r"A ball of mass 0.5 kg is dropped from the height of 10 m. The height, at which the magnitude of velocity becomes equal to the magnitude of acceleration due to gravity, is ______ m.",
    r"[Use \(g = 10\ \mathrm{m/s^2}\)]"),
  [],
  {"value": 5, "tolerance": 0},
  p(img(22, 12, (300, 525, 560, 690), "a ball dropped from rest (v = 0) at height H = 10 m; it falls a distance x to a point where v = 10 m/s, which is a height y above the ground"),
    "From equation of motion from top",
    r"\(v^2 = u^2 + 2as\) ; \(10^2 = 0 + 2gx\)",
    r"\(x = 5\) m",
    r"So, height from ground \(y = H - x = 10 - 5 = 5\) m"))

q(23, "Mechanical Properties of Solids",
  p(r"The elastic behaviour of material for linear stress and linear strain, is shown in the figure. The energy density for a linear strain of \(5 \times 10^{-4}\) is ______ \(\mathrm{kJ/m^3}\). Assume that material is elastic upto the linear strain of \(5 \times 10^{-4}\).",
    img(23, 12, (190, 905, 610, 1222), "graph of strain (vertical axis, marks 1, 2, 3, 4 times 10 to the power minus 10) against stress in N/m2 (horizontal axis, marks 20, 40, 60, 80): a straight line through the origin with plotted points at (20, 1), (40, 2), (60, 3) and (80, 4)")),
  [],
  {"value": 25, "tolerance": 0},
  p("From given graph",
    r"\(Y = \frac{\text{stress}}{\text{strain}}\)",
    r"Energy density \(= \frac{1}{2}Y(\text{strain})^2\)"))

at(13)

q(24, "Mechanical Properties of Solids",
  p(r"The elongation of a wire on the surface of the earth is \(10^{-4}\) m. The same wire of same dimensions is elongated by \(6 \times 10^{-5}\) m on another planet. The acceleration due to gravity on the planet will be ______ \(\mathrm{ms^{-2}}\). (Take acceleration due to gravity on the surface of earth = 10 \(\mathrm{ms^{-2}}\))"),
  [],
  {"value": 6, "tolerance": 0},
  p(r"\(x = \frac{\frac{mg + 0}{2}}{\frac{YA}{\ell_0}} = \frac{mg\ell_0}{2YA}\)",
    r"\(x \propto g \Rightarrow \frac{g_2}{g_1} = \frac{x_2}{x_1} \Rightarrow \frac{g_2}{10} = \frac{6 \times 10^{-5}}{10 \times 10^{-5}}\)",
    r"\(g_2 = 6\)"))

q(25, "Electromagnetic Induction",
  p(r"A 10 \(\Omega\), 20 mH coil carrying constant current is connected to a battery of 20 V through a switch. Now after switch is opened current becomes zero in 100 \(\mu\)s. The average e.m.f. induced in the coil is ______ V."),
  [],
  {"value": 400, "tolerance": 0},
  p(r"\(\varepsilon = \frac{\Delta\phi}{\Delta t} = \frac{L\Delta i}{\Delta t}\)"))

q(26, "Ray Optics and Optical Instruments",
  p(r"A light ray is incident, at an incident angle \(\theta_1\), on the system of two plane mirrors \(M_1\) and \(M_2\) having an inclination angle \(75^\circ\) between them (as shown in figure). After reflecting from mirror \(M_1\) it gets reflected back by the mirror \(M_2\) with an angle of reflection \(30^\circ\). The total deviation of the ray will be ______ degree.",
    img(26, 13, (180, 960, 505, 1175), "two plane mirrors M1 (inclined, upper) and M2 (horizontal, lower) meeting at the left with a 75 degree angle between them; an incident ray travels down and to the left and strikes M1")),
  [],
  {"value": 210, "tolerance": 0},
  p(r"\(d = 360^\circ - 2\theta = 360^\circ - 150^\circ = 210^\circ\)"))

q(27, "Experimental Skills",
  p(r"In a vernier callipers, each cm on the main scale is divided into 20 equal parts. If tenth vernier scale division coincides with nineth main scale division. Then the value of vernier constant will be ______ \(\times 10^{-2}\) mm."),
  [],
  {"value": 5, "tolerance": 0},
  p(r"V.C. = 1 MSD \(-\) 1VSD",
    r"\(= 1\text{ MSD} - \frac{9}{10}\text{MSD}\)",
    r"\(= \frac{1}{10}\text{MSD} = \frac{1}{10} \times \frac{1\text{ cm}}{20} = \frac{1}{200}\text{ cm} = \frac{1000}{200} \times 10^{-2}\text{ mm}\)"))

at(14)

q(28, "Current Electricity",
  p(r"As per the given circuit, the value of current through the battery will be ______ A.",
    img(28, 14, (180, 325, 600, 600), "a 10 V battery on the left; three parallel branches each with a diode (D1, D2, D3) and a 6 ohm resistor run to the right side, D3 in a diagonal branch in series with a 10 ohm resistor and a 6 ohm resistor, with D1 and D2 pointing towards the right; a further 10 ohm resistor on the right side and a 2 ohm resistor along the bottom")),
  [],
  {"value": 1, "tolerance": 0},
  p("Effective circuit is drawn with the 10 Ω resistor and the 2 Ω resistor in series with the battery, the other branches being open or shorted by the diodes.",
    r"\(i = \frac{10}{10} = 1\) A"))

q(29, "Alternating Current",
  p(r"A 110 V, 50 Hz, AC source is connected in the circuit (as shown in figure). The current through the resistance 55 \(\Omega\), at resonance in the circuit, will be ______ A.",
    img(29, 14, (185, 1045, 500, 1315), "an AC source in series with a parallel combination of an inductor L and a capacitor C, which is in series with a 55 ohm resistor")),
  [],
  {"value": 0, "tolerance": 0},
  p(r"\(X_L = i(L\omega)\), \(X_C = -\frac{i}{C\omega}\)",
    r"Their resultant will be \(\frac{X_CX_L}{X_C + X_L} = \frac{(i(L\omega))\left(-\frac{i}{C\omega}\right)}{iL\omega + \left(-\frac{i}{C\omega}\right)}\)",
    r"\(= \frac{\frac{L}{C}}{\left(L\omega - \frac{i}{C\omega}\right)} = -\frac{L}{C\left(L\omega - \frac{1}{C\omega}\right)}\)",
    r"In case of resonance \(\omega = \frac{1}{\sqrt{LC}}\)",
    r"\(\Rightarrow L\omega = \frac{1}{C\omega} \Rightarrow |Z| \to \infty \Rightarrow i \to 0\)"))

at(15)

q(30, "Mechanical Properties of Fluids",
  p(r"An ideal fluid of density 800 \(\mathrm{kgm^{-3}}\), flows smoothly through a bent pipe (as shown in figure) that tapers in cross-sectional area from a to \(\frac{a}{2}\). The pressure difference between the wide and narrow sections of pipe is 4100 Pa. At wider section, the velocity of fluid is \(\frac{\sqrt{x}}{6}\ \mathrm{ms^{-1}}\) for x = ______. (Given g = 10 \(\mathrm{ms^{-2}}\))",
    img(30, 15, (185, 830, 590, 990), "a bent pipe: a wide section of area a with velocity v1 at the top left, tapering down to a narrow section of area a/2 with velocity v2 at the bottom right; the wide section is a height h = 1 m above the narrow section")),
  [],
  {"value": 363, "tolerance": 0},
  p("From following eq<sup>n</sup>",
    r"\(\frac{1}{2}\rho V_A^2 + \rho gh + P_A = \frac{1}{2}\rho V_B^2 + \rho gh + P_B\),",
    r"\(V_B = 2V_A\) and",
    r"\(P_A - P_B = 4100\) Pa."))

paper.save()
