# JEE Advanced 2017 Paper 1 · Physics

18 questions, 0 flagged for review. ✅ marks the correct option. Source: `data/raw/jeeadv/2017/paper1/2017_1.pdf`


---

## Q1 · Kinetic Theory · OK · PDF page 1

A flat plate is moving normal to its plane through a gas under the action of a constant force $F$. The gas is kept at a very low pressure. The speed of the plate $v$ is much less than the average speed $u$ of the gas molecules. Which of the following options is/are true?

- **(A)** The pressure difference between the leading and trailing faces of the plate is proportional to $uv$ ✅
- **(B)** The resistive force experienced by the plate is proportional to $v$ ✅
- **(C)** The plate will continue to move with constant non-zero acceleration, at all times
- **(D)** At a later time the external force $F$ balances the resistive force ✅

**Answer:** A, B, D

**Solution:**

$u' = \alpha u$, $\alpha$ = constant

<img src="images/jeeadv-2017-p1-phy-q1/1.png" alt="the plate moving with speed v in the gas, the molecular velocities relative to the plate before and after collision, and the forces on the leading and trailing faces">

$F_{\text{leading}} = 2\rho A(u' + v)^2$

$F_{\text{trailing}} = 2\rho A(u' - v)^2$

$F_{\text{leading}} - F_{\text{trailing}} = 2\rho A(4u'v) = 8\rho A u'v$

Pressure difference $= \dfrac{F_{\text{leading}} - F_{\text{trailing}}}{\text{Area}} = 8\rho u'v = 8\rho\alpha uv$

Net force on plate $F_{\text{net}} = F - 8\rho A\alpha uv = \dfrac{m\,dv}{dt}$

After a long time $v$ will be sufficient so $F = 8\rho A\alpha uv$.

After that $v$ = constant, i.e. the plate will achieve terminal velocity.


---

## Q2 · System of Particles and Rotational Motion · OK · PDF page 2

A block of mass $M$ has a circular cut with a frictionless surface as shown. The block rests on the horizontal frictionless surface of a fixed table. Initially the right edge of the block is at $x = 0$, in a <i>co-ordinate system fixed to the table</i>. A point mass $m$ is released from rest at the topmost point of the path as shown and it slides down. When the mass loses contact with the block, its position is $x$ and the velocity is $v$. At that instant, which of the following options is/are correct?

<img src="images/jeeadv-2017-p1-phy-q2/1.png" alt="a block of mass M with a quarter-circular cut of radius R, a point mass m at the top of the cut, the right edge of the block at x = 0">

- **(A)** The position of the point mass $m$ is: $x = -\sqrt{2}\,\dfrac{mR}{M+m}$
- **(B)** The velocity of the point mass $m$ is: $v = \sqrt{\dfrac{2gR}{1+\frac{m}{M}}}$ ✅
- **(C)** The $x$ component of displacement of the center of mass of the block $M$ is: $-\dfrac{mR}{M+m}$ ✅
- **(D)** The velocity of the block $M$ is: $V = -\dfrac{m}{M}\sqrt{2gR}$

**Answer:** B, C

**Solution:**

If speed of point mass is $v$, then using conservation of linear momentum $V = \dfrac{mv}{M}$

$mgR = \dfrac{1}{2}mv^2 + \dfrac{1}{2}M\left(\dfrac{mv}{M}\right)^2$; $\quad mgR = \dfrac{1}{2}mv^2\left(1 + \dfrac{m}{M}\right)$

$v = \sqrt{\dfrac{2gR}{1 + \frac{m}{M}}}$; $\quad X_M = -\left(\dfrac{mR}{M+m}\right)$


---

## Q3 · Waves · OK · PDF page 3

A block $M$ hangs vertically at the bottom end of a uniform rope of constant mass per unit length. The top end of the rope is attached to a fixed rigid support at $O$. A transverse wave pulse (Pulse 1) of wavelength $\lambda_0$ is produced at point $O$ on the rope. The pulse takes time $T_{OA}$ to reach point $A$. If the wave pulse of wavelength $\lambda_0$ is produced at point $A$ (Pulse 2) without disturbing the position of $M$ it takes time $T_{AO}$ to reach point $O$. Which of the following options is/are correct?

<img src="images/jeeadv-2017-p1-phy-q3/1.png" alt="a rope hanging from a support at O with a block M at its bottom end A; Pulse 1 starts at O and Pulse 2 at A">

- **(A)** The time $T_{AO} = T_{OA}$ ✅
- **(B)** The velocities of the two pulses (Pulse 1 and Pulse 2) are the same at the midpoint of rope
- **(C)** The wavelength of Pulse 1 becomes longer when it reaches point $A$
- **(D)** The velocity of any pulse along the rope is independent of its frequency and wavelength ✅

**Answer:** A, D

**Solution:**

$V = \sqrt{\dfrac{T}{\mu}}$, so speed at any position will be same for both pulses, therefore time taken by both pulses will be same.

$\lambda f = v \Rightarrow \lambda = \dfrac{V}{f} \Rightarrow \lambda \propto V$, since when pulse 1 reaches at $A$, speed decreases therefore $\lambda$ decreases.

At mid point, magnitude of velocity is same, but direction will be opposite. Hence velocity will be in opposite direction.


---

## Q4 · Thermal Properties of Matter · OK · PDF page 4

A human body has a surface area of approximately $1\ \mathrm{m^2}$. The normal body temperature is 10 K above the surrounding room temperature $T_0$. Take the room temperature to be $T_0 = 300$ K. For $T_0 = 300$ K, the value of $\sigma T_0^4 = 460\ \mathrm{Wm^{-2}}$ (where $\sigma$ is the Stefan-Boltzmann constant). Which of the following options is/are correct?

- **(A)** The amount of energy radiated by the body in 1 second is close to 60 Joules
- **(B)** If the surrounding temperature reduces by a small amount $\Delta T_0 \ll T_0$, then to maintain the same body temperature the same (living) human being needs to radiate $\Delta W = 4\sigma T_0^3 \Delta T_0$ more energy per unit time
- **(C)** Reducing the exposed surface area of the body (<i>e.g.</i> by curling up) allows humans to maintain the same body temperature while reducing the energy lost by radiation ✅
- **(D)** If the body temperature rises significantly then the peak in the spectrum of electromagnetic radiation emitted by the body would shift to longer wavelengths

**Answer:** C

**Solution:**

[B] Since the temperature of the body remains same, therefore heat radiated by the body is same as before. ($W_1 = \sigma a T^4 = \sigma a (310)^4$)

[C] $W \propto$ Area. If exposed area decreases, energy radiated also decreases.

[D] $\lambda_m T = b \Rightarrow T\uparrow,\ \lambda_m\downarrow$

[A] $W_1 = \sigma a T^4 = \sigma a (310)^4$. Since it is given that $\sigma T_0^4 = 460\ \mathrm{Wm^{-2}}$, hence $\sigma a (310)^4 > 460\ \mathrm{Wm^{-2}}$. So option [A] is wrong.


---

## Q5 · Electromagnetic Induction · OK · PDF page 5

A circular insulated copper wire loop is twisted to form two loops of area $A$ and $2A$ as shown in the figure. <i>At the point of crossing the wires remain electrically insulated from each other.</i> The entire loop lies in the plane (of the paper). A uniform magnetic field $\vec{B}$ points into the plane of the paper. At $t = 0$, the loop starts rotating about the common diameter as axis with a constant angular velocity $\omega$ in the magnetic field. Which of the following options is/are correct?

<img src="images/jeeadv-2017-p1-phy-q5/1.png" alt="a figure-eight loop with a small loop of area A above a larger loop of area 2A, a vertical dashed axis through both, a magnetic field B into the page and the rotation sense omega">

- **(A)** The <i>emf</i> induced in the loop is proportional to the sum of the areas of the two loops
- **(B)** The amplitude of the maximum net <i>emf</i> induced due to both the loops is equal to the amplitude of maximum <i>emf</i> induced in the smaller loop alone ✅
- **(C)** The net <i>emf</i> induced due to both the loops is proportional to $\cos\omega t$
- **(D)** The rate of change of the flux is maximum when the plane of the loops is perpendicular to plane of the paper ✅

**Answer:** B, D

**Solution:**

$\phi = BS\cos\theta = BS\cos\omega t$

$e = \left|\dfrac{d\phi}{dt}\right| = BS\omega\sin\omega t$

$\dfrac{d\phi}{dt} =$ max. $\Rightarrow \sin\omega t = 1 \Rightarrow \omega t = \dfrac{\pi}{2}$

Net emf, $e = 2BA\omega\sin\omega t - BA\omega\sin\omega t$


---

## Q6 · Alternating Current · OK · PDF page 6

In the circuit shown, $L = 1\ \mu$H, $C = 1\ \mu$F and $R = 1\ \mathrm{k\Omega}$. They are connected in series with an a.c. source $V = V_0 \sin\omega t$ as shown. Which of the following options is/are correct?

<img src="images/jeeadv-2017-p1-phy-q6/1.png" alt="a series circuit of an inductor L = 1 microhenry, a capacitor C = 1 microfarad and a resistor R = 1 kilohm connected to an a.c. source V0 sin omega t">

- **(A)** The current will be in phase with the voltage if $\omega = 10^4\ \mathrm{rad.s^{-1}}$
- **(B)** The frequency at which the current will be in phase with the voltage is independent of $R$ ✅
- **(C)** At $\omega \sim 0$ the current flowing through the circuit becomes nearly zero ✅
- **(D)** At $\omega \gg 10^6\ \mathrm{rad.s^{-1}}$, the circuit behaves like a capacitor

**Answer:** B, C

**Solution:**

Current will be in phase with voltage at resonant frequency.

$\omega L = \dfrac{1}{\omega C} \Rightarrow \omega_0 = \dfrac{1}{\sqrt{LC}} = 10^6\ \mathrm{sec^{-1}}$

If $\omega > \omega_0$, circuit behaves like inductive.

If $\omega \sim 0$: $Z \to \infty \Rightarrow I \to 0$


---

## Q7 · Ray Optics and Optical Instruments · OK · PDF page 6

For an isosceles prism of angle $A$ and refractive index $\mu$, it is found that the angle of minimum deviation $\delta_m = A$. Which of the following options is/are correct?

- **(A)** For the angle of incidence $i_1 = A$, the ray inside the prism is parallel to the base of the prism ✅
- **(B)** For this prism, the refractive index $\mu$ and the angle of prism $A$ are related as $A = \dfrac{1}{2}\cos^{-1}\left(\dfrac{\mu}{2}\right)$
- **(C)** At minimum deviation, the incident angle $i_1$ and the refracting angle $r_1$ at the first refracting surface are related by $r_1 = (i_1/2)$ ✅
- **(D)** For this prism, the emergent ray at the second surface will be tangential to the surface when the angle of incidence at the first surface is $i_1 = \sin^{-1}\left[\sin A\sqrt{4\cos^2\dfrac{A}{2} - 1} - \cos A\right]$ ✅

**Answer:** A, C, D

**Solution:**

<img src="images/jeeadv-2017-p1-phy-q7/1.png" alt="a prism of angle A with a ray incident at i, refracted at the first face, and meeting the second face at the critical angle C">

$\mu = \dfrac{\sin\left(\dfrac{A + \delta_{\min}}{2}\right)}{\sin\dfrac{A}{2}} = \dfrac{\sin A}{\sin\dfrac{A}{2}} = 2\cos\dfrac{A}{2}$

$\sin i = \mu\sin\dfrac{A}{2} \Rightarrow \sin i = 2\sin\dfrac{A}{2}\cos\dfrac{A}{2} = \sin A$

$i = A$, $\quad r_1 = \dfrac{A}{2}$

$A = 2\cos^{-1}(\mu/2)$

$\sin C = \dfrac{1}{\mu}$, $\cos C = \sqrt{1 - \dfrac{1}{\mu^2}}$

$\sin i = \mu\sin(A - C) = \mu(\sin A\cos C - \cos A\sin C)$

$= \mu\left(\sin A\sqrt{1 - \dfrac{1}{\mu^2}} - \dfrac{\cos A}{\mu}\right) = \left(\sin A\sqrt{\mu^2 - 1} - \cos A\right) = \left(\sin A\sqrt{4\cos^2\dfrac{A}{2} - 1} - \cos A\right)$

$i = \sin^{-1}\left(\sin A\sqrt{4\cos^2\dfrac{A}{2} - 1} - \cos A\right)$

[A] In this option, it has been assumed that the refracting sides (incident and emergent side) of the isosceles triangle are equal. Therefore, the ray inside the prism is parallel to the base.


---

## Q8 · Mechanical Properties of Fluids · OK · PDF page 7

A drop of liquid of radius $R = 10^{-2}$ m having surface tension $S = \dfrac{0.1}{4\pi}\ \mathrm{Nm^{-1}}$ divides itself into $K$ identical drops. In this process the total change in the surface energy $\Delta U = 10^{-3}$ J. If $K = 10^{\alpha}$ then the value of $\alpha$ is


**Answer:** 6 (± 0)

**Solution:**

$R = K^{1/3}r$

$\Delta U = S\cdot K\cdot 4\pi r^2 - S\cdot 4\pi R^2$

$\Delta U = 4\pi S\left[K\cdot\dfrac{R^2}{K^{2/3}} - R^2\right]$

$= 0.1 \times 10^{-4}\left[K^{1/3} - 1\right] = 10^{-3}$

$K^{1/3} - 1 = 10^2$

$K^{1/3} = 101 = (10^{\alpha})^{1/3}$, $\quad \alpha = 6$


---

## Q9 · Atoms · OK · PDF page 7

An electron in a hydrogen atom undergoes a transition from an orbit with quantum number $n_i$ to another with quantum number $n_f$. $V_i$ and $V_f$ are respectively the initial and final potential energies of the electron. If $\dfrac{V_i}{V_f} = 6.25$, then the <i>smallest possible</i> $n_f$ is


**Answer:** 5 (± 0)

**Solution:**

$PE = -\dfrac{27.2}{n^2}$

$\dfrac{V_f}{V_i} = \dfrac{-\dfrac{27.2}{n_f^2}}{-\dfrac{27.2}{n_i^2}} = \dfrac{1}{6.25}$

$6.25 = \dfrac{n_f^2}{n_i^2}$

$\dfrac{n_f}{n_i} = 2.5 = \dfrac{5}{2}$

Answer: 5


---

## Q10 · Ray Optics and Optical Instruments · OK · PDF page 8

A monochromatic light is travelling in a medium of refractive index $n = 1.6$. It enters a stack of glass layers from the bottom side at an angle $\theta = 30^\circ$. The interfaces of the glass layers are parallel to each other. The refractive indices of different glass layers are monotonically decreasing as $n_m = n - m\Delta n$, where $n_m$ is the refractive index of the $m^{th}$ slab and $\Delta n = 0.1$ (see the figure). The ray is refracted out parallel to the interface between the $(m-1)^{th}$ and $m^{th}$ slabs from the right side of the stack. What is the value of $m$?

<img src="images/jeeadv-2017-p1-phy-q10/1.png" alt="a stack of glass layers 1, 2, 3, ..., m-1, m with refractive indices n - delta n, n - 2 delta n, n - 3 delta n, ..., n - (m-1) delta n, n - m delta n; a ray enters from below at angle theta and leaves along the top interface">


**Answer:** 8 (± 0)

**Solution:**

$1.6\sin\theta = (n - m\Delta n)\sin 90^\circ$

$1.6\sin\theta = n - m\Delta n$

$1.6 \times \dfrac{1}{2} = 1.6 - m(0.1)$

$0.8 = 1.6 - m(0.1)$

$m \times 0.1 = 0.8$

$m = 8$


---

## Q11 · Waves · OK · PDF page 9

A stationary source emits sound of frequency $f_0 = 492$ Hz. The sound is <i>reflected</i> by a large car <i>approaching</i> the source with a speed of $2\ \mathrm{ms^{-1}}$. The reflected signal is received by the source and superposed with the original. What will be the beat frequency of the resulting signal in Hz? (Given that the speed of sound in air is $330\ \mathrm{ms^{-1}}$ and the car reflects the sound at the frequency <i>it</i> has received).


**Answer:** 6 (± 0)

**Solution:**

Frequency observed at car

$f_1 = f_0\left(\dfrac{V + V_C}{V}\right)$

Frequency of reflected sound as observed at the source

$f_2 = f_1\left(\dfrac{V}{V - V_C}\right) = f_0\left(\dfrac{V + V_C}{V - V_C}\right)$

Beat frequency $= f_2 - f_0$

$= f_0\left[\dfrac{V + V_C}{V - V_C} - 1\right]$

$= f_0\left[\dfrac{2V_C}{V - V_C}\right]$

$= 492 \times \dfrac{2 \times 2}{328} = 6$ beat/s


---

## Q12 · Nuclei · OK · PDF page 9

$^{131}$I is an isotope of Iodine that $\beta$ decays to an isotope of Xenon with a half-life of 8 days. A small amount of a serum labelled with $^{131}$I is injected into the blood of a person. The activity of the amount of $^{131}$I injected was $2.4 \times 10^5$ Becquerel (Bq). It is known that the injected serum will get distributed uniformly in the blood stream in less than half an hour. After 11.5 hours, 2.5 ml of blood is drawn from the person's body, and gives an activity of 115 Bq. The total volume of blood in the person's body, in liters is approximately (you may use $e^x \approx 1 + x$ for $|x| \ll 1$ and $\ln 2 \approx 0.7$).


**Answer:** 5 (± 0)

**Solution:**

$\mathrm{I^{131}} \xrightarrow{T_{1/2} = 8\ \text{days}} \mathrm{Xe^{131}} + \beta$

$A_0 = 2.4 \times 10^5$ Bq $= \lambda N_0$. Let the volume be $V$.

$t = 0$: $A_0 = \lambda N_0$; $\quad t = 11.5$ hrs: $A = \lambda N$

$115 = \lambda\left(\dfrac{N}{V} \times 2.5\right)$

$115 = \dfrac{\lambda}{V} \times 2.5 \times (N_0 e^{-\lambda t})$

$115 = \dfrac{N_0\lambda}{V} \times (2.5) \times e^{-\frac{\ln 2}{8\ \text{day}}(11.5\ \text{Hr})}$

$115 = \dfrac{2.4 \times 10^5}{V} \times (2.5) \times e^{-1/24}$

$V = \dfrac{2.4 \times 10^5}{115} \times 2.5\left[1 - \dfrac{1}{24}\right]$

$= \dfrac{2.4 \times 10^5}{115} \times 2.5\left[\dfrac{23}{24}\right]$

$= \dfrac{10^5 \times 23 \times 25}{115 \times 10^2} = 5 \times 10^3$ ml $= 5$ liter


---

## Q13 · Moving Charges and Magnetism · OK · PDF page 11

A charged particle (electron or proton) is introduced at the origin ($x = 0, y = 0, z = 0$) with a given initial velocity $\vec{v}$. A uniform electric field $\vec{E}$ and a uniform magnetic field $\vec{B}$ exist everywhere. The velocity $\vec{v}$, electric field $\vec{E}$ and magnetic field $\vec{B}$ are given in columns 1, 2 and 3, respectively. The quantities $E_0, B_0$ are positive in magnitude.

<img src="images/jeeadv-2017-p1-phy-q13/1.png" alt="table of a charged particle, its initial velocity (Column 1: I to IV), the electric field (Column 2: i to iv) and the magnetic field (Column 3: P to S)">

In which case will the particle move in a straight line with <i>constant</i> velocity?

- **(A)** (III) (ii) (R)
- **(B)** (IV) (i) (S)
- **(C)** (III) (iii) (P)
- **(D)** (II) (iii) (S) ✅

**Answer:** D

**Solution:**

For constant velocity $\vec{F} = q\vec{E} + q(\vec{V}\times\vec{B}) = 0$

$\vec{E} = -(\vec{V}\times\vec{B})$

$-E_0\hat{x} = -\left[\dfrac{E_0}{B_0}\hat{y}\times B_0\hat{z}\right]$


---

## Q14 · Moving Charges and Magnetism · OK · PDF page 11

A charged particle (electron or proton) is introduced at the origin ($x = 0, y = 0, z = 0$) with a given initial velocity $\vec{v}$. A uniform electric field $\vec{E}$ and a uniform magnetic field $\vec{B}$ exist everywhere. The velocity $\vec{v}$, electric field $\vec{E}$ and magnetic field $\vec{B}$ are given in columns 1, 2 and 3, respectively. The quantities $E_0, B_0$ are positive in magnitude.

<img src="images/jeeadv-2017-p1-phy-q14/1.png" alt="table of a charged particle, its initial velocity (Column 1: I to IV), the electric field (Column 2: i to iv) and the magnetic field (Column 3: P to S)">

In which case will the particle describe a helical path with axis along the positive $z$ direction?

- **(A)** (IV) (i) (S) ✅
- **(B)** (II) (ii) (R)
- **(C)** (III) (iii) (P)
- **(D)** (IV) (ii) (R)

**Answer:** A

**Solution:**

For helix with axis along positive $z$-direction magnetic field should be along $z$-direction.


---

## Q15 · Moving Charges and Magnetism · OK · PDF page 11

A charged particle (electron or proton) is introduced at the origin ($x = 0, y = 0, z = 0$) with a given initial velocity $\vec{v}$. A uniform electric field $\vec{E}$ and a uniform magnetic field $\vec{B}$ exist everywhere. The velocity $\vec{v}$, electric field $\vec{E}$ and magnetic field $\vec{B}$ are given in columns 1, 2 and 3, respectively. The quantities $E_0, B_0$ are positive in magnitude.

<img src="images/jeeadv-2017-p1-phy-q15/1.png" alt="table of a charged particle, its initial velocity (Column 1: I to IV), the electric field (Column 2: i to iv) and the magnetic field (Column 3: P to S)">

In which case would the particle move in a straight line along the negative direction of $y$-axis (<i>i.e.,</i> move along $-\hat{y}$)?

- **(A)** (II) (iii) (Q)
- **(B)** (III) (ii) (R) ✅
- **(C)** (IV) (ii) (S)
- **(D)** (III) (ii) (P)

**Answer:** B

**Solution:**

<img src="images/jeeadv-2017-p1-phy-q15/2.png" alt="axes x and y with the magnetic field B along +y and the electric field E along -y">

Force due to electric field is along $-y$ axis and force due to $\vec{B}$ is zero.


---

## Q16 · Thermodynamics · OK · PDF page 12

An ideal gas is undergoing a cyclic thermodynamic process in different ways as shown in the corresponding $P - V$ diagrams in column 3 of the table. Consider only the path from state 1 to state 2. $W$ denotes the corresponding work done on the system. The equations and plots in the table have standard notations as used in thermodynamic processes. Here $\gamma$ is the ratio of heat capacities at constant pressure and constant volume. The number of moles in the gas is $n$.

<img src="images/jeeadv-2017-p1-phy-q16/1.png" alt="table for an ideal gas in a cyclic process: Column 1 gives the work W (I to IV), Column 2 the process (i to iv) and Column 3 the P-V diagram (P to S) with the path from state 1 to state 2 marked">

Which of the following options is the only correct representation of a process in which $\Delta U = \Delta Q - P\Delta V$?

- **(A)** (II) (iv) (R)
- **(B)** (III) (iii) (P)
- **(C)** (II) (iii) (S)
- **(D)** (II) (iii) (P) ✅

**Answer:** D

**Solution:**

Matching column 1 with column 2 and column 3:

I. $W = \dfrac{P_2V_2 - P_1V_1}{\gamma - 1}$: (iv) Adiabatic, Q

II. $W = -P(V_2 - V_1)$: (iii) Isobaric, P

III. $W = 0$: (ii) Isochoric, S

IV. $W = -nRT\ln\dfrac{V_2}{V_1}$: (i) Isothermal, R


---

## Q17 · Thermodynamics · OK · PDF page 12

An ideal gas is undergoing a cyclic thermodynamic process in different ways as shown in the corresponding $P - V$ diagrams in column 3 of the table. Consider only the path from state 1 to state 2. $W$ denotes the corresponding work done on the system. The equations and plots in the table have standard notations as used in thermodynamic processes. Here $\gamma$ is the ratio of heat capacities at constant pressure and constant volume. The number of moles in the gas is $n$.

<img src="images/jeeadv-2017-p1-phy-q17/1.png" alt="table for an ideal gas in a cyclic process: Column 1 gives the work W (I to IV), Column 2 the process (i to iv) and Column 3 the P-V diagram (P to S) with the path from state 1 to state 2 marked">

Which one of the following options is the correct combination?

- **(A)** (IV) (ii) (S)
- **(B)** (III) (ii) (S) ✅
- **(C)** (II) (iv) (P)
- **(D)** (II) (iv) (R)

**Answer:** B

**Solution:**

Matching column 1 with column 2 and column 3:

I. $W = \dfrac{P_2V_2 - P_1V_1}{\gamma - 1}$: (iv) Adiabatic, Q

II. $W = -P(V_2 - V_1)$: (iii) Isobaric, P

III. $W = 0$: (ii) Isochoric, S

IV. $W = -nRT\ln\dfrac{V_2}{V_1}$: (i) Isothermal, R


---

## Q18 · Thermodynamics · OK · PDF page 12

An ideal gas is undergoing a cyclic thermodynamic process in different ways as shown in the corresponding $P - V$ diagrams in column 3 of the table. Consider only the path from state 1 to state 2. $W$ denotes the corresponding work done on the system. The equations and plots in the table have standard notations as used in thermodynamic processes. Here $\gamma$ is the ratio of heat capacities at constant pressure and constant volume. The number of moles in the gas is $n$.

<img src="images/jeeadv-2017-p1-phy-q18/1.png" alt="table for an ideal gas in a cyclic process: Column 1 gives the work W (I to IV), Column 2 the process (i to iv) and Column 3 the P-V diagram (P to S) with the path from state 1 to state 2 marked">

Which one of the following options correctly represents a thermodynamic process that is used as a correction in the determination of the speed of sound in an ideal gas?

- **(A)** (I) (ii) (Q)
- **(B)** (IV) (ii) (R)
- **(C)** (III) (iv) (R)
- **(D)** (I) (iv) (Q) ✅

**Answer:** D

**Solution:**

Matching column 1 with column 2 and column 3:

I. $W = \dfrac{P_2V_2 - P_1V_1}{\gamma - 1}$: (iv) Adiabatic, Q

II. $W = -P(V_2 - V_1)$: (iii) Isobaric, P

III. $W = 0$: (ii) Isochoric, S

IV. $W = -nRT\ln\dfrac{V_2}{V_1}$: (i) Isothermal, R
