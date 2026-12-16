"""Re-AIPMT 2015 (25 Jul 2015), code D, Physics (Q136 - Q180 as printed), from Resonance's paper with answers and solutions."""
from transcribe.kit import Paper, opts, p

paper = Paper("2015-cre-phy")
q, img, at = paper.q, paper.img, paper.at

at(36)

q(136, "Motion in a Plane",
  p(r"The position vector of a particle \(\vec{R}\) as a function of time is given by:",
    r"\(\vec{R} = 4\sin(2\pi t)\,\hat{i} + 4\cos(2\pi t)\,\hat{j}\)",
    r"Where R is in meters, t is seconds and \(\hat{i}\), \(\hat{j}\) denote unit vectors along x- and y-directions, respectively. Which one of the following statements is wrong for the motion of particle?"),
  opts(r"Magnitude of acceleration vector is \(\frac{v^2}{R}\), where v is the velocity of particle",
       "Magnitude of the velocity of particle is 8 meter/second",
       "path of the particle is a circle of radius 4 meter.",
       r"Acceleration vector is along \(-\vec{R}\)"),
  ["B"],
  p(r"\(x = 4\sin 2\pi t,\; y = 4\cos(2\pi t)\)",
    r"Squaring and adding: \(x^2 + y^2 = 4^2 \Rightarrow R = 4\)",
    "Circular motion",
    r"\(V = \omega R = (2\pi)(4) = 8\pi\)"))

q(137, "Electromagnetic Waves",
  p("The energy of the em waves is of the order of 15 keV. To which part of the spectrum does it belong?"),
  opts("Infra-red rays", "Ultraviolet rays", r"\(\gamma\)-rays", "X-ray"),
  ["D"],
  p(r"Energy of X-ray: E \(\approx\) (100 eV to 100 keV)"))

at(37)

q(138, "Ray Optics and Optical Instruments",
  p("A beam of light consisting of red, green and blue colours is incident on a right angled prism. The refractive index of the material of the prism for the above red, green and blue wavelengths are 1.39, 1.44 and 1.47, respectively.",
    img(138, 37, (270, 275, 610, 500), "a right angled prism ABC with a right angle at B and 45 degrees at C, with blue, green and red rays incident horizontally on face AB"),
    "The prism will:"),
  opts("separate all the three colours from one another",
       "not separate the three colours at all",
       "separate the red colour part from the green and blue colours",
       "separate the blue colour part from the red and green colours"),
  ["C"],
  p(img(138, 37, (140, 855, 540, 1155), "a ray entering face AB undeviated and striking the hypotenuse at an angle of incidence of 45 degrees"),
    r"For TIR \(i > i_c\), so \(\sin i > \sin i_c\)",
    r"\(\sin 45^\circ > \frac{1}{\mu} \Rightarrow \mu > \sqrt{2} \Rightarrow \mu > 1.414\)",
    "Since \\(\\mu\\) of green and violet are greater than 1.414 they will suffer total internal reflection. But red colour will be refracted."))

at(38)

q(139, "Motion in a Plane",
  p(r"Two particles A and B, move with constant velocities \(\vec{v}_1\) and \(\vec{v}_2\). At the initial moment their position vector are \(\vec{r}_1\) and \(\vec{r}_2\) respectively. The condition for particles A and B for their collision is:"),
  opts(r"\(\vec{r}_1 \cdot \vec{v}_1 = \vec{r}_2 \cdot \vec{v}_2\)",
       r"\(\vec{r}_1 \times \vec{v}_1 = \vec{r}_2 \times \vec{v}_2\)",
       r"\(\vec{r}_1 - \vec{r}_2 = \vec{v}_1 - \vec{v}_2\)",
       r"\(\frac{\vec{r}_1 - \vec{r}_2}{|\vec{r}_1 - \vec{r}_2|} = \frac{\vec{v}_2 - \vec{v}_1}{|\vec{v}_2 - \vec{v}_1|}\)"),
  ["D"],
  p(img(139, 38, (140, 430, 460, 570), "particles A and B with velocities v1 and v2 and the line joining them"),
    r"For collision \(\vec{v}_{B/A}\) should be along \(\overrightarrow{BA}\) (\(\vec{r}_{A/B}\))",
    r"So, \(\frac{\vec{V}_2 - \vec{V}_1}{|\vec{V}_2 - \vec{V}_1|} = \frac{\vec{r}_1 - \vec{r}_2}{|\vec{r}_1 - \vec{r}_2|}\)"))

q(140, "Wave Optics",
  p("At the first minimum adjacent to the central maximum of a single-slit diffraction pattern, the phase difference between the Huygen's wavelet from the edge of the slit and the wavelet from the midpoint of the slit is :"),
  opts(r"\(\frac{\pi}{2}\) radian", r"\(\pi\) radian", r"\(\frac{\pi}{8}\) radian", r"\(\frac{\pi}{4}\) radian"),
  ["B"],
  p(img(140, 38, (140, 1045, 360, 1260), "single slit with edges A and B, midpoint M and a point P on the screen"),
    r"For first minima \(AP - BP = \lambda\)",
    r"\(AP - MP = \frac{\lambda}{2}\)",
    r"So phase difference = \(\frac{2\pi}{\lambda} \times \frac{\lambda}{2} = \pi\)"))

at(39)

q(141, "Moving Charges and Magnetism",
  p("A proton and an alpha particle both enter a region of uniform magnetic field B, moving at right angles to field B. If the radius of circular orbits for both the particles is equal and the kinetic energy acquired by proton is 1 MeV the energy acquired by the alpha particle will be:"),
  opts("0.5 MeV", "1.5 MeV", "1 MeV", "4 MeV"),
  ["C"],
  p(r"\(R = \frac{mV}{qB} = \frac{\sqrt{2m(KE)}}{qB}\)",
    r"Since R is same so \(KE \propto \frac{q^2}{m}\)",
    r"So KE of \(\alpha\) particle will be \(\frac{(2)^2}{4}\) = same = 1 MeV"))

q(142, "Current Electricity",
  p("A circuit contains an ammeter, a battery of 30 V and a resistance 40.8 ohm all connected in series. If the ammeter has a coil of resistance 480 ohm and a shunt of 20 ohm, the reading in the ammeter will be:"),
  opts("0.25 A", "2 A", "1 A", "0.5 A"),
  ["D"],
  p(img(142, 39, (140, 810, 440, 1070), "a 30 V battery in series with a 40.8 ohm resistor and an ammeter formed by a 480 ohm coil in parallel with a 20 ohm shunt"),
    r"Resistance of ammeter = \(\frac{480 \times 20}{480 + 20} = 19.2\ \Omega\)",
    r"\(i = \frac{30}{40.8 + 19.2} = 0.5\) A"))

at(40)

q(143, "Thermal Properties of Matter",
  p(r"The value of coefficient of volume expansion of glycerin is \(5 \times 10^{-4}\) K<sup>-1</sup>. The fractional change in the density of glycerin for a rise of 40\(^\circ\)C in its temperature, is:"),
  opts("0.020", "0.025", "0.010", "0.015"),
  ["A"],
  p(r"\(\rho = \rho_0(1 - \gamma\Delta t)\)",
    r"\(\frac{\Delta\rho}{\rho_0} = \gamma\Delta T = (5 \times 10^{-4})(40) = 0.02\)"))

q(144, "Thermodynamics",
  p("An ideal gas is compressed to half its initial volume by means of several processes. Which of the process results in the maximum work done on the gas?"),
  opts("Isobaric", "Isochoric", "Isothermal", "Adiabatic"),
  ["D"],
  p(img(144, 40, (140, 670, 440, 865), "P-V graph showing isobaric, isothermal and adiabatic compression curves from the same initial volume to half the volume"),
    "Since area under the curve is max for adiabatic process so work done on the gas will be max for adiabatic process."))

at(41)

q(145, "Alternating Current",
  p("A series R-C circuit is connected to an alternating voltage source. Consider two situation:",
    "(a) When capacitor is air filled.",
    "(b) When capacitor is mica filled.",
    "Current through resistor is i and voltage across capacitor is V then :"),
  opts(r"\(V_a > V_b\)", r"\(i_a > i_b\)", r"\(V_a = V_b\)", r"\(V_a &lt; V_b\)"),
  ["A"],
  p(img(145, 41, (140, 425, 380, 600), "a resistor R, a capacitor and an alternating voltage source connected in series"),
    r"\(X_c = 1/c\omega\)",
    r"\(i = \frac{V}{\sqrt{R^2 + \left(\frac{1}{C\omega}\right)^2}}\)",
    r"\(V_C = \frac{V}{\sqrt{R^2 + \left(\frac{1}{C\omega}\right)^2}} \times \frac{1}{C\omega} = \frac{V}{\sqrt{(RC\omega)^2 + 1}}\)",
    r"If we fill a di-electric material, C increases so \(V_C\) decreases."))

at(42)

q(146, "Dual Nature of Radiation and Matter",
  p("Light of wavelength 500 nm is incident on a metal with work function 2.28 eV. The de Broglie wavelength of the emitted electron is:"),
  opts(r"\(< 2.8 \times 10^{-9}\) m", r"\(\geq 2.8 \times 10^{-9}\) m", r"\(\leq 2.8 \times 10^{-12}\) m", r"\(< 2.8 \times 10^{-10}\) m"),
  ["B"],
  p(r"\(KE_{max} = \frac{hc}{\lambda} - \psi\)",
    r"\(KE_{max} = \frac{1240}{500} - 2.28 = 2.48 - 2.28 = 0.2\) eV",
    r"\(\lambda_{min} = \frac{h}{\sqrt{2m(KE)_{max}}} = \frac{\frac{20}{3} \times 10^{-34}}{\sqrt{2 \times 9 \times 10^{-31} \times 0.2 \times 1.6 \times 10^{-19}}} = \frac{25}{9} \times 10^{-9} \approx 2.8 \times 10^{-9}\) m",
    r"so \(\lambda \geq 2.8 \times 10^{-9}\) m"))

q(147, "Current Electricity",
  p(r"Two metal wires of identical dimension are connected in series. If \(\sigma_1\) and \(\sigma_2\) are the conductivities of the metal wires respectively, the effective conductivity of the combination is :"),
  opts(r"\(\frac{\sigma_1 + \sigma_2}{2\sigma_1\sigma_2}\)", r"\(\frac{\sigma_1 + \sigma_2}{\sigma_1\sigma_2}\)",
       r"\(\frac{\sigma_1\sigma_2}{\sigma_1 + \sigma_2}\)", r"\(\frac{2\sigma_1\sigma_2}{\sigma_1 + \sigma_2}\)"),
  ["D"],
  p(img(147, 42, (140, 920, 510, 1045), "two wires of equal length l and area A with conductivities sigma 1 and sigma 2 joined end to end"),
    r"\(R_{eq} = \frac{\ell}{\sigma_1 A} + \frac{\ell}{\sigma_2 A} = \frac{\ell_{eq}}{\sigma_{eq}A_{eq}}\)",
    r"\(\frac{2\ell}{\sigma_{eq}A} = \frac{\ell}{A}\left(\frac{\sigma_1 + \sigma_2}{\sigma_1\sigma_2}\right)\)",
    r"\(\sigma_{eq} = \frac{2\sigma_1\sigma_2}{\sigma_1 + \sigma_2}\)"))

at(43)

q(148, "System of Particles and Rotational Motion",
  p(r"An automobile moves on a road with a speed of 54 km h<sup>-1</sup>. The radius of its wheels is 0.45 m and the moment of inertia of the wheel about its axis of rotation is 3 kg m<sup>2</sup>. If the vehicle is brought to rest in 15s, the magnitude of average torque transmitted by its brakes to the wheel is :"),
  opts(r"8.58 kg m<sup>2</sup> s<sup>-2</sup>", r"10.86 kg m<sup>2</sup> s<sup>-2</sup>", r"2.86 kg m<sup>2</sup> s<sup>-2</sup>", r"6.66 kg m<sup>2</sup> s<sup>-2</sup>"),
  ["D"],
  p(r"\(\omega_i = \frac{15}{0.45} = \frac{100}{3}\), \(\omega_f = 0\)",
    r"\(\omega_f = \omega_i + \alpha t\)",
    r"\(0 = \frac{100}{3} + (-\alpha)(15) \Rightarrow \alpha = \frac{100}{45}\)",
    r"\(\tau = I\alpha = 3 \times \frac{100}{45} = 6.66\) N.m"))

q(149, "Waves",
  p(r"A source of sound S emitting waves of frequency 100 Hz and an observer O are located at some distance from each other. The source is moving with a speed of 19.4 ms<sup>-1</sup> at an angle of 60\(^\circ\) with the source observer line as shown in the figure. The observer is at rest. The apparent frequency observed by the observer (velocity of sound in air 330 ms<sup>-1</sup>) is:",
    img(149, 43, (440, 800, 700, 985), "source S moving at 60 degrees to the line SO joining it to the stationary observer O")),
  opts("103 Hz", "106 Hz", "97 Hz", "100 Hz"),
  ["A"],
  p(img(149, 43, (790, 1040, 1080, 1220), "source velocity 19.4 at 60 degrees to the line to the observer, with component 19.4 cos 60 = 9.7 along it"),
    r"\(f' = f_0\left(\frac{v - v_o}{v - v_s}\right)\)",
    r"\(f' = 100\left(\frac{v - 0}{v - (+9.7)}\right) = 100\,\frac{v}{v\left(1 - \frac{9.7}{v}\right)}\)",
    r"\(f' = 100\left(1 + \frac{9.7}{330}\right) = 103\) Hz"))

at(44)

q(150, "Work, Energy and Power",
  p(r"On a frictionless surface a block of mass M moving at speed v collides elastically with another block of same mass M which is initially at rest. After collision the first block moves at an angle \(\theta\) to its initial direction and has a speed \(\frac{v}{3}\). The second block's speed after the collision is :"),
  opts(r"\(\frac{3}{4}v\)", r"\(\frac{3}{\sqrt{2}}v\)", r"\(\frac{\sqrt{3}}{2}v\)", r"\(\frac{2\sqrt{2}}{3}v\)"),
  ["D"],
  p(img(150, 44, (140, 480, 670, 640), "block M moving with speed v before collision; after collision the two blocks move at 90 degrees to each other, the first with speed v/3"),
    r"\(\vec{P}_i = \vec{P}_f\)",
    r"\(|P_i| = |P_f| \Rightarrow mV = \sqrt{\left(m\frac{V}{3}\right)^2 + (mV_2)^2}\)",
    r"\(V_2 = \frac{2\sqrt{2}}{3}V\)"))

q(151, "System of Particles and Rotational Motion",
  p(r"Point masses \(m_1\) and \(m_2\) are placed at the opposite ends of a rigid rod of length L, and negligible mass. The rod is to be set rotating about an axis perpendicular to it. The position of point P on this rod through which the axis should pass so that the work required to set the rod rotating with angular velocity \(\omega_0\) is minimum, is given by :",
    img(151, 44, (420, 920, 730, 1130), "a rod with mass m1 at the left end and m2 at the right end, the axis through point P at distance x from m1 and L minus x from m2, rotating with angular velocity omega 0")),
  opts(r"\(x = \frac{m_1}{m_2}L\)", r"\(x = \frac{m_2}{m_1}L\)", r"\(x = \frac{m_2L}{m_1 + m_2}\)", r"\(x = \frac{m_1L}{m_1 + m_2}\)"),
  ["C"],
  p(r"K.E. = \(\frac{1}{2}I\omega^2\)",
    "I is min. about the centre of mass",
    r"So \((m_1)(x) = (m_2)(L - x)\)",
    r"\(x = \frac{m_2L}{m_1 + m_2}\)"))

at(45)

q(152, "Work, Energy and Power",
  p(r"A ball is thrown vertically downwards from a height of 20 m with an initial velocity \(v_0\). It collides with the ground loses 50 percent of its energy in collision and rebounds to the same height. The initial velocity \(v_0\) is : (Take g = 10 ms<sup>-2</sup>)"),
  opts(r"20 ms<sup>-1</sup>", r"28 ms<sup>-1</sup>", r"10 ms<sup>-1</sup>", r"14 ms<sup>-1</sup>"),
  ["A"],
  p(r"\(\frac{KE_f}{KE_i} = \frac{1}{2}\)",
    r"\(\frac{V_f}{V_i} = \frac{1}{\sqrt{2}}\)",
    r"\(\frac{\sqrt{2gh}}{\sqrt{V_0^2 + 2gh}} = \frac{1}{\sqrt{2}}\)",
    r"\(V_0 = 20\) m/sec"))

q(153, "Nuclei",
  p("A nucleus of uranium decays at rest into nuclei of thorium and helium. Then :"),
  opts("The helium nucleus has less momentum than the thorium nucleus.",
       "The helium nucleus has more momentum than the thorium nucleus.",
       "The helium nucleus has less kinetic energy than the thorium nucleus.",
       "The helium nucleus has more kinetic energy than the thorium nucleus."),
  ["D"],
  p(r"U \(\longrightarrow\) Th + \(\alpha\)",
    r"\(KE_{Th} = \frac{P^2}{2m_{Th}}\), \(KE_\alpha = \frac{P^2}{2m_\alpha}\)",
    r"since \(m_\alpha\) is less so \(KE_\alpha\) will be more"))

at(46)

q(154, "Electromagnetic Induction",
  p("An electron moves on a straight line path XY as shown. The abcd is a coil adjacent to the path of electron. What will be the direction of current if any, induced in the coil.",
    img(154, 46, (410, 175, 730, 380), "a circular coil with points a at top, b left, c bottom, d right, above a straight line XY along which an electron moves from X towards Y")),
  opts("adcb", "The current will reverse its direction as the electron goes past the coil", "No current induced", "abcd"),
  ["B"],
  p(img(154, 46, (140, 935, 520, 1050), "an electron approaching the coil and then moving away from it"),
    r"When e<sup>-</sup> comes closer the induced current will be anticlockwise",
    r"When e<sup>-</sup> comes farther induced current will be clockwise"))

at(47)

q(155, "Oscillations",
  p(r"A particle is executing a simple harmonic motion. Its maximum acceleration is \(\alpha\) and maximum velocity is \(\beta\). Then its time period of vibration will be :"),
  opts(r"\(\frac{\alpha}{\beta}\)", r"\(\frac{\beta^2}{\alpha}\)", r"\(\frac{2\pi\beta}{\alpha}\)", r"\(\frac{\beta^2}{\alpha^2}\)"),
  ["C"],
  p(r"\(\omega^2 A = \alpha\)", r"\(\omega A = \beta\)",
    r"\(\Rightarrow \omega = \frac{\alpha}{\beta}\)",
    r"\(\Rightarrow T = \frac{2\pi}{\omega} = \frac{2\pi\beta}{\alpha}\)"))

q(156, "Wave Optics",
  p(r"Two slits in Youngs experiment have widths in the ratio 1 : 25. The ratio of intensity at the maximum and minima in the interference pattern, \(\frac{I_{max}}{I_{min}}\) is :"),
  opts(r"\(\frac{121}{49}\)", r"\(\frac{49}{121}\)", r"\(\frac{4}{9}\)", r"\(\frac{9}{4}\)"),
  ["D"],
  p(r"\(\frac{I_1}{I_2} = \frac{25}{1} \Rightarrow \frac{A_1}{A_2} = \frac{5}{1}\)",
    r"\(\frac{A_{max}}{A_{min}} = \frac{5 + 1}{5 - 1} = \frac{6}{4} = \frac{3}{2}\)",
    r"\(\frac{I_{max}}{I_{min}} = \left(\frac{3}{2}\right)^2 = \frac{9}{4}\)"))

at(48)

q(157, "Electrostatic Potential and Capacitance",
  p(r"If potential (in volts) in a region is expressed as V(x, y, z) = 6 xy \(-\) y + 2yz, the electric field (in N/C) at point (1, 1, 0) is :"),
  opts(r"\(-(6\hat{i} + 5\hat{j} + 2\hat{k})\)", r"\(-(2\hat{i} + 3\hat{j} + \hat{k})\)",
       r"\(-(6\hat{i} + 9\hat{j} + \hat{k})\)", r"\(-(3\hat{i} + 5\hat{j} + 3\hat{k})\)"),
  ["A"],
  p(r"V = 6xy \(-\) y + 2yz",
    r"\(\vec{E} = -\left(\frac{\partial V}{\partial x}\hat{i} + \frac{\partial V}{\partial y}\hat{j} + \frac{\partial V}{\partial z}\hat{k}\right)\)",
    r"\(\vec{E} = -\left[(6y)\hat{i} + (6x - 1 + 2z)\hat{j} + (2y)\hat{k}\right]\)",
    r"\(\vec{E}\big|_{(1,1,0)} = -(6\hat{i} + 5\hat{j} + 2\hat{k})\)"))

q(158, "Electrostatic Potential and Capacitance",
  p("A parallel plate air capacitor has capacity 'C' distance of separation between plates is 'd' and potential difference 'V' is applied between the plates. Force of attraction between the plates of the parallel plate air capacitor is :"),
  opts(r"\(\frac{CV^2}{2d}\)", r"\(\frac{CV^2}{d}\)", r"\(\frac{C^2V^2}{2d^2}\)", r"\(\frac{C^2V^2}{2d}\)"),
  ["A"],
  p("Attraction between the plates",
    r"\(F = \frac{q^2}{2A\varepsilon_0}\) where q = CV and \(C = \frac{\varepsilon_0 A}{d}\)",
    r"\(F = \frac{C^2V^2}{2Cd} = \frac{CV^2}{2d}\)"))

at(49)

q(159, "Laws of Motion",
  p(r"A plank with a box on it at one end is gradually raised about the other end. As the angle of inclination with the horizontal reaches 30\(^\circ\) the box starts to slip and slides 4.0 m down the plank in 4.0s. The coefficients of static and kinetic friction between the box and the plank will be, respectively :",
    img(159, 49, (450, 285, 700, 430), "a box on a plank inclined at angle theta to the horizontal, with the weight mg acting downwards")),
  opts("0.6 and 0.5", "0.5 and 0.6", "0.4 and 0.3", "0.6 and 0.6"),
  ["A"],
  p(r"\(\mu_s = \tan 30^\circ = \frac{1}{\sqrt{3}} = 0.57 \approx 0.6\)",
    r"\(S = ut + \frac{1}{2}at^2\)",
    r"\(4 = \frac{1}{2}a(4)^2 \Rightarrow a = \frac{1}{2} = 0.5\)",
    r"\(a = g\sin\theta - \mu_k g\cos\theta \Rightarrow \mu_k \approx 0.5\)"))

q(160, "Atoms",
  p("In the spectrum of hydrogen, the ratio of the longest wavelength in the Lyman series to the longest wavelength in the Balmer series is"),
  opts(r"\(\frac{9}{4}\)", r"\(\frac{27}{5}\)", r"\(\frac{5}{27}\)", r"\(\frac{4}{9}\)"),
  ["C"],
  p(r"\(\frac{1}{\lambda_1} = R_e\left(\frac{1}{1^2} - \frac{1}{2^2}\right)\)",
    r"\(\frac{1}{\lambda_2} = R_e\left(\frac{1}{2^2} - \frac{1}{3^2}\right)\)",
    r"\(\frac{\lambda_1}{\lambda_2} = \frac{5}{27}\)"))

at(50)

q(161, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p(r"In the given figure, a diode D is connected to an external resistance R = 100 \(\Omega\) and an e.m.f. of 3.5 V. If the barrier potential developed across the diode is 0.5 V ,the current in the circuit will be:",
    img(161, 50, (450, 175, 700, 375), "a circuit with a diode D and a resistor R in series with a 3.5 V battery")),
  opts("40 mA", "20 mA", "35 mA", "30 mA"),
  ["D"],
  p(r"Current = \(\frac{3.5 - 0.5}{100}\) A = \(\frac{3}{100}\) A = 30 mA"))

q(162, "Gravitation",
  p("A satellite S is moving in an elliptical orbit around the earth. The mass of the satellite is very small compared to the mass of the earth. Then,"),
  opts("the total mechanical energy of S varies periodically with time.",
       "the linear momentum of S remains constant in magnitude.",
       "the acceleration of S is always directed towards the centre of the earth.",
       "the angular momentum of S about the centre of the earth changes in direction, but its magnitude remains constant."),
  ["C"],
  p("The gravitation force on the satellite will be aiming toward the centre of earth so acceleration of the satellite will also be aiming toward the centre of earth."))

at(51)

q(163, "System of Particles and Rotational Motion",
  p(r"A force \(\vec{F} = \alpha\hat{i} + 3\hat{j} + 6\hat{k}\) is acting at a point \(\vec{r} = 2\hat{i} - 6\hat{j} - 12\hat{k}\). The value of \(\alpha\) for which angular momentum about origin is conserved is :"),
  opts("2", "zero", "1", r"\(-1\)"),
  ["D"],
  p(r"If \(\vec{L}\) = constant then \(\vec{\tau} = 0\)",
    r"so \(\vec{r} \times \vec{F} = 0 \Rightarrow \vec{F}\) should be parallel to \(\vec{r}\) so coefficient should be in same ratio. So \(\frac{\alpha}{2} = \frac{3}{-6} = \frac{6}{-12}\)",
    r"So \(\alpha = -1\)"))

q(164, "Current Electricity",
  p(r"A potentiometer wire of length L and a resistance r are connected in series with a battery of e.m.f. \(E_0\) and a resistance \(r_1\). An unknown e.m.f. E is balanced at a length l of the potentiometer wire. The e.m.f. E will be given by :"),
  opts(r"\(\frac{E_0 r}{(r + r_1)}\cdot\frac{l}{L}\)", r"\(\frac{E_0 l}{L}\)", r"\(\frac{LE_0 r}{(r + r_1)l}\)", r"\(\frac{LE_0 r}{lr_1}\)"),
  ["A"],
  p(r"K = potential gradient = \(\left(\frac{E_0 r}{r + r_1}\right)\frac{1}{L}\)",
    r"so \(E = K\ell = \frac{E_0 r\ell}{(r + r_1)L}\)"))

q(165, "Kinetic Theory",
  p(r"4.0 g of a gas occupies 22.4 litres at NTP. The specific heat capacity of the gas at constant volume is 5.0 JK<sup>-1</sup> mol<sup>-1</sup>. If the speed of sound in this gas at NTP is 952 ms<sup>-1</sup>, then the heat capacity at constant pressure is (Take gas constant R = 8.3 JK<sup>-1</sup> mol<sup>-1</sup>)"),
  opts(r"7.5 JK<sup>-1</sup> mol<sup>-1</sup>", r"7.0 JK<sup>-1</sup> mol<sup>-1</sup>", r"8.5 JK<sup>-1</sup> mol<sup>-1</sup>", r"8.0 JK<sup>-1</sup> mol<sup>-1</sup>"),
  ["D"],
  p("No. of mole of gas = 1 so molar mass = 4 g/mole",
    r"\(V = \sqrt{\frac{\gamma RT}{m}} \Rightarrow 952 \times 952 = \frac{\gamma \times 8.3 \times 273}{4 \times 10^{-3}} \Rightarrow \gamma = 1.6 = \frac{16}{10} = \frac{8}{5}\)",
    r"\(\gamma = \frac{C_P}{C_V} = \frac{8}{5}\) so \(C_P = \frac{8 \times 5}{5} = 8\) JK<sup>-1</sup>mole<sup>-1</sup>"))

at(52)

q(166, "Laws of Motion",
  p(r"Two stones of masses m and 2 m are whirled in horizontal circles the heavier one in radius \(\frac{r}{2}\) and the lighter one in radius r. The tangential speed of lighter stone is n times that of the value of heavier stone when they experience same centripetal forces. The value of n is :"),
  opts("3", "4", "1", "2"),
  ["D"],
  p(r"\(F_c = \frac{mv_1^2}{r} = \frac{2mv_2^2}{(r/2)} = \frac{4mv_2^2}{r}\)",
    r"so \(v_1 = 2v_2\)"))

q(167, "Gravitation",
  p(r"A remote - sensing satellite of earth revolves in a circular orbit at a height of \(0.25 \times 10^6\) m above the surface of earth. If earth's radius is \(6.38 \times 10^6\) m and g = 9.8 ms<sup>-2</sup>, then the orbital speed of the satellite is :"),
  opts(r"8.56 km s<sup>-1</sup>", r"9.13 km s<sup>-1</sup>", r"6.67 km s<sup>-1</sup>", r"7.76 km s<sup>-1</sup>"),
  ["D"],
  p(r"\(V_0 = \sqrt{\frac{GM}{r}} = \sqrt{\frac{GM}{R^2}\cdot\frac{R^2}{r}}\)",
    r"\(= \sqrt{\frac{9.8 \times 6.38 \times 6.38}{6.63 \times 10^6}} = \sqrt{60 \times 10^6}\) m/sec",
    "= 7.76 km/sec"))

q(168, "Waves",
  p("A string is stretched between fixed points separated by 75.0 cm. It is observed to have resonant frequencies of 420 Hz and 315 Hz. There are no other resonant frequencies between these two. The lowest resonant frequency for this string is :"),
  opts("205 Hz", "10.5 Hz", "105 Hz", "155 Hz"),
  ["C"],
  p("Fundamental frequency = highest common factor = 105 Hz"))

at(53)

q(169, "Thermodynamics",
  p(r"The coefficient of performance of a refrigerator is 5 if the temperature inside freezer is \(-20^\circ\)C, temperature of the surroundings to which it rejects heat is"),
  opts(r"41\(^\circ\)C", r"11\(^\circ\)C", r"21\(^\circ\)C", r"31\(^\circ\)C"),
  ["D"],
  p(img(169, 53, (140, 505, 280, 830), "a refrigerator engine taking heat q2 from the cold reservoir at TC and rejecting heat q1 to the hot reservoir at TH"),
    r"\(cop = \frac{q_1}{w} = \frac{q_2}{q_1 - q_2} = \frac{T_C}{T_H - T_C} = 5\)",
    r"\(T_C = 5T_H - 5T_C\), so \(6T_C = 5T_H\)",
    r"\(T_H = \frac{6}{5} \times 253\) K = 303.6 K = 30.6\(^\circ\)C \(\approx\) 31\(^\circ\)C"))

q(170, "Mechanical Properties of Fluids",
  p("Water rises to a height 'h' in capillary tube. If the length of capillary tube above the surface of water is made less than 'h' then :"),
  opts("water rises upto the top of capillary tube and stays there without overflowing",
       "water rises upto a point a little below the top and stays there",
       "water does not rise at all.",
       "Water rises upto the tip of capillary tube and then starts overflowing like fountain."),
  ["A"],
  p("Water will not overflow but will change its radius of curvature."))

at(54)

q(171, "Kinetic Theory",
  p("Two vessels separately contain two ideal gases A and B at the same temperature the pressure of A being twice that of B. Under such conditions, the density of A is found to be 1.5 times the density of B. The ratio of molecular weight of A and B is :"),
  opts(r"\(\frac{3}{4}\)", "2", r"\(\frac{1}{2}\)", r"\(\frac{2}{3}\)"),
  ["A"],
  p(r"\(P_A = \frac{\rho_A M_A}{RT}\), \(P_B = \frac{\rho_B M_B}{RT}\)",
    r"\(\frac{P_A}{P_B} = \frac{\rho_A}{\rho_B}\cdot\frac{M_A}{M_B} \Rightarrow 2 = \frac{3}{2}\cdot\frac{M_A}{M_B}\)",
    r"so, \(\frac{M_A}{M_B} = \frac{3}{4}\)"))

q(172, "Mechanical Properties of Solids",
  p("Two Young's modulus of steel is twice that of brass. Two wires of same length and of same area of cross section, one of steel and another of brass are suspended from the same roof. If we want the lower ends of the wires to be at the same level, then the weights added to the steel and brass wires must be in the ratio of :"),
  opts("2 : 1", "4 : 1", "1 : 1", "1 : 2"),
  ["A"],
  p(img(172, 54, (140, 855, 520, 1080), "a brass wire and a steel wire, each of length l and area A, suspended from the same roof"),
    r"\(Y = \frac{W}{A}\cdot\frac{\ell}{\Delta\ell}\) so \(\Delta\ell = \frac{W\ell}{AY}\)",
    r"\(\Delta e_1 = \Delta e_2 \Rightarrow \frac{w_1\ell}{AY_1} = \frac{w_2\ell}{AY_2}\)",
    r"\(\frac{w_1}{w_2} = \frac{Y_1}{Y_2} = 2\)"))

at(55)

q(173, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p(r"The input signal given to a CE amplifier having a voltage gain of 150 is \(V_i = 2\cos\left(15t + \frac{\pi}{3}\right)\). The corresponding output signal will be :"),
  opts(r"\(75\cos\left(15t + \frac{2\pi}{3}\right)\)", r"\(2\cos\left(15t + \frac{5\pi}{6}\right)\)",
       r"\(300\cos\left(15t + \frac{4\pi}{3}\right)\)", r"\(300\cos\left(15t + \frac{\pi}{3}\right)\)"),
  ["C"],
  p(r"CE amplifier causes phase difference of \(\pi\) (= 180\(^\circ\)) so \(V_{out} = 300\cos\left(15t + \frac{\pi}{3} + \pi\right)\)"))

q(174, "Ray Optics and Optical Instruments",
  p("In an astronomical telescope in normal adjustment a straight black line of length L is drawn on inside part of objective lens. The eye-piece forms a real image of this line. The length of this image is l. The magnification of the telescope is :"),
  opts(r"\(\frac{L}{l} - 1\)", r"\(\frac{L + l}{L - l}\)", r"\(\frac{L}{l}\)", r"\(\frac{L}{l} + 1\)"),
  ["C"],
  p(img(174, 55, (140, 925, 440, 1130), "objective lens with a line of length L drawn on it and the eyepiece separated from it by f0 plus fe"),
    r"Magnification by eyepiece \(m = \frac{f}{f + u}\)",
    r"\(-\frac{l}{L} = \frac{f_e}{f_e + (-(f_0 + f_e))} \Rightarrow \frac{l}{L} = \frac{f_e}{f_0}\)",
    r"m.p. = \(\frac{f_0}{f_e} = \frac{L}{l}\)"))

at(56)

q(175, "Mechanical Properties of Fluids",
  p("The heart of man pumps 5 litres of blood through the arteries per minute at a pressure of 150 mm of mercury. If the density of mercury be \\(13.6 \\times 10^3\\) kg/m<sup>3</sup> and g = 10m/s<sup>2</sup> then the power of heart in watt is :"),
  opts("2.35", "3.0", "1.50", "1.70"),
  ["D"],
  p(r"power = \(\vec{F}\cdot\vec{V} = PAV = \rho g h A V\)",
    r"\(= 13.6 \times 10^3 \times 10 \times 150 \times 10^{-3} \times 5 \times 10^{-3}/60\) watt \(= \frac{102}{60}\) watt = 1.70 watt"))

q(176, "Units and Measurement",
  p(r"If dimensions of critical velocity \(v_c\) of a liquid flowing through a tube are expressed as \([\eta^x\rho^y r^z]\), where \(\eta\), \(\rho\) and r are the coefficient of viscosity of liquid, density of liquid and radius of the tube respectively, then the values of x, y and z are given by :"),
  opts(r"\(-1, -1, 1\)", r"\(-1, -1, -1\)", "1, 1, 1", r"\(1, -1, -1\)"),
  ["D"],
  p(r"\(V_c = \eta^x\rho^y r^z\)",
    r"critical velocity is given by \(V_C = \frac{R\eta}{2\rho r}\)",
    r"so, x = 1, y = \(-1\), z = \(-1\)"))

q(177, "Dual Nature of Radiation and Matter",
  p(r"A photoelectric surface is illuminated successively by monochromatic light of wavelength \(\lambda\) and \(\frac{\lambda}{2}\). If the maximum kinetic energy of the emitted photoelectrons in the second case is 3 times that in the first case, the work function of the surface of the material is : (h = Planck's constant, c = speed of light)"),
  opts(r"\(\frac{hc}{\lambda}\)", r"\(\frac{2hc}{\lambda}\)", r"\(\frac{hc}{3\lambda}\)", r"\(\frac{hc}{2\lambda}\)"),
  ["D"],
  p(r"\(k_1 = \frac{hc}{\lambda} - \psi\)",
    r"\(k_2 = 3k_1 = \frac{2hc}{\lambda} - \psi = \frac{3hc}{\lambda} - 3\psi\)",
    r"so \(2\psi = \frac{hc}{\lambda}\), so \(\psi = \frac{hc}{2\lambda}\)"))

at(57)

q(178, "Mechanical Properties of Fluids",
  p("The cylindrical tube of a spray pump has radius, R, one end of which has n fine holes, each of radius r. If the speed of the liquid in the tube is V, the speed of the ejection of the liquid through the holes is :"),
  opts(r"\(\frac{VR^2}{nr^2}\)", r"\(\frac{VR^2}{n^3r^2}\)", r"\(\frac{V^2R}{nr}\)", r"\(\frac{VR^2}{n^2r^2}\)"),
  ["A"],
  p("Volume inflow rate = volume outflow rate",
    r"\(\pi R^2 V = n\pi r^2 (v) \Rightarrow v = \frac{\pi R^2 V}{n\pi r^2} = \frac{VR^2}{nr^2}\)"))

q(179, "Motion in a Plane",
  p(r"If vectors \(\vec{A} = \cos\omega t\,\hat{i} + \sin\omega t\,\hat{j}\) and \(\vec{B} = \cos\frac{\omega t}{2}\,\hat{i} + \sin\frac{\omega t}{2}\,\hat{j}\) are functions of time, then the value of t at which they are orthogonal to each other is :"),
  opts(r"\(t = \frac{\pi}{2\omega}\)", r"\(t = \frac{\pi}{\omega}\)", "t = 0", r"\(t = \frac{\pi}{4\omega}\)"),
  ["B"],
  p(r"for \(\vec{A}\cdot\vec{B} = 0\)",
    r"\(\vec{A}\cdot\vec{B} = 0 = \cos\omega t\cos\frac{\omega t}{2} + \sin\omega t\sin\frac{\omega t}{2}\)",
    r"\(= \cos\left(\omega t - \frac{\omega t}{2}\right) = \cos\left(\frac{\omega t}{2}\right)\)",
    r"so \(\frac{\omega t}{2} = \frac{\pi}{2} \Rightarrow t = \frac{\pi}{\omega}\)"))

at(58)

q(180, "Moving Charges and Magnetism",
  p(r"A rectangular coil of length 0.12 m and width 0.1 m having 50 turns of wire is suspended vertically in a uniform magnetic field of strength 0.2 Weber/m<sup>2</sup>. The coil carries a current of 2A. If the plane of the coil is inclined at an angle of 30\(^\circ\) with the direction of the field, the torque required to keep the coil in stable equilibrium will be :"),
  opts("0.20 Nm", "0.24 Nm", "0.12 Nm", "0.15 Nm"),
  ["A"],
  p(img(180, 58, (140, 365, 370, 635), "a coil whose plane makes 30 degrees with the field B, so that its magnetic moment M makes 60 degrees with B"),
    r"\(\vec{\tau} = \vec{M} \times \vec{B} = MB\sin 60^\circ = NiAB\sin 60^\circ\)",
    r"\(= 50 \times 2 \times 0.12 \times 0.1 \times 0.2 \times \frac{\sqrt{3}}{2} = 12\sqrt{3} \times 10^{-2}\) Nm \(= 0.20784\) Nm"))

paper.save()
