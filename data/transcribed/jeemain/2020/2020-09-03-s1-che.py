"""3 Sep 2020 Shift 1, Chemistry (Q1-Q25), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2020-09-03-s1-che")
q, img, at = paper.q, paper.img, paper.at

L = 215

at(3)

q(1, "Haloalkanes and Haloarenes",
  p(r"The mechanism of \(\mathrm{S_N1}\) reaction is given as:",
    img(1, 3, (170, 320, 600, 445), "SN1 mechanism: R-X gives the ion pair R+ X-, which gives the solvent separated ion pair R+ || X-, which with Y- gives R-Y + X-", level=L),
    "A student writes general characteristics based on the given mechanism as :",
    "(a) The reaction is favoured by weak nucleophiles.",
    r"(b) \(\mathrm{R^{\oplus}}\) would be easily formed if the substituents are bulky",
    "(c) The reaction is accompanied by recemization",
    "(d) The reaction is favoured by non-polar solvents.",
    "Which observations are correct ?"),
  opts("(b) and (d)", "(a) and (c)", "(a) and (b)", "(a), (b) and (c)"),
  ["D"],
  p(r"Above reaction is \(\mathrm{S_N1}\) reaction as it proceed via formation of carbocation. Polar protic solvent is more suitable for \(\mathrm{S_N1}\) and racemisation takes place."))

q(2, "Classification of Elements and Periodicity in Properties",
  p("The atomic number of the element unnilennium is :"),
  opts("119", "109", "108", "102"),
  ["B"],
  p("un = 1", "nil = 0", "enn = 9", "So Atomic number = 109"))

q(3, "Environmental Chemistry",
  p("Thermal power plants can lead to :"),
  opts("Eutrophication", "Acid rain", "Ozone layer depletion", "Blue baby syndrome"),
  ["B"],
  p("burning of fossil fuels (which contain sulphur and nitrogenous matter) such as coal and oil in power stations and furnaces produce sulphur dioxide and nitrogen oxides which causes acid rain."))

q(4, "The p-Block Elements",
  p(r"In a molecule of pyrophosphoric acid, the number of P \(-\) OH, P \(=\) O and P \(-\) O \(-\) P bonds/moiety(ies) respectively are :"),
  opts("4, 2 and 1", "3, 3 and 3", "4, 2 and 0", "2, 4 and 1"),
  ["A"],
  p(img(4, 3, (170, 1220, 860, 1330), "two molecules of phosphoric acid, H3PO4, lose water to give pyrophosphoric acid, two P(=O)(OH) units joined through one bridging O", level=L),
    "No. of P = O bond = 2.", "P-OH bond = 4.", "P-O-P bond = 1."))

at(4)

q(5, "Chemical Kinetics",
  p("It is true that :"),
  opts("A first order reaction is always a single step reaction",
       "A second order reaction is always a multistep reaction",
       "A zero order reaction is a single step reaction",
       "A zero order reaction is a multistep reaction"),
  ["D"],
  p("Zero order reaction is always multi step reaction."))

q(6, "Electrochemistry",
  p(r"Let \(\mathrm{C_{NaCl}}\) and \(\mathrm{C_{BaSO_4}}\) be the conductances (in S) measured for saturated aqueous solutions of NaCl and \(\mathrm{BaSO_4}\) respectively, at a temperature T. Which of the following is false?"),
  opts(r"Ionic mobilities of ions from both salts increase with T.",
       r"\(\mathrm{C_{NaCl} \gg C_{BaSO_4}}\) at a given T",
       r"\(\mathrm{C_{BaSO_4}(T_2) > C_{BaSO_4}(T_1)}\) for \(\mathrm{T_2 \gt T_1}\)",
       r"\(\mathrm{C_{NaCl}(T_2) > C_{NaCl}(T_1)}\) for \(\mathrm{T_2 \gt T_1}\)"),
  ["A", "B", "C", "D"],
  p("(i) Ionic mobilities decrease with increase in temperature due to increase in random motion and hence decrease in relaxation time so decrease in drift speed.",
    r"(i) NaCl is completely soluble salt while \(\mathrm{BaSO_4}\) is sparingly soluble salt so \(\mathrm{C_1 \gg C_2}\).",
    "(ii) On increase in temperature conductance increase."),
  status="BONUS",
  key="Bonus on review (NTA key: option 4, Resonance: option 1)",
  note="All four statements are true, so there is no false statement to pick. Ionic mobility increases with temperature (viscosity falls), which also makes the conductance of both saturated solutions rise with T, and NaCl is far more soluble than BaSO4; Resonance's claim that mobility decreases with T is wrong, and NTA's option (4) is a true statement.")

q(7, "Surface Chemistry",
  p("Tyndall effect is observed when :"),
  opts("The diameter of dispersed particles is similar to the wavelength of light used.",
       "The refractive index of dispersed phase is greater than that of the dispersion medium.",
       "The diameter of dispersed particles is much smaller than the wavelength of light used",
       "The diameter of dispersed particles is much larger than the wavelength of light used."),
  ["A"],
  p("According to NCERT text",
    "The diameter of the dispersed particles is not much smaller than the wavelength of the light used",
    "The intensity of scattered light depends on the difference between the refractive indice of the D.P and D.M., In lyophobic colloids, this difference is appreciable and therefore the tyndal effect is quite well defined but in lyophilic sols the difference is very small and the tyndal effect is very weak.",
    "So, to show Tyndall effect the refractive indices of the dispersed phase and dispersion medium differ greatly in magnitude."))

q(8, "Equilibrium",
  p("An acidic buffer is obtained on mixing :"),
  opts(r"100 mL of 0.1 M \(\mathrm{CH_3COOH}\) and 200 mL of 0.1 M NaOH",
       r"100 mL of 0.1 M \(\mathrm{CH_3COOH}\) and 100 mL of 0.1 M NaOH",
       r"100 mL of 0.1 M HCl and 200 mL of 0.1 M \(\mathrm{CH_3COONa}\)",
       "100 mL of 0.1 M HCl and 200 mL of 0.1 M NaCl"),
  ["C"],
  p("Mixture of weak acid and its salt with strong base acts as buffer solution."))

q(9, "Chemistry in Everyday Life",
  p("The antifertility drug \"Novestrol\" can react with :"),
  opts(r"\(\mathrm{ZnCl_2}\) / HCl ; \(\mathrm{FeCl_3}\) ; Alcoholic HCN",
       r"Alcoholic HCN ; NaOCl ; \(\mathrm{ZnCl_2}\) / HCl",
       r"\(\mathrm{Br_2}\) / water, \(\mathrm{ZnCl_2}\) / HCl ; NaOCl",
       r"\(\mathrm{Br_2}\) / water, \(\mathrm{ZnCl_2}\) / HCl ; \(\mathrm{FeCl_3}\)"),
  ["D"],
  p(img(9, 5, (170, 115, 480, 280), "structure of Novestrol: a steroid skeleton with a phenolic OH on the aromatic ring, a tertiary alcohol OH and a terminal ethynyl group, C triple bond CH, on the five-membered ring, and a methyl group at the ring junction", level=L),
    "Novestrol (Anti Fertility Drugs)",
    "Novestrol has phenolic functional group, alcoholic functional group and Terminal alkyne."),
  note="The source prints the question number 9 and its answer on page 4; the solution (structure of Novestrol) is at the top of the next page.")

at(5)

q(10, "Coordination Compounds",
  p(r"The electronic spectrum of \(\mathrm{[Ti(H_2O)_6]^{3+}}\) shows a single broad peak with a maximum at 20,300 \(\mathrm{cm^{-1}}\). The crystal field stabilization energy (CFSE) of the complex ion, in \(\mathrm{kJ\ mol^{-1}}\), is : (1 \(\mathrm{kJ\ mol^{-1}}\) = 83.7 \(\mathrm{cm^{-1}}\))"),
  opts("242.5", "145.5", "83.7", "97"),
  ["D"],
  p(r"\(\mathrm{[Ti(H_2O)_6]^{3+}}\) \(\Rightarrow\) \(\mathrm{Ti^{3+} = 3d^1\,4s^0}\)",
    r"\(\Rightarrow\ t_{2g}^{1,0,0},\ e_g^{0,0}\)",
    r"\(\mathrm{CFSE} = [-0.4\,n_{t_{2g}} + 0.6\,n_{e_g}]\,\Delta_0 + n(p)\)",
    r"\(= [-0.4 \times 1]\ 20300\)",
    r"\(= -8120\ \mathrm{cm^{-1}}\)",
    r"\(= \dfrac{-8120}{83.7}\ \mathrm{kJ/mole}\)",
    r"\(= -97\ \mathrm{kJ/mole}\)"))

q(11, "Organic Chemistry: Some Basic Principles and Techniques",
  p("Glycerol is separated in soap industries by :"),
  opts("Steam distillation", "Differential distillation", "Fractional distillation", "Distillation under reduced pressure"),
  ["D"],
  p("Glycerol can be separated from spent-lye in soap industry by using Reduce pressure Distillation technique.",
    "(NCERT - Class-IX,Unit-XII, Page.358)"))

q(12, "Solutions",
  p(r"Henry's constant (in kbar) for four gases \(\alpha\), \(\beta\), \(\gamma\) and \(\delta\) in water at 298 K is given below :",
    img(12, 5, (170, 1145, 490, 1220), "table of Henry's constant K_H in kbar: alpha 50, beta 2, gamma 2 times 10 to the power minus 5, delta 0.5", level=L),
    r"(density of water = \(10^3\ \mathrm{kg\ m^{-3}}\) at 298 K) This table implies that :"),
  opts(r"Solubility of \(\gamma\) at 308 K is lower than at 298 K",
       r"The pressure of a 55.5 molal solution of \(\gamma\) is 1 bar",
       r"The pressure of a 55.5 molal solution of \(\delta\) is 250 bar",
       r"\(\alpha\) has the highest solubility in water at a given pressure"),
  ["C"],
  p("(i) Though solubility of gas will decrease with increase in temperature but this conclusion can not be drawn from the given table.",
    r"(ii) For \(\gamma\)",
    r"\[(P)_\gamma = (p_H)_\gamma \cdot (X)_\gamma = 2\times 10^{-2}\left[\dfrac{55.5}{55.5 + \dfrac{1000}{18}}\right] = 10^{-2}\ \mathrm{bar}\]",
    r"(iii) For \(\delta \Rightarrow P_\delta = (k_H)_\delta \cdot (X)_\delta\)",
    r"\[= 0.5 \times 10^3 \times \dfrac{1}{2} = 250\ \mathrm{bar.}\]",
    "(iv) From Henery's law",
    r"\(P = k_H(X)\)",
    r"Higher the value of \(k_H\) smaller will be solubility so \(\gamma\) is more soluble."))

at(6)

q(13, "Organic Chemistry: Some Basic Principles and Techniques",
  p("The Kjeldahl method of Nitrogen estimation fails for which of the following reaction products ?",
    img(13, 6, (170, 560, 500, 1042), "four reactions: (a) nitrobenzene with Sn/HCl; (b) benzonitrile, C6H5-CN, with LiAlH4; (c) benzyl cyanide, C6H5-CH2CN, with (i) SnCl2 + HCl, (ii) H2O; (d) aniline with NaNO2/HCl", level=L)),
  opts("(a) and (d)", "(a), (c) and (d)", "(b) and (c)", "(c) and (d)"),
  ["D"],
  p(img(13, 6, (170, 1103, 1010, 1412), "benzonitrile with LiAlH4 gives benzylamine (N present in the product, so it shows the Kjeldahl test); aniline with NaNO2/HCl gives benzenediazonium chloride (the -N2+ group never shows the Kjeldahl test); benzyl cyanide with SnCl2/HCl gives phenylacetaldehyde (N absent, so no Kjeldahl test)", level=L),
    img(13, 7, (170, 115, 1010, 220), "benzonitrile with H2/Ni gives benzylamine, which gives a positive Kjeldahl test due to the -NH2 group", level=L)),
  note="The lettering in the printed solution differs from the question: it takes benzonitrile/LiAlH4 as (a), aniline/NaNO2 as (b), benzyl cyanide/SnCl2 as (c) and adds benzonitrile/H2/Ni as (d). The answer, option (4), is the same.")

at(7)

q(14, "Chemical Bonding and Molecular Structure",
  p(r"If the boiling point of \(\mathrm{H_2O}\) is 373 K, the boiling point of \(\mathrm{H_2S}\) will be :"),
  opts("equal to 373 K", "greater than 300 K but less than 373 K", "less than 300 K", "more than 373 K"),
  ["C"],
  p(r"At room temperature water is liquid and has boiling point 373 K due to hydrogen bonding. Where as \(\mathrm{H_2S}\) is gas and it has no hydrogen bonding. Hence boiling point of \(\mathrm{H_2S}\) is less than 300 K [Boiling point of \(\mathrm{H_2S}\) is \(-60^\circ\)C]"))

q(15, "Chemical Bonding and Molecular Structure",
  p(r"Of the species, NO, \(\mathrm{NO^+}\), \(\mathrm{NO^{2+}}\) and \(\mathrm{NO^-}\), the one with minimum bond strength is :"),
  opts("NO", r"\(\mathrm{NO^{2+}}\)", r"\(\mathrm{NO^{-1}}\)", r"\(\mathrm{NO^+}\)"),
  ["C"],
  p(r"Species and bond order: (1) \(\mathrm{NO^+}\), 3; (2) \(\mathrm{NO^{2+}}\), 2.5; (3) \(\mathrm{NO^-}\), 2; (4) NO, 2.5",
    r"Bond strength \(\propto\) bond order"),
  note="The solution's table numbers the species (1) NO+, (2) NO2+, (3) NO-, (4) NO, which is not the order of the question's options; the answer given, option (3), is NO-, the species with bond order 2.")

q(16, "Aldehydes, Ketones and Carboxylic Acids",
  p(r"An organic compound [A], molecular formula \(\mathrm{C_{10}H_{20}O_2}\) was hydrolysed with dilute sulphuric acid to given a carboxylic acid [B] and an alcohol [C]. Oxidation of [C] with \(\mathrm{CrO_3 - H_2SO_4}\) produced [B]. Which of the following structures are not possible for [A]"),
  [{"label": "A", "body": img(16, 7, (205, 775, 610, 885), "ester CH3-CH2-CH(CH3)-COO-CH2-CH(CH3)-CH2CH3", level=L)},
   {"label": "B", "body": img(16, 7, (205, 890, 590, 1005), "ester CH3-CH2-CH(CH3)-O-CO-CH2-CH(CH3)-CH2CH3", level=L)},
   {"label": "C", "body": img(16, 7, (205, 1010, 490, 1042), "ester (CH3)3C-COO-CH2-C(CH3)3", level=L)},
   {"label": "D", "body": img(16, 7, (205, 1045, 550, 1080), "ester CH3CH2CH2COOCH2CH2CH2CH3", level=L)}],
  ["B"],
  p(img(16, 7, (170, 1104, 1095, 1365), "ester A, CH3-CH2-CH(CH3)-COO-CH2-CH(CH3)-CH2-CH3, hydrolysed with dilute H2SO4 gives acid B, CH3-CH2-CH(CH3)-COOH, and alcohol C, HO-CH2-CH(CH3)-CH2-CH3; oxidation of C with CrO3/H+ gives the same acid B", level=L),
    "Same as (3) & (4) options."))

at(8)

q(17, "Coordination Compounds",
  p("The complex that can show optical activity is :"),
  opts(r"trans-\(\mathrm{[Cr(Cl_2)(ox)_2]^{3-}}\)",
       r"trans-\(\mathrm{[Fe(NH_3)_2(CN)_4]^{-}}\)",
       r"cis-\(\mathrm{[Fe(NH_3)_2(CN)_4]^{-}}\)",
       r"cis-\(\mathrm{[CrCl_2(ox)_2]^{3-}}\) (ox = oxalate)"),
  ["D"],
  p(r"Only cis-\(\mathrm{[CrCl_2(OX)_2]^{3-}}\) show optical isomerism while its trans form do not show optical isomerism due to presence of plane of symmetry."))

q(18, "The p-Block Elements",
  p("Aqua regia is used for dissolving noble metals (Au, Pt, etc.). The gas evolved in this process is :"),
  opts(r"\(\mathrm{N_2}\)", "NO", r"\(\mathrm{N_2O_5}\)", r"\(\mathrm{N_2O_3}\)"),
  ["B"],
  p(r"Aqua regia is \(\mathrm{HNO_3 : HCl}\)",
    "1 : 3",
    r"\(\mathrm{HNO_3 + 3HCl \longrightarrow 2H_2O + NO + 3[Cl]}\)",
    r"(i) \(\mathrm{Au + 3[Cl] \longrightarrow AuCl_3 \xrightarrow{HCl} HAuCl_4}\)",
    r"(ii) \(\mathrm{Pt + 4[Cl] \longrightarrow PtCl_4 \xrightarrow{HCl} H_2PtCl_6}\)"))

q(19, "Hydrocarbons",
  p("Which of the following compounds produces an optically inactive compound on hydrogenation ?"),
  [{"label": "A", "body": img(19, 8, (205, 710, 312, 795), "skeletal structure of a chiral alkene with H and CH3 on the stereocentre (wedge and hash bonds), an isopropyl group and an isopropenyl-type terminal =CH2 group on the same carbon neighbour", level=L)},
   {"label": "B", "body": img(19, 8, (490, 710, 642, 792), "skeletal structure of a chiral alkene with H and CH3 on the stereocentre and a longer chain ending in an internal trisubstituted double bond", level=L)},
   {"label": "C", "body": img(19, 8, (205, 810, 348, 880), "skeletal structure of a chiral alkene with H and CH3 on the stereocentre, a chain with an internal double bond on one side and an ethyl group on the other", level=L)},
   {"label": "D", "body": img(19, 8, (490, 805, 615, 880), "skeletal structure of a chiral alkene with H and CH3 on the stereocentre, an isopropyl-type branch on one side and a CH=CH-CH3 chain on the other", level=L)}],
  ["A"],
  p(img(19, 8, (170, 905, 500, 1000), "the alkene of option (1) with H2/Ni gives the saturated compound, whose stereocentre now carries two identical isopropyl groups, so it is optically inactive", level=L),
    "Optically inactive"))

q(20, "Organic Chemistry: Some Basic Principles and Techniques",
  p("Which one of the following compounds possesses the most acidic hydrogen ?"),
  [{"label": "A", "body": r"\(\mathrm{H_3C - C \equiv C - H}\)"},
   {"label": "B", "body": img(20, 8, (560, 1070, 700, 1140), "malononitrile, NC-CH2-CN: a CH2 group with a cyano group, C triple bond N, on each side", level=L)},
   {"label": "C", "body": img(20, 8, (200, 1155, 390, 1270), "trimethyl methanetricarboxylate: a central CH carrying three COOCH3 (ester) groups", level=L)},
   {"label": "D", "body": img(20, 8, (560, 1175, 700, 1260), "acetone, CH3-CO-CH3", level=L)}],
  ["C"],
  p(r"Acidic strength \(\propto\) \(-\)I, \(-\)M effect due to strong \(-\)I, \(-\)M effect of 3 \(-\) \(\mathrm{COOCH_3}\), it has most acidic Hydrogen."))

at(9)

q(21, "Hydrocarbons",
  p("The total number of monohalogenated organic products in the following (including stereoisomers) reaction is__________.",
    img(21, 9, (440, 165, 760, 270), "A, the simplest optically active alkene, treated with (i) H2/Ni/heat and then (ii) X2/heat", level=L)),
  [],
  {"value": 8, "tolerance": 0},
  p(img(21, 9, (170, 290, 580, 800), "3-methylpent-1-ene, CH3-CH(C2H5)-CH=CH2, with H2/Ni gives 3-methylpentane; Cl2/HCl then gives four kinds of monochloro product: 2-chloro-3-methylpentane (4, two pairs of enantiomers), 3-chloro-3-methylpentane (1), 1-chloro-3-methylpentane (2, d + l) and 3-(chloromethyl)pentane (1)", level=L)),
  note="The printed counts on the solution's structures add up to the answer: 4 + 1 + 2 + 1 = 8.")

q(22, "Electrochemistry",
  p(r"The photoelectric current from Na (work function, \(\mathrm{w_0}\) = 2.3 eV) is stopped by the output voltage of the cell",
    r"\(\mathrm{Pt(s)|H_2(g,\ 1bar)\ |\ HCl(aq.,\ pH = 1)\ |\ AgCl(s)\ |\ Ag(s)}\)",
    r"the pH of aq. HCl required to stop the photoelectric current from K(\(\mathrm{w_0}\) = 2.25 eV), all other conditions remaining the same, is ........ \(\times\ 10^{-2}\) (to the nearest integer).",
    "Given",
    r"\(2.303\dfrac{RT}{F} = 0.06\ \mathrm{V};\ E^0_{\mathrm{AgCl|Ag|Cl^-}} = 0.22\ \mathrm{V}\)"),
  [],
  {"value": 142, "tolerance": 0},
  p(r"Sodium metal :",
    r"\(E = E_0 + (KE)_{max}\) ; \(E^0_{cell} = 0.22\ \mathrm{V}\)",
    "Cell reaction",
    r"Cathode : \(\mathrm{AgCl(s) + e^- \longrightarrow Ag(s) + Cl^-(aq)}\)",
    r"Anode : \(\dfrac{1}{2}\mathrm{H_2(g) \longrightarrow H^+(aq) + e^-}\)",
    r"Overall : \(\mathrm{AgCl(s) + \dfrac{1}{2}H_2(g) \longrightarrow Ag(s) + H^+(aq) + Cl^-(aq)}\)",
    r"\(E_{cell} = E^0_{cell} - \dfrac{0.06}{1}\log[\mathrm{H^+}][\mathrm{Cl^-}]\)",
    r"\(E_{cell} = 0.22 - \dfrac{0.06}{1}\log[10^{-1}][10^{-1}] = 0.22 + 0.12 = 0.34\ \mathrm{V}\)",
    r"\((KE)_{max} = E_{cell} = 0.34\ \mathrm{eV}\)",
    r"So \(E = 2.3 + 0.34 = 2.64\ \mathrm{eV}\) = Energy of photon incident",
    "For potassium metal :",
    r"\(E = E_0 + (KE)_{max}\)",
    r"\(2.64 = 2.25 + (KE)_{max}\)",
    r"\((KE)_{max} = 0.39 = E_{cell}\)",
    "Cell reaction",
    r"Cathode : \(\mathrm{AgCl(s) + e^- \longrightarrow Ag(s) + Cl^-(aq)}\)",
    r"Anode : \(\dfrac{1}{2}\mathrm{H_2(g) \longrightarrow H^+(aq) + e^-}\)",
    r"Overall : \(\mathrm{AgCl(s) + \dfrac{1}{2}H_2(g) \longrightarrow Ag(s) + H^+(aq) + Cl^-(aq)}\)",
    r"\(E_{cell} = E^0_{cell} - \dfrac{0.06}{1}\log[\mathrm{H^+}][\mathrm{Cl^-}]\)",
    r"\(0.39 = 0.22 - 0.12\log[\mathrm{H^+}]\)",
    r"\(0.17 = 0.12 \times \mathrm{pH}\)",
    "pH = 17/12 = 1.4166 = 1.42"),
  key="Verified on review (NTA key: 58, Resonance: 142)",
  note="Photon energy = 2.3 + 0.34 = 2.64 eV, so K needs a stopping voltage of 0.39 V = 0.22 + 0.12 pH, giving pH = 1.42 = 142 x 10^-2. NTA's 58 does not follow from the data; Resonance's 142 is right.")

at(10)

q(23, "Solutions",
  p(r"The mole fraction of glucose (\(\mathrm{C_6H_{12}O_6}\)) in an aqueous binary solution is 0.1. The mass percentage of water in it, to the nearest integer, is ........."),
  [],
  {"value": 47, "tolerance": 0},
  p("Let total mole of solution = 1",
    "so mole of glucose = 0.1",
    r"mole of \(\mathrm{H_2O}\) = 0.9",
    r"\(\%\ \mathrm{(w/w)\ of\ H_2O} = \left[\dfrac{0.9 \times 18}{0.9\times 18 + 0.1 \times 180}\right]\times 100\)",
    r"\(= 47.368\)",
    r"\(= 47.37\)"))

q(24, "Hydrogen",
  p(r"The volume strength of 8.9 M \(\mathrm{H_2O_2}\) solution calculated at 273 K and 1 atm is ......... (R = 0.0821 L atm \(\mathrm{K^{-1}\ mol^{-1}}\)) (rounded off to the nearest integer)"),
  [],
  {"value": 100, "tolerance": 0},
  p(r"Molarity of \(\mathrm{H_2O_2}\) solution = \(\left\{\dfrac{\text{Volume strength}}{11.2}\right\}\)",
    r"Volume strength = 8.9 \(\times\) 11.2",
    r"= 99.68 V"))

at(11)

q(25, "The Solid State",
  p(r"An element with molar mass \(2.7 \times 10^{-2}\ \mathrm{kg\ mol^{-1}}\) forms a cubic unit cell with edge length 405 pm. If its density is \(2.7 \times 10^3\ \mathrm{kg\ m^{-3}}\), the radius of the element is approximately .......... \(\times\ 10^{-12}\) m (to the nearest integer)"),
  [],
  {"value": 143, "tolerance": 0},
  p(r"\(d = \dfrac{Z \times M}{N_a \times \text{Volume}}\)",
    r"\(2.7 = \dfrac{Z \times 27}{6.02\times 10^{23} \times [4.05\times 10^{-8}]^3}\)",
    r"\(Z = 4 \Rightarrow\) fcc unit cell",
    r"For fcc unit cell \(4r = \sqrt{2}a\)",
    r"\(r = \dfrac{1.414 \times 405}{4}\)",
    "= 143.1675 pm",
    "= 143.17 pm"),
  note="The solution prints the edge length as 4.05 x 10^-3 in the density calculation; it is 405 pm = 4.05 x 10^-8 cm (the formula is used in g and cm), so the exponent is a typo that does not change the answer.")

paper.save()
