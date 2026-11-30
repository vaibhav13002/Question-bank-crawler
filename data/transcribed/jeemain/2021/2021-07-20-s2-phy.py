"""20 Jul 2021 Shift 2, Physics (Q1-Q20 single choice, then the ten numerical questions as Q21-Q30), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2021-07-20-s2-phy")
q, img, at = paper.q, paper.img, paper.at

NUM_NOTE = "The paper prints its numerical-value questions as 1-10 again, after the single-choice 1-20; they are numbered 21-30 here so that no two questions share a number."

at(2)

q(1, "Electromagnetic Waves",
  p(r"In an electromagnetic wave the electric field vector and magnetic field vector are given as \(\vec{E} = E_0\hat{i}\) and \(\vec{B} = B_0\hat{k}\) respectively. The direction of propagation of electromagnetic wave is along"),
  opts(r"\((-\hat{j})\)", r"\(\hat{j}\)", r"\((-\hat{k})\)", r"\(\hat{k}\)"),
  ["A"],
  p(r"Direction of EM wave is given by direction of \(\vec{E} \times \vec{B}\).",
    r"Unit vector in direction \(\vec{E} \times \vec{B} \Rightarrow \frac{\vec{E} \times \vec{B}}{|\vec{E} \times \vec{B}|}\)",
    r"\(\Rightarrow \frac{E_0\hat{i} \times B_0\hat{k}}{E_0B_0 \sin 90} = \hat{i} \times \hat{k} = -\hat{j}\)"))

q(2, "Mechanical Properties of Solids",
  p(r"The length of a metal wire is \(l_1\), when the tension in it is \(T_1\) and is \(l_2\) when the tension is \(T_2\). The natural length of the wire is :"),
  opts(r"\(\sqrt{l_1 l_2}\)", r"\(\frac{l_1 + l_2}{2}\)", r"\(\frac{l_1T_2 - l_2T_1}{T_2 - T_1}\)", r"\(\frac{l_1T_2 + l_2T_1}{T_2 + T_1}\)"),
  ["C"],
  p(r"Let initial length of rod be \(l_0\) and Area A.",
    r"As \(\frac{T}{A} = Y\frac{\Delta \ell}{\ell}\)",
    r"So, \(\frac{T_1}{A} = \frac{Y(l_1 - l_0)}{l_0}\) ; \(\frac{T_2}{A} = \frac{Y(l_2 - l_0)}{l_0}\)",
    r"Dividing \(\frac{T_1}{T_2} = \frac{l_1 - l_0}{l_2 - l_0}\) ; \(T_1l_2 - T_1l_0 = T_2l_1 - T_2l_0\) ; \(l_0 = \frac{l_1T_2 - l_2T_1}{T_2 - T_1}\)"))

q(3, "Waves",
  p(r"With what speed should a galaxy move outward, with respect to earth so that the sodium-D line at wavelength 5890 &Aring; is observed at 5896 &Aring; ?"),
  opts("322 km/sec", "296 km/sec", "306 km/sec", "336 km/sec"),
  ["C"],
  p(r"\(\frac{v_{rel}}{C} = \frac{\Delta\lambda}{\lambda}\)",
    r"\(V_{rel} = \frac{6}{5890} \times 3 \times 10^8 \approx 306\) km/s"))

at(3)

q(4, "Work, Energy and Power",
  p("If the Kinetic energy of a moving body becomes four times its initial Kinetic energy, then the percentage change in its momentum will be"),
  opts("400%", "100%", "300%", "200%"),
  ["B"],
  p(r"K.E. \(\Rightarrow K = \frac{P^2}{2m}\)",
    r"\(P \propto \sqrt{K}\)",
    r"\(\frac{P_2}{P_1} = \sqrt{\frac{K_2}{K_1}} \Rightarrow \frac{P_2}{P_1} = \sqrt{\frac{4K}{K}}\)",
    r"\(\Rightarrow \frac{P_2}{P_1} = 2\)",
    r"\(\Rightarrow \frac{P_2 - P_1}{P_1}\% = \left(\frac{P_2}{P_1} - 1\right) \times 100 = (2 - 1) \times 100 = 100\)",
    r"\(\Rightarrow \frac{\Delta P}{P_1}\% = 100\%\)"))

q(5, "Motion in a Plane",
  p(r"Two vectors \(\vec{P}\) and \(\vec{Q}\) have equal magnitudes. If the magnitude of \(\vec{P} + \vec{Q}\) is n times the magnitude of \(\vec{P} - \vec{Q}\), then angle between \(\vec{P}\) and \(\vec{Q}\) is :"),
  opts(r"\(\cos^{-1}\left(\frac{n-1}{n+1}\right)\)", r"\(\sin^{-1}\left(\frac{n-1}{n+1}\right)\)", r"\(\cos^{-1}\left(\frac{n^2-1}{n^2+1}\right)\)", r"\(\sin^{-1}\left(\frac{n^2-1}{n^2+1}\right)\)"),
  ["C"],
  p(r"\(|\vec{P} + \vec{Q}| = n|\vec{P} - \vec{Q}|\)",
    r"\(|\vec{P}|^2 + |\vec{Q}|^2 + 2|\vec{P}||\vec{Q}|\cos\theta = n^2\left(|\vec{P}|^2 + |\vec{Q}|^2 - 2|\vec{P}||\vec{Q}|\cos\theta\right)\)",
    r"\(2 + 2\cos\theta = n^2(2 - 2\cos\theta)\)",
    r"\(\theta = \cos^{-1}\left(\frac{n^2-1}{n^2+1}\right)\)"))

q(6, "Magnetism and Matter",
  p(r"At an angle of 30&deg; to the magnetic meridian, the apparent dip is 45&deg;. Find the true dip :"),
  opts(r"\(\tan^{-1}\frac{\sqrt{3}}{2}\)", r"\(\tan^{-1}\frac{1}{\sqrt{3}}\)", r"\(\tan^{-1}\sqrt{3}\)", r"\(\tan^{-1}\frac{2}{\sqrt{3}}\)"),
  ["A"],
  p(r"\(\tan 45^\circ = \frac{B\sin\phi}{B\cos\phi\cos 30^\circ}\)",
    r"\(\tan\phi = \frac{\sqrt{3}}{2}\)"))

at(4)

q(7, "Nuclei",
  p(r"For a certain radioactive process the graph between ln R and t(sec) is obtained as shown in the figure. Then the value of half-life for the unknown radioactive material is approximately :",
    img(7, 4, (480, 205, 712, 415), "graph of ln R (axis marked 2, 4, 6, 8) against time t in seconds (marked 10 to 60); R is the decay rate; a straight line falls from about 6 at t = 0 to about 0 at t = 40")),
  opts("4.62 sec", "2.62 sec", "9.15 sec", "6.93 sec"),
  ["A"],
  p(r"\(R = R_0e^{-\lambda t}\)",
    r"\(\ln R = \ln R_0 - \lambda t\)",
    r"slope \(= -\lambda = \frac{-6}{40}\) ; \(\lambda = \frac{3}{20}\)",
    r"\(t_{1/2} = \frac{\ln 2}{\lambda} = \frac{\ln 2}{3} \times 20 = \frac{20}{3}\ln 2 = 4.62\) sec"))

q(8, "Magnetism and Matter",
  p(r"The magnetic susceptibility of a material of a rod is 499. Permeability in vacuum is \(4\pi \times 10^{-7}\) H/m. Absolute permeability of the material of the rod is :"),
  opts(r"\(\pi \times 10^{-4}\) H/m", r"\(3\pi \times 10^{-4}\) H/m", r"\(4\pi \times 10^{-4}\) H/m", r"\(2\pi \times 10^{-4}\) H/m"),
  ["D"],
  p(r"\(\mu_r = 1 + \chi = 1 + 499 = 500\)",
    r"Absolute permeability \(= \mu_0 \times \mu_r\)",
    r"\(500 \times 4\pi \times 10^{-7} = 2\pi \times 10^{-4}\) H/m"))

q(9, "Work, Energy and Power",
  p("A body at rest is moved along a horizontal straight line by a machine delivering a constant power. The distance moved by the body in time 't' is proportional to :"),
  opts(r"\(t^{\frac{1}{2}}\)", r"\(t^{\frac{1}{4}}\)", r"\(t^{\frac{3}{2}}\)", r"\(t^{\frac{3}{4}}\)"),
  ["C"],
  p("Energy supplied = Pt in t sec",
    r"\(Pt = \frac{1}{2}mv^2\) ; \(v \propto \sqrt{t}\) ; \(\frac{dS}{dt} = C\sqrt{t}\)",
    r"\(\int_0^S dS = C\int_0^t t^{1/2}dt \Rightarrow S = \frac{2Ct^{3/2}}{3}\)",
    r"\(S \propto t^{3/2}\)"))

at(5)

q(10, "Kinetic Theory",
  p(r"The correct relation between the degrees of freedom f and the ratio of specific heat \(\gamma\) is :"),
  opts(r"\(f = \frac{\gamma + 1}{2}\)", r"\(f = \frac{1}{\gamma + 1}\)", r"\(f = \frac{2}{\gamma + 1}\)", r"\(f = \frac{2}{\gamma - 1}\)"),
  ["D"],
  p(r"\(C_V = \frac{fR}{2}\)",
    r"\(\Rightarrow C_P = \left(\frac{f}{2} + 1\right)R\)",
    r"\(\Rightarrow \gamma = \frac{C_P}{C_V} = 1 + \frac{2}{f}\)",
    r"\(\gamma = 1 + \frac{2}{f}\)",
    r"\(f = \frac{2}{\gamma - 1}\)"))

q(11, "Gravitation",
  p(r"Consider a binary star system of star A and star B with masses \(m_A\) and \(m_B\) revolving in a circular orbit of radii \(r_A\) and \(r_B\), respectively. If \(T_A\) and \(T_B\) are the time period of star A and star B, respectively, then ;"),
  opts(r"\(T_A = T_B\)", r"\(T_A > T_B\) (if \(r_A > r_B\))", r"\(\frac{T_A}{T_B} = \left(\frac{r_A}{r_B}\right)^{\frac{3}{2}}\)", r"\(T_A > T_B\) (if \(m_A > m_B\))"),
  ["A"],
  p("Both the planets will move due to mutual gravitational interaction, thus will have same angular velocity. This will result in same time period."))

q(12, "Dual Nature of Radiation and Matter",
  p(r"An electron having de-Broglie wavelength \(\lambda\) is incident on a target in a X-ray tube. Cut-of wavelength of emitted X-ray is :"),
  opts(r"\(\frac{2m^2c^2\lambda^2}{h^2}\)", r"\(\frac{hc}{mc}\)", "0", r"\(\frac{2mc\lambda^2}{h}\)"),
  ["D"],
  p("De-broglie wavelength",
    r"\(\lambda = \frac{h}{P} \Rightarrow P = \frac{h}{\lambda}\)",
    r"\(\therefore\) Kinetic energy of electron \(\Rightarrow E = \frac{P^2}{2m} = \frac{h^2}{2m\lambda^2}\)",
    "For cut-off wavelength of emitted X-Ray",
    r"\(E = \frac{hc}{\lambda}\)",
    r"\(\Rightarrow \frac{h^2}{2m\lambda^2} = \frac{hc}{\lambda} \Rightarrow \lambda = \frac{2mc\lambda^2}{h}\)"))

at(6)

q(13, "Motion in a Straight Line",
  p(r"A boy reaches the airport and finds that the escalator is not working. He walks up the stationary escalator in time \(t_1\). If he remains stationary on a moving escalator then the escalator takes him up in time \(t_2\). The time taken by him to walk up on the moving escalator will be :"),
  opts(r"\(t_2 - t_1\)", r"\(\frac{t_1t_2}{t_2 - t_1}\)", r"\(\frac{t_1t_2}{t_2 + t_1}\)", r"\(\frac{t_1 + t_2}{2}\)"),
  ["C"],
  p("Suppose length of escalator = L",
    r"Speed of man w.r.t. escalator \(= \frac{L}{t_1}\)",
    r"Speed of escalator \(= \frac{L}{t_2}\)",
    r"Speed of man w.r.t. ground when escalator is moving \(= \frac{L}{t_1} + \frac{L}{t_2}\)",
    r"Time taken by the man to walk on the moving escalator \(= \frac{L}{\frac{L}{t_1} + \frac{L}{t_2}} = \frac{t_1t_2}{t_1 + t_2}\)"))

q(14, "Gravitation",
  p("A satellite is launched into a circular orbit of radius R around earth, while a second satellite is launched into a circular orbit of radius 1.02R. The percentage difference in the time periods of the two satellites is"),
  opts("1.5", "0.7", "3.0", "2.0"),
  ["C"],
  p(r"As \(T \propto R^{3/2}\)",
    r"\(T_1 = kR^{3/2}\)",
    r"\(\frac{\Delta T}{T} = \frac{3}{2} \times \frac{\Delta R}{R} = 3\%\)"))

q(15, "Mechanical Properties of Fluids",
  p("Two small drops of mercury each of radius R coalesce to form a single large drop. The ratio of total surface energy before and after the change is :"),
  opts(r"\(1 : 2^{\frac{1}{3}}\)", r"\(2^{\frac{1}{3}} : 1\)", "2 : 1", "1 : 2"),
  ["B"],
  p(r"\(2 \times \frac{4}{3}\pi R^3 = \frac{4}{3}\pi r^3\)",
    r"\(\frac{R}{r} = \left(\frac{1}{2}\right)^{1/3}\) ...(1)",
    r"Now \(\frac{U_{before}}{U_{after}} = \frac{2 \times S \times 4\pi R^2}{S \times 4\pi r^2} = 2 \times \left(\frac{R}{r}\right)^2 = \frac{2^{1/3}}{1}\)"))

at(7)

q(16, "System of Particles and Rotational Motion",
  p("A body rolls down an inclined plane without slipping. The kinetic energy of rotation is 50% of its translational kinetic energy. The body is :"),
  opts("Hollow cylinder", "Solid sphere", "Solid cylinder", "Ring"),
  ["C"],
  p(r"Given \(\frac{1}{2}I\omega^2 = \frac{1}{2} \times \frac{1}{2}mv^2\)",
    r"as \(v = R\omega\) (pure rolling)",
    r"\(\frac{1}{2}I\omega^2 = \frac{1}{4}mR^2\omega^2\) ; \(I = \frac{1}{2}mR^2\)",
    "Thus, solid cylinder."))

q(17, "Alternating Current",
  p(r"For a series LCR circuit with R = 100 \(\Omega\), L = 0.5 mH and C = 0.1 pF connected across 220 V &ndash; 50 Hz AC supply, the phase angle between current and supplied voltage and the nature of the circuit is :"),
  opts(r"0&deg;, resonance circuit", r"&asymp; 90&deg;, predominantly capacitive circuit", r"0&deg;, resistive circuit", r"&asymp; 90&deg;, predominantly inductive circuit"),
  ["B"],
  p(r"\(\omega = 2\pi f = 100\pi\)",
    r"\(R = 100\omega\), \(X_L = \omega L = \frac{100\pi \times 0.5}{1000} = \frac{\pi}{200}\), \(X_C = \frac{1}{\omega C} \Rightarrow \frac{10^{12}}{100\pi \times 0.1} = \frac{10^{11}}{\pi}\omega\)",
    r"As \(X_C \gg X_L\) &amp; \(X_C \gg R\)",
    r"Then \(\tan\phi = \frac{|X_L - X_C|}{R} \approx \infty\) ; \(\phi = 90^\circ\)"))

q(18, "Units and Measurement",
  p(r"If time (t), velocity (v), and angular momentum (\(\ell\)) are taken as the fundamental units. Then the dimension of mass (m) in terms of t, v, and l is :"),
  opts(r"\([t^{-1}\, v^{-2}\ell^{1}]\)", r"\([t^{-2}\, v^{-1}\ell^{1}]\)", r"\([t^{-1}\, v^{2}\ell^{-1}]\)", r"\([t^{-1}\, v^{1}\ell^{-2}]\)"),
  ["A"],
  p(r"\(M \propto t^x v^y \ell^z\)",
    r"\(M^0L^0T^0 = t^x [LT^{-1}]^y [ML^2T^{-1}]^z\)",
    r"\(M^1L^0T^0 = t^{x-y-z} L^{y+2z} M^z\)",
    "On comparing powers",
    r"\(z = 1\) ...(1)",
    r"\(x - y - z = 0\) ...(2)",
    r"\(y + 2z = 0\) ...(3)",
    r"\(y + 2 \times 1 = 0\)",
    r"\(y = -2\)",
    r"\(x - (-2) - 1 = 0\)",
    r"\(x = -1\) ; \(M \propto t^{-1}v^{-2}\ell^{1}\) ; \([M] \propto [t^{-1}v^{-2}\ell]\)"))

at(8)

q(19, "Oscillations",
  p(r"A particle is making simple harmonic motion along, the X-axis. If at a distances \(x_1\) and \(x_2\) from the mean position the velocities of the particle are \(\upsilon_1\) and \(\upsilon_2\) respectively. The time period of its oscillation is given as :"),
  opts(r"\(T = 2\pi\sqrt{\frac{x_2^2 + x_1^2}{\upsilon_1^2 - \upsilon_2^2}}\)",
       r"\(T = 2\pi\sqrt{\frac{x_2^2 + x_1^2}{\upsilon_1^2 + \upsilon_2^2}}\)",
       r"\(T = 2\pi\sqrt{\frac{x_2^2 - x_1^2}{\upsilon_1^2 + \upsilon_2^2}}\)",
       r"\(T = 2\pi\sqrt{\frac{x_2^2 - x_1^2}{\upsilon_1^2 - \upsilon_2^2}}\)"),
  ["D"],
  p(r"\(v = \omega\sqrt{A^2 - x^2}\)",
    r"\(v_1 = \omega\sqrt{A^2 - x_1^2}\)",
    r"\(v_2 = \omega\sqrt{A^2 - x_2^2}\)",
    r"\(\left(\frac{v_1}{\omega}\right)^2 - \left(\frac{v_2}{\omega}\right)^2 = x_2^2 - x_1^2\)",
    r"\(\omega^2 = \frac{v_1^2 - v_2^2}{x_2^2 - x_1^2}\)",
    r"\(\omega = \sqrt{\frac{v_1^2 - v_2^2}{x_2^2 - x_1^2}}\) ; \(T = 2\pi\sqrt{\frac{x_2^2 - x_1^2}{v_1^2 - v_2^2}}\)"))

q(20, "Kinetic Theory",
  p("Which of the following graphs represent the behaviour of an ideal gas ? Symbols have their usual meaning."),
  opts(img(20, 8, (200, 830, 332, 960), "PV on the vertical axis against T: a straight line falling from the top left to the bottom right"),
       img(20, 8, (418, 830, 545, 960), "PV on the vertical axis against T: a straight line rising from the lower left to the upper right"),
       img(20, 8, (632, 830, 760, 960), "PV on the vertical axis against T: a horizontal straight line"),
       img(20, 8, (848, 830, 968, 960), "PV on the vertical axis against T: a curve falling steeply and then flattening, like a hyperbola")),
  ["B"],
  p(r"\(PV = nRT\)",
    r"\(\Rightarrow PV = CT\)",
    "Therefore, PV v/s T graph is straight line."))

q(21, "System of Particles and Rotational Motion",
  p(r"Two bodies, a ring and a solid cylinder of same material are rolling down without slipping and inclined plane. The radii of the bodies are same. The ratio of velocity of the centre of mass at the bottom of the inclined plane of the ring to that of the cylinder is \(\frac{\sqrt{x}}{2}\). Then, the value of x is ___________ ."),
  [],
  {"value": 3, "tolerance": 0},
  p("If we consider both the bodies have same mass",
    r"\(K.E_{ring} = K.E_{Solid\ cylinder}\)",
    r"\(\frac{1}{2}M_RV_R^2 + \frac{1}{2}I_R\omega_R^2 = \frac{1}{2}M_CV_C^2 + \frac{1}{2}I_C\omega_C^2\) \([I_R = M_RR^2,\ I_C = 1/2\ M_CR^2]\)",
    r"\(2M_RV_R^2 = \frac{3}{2}M_CV_C^2\) [considering \(M_R = M_C\)]",
    r"\(\frac{V_R}{V_C} = \frac{\sqrt{3}}{2}\)"),
  note=NUM_NOTE)

at(9)

q(22, "Laws of Motion",
  p(r"A body of mass 'm' is launched up on a rough inclined plane making an angle of 30&deg; with the horizontal. The coefficient of friction between the body and plane is \(\frac{\sqrt{x}}{5}\) if the time of ascent is half of the time of descent. The value of x is __________ ."),
  [],
  {"value": 3, "tolerance": 0},
  p(r"\(S = \frac{1}{2}a_At_A^2\) .....(1)",
    r"\(S = \frac{1}{2}a_Dt_D^2\) .....(2)",
    "From Equation (1) &amp; (2)",
    r"\(\frac{t_A^2}{t_D^2} = \frac{a_D}{a_A}\)",
    r"\(\Rightarrow \frac{t_A^2}{t_D^2} = \frac{g\sin\theta - \mu g\cos\theta}{g\sin\theta + \mu g\cos\theta} \Rightarrow \frac{t_A}{t_D} = \sqrt{\frac{g\sin\theta - \mu g\cos\theta}{g\sin\theta + \mu g\cos\theta}}\)",
    r"\(\Rightarrow \frac{1}{2} = \sqrt{\frac{1 - \sqrt{3}\mu}{1 + \sqrt{3}\mu}} \Rightarrow 1 + \sqrt{3}\mu = 4 - 4\sqrt{3}\mu \Rightarrow 5\sqrt{3}\mu = 3 \Rightarrow \mu = \frac{\sqrt{3}}{5}\)"),
  note=NUM_NOTE)

q(23, "Current Electricity",
  p(r"In the given figure switches \(S_1\) and \(S_2\) are in open condition. The resistance across ab when the switches \(S_1\) and \(S_2\) are closed is __________ \(\Omega\).",
    img(23, 9, (428, 1070, 765, 1190), "points a and b joined through a rectangular loop: the top branch has resistors 12 ohm, 4 ohm and 6 ohm in series, the bottom branch has 6 ohm, 4 ohm and 12 ohm in series; switch S1 joins the nodes between the first and second resistors of the top and bottom branches, and switch S2 joins the nodes between the second and third resistors")),
  [],
  {"value": 10, "tolerance": 0},
  p(r"The equivalent circuit is three resistances in series between a and b: \(4\ \Omega\), \(2\ \Omega\) and \(4\ \Omega\).",
    r"\(= 10\ \Omega\)"),
  note=NUM_NOTE)

at(10)

q(24, "Alternating Current",
  p(r"A series LCR circuit of R = 5 \(\Omega\), L = 20 mH and C = 0.5 \(\mu\)F is connected across an AC supply of 250 V, having variable frequency. The power dissipated at resonance condition is __________ \(\times 10^2\) W."),
  [],
  {"value": 125, "tolerance": 0},
  p(r"As circuit is in resonance. Thus \(X_L = X_C\)",
    r"\(\therefore\) \(Z = R\) so \(i_{rms} = V/Z = V/R\)",
    r"\(P = i_{rms}^2R\)",
    r"\(P = \frac{V^2}{R} = \frac{250 \times 250}{5} = 12500\) J/s \(= 125 \times 10^2\) W"),
  note=NUM_NOTE)

q(25, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p(r"For the forward biased diode characteristics shown in the figure, the dynamic resistance at \(I_D\) = 3 mA will be __________ \(\Omega\).",
    img(25, 10, (450, 490, 740, 735), "graph of diode current I_D in mA (marks 1 to 8) against voltage V_D in volts (marks 0.1 to 0.9): the current is zero until about 0.6 V and then rises steeply; dotted lines mark 1 mA, 3 mA and 5 mA on the curve, with the 5 mA line meeting the curve at about 0.7 V")),
  [],
  {"value": 25, "tolerance": 0},
  p(r"Dynamic resistance \(= \frac{\Delta V}{\Delta I}\)",
    r"\(\frac{0.75 - 0.65}{(5 - 1) \times 10^{-3}} = 25\)"),
  note=NUM_NOTE)

q(26, "Dual Nature of Radiation and Matter",
  p(r"A certain metallic surface is illuminated with monochromatic radiation of wavelength \(\lambda\). The stopping potential for photoelectric current for this radiation is \(3V_0\). If the same surface is illuminated with a radiation of wavelength \(2\lambda\), the stopping potential is \(V_0\), The threshold wavelength of this surface for photoelectric effect is ______ \(\lambda\)."),
  [],
  {"value": 4, "tolerance": 0},
  p(r"\(KE = h\nu - W\)",
    r"\(eV = \frac{hc}{\lambda} - W\)",
    r"For first case ; \(e(3V_0) = \frac{hc}{\lambda} - W\) ...(i)",
    r"For second case; \(eV_0 = \frac{hc}{2\lambda} - W\) ...(ii)",
    "From equation (i) and (ii)",
    r"\(W = \frac{hc}{4\lambda}\)",
    r"For \(\lambda_{th}\) ; \(W = \frac{hc}{\lambda_{th}}\)",
    r"\(\Rightarrow \frac{hc}{4\lambda} = \frac{hc}{\lambda_{th}} \Rightarrow \lambda_{th} = 4\lambda\)"),
  note=NUM_NOTE)

at(11)

q(27, "System of Particles and Rotational Motion",
  p("A body rotating with an angular speed of 600 rpm is uniformly accelerated to 1800 rpm in 10 sec. The number of rotations made in the process is ________ ."),
  [],
  {"value": 200, "tolerance": 0},
  p(r"\(\omega_0 = 600\) rpm \(= 10\) rps",
    r"\(\omega = 1800\) rpm \(= 30\) rps",
    r"\(\alpha = \frac{30 - 10}{10} = 2\ \mathrm{rps^2}\)",
    r"\(\theta = \omega_0t + \frac{1}{2}\alpha t^2 = 10 \times 10 + \frac{1}{2} \times 2 \times (100) = 200\)"),
  note=NUM_NOTE)

q(28, "Nuclei",
  p(r"A radioactive substance decays to \(\left(\frac{1}{16}\right)^{th}\) of its initial activity in 80 days. The half life of the radioactive substance expressed in days is _______ ."),
  [],
  {"value": 20, "tolerance": 0},
  p(r"\(N_0 \xrightarrow{t_{1/2}} \frac{N_0}{2} \xrightarrow{t_{1/2}} \frac{N}{4} \xrightarrow{t_{1/2}} \frac{N}{8} \xrightarrow{t_{1/2}} \frac{N}{16}\)",
    r"\(4 \times t_{1/2} = 80\) days",
    r"\(t_{1/2} = 20\) days"),
  note=NUM_NOTE)

q(29, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p(r"A zener diode having zener voltage 8 v and power dissipation rating of 0.5 W is connected across a potential divider arranged with maximum potential drop across zener diode is as shown in the diagram. The value of protective resistance \(R_P\) is ____________ \(\Omega\).",
    img(29, 11, (525, 1135, 740, 1320), "a 20 V battery across a potential divider (a variable resistor with a sliding contact); a protective resistance R_p in series with a zener diode (V_z = 8 V) is connected between the top of the divider and its sliding contact")),
  [],
  {"value": 192, "tolerance": 0},
  p(r"\(i = \frac{20}{128 + R_p}\)",
    r"\(12 = \frac{20}{128 + R_p} \times R_p\)",
    r"\(1536 = 8R_p\)",
    r"\(R_p = 192\)"),
  note=NUM_NOTE)

at(12)

q(30, "Thermodynamics",
  p(r"One mole of an ideal gas at 27&deg;C is taken from A to B as shown in the given PV indicator diagram. The work done by the system will be __________ \(\times 10^{-1}\) J. [Given : R = 8.3 J/mole K, ln2 = 0.6931] (Round off to the nearest integer)",
    img(30, 12, (448, 420, 745, 658), "P-V diagram, P in N/m^2 against V in m^3: a falling curve from A(P1, V1) at P = 200, V = 2 to B(P2, V2) at P = 100, V = 4, with dashed guide lines to the axes")),
  [],
  {"value": 17258, "tolerance": 0},
  p(r"\(W = nRT\,\ell n\frac{V_2}{V_1}\)",
    r"\(= 1 \times 8.3 \times 300\ \ell n\,2\)",
    r"\(= 1725.8\) J"),
  note=NUM_NOTE)

paper.save()
