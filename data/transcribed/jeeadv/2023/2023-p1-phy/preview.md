# JEE Advanced 2023 Paper 1 · Physics

17 questions, 1 flagged for review. ✅ marks the correct option. Source: `data/raw/jeeadv/2023/paper1/resonance_physics-v2.pdf`


---

## Q1 · Motion in a Plane · OK · PDF page 3

A slide with a frictionless curved surface, which becomes horizontal at its lower end, is fixed on the terrace of a building of height $3h$ from the ground, as shown in the figure. A spherical ball of mass $m$ is released on the slide from rest at a height $h$ from the top of the terrace. The ball leaves the slide with a velocity $\vec{u}_0 = u_0\hat{x}$ and falls on the ground at a distance $d$ from the building making an angle $\theta$ with the horizontal. It bounces off with a velocity $\vec{v}$ and reaches a maximum height $h_1$. The acceleration due to gravity is $g$ and the coefficient of restitution of the ground is $1/\sqrt{3}$. Which of the following statement(s) is(are) correct?

<img src="images/jeeadv-2023-p1-phy-q1/1.png" alt="a slide on the terrace of a building of height 3h; the ball starts at height h on the curved slide, leaves it with horizontal velocity u0, lands at distance d at angle theta, and bounces to a maximum height h1 with velocity v; x and z axes are marked">

- **(A)** $\vec{u}_0 = \sqrt{2gh}\,\hat{x}$ ✅
- **(B)** $\vec{v} = \sqrt{2gh}\,(\hat{x} - \hat{z})$
- **(C)** $\theta = 60^\circ$ ✅
- **(D)** $d/h_1 = 2\sqrt{3}$ ✅

**Answer:** A, C, D

**Solution:**

From energy conservation: $\frac{1}{2}mu_0^2 = mgh \Rightarrow u_0 = \sqrt{2gh}$. Option (A) is correct.

$v_0$ is the velocity of the ball at the ground before collision.

$\vec{v}_0 = \sqrt{2gh}\,\hat{i} - \sqrt{2g(3h)}\,\hat{k} = \sqrt{2gh}\,(\hat{i} - \sqrt{3}\,\hat{k})$

$\tan\theta = \frac{v_z}{v_x} = \frac{\sqrt{2g(3h)}}{\sqrt{2gh}} = \sqrt{3}$, so $\theta = 60^\circ$. Option (C) is correct.

$\frac{v_z}{(v_0)_z} = \frac{\sqrt{2gh_1}}{\sqrt{2g(3h)}} = \sqrt{\frac{h_1}{3h}} = e = \frac{1}{\sqrt{3}} \Rightarrow h_1 = h$

$d = u_0\sqrt{\frac{2(3h)}{g}} = \sqrt{2gh}\,\sqrt{\frac{2\times 3h}{g}}$, so $d = 2h\sqrt{3}$

$\frac{d}{h_1} = 2\sqrt{3}$. Option (D) is correct.


---

## Q2 · Ray Optics and Optical Instruments · OK · PDF page 4

A plane polarized blue light ray is incident on a prism such that there is no reflection from the surface of the prism. The angle of deviation of the emergent ray is $\delta = 60^\circ$ (see Figure-1). The angle of minimum deviation for red light from the same prism is $\delta_{min} = 30^\circ$ (see Figure-2). The refractive index of the prism material for blue light is $\sqrt{3}$. Which of the following statement(s) is(are) correct?

<img src="images/jeeadv-2023-p1-phy-q2/1.png" alt="Figure-1: plane polarized blue light passes through a prism and is deviated by delta = 60 degrees. Figure-2: plane polarized red light passes through the same prism with minimum deviation delta\_min = 30 degrees, with a faint reflected ray shown">

- **(A)** The blue light is polarized in the plane of incidence. ✅
- **(B)** The angle of the prism is $45^\circ$.
- **(C)** The refractive index of the material of the prism for red light is $\sqrt{2}$. ✅
- **(D)** The angle of refraction for blue light in air at the exit plane of the prism is $60^\circ$. ✅

**Answer:** A, C, D

**Solution:**

For blue light, $\mu = \tan i_p$, so $\sqrt{3} = \tan i_p$ and $i_p = 60^\circ$.

$\delta = i + e - A$, so $60 = 60 + e - A$, giving $e = A$.

$\sin 60^\circ = \sqrt{3}\sin r_1$, so $r_1 = 30^\circ$ and $r_2 = A - 30^\circ$.

$\sqrt{3}\sin(A - 30^\circ) = \sin A$

$\sqrt{3}\left[\sin A\,\frac{\sqrt{3}}{2} - \cos A\,\frac{1}{2}\right] = \sin A$

$\frac{3}{2}\sin A - \frac{\sqrt{3}}{2}\cos A = \sin A$, so $-\frac{\sqrt{3}}{2}\cos A = -\frac{\sin A}{2}$

$\tan A = \sqrt{3}$, so $A = 60^\circ$ and $e = 60^\circ$.

For red light: $\frac{\sin\left(\frac{A + \delta_{min}}{2}\right)}{\sin\frac{A}{2}} = n_R = \frac{\sin\left(\frac{90}{2}\right)}{\sin 30^\circ}$, so $n_R = \sqrt{2}$.


---

## Q3 · Current Electricity · OK · PDF page 6

In a circuit shown in the figure, the capacitor $C$ is initially uncharged and the key $K$ is open. In this condition, a current of 1 A flows through the 1 $\Omega$ resistor. The key is closed at time $t = t_0$. Which of the following statement(s) is(are) correct? [Given: $e^{-1} = 0.36$]

<img src="images/jeeadv-2023-p1-phy-q3/1.png" alt="four parallel branches between two common wires: a 15 V battery with resistor R; a 5 V battery with a 1 ohm resistor; a branch with current I1 and a 3 ohm resistor; and, through key K, a 2 microfarad capacitor in series with a 3 ohm resistor">

- **(A)** The value of the resistance $R$ is $3\ \Omega$. ✅
- **(B)** For $t \lt t_0$, the value of current $I_1$ is 2 A. ✅
- **(C)** At $t = t_0 + 7.2\ \mu$s, the current in the capacitor is 0.6 A. ✅
- **(D)** For $t \to \infty$, the charge on the capacitor is 12 $\mu$C. ✅

**Answer:** A, B, C, D

**Solution:**

<img src="images/jeeadv-2023-p1-phy-q3/2.png" alt="the circuit before the key is closed, with the common node at +6 volt: R carries 3 A, the 1 ohm resistor 1 A and the 3 ohm resistor i1 = 2 A">

$\frac{x - 5}{1} = 1 \Rightarrow x = +6$ volt,

$R = \frac{15 - 6}{3} = 3\ \Omega$

$i_1 = \frac{6 - 0}{3} = 2$ A

After switching on:

<img src="images/jeeadv-2023-p1-phy-q3/3.png" alt="the circuit after the key is closed, reduced to an equivalent source of 6 volt with 3/5 ohm in series with the 2 microfarad capacitor and its 3 ohm resistor">

$\varepsilon_{eq} = \frac{\frac{15}{3} + \frac{5}{1} + \frac{0}{3}}{\frac{1}{3} + \frac{1}{1} + \frac{1}{3}} = 6$ volt

$\frac{1}{r_{eq}} = \frac{1}{3} + \frac{1}{1} + \frac{1}{3} \Rightarrow r_{eq} = \frac{3}{5}\ \Omega$

(D) Steady state charge on the capacitor: $q = CV = (2\ \mu)(6) = 12\ \mu$C

(C) $R_{eq} = \frac{3}{5} + 3 = \frac{18}{5}\ \Omega$, $i_{max} = \frac{\varepsilon_{eq}}{R_{eq}} = \frac{6}{18/5} = \frac{5}{3}$ A

$R_{eq}C = \frac{18}{5}\times 2\ \Omega\,\mu\mathrm{F} = \frac{36}{5}\ \mu$s

$\frac{t}{R_{eq}C} = \frac{7.2}{36/5} = 1$

$i(t) = \frac{\varepsilon_{eq}}{R_{eq}}\,e^{-t/R_{eq}C} = \frac{5}{3}e^{-1} = \frac{5}{3}\times 0.36$, so $i = 0.6$ A


---

## Q4 · System of Particles and Rotational Motion · OK · PDF page 7

A bar of mass $M = 1.00$ kg and length $L = 0.20$ m is lying on a horizontal frictionless surface. One end of the bar is pivoted at a point about which it is free to rotate. A small mass $m = 0.10$ kg is moving on the same horizontal surface with 5.00 ms<sup>&minus;1</sup> speed on a path perpendicular to the bar. It hits the bar at a distance $L/2$ from the pivoted end and returns back on the same path with speed $v$. After this elastic collision, the bar rotates with an angular velocity $\omega$. Which of the following statement is correct?

- **(A)** $\omega = 6.98$ rad s<sup>&minus;1</sup> and $v = 4.30$ ms<sup>&minus;1</sup> ✅
- **(B)** $\omega = 3.75$ rad s<sup>&minus;1</sup> and $v = 4.30$ ms<sup>&minus;1</sup>
- **(C)** $\omega = 3.75$ rad s<sup>&minus;1</sup> and $v = 10.0$ ms<sup>&minus;1</sup>
- **(D)** $\omega = 6.80$ rad s<sup>&minus;1</sup> and $v = 4.10$ ms<sup>&minus;1</sup>

**Answer:** A

**Solution:**

<img src="images/jeeadv-2023-p1-phy-q4/1.png" alt="the bar hinged at H with the small mass m = 0.1 kg moving at 5 m/s before the collision, and the bar rotating with angular velocity omega and the mass returning with speed V after it">

For the (rod + ball) system:

(i) The angular momentum will remain conserved only about the hinge axis. About the hinge axis: $L_i = L_f$

$0 + (0.1)(5)(0.1) = \left(\frac{(1)(0.2)^2}{3}\right)\omega - (0.1)(v)(0.1)$

$\frac{4\omega}{3} - v = 5$ ...(1)

(ii) $e = \frac{\omega(0.1) + v}{5}$ where $e = 1$

$\frac{\omega}{10} + v = 5$ ...(2)

Solving, $\omega = \frac{300}{43} = 6.98$ rad/sec and $v = 4.30$ m/sec.


---

## Q5 · Electrostatic Potential and Capacitance · OK · PDF page 8

A container has a base of 50 cm $\times$ 5 cm and height 50 cm, as shown in the figure. It has two parallel electrically conducting walls each of area 50 cm $\times$ 50 cm. The remaining walls of the container are thin and non-conducting. The container is being filled with a liquid of dielectric constant 3 at a uniform rate of 250 cm<sup>3</sup> s<sup>&minus;1</sup>. What is the value of the capacitance of the container after 10 seconds?

[Given: Permittivity of free space $\epsilon_0 = 9\times 10^{-12}$ C<sup>2</sup>N<sup>&minus;1</sup>m<sup>&minus;2</sup>, the effects of the non-conducting walls on the capacitance are negligible]

<img src="images/jeeadv-2023-p1-phy-q5/1.png" alt="a container 5 cm thick with two parallel conducting walls of 50 cm by 50 cm, partly filled with liquid at the bottom">

- **(A)** 27 pF
- **(B)** 63 pF ✅
- **(C)** 81 pF
- **(D)** 135 pF

**Answer:** B

**Solution:**

Height of water filled at $t = 10$ sec:

$h = \frac{250\times 10}{50\times 5} = 10$ cm

$C = \frac{\epsilon_0}{d}\left[A_1K_1 + A_2K_2\right] = \frac{9\times 10^{-12}}{0.05}\left[0.5\times 0.1\times 3 + 0.5\times 0.4\times 1\right] = 63\times 10^{-12}$ F


---

## Q6 · Thermodynamics · OK · PDF page 8

One mole of an ideal gas expands adiabatically from an initial state ($T_A$, $V_0$) to final state ($T_f$, $5V_0$). Another mole of the same gas expands isothermally from a different initial state ($T_B$, $V_0$) to the same final state ($T_f$, $5V_0$). The ratio of the specific heats at constant pressure and constant volume of this ideal gas is $\gamma$. What is the ratio $T_A/T_B$?

- **(A)** $5^{\gamma - 1}$ ✅
- **(B)** $5^{1 - \gamma}$
- **(C)** $5^{\gamma}$
- **(D)** $5^{1 + \gamma}$

**Answer:** A

**Solution:**

<img src="images/jeeadv-2023-p1-phy-q6/1.png" alt="a temperature against volume graph: the adiabatic curve falls from TA at V0 to the final state at 5V0, and the isothermal at TB runs horizontally to the same final state">

$T_A V_0^{\gamma - 1} = T_B (5V_0)^{\gamma - 1}$

$T_A = 5^{\gamma - 1}\,T_B$

$T_A/T_B = 5^{\gamma - 1}$


---

## Q7 · Gravitation · OK · PDF page 9

Two satellites P and Q are moving in different circular orbits around the Earth (radius $R$). The heights of P and Q from the Earth surface are $h_P$ and $h_Q$, respectively, where $h_P = R/3$. The accelerations of P and Q due to Earth's gravity are $g_P$ and $g_Q$, respectively. If $g_P/g_Q = 36/25$, what is the value of $h_Q$?

- **(A)** $3R/5$ ✅
- **(B)** $R/6$
- **(C)** $6R/5$
- **(D)** $5R/6$

**Answer:** A

**Solution:**

$\frac{g_P}{g_Q} = \frac{GM/r_P^2}{GM/r_Q^2} = \frac{36}{25}$

$\frac{r_Q}{r_P} = \frac{6}{5} \Rightarrow r_Q = \left(\frac{6}{5}\right)\left(\frac{4R}{3}\right) = \frac{8R}{5}$  $\left(r_P = h_P + R = \frac{4R}{3}\right)$

$h_Q = \frac{8R}{5} - R = \frac{3R}{5}$


---

## Q8 · Atoms · OK · PDF page 9

A Hydrogen-like atom has atomic number $Z$. Photons emitted in the electronic transitions from level $n = 4$ to level $n = 3$ in these atoms are used to perform photoelectric effect experiment on a target metal. The maximum kinetic energy of the photoelectrons generated is 1.95 eV. If the photoelectric threshold wavelength for the target metal is 310 nm, the value of $Z$ is \_\_\_\_.

[Given: $hc = 1240$ eV-nm and $Rhc = 13.6$ eV, where $R$ is the Rydberg constant, $h$ is the Planck's constant and $c$ is the speed of light in vacuum]


**Answer:** 3 (± 0)

**Solution:**

$\Psi = \frac{hc}{\lambda_{th}} = \frac{1240}{310} = 4$ eV

$KE_{max} = h\upsilon - \Psi$

$1.95 = h\upsilon - 4 \Rightarrow h\upsilon = 5.95$ eV

Energy of photon emitted due to electron transition: $\Delta E = 13.6\,\mathrm{eV}\,Z^2\left(\frac{1}{n_1^2} - \frac{1}{n_2^2}\right)$

$5.95\,\mathrm{eV} = 13.6\,\mathrm{eV}\,(Z)^2\left(\frac{1}{(3)^2} - \frac{1}{(4)^2}\right)$

$Z = 3$


---

## Q9 · Ray Optics and Optical Instruments · NEEDS_REVIEW · PDF page 10

An optical arrangement consists of two concave mirrors $M_1$ and $M_2$, and a convex lens $L$ with a common principal axis, as shown in the figure. The focal length of $L$ is 10 cm. The radii of curvature of $M_1$ and $M_2$ are 20 cm and 24 cm, respectively. The distance between $L$ and $M_2$ is 20 cm. A point object S is placed at the mid-point between $L$ and $M_2$ on the axis. When the distance between $L$ and $M_1$ is $n/7$ cm, one of the images coincides with S. The value of $n$ is \_\_\_\_.

<img src="images/jeeadv-2023-p1-phy-q9/1.png" alt="concave mirror M1, convex lens L and concave mirror M2 on a common axis; the point object S lies on the axis midway between L and M2, which are 20 cm apart">


**Answer:** 150 (± 0)

> ⚠️ The official final key accepts three values (80, 150 or 220). GradeGo's numeric type holds one value, so 150 (Resonance's first case) is stored. Decide how to handle the alternatives: keep 150, or mark the question bonus-like / drop it.

**Solution:**

Case-I

<img src="images/jeeadv-2023-p1-phy-q9/2.png" alt="the lens L and the mirrors M1 and M2 with the images I1 to I5 marked on the axis; M2 has focal length 12 cm and the lens 10 cm">

1st image. Consider refraction on $M_1$:

$\frac{1}{V} + \frac{1}{-10} = \frac{1}{-12} \Rightarrow V = 60$

2nd image. Consider refraction from L:

$\frac{1}{V} - \frac{1}{-80} = \frac{1}{10} \Rightarrow V = \frac{80}{7}$

It is at the focus of $M_2$, so $\frac{80}{7} + 10 = \frac{n}{7}$

$n = 150$. Another possible cases, 80 and 220, are also correct.


---

## Q10 · Experimental Skills · OK · PDF page 11

In an experiment for determination of the focal length of a thin convex lens, the distance of the object from the lens is $10 \pm 0.1$ cm and the distance of its real image from the lens is $20 \pm 0.2$ cm. The error in the determination of focal length of the lens is $n$ %. The value of $n$ is \_\_\_\_.


**Answer:** 1 (± 0)

**Solution:**

$\frac{1}{V} - \frac{1}{U} = \frac{1}{f}$

$\frac{1}{20} - \frac{1}{-10} = \frac{1}{f} \Rightarrow f = \frac{20}{3}$

$\frac{df}{f^2} = \pm\left[\frac{dv}{V^2} + \frac{du}{U^2}\right] \Rightarrow \frac{df}{f} = \pm f\left[\frac{0.2}{20^2} + \frac{0.1}{10^2}\right]$

$\frac{df}{f} = \pm\frac{20}{3}\left[\frac{0.2 + 0.4}{400}\right] \Rightarrow \frac{df}{f} = \pm\frac{20}{3}\left[\frac{0.6}{400}\right]$

$\frac{df}{f}\times 100 = \pm\frac{20}{3}\left[\frac{0.6}{400}\right]\times 100\% = 1\%$


---

## Q11 · Thermodynamics · OK · PDF page 11

A closed container contains a homogeneous mixture of two moles of an ideal monatomic gas ($\gamma = 5/3$) and one mole of an ideal diatomic gas ($\gamma = 7/5$). Here, $\gamma$ is the ratio of the specific heats at constant pressure and constant volume of an ideal gas. The gas mixture does a work of 66 Joule when heated at constant pressure. The change in its internal energy is \_\_\_\_ Joule.


**Answer:** 121 (± 0)

**Solution:**

$n_1 = 2$, $n_2 = 1$

$C_{P_1} = \frac{5}{2}R$, $C_{P_2} = \frac{7}{2}R$, $C_{V_1} = \frac{3}{2}R$, $C_{V_2} = \frac{5}{2}R$

For the mixture of gases:

$\gamma = \frac{n_1 C_{P_1} + n_2 C_{P_2}}{n_1 C_{V_1} + n_2 C_{V_2}} = \frac{2\times\frac{5}{2}R + 1\times\frac{7}{2}R}{2\times\frac{3}{2}R + 1\times\frac{5}{2}R} = \frac{17}{11}$

As the gas is heated at constant pressure: $W = nR\Delta T$, $\Delta U = nC_V\Delta T$, $Q = nC_P\Delta T$

Now, $\frac{\Delta U}{W} = \frac{\Delta U}{Q - \Delta U} = \frac{1}{\frac{Q}{\Delta U} - 1}$ as $Q = \Delta U + W$

$\frac{\Delta U}{W} = \frac{1}{\frac{C_P}{C_V} - 1} = \frac{1}{\gamma - 1}$; $\frac{\Delta U}{W} = \frac{1}{\frac{17}{11} - 1}$; $\frac{\Delta U}{66} = \frac{11}{6}$; $\Delta U = 121$ J


---

## Q12 · Motion in a Straight Line · OK · PDF page 12

A person of height 1.6 m is walking away from a lamp post of height 4 m along a straight path on the flat ground. The lamp post and the person are always perpendicular to the ground. If the speed of the person is 60 cm s<sup>&minus;1</sup>, the speed of the tip of the person's shadow on the ground with respect to the person is \_\_\_\_ cm s<sup>&minus;1</sup>.


**Answer:** 40 (± 0)

**Solution:**

<img src="images/jeeadv-2023-p1-phy-q12/1.png" alt="a lamp post of height 4 m and a person of height 1.6 m walking away at 60 cm/s; x1 is the distance from the post to the person and x2 the distance from the person to the tip of the shadow">

$\frac{x_1 + x_2}{x_2} = \frac{4}{1.6} = \frac{5}{2} \Rightarrow x_2 = \frac{2}{3}x_1$

$\frac{dx_2}{dt} = \frac{2}{3}\frac{dx_1}{dt}$ where $\frac{dx_1}{dt} = 60$ cm/sec

$\frac{dx_2}{dt} = \left(\frac{2}{3}\right)(60) = 40$ cm/sec


---

## Q13 · Oscillations · OK · PDF page 12

Two point-like objects of masses 20 gm and 30 gm are fixed at the two ends of a rigid massless rod of length 10 cm. This system is suspended vertically from a rigid ceiling using a thin wire attached to its center of mass, as shown in the figure. The resulting torsional pendulum undergoes small oscillations. The torsional constant of the wire is $1.2\times 10^{-8}$ N m rad<sup>&minus;1</sup>. The angular frequency of the oscillations in $n\times 10^{-3}$ rad s<sup>&minus;1</sup>. The value of $n$ is \_\_\_\_.

<img src="images/jeeadv-2023-p1-phy-q13/1.png" alt="a horizontal rod with a 30 gm mass at the left end and a 20 gm mass at the right end, hung from the ceiling by a vertical wire at its centre of mass; a double arrow shows the twisting oscillation and g points down">


**Answer:** 10 (± 0)

**Solution:**

$m_{eq} = \frac{m_1 m_2}{m_1 + m_2} = \frac{(20)(30)}{20 + 30} = 12$ gm $= 12\times 10^{-3}$ kg

$I_{cm} = m_{eq}r^2 = (12\times 10^{-3})(0.1)^2 = 12\times 10^{-5}$ kg.m<sup>2</sup>

$T = 2\pi\sqrt{\frac{I_{cm}}{C}} = \frac{2\pi}{\omega_n} \Rightarrow \omega_n = \sqrt{\frac{C}{I_{cm}}} = \sqrt{\frac{1.2\times 10^{-8}}{12\times 10^{-5}}}$

$\omega_n = 10\times 10^{-3}$ rad/sec $= n\times 10^{-3}$ rad/sec $\Rightarrow n = 10$


---

## Q14 · Nuclei · OK · PDF page 13

List-I shows different radioactive decay processes and List-II provides possible emitted particles. Match each entry in List-I with an appropriate entry from List-II, and choose the correct option.

<b>List-I</b>

(P) ${}^{238}_{92}U \to {}^{234}_{91}Pa$

(Q) ${}^{214}_{82}Pb \to {}^{210}_{82}Pb$

(R) ${}^{210}_{81}Tl \to {}^{206}_{82}Pb$

(S) ${}^{228}_{91}Pa \to {}^{224}_{88}Ra$

<b>List-II</b>

(1) one $\alpha$ particle and one $\beta^+$ particle

(2) three $\beta^-$ particles and one $\alpha$ particle

(3) two $\beta^-$ particles and one $\alpha$ particle

(4) one $\alpha$ particle and one $\beta^-$ particle

(5) one $\alpha$ particle and two $\beta^+$ particles

- **(A)** $P \to 4, Q \to 3, R \to 2, S \to 1$ ✅
- **(B)** $P \to 4, Q \to 1, R \to 2, S \to 5$
- **(C)** $P \to 5, Q \to 3, R \to 1, S \to 4$
- **(D)** $P \to 5, Q \to 1, R \to 3, S \to 2$

**Answer:** A

**Solution:**

(P) ${}^{238}_{92}U \to {}^{234}_{91}Pa + n_1\,{}^{4}_{2}He + n_2\,{}^{0}_{-1}e$

$238 = 234 + 4n_1 \Rightarrow n_1 = 1$; $92 = 91 + 2n_1 - n_2 \Rightarrow n_2 = 1$

(Q) ${}^{214}_{82}Pb \to {}^{210}_{82}Pb + n_1\,{}^{4}_{2}He + n_2\,{}^{0}_{-1}e$

$214 = 210 + 4n_1 \Rightarrow n_1 = 1$; $82 = 82 + 2n_1 - n_2 \Rightarrow n_2 = 2$

(R) ${}^{210}_{81}Tl \to {}^{206}_{82}Pb + n_1\,{}^{4}_{2}He + n_2\,{}^{0}_{-1}e$

$210 = 206 + 4n_1 \Rightarrow n_1 = 1$; $81 = 82 + 2n_1 - n_2 \Rightarrow n_2 = 3$

(S) ${}^{228}_{91}Pa \to {}^{224}_{88}Ra + n_1\,{}^{4}_{2}He + n_2\,{}^{0}_{-1}e$

$228 = 224 + 4n_1 \Rightarrow n_1 = 1$; $91 = 88 + 2n_1 - n_2 \Rightarrow n_2 = -1$


---

## Q15 · Thermal Properties of Matter · OK · PDF page 14

Match the temperature of a black body given in List-I with an appropriate statement in List-II, and choose the correct option. [Given: Wien's constant as $2.9\times 10^{-3}$ m-K and $\frac{hc}{e} = 1.24\times 10^{-6}$ V-m]

<b>List-I</b>

(P) 2000 K

(Q) 3000 K

(R) 5000 K

(S) 10000 K

<b>List-II</b>

(1) The radiation at peak wavelength can lead to emission of photoelectrons from a metal of work function 4 eV.

(2) The radiation at peak wavelength is visible to human eye.

(3) The radiation at peak emission wavelength will result in the widest central maximum of a single slit diffraction.

(4) The power emitted per unit area is 1/16 of that emitted by a blackbody at temperature 6000 K.

(5) The radiation at peak emission wavelength can be used to image human bones.

- **(A)** $P \to 3, Q \to 5, R \to 2, S \to 3$
- **(B)** $P \to 3, Q \to 2, R \to 4, S \to 1$
- **(C)** $P \to 3, Q \to 4, R \to 2, S \to 1$ ✅
- **(D)** $P \to 1, Q \to 2, R \to 5, S \to 3$

**Answer:** C

**Solution:**

$\lambda T = b$, so $\lambda = \frac{b}{T}$

$E = \frac{hc}{\lambda} = \frac{hcT}{b}$

$E = \left(\frac{hc}{eb}\right)\times T$ eV

$E = \frac{1.24\times 10^{-6}}{2.9\times 10^{-3}}\times T$ eV

$E = (0.428\times 10^{-3}\times T)$ eV

(P) $T = 2000$ K $\Rightarrow E = 0.856$ eV

(Q) $T = 3000$ K $\Rightarrow E = 1.284$ eV

(R) $T = 5000$ K $\Rightarrow E = 2.14$ eV

(S) $T = 10000$ K $\Rightarrow E = 4.28$ eV


---

## Q16 · Alternating Current · OK · PDF page 15

A series LCR circuit is connected to a $45\sin(\omega t)$ Volt source. The resonant angular frequency of the circuit is $10^5$ rad s<sup>&minus;1</sup> and current amplitude at resonance is $I_0$. When the angular frequency of the source is $\omega = 8\times 10^4$ rad s<sup>&minus;1</sup>, the current amplitude in the circuit is $0.05I_0$. If $L = 50$ mH, match each entry in List-I with an appropriate value from List-II and choose the correct option.

<b>List-I</b>

(P) $I_0$ in mA

(Q) The quality factor of the circuit

(R) The bandwidth of the circuit in rad s<sup>&minus;1</sup>

(S) The peak power dissipated at resonance in Watt

<b>List-II</b>

(1) 44.4

(2) 18

(3) 400

(4) 2250

(5) 500

- **(A)** $P \to 2, Q \to 3, R \to 5, S \to 1$
- **(B)** $P \to 3, Q \to 1, R \to 4, S \to 2$ ✅
- **(C)** $P \to 4, Q \to 5, R \to 3, S \to 1$
- **(D)** $P \to 4, Q \to 2, R \to 1, S \to 5$

**Answer:** B

**Solution:**

$E = 45\sin(\omega t)$

$\omega_r L = \frac{1}{\omega_r C}$, so $\omega_r^2 = \frac{1}{LC}$

$(10^5)^2 = \frac{1}{50\times 10^{-3}\times C}$, so $10^{10} = \frac{1}{5\times 10^{-2}C} \Rightarrow C = 2\times 10^{-9}$ F

At $\omega = 8\times 10^4$ rad/s: $X_L = \omega L = 8\times 10^4\times 50\times 10^{-3} = 4000\ \Omega$

$X_C = \frac{1}{\omega C} = \frac{1}{8\times 10^4\times 2\times 10^{-9}} = 6250\ \Omega$

$X = X_C - X_L = 2250\ \Omega$

Also $0.05I_0 = \frac{45}{Z}$, so $0.05\times\frac{45}{R} = \frac{45}{Z}$, giving $Z = \frac{R}{0.05}$

$\sqrt{R^2 + X^2} = 20R$, so $R^2 + X^2 = 400R^2 \Rightarrow R = 112.6\ \Omega$ (as $X = 2250\ \Omega$)

(P) $I_0 = \frac{45}{112.6}$ A $= \frac{45\times 1000}{112.6}$ mA $\approx 400$ mA

(Q) $Q_{factor} = \frac{\omega_r\times L}{R} = \frac{10^5\times 50\times 10^{-3}}{112.6} = 44.4$

(R) Bandwidth $= R/L = 2250$ rad/s

(S) Peak power at resonance $= \frac{(45)^2}{R} = \frac{(45)^2}{112.6} \approx 18$ W


---

## Q17 · Electromagnetic Induction · OK · PDF page 16

A thin conducting rod MN of mass 20 gm, length 25 cm and resistance 10 $\Omega$ is held on frictionless, long, perfectly conducting vertical rails as shown in the figure. There is a uniform magnetic field $B_0 = 4$ T directed perpendicular to the plane of the rod-rail arrangement. The rod is released from rest at time $t = 0$ and it moves down along the rails. Assume air drag is negligible. Match each quantity in List-I with an appropriate value from List-II, and choose the correct option.

[Given: The acceleration due to gravity $g = 10$ m s<sup>&minus;2</sup> and $e^{-1} = 0.4$]

<img src="images/jeeadv-2023-p1-phy-q17/1.png" alt="a horizontal rod MN of length 25 cm resting on two vertical rails, in a uniform magnetic field B0 pointing out of the page; g points down">

<b>List-I</b>

(P) At $t = 0.2$ s, the magnitude of the induced emf in Volt

(Q) At $t = 0.2$ s, the magnitude of the magnetic force in Newton

(R) At $t = 0.2$ s, the power dissipated as heat in Watt

(S) The magnitude of terminal velocity of the rod in m s<sup>&minus;1</sup>

<b>List-II</b>

(1) 0.07

(2) 0.14

(3) 1.20

(4) 0.12

(5) 2.00

- **(A)** $P \to 5, Q \to 2, R \to 3, S \to 1$
- **(B)** $P \to 3, Q \to 1, R \to 4, S \to 5$
- **(C)** $P \to 4, Q \to 3, R \to 1, S \to 2$
- **(D)** $P \to 3, Q \to 4, R \to 2, S \to 5$ ✅

**Answer:** D

**Solution:**

<img src="images/jeeadv-2023-p1-phy-q17/2.png" alt="the rod on the rails at t = 0 with u = 0, the rod moving down with induced current i, the forces on the rod (i l B up, mg down) and the equivalent circuit with emf E = Bvl and resistance R">

$B = 4$ T, $m = 20$ gm, $R = 10\ \Omega$, $\ell = 25$ cm

$mg - i\ell B = m\frac{dv}{dt}$ and $Bv\ell = iR$

$mg - \left(\frac{Bv\ell}{R}\right)B\ell = m\frac{dv}{dt}$

$\frac{mgR}{B^2\ell^2} - v = \frac{mR}{B^2\ell^2}\frac{dv}{dt}$

$\frac{B^2\ell^2}{mR} = \frac{1}{20\times 10^{-3}\times 10} = 5$; $\frac{mgR}{B^2\ell^2} = \frac{20\times 10^{-3}\times 10\times 10}{4\times 4\times\frac{1}{4}\times\frac{1}{4}} = 2$

$\frac{B^2\ell^2}{mR}\int_0^t dt = \int_0^v \frac{dv}{\frac{mgR}{B^2\ell^2} - v}$

$5t = -\ln\left[\frac{2 - v}{2}\right]$, so $v = 2\left[1 - e^{-5t}\right]$

For $t = 0.2$ s: $v = 2(1 - e^{-1}) = 2(1 - 0.4) = 1.2$ m s<sup>&minus;1</sup>

$E = Bv\ell = 4\times 1.2\times\frac{1}{4} = 1.2$ V

$i = \frac{Bv\ell}{R} = \frac{1.2}{10} = 0.12$ A

$F = i\ell B = 0.12\times\frac{1}{4}\times 4 = 0.12$ N (the net force is $mg - i\ell B = 20\times 10^{-3}\times 10 - 0.12 = 0.08$ N)

$P = i^2R = 0.12\times 0.12\times 10 = 0.144$ W

Terminal velocity $v = 2$ m s<sup>&minus;1</sup> for $t = \infty$.
