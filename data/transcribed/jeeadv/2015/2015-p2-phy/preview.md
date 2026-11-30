# JEE Advanced 2015 Paper 2 · Physics

20 questions, 0 flagged for review. ✅ marks the correct option. Source: `data/raw/jeeadv/2015/paper2/2015_2.pdf`


---

## Q1 · Gravitation · OK · PDF page 2

A large spherical mass $M$ is fixed at one position and two identical point masses $m$ are kept on a line passing through the centre of $M$ (see figure). The point masses are connected by a rigid massless rod of length $l$ and this assembly is free to move along the line connecting them. All three masses interact only through their mutual gravitational interaction. When the point mass nearer to $M$ is at a distance $r = 3l$ from $M$, the tension in the rod is zero for $m = k\left(\frac{M}{288}\right)$. The value of $k$ is

<img src="images/jeeadv-2015-p2-phy-q1/1.png" alt="a large sphere M on a line, and two point masses m joined by a rod of length l on the same line; r is the distance from the centre of M to the nearer point mass">


**Answer:** 7 (± 0)

**Solution:**

For the point mass at distance $r = 3l$:

$\frac{GMm}{(3l)^2} - \frac{Gm^2}{l^2} = ma$

For the point mass at distance $r = 4l$:

$\frac{GMm}{(4l)^2} + \frac{Gm^2}{l^2} = ma$

$\frac{GMm}{9l^2} - \frac{Gm^2}{l^2} = \frac{GMm}{16l^2} + \frac{Gm^2}{l^2}$

$\frac{7GMm}{144} = \frac{2Gm^2}{l^2}\,l^2 \Rightarrow m = \frac{7M}{288}$


---

## Q2 · Units and Measurement · OK · PDF page 2

The energy of a system as a function of time $t$ is given as $E(t) = A^2\exp(-\alpha t)$, where $\alpha = 0.2\ \mathrm{s^{-1}}$. The measurement of $A$ has an error of 1.25%. If the error in the measurement of time is 1.50%, the percentage error in the value of $E(t)$ at $t = 5$ s is


**Answer:** 4 (± 0)

**Solution:**

$E(t) = A^2 e^{-\alpha t}$, $\alpha = 0.2\ \mathrm{s^{-1}}$

$\frac{dA}{A} = 1.25\%$, $\frac{dt}{t} = 1.50\%$

$\log E = 2\log A - \alpha t$

$\frac{dE}{E} = \pm 2\frac{dA}{A} \pm \alpha\, dt = \pm 2(1.25) \pm 0.2(7.5) = \pm 2.5 \pm 1.5 = \pm 4\%$


---

## Q3 · System of Particles and Rotational Motion · OK · PDF page 2

The densities of two solid spheres $A$ and $B$ of the same radii $R$ vary with radial distance $r$ as $\rho_A(r) = k\left(\frac{r}{R}\right)$ and $\rho_B(r) = k\left(\frac{r}{R}\right)^5$, respectively, where $k$ is a constant. The moments of inertia of the individual spheres about axes passing through their centres are $I_A$ and $I_B$, respectively. If $\frac{I_B}{I_A} = \frac{n}{10}$, the value of $n$ is


**Answer:** 6 (± 0)

**Solution:**

Consider a shell of radius $r$ and thickness $dr$:

$dI = \frac{2}{3}(\rho \cdot 4\pi r^2\,dr)\,r^2$

$I = \int dI$


$$
\frac{I_B}{I_A} = \frac{\int_0^R \frac{2}{3}k\frac{r^5}{R^5}\cdot 4\pi r^2\,dr\;r^2}{\int_0^R \frac{2}{3}k\frac{r}{R}\cdot 4\pi r^2\,dr\;r^2} = \frac{6}{10}
$$



---

## Q4 · Waves · OK · PDF page 3

Four harmonic waves of equal frequencies and equal intensities $I_0$ have phase angles 0, $\pi/3$, $2\pi/3$ and $\pi$. When they are superposed, the intensity of the resulting wave is $nI_0$. The value of $n$ is


**Answer:** 3 (± 0)

**Solution:**

$I_0 \propto A^2$

Let the amplitude of each individual wave be $A$; then the amplitude of the resulting wave is $2A\cos\left(\frac{\pi}{6}\right) = \sqrt{3}A$.

$I \propto (\sqrt{3}A)^2$, so $I = 3I_0$.


---

## Q5 · Nuclei · OK · PDF page 3

For a radioactive material, its activity $A$ and rate of change of its activity $R$ are defined as $A = -\frac{dN}{dt}$ and $R = -\frac{dA}{dt}$, where $N(t)$ is the number of nuclei at time $t$. Two radioactive sources $P$ (mean life $\tau$) and $Q$ (mean life $2\tau$) have the same activity at $t = 0$. Their rates of change of activities at $t = 2\tau$ are $R_P$ and $R_Q$, respectively. If $\frac{R_P}{R_Q} = \frac{n}{e}$, then the value of $n$ is


**Answer:** 2 (± 0)

**Solution:**

$A_P = A_0 e^{-t/\tau}$, $A_Q = A_0 e^{-t/2\tau}$

$R_P = \frac{A_0}{\tau}e^{-t/\tau}$, $R_Q = \frac{A_0}{2\tau}e^{-t/2\tau}$

At $t = 2\tau$:

$\frac{R_P}{R_Q} = \frac{\frac{A_0}{\tau}e^{-2}}{\frac{A_0}{2\tau}e^{-1}} = \frac{2}{e}$


---

## Q6 · Ray Optics and Optical Instruments · OK · PDF page 3

A monochromatic beam of light is incident at $60^\circ$ on one face of an equilateral prism of refractive index $n$ and emerges from the opposite face making an angle $\theta(n)$ with the normal (see the figure). For $n = \sqrt{3}$ the value of $\theta$ is $60^\circ$ and $\frac{d\theta}{dn} = m$. The value of $m$ is

<img src="images/jeeadv-2015-p2-phy-q6/1.png" alt="an equilateral prism with a ray incident at 60 degrees on the left face and emerging from the right face at angle theta to the normal">


**Answer:** 2 (± 0)

**Solution:**

$\sin 60^\circ = n\sin r$ ... (1)

$\sin\theta = n\sin(60^\circ - r)$ ... (2)

Differentiating (2): $\cos\theta\frac{d\theta}{dn} = -n\cos(60^\circ - r)\frac{dr}{dn} + \sin(60^\circ - r)$

Differentiating (1): $n\cos r\frac{dr}{dn} + \sin r = 0$

$\cos\theta\frac{d\theta}{dn} = -n\cos(60^\circ - r)\left(\frac{-\tan r}{n}\right) + \sin(60^\circ - r)$

$\frac{d\theta}{dn} = \frac{1}{\cos\theta}\left(\cos(60^\circ - r)\tan r + \sin(60^\circ - r)\right)$

$\frac{d\theta}{dn} = \frac{1}{\cos 60^\circ}\left(\cos 30^\circ\tan 30^\circ + \sin 30^\circ\right) = 2\left(\frac{1}{2} + \frac{1}{2}\right) = 2$


---

## Q7 · Current Electricity · OK · PDF page 4

In the following circuit, the current through the resistor $R\ (= 2\,\Omega)$ is $I$ Amperes. The value of $I$ is

<img src="images/jeeadv-2015-p2-phy-q7/1.png" alt="a 6.5 V battery in series with R = 2 ohm, connected to a network: 1 ohm along the top, a 2 ohm and 8 ohm pair meeting a 4 ohm resistor at a junction (a star), 6 ohm and 2 ohm on the sides, a 10 ohm in the middle, and 12 ohm and 4 ohm at the bottom">


**Answer:** 1 (± 0)

**Solution:**

<img src="images/jeeadv-2015-p2-phy-q7/2.png" alt="the circuit redrawn step by step: the balanced network is reduced to the 6 ohm and 12 ohm branch in parallel with the 2 ohm and 4 ohm branch, giving an equivalent 4.5 ohm in series with the 2 ohm resistor and the 6.5 V battery">

$I = \frac{6.5}{6.5} = 1$ amp


---

## Q8 · Atoms · OK · PDF page 4

An electron in an excited state of $\mathrm{Li^{2+}}$ ion has angular momentum $3h/2\pi$. The de Broglie wavelength of the electron in this state is $p\pi a_0$ (where $a_0$ is the Bohr radius). The value of $p$ is


**Answer:** 2 (± 0)

**Solution:**

$L = \frac{nh}{2\pi} = \frac{3h}{2\pi}$, so $n = 3$

$\lambda = \frac{h}{p} = \frac{h}{mv} = \frac{h\cdot 2\pi r}{3h} = \frac{2\pi r}{3}$

$r = a_0\frac{n^2}{Z}$

$\lambda = \frac{2\pi}{3}a_0\frac{n^2}{Z} = \frac{2\pi}{3}a_0\frac{3^2}{3} = 2\pi a_0$


---

## Q9 · Mechanical Properties of Fluids · OK · PDF page 5

Two spheres $P$ and $Q$ of equal radii have densities $\rho_1$ and $\rho_2$, respectively. The spheres are connected by a massless string and placed in liquids $L_1$ and $L_2$ of densities $\sigma_1$ and $\sigma_2$ and viscosities $\eta_1$ and $\eta_2$, respectively. They float in equilibrium with the sphere $P$ in $L_1$ and sphere $Q$ in $L_2$ and the string being taut (see figure). If sphere $P$ alone in $L_2$ has terminal velocity $\vec{V}_P$ and $Q$ alone in $L_1$ has terminal velocity $\vec{V}_Q$, then

<img src="images/jeeadv-2015-p2-phy-q9/1.png" alt="a beaker with liquid L1 above liquid L2; sphere P floats in L1 and sphere Q in L2, joined by a taut string">

- **(A)** $\frac{|\vec{V}_P|}{|\vec{V}_Q|} = \frac{\eta_1}{\eta_2}$ ✅
- **(B)** $\frac{|\vec{V}_P|}{|\vec{V}_Q|} = \frac{\eta_2}{\eta_1}$
- **(C)** $\vec{V}_P\cdot\vec{V}_Q > 0$
- **(D)** $\vec{V}_P\cdot\vec{V}_Q < 0$ ✅

**Answer:** A, D

**Solution:**

For floating: $(\rho_1 + \rho_2)V = (\sigma_1 + \sigma_2)V$, so $\rho_1 + \rho_2 = \sigma_1 + \sigma_2$.

Since the string is taut, $\rho_1 < \sigma_1$ and $\rho_2 > \sigma_2$.

$V_P = \frac{2}{9}\frac{r^2(\sigma_2 - \rho_1)g}{\eta_2}$

$V_Q = \frac{2}{9}\frac{r^2(\sigma_1 - \rho_2)g}{\eta_1}$

Since $\sigma_2 - \rho_1 = -(\sigma_1 - \rho_2)$: $\left|\frac{V_P}{V_Q}\right| = \frac{\eta_1}{\eta_2}$

$\vec{V}_P\cdot\vec{V}_Q < 0$ because $V_P$ and $V_Q$ are opposite.


---

## Q10 · Units and Measurement · OK · PDF page 5

In terms of potential difference $V$, electric current $I$, permittivity $\varepsilon_0$, permeability $\mu_0$ and speed of light $c$, the dimensionally correct equation(s) is(are)

- **(A)** $\mu_0 I^2 = \varepsilon_0 V^2$ ✅
- **(B)** $\varepsilon_0 I = \mu_0 V$
- **(C)** $I = \varepsilon_0 cV$ ✅
- **(D)** $\mu_0 cI = \varepsilon_0 V$

**Answer:** A, C

**Solution:**

(A) Energy of inductor $\frac{1}{2}LI^2 = \frac{1}{2}\frac{\mu_0N^2A}{\ell}I^2$; energy of capacitor $\frac{1}{2}CV^2 = \frac{1}{2}\varepsilon_0\frac{A}{d}V^2$. So $\mu_0\frac{A}{\ell}I^2$ and $\varepsilon_0\frac{A}{d}V^2$ have the same dimension, hence $\mu_0I^2$ and $\varepsilon_0V^2$ have the same dimension.

(C) $Q = CV$, so $\frac{Q}{t} = \frac{CV}{t}$, $I = \varepsilon_0\frac{A}{\ell}\frac{V}{t}$. $\frac{A}{\ell t}$ has the unit of speed, so $I = \varepsilon_0 cV$.


---

## Q11 · Electric Charges and Fields · OK · PDF page 6

Consider a uniform spherical charge distribution of radius $R_1$ centred at the origin $O$. In this distribution, a spherical cavity of radius $R_2$, centred at $P$ with distance $OP = a = R_1 - R_2$ (see figure) is made. If the electric field inside the cavity at position $\vec{r}$ is $\vec{E}(\vec{r})$, then the correct statement(s) is(are)

<img src="images/jeeadv-2015-p2-phy-q11/1.png" alt="a large sphere of radius R1 centred at O, with a small spherical cavity of radius R2 centred at P near its edge; the distance OP is a">

- **(A)** $\vec{E}$ is uniform, its magnitude is independent of $R_2$ but its direction depends on $\vec{r}$
- **(B)** $\vec{E}$ is uniform, its magnitude depends on $R_2$ and its direction depends on $\vec{r}$
- **(C)** $\vec{E}$ is uniform, its magnitude is independent of $a$ but its direction depends on $\vec{a}$
- **(D)** $\vec{E}$ is uniform and both its magnitude and direction depend on $\vec{a}$ ✅

**Answer:** D

**Solution:**

Electric field in the cavity:

$\vec{E} = \frac{\rho\,\overrightarrow{OP}}{3\epsilon_0}$, $OP = R_1 - R_2$

$\vec{E} = \frac{\rho\vec{a}}{3\epsilon_0}$


---

## Q12 · Mechanical Properties of Solids · OK · PDF page 7

In plotting stress versus strain curves for two materials $P$ and $Q$, a student by mistake puts strain on the $y$-axis and stress on the $x$-axis as shown in the figure. Then the correct statement(s) is(are)

<img src="images/jeeadv-2015-p2-phy-q12/1.png" alt="a graph with stress on the x-axis and strain on the y-axis; two curves P and Q start from the origin, P rising more steeply and extending further than Q">

- **(A)** $P$ has more tensile strength than $Q$ ✅
- **(B)** $P$ is more ductile than $Q$ ✅
- **(C)** $P$ is more brittle than $Q$
- **(D)** The Young's modulus of $P$ is more than that of $Q$

**Answer:** A, B

**Solution:**

Breaking stress of $P$ is more than $Q$, so $P$ is more ductile.

strain $= \frac{1}{Y}$ stress

$Y_P \lt Y_Q$


---

## Q13 · Mechanical Properties of Fluids · OK · PDF page 8

A spherical body of radius $R$ consists of a fluid of constant density and is in equilibrium under its own gravity. If $P(r)$ is the pressure at $r\ (r \lt R)$, then the correct option(s) is(are)

- **(A)** $P(r = 0) = 0$
- **(B)** $\frac{P(r = 3R/4)}{P(r = 2R/3)} = \frac{63}{80}$ ✅
- **(C)** $\frac{P(r = 3R/5)}{P(r = 2R/5)} = \frac{16}{21}$ ✅
- **(D)** $\frac{P(r = R/2)}{P(r = R/3)} = \frac{20}{27}$

**Answer:** B, C

**Solution:**

Gravitational field at a distance $r$: $\frac{G\rho\frac{4}{3}\pi r^3}{r^2} = \frac{4G\rho\pi r}{3}$

Consider a small patch of width $dr$ at a distance $r$:

$-dP\cdot\Delta A = \frac{4}{3}G\pi\rho r\,\Delta A\,dr\,\rho$

$\int_0^P dP = \int_R^r \frac{4G\rho^2\pi}{3}r\,dr$

$-P = \frac{4G\rho^2\pi}{3\times 2}\left[r^2 - R^2\right]$

$P = \frac{2G\rho^2\pi}{3}\left[R^2 - r^2\right] \Rightarrow P = c(R^2 - r^2)$

$r = \frac{3R}{4}$: $P_1 = c\left(R^2 - \frac{9R^2}{16}\right) = c\frac{7R^2}{16}$

$r = \frac{2R}{3}$: $P_2 = c\left(R^2 - \frac{4R^2}{9}\right) = c\frac{5R^2}{9}$

$\frac{P_1}{P_2} = \frac{63}{80}$

$r = \frac{3R}{5}$: $P_3 = c\left(R^2 - \frac{9}{25}R^2\right) = c\frac{16R^2}{25}$

$r = \frac{2R}{5}$: $P_4 = c\left(R^2 - \frac{4R^2}{25}\right) = c\frac{21R^2}{25}$

$\frac{P_3}{P_4} = \frac{16}{21}$


---

## Q14 · Electrostatic Potential and Capacitance · OK · PDF page 8

A parallel plate capacitor having plates of area $S$ and plate separation $d$, has capacitance $C_1$ in air. When two dielectrics of different relative permittivities ($\varepsilon_1 = 2$ and $\varepsilon_2 = 4$) are introduced between the two plates as shown in the figure, the capacitance becomes $C_2$. The ratio $\frac{C_2}{C_1}$ is

<img src="images/jeeadv-2015-p2-phy-q14/1.png" alt="a parallel plate capacitor with plate separation d and plate area S: the lower half of the area (S/2) is filled with dielectric of permittivity epsilon 1 across the full separation d; the upper half (S/2) has dielectric epsilon 2 over half of the separation (d/2) and epsilon 1 over the other half">

- **(A)** 6/5
- **(B)** 5/3
- **(C)** 7/5
- **(D)** 7/3 ✅

**Answer:** D

**Solution:**

The capacitor is equivalent to $C$ and $C'$ in series, in parallel with $C''$.

$C_1 = \frac{\epsilon_0 A}{d}$

$C = \frac{2\epsilon_0\frac{S}{2}}{\frac{d}{2}} = \frac{2\epsilon_0 S}{d}$

$C' = \frac{4\epsilon_0\frac{S}{2}}{\frac{d}{2}} = \frac{4\epsilon_0 S}{d}$

$C'' = \frac{2\epsilon_0\frac{S}{2}}{d} = \frac{\epsilon_0 S}{d}$

$C_2 = \frac{CC'}{C + C'} + C'' = \frac{4}{3}\frac{\epsilon_0 S}{d} + \frac{\epsilon_0 S}{d} = \frac{7}{3}\frac{\epsilon_0 S}{d}$

$\frac{C_2}{C_1} = \frac{7}{3}$


---

## Q15 · Thermodynamics · OK · PDF page 9

An ideal monoatomic gas is confined in a horizontal cylinder by a spring loaded piston (as shown in the figure). Initially the gas is at temperature $T_1$, pressure $P_1$ and volume $V_1$ and the spring is in its relaxed state. The gas is then heated very slowly to temperature $T_2$, pressure $P_2$ and volume $V_2$. During this process the piston moves out by a distance $x$. Ignoring the friction between the piston and the cylinder, the correct statement(s) is(are)

<img src="images/jeeadv-2015-p2-phy-q15/1.png" alt="a horizontal cylinder with gas on the left, a movable piston, and a spring between the piston and the fixed wall on the right">

- **(A)** If $V_2 = 2V_1$ and $T_2 = 3T_1$, then the energy stored in the spring is $\frac{1}{4}P_1V_1$ ✅
- **(B)** If $V_2 = 2V_1$ and $T_2 = 3T_1$, then the change in internal energy is $3P_1V_1$ ✅
- **(C)** If $V_2 = 3V_1$ and $T_2 = 4T_1$, then the work done by the gas is $\frac{7}{3}P_1V_1$ ✅
- **(D)** If $V_2 = 3V_1$ and $T_2 = 4T_1$, then the heat supplied to the gas is $\frac{17}{6}P_1V_1$

**Answer:** A, B, C

**Solution:**

(A) $P = P_1 + \frac{Kx}{A}$

$P_2 = \frac{3}{2}P_1 \Rightarrow x = \frac{V_1}{A}$

$\frac{3P_1}{2} = P_1 + \frac{Kx}{A}$, so $Kx = \frac{P_1A}{2}$

Energy of spring $= \frac{1}{2}Kx^2 = \frac{P_1A}{4}x = \frac{P_1V_1}{4}$

(B) $\Delta U = \frac{f}{2}(P_2V_2 - P_1V_1) = 3P_1V_1$

(C) $P_f = \frac{4P_1}{3}$, $Kx = \frac{P_1}{3}A$, $x = \frac{2V_1}{A}$

$W_{gas} = W_{P_{atm}} + W_{spring} = P_1Ax + \frac{1}{2}Kx\cdot x = P_1A\frac{2V_1}{A} + \frac{1}{2}\frac{P_1A}{3}\frac{2V_1}{A} = 2P_1V_1 + \frac{P_1V_1}{3} = \frac{7P_1V_1}{3}$

(D) $\Delta Q = W + \Delta U = \frac{7P_1V_1}{3} + \frac{3}{2}(P_2V_2 - P_1V_1) = \frac{7P_1V_1}{3} + \frac{3}{2}\left(\frac{4}{3}P_1\cdot 3V_1 - P_1V_1\right) = \frac{7P_1V_1}{3} + \frac{9}{2}P_1V_1 = \frac{41P_1V_1}{6}$


---

## Q16 · Nuclei · OK · PDF page 10

A fission reaction is given by ${}^{236}_{92}\mathrm{U} \to {}^{140}_{54}\mathrm{Xe} + {}^{94}_{38}\mathrm{Sr} + x + y$, where $x$ and $y$ are two particles. Considering ${}^{236}_{92}\mathrm{U}$ to be at rest, the kinetic energies of the products are denoted by $K_{\mathrm{Xe}}$, $K_{\mathrm{Sr}}$, $K_x$ (2 MeV) and $K_y$ (2 MeV), respectively. Let the binding energies per nucleon of ${}^{236}_{92}\mathrm{U}$, ${}^{140}_{54}\mathrm{Xe}$ and ${}^{94}_{38}\mathrm{Sr}$ be 7.5 MeV, 8.5 MeV and 8.5 MeV, respectively. Considering different conservation laws, the correct option(s) is(are)

- **(A)** $x = n,\ y = n,\ K_{\mathrm{Sr}} = 129$ MeV, $K_{\mathrm{Xe}} = 86$ MeV ✅
- **(B)** $x = p,\ y = e^{-},\ K_{\mathrm{Sr}} = 129$ MeV, $K_{\mathrm{Xe}} = 86$ MeV
- **(C)** $x = p,\ y = n,\ K_{\mathrm{Sr}} = 129$ MeV, $K_{\mathrm{Xe}} = 86$ MeV
- **(D)** $x = n,\ y = n,\ K_{\mathrm{Sr}} = 86$ MeV, $K_{\mathrm{Xe}} = 129$ MeV

**Answer:** A

**Solution:**

${}^{236}_{92}\mathrm{U} \to {}^{140}_{54}\mathrm{Xe} + {}^{94}_{38}\mathrm{Sr} + {}^{1}_{0}x + {}^{1}_{0}y$, so $x = y = n$.

$Q = 236\times 7.5 - (140\times 8.5 + 94\times 8.5) = 1770 - (1190 + 799) = 219$ MeV

In (A) and (D) energy and charge conservation is followed:

$Q = K_{\mathrm{Xe}} + K_{\mathrm{Sr}} + K_x + K_y = 129 + 86 + 4 = 219$

In (D): $p_{\mathrm{Xe}} > p_{\mathrm{Sr}} + p_x + p_y$, so conservation of momentum will not hold.


---

## Q17 · Moving Charges and Magnetism · OK · PDF page 12

In a thin rectangular metallic strip a constant current $I$ flows along the positive $x$-direction, as shown in the figure. The length, width and thickness of the strip are $l$, $w$ and $d$, respectively. A uniform magnetic field $\vec{B}$ is applied on the strip along the positive $y$-direction. Due to this, the charge carriers experience a net deflection along the $z$-direction. This results in accumulation of charge carriers on the surface $PQRS$ and appearance of equal and opposite charges on the face opposite to $PQRS$. A potential difference along the $z$-direction is thus developed. Charge accumulation continues until the magnetic force is balanced by the electric force. The current is assumed to be uniformly distributed on the cross section of the strip and carried by electrons.

<img src="images/jeeadv-2015-p2-phy-q17/1.png" alt="a thin rectangular metallic strip of length l, width w and thickness d with current I entering and leaving along the x direction; points K (top face) and M (front face); axes x to the right, y up, z towards the viewer; the corners P, Q, R, S are labelled">

Consider two different metallic strips (1 and 2) of the same material. Their lengths are the same, widths are $w_1$ and $w_2$ and thicknesses are $d_1$ and $d_2$, respectively. Two points $K$ and $M$ are symmetrically located on the opposite faces parallel to the $x$-$y$ plane (see figure). $V_1$ and $V_2$ are the potential differences between $K$ and $M$ in strips 1 and 2, respectively. Then, for a given current $I$ flowing through them in a given magnetic field strength $B$, the correct statement(s) is(are)

- **(A)** If $w_1 = w_2$ and $d_1 = 2d_2$, then $V_2 = 2V_1$ ✅
- **(B)** If $w_1 = w_2$ and $d_1 = 2d_2$, then $V_2 = V_1$
- **(C)** If $w_1 = 2w_2$ and $d_1 = d_2$, then $V_2 = 2V_1$
- **(D)** If $w_1 = 2w_2$ and $d_1 = d_2$, then $V_2 = V_1$ ✅

**Answer:** A, D

**Solution:**

$qvB = \frac{q(V_M - V_K)}{w}$, where $v$ is the velocity of the electrons.

$V_M - V_K = wvB$

$I = neAv = ne(wd)v$, so $wv = \frac{I}{ned}$

$V_M - V_K = \frac{I}{ned}B$

(A) $w_1 = w_2,\ d_1 = 2d_2 \Rightarrow V_2 = 2V_1$

(D) $w_1 = 2w_2,\ d_1 = d_2 \Rightarrow V_1 = V_2$


---

## Q18 · Moving Charges and Magnetism · OK · PDF page 12

In a thin rectangular metallic strip a constant current $I$ flows along the positive $x$-direction, as shown in the figure. The length, width and thickness of the strip are $l$, $w$ and $d$, respectively. A uniform magnetic field $\vec{B}$ is applied on the strip along the positive $y$-direction. Due to this, the charge carriers experience a net deflection along the $z$-direction. This results in accumulation of charge carriers on the surface $PQRS$ and appearance of equal and opposite charges on the face opposite to $PQRS$. A potential difference along the $z$-direction is thus developed. Charge accumulation continues until the magnetic force is balanced by the electric force. The current is assumed to be uniformly distributed on the cross section of the strip and carried by electrons.

<img src="images/jeeadv-2015-p2-phy-q18/1.png" alt="a thin rectangular metallic strip of length l, width w and thickness d with current I entering and leaving along the x direction; points K (top face) and M (front face); axes x to the right, y up, z towards the viewer; the corners P, Q, R, S are labelled">

Consider two different metallic strips (1 and 2) of same dimensions (length $l$, width $w$ and thickness $d$) with carrier densities $n_1$ and $n_2$, respectively. Strip 1 is placed in magnetic field $B_1$ and strip 2 is placed in magnetic field $B_2$, both along positive $y$-directions. Then $V_1$ and $V_2$ are the potential differences developed between $K$ and $M$ in strips 1 and 2, respectively. Assuming that the current $I$ is the same for both the strips, the correct option(s) is(are)

- **(A)** If $B_1 = B_2$ and $n_1 = 2n_2$, then $V_2 = 2V_1$ ✅
- **(B)** If $B_1 = B_2$ and $n_1 = 2n_2$, then $V_2 = V_1$
- **(C)** If $B_1 = 2B_2$ and $n_1 = n_2$, then $V_2 = 0.5V_1$ ✅
- **(D)** If $B_1 = 2B_2$ and $n_1 = n_2$, then $V_2 = V_1$

**Answer:** A, C

**Solution:**

$V_M - V_K = \frac{IB}{ned}$

(A) $n_1 = 2n_2,\ B_1 = B_2 \Rightarrow V_2 = 2V_1$ (correct)

(C) $B_1 = 2B_2,\ n_1 = n_2 \Rightarrow V_1 = 2V_2$, so $V_2 = 0.5V_1$ (correct)


---

## Q19 · Ray Optics and Optical Instruments · OK · PDF page 13

Light guidance in an optical fiber can be understood by considering a structure comprising of thin solid glass cylinder of refractive index $n_1$ surrounded by a medium of lower refractive index $n_2$. The light guidance in the structure takes place due to successive total internal reflections at the interface of the media $n_1$ and $n_2$ as shown in the figure. All rays with the angle of incidence $i$ less than a particular value $i_m$ are confined in the medium of refractive index $n_1$. The numerical aperture (NA) of the structure is defined as $\sin i_m$.

<img src="images/jeeadv-2015-p2-phy-q19/1.png" alt="an optical fibre: a core of refractive index n1 inside a cladding of index n2, with n1 greater than n2; a ray enters from air at angle of incidence i and travels along the core by successive total internal reflections at angle theta to the normal">

For two structures namely $S_1$ with $n_1 = \sqrt{45}/4$ and $n_2 = 3/2$, and $S_2$ with $n_1 = 8/5$ and $n_2 = 7/5$ and taking the refractive index of water to be 4/3 and that of air to be 1, the correct option(s) is(are)

- **(A)** NA of $S_1$ immersed in water is the same as that of $S_2$ immersed in a liquid of refractive index $\frac{16}{3\sqrt{15}}$ ✅
- **(B)** NA of $S_1$ immersed in liquid of refractive index $\frac{6}{\sqrt{15}}$ is the same as that of $S_2$ immersed in water
- **(C)** NA of $S_1$ placed in air is the same as that of $S_2$ immersed in liquid of refractive index $\frac{4}{\sqrt{15}}$ ✅
- **(D)** NA of $S_1$ placed in air is the same as that of $S_2$ placed in water

**Answer:** A, C

> ⚠️ Resonance prints option (B) with the refractive index 16/√15; the official paper prints 6/√15. Official wording used; the answer (A) and (C) is unaffected.

**Solution:**

$n_s\sin i_m = n_1\sin(90^\circ - c)$, $\sin c = \frac{n_2}{n_1}$, where $n_s$ is the refractive index of the surroundings.

$\mathrm{NA} = \sin i_m = \frac{n_1}{n_s}\sqrt{1 - \frac{n_2^2}{n_1^2}} = \frac{1}{n_s}\sqrt{n_1^2 - n_2^2}$

For $S_1$ in air: $\mathrm{NA} = \frac{1}{1}\sqrt{\frac{45}{16} - \frac{9}{4}} = \frac{3}{4}$

For $S_1$ in $n_s = \frac{6}{\sqrt{15}}$: $\mathrm{NA} = \frac{\sqrt{15}}{6}\sqrt{\frac{45}{16} - \frac{9}{4}} = \frac{3\sqrt{15}}{24}$

For $S_1$ in water: $\mathrm{NA} = \frac{1}{(4/3)}\sqrt{\frac{45}{16} - \frac{9}{4}} = \frac{3}{4}\left(\frac{3}{4}\right) = \frac{9}{16}$

For $S_2$ in air: $\mathrm{NA} = \frac{1}{1}\sqrt{\frac{64}{25} - \frac{49}{25}} = \frac{\sqrt{15}}{5}$

For $S_2$ in water: $\mathrm{NA} = \frac{1}{(4/3)}\sqrt{\frac{64}{25} - \frac{49}{25}} = \frac{3}{4}\frac{\sqrt{15}}{5}$

For $S_2$ in $n_s = \frac{16}{3\sqrt{15}}$: $\mathrm{NA} = \frac{3\sqrt{15}}{16}\frac{\sqrt{15}}{5} = \frac{9}{16}$

For $S_2$ in $n_s = \frac{4}{\sqrt{15}}$: $\mathrm{NA} = \frac{\sqrt{15}}{4}\sqrt{\frac{64}{25} - \frac{49}{25}} = \frac{\sqrt{15}}{4}\frac{\sqrt{15}}{5} = \frac{3}{4}$


---

## Q20 · Ray Optics and Optical Instruments · OK · PDF page 13

Light guidance in an optical fiber can be understood by considering a structure comprising of thin solid glass cylinder of refractive index $n_1$ surrounded by a medium of lower refractive index $n_2$. The light guidance in the structure takes place due to successive total internal reflections at the interface of the media $n_1$ and $n_2$ as shown in the figure. All rays with the angle of incidence $i$ less than a particular value $i_m$ are confined in the medium of refractive index $n_1$. The numerical aperture (NA) of the structure is defined as $\sin i_m$.

<img src="images/jeeadv-2015-p2-phy-q20/1.png" alt="an optical fibre: a core of refractive index n1 inside a cladding of index n2, with n1 greater than n2; a ray enters from air at angle of incidence i and travels along the core by successive total internal reflections at angle theta to the normal">

If two structures of same cross-sectional area, but different numerical apertures $NA_1$ and $NA_2$ ($NA_2 \lt NA_1$) are joined longitudinally, the numerical aperture of the combined structure is

- **(A)** $\frac{NA_1 NA_2}{NA_1 + NA_2}$
- **(B)** $NA_1 + NA_2$
- **(C)** $NA_1$
- **(D)** $NA_2$ ✅

**Answer:** D

**Solution:**

$\mathrm{NA} = \frac{1}{n_s}\sqrt{n_1^2 - n_2^2}$

$NA_2 \lt NA_1$. Therefore the numerical aperture of the combined structure is equal to the lesser of the two numerical apertures, which is $NA_2$.
