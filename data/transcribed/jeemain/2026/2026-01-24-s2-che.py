"""24 Jan 2026 Shift 2, Chemistry (Q51-Q75), from Career Point's whole-paper PDF (Chemistry on pages 27-36)."""
from transcribe.kit import Paper, opts, p

paper = Paper("2026-01-24-s2-che")
q, img, at = paper.q, paper.img, paper.at


def table(*rows, head=True):
    out = "<table>"
    for i, r in enumerate(rows):
        tag = "th" if head and i == 0 else "td"
        out += "<tr>" + "".join(f"<{tag}>{c}</{tag}>" for c in r) + "</tr>"
    return out + "</table>"


at(27)

q(51, "The p-Block Elements",
  p("Choose the <b>INCORRECT</b> statement"),
  opts(r"Among the isotopes of carbon, \(^{13}\)C is a radioactive isotope.",
       "Carbon exhibits negative oxidation states along with +4 and +2.",
       "Carbon cannot exceed its covalency more than four.",
       r"\(\mathrm{CO_2}\) is the most acidic oxide among the dioxides of group of 14 elements."),
  ["A"],
  p(r"\(\mathrm{C^{13}}\) is not radioactive",
    r"\(\mathrm{C^{14}}\) is radioactive"))

q(52, "Aldehydes, Ketones and Carboxylic Acids",
  p("The unsaturated ether on acidic hydrolysis produces carbonyl compounds as shown below:-",
    r"\(\mathrm{CH_3-CH=CH-O-CH=CH_2} \xrightarrow{\mathrm{H_3O^{(+)}}} \mathrm{CH_3-CH_2-CH=O}\) and \(\mathrm{O=CH-CH_3}\)",
    "Based on this, predict the solution / reagent that will help to distinguish “P” and “Q” obtained in the following reaction.",
    img(52, 27, (185, 888, 600, 958), "CH3–CH=CH–O–C(CH3)=CH2 heated with H3O+ gives P + Q")),
  opts("Lucas reagent", "2,4-DNP reagent", r"Saturated \(\mathrm{NaHSO_3}\) solution", "Fehling solution"),
  ["D"],
  p(img(52, 27, (185, 1065, 745, 1275), "the ether hydrolyses with H2O/H+ to propanal CH3–CH2–CHO (P) and acetone (Q)"),
    "'P' and 'Q' can be differentiated by Fehling's test.",
    "P gives positive Fehling test",
    "Q gives negative Fehling test"))

at(28)

q(53, "Biomolecules",
  p("The number of possible tripeptides formed involving alanine (ala), glycine (gly) and valine (val), where no amino acid has been used more than once is :"),
  opts("6", "3", "4", "8"),
  ["A"],
  p("Gly ala val", "Gly val ala", "Val gly ala", "Val ala gly", "Ala val gly", "Ala gly val",
    "Total tri peptides = 6"))

q(54, "Solutions",
  p(r"Two liquids A and B form an ideal solution at temperature T K. At T K, the vapour pressures of pure A and B are 55 and 15k \(\mathrm{Nm^{-2}}\) respectively. What is the mole fraction of A in solution of A and B in equilibrium with a vapour in which the mole fraction of A is 0.8 ?"),
  opts("0.5217", "0.480", "0.663", "0.340"),
  ["A"],
  p(r"\(\frac{Y_A}{Y_B} = \frac{P_A^0}{P_B^0} \cdot \frac{X_A}{X_B}\)",
    r"\(\frac{0.8}{0.2} = \frac{55}{15} \times \frac{X_A}{X_B}\)",
    r"\(\frac{X_A}{X_B} = \frac{60}{55} = \frac{12}{11}\)",
    r"\(X_A = \frac{12}{23} = 0.5217\)"))

q(55, "Equilibrium",
  p(r"Consider the following gaseous equilibrium in a closed container of volume \"V\" at T(K).",
    r"\(\mathrm{P_2(g) + Q_2(g) \rightleftharpoons 2PQ(g)}\)",
    r"2 moles each of \(\mathrm{P_2(g)}\), \(\mathrm{Q_2(g)}\) and \(\mathrm{PQ(g)}\) are present at equilibrium. Now one mole each of '\(\mathrm{P_2}\)' and '\(\mathrm{Q_2}\)' are added to the equilibrium keeping the temperature at T(K). The number of moles of \(\mathrm{P_2}\), \(\mathrm{Q_2}\) and PQ at the new equilibrium, respectively, are -"),
  opts("2.67, 2.67, 2.67", "1.21, 2.24, 1.56", "1.66, 1.66, 1.66", "2.56, 1.62, 2.24"),
  ["A"],
  p(r"\(\mathrm{P_2(g) + Q_2(g) \rightleftharpoons 2PQ(g)}\)",
    r"\(t = t_{eq}\): 2 mole, 2 mole, 2 mole",
    r"\(K_{eq} = \frac{2^2}{2 \cdot 2} = 1\)",
    r"Now 1 mole of each \(\mathrm{P_2}\) and \(\mathrm{Q_2}\) is added",
    "So reaction will move in forward direction",
    r"\(t = t'_{eq}\): \(3 - x\), \(3 - x\), \(2 + 2x\)",
    r"\(K_C = 1 = \frac{(2 + 2x)^2}{(3 - x)(3 - x)}\)",
    r"\(\frac{2 + 2x}{3 - x} = 1\)",
    r"\(2 + 2x = 3 - x\)",
    r"\(x = \frac{1}{3}\)",
    "At new equilibrium :",
    r"Moles of \(\mathrm{P_2} = \frac{8}{3} = 2.67\)",
    r"Moles of \(\mathrm{Q_2} = \frac{8}{3} = 2.67\)",
    r"Moles of \(\mathrm{PQ} = \frac{8}{3} = 2.67\)"))

at(29)

q(56, "Chemical Bonding and Molecular Structure",
  p("Pair of species among the following having same bond order as well as paramagnetic character will be-"),
  opts(r"\(\mathrm{O_2^+, N_2^{2-}}\)", r"\(\mathrm{O_2^-, N_2^+}\)", r"\(\mathrm{O_2^+, N_2^-}\)", r"\(\mathrm{O_2^-, N_2^-}\)"),
  ["C"],
  p(table(("Species", "Bond order", "Magnetic Nature"),
          (r"\(\mathrm{O_2^+}\)", "2.5", "Paramagnetic"),
          (r"\(\mathrm{O_2^-}\)", "1.5", "Paramagnetic"),
          (r"\(\mathrm{O_2^+}\)", "2.5", "Paramagnetic"),
          (r"\(\mathrm{N_2^-}\)", "2.5", "Paramagnetic"),
          (r"\(\mathrm{N_2^{2-}}\)", "2", "Paramagnetic"))))

q(57, "Coordination Compounds",
  p("The wavelength of light absorbed for the following complexes are in the order.",
    r"\(\underset{(I)}{\left[\mathrm{Co(NH_3)_6}\right]^{3+}}\); \(\underset{(II)}{\left[\mathrm{Co(H_2O)_6}\right]^{3+}}\); \(\underset{(III)}{\left[\mathrm{Co(CN)_6}\right]^{3-}}\); \(\underset{(iv)}{\left[\mathrm{Co(NH_3)_5(H_2O)}\right]^{3+}}\); \(\underset{(V)}{\left[\mathrm{CoF_6}\right]^{3-}}\)"),
  opts("III &lt; I &lt; II &lt; IV &lt; V", "III &lt; I &lt; IV &lt; V &lt; II", "III &lt; IV &lt; I &lt; II &lt; V", "III &lt; I &lt; IV &lt; II &lt; V"),
  ["D"],
  p("Wavelength of light absorbed increases as C.F.S.E of complex decreases.",
    r"\(\left[\mathrm{Co(CN)_6}\right]^{3-}\) has maximum CFSE",
    r"\(\left[\mathrm{CoF_6}\right]^{3-}\) has least CFSE",
    r"Ligand field strength \(\uparrow\) ; C.F.S.E \(\uparrow\)",
    "Correct wavelength order.",
    "V &gt; II &gt; IV &gt; I &gt; III"))

at(30)

q(58, "The p-Block Elements",
  p(r"One mole of \(\mathrm{Cl_2(g)}\) was passed into 2 L of cold 2 M KOH solution. After the reaction, the concentrations of \(\mathrm{Cl^-}\), \(\mathrm{ClO^-}\) and \(\mathrm{OH^-}\) are respectively (assume volume remains constant)"),
  opts("0.75M, 0.75M, 1M", "0.5M, 0.5M , 0.5M", "0.5M, 0.5M , 1M", "1M , 1M , 1M"),
  ["C"],
  p(r"\(\mathrm{Cl_2 + 2KOH \rightarrow KCl + KClO + H_2O}\)",
    r"\(t = 0\): 1 mole, 4 mole",
    r"\(t_f\): 0 mole, 2 mole, 1 mole, 1 mole",
    r"\(\left[\mathrm{OH^-}\right] = 1\)M",
    r"\(\left[\mathrm{Cl^-}\right] = \frac{1}{2}\)M",
    r"\(\left[\mathrm{ClO^-}\right] = \frac{1}{2}\)M"))

q(59, "Some Basic Concepts of Chemistry",
  p("A student has planned to prepare acetanilide from aniline using acetic anhydride. The student has started from 9.3 g of aniline. However, the student has managed to obtain 11 g of dry acetanilide. The % yield of this reaction is :-"),
  opts("81.5%", "97.5%", "59.5%", "72.5%"),
  ["A"],
  p(img(59, 30, (185, 725, 432, 895), "aniline (9.3 gm, MW = 93) with Ac2O gives acetanilide (11 gm, MW = 135)"),
    r"\(n = \frac{9.3}{93} = 0.1\) &nbsp;&nbsp; \(n = \frac{11}{135} = 0.08148\)",
    r"% yield \(= \frac{0.08148}{0.1} \times 100 = 81.5\%\)"))

q(60, "Organic Chemistry: Some Basic Principles and Techniques",
  p("Find out the statements which are not true.",
    "A. Resonating structure with more number of covalent bonds and lesser charge separation are more stable.",
    "B. In electromeric effect, an unsaturated system shows +E effect with nucleophile and -E effect with electrophile.",
    "C. Inductive effect is responsible for high melting point, boiling point and dipole moment of polar compounds.",
    "D. The greater the number of alkyl groups attached to the doubly bonded carbon atoms, higher is the heat of hydrogenation.",
    "E. Stability of carbanion increases with the increase in s-character of the carbon carrying the negative charge.",
    "Choose the correct answer from the options given below."),
  opts("A, D &amp; E only", "B, D &amp; E only", "A, C &amp; D only", "B &amp; D only"),
  ["D"],
  p("Statement B &amp; D are not true"))

at(31)

q(61, "Classification of Elements and Periodicity in Properties",
  p("The correct order of C, N, O and F in terms of second ionisation potential is"),
  opts("F &lt; N &lt; C &lt; O", "C &lt; O &lt; N &lt; F", "C &lt; N &lt; F &lt; O", "C &lt; F &lt; N &lt; O"),
  ["C"],
  p("To compare second ionization potential configuration of mono-cation is observed",
    table((r"\(\mathrm{C^+}\)", r"\(\mathrm{N^+}\)", r"\(\mathrm{O^+}\)", r"\(\mathrm{F^+}\)"),
          ("[He]", "[He]", r"[He]\(2s^22p^3\)", r"[He]\(2s^22p^4\)"),
          (r"\(2s^22p^1\)", r"\(2s^22p^2\)", "Half-filled stable.", "")),
    r"2<sup>nd</sup> IE order",
    "O &gt; F &gt; N &gt; C"))

q(62, "Practical Chemistry",
  p(r"In the Group analysis of cations, \(\mathrm{Ba^{2+}}\) &amp; \(\mathrm{Ca^{2+}}\) are precipitated respectively as"),
  opts("sulphide &amp; sulphide", "hydroxide &amp; carbonate", "carbonate &amp; carbonate", "chromate &amp; sulphide"),
  ["C"],
  p(r"To identify \(\mathrm{Ba^{2+}}\) &amp; \(\mathrm{Ca^{2+}}\)",
    r"Reagent \(\mathrm{(NH_4)_2CO_3 + NH_4Cl}\) is used \(\mathrm{BaCO_3}\) &amp; \(\mathrm{CaCO_3}\) are obtained as precipitates"))

q(63, "Structure of Atom",
  p(r"The wavelength of spectral line obtained in the spectrum of \(\mathrm{Li^{2+}}\) ion, when the transition takes place between two levels whose sum is 4 and difference is 2 , is"),
  opts(r"\(2.28 \times 10^{-7}\) cm", r"\(2.28 \times 10^{-6}\) cm", r"\(1.14 \times 10^{-7}\) cm", r"\(1.14 \times 10^{-6}\) cm"),
  ["D"],
  p(r"\(n_1 \rightarrow\) lower energy level",
    r"\(n_2 \rightarrow\) higher energy level",
    r"\(n_1 + n_2 = 4\), \(n_2 = 3\)",
    r"\(n_2 - n_1 = 2\), \(n_1 = 1\)",
    "Rydberg's formula :",
    r"\(\frac{1}{\lambda} = R_HZ^2\left[\frac{1}{n_1^2} - \frac{1}{n_2^2}\right]\)",
    r"\(\frac{1}{\lambda} = R_H(3)^2\left[\frac{1}{1^2} - \frac{1}{3^2}\right]\)",
    r"\(\frac{1}{\lambda} = 8R_H\)",
    r"\(\lambda = \frac{1}{8R_H}\)",
    r"\(\lambda = \frac{1}{8 \times 1.1 \times 10^{5}}\)",
    r"\(\lambda = \frac{1000}{8.8} \times 10^{-8}\) cm",
    r"\(\lambda = 113.63 \times 10^{-8}\) cm",
    r"\(\lambda \simeq 1.14 \times 10^{-6}\) cm"))

at(32)

q(64, "Aldehydes, Ketones and Carboxylic Acids",
  p("Given below are two statements :",
    "<b>Statement I</b>: Cross aldol condensation between two different aldehydes will always produce four different products.",
    "<b>Statement II</b> : When semicarbazide reacts with a mixture of benzaldehyde and acetophenone under optimum pH, it forms a condensation product with acetophenone only.",
    "In the light of the above statements, choose the correct answer from the options given below :"),
  opts("Both Statement I and Statement II are false", "Statement I is false but Statement II is true",
       "Both Statement I and Statement II are true", "Statement I is true but Statement II is false"),
  ["A"],
  p("Statement I : False",
    "Cross aldol can give 2 or 4 products",
    "Statement II : False",
    "Benzaldehyde &amp; Acetone both react with semi carbazide."))

q(65, "Amines",
  p("Given below are two statements :",
    r"<b>Statement I</b> : The dipole moment of R-CN is greater than R – NC and R – NC can undergo hydrolysis under acidic medium to produce \(\mathrm{R-\overset{O}{\overset{\|}{C}}-OH}\) .",
    r"<b>Statement II</b> : R-CN hydrolyses under acidic medium to produce a compound which on treatment with \(\mathrm{SOCl_2}\), followed by the addition of \(\mathrm{NH_3}\) gives another compound (x). This compound (x) on treatment with NaOCl / NaOH gives a product, that on treatment with \(\mathrm{CHCl_3}\) / KOH / Δ produces R-NC",
    "In the light of the above statements, choose the correct answer from the options given below :"),
  opts("Both Statement I and Statement II are false", "Both Statement I and Statement II are true",
       "Statement I is true but Statement II is false", "Statement I is false but Statement II is true"),
  ["D"],
  p("Statement I : False",
    r"\(\mathrm{R-NC \xrightarrow{H_3O^+} R-NH_2 + HCOOH}\)",
    "Statement II : True",
    r"\(\mathrm{R-CN \xrightarrow{H_3O^+} RCOOH \xrightarrow{SOCl_2} RCOCl \xrightarrow{NH_3} RCONH_2 \xrightarrow{NaOCl/OH^-} RNH_2 \xrightarrow{CHCl_3 + KOH} R-NC}\)"))

q(66, "Alcohols, Phenols and Ethers",
  p("From the following, how many compounds contain at least one secondary alcohol ?",
    img(66, 32, (185, 960, 748, 1285), "six skeletal structures (I) to (VI), each with one or more OH groups"),
    "Choose the correct answer from the options given below :"),
  opts("Five", "Three", "Four", "two"),
  ["B"],
  p("II, IV &amp; V are secondary alcohol."))

at(33)

q(67, "Thermodynamics",
  p(r"The heat of atomisation of methane and ethane are ' x ' \(\mathrm{kJmol^{-1}}\) and ' y ' \(\mathrm{kJmol^{-1}}\) respectively. The longest wavelength ( \(\lambda\) ) of light capable of breaking the C – C bond can be expressed in SI unit as :"),
  opts(r"\(\frac{hc}{1000}\left(\frac{y - 6x}{4}\right)^{-1}\)", r"\(\frac{N_Ahc}{250(4y - 6x)}\)", r"\(\frac{N_Ahc}{250(y - 6x)}\)", r"\(N_Ahc\left(y - \frac{6x}{4}\right)^{-1}\)"),
  ["B"],
  p(r"\(\mathrm{CH_4(g) \rightarrow C(g) + 4H(g)}\); \(\Delta_rH = x\) kJ/ mole",
    r"\(\mathrm{C_2H_6(g) \rightarrow 2C(g) + 6H(g)}\) ; \(\Delta_rH = y\) kJ / mole",
    r"\(1000x = 4 \times \varepsilon_{C-H}\)",
    r"\(1000y = 1 \times \varepsilon_{C-C} + 6 \times \varepsilon_{C-H}\)",
    r"\(\varepsilon_{C-C} = \left[y - \frac{3x}{2}\right] \times 1000 = \frac{hc}{\lambda}.N_A\)",
    r"(\(\lambda\)) wavelength of photon \(= \frac{hcN_A}{[4y - 6x] \times 250}\)"))

q(68, "Solutions",
  p(r"At 298 K , the mole percentage of \(\mathrm{N_2(g)}\) in air is 80% . Water is in equilibrium with air at a pressure of 10 atm . What is the mole fraction of \(\mathrm{N_2(g)}\) in water at 298 K ? ( \(K_H\) for \(\mathrm{N_2}\) is \(6.5 \times 10^{7}\) mmHg )"),
  opts(r"\(1.23 \times 10^{-7}\)", r"\(1.17 \times 10^{-4}\)", r"\(9.35 \times 10^{5}\)", r"\(9.35 \times 10^{-5}\)"),
  ["D"],
  p(r"\(P_{N_2} = K_H \cdot X_{N_2}\)",
    r"\(P_{N_2} = 0.8 \times 10 = 8\) atm",
    r"\(8 \times 760 = 6.5 \times 10^{7} \times X_{N_2}\)",
    r"\(X_{N_2} = \frac{8 \times 760}{6.5 \times 10^{7}}\)",
    r"\(X_{N_2} = 9.35 \times 10^{-5}\)."))

q(69, "The d- and f-Block Elements",
  p("\" X \" is an oxoanion of the lightest element of group 7 (in the periodic table). The metal is in +6 oxidation state in \" X \". The color of the potassium salt of X is"),
  opts("green", "purple", "yellow", "orange"),
  ["A"],
  p(r"Lightest element of Group 7 \(\Rightarrow\) Mn",
    r"\(\mathrm{K_2MnO_4} \Rightarrow\) Green"))

q(70, "Hydrocarbons",
  p("Given below are two statements :",
    "<b>Statement I</b>: There are several conformers for n-butane. Out of those conformers,",
    img(70, 33, (185, 1218, 335, 1402), "Newman projection (X): n-butane with the two CH3 groups eclipsed"),
    "is the least stable and most stable conformer is",
    img(70, 34, (185, 133, 350, 337), "Newman projection (Y): n-butane with the two CH3 groups anti"),
    "<b>Statement II</b> : As the dihedral angle increases, torsional strain decreases from (X) to (Y).",
    "In the light of the above statements, choose the correct answer from the options given below :"),
  opts("Both Statement I and Statement II are false", "Statement I is false but Statement II is true",
       "Statement I is true but Statement II is false", "Both Statement I and Statement II are true"),
  ["D"],
  p("Both Statements are correct."))

at(34)

q(71, "Organic Chemistry: Some Basic Principles and Techniques",
  p(r"0.25 g of an organic compound \"A\" containing carbon, hydrogen and oxygen was analysed using the combustion method. There was an increase in mass of \(\mathrm{CaCl_2}\) tube and potash tube at the end of the experiment. The amount was found to be 0.15 g and 0.1837 g , respectively. The percentage of oxygen in compound A is ____ %. (Nearest integer) (Given : molar mass in \(\mathrm{gmol^{-1}}\) H : 1 , C : 12 , O : 16 )"),
  [],
  {"value": 73, "tolerance": 0},
  p(r"\(\mathrm{C_xH_yO_z + O_2 \rightarrow CO_2 + H_2O}\)",
    r"\(t = 0\): 0.25 gm",
    r"\(t_{eq}\): –, 0.18 gm, 0.15 gm",
    r"Mass of ' C ' \(= \frac{0.18}{44} \times 12 = 0.049 \simeq 0.05\)gm",
    r"Mass of ' H ' \(= \frac{0.15}{18} \times 2 = 0.016 \simeq 0.017\)gm .",
    r"Mass of ' O ' \(= 0.25 - 0.05 - 0.017 = 0.1833\)gm",
    r"Mass % of ' O ' \(= \frac{0.1833}{0.25} \times 100 = 73.32\%\) ."))

q(72, "Chemical Kinetics",
  p(r"The half-life of \(^{65}\)Zn is 245 days. After x days, 75% of original activity remained. The value of x in days is ____ . (Nearest integer) (Given : log3 = 0.4771 and log2 = 0.3010 )"),
  [],
  {"value": 102, "tolerance": 0},
  p(r"\(t_{1/2} = \frac{\ln 2}{K}\)",
    r"\(K = \frac{\ln 2}{245}\)",
    r"\(t = \frac{1}{K}\ln\frac{a_0}{a_t}\)",
    r"\(t_{25\%} = \frac{1}{K}\ln\frac{4}{3}\)",
    r"\(t_{25\%} = \frac{1}{\frac{\ln 2}{245}}\ln\frac{4}{3}\)",
    r"\(t_{25\%} = 245\frac{\ln\frac{4}{3}}{\ln 2} = 245\left[\frac{2\log 2 - \log 3}{\log 2}\right]\)",
    r"\(= 245\left[\frac{2 \times 0.3010 - 0.4771}{0.3010}\right] = 101.66\) day."))

at(35)

q(73, "Coordination Compounds",
  p(r"A chromium complex with a formula \(\mathrm{CrCl_3 \cdot 6H_2O}\) has a spin only magnetic moment value of 3.87 BM and its solution conductivity corresponds to 1:2 electrolyte. 2.75 g of the complex solution was initially passed through a cation exchanger. The solution obtained after the process was reacted with excess of \(\mathrm{AgNO_3}\). The amount of AgCl formed in the above process is ____ g. (Nearest integer)",
    r"[Given : Molar mass in \(\mathrm{gmol^{-1}}\) Cr : 52 ; Cl : 35.5 , Ag : 108 , O : 16 , H : 1]"),
  [],
  {"value": 3, "tolerance": 0},
  p(r"\(\mathrm{[Cr(H_2O)_5Cl]Cl_2.H_2O + AgNO_3 \rightarrow 2AgCl}\)",
    r"2.75/266.5 = 0.0103 moles &nbsp;&nbsp; 0.02063 mole",
    r"Mass of AgCl \(= 0.02063 \times 143.5 = 2.96\)gm"))

q(74, "Electrochemistry",
  p(r"Molar conductivity of a weak acid HQ of concentration 0.18 M was found to be 1/30 of the molar conductivity of another weak acid HZ with concentration of 0.02 of M . If \(\lambda^0_{Q^-}\) happened to be equal with \(\lambda^0_{Z^-}\), then the difference of the \(pK_a\) values of the two weak acids ( \(pK_a(HQ) - pK_a(HZ)\) ) is ____ (Nearest integer).",
    r"[Given : degree of dissociation \((\alpha) \ll 1\) for both weak acids, \(\lambda^\circ\) : limiting molar conductivity of ions]"),
  [],
  {"value": 2, "tolerance": 0},
  p(r"\(K_a(HQ) = C_1\alpha_1^2\) &nbsp;&nbsp; \(\alpha_1 = \frac{\lambda_m(HQ)}{\lambda_m^\infty(HQ)}\)",
    r"\(K_a(HZ) = C_2\alpha_2^2\) &nbsp;&nbsp; \(\alpha_2 = \frac{\lambda_m(HZ)}{\lambda_m^\infty(HZ)}\)",
    r"\(\frac{K_a(HQ)}{K_a(HZ)} = \frac{C_1}{C_2} \cdot \left(\frac{\alpha_1}{\alpha_2}\right)^2 = \frac{0.18}{0.02} \cdot \left[\frac{\lambda_m(HQ)}{\lambda_m(HZ)}\right]^2\)",
    r"\(\frac{K_a(HQ)}{K_a(HZ)} = 9 \times \left(\frac{1}{30}\right)^2 = \frac{1}{100}\)",
    r"\(pK_a(HQ) - pK_a(HZ) = 2\)"))

at(36)

q(75, "Aldehydes, Ketones and Carboxylic Acids",
  p(r"Grignard reagent RMgBr(P) reacts with water and forms a gas ( Q ). One gram of Q occupies 1.4 \(\mathrm{dm^3}\) at STP. (P) on reaction with dry ice in dry ether followed by \(\mathrm{H_3O^+}\) forms a compound (Z). 0.1 mole of (Z) will weigh ____ g. (Nearest integer)"),
  [],
  {"value": 6, "tolerance": 0},
  p(r"1.4\(\mathrm{dm^3}\) (or 1.4 L ) occupied by 1 gm",
    r"\(\therefore\) Molecular weight of Q \(= \frac{22.4}{1.4} = 16\)",
    r"\(\therefore\) Q is \(\mathrm{CH_4}\) gas and Grignard reagent is \(\mathrm{CH_3MgBr}\)",
    r"\(\mathrm{CH_3MgBr \xrightarrow[(ii)\ H_3O^+]{(i)\ CO_2\ (dry\ ice)} CH_3COOH}\)",
    "(Molecular weight 60)",
    r"\(\therefore\) Weight of 0.1 mole of \(\mathrm{CH_3COOH} = 6\)"))

paper.save()
