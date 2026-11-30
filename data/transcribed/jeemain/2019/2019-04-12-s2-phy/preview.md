# 12 Apr 2019 Shift 2 · Physics

30 questions, 1 flagged for review. ✅ marks the correct option. Source: `data/raw/jeemain/2019/2019-04-12-s2/careerpoint_que_1733380881.pdf`


---

## Q1 · Electrostatic Potential and Capacitance · OK · PDF page 1

In the given circuit, the charge on $4\ \mu\text{F}$ capacitor will be :

<img src="images/jeemain-2019-04-12-s2-phy-q1/1.png" alt="a circuit: a 4 microfarad capacitor in series with a parallel pair of 1 microfarad and 5 microfarad capacitors, this branch in parallel with a 3 microfarad capacitor, all in series with a 10 V battery">

- **(A)** $5.4\ \mu\text{C}$
- **(B)** $9.6\ \mu\text{C}$
- **(C)** $13.4\ \mu\text{C}$
- **(D)** $24\ \mu\text{C}$ ✅

**Answer:** D

**Solution:**

<img src="images/jeemain-2019-04-12-s2-phy-q1/2.png" alt="the circuit redrawn: the 1 microfarad and 5 microfarad capacitors in parallel and in series with 4 microfarad, this branch parallel to 3 microfarad, equivalent to a 4 microfarad and a 6 microfarad capacitor in series with the 10 V battery, each carrying charge Q">

$10 = \frac{Q}{4} + \frac{Q}{6}$

$10 = \frac{Q}{2}\left(\frac{1}{2} + \frac{1}{3}\right) \Rightarrow 10 = \frac{Q}{2}\left(\frac{5}{6}\right) \Rightarrow Q = 24\ \mu\text{C}$


---

## Q2 · Motion in a Straight Line · OK · PDF page 1

A particle is moving with speed $v = b\sqrt{x}$ along positive x-axis. Calculate the speed of the particle at time $t = \tau$ (assume that the particle is at origin $t = 0$)

- **(A)** $\frac{b^2\tau}{\sqrt{2}}$
- **(B)** $b^2\tau$
- **(C)** $\frac{b^2\tau}{2}$ ✅
- **(D)** $\frac{b^2\tau}{4}$

**Answer:** C

**Solution:**

$v = b\sqrt{x}$

$\frac{dx}{dt} = bx^{1/2} \Rightarrow \int_0^x x^{-1/2}\,dx = \int_0^\tau b\,dt$

$\Rightarrow 2\sqrt{x_\tau} = b\tau \Rightarrow \sqrt{x_\tau} = \frac{b\tau}{2}$

$v_\tau = b\,\frac{b\tau}{2} = \frac{b^2\tau}{2}$

$v_\tau = \frac{b^2\tau}{2}$


---

## Q3 · Ray Optics and Optical Instruments · OK · PDF page 2

A transparent cube of side, made of a material of refractive index $\mu_2$, is immersed in a liquid of refractive index $\mu_1$ ($\mu_1 \lt \mu_2$). A ray is incident on the face AB at an angle $\theta$ (shown in the figure). Total internal reflection takes place at point E on the face BC.

<img src="images/jeemain-2019-04-12-s2-phy-q3/1.png" alt="a square cube ABCD with B top left, C top right, A bottom left, D bottom right, of index mu2, in liquid of index mu1; a ray enters face AB at an angle theta to the horizontal dashed normal, travels up to point E on face BC and reflects down to the right">

Then $\theta$ must satisfy :

- **(A)** $\theta \gt \sin^{-1}\sqrt{\frac{\mu_2^2}{\mu_1^2} - 1}$
- **(B)** $\theta \lt \sin^{-1}\sqrt{\frac{\mu_2^2}{\mu_1^2} - 1}$ ✅
- **(C)** $\theta \lt \sin^{-1}\frac{\mu_1}{\mu_2}$
- **(D)** $\theta \gt \sin^{-1}\frac{\mu_1}{\mu_2}$

**Answer:** B

**Solution:**

<img src="images/jeemain-2019-04-12-s2-phy-q3/2.png" alt="the same cube with the refracted ray inside making angle alpha with the horizontal normal at the face AB, and angle 90 degrees minus alpha with the vertical normal at point E on the top face">

By snell's law

$\mu_1\sin\theta = \mu_2\sin\alpha$ ... (1)

For TIR

$\mu_2\sin(90 - \alpha) \gt \mu_1$

From eq. (1)

$\sin\alpha = \frac{\mu_1}{\mu_2}\sin\theta$

$\cos\alpha = \sqrt{\frac{\mu_2^2 - \mu_1^2\sin^2\theta}{\mu_2^2}}$

$\cos\alpha = \sqrt{\frac{\mu_2^2}{\mu_2^2} - \frac{\mu_1^2\sin^2\theta}{\mu_2^2}}$

$\cos\alpha = \sqrt{1 - \frac{\mu_1^2}{\mu_2^2}\sin^2\theta}$ ... (2)

$\sin(90 - \alpha) \gt \frac{\mu_1}{\mu_2}$

$\cos\alpha \gt \frac{\mu_1}{\mu_2}$

using eq. (2)

$\sqrt{1 - \frac{\mu_1^2}{\mu_2^2}\sin^2\theta} \gt \frac{\mu_1}{\mu_2}$

$1 - \frac{\mu_1^2}{\mu_2^2}\sin^2\theta \gt \frac{\mu_1^2}{\mu_2^2}$

$\frac{\mu_1^2}{\mu_2^2}\sin^2\theta \lt \left(1 - \frac{\mu_1^2}{\mu_2^2}\right)$

$\Rightarrow \sin^2\theta \lt \left(\frac{\mu_2^2}{\mu_1^2} - 1\right) \Rightarrow \theta \lt \sin^{-1}\left(\sqrt{\frac{\mu_2^2}{\mu_1^2} - 1}\right)$


---

## Q4 · Electric Charges and Fields · OK · PDF page 3

Let a total charge 2 Q be distributed in a sphere of radius R, with the charge density given by $\rho(r) = kr$, where r is the distance from the centre. Two charges A and B, of $-Q$ each, are placed on diametrically opposite points, at equal distance, a from the centre. If A and B do not experience any force, then :

- **(A)** $a = 8^{-1/4}R$ ✅
- **(B)** $a = 2^{-1/4}R$
- **(C)** $a = \frac{3R}{2^{1/4}}$
- **(D)** $a = R/\sqrt{3}$

**Answer:** A

**Solution:**

<img src="images/jeemain-2019-04-12-s2-phy-q4/1.png" alt="left: a sphere with charges A and B on a diameter, each at distance a from the centre; right: the same sphere with a thin spherical shell of radius r and thickness dr, and charge B at distance a from the centre">

Total charge = 2 Q

Charge density $\rho = kr$

Radius = R

$d(\text{vol.}) = 4\pi r^2\,dr$, $dq = \rho\,(d(\text{vol.}))$

Force on charge at B will be due to charge at A and due to force applied by the charge in sphere

$\int dq = \int_0^R Kr\,4\pi r^2\,dr$

$2Q = K4\pi\int_0^R r^3\,dr$

$2Q = \frac{K4\pi R^4}{4}$

$K = \frac{2Q}{\pi R^4}$ ...(1)

$F_{BA} = F_{sphere}$

Force on charge B due to element $dF = \frac{k(dq)Q}{a^2} = \frac{k(K4\pi r^3)Q\,dr}{a^2}$

$F = \frac{kQK4\pi}{a^2}\int_0^a r^3\,dr = \frac{kQK4\pi a^2}{4}$

$F = kQK\pi a^2$

$F_{BA} = F_{sphere}$

$\Rightarrow \frac{kQ^2}{(2a)^2} = kQK\pi a^2$ $\Rightarrow$ by replacing the value of K from (1)

$\frac{Q^2}{4a^2} = \frac{2Q^2}{\pi R^4}\pi a^2$

$\Rightarrow a^4 = \frac{R^4}{8}$

$\Rightarrow a = R\,8^{-1/4}$


---

## Q5 · Thermodynamics · OK · PDF page 4

A Carnot engine has an efficiency of 1/6. When the temperature of the sink is reduced by 62$^\circ$C, its efficiency is doubled. The temperatures of the source and the sink are, respectively,

- **(A)** 99$^\circ$C, 37$^\circ$C ✅
- **(B)** 124$^\circ$C, 62$^\circ$C
- **(C)** 37$^\circ$C, 99$^\circ$C
- **(D)** 62$^\circ$C, 124$^\circ$C

**Answer:** A

> ⚠️ The source key is option 3 (37 C, 99 C), but the source must be the hotter reservoir: the working gives sink 310 K = 37 C and source 372 K = 99 C, which is option 1. Check: 1 - 310/372 = 1/6 and 1 - 248/372 = 1/3.

**Solution:**

$\eta = \frac{1}{6}$

$\frac{1}{6} = 1 - \frac{T_L}{T_H}$ ... (1)

$\frac{1}{3} = 1 - \frac{(T_L - 62)}{T_H}$ ... (2)

Solving eq. (1): $\frac{1}{6} = \frac{T_H - T_L}{T_H} \Rightarrow T_H = 6T_H - 6T_L$

$6T_L = 5T_H$, $T_H = \frac{6T_L}{5}$

Solving eq. (2): $\frac{1}{3} = \frac{T_H - (T_L - 62)}{T_H} \Rightarrow T_H = 3T_H - 3T_L + 186$

$\Rightarrow 2T_H = 3T_L - 186$

$2 \times \frac{6T_L}{5} = 3T_L - 186$

$\Rightarrow 12T_L = 15T_L - 930 \Rightarrow 3T_L = 930$

$T_L = 310\ \text{K}$

$T_L = 310 - 273 = 37\,^\circ\text{C}$

Source temp. is higher &amp; sink temp. is lower

$T_H = \frac{6T_L}{5} = \frac{6 \times 310}{5} = 372\ \text{K} = 99\,^\circ\text{C}$


---

## Q6 · Laws of Motion · OK · PDF page 5

A smooth wire of length $2\pi r$ is bent into a circle and kept in a vertical plane. A bead can slide smoothly on the wire. When the circle is rotating with angular speed $\omega$ about the vertical diameter AB, as shown in figure, the bead is at rest with respect to the circular ring at position P as shown. Then the value of $\omega^2$ is equal to -

<img src="images/jeemain-2019-04-12-s2-phy-q6/1.png" alt="a circle of radius r, centre O, rotating with angular speed omega about its vertical diameter AB (A top, B bottom); a bead at point P on the right of the lower part of the ring, at horizontal distance r/2 from the axis">

- **(A)** $(g\sqrt{3})/r$
- **(B)** $2g/r$
- **(C)** $\frac{\sqrt{3}g}{2r}$
- **(D)** $2g/(r\sqrt{3})$ ✅

**Answer:** D

**Solution:**

<img src="images/jeemain-2019-04-12-s2-phy-q6/2.png" alt="the circle with the bead at P at horizontal distance r/2 from the axis; the radius OP makes angle theta with the horizontal; the bead's weight components mg sin theta along the ring and mg cos theta are marked">

<img src="images/jeemain-2019-04-12-s2-phy-q6/3.png" alt="free-body diagram of the bead: normal reaction N, m omega squared r/2 times sin theta, m omega squared r/2 horizontally, mg sin theta plus m omega squared r/2 times cos theta along the ring, and mg cos theta">

$m\omega^2\frac{r}{2}\sin\theta = mg\cos\theta$

$\omega^2 = \frac{2g}{r\tan\theta}$

$\tan\theta = \frac{\sqrt{r^2 - r^2/4}}{r/2} = \frac{\frac{\sqrt{3}r}{2}}{\frac{r}{2}} = \sqrt{3} \Rightarrow \omega^2 = \frac{2g}{\sqrt{3}r}$


---

## Q7 · Electromagnetic Waves · OK · PDF page 5

A plane electromagnetic wave having a frequency $\nu = 23.9$ GHz propagates along the positive z-direction in free space. The peak value of the Electric Field is 60 V/m. Which among the following is the acceptable magnetic field component in the electromagnetic wave ?

- **(A)** $\vec{B} = 2 \times 10^{-7}\sin(1.5 \times 10^2 x + 0.5 \times 10^{11}t)\hat{j}$
- **(B)** $\vec{B} = 60\sin(0.5 \times 10^3 x + 1.5 \times 10^{11}t)\hat{k}$
- **(C)** $\vec{B} = 2 \times 10^{-7}\sin(0.5 \times 10^3 z + 1.5 \times 10^{11}t)\hat{i}$
- **(D)** $\vec{B} = 2 \times 10^{-7}\sin(0.5 \times 10^3 z - 1.5 \times 10^{11}t)\hat{i}$ ✅

**Answer:** D

**Solution:**

$\nu = 23.9$ GHz

$E_0 = 60$ V/m

$\because \frac{E_0}{B_0} = C \Rightarrow B_0 = \frac{E_0}{C} = \frac{60}{3 \times 10^8} = 2 \times 10^{-7}$

Since the wave is propagating in positive z-direction

So acceptable magnetic field component will be

$\vec{B} = 2 \times 10^{-7}\sin(0.5 \times 10^3 z - 1.5 \times 10^{11}t)\hat{i}$


---

## Q8 · Electromagnetic Induction · OK · PDF page 6

Consider the LR circuit shown in the figure. If the switch S is closed at $t = 0$ then the amount of charge that passes through the battery between $t = 0$ and $t = \frac{L}{R}$ is :

<img src="images/jeemain-2019-04-12-s2-phy-q8/1.png" alt="a series circuit of an inductor L, a resistor R, a battery E and a switch S, with the current i marked going up the left side">

- **(A)** $\frac{7.3\,EL}{R^2}$
- **(B)** $\frac{2.7\,EL}{R^2}$
- **(C)** $\frac{EL}{7.3\,R^2}$
- **(D)** $\frac{EL}{2.7\,R^2}$ ✅

**Answer:** D

**Solution:**

$I = I_{max.}\left(1 - e^{-\frac{Rt}{L}}\right)$, $I_{max.} = \frac{E}{R}$

$\frac{dq}{dt} = \frac{E}{R}\left(1 - e^{-R\frac{t}{L}}\right)$

$\int_0^{L/R} dq = \frac{E}{R}\int_0^{L/R}\left(1 - e^{-R\frac{t}{L}}\right)dt$

$Q = \frac{E}{R}\left[t + \frac{L}{R}e^{-R\frac{t}{L}}\right]_0^{L/R}$

$= \frac{E}{R}\left[\frac{L}{R} + \frac{L}{R}e^{-1} - \frac{L}{R}\right]$

$Q = \frac{EL}{R^2 e} \Rightarrow Q = \frac{EL}{2.7R^2}$


---

## Q9 · Thermal Properties of Matter · OK · PDF page 6

One kg of water, at 20$^\circ$C, heated in an electric kettle whose heating element has a mean (temperature averaged) resistance of $20\ \Omega$. The rms voltage in the mains is 200 V. Ignoring heat loss from the kettle, time taken for water to evaporate fully, is close to :

[Specific heat of water = 4200 J/(kg $^\circ$C), Latent heat of water = 2260 kJ/kg]

- **(A)** 10 minutes
- **(B)** 22 minutes ✅
- **(C)** 3 minutes
- **(D)** 16 minutes

**Answer:** B

**Solution:**

$R = 20\ \Omega$, $P = \frac{V^2}{R} = \frac{200 \times 200}{20} = 2000$ watt

$V = 200$ V

1 kg water $20^\circ\text{C} \to$ 1 kg water $100^\circ\text{C}$

Heat required $Q_1 = ms\Delta T = (1)(4200)(80) = 336000$

1 kg water $100^\circ\text{C} \to$ 1 kg vapour

Heat required $Q_2 = mL = (1)\,2260 \times 1000 = 2260000$

(power) (time) = total heat required

$\Rightarrow 2000 \times \text{time} = 2260000 + 336000$

time = 1298 sec.

time = 21.63 mint. $\simeq$ 22 minute


---

## Q10 · Atoms · OK · PDF page 7

Consider an electron in a hydrogen atom revolving in its second excited state (having radius 4.65 Å). The de-Broglie wavelength of this electron is :

- **(A)** 6.6 Å
- **(B)** 3.5 Å
- **(C)** 9.7 Å ✅
- **(D)** 12.9 Å

**Answer:** C

**Solution:**

$n = 3$ (second excited state)

$2\pi r_n = n\lambda_{dB}$

$\Rightarrow \lambda_{dB} = \frac{2\pi r_3}{n} = \frac{2 \times 3.14 \times 4.65}{3} \simeq 9.7$ Å


---

## Q11 · Semiconductor Electronics: Materials, Devices and Simple Circuits · OK · PDF page 7

In an amplitude modulator circuit, the carrier wave is given by, $C(t) = 4\sin(20000\,\pi t)$ while modulating signal is given by, $m(t) = 2\sin(2000\,\pi t)$. The values of modulation index and lower side band frequency are :

- **(A)** 0.3 and 9 kHz
- **(B)** 0.5 and 10 kHz
- **(C)** 0.4 and 10 kHz
- **(D)** 0.5 and 9 kHz ✅

**Answer:** D

**Solution:**

$C(t) = 4\sin(20000\,\pi t)$, $A_c = 4$, $\nu_c = 10{,}000$

$m(t) = 2\sin(2000\pi t)$, $A_m = 2$, $\nu_m = 1000$

Modulation index $\mu = \frac{A_m}{A_c} = \frac{2}{4} = \frac{1}{2} = 0.5$

Lower side band frequency $= \nu_L - \nu_m$

$= 10{,}000 - 1000$

$= 9000$

$= 9$ kHz


---

## Q12 · Atoms · OK · PDF page 7

The electron in a hydrogen atom first jumps from the third excited state to the second excited state and subsequently to the first excited state. The ratio of the respective wavelengths, $\lambda_1/\lambda_2$, of the photons emitted in this process is :

- **(A)** 22/5
- **(B)** 7/5
- **(C)** 9/7
- **(D)** 20/7 ✅

**Answer:** D

**Solution:**

<img src="images/jeemain-2019-04-12-s2-phy-q12/1.png" alt="an energy level diagram with levels n = 1 to 7 as horizontal lines; the electron jumps from n = 4 to n = 3 emitting wavelength lambda 1, then from n = 3 to n = 2 emitting wavelength lambda 2">

$\frac{hc}{\lambda_1} = 13.6\left(\frac{1}{9} - \frac{1}{16}\right)$

$\frac{hc}{\lambda_2} = 13.6\left(\frac{1}{4} - \frac{1}{9}\right)$

$\frac{\lambda_2}{\lambda_1} = \frac{\left(\frac{7}{9 \times 16}\right)}{\left(\frac{5}{9 \times 4}\right)}$

$\frac{\lambda_2}{\lambda_1} = \frac{7}{9 \times 16} \times \frac{9 \times 4}{5} = \frac{\lambda_2}{\lambda_1} = \frac{7}{20}$

$\frac{\lambda_1}{\lambda_2} = \frac{20}{7}$


---

## Q13 · Wave Optics · OK · PDF page 8

A system of three polarizers $P_1, P_2, P_3$ is set up such that the pass axis of $P_3$ is crossed with respect to that of $P_1$. The pass axis of $P_2$ is inclined at $60^\circ$ to the pass axis of $P_3$. When a beam of unpolarized light of intensity $I_0$ is incident on $P_1$, the intensity of light transmitted by the three polarizers is I. The ratio $(I_0/I)$ equals (nearly):

- **(A)** 10.67 ✅
- **(B)** 5.33
- **(C)** 16.00
- **(D)** 1.80

**Answer:** A

**Solution:**

When unpolarized light of intensity $I_0$ passes through $P_1$, $P_2$ and $P_3$, let the emergent light from $P_1$, $P_2$ and $P_3$ be $I_1$, $I_2$ &amp; $I_3$. Then from Malus law

$I = I_0\cos^2\theta$

$I_0$ = Incident Intensity

$\theta$ = Angle between pass axes and incident light

So $I_1 = \frac{I_0}{2}$ $\because \langle\cos^2\theta\rangle = \frac{1}{2}$

$I_2 = \frac{I_0}{2}\cos^2 30^\circ = \frac{3I_0}{8}$

$I_3 = \frac{3I_0}{8}\cos^2 60^\circ = \frac{3I_0}{32}$

So $I = \frac{3I_0}{32}$

$\frac{I_0}{I} = \frac{32}{3} = 10.67$


---

## Q14 · Thermodynamics · OK · PDF page 8

A diatomic gas with rigid molecules does 10 J of work when expanded at constant pressure. What would be the heat energy absorbed by the gas, in this process ?

- **(A)** 35 J ✅
- **(B)** 40 J
- **(C)** 25 J
- **(D)** 30 J

**Answer:** A

**Solution:**

$W = 10$ J at constant pressure

$W = P(V_2 - V_1) = PV_2 - PV_1$

$10 = nR(T_2 - T_1) = nR\Delta T$

$\Delta Q = \Delta W + \Delta U$

$= 10\ \text{J} + \frac{nf}{2}R\Delta T$

$= 10\ \text{J} + \frac{5}{2}(10\ \text{J})$

$\Delta Q = 35$ J


---

## Q15 · Laws of Motion · OK · PDF page 9

A block of mass 5 kg is (i) pushed in case (A) and (ii) pulled in case (B), by a force $F = 20$ N, making an angle of $30^\circ$ with the horizontal, as shown in the figures. The coefficient of friction between the block and floor is $\mu = 0.2$. The difference between the accelerations of the blocks, in case (B) and case (A) will be : ($g = 10\ \text{ms}^{-2}$)

<img src="images/jeemain-2019-04-12-s2-phy-q15/1.png" alt="two blocks on a floor: in case (A) the force F = 20 N pushes the block down and to the right at 30 degrees below the horizontal; in case (B) the force F = 20 N pulls the block up and to the right at 30 degrees above the horizontal">

- **(A)** $3.2\ \text{ms}^{-2}$
- **(B)** $0.8\ \text{ms}^{-2}$ ✅
- **(C)** $0\ \text{ms}^{-2}$
- **(D)** $0.4\ \text{ms}^{-2}$

**Answer:** B

**Solution:**

<img src="images/jeemain-2019-04-12-s2-phy-q15/2.png" alt="Case A free-body diagram: normal N1 up, weight mg down, force 20 N at 30 degrees below the horizontal with components 20 cos 30 = 10 root 3 horizontal and 20 sin 30 = 10 vertical; mu = 0.2">

<img src="images/jeemain-2019-04-12-s2-phy-q15/3.png" alt="Case B free-body diagram: normal N2 up, 10 up, weight mg down, force 20 at 30 degrees above the horizontal with horizontal component 10 root 3">

Case-A: $N_1 = mg + 10$, $(f_s)_{max} = 0.2 \times (60) = 12$ N

Case-B: $N_2 = mg - 10 = 50 - 10 = 40$ N, $(f_s)_{max.} = 0.2 \times 40 = 8$ N

$a_A = \frac{10\sqrt{3} - 12}{5} = \frac{17.32 - 12}{5} = \frac{5.32}{5}$

$a_B = \frac{10\sqrt{3} - 8}{5} = \frac{17.32 - 8}{5} = \frac{9.32}{5}$

difference between acceleration $a_B - a_A = \frac{1}{5}(9.32 - 5.32) = \frac{4}{5}$

$\Delta a = 0.8\ \text{m/s}^2$


---

## Q16 · Moving Charges and Magnetism · OK · PDF page 10

A moving coil galvanometer, having a resistance G, produces full scale deflection when a current $I_g$ flows through it. This galvanometer can be converted into (i) an ammeter of range 0 to $I_0$ ($I_0 \gt I_g$) by connecting a shunt resistance $R_A$ to it and (ii) into a voltmeter of range 0 to V ($V = GI_0$) by connecting a series resistance $R_V$ to it. Then,

- **(A)** $R_AR_V = G^2$ and $\frac{R_A}{R_V} = \frac{I_g}{(I_0 - I_g)}$
- **(B)** $R_AR_V = G^2\left(\frac{I_g}{I_0 - I_g}\right)$ and $\frac{R_A}{R_V} = \left(\frac{I_0 - I_g}{I_g}\right)^2$
- **(C)** $R_AR_V = G^2\left(\frac{I_0 - I_g}{I_g}\right)$ and $\frac{R_A}{R_V} = \left(\frac{I_g}{(I_0 - I_g)}\right)^2$
- **(D)** $R_AR_V = G^2$ and $\frac{R_A}{R_V} = \left(\frac{I_g}{I_0 - I_g}\right)^2$ ✅

**Answer:** D

**Solution:**

Galvanometer is converted into ammeter of range 0 to $I_0$.

<img src="images/jeemain-2019-04-12-s2-phy-q16/1.png" alt="the galvanometer G carrying current I\_g in parallel with a shunt resistor S = R\_A carrying I\_0 - I\_g, with total current I\_0 entering">

$I_gG = (I_0 - I_g)R_A$

$R_A = \frac{I_gG}{(I_0 - I_g)}$ ... (1)

Galvanometer is converted into voltmeter of range 0 to V

<img src="images/jeemain-2019-04-12-s2-phy-q16/2.png" alt="the galvanometer G in series with a resistor R\_V, both carrying current I\_g, inside a dashed box">

$V = I_g(G + R_V)$

$GI_0 = I_g(G + R_V)$

$R_V = \frac{GI_0}{I_g} - G$

$R_V = \frac{G(I_0 - I_g)}{I_g}$ ... (2)

So from (1) &amp; (2)

$R_AR_V = G^2$

$\frac{R_A}{R_V} = \left(\frac{I_g}{I_0 - I_g}\right)^2$


---

## Q17 · Mechanical Properties of Fluids · OK · PDF page 10

A solid sphere, of radius R acquires a terminal velocity $v_1$ when falling (due to gravity) through a viscous fluid having a coefficient of viscosity $\eta$. The sphere is broken into 27 identical solid spheres. If each of these spheres acquires a terminal velocity, $v_2$, when falling through the same fluid, the ratio $(v_1/v_2)$ equals :

- **(A)** 1/9
- **(B)** 1/27
- **(C)** 9 ✅
- **(D)** 27

**Answer:** C

**Solution:**

$\frac{4}{3}\pi R^3 = 27 \times \frac{4}{3}\pi r^3$

$\Rightarrow r^3 = \frac{R^3}{3^3} \Rightarrow r = \frac{R}{3}$

$V_1 = \frac{(\rho_0 - \rho_{liq.})\frac{4}{3}\pi R^3 g}{6\pi\eta R}$

$V_2 = \frac{(\rho_0 - \rho_{liq.})\frac{4}{3}\pi\left(\frac{R}{3}\right)^3 g}{6\pi\eta\left(\frac{R}{3}\right)} = \frac{(\rho_0 - \rho_{liq.})\frac{4}{3}\pi R^3 g \times \frac{1}{27}}{6\pi\eta R \times \frac{1}{3}}$

$V_2 = \frac{V_1}{9}$


---

## Q18 · Waves · OK · PDF page 11

Two sources of sound $S_1$ and $S_2$ produce sound waves of same frequency 660 Hz. A listener is moving from source $S_1$ towards $S_2$ with a constant speed u m/s and he hears 10 beats/s. The velocity of sound is 330 m/s. Then, u equals :

- **(A)** 10.0 m/s
- **(B)** 5.5 m/s
- **(C)** 15.0 m/s
- **(D)** 2.5 m/s ✅

**Answer:** D

**Solution:**

Source $S_1$, observer O moving with speed u towards $S_2$, and source $S_2$.

As observer goes away from source $S_1$ so apparent frequency

$\nu_1 = \frac{(v - v_0)}{v}\nu$  (v = speed of sound, $v_0$ = speed of observer)

$= \left(\frac{330 - u}{330}\right) \times 660$

$\nu_1 = 2 \times 330 - 2u$ ... (1)

As observer goes towards source $S_2$ so apparent frequency

$\nu_2 = \frac{(v + v_0)}{v}\nu$

$= \left(\frac{330 + u}{330}\right) \times 660$

$\nu_2 = 2 \times 330 + 2u$ ... (2)

According to question

$\nu_2 - \nu_1 = 10$

$4u = 10$

$u = 2.5$ m/s


---

## Q19 · Moving Charges and Magnetism · OK · PDF page 12

An electron, moving along the x-axis with an initial energy of 100 eV, enters a region of magnetic field $\vec{B} = (1.5 \times 10^{-3}\ \text{T})\,\hat{k}$ at S (See figure). The field extends between x = 0 and x = 2 cm. The electron is detected at the point Q on a screen placed 8 cm away from the point S. The distance d between P and Q (on the screen) is :

(electron's charge = $1.6 \times 10^{-19}$ C, mass of electron = $9.1 \times 10^{-31}$ kg)

<img src="images/jeemain-2019-04-12-s2-phy-q19/1.png" alt="an electron starts at S on the left edge of a 2 cm wide region of out-of-page magnetic field (dots); undeviated it would travel along the horizontal line to P on a screen 8 cm from S, but it is deflected upward and reaches point Q on the screen, a distance d above P">

- **(A)** 2.25 cm
- **(B)** 12.87 cm ✅
- **(C)** 1.22 cm
- **(D)** 11.65 cm

**Answer:** B

**Solution:**

$R = \frac{\sqrt{2mk}}{qB}$

$= \frac{\sqrt{2 \times 9.1 \times 10^{-31} \times 100 \times 1.6 \times 10^{-19}}}{1.6 \times 10^{-19} \times 1.5 \times 10^{-3}}$

$R = 2.24$ cm

<img src="images/jeemain-2019-04-12-s2-phy-q19/2.png" alt="the electron's path: a circular arc of radius R through the field region of width x, leaving at angle theta to the horizontal, then a straight line over 6 cm to the screen, rising a height h there; the vertical offset of the arc is R(1 - cos theta)">

$\sin\theta = \frac{x}{R} = \frac{2}{2.24} = 0.89$

$\tan\theta = \frac{0.89}{0.45} \simeq 1.97 = \frac{h}{6}$

$h = 11.82$ cm

$\cos\theta = 0.45$

$d = h + 2(1 - 0.45) = 11.82 + 2(1 - 0.45) \simeq 12.9$ cm


---

## Q20 · Nuclei · OK · PDF page 13

Half lives of two radioactive nuclei A and B are 10 minutes and 20 minutes, respectively, If initially a sample has equal number of nuclei, then after 60 minutes, the ratio of decayed numbers of nuclei A and B will be :

- **(A)** 9 : 8 ✅
- **(B)** 1 : 8
- **(C)** 8 : 1
- **(D)** 3 : 8

**Answer:** A

**Solution:**

$A_1 = \frac{A_0}{2^{60/10}} = \frac{A_0}{2^6} = \frac{A_0}{64}$

$A_2 = \frac{A_0}{2^{60/20}} = \frac{A_0}{2^3} = \frac{A_0}{8}$

No. of decayed nuclei $A_1' = A_0 - \frac{A_0}{64} = \frac{63}{64}$

$A_2' = A_0 - \frac{A_0}{8} = \frac{7}{8}$

Ratio $= \frac{63}{64} \times \frac{8}{7} = \frac{9}{8}$


---

## Q21 · Waves · OK · PDF page 13

A tuning fork of frequency 480 Hz is used in an experiment for measuring speed of sound (v) in air by resonance tube method. Resonance is observed to occur at two successive lengths of the air column, $l_1 = 30$ cm and $l_2 = 70$ cm. Then, v is equal to -

- **(A)** $338\ \text{ms}^{-1}$
- **(B)** $384\ \text{ms}^{-1}$ ✅
- **(C)** $379\ \text{ms}^{-1}$
- **(D)** $332\ \text{ms}^{-1}$

**Answer:** B

**Solution:**

$l_1 = 30$ cm

$l_2 = 70$ cm, $\nu = 480$

$v = 2(l_2 - l_1)\nu$

$= 2(70 - 30) \times 10^{-2} \times 480$

$= 2 \times 40 \times 10^{-2} \times 480$

$= 384$ m/sec


---

## Q22 · Kinetic Theory · BONUS · PDF page 13

The number density of molecules of a gas depends on their distance r from the origin as, $n(r) = n_0e^{-\alpha r^4}$. Then the total number of molecules is proportional to :

- **(A)** $n_0\alpha^{-3/4}$ ✅
- **(B)** $\sqrt{n_0}\,\alpha^{1/2}$ ✅
- **(C)** $n_0\alpha^{1/4}$ ✅
- **(D)** $n_0\alpha^{-3}$ ✅

**Answer:** A, B, C, D

> ⚠️ The source marks the answer as Bonus. Its note says the integral cannot be solved so full marks should be given. Recorded as BONUS with all four options accepted. (Substituting u = alpha r^4 gives N proportional to n\_0 alpha^(-3/4), which is option (1).)

**Solution:**

$n = n_0e^{-\alpha r^4}$

<img src="images/jeemain-2019-04-12-s2-phy-q22/1.png" alt="a sphere with a thin shell of radius r and thickness dr marked">

taken an element hollow sphere of thickness dr

Vol. of element $dV = (4\pi r^2)dr$

no. of molecules in elementary volume $= n_0e^{-\alpha r^4}\,4\pi r^2\,dr$

total no. of molecules $= n_0\,4\pi\int_0^\infty r^2e^{-\alpha r^4}\,dr = ?$

<b>Note :</b> This equation can't be solved so it should be bonus and full marks should given to students.


---

## Q23 · Waves · OK · PDF page 14

A small speaker delivers 2 W of audio output. At what distance from the speaker will one detect 120 dB intensity sound ? [Given reference intensity of sound as $10^{-12}\ \text{W/m}^2$]

- **(A)** 20 cm
- **(B)** 10 cm
- **(C)** 40 cm ✅
- **(D)** 30 cm

**Answer:** C

**Solution:**

$L = 10\log\frac{I}{I_0}$

$120 = 10\log\frac{I}{I_0}$

$12 = \log_{10}\frac{I}{10^{-12}}$

$\frac{I}{10^{-12}} = 10^{12}$

$I = 1 = \frac{P}{4\pi r^2}$

$r^2 = \frac{2}{4\pi \times 1}$

$r = \sqrt{\frac{2}{4\pi}}\ \text{m} = 100 \times \sqrt{\frac{1}{2\pi}} = 100 \times 0.399 \simeq 39.9 \simeq 40$ cm


---

## Q24 · Mechanical Properties of Solids · OK · PDF page 14

A uniform cylindrical rod of length L and radius r, is made from a material whose Young's modulus of Elasticity equals Y. When this rod is heated by temperature T and simultaneously subjected to a net longitudinal compressional force F, its length remains unchanged. The coefficient of volume expansion, of the material of the rod, is (nearly) equal to :

- **(A)** $3F/(\pi r^2YT)$ ✅
- **(B)** $6F/(\pi r^2YT)$
- **(C)** $F/(3\pi r^2YT)$
- **(D)** $9F/(\pi r^2YT)$

**Answer:** A

**Solution:**

$Y = \frac{\frac{F}{\pi r^2}}{\frac{\Delta\ell}{\ell}} \Rightarrow Y = \frac{F}{\pi r^2} \times \frac{\ell}{\Delta\ell}$

$\Delta\ell = \frac{F\ell}{\pi r^2Y}$

change in length due to temperature change

$\Delta\ell = \ell\alpha\Delta T$

$\ell\alpha T = \frac{F\cdot\ell}{\pi r^2Y}$

$\Rightarrow \alpha = \frac{F}{\pi r^2YT}$

$\gamma = 3\alpha = \frac{3F}{\pi r^2YT}$


---

## Q25 · Moving Charges and Magnetism · OK · PDF page 15

Find the magnetic field at point P due to a straight line segment AB of length 6 cm carrying a current of 5A. (See figure) ($\mu_0 = 4\pi \times 10^{-7}\ \text{N-A}^{-2}$)

<img src="images/jeemain-2019-04-12-s2-phy-q25/1.png" alt="a triangle with the base AB of length 6 cm (current directed from A to B) and the apex P above the base's midpoint, with the two sloping sides each 5 cm long; a dashed vertical line from P meets the base">

- **(A)** $1.5 \times 10^{-5}\ \text{T}$ ✅
- **(B)** $3.0 \times 10^{-5}\ \text{T}$
- **(C)** $2.0 \times 10^{-5}\ \text{T}$
- **(D)** $2.5 \times 10^{-5}\ \text{T}$

**Answer:** A

**Solution:**

<img src="images/jeemain-2019-04-12-s2-phy-q25/2.png" alt="the triangle with P at the top, the perpendicular of 4 cm from P to the base, half-base of 3 cm, slant side of 5 cm and angle theta\_1 at P between the perpendicular and the slant side">

$B = \frac{\mu_0 i}{4\pi d}(\sin\theta_1 + \sin\theta_2)$

$= \frac{5}{4 \times 10^{-2}}\left(\frac{3}{5} + \frac{3}{5}\right) \times 10^{-7}$  $4\ \text{cm} = 4 \times 10^{-2}$ m

$= \frac{5}{4} \times 2\,\frac{3 \times 10^{-7}}{5 \times 10^{-2}}$

$B = 1.5 \times 10^{-5}$ T


---

## Q26 · Oscillations · OK · PDF page 15

A spring whose unstretched length is $l$ has a force constant k. The spring is cut into two pieces of unstretched lengths $l_1$ and $l_2$ where, $l_1 = nl_2$ and n is an integer. The ratio $k_1/k_2$ of the corresponding force constant, $k_1$ and $k_2$ will be ;

- **(A)** $\frac{1}{n^2}$
- **(B)** $\frac{1}{n}$ ✅
- **(C)** $n^2$
- **(D)** $n$

**Answer:** B

**Solution:**

$l, k$ = $l_1, k_1$ + $l_2, k_2$ (the two pieces joined end to end)

given $l_1 = nl_2$

$k_1 = \frac{1/l_1}{1/l} \times k = \frac{k\,l}{l_1}$

$k_2 = \frac{1/l_2}{1/l} \times k = \frac{k\,l}{l_2}$

$\frac{k_1}{k_2} = \frac{l_2}{l_1} \Rightarrow \frac{k_1}{k_2} = \frac{1}{n}$


---

## Q27 · Gravitation · OK · PDF page 16

The ratio of the weights of a body on the Earth's surface to that on the surface of a planets is 9 : 4. The mass of the planet is $\frac{1}{9}$th of that of the Earth. If 'R' is the radius of the Earth, what is the radius of the planet ? (Take the planets to have the same mass density)

- **(A)** $\frac{R}{9}$
- **(B)** $\frac{R}{2}$ ✅
- **(C)** $\frac{R}{3}$
- **(D)** $\frac{R}{4}$

**Answer:** B

**Solution:**

$\frac{W_e}{W_p} = \frac{9}{4}$, $M_p = \frac{1}{9}M_e$

$W_e = m\frac{GM_e}{R^2}$

$W_p = m\frac{GM_p}{R'^2}$

$\frac{W_e}{W_p} = \frac{mGM_e}{R^2} \times \frac{R'^2}{mGM_p}$

$\frac{W_e}{W_p} = \frac{9R'^2}{R^2}$

$\frac{9}{4} = \frac{9R'^2}{R^2} \Rightarrow R'^2 = \frac{R^2}{4}$

$R' = \frac{R}{2}$


---

## Q28 · Semiconductor Electronics: Materials, Devices and Simple Circuits · OK · PDF page 16

Figure shows a DC voltage regulator circuit, with a Zener diode of breakdown voltage = 6V. If the unregulated input voltage varies between 10 V to 16 V, then what is maximum Zener current ?

<img src="images/jeemain-2019-04-12-s2-phy-q28/1.png" alt="a voltage regulator circuit: input current I\_S flows through a series resistor R\_S = 2 kilohm, then splits into the Zener diode current I\_Z (through a Zener diode to ground) and the load current I\_L through the load resistor R\_L = 4 kilohm in parallel with the diode">

- **(A)** 3.5 mA ✅
- **(B)** 1.5 mA
- **(C)** 2.5 mA
- **(D)** 7.5 mA

**Answer:** A

**Solution:**

<img src="images/jeemain-2019-04-12-s2-phy-q28/2.png" alt="the same circuit labelled: input voltage V across the whole circuit, V\_1 across R\_S = 2 kilohm carrying current I, which splits into I\_1 through the Zener diode and I\_2 through the 4 kilohm resistor with voltage V\_2 across it">

<b>Case - I :</b> $V = 16$ volt

$V_2 = 6$ V then $V_1 = 10$ V

$I = \frac{10}{2\text{k}\Omega} = 5 \times 10^{-3}$ amp.

$I_2 = \frac{6}{4 \times 1000} = 1.5 \times 10^{-3}$ Amp.

$I_1 = (5 - 1.5) \times 10^{-3}$ Amp. $= 3.5 \times 10^{-3}$ Amp.

<b>Case - II :</b> $V = 10$ volt

$V_2 = 6$ V &amp; $V_1 = 4$ V

$I = \frac{4}{2 \times 1000} = 2 \times 10^{-3}$ Amp.

$I_2 = \frac{4}{4 \times 1000} = 10^{-3}$ Amp.

$I_1 = (2 - 1) \times 10^{-3} = 10^{-3}$ Amp.

Maximum Zener current is in Case-I that is $3.5 \times 10^{-3}$ Amp.


---

## Q29 · System of Particles and Rotational Motion · OK · PDF page 17

Three particles of masses 50 g, 100 g and 150 g are placed at the vertices of an equilateral triangle of side 1 m (as shown in the figure). The (x, y) coordinates of the centre of mass will be :

<img src="images/jeemain-2019-04-12-s2-phy-q29/1.png" alt="an equilateral triangle of side 1 m on x-y axes: mass m1 = 50 g at the origin O, mass m2 = 100 g on the x-axis at x = 1.0 m, and mass m3 = 150 g at the apex above x = 0.5 m, with the angle 60 degrees at O">

- **(A)** $\left(\frac{\sqrt{3}}{8}\text{m}, \frac{7}{12}\text{m}\right)$
- **(B)** $\left(\frac{\sqrt{3}}{4}\text{m}, \frac{5}{12}\text{m}\right)$
- **(C)** $\left(\frac{7}{12}\text{m}, \frac{\sqrt{3}}{8}\text{m}\right)$
- **(D)** $\left(\frac{7}{12}\text{m}, \frac{\sqrt{3}}{4}\text{m}\right)$ ✅

**Answer:** D

**Solution:**

$m_1 = 50$ g, $m_2 = 100$ g, $m_3 = 150$ g

$x_1 = 0$, $x_2 = 1$ m, $x_3 = 0.5$ m

$y_1 = 0$, $y_2 = 0$, $y_3 = \frac{\sqrt{3}}{2}$

$x_{COM} = \frac{m_1x_1 + m_2x_2 + m_3x_3}{m_1 + m_2 + m_3} = \frac{0 + (100)(1) + (150)(0.5)}{300}$

$x_{COM} = \frac{100 + 75}{300} = \frac{175}{300} = \frac{7}{12}$ m.

$y_{COM} = \frac{m_1y_1 + m_2y_2 + m_3y_3}{m_1 + m_2 + m_3} = \frac{0 + (100)(0) + (150)\frac{\sqrt{3}}{2}}{300}$

$y_{COM} = \frac{75\sqrt{3}}{300} = \frac{3\sqrt{3}}{12} = \frac{\sqrt{3}}{4}$ m

$(x_{COM}, y_{COM}) = \left(\frac{7}{12}, \frac{\sqrt{3}}{4}\right)$


---

## Q30 · Motion in a Plane · OK · PDF page 18

Two particles are projected from the same point with the same speed u such that they have the same range R, but different maximum heights, $h_1$ and $h_2$. Which of the following is correct ?

- **(A)** $R^2 = h_1h_2$
- **(B)** $R^2 = 16\,h_1h_2$ ✅
- **(C)** $R^2 = 4\,h_1h_2$
- **(D)** $R_2 = 2h_1h_2$

**Answer:** B

**Solution:**

<img src="images/jeemain-2019-04-12-s2-phy-q30/1.png" alt="two projectile trajectories from the same point to the same landing point, one higher than the other">

Angle of projections must be $\theta$, $(90 - \theta)$

$h_1 = \frac{u^2\sin^2\theta}{2g}$, $h_2 = \frac{u^2\cos^2\theta}{2g}$

$R = \frac{2u^2\sin\theta\cos\theta}{g}$

$h_1h_2 = \frac{u^4\sin^2\theta\cos^2\theta}{4g^2}$

$R^2 = \frac{4u^4\sin^2\theta\cos^2\theta}{g^2}$

$R^2 = 16h_1h_2$
