"""AIPMT 2014 (4 May 2014), booklet code Q, Chemistry (Q1-Q4 and Q6-Q45 as printed; Q5 in this booklet is a Biology question), from the scanned candidate's copy with printed answers."""
from transcribe.kit import Paper, opts, p

paper = Paper("2014-c1-che")
q, img, at = paper.q, paper.img, paper.at

OLD = "Syllabus: {} (not in the NEET 2026 syllabus)"

at(3)

q(1, "Haloalkanes and Haloarenes",
  p("Which of the following compounds will undergo racemisation when solution of KOH hydrolyses?",
    img(1, 3, (200, 205, 450, 525), "four alkyl chlorides: (i) benzyl chloride C6H5CH2Cl, (ii) CH3CH2CH2Cl, (iii) (CH3)2CH-CH2Cl, (iv) a carbon bearing H, Cl, CH3 and C2H5")),
  opts("(ii) and (iv)", "(iii) and (iv)", "(i) and (iv)", "(i) and (ii)"),
  ["C"],
  None,
  status="BONUS",
  note="Answer: the printed key gives (3); Resonance's key for code Q marks Q1 as Bonus (no single correct option: only (iv) is chiral, and no option lists (iv) alone). Printed answer (3) kept as the tentative answer.")

q(2, "Redox Reactions",
  p(r"The reaction of aqueous \(\mathrm{KMnO_4}\) with \(\mathrm{H_2O_2}\) in acidic conditions gives :"),
  opts(r"\(\mathrm{Mn^{2+}}\) and \(\mathrm{O_2}\)", r"\(\mathrm{Mn^{2+}}\) and \(\mathrm{O_3}\)",
       r"\(\mathrm{Mn^{4+}}\) and \(\mathrm{MnO_2}\)", r"\(\mathrm{Mn^{4+}}\) and \(\mathrm{O_2}\)"),
  ["A"], None)

q(3, "The p-Block Elements",
  p("Which one of the following is <b>not</b> a common component of Photochemical Smog ?"),
  opts("Acrolein", "Peroxyacetyl nitrate", "Chlorofluorocarbons", "Ozone"),
  ["C"], None,
  note=OLD.format("Environmental Chemistry"))

q(4, "Amines",
  p(r"Which of the following will be most stable diazonium salt \(\mathrm{RN_2^+X^-}\) ?"),
  opts(r"\(\mathrm{C_6H_5N_2^+X^-}\)", r"\(\mathrm{CH_3CH_2N_2^+X^-}\)", r"\(\mathrm{C_6H_5CH_2N_2^+X^-}\)", r"\(\mathrm{CH_3N_2^+X^-}\)"),
  ["A"], None)

q(6, "Some Basic Concepts of Chemistry",
  p(r"1.0 g of magnesium is burnt with 0.56 g \(\mathrm{O_2}\) in a closed vessel. Which reactant is left in excess and how much ?",
    "(At. wt. Mg = 24; O = 16)"),
  opts(r"\(\mathrm{O_2}\), 0.16 g", "Mg, 0.44 g", r"\(\mathrm{O_2}\), 0.28 g", "Mg, 0.16 g"),
  ["D"], None)

q(7, "Hydrocarbons",
  p(r"What products are formed when the following compound is treated with \(\mathrm{Br_2}\) in the presence of \(\mathrm{FeBr_3}\) ?",
    img(7, 3, (715, 485, 830, 605), "m-xylene, a benzene ring with two methyl groups meta to each other")),
  opts(img(7, 3, (770, 600, 1075, 715), "option 1: two bromo-dimethylbenzenes, one with Br ortho to one methyl and para to the other, and one with Br at the carbon between the methyl groups"),
       img(7, 3, (770, 722, 1075, 850), "option 2: two bromo-dimethylbenzenes"),
       img(7, 3, (770, 855, 1075, 990), "option 3: two bromo-dimethylbenzenes"),
       img(7, 3, (770, 995, 1075, 1110), "option 4: two bromo-dimethylbenzenes")),
  ["B"], None)

q(8, "Biomolecules",
  p("Which of the following organic compounds polymerizes to form the polyester Dacron ?"),
  opts("Benzoic acid and ethanol", "Terephthalic acid and ethylene glycol",
       r"Benzoic acid and para \(\mathrm{HO-(C_6H_4)-OH}\)", r"Propylene and para \(\mathrm{HO-(C_6H_4)-OH}\)"),
  ["B"], None,
  note=OLD.format("Polymers"))

q(9, "Redox Reactions",
  p(r"In acidic medium, \(\mathrm{H_2O_2}\) changes \(\mathrm{Cr_2O_7^{2-}}\) to \(\mathrm{CrO_5}\) which has two (\(-\mathrm{O-O-}\)) bonds. Oxidation state of Cr in \(\mathrm{CrO_5}\) is :"),
  opts("+3", "+6", "-10", "+5"),
  ["B"], None)

at(4)

q(10, "Classification of Elements and Periodicity in Properties",
  p("Which of the following orders of ionic radii is correctly represented ?"),
  opts(r"\(\mathrm{Na^+ > F^- > O^{2-}}\)", r"\(\mathrm{F^- > O^{2-} > Na^+}\)", r"\(\mathrm{Al^{3+} > Mg^{2+} > N^{3-}}\)", r"\(\mathrm{H^- > H^+ > H}\)"),
  ["D"],
  None,
  status="BONUS",
  note="No answer is printed for Q10 in the scanned copy, and Resonance's key for code Q marks it Bonus. None of the four orders is chemically correct (the true order is O2- > F- > Na+ and H- > H > H+), so no option can be chosen; (4) is a placeholder only.")

q(11, "Equilibrium",
  p("Which of the following salts will give highest pH in water ?"),
  opts(r"\(\mathrm{NaCl}\)", r"\(\mathrm{Na_2CO_3}\)", r"\(\mathrm{CuSO_4}\)", r"\(\mathrm{KCl}\)"),
  ["B"], None)

q(12, "Alcohols, Phenols and Ethers",
  p("Which of the following will <b>not</b> be soluble in sodium hydrogen carbonate ?"),
  opts("Benzoic acid", r"<i>o</i>-Nitrophenol", "Benzenesulphonic acid", "2,4,6-trinitrophenol"),
  ["B"], None)

q(13, "Thermodynamics",
  p("For the reaction :",
    r"\(\mathrm{X_2O_4}(l) \longrightarrow 2\mathrm{XO_2}(g)\)",
    r"\(\Delta U = 2.1\) k cal, \(\Delta S = 20\) cal K<sup>-1</sup> at 300 K",
    r"Hence, \(\Delta G\) is :"),
  opts("-2.7 k cal", "9.3 k cal", "-9.3 k cal", "2.7 k cal"),
  ["A"], None)

q(14, "Amines",
  p("In the following reaction, the product (A) is :",
    img(14, 4, (160, 1095, 480, 1190), "benzenediazonium chloride reacting with aniline in the presence of H+ to give (A), a yellow dye")),
  opts(img(14, 4, (205, 1210, 410, 1300), "a benzene ring joined by N=N to the ortho position of aniline"),
       img(14, 4, (205, 1305, 470, 1400), "a benzene ring joined by N=N to the meta position of aniline"),
       img(14, 4, (205, 1400, 465, 1470), "a benzene ring joined by N=N to the para position of aniline, 4-aminoazobenzene"),
       img(14, 4, (205, 1480, 470, 1525), "two benzene rings joined by N=N-NH")),
  ["C"], None)

q(15, "Equilibrium",
  p(r"Using the Gibbs energy change, \(\Delta G^\circ = +63.3\) kJ, for the following reaction,",
    r"\(\mathrm{Ag_2CO_3(s) \rightleftharpoons 2Ag^+(aq) + CO_3^{2-}(aq)}\)",
    r"the \(K_{sp}\) of \(\mathrm{Ag_2CO_3(s)}\) in water at 25\(^\circ\)C is :",
    r"(R = 8.314 J K<sup>-1</sup> mol<sup>-1</sup>)"),
  opts(r"\(8.0 \times 10^{-12}\)", r"\(2.9 \times 10^{-3}\)", r"\(7.9 \times 10^{-2}\)", r"\(3.2 \times 10^{-26}\)"),
  ["A"], None)

q(16, "Alcohols, Phenols and Ethers",
  p(r"Identify Z in the sequence of reactions :",
    r"\(\mathrm{CH_3CH_2CH{=}CH_2 \xrightarrow{HBr/H_2O_2} Y \xrightarrow{C_2H_5ONa} Z}\)"),
  opts(r"\(\mathrm{(CH_3)_2CH-O-CH_2CH_3}\)", r"\(\mathrm{CH_3(CH_2)_4-O-CH_3}\)",
       r"\(\mathrm{CH_3CH_2-CH(CH_3)-O-CH_2CH_3}\)", r"\(\mathrm{CH_3-(CH_2)_3-O-CH_2CH_3}\)"),
  ["D"], None)

q(17, "Organic Chemistry: Some Basic Principles and Techniques",
  p(r"In the Kjeldahl's method for estimation of nitrogen present in a soil sample, ammonia evolved from 0.75 g of sample neutralized 10 mL of 1M \(\mathrm{H_2SO_4}\). The percentage of nitrogen in the soil is :"),
  opts("45.33", "35.33", "43.33", "37.33"),
  ["D"], None)

q(18, "Solutions",
  p("Which property of colloids is <b>not</b> dependent on the charge on colloidal particles ?"),
  opts("Electrophoresis", "Electro-osmosis", "Tyndall effect", "Coagulation"),
  ["C"], None,
  note=OLD.format("Surface Chemistry"))

q(19, "Equilibrium",
  p(r"For a given exothermic reaction, \(K_p\) and \(K_p'\) are the equilibrium constants at temperatures \(T_1\) and \(T_2\), respectively. Assuming that heat of reaction is constant in temperature range between \(T_1\) and \(T_2\), it is readily observed that :"),
  opts(r"\(K_p &lt; K_p'\)", r"\(K_p = K_p'\)", r"\(K_p = \frac{1}{K_p'}\)", r"\(K_p &gt; K_p'\)"),
  ["D"],
  None,
  status="BONUS",
  note="The printed key gives (4); Resonance's key for code Q marks Q19 as Bonus (the question does not say whether T2 is higher than T1, so (1) or (4) could be right). Printed answer (4) kept as the tentative answer.")

at(5)

q(20, "Some Basic Concepts of Chemistry",
  p(r"When 22.4 litres of \(\mathrm{H_2(g)}\) is mixed with 11.2 litres of \(\mathrm{Cl_2(g)}\), each at S.T.P., the moles of HCl (g) formed is equal to :"),
  opts(r"2 mol of HCl (g)", r"0.5 mol of HCl (g)", r"1.5 mol of HCl (g)", r"1 mol of HCl (g)"),
  ["D"], None)

q(21, "Biomolecules",
  p("Which one of the following is an example of a thermosetting polymer ?"),
  opts(img(21, 5, (195, 430, 360, 500), "poly(vinyl chloride) repeat unit, -CH2-CHCl-"),
       img(21, 5, (195, 500, 545, 575), "nylon-6,6 repeat unit, -NH-(CH2)6-NH-CO-(CH2)4-CO-"),
       img(21, 5, (195, 570, 505, 655), "phenol-formaldehyde (Bakelite) repeat unit, hydroxy-substituted benzene rings joined by CH2 groups"),
       img(21, 5, (195, 665, 450, 745), "neoprene repeat unit, -CH2-CCl=CH-CH2-")),
  ["C"], None,
  note=OLD.format("Polymers"))

q(22, "Aldehydes, Ketones and Carboxylic Acids",
  p("Which one is most reactive towards Nucleophilic addition reaction ?"),
  opts(img(22, 5, (195, 800, 335, 862), "acetophenone, a benzene ring bearing COCH3"),
       img(22, 5, (195, 870, 295, 990), "4-methylbenzaldehyde, a benzene ring with CHO and a para CH3"),
       img(22, 5, (195, 1000, 295, 1115), "4-nitrobenzaldehyde, a benzene ring with CHO and a para NO2"),
       img(22, 5, (195, 1125, 345, 1190), "benzaldehyde, a benzene ring bearing CHO")),
  ["C"], None)

q(23, "Structure of Atom",
  p(r"Calculate the energy in joule corresponding to light of wavelength 45 nm : (Planck's constant \(h = 6.63 \times 10^{-34}\) Js; speed of light \(c = 3 \times 10^8\) ms<sup>-1</sup>)"),
  opts(r"\(6.67 \times 10^{11}\)", r"\(4.42 \times 10^{-15}\)", r"\(4.42 \times 10^{-18}\)", r"\(6.67 \times 10^{15}\)"),
  ["C"], None)

q(24, "Chemical Bonding and Molecular Structure",
  p(r"Which of the following organic compounds has same hybridization as its combustion product-(\(\mathrm{CO_2}\)) ?"),
  opts("Ethyne", "Ethene", "Ethanol", "Ethane"),
  ["A"], None)

q(25, "Classification of Elements and Periodicity in Properties",
  p(r"\(\mathrm{Be^{2+}}\) is isoelectronic with which of the following ions ?"),
  opts(r"\(\mathrm{Li^+}\)", r"\(\mathrm{Na^+}\)", r"\(\mathrm{Mg^{2+}}\)", r"\(\mathrm{H^+}\)"),
  ["A"], None,
  note="Answer: the printed key gives (1), Resonance's key for code Q gives (2); (1) is correct because Be2+ has 2 electrons, as has Li+ (Na+ and Mg2+ have 10, H+ has none).")

q(26, "The d- and f-Block Elements",
  p("Magnetic moment 2.83 BM is given by which of the following ions ?",
    "(At. nos. Ti = 22, Cr = 24, Mn = 25, Ni = 28)"),
  opts(r"\(\mathrm{Ni^{2+}}\)", r"\(\mathrm{Cr^{3+}}\)", r"\(\mathrm{Mn^{2+}}\)", r"\(\mathrm{Ti^{3+}}\)"),
  ["A"], None)

q(27, "Electrochemistry",
  p(r"The weight of silver (at.wt. = 108) displaced by a quantity of electricity which displaces 5600 mL of \(\mathrm{O_2}\) at STP will be :"),
  opts("10.8 g", "54.0 g", "108.0 g", "5.4 g"),
  ["C"], None,
  note="Answer: the printed key gives (1), Resonance's key for code Q gives (3); (3) is correct because 5600 mL of O2 is 0.25 mol = 1 mol of electrons, which deposits 1 mol of Ag = 108 g.")

q(28, "Equilibrium",
  p(r"For the reversible reaction :",
    r"\(\mathrm{N_2(g) + 3H_2(g) \rightleftharpoons 2NH_3(g)}\) + heat",
    "The equilibrium shifts in forward direction :"),
  opts("by decreasing the pressure",
       r"by decreasing the concentrations of \(\mathrm{N_2(g)}\) and \(\mathrm{H_2(g)}\)",
       "by increasing pressure and decreasing temperature",
       r"by increasing the concentration of \(\mathrm{NH_3(g)}\)"),
  ["C"], None)

q(29, "Redox Reactions",
  p("The pair of compounds that can exist together is :"),
  opts(r"\(\mathrm{HgCl_2, SnCl_2}\)", r"\(\mathrm{FeCl_2, SnCl_2}\)", r"\(\mathrm{FeCl_3, KI}\)", r"\(\mathrm{FeCl_3, SnCl_2}\)"),
  ["B"], None)

q(30, "Coordination Compounds",
  p("Which of the following complexes is used to be as an anticancer agent ?"),
  opts(r"<i>cis</i>-\(\mathrm{[PtCl_2(NH_3)_2]}\)", r"<i>cis</i>-\(\mathrm{K_2[PtCl_2Br_2]}\)", r"\(\mathrm{Na_2CoCl_4}\)", r"<i>mer</i>-\(\mathrm{[Co(NH_3)_3Cl_3]}\)"),
  ["A"], None)

q(31, "Coordination Compounds",
  p("Among the following complexes the one which shows Zero crystal field stabilization energy (CFSE) is :"),
  opts(r"\(\mathrm{[Fe(H_2O)_6]^{3+}}\)", r"\(\mathrm{[Co(H_2O)_6]^{2+}}\)", r"\(\mathrm{[Co(H_2O)_6]^{3+}}\)", r"\(\mathrm{[Mn(H_2O)_6]^{3+}}\)"),
  ["A"], None)

at(6)

q(32, "Chemical Bonding and Molecular Structure",
  p("If a is the length of the side of a cube, the distance between the body centered atom and one corner atom in the cube will be :"),
  opts(r"\(\frac{4}{\sqrt{3}}a\)", r"\(\frac{\sqrt{3}}{4}a\)", r"\(\frac{\sqrt{3}}{2}a\)", r"\(\frac{2}{\sqrt{3}}a\)"),
  ["C"], None,
  note=OLD.format("Solid State"))

q(33, "Chemical Bonding and Molecular Structure",
  p("Which one of the following species has plane triangular shape ?"),
  opts(r"\(\mathrm{NO_3^-}\)", r"\(\mathrm{NO_2^-}\)", r"\(\mathrm{CO_2}\)", r"\(\mathrm{N_3^-}\)"),
  ["A"], None)

q(34, "Chemical Bonding and Molecular Structure",
  p("Which of the following molecules has the maximum dipole moment ?"),
  opts(r"\(\mathrm{CH_4}\)", r"\(\mathrm{NH_3}\)", r"\(\mathrm{NF_3}\)", r"\(\mathrm{CO_2}\)"),
  ["B"], None)

q(35, "The p-Block Elements",
  p("Acidity of diprotic acids in aqueous solutions increases in the order :"),
  opts(r"\(\mathrm{H_2Se &lt; H_2S &lt; H_2Te}\)", r"\(\mathrm{H_2Te &lt; H_2S &lt; H_2Se}\)",
       r"\(\mathrm{H_2Se &lt; H_2Te &lt; H_2S}\)", r"\(\mathrm{H_2S &lt; H_2Se &lt; H_2Te}\)"),
  ["D"], None)

q(36, "The d- and f-Block Elements",
  p("Reason of lanthanoid contraction is :"),
  opts("Increasing nuclear charge", "Decreasing nuclear charge", "Decreasing screening effect",
       r"Negligible screening effect of '\(f\)' orbitals"),
  ["D"], None)

q(37, "Thermodynamics",
  p("Which of the following statements is <b>correct</b> for the spontaneous adsorption of a gas ?"),
  opts(r"\(\Delta S\) is negative and therefore, \(\Delta H\) should be highly negative.",
       r"\(\Delta S\) is positive and, therefore, \(\Delta H\) should be negative.",
       r"\(\Delta S\) is positive and, therefore, \(\Delta H\) should also be highly positive.",
       r"\(\Delta S\) is negative and, therefore, \(\Delta H\) should be highly positive."),
  ["A"], None,
  note=OLD.format("Surface Chemistry"))

q(38, "Biomolecules",
  p("Artificial sweetner which is stable under cold conditions <b>only</b> is :"),
  opts("Sucralose", "Aspartame", "Alitame", "Saccharine"),
  ["B"], None,
  note=OLD.format("Chemistry in Everyday Life"))

q(39, "Some Basic Concepts of Chemistry",
  p(r"Equal masses of \(\mathrm{H_2}\), \(\mathrm{O_2}\) and methane have been taken in a container of volume V at temperature 27\(^\circ\)C in identical conditions. The ratio of the volumes of gases \(\mathrm{H_2 : O_2}\) : methane would be :"),
  opts("16 : 8 : 1", "16 : 1 : 2", "8 : 1 : 2", "8 : 16 : 1"),
  ["B"], None)

q(40, "Redox Reactions",
  p(r"(a) \(\mathrm{H_2O_2 + O_3 \rightarrow H_2O + 2O_2}\)",
    r"(b) \(\mathrm{H_2O_2 + Ag_2O \rightarrow 2Ag + H_2O + O_2}\)",
    "Role of hydrogen peroxide in the above reactions is respectively :"),
  opts("reducing in (a) and oxidizing in (b)", "reducing in (a) and (b)", "oxidizing in (a) and (b)", "oxidizing in (a) and reducing in (b)"),
  ["B"], None)

q(41, "Alcohols, Phenols and Ethers",
  p("Among the following sets of reactants which one produces anisole ?"),
  opts(r"\(\mathrm{C_6H_5OH; NaOH; CH_3I}\)", r"\(\mathrm{C_6H_5OH}\); neutral \(\mathrm{FeCl_3}\)",
       r"\(\mathrm{C_6H_5-CH_3; CH_3COCl; AlCl_3}\)", r"\(\mathrm{CH_3CHO; RMgX}\)"),
  ["A"], None)

q(42, "Electrochemistry",
  p(r"When 0.1 mol \(\mathrm{MnO_4^{2-}}\) is oxidised the quantity of electricity required to completely oxidise \(\mathrm{MnO_4^{2-}}\) to \(\mathrm{MnO_4^-}\) is :"),
  opts(r"\(2 \times 96500\) C", "9650 C", "96.50 C", "96500 C"),
  ["B"], None)

q(43, "Solutions",
  p("Of the following 0.10 m aqueous solutions, which one will exhibit the largest freezing point depression ?"),
  opts(r"\(\mathrm{C_6H_{12}O_6}\)", r"\(\mathrm{Al_2(SO_4)_3}\)", r"\(\mathrm{K_2SO_4}\)", r"\(\mathrm{KCl}\)"),
  ["B"], None)

q(44, "Structure of Atom",
  p(r"What is the maximum number of orbitals that can be identified with the following quantum numbers ?",
    r"\(n = 3, l = 1, m_l = 0\)"),
  opts("2", "3", "4", "1"),
  ["D"], None)

at(7)

q(45, "Biomolecules",
  p(r"D(+) glucose reacts with hydroxyl amine and yields an oxime. The structure of the oxime would be :"),
  opts(img(45, 7, (225, 190, 420, 400), "open-chain glucose oxime, CH=NOH at the top, then HO-C-H, HO-C-H, H-C-OH, H-C-OH and CH2OH"),
       img(45, 7, (222, 420, 400, 625), "open-chain oxime, CH=NOH at the top, then HO-C-H, H-C-OH, HO-C-H, H-C-OH and CH2OH"),
       img(45, 7, (222, 640, 400, 850), "open-chain oxime, CH=NOH at the top, then H-C-OH, HO-C-H, H-C-OH, H-C-OH and CH2OH"),
       img(45, 7, (205, 865, 400, 1075), "open-chain oxime, CH=NOH at the top, then H-C-OH, HO-C-H, HO-C-H, H-C-OH and CH2OH")),
  ["C"], None)

paper.save()
