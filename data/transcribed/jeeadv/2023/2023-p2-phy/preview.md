# JEE Advanced 2023 Paper 2 · Physics

17 questions, 2 flagged for review. ✅ marks the correct option. Source: `data/raw/jeeadv/2023/paper2/resonance_physics-v2.pdf`


---

## Q1 · Electrostatic Potential and Capacitance · OK · PDF page 3

An electric dipole is formed by two charges $+q$ and $-q$ located in $xy$-plane at (0, 2) mm and (0, &minus;2) mm, respectively, as shown in the figure. The electric potential at point P (100, 100) mm due to the dipole is $V_0$. The charges $+q$ and $-q$ are then moved to the points (&minus;1, 2) mm and (1, &minus;2) mm, respectively. What is the value of electric potential at P due to the new dipole?

<img src="images/jeeadv-2023-p2-phy-q1/1.png" alt="the xy-plane with the charge +q at (0, 2) mm and -q at (0, -2) mm, the new positions (-1, 2) mm and (1, -2) mm, and the point P (100, 100) mm">

- **(A)** $V_0/4$
- **(B)** $V_0/2$ ✅
- **(C)** $V_0/\sqrt{2}$
- **(D)** $3V_0/4$

**Answer:** B

**Solution:**

$\vec{p}_1 = q \times 4 \times 10^{-3}\,\hat{j}$

$V_{\text{at }(100,100)\text{ mm}},\ V_0 = \frac{K\vec{p}_1\cdot\vec{r}_1}{|\vec{r}_1|^3}$

$V_0 = \frac{9\times10^9 \times q\,[4\times10^{-3}\,\hat{j}]\cdot(0.1\hat{i}+0.1\hat{j})}{\left(\sqrt{(0.1)^2+(0.1)^2}\right)^3}$

$V_0 = \frac{9\times10^9 \times q\,[0.4\times10^{-3}]}{(0.1)^2\times 2\sqrt{2}}$

Now +q and &minus;q are moved to (&minus;1, 2) mm and (1, &minus;2) mm.

$\vec{p} = q\,[-2\hat{i}+4\hat{j}]\times10^{-3}$

$\vec{r}_1 = 0.1\,\hat{i}+0.1\,\hat{j}$

$V = \frac{9\times10^9(\vec{p}\cdot\vec{r}_1)}{|\vec{r}_1|^3} = \frac{9\times10^9\times q\,[-0.2+0.4]\times10^{-3}}{\left(\sqrt{(0.1)^2+(0.1)^2}\right)^3}$

$V = \frac{9\times10^9\times q\,[0.2]\times10^{-3}}{(0.1)^2\times2\sqrt{2}} \Rightarrow V = \frac{V_0}{2}$


---

## Q2 · Units and Measurement · OK · PDF page 4

Young's modulus of elasticity $Y$ is expressed in terms of three derived quantities, namely, the gravitational constant $G$, Planck's constant $h$ and the speed of light $c$, as $Y = c^{\alpha}h^{\beta}G^{\gamma}$. Which of the following is the correct option?

- **(A)** $\alpha = 7,\ \beta = -1,\ \gamma = -2$ ✅
- **(B)** $\alpha = -7,\ \beta = -1,\ \gamma = -2$
- **(C)** $\alpha = 7,\ \beta = -1,\ \gamma = 2$
- **(D)** $\alpha = -7,\ \beta = 1,\ \gamma = -2$

**Answer:** A

**Solution:**

$Y = c^{\alpha}h^{\beta}G^{\gamma}$

$= [LT^{-1}]^{\alpha}\,[M^1L^2T^{-1}]^{\beta}\left[\frac{MLT^{-2}L^2}{M^2}\right]^{\gamma}$

$= [LT^{-1}]^{\alpha}\,[M^1L^2T^{-1}]^{\beta}\,[M^{-1}L^3T^{-2}]^{\gamma}$

$M^1L^{-1}T^{-2} = M^{\beta-\gamma}\,L^{\alpha+2\beta+3\gamma}\,T^{-\alpha-\beta-2\gamma}$

$\beta-\gamma = 1 \quad \ldots(1)$

$\alpha+2\beta+3\gamma = -1 \quad \ldots(2)$

$\alpha+\beta+2\gamma = 2 \quad \ldots(3)$

Equation (2) &minus; (3): $\beta+\gamma = -3$

With $\beta-\gamma = 1$: $2\beta = -2$, so $\beta = -1$ and $\gamma = -2$.

$\alpha = 2-\beta-2\gamma = 2+1-2(-2) = 3+4 = 7$


---

## Q3 · Motion in a Plane · OK · PDF page 4

A particle of mass $m$ is moving in the $xy$-plane such that its velocity at a point $(x, y)$ is given as $\vec{v} = \alpha(y\hat{x}+2x\hat{y})$, where $\alpha$ is a non-zero constant. What is the force $\vec{F}$ acting on the particle?

- **(A)** $\vec{F} = 2m\alpha^2(x\hat{x}+y\hat{y})$ ✅
- **(B)** $\vec{F} = m\alpha^2(y\hat{x}+2x\hat{y})$
- **(C)** $\vec{F} = 2m\alpha^2(y\hat{x}+x\hat{y})$
- **(D)** $\vec{F} = m\alpha^2(x\hat{x}+2y\hat{y})$

**Answer:** A

**Solution:**

$\vec{v} = \alpha(y\,\hat{x}+2x\,\hat{y})$

$\Rightarrow v_x = \frac{dx}{dt} = \alpha y$ and $v_y = \frac{dy}{dt} = 2\alpha x$

$\vec{a} = \frac{d\vec{v}}{dt} = \alpha\frac{dy}{dt}\hat{x}+2\alpha\frac{dx}{dt}\hat{y} = [(\alpha)(2\alpha x)\,\hat{x}+2\alpha(\alpha y)\,\hat{y}]$

$\vec{a} = [(2\alpha^2x)\,\hat{x}+2(\alpha^2y)\,\hat{y}]$

$\vec{a} = 2\alpha^2(x\,\hat{x}+y\,\hat{y})$

$\vec{F}_{net} = m\vec{a} = 2m\alpha^2(x\,\hat{x}+y\,\hat{y})$


---

## Q4 · Kinetic Theory · OK · PDF page 5

An ideal gas is in thermodynamic equilibrium. The number of degrees of freedom of a molecule of the gas is $n$. The internal energy of one mole of the gas is $U_n$ and the speed of sound in the gas is $v_n$. At a fixed temperature and pressure, which of the following is the correct option?

- **(A)** $v_3 \lt v_6$ and $U_3 \gt U_6$
- **(B)** $v_5 \gt v_3$ and $U_3 \gt U_5$
- **(C)** $v_5 \gt v_7$ and $U_5 \lt U_7$ ✅
- **(D)** $v_6 \lt v_7$ and $U_6 \lt U_7$

**Answer:** C

**Solution:**

$v = \sqrt{\frac{\gamma RT}{M_0}}$ where $\gamma = 1+\frac{2}{n}$

and $U = \frac{nRT}{2}$

If $n$ is more, $\gamma$ will be less, so $v_{sound}$ will also be less, but the internal energy $U$ will be more.


---

## Q5 · Wave Optics · OK · PDF page 5

A monochromatic light wave is incident normally on a glass slab of thickness $d$, as shown in the figure. The refractive index of the slab increases linearly from $n_1$ to $n_2$ over the height $h$. Which of the following statement(s) is(are) true about the light wave emerging out of the slab?

<img src="images/jeeadv-2023-p2-phy-q5/1.png" alt="a monochromatic light wave with vertical dashed wavefronts moving right towards a glass slab of thickness d whose refractive index increases from n1 at the bottom to n2 at the top over a height h, with n2 greater than n1">

- **(A)** It will deflect up by an angle $\tan^{-1}\left[\frac{(n_2^2-n_1^2)d}{2h}\right]$.
- **(B)** It will deflect up by an angle $\tan^{-1}\left[\frac{(n_2-n_1)d}{h}\right]$. ✅
- **(C)** It will not deflect.
- **(D)** The deflection angle depends only on $(n_2-n_1)$ and not on the individual values of $n_1$ and $n_2$. ✅

**Answer:** B, D

**Solution:**

<img src="images/jeeadv-2023-p2-phy-q5/2.png" alt="the slab of thickness d with the wavefront tilted after emerging: points A at the bottom and B at the top, the distance S1 travelled by the wavefront at B, the extra path (n2 - n1)d and the tilt angle theta">

At A the wavefront reaches the end of the slab in time $t$:

$t = \frac{d}{c/n_1} = \frac{n_1d}{c}$

In time $t$ the wavefront at B travels $S_1$: $S_1 = \frac{c}{n_2}\times\frac{n_1d}{c} \Rightarrow \frac{dn_1}{n_2}$

When the wavefront at B reaches the end of the slab, a further time $t_1$ passes:

$t_1 = \left(\frac{d-S_1}{c}\right)n_2 = \left[d-\frac{dn_1}{n_2}\right]\frac{n_2}{c} \Rightarrow \frac{d[n_2-n_1]}{c}$

In time $t_1$ the wavefront at A travels $S_2 = ct_1 = d[n_2-n_1]$

$\tan\theta = \frac{(n_2-n_1)d}{h} \Rightarrow \theta = \tan^{-1}\frac{(n_2-n_1)d}{h}$


---

## Q6 · System of Particles and Rotational Motion · OK · PDF page 6

An annular disk of mass $M$, inner radius $a$ and outer radius $b$ is placed on a horizontal surface with coefficient of friction $\mu$, as shown in the figure. At some time, an impulse $\mathcal{J}_0\,\hat{x}$ is applied at a height $h$ above the center of the disk. If $h = h_m$ then the disk rolls without slipping along the $x$-axis. Which of the following statement(s) is(are) correct?

<img src="images/jeeadv-2023-p2-phy-q6/1.png" alt="an annular disk with inner radius a and outer radius b on a horizontal surface, an impulse J0 applied to the right at a height h above the centre, and x and z axes">

- **(A)** For $\mu \neq 0$ and $a \to 0$, $h_m = b/2$. ✅
- **(B)** For $\mu \neq 0$ and $a \to b$, $h_m = b$. ✅
- **(C)** For $h = h_m$, the initial angular velocity does <b>not</b> depend on the inner radius $a$. ✅
- **(D)** For $\mu = 0$ and $h = 0$, the wheel always slides without rolling. ✅

**Answer:** A, B, C, D

**Solution:**

Angular impulse about CM $= \Delta L$

$\mathcal{J}_0h = I_{cm}\,\omega \Rightarrow \omega = \frac{\mathcal{J}_0h}{I_{cm}}$

Linear impulse $= \Delta P$: $\mathcal{J}_0 = MV-0 \Rightarrow V = \frac{\mathcal{J}_0}{M}$

As the disc is in pure rolling, $V = \omega b$, so $\omega = \frac{V}{b} = \frac{\mathcal{J}_0}{Mb}$.

$\omega$ is independent of the radius $a$. (C)

If $a \to b$, the annular disc is a ring of radius $b$, $I_{cm} = Mb^2$:

$\omega = \frac{\mathcal{J}_0h}{Mb^2}$, and $\frac{\mathcal{J}_0}{Mb} = \frac{\mathcal{J}_0h}{Mb^2} \Rightarrow h = b$, so $h_m = b$. (B)

If $h = 0$ and $\mu = 0$: as $h = 0$, $\omega = \frac{\mathcal{J}_0h}{Mb^2} = 0$ but $V = \frac{\mathcal{J}_0}{M}$. The wheel always slides without rolling. (D)

If $a \to 0$, the annular disc is a disc of radius $b$, $I_{cm} = \frac{Mb^2}{2}$:

$\omega = \frac{\mathcal{J}_0h\times2}{Mb^2}$, and $\frac{\mathcal{J}_0}{Mb} = \frac{\mathcal{J}_0h\times2}{Mb^2} \Rightarrow h = \frac{b}{2}$, so $h_m = \frac{b}{2}$. (A)


---

## Q7 · Electromagnetic Waves · OK · PDF page 8

The electric field associated with an electromagnetic wave propagating in a dielectric medium is given by $\vec{E} = 30(2\hat{x}+\hat{y})\sin\left[2\pi\left(5\times10^{14}t-\frac{10^7}{3}z\right)\right]$ V m<sup>&minus;1</sup>. Which of the following option(s) is(are) correct?

[Given: The speed of light in vacuum, $c = 3\times10^8$ m s<sup>&minus;1</sup>]

- **(A)** $B_x = -2\times10^{-7}\sin\left[2\pi\left(5\times10^{14}t-\frac{10^7}{3}z\right)\right]$ Wb m<sup>&minus;2</sup>. ✅
- **(B)** $B_y = 2\times10^{-7}\sin\left[2\pi\left(5\times10^{14}t-\frac{10^7}{3}z\right)\right]$ Wb m<sup>&minus;2</sup>.
- **(C)** The wave is polarized in the $xy$-plane with polarization angle $30^\circ$ with respect to the $x$-axis.
- **(D)** The refractive index of the medium is 2. ✅

**Answer:** A, D

> ⚠️ Resonance's working for (A) and (B) swaps which E component gives which B component; the official key (A, D) is used.

**Solution:**

(A) $(B_{x})_0 = \frac{(E_y)_0}{c}$ in magnitude $= \frac{60}{3\times10^8} = 2\times10^{-7}$

(B) $(B_{y})_0 = \frac{(E_x)_0}{c}$ in magnitude $= \frac{30}{3\times10^8} = 1\times10^{-7}$

(C) The wave is polarized in the $x$&ndash;$y$ plane, and the polarization angle is $\tan^{-1}\left(\frac{1}{2}\right)$.

(D) Refractive index of the medium $= \frac{c}{v}$

$v = \frac{\omega}{k} = \frac{5\times10^{14}}{10^7/3} = 15\times10^7 = 1.5\times10^8$, so $\mu = \frac{c}{v} = 2$.


---

## Q8 · System of Particles and Rotational Motion · OK · PDF page 8

A thin circular coin of mass 5 gm and radius $4/3$ cm is initially in a horizontal $xy$-plane. The coin is tossed vertically up (+$z$ direction) by applying an impulse of $\sqrt{\frac{\pi}{2}}\times10^{-2}$ N-s at a distance $2/3$ cm from its center. The coin spins about its diameter and moves along the +$z$ direction. By the time the coin reaches back to its initial position, it completes $n$ rotations. The value of $n$ is \_\_\_\_.

[Given: The acceleration due to gravity $g = 10$ m s<sup>&minus;2</sup>]

<img src="images/jeeadv-2023-p2-phy-q8/1.png" alt="a thin circular coin of radius 4/3 cm lying in the horizontal xy-plane with an upward impulse applied 2/3 cm from the centre; g acts downwards and the axes x, y, z are shown">


**Answer:** 30 (± 0)

> ⚠️ Resonance's working is garbled in the last line (units mixed); the answer 30 agrees with the official key.

**Solution:**

$J = mv$

$Jd = \frac{MR^2}{4}\,\omega$

$\theta = \omega\left(\frac{2v}{g}\right) = \frac{4Jd}{MR^2}\left(\frac{2v}{g}\right)$

$2\pi n = \frac{4J^2}{M^2}\,\frac{2}{g}\,\frac{d}{R^2}$

$\pi n = \frac{4}{M^2}\times\frac{\pi}{2}\times\frac{10^{-4}}{10}\times\frac{2}{3}\times10^{-2}\times\frac{1}{R^2} = \frac{4}{3}\times\frac{10^{-7}\times10^6\times10^4}{25\times\frac{4}{3}\cdot\frac{4}{3}}\times1000 = \frac{3\times1000}{100} = 30$


---

## Q9 · Electromagnetic Induction · OK · PDF page 9

A rectangular conducting loop of length 4 cm and width 2 cm is in the $xy$-plane, as shown in the figure. It is being moved away from a thin and long conducting wire along the direction $\frac{\sqrt{3}}{2}\hat{x}+\frac{1}{2}\hat{y}$ with a constant speed v. The wire is carrying a steady current $I = 10$ A in the positive $x$-direction. A current of 10 $\mu$A flows through the loop when it is at a distance $d = 4$ cm from the wire. If the resistance of the loop is $0.1\ \Omega$, then the value of v is \_\_\_\_ m s<sup>&minus;1</sup>.

[Given: The permeability of free space $\mu_0 = 4\pi\times10^{-7}$ N A<sup>&minus;2</sup>]

<img src="images/jeeadv-2023-p2-phy-q9/1.png" alt="a rectangular loop 2 cm wide and 4 cm long in the xy-plane at distance d above a long wire carrying current I = 10 A along +x, moving with velocity v up and to the right">


**Answer:** 4 (± 0)

**Solution:**

<img src="images/jeeadv-2023-p2-phy-q9/2.png" alt="the loop with corners A, B, C, D (width 2 cm, height 4 cm) at 4 cm above the wire carrying I = 10 A">

Induced emf in AB $= (\vec{V}\times\vec{B})\cdot\vec{\ell}$, where the component of velocity perpendicular to the wire is $V\times\frac{1}{2}$.

$B = \frac{\mu_0 i}{2\pi r} = \frac{4\pi\times10^{-7}\times10}{2\pi\times4\times10^{-2}} = \frac{1}{2}\times10^{-4}$ T

emf in AB $= e_1 = B\times\frac{V}{2}\times2\times10^{-2}$ V $= \frac{1}{2}\times10^{-4}\times\frac{1}{2}\times2\times10^{-2}\times V = \frac{V}{2}\times10^{-6}$ volt

Induced emf in CD $= e_2 = B\times\frac{V}{2}\times2\times10^{-2}$ V, with $B = \frac{\mu_0 i}{2\pi(8\times10^{-2})} = \frac{1}{4}\times10^{-4}$ T, so $e_2 = V\times\frac{1}{4}\times10^{-6}$ V

The emfs in BC and AD are equal and cancel around the loop.

emf in loop $= e_1-e_2+e-e = e_1-e_2 = \frac{V}{2}\times10^{-6}-\frac{1}{4}\times10^{-6}\times V = \frac{V}{4}\times10^{-6}$

Resistance of loop $= 0.1\ \Omega$

Current in loop $I = \frac{V\times10^{-6}}{4\times0.1} = \frac{10}{4}\times V\ \mu$A

$\frac{10V}{4} = 10 \Rightarrow V = 4$ m/s


---

## Q10 · Waves · OK · PDF page 11

A string of length 1 m and mass $2\times10^{-5}$ kg is under tension $T$. When the string vibrates, two successive harmonics are found to occur at frequencies 750 Hz and 1000 Hz. The value of tension $T$ is \_\_\_\_ Newton.


**Answer:** 5 (± 0)

**Solution:**

$\frac{V}{2\ell} = 1000-750 = 250$

$V = 2\times1\times250 = 500$ m/s

$\sqrt{\frac{T}{m}} = 500$ (with $m$ the mass per unit length)

$T = (500)^2\,m = 500\times500\times2\times10^{-5} = 25\times2\times10^{-1} = 5$ N


---

## Q11 · Mechanical Properties of Fluids · OK · PDF page 11

An incompressible liquid is kept in a container having a weightless piston with a hole. A capillary tube of inner radius 0.1 mm is dipped vertically into the liquid through the airtight piston hole, as shown in the figure. The air in the container is isothermally compressed from its original volume $V_0$ to $\frac{100}{101}V_0$ with the movable piston. Considering air as an ideal gas, the height ($h$) of the liquid column in the capillary above the liquid level in cm is \_\_\_\_.

[Given: Surface tension of the liquid is 0.075 N m<sup>&minus;1</sup>, atmospheric pressure is $10^5$ N m<sup>&minus;2</sup>, acceleration due to gravity ($g$) is 10 m s<sup>&minus;2</sup>, density of the liquid is $10^3$ kg m<sup>&minus;3</sup> and contact angle of capillary surface with the liquid is zero]

<img src="images/jeeadv-2023-p2-phy-q11/1.png" alt="a container of liquid under a movable weightless piston with air above and below it, and a vertical capillary tube dipping through the piston into the liquid with the liquid column of height h in it">


**Answer:** 25 (± 0)

**Solution:**

$T$ = constant $\Rightarrow PV$ = constant

$P \propto \frac{1}{V}$. The volume becomes $\frac{100}{101}$ times, so the pressure becomes $\frac{101}{100}$ times $= 1.01$ times $\Rightarrow P_f = 1.01\,P_0$

<img src="images/jeeadv-2023-p2-phy-q11/2.png" alt="the capillary tube in the liquid with the pressure 1.01 P0 outside at the liquid level and 1.01 P0 minus rho g h at the top of the column">

$P_0-\frac{2T}{R} = 1.01\,P_0-\rho gh \Rightarrow \rho gh = 0.01\,P_0+\frac{2T}{R}$

$(10^3)(10)\,h = (0.01)(10^5)+\frac{2\times0.075}{0.1\times10^{-3}} \Rightarrow h = \frac{2500}{10^4}$ m $= 25$ cm.


---

## Q12 · Nuclei · OK · PDF page 12

In a radioactive decay process, the activity is defined as $A = -\frac{dN}{dt}$, where $N(t)$ is the number of radioactive nuclei at time $t$. Two radioactive sources, $S_1$ and $S_2$ have same activity at time $t = 0$. At a later time, the activities of $S_1$ and $S_2$ are $A_1$ and $A_2$, respectively. When $S_1$ and $S_2$ have just completed their 3<sup>rd</sup> and 7<sup>th</sup> half-lives, respectively, the ratio $A_1/A_2$ is \_\_\_\_.


**Answer:** 16 (± 0)

**Solution:**

Activity after the $n^{th}$ half-life $= \frac{A_0}{2^n}$

$\frac{A_1}{A_2} = \frac{A_0/2^3}{A_0/2^7} = 2^4 = 16$


---

## Q13 · Thermodynamics · OK · PDF page 12

One mole of an ideal gas undergoes two different cyclic processes I and II, as shown in the P-V diagrams below. In cycle I, processes $a, b, c$ and $d$ are isobaric, isothermal, isobaric and isochoric, respectively. In cycle II, processes $a', b', c'$ and $d'$ are isothermal, isochoric, isobaric and isochoric, respectively. The total work done during cycle I is $W_I$ and that during cycle II is $W_{II}$. The ratio $W_I/W_{II}$ is \_\_\_\_.

<img src="images/jeeadv-2023-p2-phy-q13/1.png" alt="two P-V diagrams: cycle I with isobaric a at 4P0 from V0 to 2V0, isothermal b to 4V0, isobaric c at 2P0 back to V0 and isochoric d; cycle II with isothermal a' from V0 to 2V0, isochoric b' down to P0, isobaric c' back to V0 and isochoric d'">


**Answer:** 2 (± 0)

**Solution:**

$W_I = W_a+W_b+W_c+W_d$

$= 4P_0(2V_0-V_0)+(4P_0)(2V_0)\ln\frac{4V_0}{2V_0}+2P_0(V_0-4V_0)+0$

$= 8P_0V_0\ln2-2P_0V_0$

$W_{II} = W_{a'}+W_{b'}+W_{c'}+W_{d'}$

$= 4P_0V_0\ln\left(\frac{2V_0}{V_0}\right)+0+P_0(V_0-2V_0)+0$

$= 4P_0V_0\ln2-P_0V_0$

$\frac{W_I}{W_{II}} = \frac{2(4\ln2-1)}{(4\ln2-1)} = 2$


---

## Q14 · Waves · OK · PDF page 13

$S_1$ and $S_2$ are two identical sound sources of frequency 656 Hz. The source $S_1$ is located at $O$ and $S_2$ moves anti-clockwise with a uniform speed $4\sqrt{2}$ m s<sup>&minus;1</sup> on a circular path around $O$, as shown in the figure. There are three points $P$, $Q$ and $R$ on this path such that $P$ and $R$ are diametrically opposite while $Q$ is equidistant from them. A sound detector is placed at point $P$. The source $S_1$ can move along direction $OP$.

[Given: The speed of sound in air is 324 m s<sup>&minus;1</sup>]

<img src="images/jeeadv-2023-p2-phy-q14/1.png" alt="a circle with S1 at its centre O, the points R at the top, Q at the right and P at the bottom, and S2 on the circle between Q and P; S2 moves anti-clockwise">

When only $S_2$ is emitting sound and it is at $Q$, the frequency of sound measured by the detector in Hz is \_\_\_\_.


**Answer:** 648 (± 0)

**Solution:**

<img src="images/jeeadv-2023-p2-phy-q14/2.png" alt="S2 at Q moving upward with speed Vs, S1 at the centre and the detector at P at the bottom, the sound travelling from Q to the detector">

$f = \frac{V}{V+V_s\cos45^\circ}\times f_0$

$f = \frac{324}{324+4}\times656 = 648$


---

## Q15 · Waves · OK · PDF page 13

$S_1$ and $S_2$ are two identical sound sources of frequency 656 Hz. The source $S_1$ is located at $O$ and $S_2$ moves anti-clockwise with a uniform speed $4\sqrt{2}$ m s<sup>&minus;1</sup> on a circular path around $O$, as shown in the figure. There are three points $P$, $Q$ and $R$ on this path such that $P$ and $R$ are diametrically opposite while $Q$ is equidistant from them. A sound detector is placed at point $P$. The source $S_1$ can move along direction $OP$.

[Given: The speed of sound in air is 324 m s<sup>&minus;1</sup>]

<img src="images/jeeadv-2023-p2-phy-q15/1.png" alt="a circle with S1 at its centre O, the points R at the top, Q at the right and P at the bottom, and S2 on the circle between Q and P; S2 moves anti-clockwise">

Consider both sources emitting sound. When $S_2$ is at $R$ and $S_1$ approaches the detector with a speed 4 m s<sup>&minus;1</sup>, the beat frequency measured by the detector is \_\_\_\_ Hz.


**Answer:** 8.2 (± 0.2)

**Solution:**

<img src="images/jeeadv-2023-p2-phy-q15/2.png" alt="S2 at R moving to the left with speed Vs, S1 at the centre moving towards the detector at P with 4 m/s">

$f' = \frac{V}{V-V_s}\times f_0$

$f' = \frac{324}{324-4}\times656 = 664.2$

$f_{beats} = f'-f = 664.2-656 = 8.2$


---

## Q16 · Mechanical Properties of Fluids · BONUS · PDF page 15

A cylindrical furnace has height ($H$) and diameter ($D$) both 1 m. It is maintained at temperature 360 K. The air gets heated inside the furnace at constant pressure $P_a$ and its temperature becomes $T = 360$ K. The hot air with density $\rho$ rises up a vertical chimney of diameter $d = 0.1$ m and height $h = 9$ m above the furnace and exits the chimney (see the figure). As a result, atmospheric air of density $\rho_a = 1.2$ kg m<sup>&minus;3</sup>, pressure $P_a$ and temperature $T_a = 300$ K enters the furnace. Assume air as an ideal gas, neglect the variations in $\rho$ and $T$ inside the chimney and the furnace. Also ignore the viscous effects.

[Given: The acceleration due to gravity $g = 10$ m s<sup>&minus;2</sup> and $\pi = 3.14$]

<img src="images/jeeadv-2023-p2-phy-q16/1.png" alt="a cylindrical furnace of height H and diameter D with a thin vertical chimney of diameter d and height h above it; hot air of density rho, pressure Pa and temperature T inside, and atmospheric air of density rho\_a, pressure Pa and temperature Ta entering from below">

Considering the air flow to be streamline, the steady mass flow rate of air exiting the chimney is \_\_\_\_ gm s<sup>&minus;1</sup>.


**Answer:** 60.8 (± 0.05)

> ⚠️ The official key dropped this question (marks to all). The answer shown, 60.8, is Resonance's.

**Solution:**

<img src="images/jeeadv-2023-p2-phy-q16/2.png" alt="the furnace and chimney with the pressures at section (1) at the furnace and section (2) at the top of the chimney, atmospheric pressure PA at the base and PA minus rho\_air g (10) just above the chimney">

To compare the outer and inner air, $\rho = \frac{PM_0}{RT}$, so $\rho\propto\frac{1}{T} \Rightarrow \frac{\rho_1}{\rho_2} = \frac{T_2}{T_1}$

$\frac{\rho_1}{1.2} = \frac{300}{360} \Rightarrow \rho_{hot} = 1$ kg/m<sup>3</sup>

The pressure of the outer atmospheric air just above section (2) is $P_A-\rho_{air}g(10)$, so the pressure of the hot air coming out of section (2) will also be $P_A-\rho_{air}g(10)$.

Applying Bernoulli's equation between sections (1) and (2):

$P_A+\frac{1}{2}\rho v_1^2+\rho gh_1 = P_2+\frac{1}{2}\rho v_2^2+\rho gh_2$

$P_A+0+0 = (P_A-\rho_{air}g(10))+\frac{1}{2}\rho_{hot}v_2^2+\rho_{hot}g(9)$

$v_2 = \sqrt{60}$ m/s

Rate of mass flow $= \rho_{hot}Av_2 = (1)\left(\frac{\pi(0.1)^2}{4}\right)\sqrt{60} = 60.8$ gm/s


---

## Q17 · Mechanical Properties of Fluids · BONUS · PDF page 16

A cylindrical furnace has height ($H$) and diameter ($D$) both 1 m. It is maintained at temperature 360 K. The air gets heated inside the furnace at constant pressure $P_a$ and its temperature becomes $T = 360$ K. The hot air with density $\rho$ rises up a vertical chimney of diameter $d = 0.1$ m and height $h = 9$ m above the furnace and exits the chimney (see the figure). As a result, atmospheric air of density $\rho_a = 1.2$ kg m<sup>&minus;3</sup>, pressure $P_a$ and temperature $T_a = 300$ K enters the furnace. Assume air as an ideal gas, neglect the variations in $\rho$ and $T$ inside the chimney and the furnace. Also ignore the viscous effects.

[Given: The acceleration due to gravity $g = 10$ m s<sup>&minus;2</sup> and $\pi = 3.14$]

<img src="images/jeeadv-2023-p2-phy-q17/1.png" alt="a cylindrical furnace of height H and diameter D with a thin vertical chimney of diameter d and height h above it; hot air of density rho, pressure Pa and temperature T inside, and atmospheric air of density rho\_a, pressure Pa and temperature Ta entering from below">

When the chimney is closed using a cap at the top, a pressure difference $\Delta P$ develops between the top and the bottom surfaces of the cap. If the changes in the temperature and density of the hot air, due to the stoppage of air flow, are negligible then the value of $\Delta P$ is \_\_\_\_ N m<sup>&minus;2</sup>.


**Answer:** 20 (± 0)

> ⚠️ The official key dropped this question (marks to all). The answer shown, 20, is Resonance's.

**Solution:**

If the chimney is closed, we can apply fluid statics.

<img src="images/jeeadv-2023-p2-phy-q17/2.png" alt="the closed chimney with the pressure P\_top = PA minus rho\_air g (10) above the cap and PA minus rho\_hot g (10) = P\_bottom below it, and PA at the base of the furnace">

$P_{top} = P_A-\rho_{air}g(10)$, $P_{bottom} = P_A-\rho_{hot}g(10)$

$P_{bottom}-P_{top} = (\rho_{air}-\rho_{hot})g(10) = (1.2-1)(10)(10) = 20$ N/m<sup>2</sup>
