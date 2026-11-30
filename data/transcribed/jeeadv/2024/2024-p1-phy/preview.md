# JEE Advanced 2024 Paper 1 · Physics

17 questions, 0 flagged for review. ✅ marks the correct option. Source: `data/raw/jeeadv/2024/paper1/resonance_physics.pdf`


---

## Q1 · Units and Measurement · OK · PDF page 3

A dimensionless quantity is constructed in terms of electronic charge e, permittivity of free space $\varepsilon_0$, Planck's constant h, and speed of light c. If the dimensionless quantity is written as $e^{\alpha}\varepsilon_0^{\beta}h^{\gamma}c^{\delta}$ and n is a non-zero integer, then $(\alpha, \beta, \gamma, \delta)$ is given by

- **(A)** $(2n, -n, -n, -n)$ ✅
- **(B)** $(n, -n, -2n, -n)$
- **(C)** $(n, -n, -n, -2n)$
- **(D)** $(2n, -n, -2n, -2n)$

**Answer:** A

**Solution:**

$e^{\alpha}\varepsilon_0^{\beta}h^{\gamma}c^{\delta}$

$[TA]^{\alpha}\,[M^{-1}L^{-3}T^{4}A^{2}]^{\beta} \times [ML^{2}T^{-1}]^{\gamma}\,[LT^{-1}]^{\delta} = 0$

$M^{-\beta+\gamma}\,L^{-3\beta+2\gamma+\delta}\,T^{\alpha+4\beta-\gamma-\delta} = 0$

$-\beta + \gamma = 0$

$-3\beta + 2\gamma + \delta = 0$

$\alpha + 4\beta - \gamma - \delta = 0$

$\alpha + 2\gamma = 0$

$\gamma = -\dfrac{\alpha}{2}$


---

## Q2 · Moving Charges and Magnetism · OK · PDF page 4

An infinitely long wire, located on the z-axis, carries a current I along the +z-direction and produces the magnetic field $\vec{B}$. The magnitude of the line integral $\int \vec{B}\cdot d\vec{l}$ along a straight line from the point $(-\sqrt{3}\,a, a, 0)$ to $(a, a, 0)$ is given by

[$\mu_0$ is the magnetic permeability of free space.]

- **(A)** $7\mu_0 I/24$ ✅
- **(B)** $7\mu_0 I/12$
- **(C)** $\mu_0 I/8$
- **(D)** $\mu_0 I/6$

**Answer:** A

**Solution:**

<img src="images/jeeadv-2024-p1-phy-q2/1.png" alt="the straight line at y = a from x = -sqrt(3) a to x = a, with a small element dx at distance x, the field dB at angle theta, and the current i along the z-axis through the origin">

$\oint \vec{B}\cdot d\vec{\ell} = B\cos\theta \times d\ell$

$= \displaystyle\int_{-\sqrt{3}a}^{+a} \frac{\mu_0 i}{2\pi}\,\frac{1}{\sqrt{a^2+x^2}} \times \frac{a}{\sqrt{a^2+x^2}} \times dx$

$= \dfrac{\mu_0 i a}{2\pi}\displaystyle\int_{-\sqrt{3}a}^{a} \frac{dx}{a^2+x^2}$

$= \dfrac{\mu_0 i\,a}{2\pi}\left[\dfrac{1}{a}\tan^{-1}\!\left(\dfrac{x}{a}\right)\right]_{-\sqrt{3}a}^{a}$

$= \dfrac{\mu_0 i}{2\pi}\left[\dfrac{\pi}{4} + \dfrac{\pi}{3}\right]$

$= \dfrac{\mu_0 i}{2\pi} \times \dfrac{7\pi}{12} = \dfrac{7\mu_0 i}{24}$


---

## Q3 · Electric Charges and Fields · OK · PDF page 4

Two beads, each with charge q and mass m, are on a horizontal, frictionless, non-conducting, circular hoop of radius R. One of the beads is glued to the hoop at some point, while the other one performs small oscillations about its equilibrium position along the hoop. The square of the angular frequency of the small oscillations is given by

[$\varepsilon_0$ is the permittivity of free space.]

- **(A)** $q^2/(4\pi\varepsilon_0 R^3 m)$
- **(B)** $q^2/(32\pi\varepsilon_0 R^3 m)$ ✅
- **(C)** $q^2/(8\pi\varepsilon_0 R^3 m)$
- **(D)** $q^2/(16\pi\varepsilon_0 R^3 m)$

**Answer:** B

**Solution:**

<img src="images/jeeadv-2024-p1-phy-q3/1.png" alt="a circular hoop with the fixed bead on the left; the moving bead at angle 2 theta from the diameter, with the force F resolved into F cos theta and F sin theta">

$F_R = -F\sin\theta$

$= -\dfrac{kq^2}{4R^2} \times \theta$

$a = \dfrac{-q^2}{4 \times 4\pi\varepsilon_0 R^2 m} \times \dfrac{x}{2R}$

$a = -\left(\dfrac{q^2}{32\pi\varepsilon_0 R^3 m}\right)x$

$\omega^2 = \dfrac{q^2}{32\pi\varepsilon_0 R^3 m}$


---

## Q4 · Oscillations · OK · PDF page 4

A block of mass 5 kg moves along the x-direction subject to the force F = ($-20x + 10$) N, with the value of x in metre. At time t = 0 s, it is at rest at position x = 1 m. The position and momentum of the block at $t = (\pi/4)$ s are

- **(A)** $-0.5$ m, 5 kg m/s
- **(B)** 0.5 m, 0 kg m/s
- **(C)** 0.5 m, $-5$ kg m/s ✅
- **(D)** $-1$ m, 5 kg m/s

**Answer:** C

**Solution:**

$F = -20x + 10$

$a = -4x + 2$

$a = 0 \Rightarrow x = 0.5$ (mean position)

$a = -4(x - 0.5)$

$\omega^2 = 4$, $\omega = 2$

$x = 0.5 + 0.5\cos\omega t = 0.5 + 0.5\cos(2t)$

At $t = \dfrac{\pi}{4}$: $x = 0.5 + 0.5 \times 0 = 0.5$

$v = -0.5 \times 2\sin(2t)$ and $p = -5\sin(2t)$

At $t = \dfrac{\pi}{4}$, $p = -5$


---

## Q5 · System of Particles and Rotational Motion · OK · PDF page 6

A particle of mass m is moving in a circular orbit under the influence of the central force $F(r) = -kr$, corresponding to the potential energy $V(r) = kr^2/2$, where k is a positive force constant and r is the radial distance from the origin. According to the Bohr's quantization rule, the angular momentum of the particle is given by $L = n\hbar$, where $\hbar = h/(2\pi)$, h is the Planck's constant, and n a positive integer. If v and E are the speed and total energy of the particle, respectively, then which of the following expression(s) is(are) correct?

- **(A)** $r^2 = n\hbar\sqrt{\dfrac{1}{mk}}$ ✅
- **(B)** $v^2 = n\hbar\sqrt{\dfrac{k}{m^3}}$ ✅
- **(C)** $\dfrac{L}{mr^2} = \sqrt{\dfrac{k}{m}}$ ✅
- **(D)** $E = \dfrac{n\hbar}{2}\sqrt{\dfrac{k}{m}}$

**Answer:** A, B, C

**Solution:**

$F = -k\,r$

$U = \dfrac{kr^2}{2}$

$\dfrac{mv^2}{r} = k\,r \Rightarrow \dfrac{mv^2}{r^2} = k$

$mvr = n\hbar$

$\dfrac{(m\,v\,r)^2}{mv^2/r^2} = \dfrac{(n\hbar)^2}{k}$

$m\,r^4 = \dfrac{n^2\hbar^2}{k}$

$r^4 = \dfrac{n^2\hbar^2}{mk}$

$r^2 = n\hbar\sqrt{\dfrac{1}{mk}}$

$v^2 = \dfrac{k\,r^2}{m} = \dfrac{k}{m} \times n\hbar\sqrt{\dfrac{1}{mk}}$

$v^2 = n\hbar\sqrt{\dfrac{k}{m^3}}$

$L = mvr$

$\dfrac{L}{mr^2} = \dfrac{mvr}{mr^2} = \dfrac{v}{r} = \sqrt{\dfrac{v^2}{r^2}} = \sqrt{\dfrac{k}{m}}$

$E = K + U = \dfrac{1}{2}mv^2 + \dfrac{kr^2}{2} = n\hbar\sqrt{\dfrac{k}{m}}$


---

## Q6 · Waves · OK · PDF page 8

Two uniform strings of mass per unit length $\mu$ and $4\mu$, and length L and 2L, respectively, are joined at point O, and tied at two fixed ends P and Q, as shown in the figure. The strings are under a uniform tension T. If we define the frequency $\nu_0 = \dfrac{1}{2L}\sqrt{\dfrac{T}{\mu}}$, which of the following statement(s) is(are) correct?

<img src="images/jeeadv-2024-p1-phy-q6/1.png" alt="a composite string fixed at P and Q: the left part PO of length L and mass per unit length mu, the thicker right part OQ of length 2L and mass per unit length 4 mu">

- **(A)** With a node at O, the minimum frequency of vibration of the composite string is $\nu_0$. ✅
- **(B)** With an antinode at O, the minimum frequency of vibration of the composite string is $2\nu_0$.
- **(C)** When the composite string vibrates at the minimum frequency with a node at O, it has 6 nodes, including the end nodes. ✅
- **(D)** No vibrational mode with an antinode at O is possible for the composite string. ✅

**Answer:** A, C, D

**Solution:**

(A) $\dfrac{\lambda_1}{\lambda_2} = \dfrac{v_1}{v_2} = \sqrt{\dfrac{\mu_2}{\mu_1}} = \sqrt{\dfrac{4\mu}{\mu}} = 2$

$L = \dfrac{p_1\lambda_1}{2}$

$2L = \dfrac{p_2\lambda_2}{2}$

$\dfrac{1}{2} = \dfrac{p_1\lambda_1}{p_2\lambda_2} \Rightarrow \dfrac{p_1}{p_2} = \dfrac{\lambda_2}{2\lambda_1} = \dfrac{1}{2}\times\dfrac{1}{2} = \dfrac{1}{4}$

$\Rightarrow p_1 = 1,\ p_2 = 4$

Minimum frequency of oscillation $f = \dfrac{1}{2L}\sqrt{\dfrac{T}{\mu}}$

(B) $\left(p_1 + \dfrac{1}{2}\right)\dfrac{\lambda_1}{2} = L$

$\left(p_2 + \dfrac{1}{2}\right)\dfrac{\lambda_2}{2} = 2L$

$\dfrac{2p_1+1}{2p_2+1} \times 2 = \dfrac{1}{2}$

$\dfrac{2p_1+1}{2p_2+1} = \dfrac{1}{4}$ $\Rightarrow$ not possible


---

## Q7 · Ray Optics and Optical Instruments · OK · PDF page 8

A glass beaker has a solid, plano-convex base of refractive index 1.60, as shown in the figure. The radius of curvature of the convex surface (SPU) is 9 cm, while the planar surface (STU) acts as a mirror. This beaker is filled with a liquid of refractive index n up to the level QPR. If the image of a point object O at a height of h (OT in the figure) is formed onto itself, then, which of the following option(s) is(are) correct?

<img src="images/jeeadv-2024-p1-phy-q7/1.png" alt="a beaker with a plano-convex glass base: the liquid fills the beaker up to the level QPR, the convex surface SPU rests on the planar surface STU, and the point object O lies on the vertical axis through P and T at height h above T">

- **(A)** For n = 1.42, h = 50 cm. ✅
- **(B)** For n = 1.35, h = 36 cm. ✅
- **(C)** For n = 1.45, h = 65 cm.
- **(D)** For n = 1.48, h = 85 cm.

**Answer:** A, B

> ⚠️ Resonance's printed working for (C) and (D) has typos (it writes 50 for 65 and gets n = 1.42, 1.49); with h = 65 cm n = 1.46, with h = 85 cm n = 1.49. The answer (A), (B) is unchanged.

**Solution:**

$\dfrac{1}{f_1} = (1.6 - 1)\times\left(\dfrac{1}{9} - \dfrac{1}{0}\right) = \dfrac{0.6}{9}$

$\dfrac{1}{f_2} = (n - 1)\times\left(\dfrac{1}{\infty} - \dfrac{1}{+9}\right) = \dfrac{1 - n}{9}$

$\dfrac{1}{f_1} + \dfrac{1}{f_2} = \dfrac{1.6 - n}{9}$

$\dfrac{1}{f} = \dfrac{2}{f_e} - \dfrac{1}{f_m}$

$-\dfrac{1}{f} = \dfrac{2(1.6 - n)}{9}$

$f = \dfrac{-9}{2(1.6 - n)}$

$h = 2f_1 = \dfrac{9}{1.6 - n}$

(A) $h = 50 \Rightarrow \dfrac{9}{1.6 - n} = 50 \Rightarrow 1.6 - n = \dfrac{9}{50} \Rightarrow n = 1.42$

(B) $h = 36 \Rightarrow 1.6 - n = \dfrac{9}{36} \Rightarrow n = 1.35$

(C) $h = 65 \Rightarrow 1.6 - n = \dfrac{9}{65} \Rightarrow n = 1.46$

(D) $h = 85 \Rightarrow 1.6 - n = \dfrac{9}{85} \Rightarrow n = 1.49$


---

## Q8 · Thermal Properties of Matter · OK · PDF page 10

The specific heat capacity of a substance is temperature dependent and is given by the formula C = kT, where k is a constant of suitable dimensions in SI units, and T is the absolute temperature. If the heat required to raise the temperature of 1 kg of the substance from $-73^\circ$C to $27^\circ$C is nk, the value of n is \_\_\_\_\_\_.

[Given: 0 K = −273°C.]


**Answer:** 25000 (± 0)

**Solution:**

$dQ = C\,dT$

$dQ = kT\,dT$

$T_1 = -73 + 273 = 200$ K, $T_2 = 27 + 273 = 300$ K

$Q = k\displaystyle\int_{200}^{300} T\,dT$

$= k \times \left[\dfrac{T^2}{2}\right]_{200}^{300}$

$= \dfrac{k}{2}\left[9\times10^4 - 4\times10^4\right] = \dfrac{k}{2}\times 5\times10^4$

$= k \times 2.5\times10^4 = 25000\,k$


---

## Q9 · System of Particles and Rotational Motion · OK · PDF page 10

A disc of mass M and radius R is free to rotate about its vertical axis as shown in the figure. A battery operated motor of negligible mass is fixed to this disc at a point on its circumference. Another disc of the same mass M and radius R / 2 is fixed to the motor's thin shaft. Initially, both the discs are at rest. The motor is switched on so that the smaller disc rotates at a uniform angular speed $\omega$. If the angular speed at which the large disc rotates is $\omega / n$, then the value of n is \_\_\_\_\_\_.

<img src="images/jeeadv-2024-p1-phy-q9/1.png" alt="a large disc of mass M and radius R free to rotate about its vertical axis; at a point on its circumference a motor carries a smaller disc of mass M and radius R/2 on a vertical shaft">


**Answer:** 12 (± 0)

**Solution:**

$\omega_1 = ?$

By conservation of angular momentum about the centre of the large disc:

<img src="images/jeeadv-2024-p1-phy-q9/2.png" alt="top view: the small disc at the rim of the large disc with its velocity V, rotating at omega, and the large disc rotating at omega 1">

$L_i = L_f = 0$, so finally $L_1 = L_2$ (clockwise positive):

$I\omega - mvR = I_1\omega_1$

$\Rightarrow \dfrac{1}{2}m\left(\dfrac{R}{2}\right)^2\times\omega - m(\omega_1 R)\times R = \dfrac{1}{2}mR^2\times\omega_1$

$\dfrac{\omega}{8} - \omega_1 = \dfrac{\omega_1}{2} \Rightarrow \omega_1 = \dfrac{\omega}{12} = \dfrac{\omega}{n}$

$n = 12$


---

## Q10 · Wave Optics · OK · PDF page 10

A point source S emits unpolarized light uniformly in all directions. At two points A and B, the ratio $r = I_A/I_B$ of the intensities of light is 2. If a set of two polaroids having $45^\circ$ angle between their pass-axes is placed just before point B, then the new value of r will be \_\_\_\_\_\_.


**Answer:** 8 (± 0)

**Solution:**

Case I

$r = \dfrac{I_A}{I_B} = 2$

Case II

<img src="images/jeeadv-2024-p1-phy-q10/1.png" alt="the source, point A, and two polaroids with pass-axes at 45 degrees in front of point B; the intensity falls to I\_B over 4 at B">

After the two polaroids the intensity at B is $\dfrac{I_B}{4}$.

$r' = \dfrac{I_A}{I_B/4} = 2\times 4 = 8$


---

## Q11 · Waves · OK · PDF page 10

A source (S) of sound has frequency 240 Hz. When the observer (O) and the source move towards each other at a speed v with respect to the ground (as shown in Case 1 in the figure), the observer measures the frequency of the sound to be 288 Hz. However, when the observer and the source move away from each other at the same speed v with respect to the ground (as shown in Case 2 in the figure), the observer measures the frequency of sound to be n Hz. The value of n is \_\_\_\_\_\_.

<img src="images/jeeadv-2024-p1-phy-q11/1.png" alt="Case 1: source S and observer O move towards each other, each at speed v. Case 2: S and O move away from each other, each at speed v">


**Answer:** 200 (± 0)

> ⚠️ Resonance's working calls the sought frequency h; the question calls it n.

**Solution:**

$f_{app} = f_0\,\dfrac{v + u}{v - u}$

$288 = 240\times\dfrac{v + u}{v - u}$ ...(i)

$n = 240\times\dfrac{v - u}{v + u}$ ...(ii)

$\dfrac{n}{288} = \left(\dfrac{v - u}{v + u}\right)^2$

$n = 288\times\left(\dfrac{240}{288}\right)^2$

$n = 200$


---

## Q12 · Mechanical Properties of Fluids · OK · PDF page 10

Two large, identical water tanks, 1 and 2, kept on the top of a building of height H, are filled with water up to height $h$ in each tank. Both the tanks contain an identical hole of small radius on their sides, close to their bottom. A pipe of the same internal radius as that of the hole is connected to tank 2, and the pipe ends at the ground level. When the water flows from the tanks 1 and 2 through the holes, the times taken to empty the tanks are $t_1$ and $t_2$, respectively. If $H = \left(\dfrac{16}{9}\right)h$, then the ratio $t_1/t_2$ is \_\_\_\_\_\_.


**Answer:** 3 (± 0)

**Solution:**

<img src="images/jeeadv-2024-p1-phy-q12/1.png" alt="a tank filled to height h with a small hole near the bottom">

Case I: $A_1V_1 = A_2V_2$

$a\sqrt{2gh} = A\times\left(-\dfrac{dh}{dt}\right)$

$\dfrac{a\sqrt{2g}}{A}\,t = -\displaystyle\int h^{-1/2}\,dh = -2\sqrt{h}\,\Big|_h^0$

$\dfrac{a\sqrt{2g}}{A}\,t_1 = 2\sqrt{h}$ ...(1)

Case II: $\dfrac{a\sqrt{2g}}{A}\,t_2 = -2\left(\sqrt{H + h}\right)\Big|_h^0 = 2\left(\sqrt{H + h} - \sqrt{H}\right)$ ...(2)

Dividing (1) by (2): $\dfrac{t_1}{t_2} = \dfrac{\sqrt{h}}{\sqrt{H + h} - \sqrt{H}}$

But $H = \dfrac{16}{9}h$, so $\sqrt{H + h} - \sqrt{H} = \sqrt{h}\left(\dfrac{5}{3} - \dfrac{4}{3}\right) = \dfrac{\sqrt{h}}{3}$

So $\dfrac{t_1}{t_2} = 3$


---

## Q13 · System of Particles and Rotational Motion · OK · PDF page 10

A thin uniform rod of length L and certain mass is kept on a frictionless horizontal table with a massless string of length L fixed to one end (top view is shown in the figure). The other end of the string is pivoted to a point O. If a horizontal impulse P is imparted to the rod at a distance x = L/n from the mid-point of the rod (see figure), then the rod and string revolve together around the point O, with the rod remaining aligned with the string. In such a case, the value of n is \_\_\_\_\_\_.

<img src="images/jeeadv-2024-p1-phy-q13/1.png" alt="top view: a rod of length L on the left joined to a string of length L pivoted at O; the impulse P acts on the rod at distance x from its mid-point, at L/2 from the end; the dashed circle is the path of the rod">


**Answer:** 18 (± 0)

**Solution:**

<img src="images/jeeadv-2024-p1-phy-q13/2.png" alt="the rod on the left with the impulse p at distance x from its centre, the angular velocity omega and the velocity v of its centre, and the string fixed at the wall on the right">

$I_A$ = angular impulse $= p\times r = p\left(\ell + \dfrac{\ell}{2} + x\right)$

$I$ = linear impulse $= P = \Delta p = mv - 0$, so $p = mv$

$I_A = mv\times\left(\dfrac{3\ell}{2} + x\right)$ ...(1)

$L$ = angular momentum $= I\omega + mv\times r = \dfrac{m\ell^2}{12}\times\omega + mv\times\dfrac{3\ell}{2}$

angular impulse = change in angular momentum

$mv\left(\dfrac{3\ell}{2} + x\right) = \dfrac{m\ell^2}{12}\omega + mv\times\dfrac{3\ell}{2}$

$mvx = \dfrac{m\ell^2}{12}\omega$

$v = \omega\times\dfrac{3\ell}{2}$

$m\omega\,\dfrac{3\ell}{2}\,x = \dfrac{m\ell^2}{12}\times\omega$

$\dfrac{3}{2}x = \ell\times\dfrac{1}{12}$

$x = \dfrac{\ell}{12}\times\dfrac{2}{3} = \dfrac{\ell}{18} = \dfrac{\ell}{n}$

So $n = 18$


---

## Q14 · Thermodynamics · OK · PDF page 15

One mole of a monatomic ideal gas undergoes the cyclic process J$\rightarrow$ K$\rightarrow$ L$\rightarrow$ M$\rightarrow$ J, as shown in the P-T diagram.

<img src="images/jeeadv-2024-p1-phy-q14/1.png" alt="a P-T diagram of a rectangle JKLM: J at (T0, P0), K at (3T0, P0), L at (3T0, 2P0), M at (T0, 2P0), traversed J to K to L to M to J">

Match the quantities mentioned in List-I with their values in List-II and choose the correct option.

[$\mathcal{R}$ is the gas constant.]

List-I: (P) Work done in the complete cyclic process; (Q) Change in the internal energy of the gas in the process JK; (R) Heat given to the gas in the process KL; (S) Change in the internal energy of the gas in the process MJ

List-II: (1) $\mathcal{R}T_0 - 4\mathcal{R}T_0\ln 2$; (2) 0; (3) $3\mathcal{R}T_0$; (4) $-2\mathcal{R}T_0\ln 2$; (5) $-3\mathcal{R}T_0\ln 2$

- **(A)** P $\rightarrow$ 1; Q $\rightarrow$ 3; R $\rightarrow$ 5; S $\rightarrow$ 4
- **(B)** P $\rightarrow$ 4; Q $\rightarrow$ 3; R $\rightarrow$ 5; S $\rightarrow$ 2 ✅
- **(C)** P $\rightarrow$ 4; Q $\rightarrow$ 1; R $\rightarrow$ 2; S $\rightarrow$ 2
- **(D)** P $\rightarrow$ 2; Q $\rightarrow$ 5; R $\rightarrow$ 3; S $\rightarrow$ 4

**Answer:** B

**Solution:**

$n = 1$, $f = 3$

$\Delta U_{JK} = nC_v\Delta T = 1\times\dfrac{3}{2}R\times(3T_0 - T_0) = 3RT_0$

$\Delta Q_{KL} = nRT\ln\dfrac{V_2}{V_1} = nRT\ln\dfrac{P_1}{P_2} = 1\times R\times 3T_0\ln\dfrac{P_0}{2P_0}$

$\Delta Q_{KL} = -3RT_0\ln 2$

$\Delta U_{MJ} = 0$ since T = constant

P $\rightarrow$ 4, Q $\rightarrow$ 3, R $\rightarrow$ 5, S $\rightarrow$ 2


---

## Q15 · Electrostatic Potential and Capacitance · OK · PDF page 15

Four identical thin, square metal sheets, $S_1$, $S_2$, $S_3$ and $S_4$, each of side $a$ are kept parallel to each other with equal distance d ($\ll a$) between them, as shown in the figure. Let $C_0 = \varepsilon_0 a^2/d$, where $\varepsilon_0$ is the permittivity of free space.

<img src="images/jeeadv-2024-p1-phy-q15/1.png" alt="four parallel square metal sheets S1, S2, S3, S4 of side a, each a distance d from the next">

Match the quantities mentioned in List-I with their values in List-II and choose the correct option.

List-I: (P) The capacitance between $S_1$ and $S_4$, with $S_2$ and $S_3$ not connected, is; (Q) The capacitance between $S_1$ and $S_4$, with $S_2$ shorted to $S_3$, is; (R) The capacitance between $S_1$ and $S_3$, with $S_2$ shorted to $S_4$, is; (S) The capacitance between $S_1$ and $S_2$, with $S_3$ shorted to $S_1$, and $S_2$ shorted to $S_4$, is

List-II: (1) $3C_0$; (2) $C_0/2$; (3) $C_0/3$; (4) $2C_0/3$; (5) $2C_0$

- **(A)** P $\rightarrow$ 3; Q $\rightarrow$ 2; R $\rightarrow$ 4; S $\rightarrow$ 5
- **(B)** P $\rightarrow$ 2; Q $\rightarrow$ 3; R $\rightarrow$ 2; S $\rightarrow$ 1
- **(C)** P $\rightarrow$ 3; Q $\rightarrow$ 2; R $\rightarrow$ 4; S $\rightarrow$ 1 ✅
- **(D)** P $\rightarrow$ 3; Q $\rightarrow$ 2; R $\rightarrow$ 2; S $\rightarrow$ 5

**Answer:** C

**Solution:**

$C_0 = \dfrac{\varepsilon_0 a^2}{d}$ = capacitance of one capacitor

(P)

<img src="images/jeeadv-2024-p1-phy-q15/2.png" alt="sheets S1 to S4 with only the outer sheets joined to the battery terminals A and B">

$C = \dfrac{\varepsilon_0\times a^2}{d_1}$, $d_1 = 3d$, so $C = \dfrac{\varepsilon_0 a^2}{3d} = \dfrac{C_0}{3}$. Ans. 3

(Q)

<img src="images/jeeadv-2024-p1-phy-q15/3.png" alt="sheets S2 and S3 shorted together, giving capacitors C1 and C2 in series between A and B">

$C_1 = C_2 = C_0$, both are in series, so $C_{eq} = \dfrac{C_0}{2}$. Ans. 2

(R)

<img src="images/jeeadv-2024-p1-phy-q15/4.png" alt="sheet S2 joined to S4, forming capacitors C1, C2 and C3 between S1, S2, S3 and S4">

<img src="images/jeeadv-2024-p1-phy-q15/5.png" alt="the equivalent circuit between A and B: C1 in series with the parallel pair C2 and C3">

$C_{eq} = \dfrac{2C_0}{3}$. Ans. 4

(S)

<img src="images/jeeadv-2024-p1-phy-q15/6.png" alt="the sheets rearranged with S3 joined to S1 and S2 joined to S4, so that C1, C2 and C3 are all connected between A and B">

All in parallel, so $C_{eq} = 3C_0$. Ans. (1)

P $\rightarrow$ 3, Q $\rightarrow$ 2, R $\rightarrow$ 4, S $\rightarrow$ 1


---

## Q16 · Ray Optics and Optical Instruments · OK · PDF page 15

A light ray is incident on the surface of a sphere of refractive index $n$ at an angle of incidence $\theta_0$. The ray partially refracts into the sphere with angle of refraction $\phi_0$ and then partly reflects from the back surface. The reflected ray then emerges out of the sphere after a partial refraction. The total angle of deviation of the emergent ray with respect to the incident ray is $\alpha$. Match the quantities mentioned in List-I with their values in List-II and choose the correct option.

List-I: (P) If $n = 2$ and $\alpha = 180^\circ$, then all the possible values of $\theta_0$ will be; (Q) If $n = \sqrt{3}$ and $\alpha = 180^\circ$, then all the possible values of $\theta_0$ will be; (R) If $n = \sqrt{3}$ and $\alpha = 180^\circ$, then all the possible values of $\phi_0$ will be; (S) If $n = \sqrt{2}$ and $\theta_0 = 45^\circ$, then all the possible values of $\alpha$ will be

List-II: (1) $30^\circ$ and $0^\circ$; (2) $60^\circ$ and $0^\circ$; (3) $45^\circ$ and $0^\circ$; (4) $150^\circ$; (5) $0^\circ$

- **(A)** P $\rightarrow$ 5; Q $\rightarrow$ 2; R $\rightarrow$ 1; S $\rightarrow$ 4 ✅
- **(B)** P $\rightarrow$ 5; Q $\rightarrow$ 1; R $\rightarrow$ 2; S $\rightarrow$ 4
- **(C)** P $\rightarrow$ 3; Q $\rightarrow$ 2; R $\rightarrow$ 1; S $\rightarrow$ 4
- **(D)** P $\rightarrow$ 3; Q $\rightarrow$ 1; R $\rightarrow$ 2; S $\rightarrow$ 5

**Answer:** A

**Solution:**

<img src="images/jeeadv-2024-p1-phy-q16/1.png" alt="a ray entering a sphere at A with angle of incidence theta 0, refracting at angle phi 0, reflecting at B, and emerging at C">

$\delta_A = \theta_0 - \phi_0$ (CW)

$\delta_B = \pi - 2\phi_0$ (CW)

$\delta_C = \theta_0 - \phi_0$ (CW)

$\delta = 2(\theta_0 - \phi_0) + \pi - 2\phi_0 = 2$ ...(1)

(P) $n = 2$, $\alpha = 180^\circ$: $2(\theta_0 - \phi_0) = 2\phi_0$, $\theta_0 = 2\phi_0$

$1\times\sin\theta_0 = 2\sin\phi_0$, $2\sin\phi_0\cos\phi_0 = 2\sin\phi_0$, $\cos\phi_0 = 1$, $\phi_0 = 0 = \theta_0$. Ans.

(Q) $n = \sqrt{3}$, $\alpha = 180^\circ$: $\theta_0 = 2\phi_0$

$1\times\sin\theta_0 = \sqrt{3}\sin\phi_0$, $2\cos\phi_0 = \sqrt{3}$, $\phi_0 = \dfrac{\pi}{6} = 30^\circ$

$\theta_0 = 60^\circ$ (or $0^\circ$)

(R) $\phi_0 = 0$ and $30^\circ$. Ans.

P $\rightarrow$ 5, Q $\rightarrow$ 2, R $\rightarrow$ 1, S $\rightarrow$ 4


---

## Q17 · Electromagnetic Induction · OK · PDF page 15

The circuit shown in the figure contains an inductor L, a capacitor $C_0$, a resistor $R_0$ and an ideal battery. The circuit also contains two keys $K_1$ and $K_2$. Initially, both the keys are open and there is no charge on the capacitor. At an instant, key $K_1$ is closed and immediately after this the current in $R_0$ is found to be $I_1$. After a long time, the current attains a steady state value $I_2$. Thereafter, $K_2$ is closed and simultaneously $K_1$ is opened and the voltage across $C_0$ oscillates with amplitude $V_0$ and angular frequency $\omega_0$.

<img src="images/jeeadv-2024-p1-phy-q17/1.png" alt="a circuit with a 20 V battery and key K1 in the bottom branch, resistor R0 = 5 ohm on the left, inductor L = 25 mH across the middle, and capacitor C0 = 10 microfarad with key K2 in the top branch">

Match the quantities mentioned in List-I with their values in List-II and choose the correct option.

List-I: (P) The value of $I_1$ in Ampere is; (Q) The value of $I_2$ in Ampere is; (R) The value of $\omega_0$ in kilo-radians/s is; (S) The value of $V_0$ in Volt is

List-II: (1) 0; (2) 2; (3) 4; (4) 20; (5) 200

- **(A)** P $\rightarrow$ 1; Q $\rightarrow$ 3; R $\rightarrow$ 2; S $\rightarrow$ 5 ✅
- **(B)** P $\rightarrow$ 1; Q $\rightarrow$ 2; R $\rightarrow$ 3; S $\rightarrow$ 5
- **(C)** P $\rightarrow$ 1; Q $\rightarrow$ 3; R $\rightarrow$ 2; S $\rightarrow$ 4
- **(D)** P $\rightarrow$ 2; Q $\rightarrow$ 5; R $\rightarrow$ 3; S $\rightarrow$ 4

**Answer:** A

**Solution:**

Just after $K_1$ is closed the current $I_1 = 0$. Ans.

After a long time $I_2 = \dfrac{E}{R} = \dfrac{20}{5} = 4$ A. Ans.

After $K_1$ is opened and $K_2$ is closed it becomes an L-C oscillator, and energy is conserved:

$\dfrac{1}{2}LI_2^2 = \dfrac{1}{2}CV^2$

$\sqrt{\dfrac{LI_2^2}{C}} = V$

$V = I_2\sqrt{\dfrac{L}{C}} = 4\sqrt{\dfrac{25\times10^{-3}}{10\times10^{-6}}} = \dfrac{4\times5}{10^{-1}}$

$V = 200$ V. Ans.
