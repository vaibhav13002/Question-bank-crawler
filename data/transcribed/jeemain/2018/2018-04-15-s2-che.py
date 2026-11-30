"""15 Apr 2018 Shift 2, Chemistry (Q31-Q60), from Career Point's whole-paper questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2018-04-15-s2-che")
q, img, at = paper.q, paper.img, paper.at

GOC = "Organic Chemistry: Some Basic Principles and Techniques"
BOND = "Chemical Bonding and Molecular Structure"
ALC = "Alcohols, Phenols and Ethers"
PB = "The p-Block Elements"
HAL = "Haloalkanes and Haloarenes"
COORD = "Coordination Compounds"
THERMO = "Thermodynamics"
EQ = "Equilibrium"

at(5)

q(31, "Amines",
  p("The increasing order of diazotization of the of the following compounds is :",
    img(31, 5, (700, 815, 980, 1075),
        "Four substituted compounds: (a) cyclohexane carrying NH2 and COOH on the same carbon; (b) aniline; (c) 3-aminophenyl acetate, a benzene ring with NH2 and an O-CO-CH3 group meta to each other; (d) 2-aminoacetophenone, a benzene ring with NH2 and COCH3 on adjacent carbons")),
  opts(r"(d) \(\lt\) (c) \(\lt\) (b) \(\lt\) (a)",
       r"(a) \(\lt\) (d) \(\lt\) (b) \(\lt\) (c)",
       r"(a) \(\lt\) (b) \(\lt\) (c) \(\lt\) (d)",
       r"(a) \(\lt\) (d) \(\lt\) (c) \(\lt\) (b)"),
  ["B"],
  p(r"Aromatic diazonium salts are more stable than aliphatic diazonium salts. The higher stability of aryl diazonium salts is due to resonance. Electron donating substituents increase electron density on benzene ring. Hereby they increase the stability of diazonium salts. Electron withdrawing substituents decrease electron density on benzene ring. Hereby they decrease the stability of diazonium salts. \(\mathrm{-COCH_3}\) group is electron withdrawing and hence, diazonium salts from (D) is less stable than that from (B). Although \(\mathrm{-O-COCH_3}\) is electron donating substituent, but it is presenting meta position. Hence, it will not have significant effect on stability.",
    r"The increasing order of diazotisation is (A) \(\lt\) (D) \(\lt\) (B) \(\lt\) (C)."))

q(32, GOC,
  p("The total number of optically active compounds formed in the following reaction is &ndash;",
    img(32, 5, (755, 1289, 985, 1340),
        "An enol ether: a carbon-carbon double bond carrying a methyl and an ethyl group on one carbon, whose other carbon is attached to an oxygen bearing an isopropyl group, with HBr as the reagent")),
  opts("zero", "six", "four", "two"),
  ["C"],
  p(r"The total number of optically active compounds formed is four. The product has two chiral C atoms. Thus, it has \(2^n = 2^2 = 4\) stereoisomers.",
    img(32, 17, (630, 1084, 1110, 1262),
        "Mechanism: protonation of the enol ether double bond by H+ gives an oxonium ion (O+ with isopropyl); Br- then attacks the carbocation carbon from either face, giving four stereoisomers of the bromo ether, each drawn with H and Br on the two chiral carbons")))

at(6)

q(33, "The s-Block Elements",
  p(r"In \(\mathrm{KO_2}\), the nature of oxygen species and the oxidation state of oxygen atom are, respectively :"),
  opts(r"Superoxide and \(-1\)", r"Superoxide and \(-1/2\)", r"Peroxide and \(-1/2\)", r"Oxide and \(-2\)"),
  ["B"],
  p(r"In \(\mathrm{KO_2}\), the nature of oxygen species and the oxidation state of oxygen atom are superoxide (superoxide ion is \(\mathrm{O_2^-}\)) and \(-1/2\) respectively.",
    r"Let x be oxidation state of oxygen. The oxidation state of K is +1. Hence",
    r"\(+1 + 2(x) = 0\)", r"\(2x = -1\)", r"\(x = -\dfrac{1}{2}\)"))

q(34, THERMO,
  p(r"\(\Delta_f G^o\) at 500 K for substance 'S' in liquid state and gaseous state are + 100.7 kcal \(\mathrm{mol^{-1}}\) and + 103 kcal \(\mathrm{mol^{-1}}\), respectively. Vapour pressure of liquid 'S' at 500 K is approximately equal to -",
    r"(R = 2 cal \(\mathrm{K^{-1}\,mol^{-1}}\))"),
  opts("100 atm", "1 atm", "10 atm", "0.1 atm"),
  ["D"],
  p(r"\(\Delta G^o_{r\times n} = \Delta_f G^o\) (vapour) \(-\ \Delta_f G^o\)(liquid)",
    r"\(\Delta G^o_{r\times n} = 103 - 100.7 = 2.3\) kcal/mol \(= 2300\) cal/mol",
    r"\(\Delta G^o_{r\times n} = -RT\ln K\)",
    r"\(2300\) cal/mol \(= -2\) cal \(\mathrm{K^{-1}}\) \(\times\) 500 K \(\times \ln K\)",
    r"\(\ln K = -2.3\)",
    r"\(K = e^{-2.3} \approx 0.1\) atm = Vapour pressure of liquid 'S'",
    r"\(\therefore\) Vapour pressure of liquid 'S' at 500 K is approximately equal to 0.1 atm."),
  key="Verified on review (Career Point key: option 3)",
  note="The printed working dropped a minus sign: Delta G = +2300 cal/mol = -RT ln K gives ln K = -2.3, so K = p(S) = 0.1 atm, option 4, not 10 atm (the key, option 3). The solution's last three lines were corrected.")

q(35, BOND,
  p(r"In \(\mathrm{XeO_3F_2}\), the number of bond pair (s), \(\pi\)-bond (s) and lone pair (s) on Xe atom respectively are -"),
  opts("5, 3, 0", "5, 2, 0", "4, 2, 2", "4, 4, 0"),
  ["A"],
  p(r"Structure of \(\mathrm{XeO_3F_2}\)",
    img(35, 18, (290, 585, 430, 700),
        "Structure of XeO3F2: Xe at the centre bonded to F above and F below, and to three oxygen atoms by double bonds, one on the left and two on the right")))

q(36, BOND,
  p(r"Which of the following best describes the diagram of molecular orbital ?",
    img(36, 6, (310, 895, 395, 1010),
        "Four lobes of p orbitals side by side in two rows: the top row has a lobe marked + on the left and a lobe marked minus on the right, the bottom row has a lobe marked minus on the left and a lobe marked + on the right, so the lobes overlap laterally with opposite signs along the diagonals")),
  opts(r"A bonding \(\pi\) orbital", "A non-bonding orbital", r"An antibonding \(\sigma\) orbital", r"An antibonding \(\pi\) orbital"),
  ["D"],
  p(r"An antibonding \(\pi\) orbital best describes the diagram of a molecular orbital. Two orbital laterally overlap to form pi bond. Out of phase combination, of these two p-orbitals, give \(\pi^*\) MO."))

q(37, EQ,
  p("Following four solutions are prepared by mixing different volumes of NaOH and HCl of different concentrations. pH of which one of them will be equal to 1 ?"),
  opts(r"55 mL \(\dfrac{M}{10}\) HCl + 45 mL \(\dfrac{M}{10}\) NaOH",
       r"75 mL \(\dfrac{M}{5}\) HCl + 25 mL \(\dfrac{M}{5}\) NaOH",
       r"100 mL \(\dfrac{M}{10}\) HCl + 100 mL \(\dfrac{M}{10}\) NaOH",
       r"60 mL \(\dfrac{M}{10}\) HCl + 40 mL \(\dfrac{M}{10}\) NaOH"),
  ["B"],
  p(r"75 mL \(\dfrac{M}{5}\) HCl + 25 mL \(\dfrac{M}{5}\) NaOH",
    r"25 mL \(\dfrac{M}{5}\) NaOH will neutralize 25 mL \(\dfrac{M}{5}\) HCl",
    r"\(75 - 25 = 50\) mL \(\dfrac{M}{5}\) HCl will remain.",
    r"Total volume will be \(75 + 25 = 100\) mL",
    r"50 mL \(\dfrac{M}{5}\) HCl is diluted to 100 mL",
    r"\([\mathrm{H^+}] = [\mathrm{HCl}] = \dfrac{M}{5}\times\dfrac{50}{100} = \dfrac{M}{10}\)",
    r"\(\mathrm{pH} = -\log_{10}[\mathrm{H^+}] = -\log_{10}\dfrac{M}{10} = 1\)"))

q(38, THERMO,
  p("Given",
    r"(i) \(\mathrm{2Fe_2O_3(s) \rightarrow 4Fe(s) + 3O_2(g)}\);  \(\Delta_r G^o = +1487.0\ \mathrm{kJ\,mol^{-1}}\)",
    r"(ii) \(\mathrm{2CO(g) + O_2(g) \rightarrow 2CO_2(g)}\);  \(\Delta_r G^o = -514.4\ \mathrm{kJ\,mol^{-1}}\)",
    r"Free energy change, \(\Delta_r G^o\) for the reaction \(\mathrm{2Fe_2O_3(s) + 6CO(g) \rightarrow 4Fe(s) + 6CO_2(g)}\) will be -"),
  opts(r"\(-112.4\ \mathrm{kJ\,mol^{-1}}\)", r"\(-56.2\ \mathrm{kJ\,mol^{-1}}\)",
       r"\(-208.0\ \mathrm{kJ\,mol^{-1}}\)", r"\(-168.2\ \mathrm{kJ\,mol^{-1}}\)"),
  ["B"],
  p(r"(i) \(\mathrm{2Fe_2O_3(s) \rightarrow 4Fe(s) + 3O_2(g)}\);  \(\Delta_r G^o = +1487.0\ \mathrm{kJ\,mol^{-1}}\)",
    r"(ii) \(\mathrm{2CO(g) + O_2(g) \rightarrow 2CO_2(g)}\);  \(\Delta_r G^o = -514.4\ \mathrm{kJ\,mol^{-1}}\)",
    "Multiply reaction (ii) with 3, we get",
    r"(iii) \(\mathrm{6CO(g) + 3O_2(g) \rightarrow 6CO_2(g)}\);  \(\Delta_r G^o = 3\times(-514.4) = -1543.2\ \mathrm{kJ\,mol^{-1}}\)",
    "When we add reaction (i) and reaction (iii), we get reaction (iv)",
    r"(iv) \(\mathrm{2Fe_2O_3(s) + 6CO(g) \rightarrow 4Fe(s) + 6CO_2(g)}\)",
    r"Free energy change, \(\Delta_r G^o\) for the reaction will be \(1487.0 - 1543.2 = -56.2\ \mathrm{kJ\,mol^{-1}}\)"))

q(39, EQ,
  p(r"At a certain temperature in a 5L vessel, 2 moles of carbon monoxide and 3 moles of chlorine were allowed to reach equilibrium according to the reaction, \(\mathrm{CO + Cl_2 \rightleftharpoons COCl_2}\). At equilibrium, if one mole of CO is present then equilibrium constant (\(K_c\)) for the reaction is -"),
  opts("2.5", "4", "2", "3"),
  ["A"],
  p(r"Initially 2 moles of CO are present. At equilibrium, 1 mole of CO is present. Hence, \(2 - 1 = 1\) mole of CO has reacted. 1 mole of CO will react with 1 mole of \(\mathrm{Cl_2}\) to form 1 mole of \(\mathrm{COCl_2}\).",
    r"\(3 - 1 = 2\) moles of \(\mathrm{Cl_2}\) remains at equilibrium. The equilibrium constant",
    r"\(K_c = \dfrac{[\mathrm{COCl_2}]}{[\mathrm{CO}][\mathrm{Cl_2}]} = \dfrac{\dfrac{1\ \mathrm{mol}}{5\ \mathrm{L}}}{\dfrac{1\ \mathrm{mol}}{5\ \mathrm{L}}\times\dfrac{2\ \mathrm{mol}}{5\ \mathrm{L}}} = 2.5\)"))

q(40, COORD,
  p(r"The correct order of spin-only magnetic moments among the following is : (Atomic number : Mn = 25, Co = 27, Ni = 28, Zn = 30)"),
  opts(r"\(\mathrm{[ZnCl_4]^{2-} > [NiCl_4]^{2-} > [CoCl_4]^{2-} > [MnCl_4]^{2-}}\)",
       r"\(\mathrm{[CoCl_4]^{2-} > [MnCl_4]^{2-} > [NiCl_4]^{2-} > [ZnCl_4]^{2-}}\)",
       r"\(\mathrm{[NiCl_4]^{2-} > [CoCl_4]^{2-} > [MnCl_4]^{2-} > [ZnCl_4]^{2-}}\)",
       r"\(\mathrm{[MnCl_4]^{2-} > [CoCl_4]^{2-} > [NiCl_4]^{2-} > [ZnCl_4]^{2-}}\)"),
  ["D"],
  p("The complex having higher number of unpaired electrons will have higher value of spin only magnetic moment.",
    "In all these complexes, the central metal ion is in +2 oxidation state.",
    r"\(\mathrm{Zn^{2+}}\) has \(3d^{10}\) outer electronic configuration with 0 unpaired electron.",
    r"\(\mathrm{Ni^{2+}}\) has \(3d^{8}\) outer electronic configuration with 2 unpaired electrons.",
    r"\(\mathrm{Co^{2+}}\) has \(3d^{7}\) outer electronic configuration with 3 unpaired electrons.",
    r"\(\mathrm{Mn^{2+}}\) has \(3d^{5}\) outer electronic configuration with 5 unpaired electrons",
    r"Hence the correct order of spin-only magnetic moments is \(\mathrm{[MnCl_4]^{2-} > [CoCl_4]^{2-} > [NiCl_4]^{2-} > [ZnCl_4]^{2-}}\)."))

q(41, "Hydrocarbons",
  p(r"When 2-butyne is treated with \(\mathrm{H_2}\)/Lindlar's catalyst, compound X is produced as the major product and when treated with Na/liq. \(\mathrm{NH_3}\) it produces Y as the major product. Which of the following statement is correct ?"),
  opts("Y will have higher dipole moment and higher boiling point that X",
       "Y will have higher dipole moment and lower boiling point that X",
       "X will have lower dipole moment and lower boiling point than Y",
       "X will have higher dipole moment and higher boiling point than Y"),
  ["D"],
  p(r"When 2-butyne is treated with \(\mathrm{H_2}\)/Lindlar's catalyst, compound X (cis-2-butene) is produced as the major product : and when treated with Na/liq \(\mathrm{NH_3}\) it produces Y (trans-2-butene) as the major product. Cis-isomer (X) will have higher dipole moment and higher boiling point than trans(Y)."))

at(7)

q(42, "Chemical Kinetics",
  p(r"For a first order reaction, \(\mathrm{A \rightarrow P}\), \(t_{1/2}\) (half-life) is 10 days. The time required for \(\dfrac{1}{4}^{\mathrm{th}}\) conversion of A(in days) is &ndash;",
    r"(ln2 = 0.693, ln 3 = 1.1)"),
  opts("3.2", "2.5", "4.1", "5"),
  ["C"],
  p(r"The half life \(t_{1/2} = 10\) days. The decay constant",
    r"\(k = \dfrac{0.693}{t_{1/2}} = \dfrac{0.693}{10\ \mathrm{days}} = 0.0693\ \mathrm{days^{-1}}\)",
    "The time required for one fourth conversion",
    r"\(t = \dfrac{2.303}{k}\log_{10}\dfrac{a}{a-x}\)",
    r"\(= \dfrac{2.303}{0.0693\ \mathrm{day^{-1}}}\log_{10}\dfrac{1}{1-(1/4)} = 4.1\) days"))

q(43, HAL,
  p("The major product formed in the following reaction is -",
    img(43, 7, (215, 520, 500, 655),
        "A cyclopentane ring with NO2 on the top carbon, a Cl on the lower left carbon, CH3 on the bottom carbon and a Cl on the right carbon, with NaOCH3 (1 eq.) and heat above the arrow")),
  opts(img(43, 7, (218, 655, 320, 790),
           "A cyclopentene with NO2 on the top carbon, the double bond between the top-right and right carbons, a Cl on the lower left carbon and CH3 on the bottom carbon"),
       img(43, 7, (418, 655, 520, 790),
           "A cyclopentene with NO2 on the top carbon, the double bond between the right and bottom-right carbons, a Cl on the lower left carbon and CH3 on the bottom carbon"),
       img(43, 7, (218, 800, 330, 935),
           "A cyclopentene with NO2 on the top carbon, the double bond between the top and left carbons, a Cl on the right carbon and CH3 on the bottom carbon"),
       img(43, 7, (418, 800, 520, 935),
           "A cyclopentene with NO2 on the top carbon, the double bond between the left and lower left carbons, a Cl on the right carbon and CH3 on the bottom carbon")),
  ["A"],
  p(r"Note : In the given reaction a molecule of HCl is lost and C = C double bond is formed. Thus it is dehydrohalogenation reaction.",
    "Nitro group is electron withdrawing group. Hence increase the acidity of H atom (attached to C atom bearing nitro group) which is removed easily. Further the newly formed double bond is in conjugation with nitro group.",
    img(43, 19, (210, 605, 540, 740),
        "Reaction: the chloro-nitro-methylcyclopentane with NaOCH3 (1 eq.) and heat loses the Cl on the carbon next to the NO2 carbon, giving the cyclopentene with the double bond conjugated with NO2, the other Cl and CH3 remaining")))

q(44, "Structure of Atom",
  p(r"The de-Broglie's wavelength of electron present in first Bohr orbit of 'H' atom is -"),
  opts(r"\(4\times 0.529\) &Aring;", r"\(2\pi\times 0.529\) &Aring;", r"\(\dfrac{0.529}{2\pi}\) &Aring;", r"0.529 &Aring;"),
  ["B"],
  p(r"First Bohr orbit of H atom has radius \(r = 0.529\) &Aring;",
    "Also, the angular momentum is quantized.",
    r"\(mvr = \dfrac{h}{2\pi}\)",
    r"\(2\pi r = \dfrac{h}{mv} = \lambda\)",
    r"\(\lambda = 2\pi\times 0.529\) &Aring;"))

q(45, PB,
  p("Lithium aluminium hydride reacts with silicon tetrachloride to form -"),
  opts(r"LiCl, \(\mathrm{AlH_3}\) and \(\mathrm{SiH_4}\)", r"LiCl, \(\mathrm{AlCl_3}\) and \(\mathrm{SiH_4}\)",
       r"LiH, \(\mathrm{AlCl_3}\) and \(\mathrm{SiCl_2}\)", r"LiH, \(\mathrm{AlH_3}\) and \(\mathrm{SiH_4}\)"),
  ["B"],
  p(r"\(\mathrm{SiCl_4 + LiAlH_4 \rightarrow LiCl + AlCl_3 + SiH_4}\)"))

q(46, "Classification of Elements and Periodicity in Properties",
  p("The correct order of electron affinity is -"),
  opts("O &gt; F &gt; Cl", "F &gt; O &gt; Cl", "F &gt; Cl &gt; O", "Cl &gt; F &gt; O"),
  ["D"],
  p("On moving from left to right across a period, the electron affinity becomes more negative. On moving from top to bottom in a group, the electron affinity becomes less negative.",
    "Chlorine has more negative electron affinity than fluorine. Because adding an electron to fluorine (2p orbital) causes greater repulsion than adding an electron to chlorine (3p orbital) which is larger in size."))

q(47, "Solutions",
  p(r"Two 5 molal solutions are prepared by dissolving a non-electrolyte, non-volatile solute separately in the solvents X and Y. The molecular weights of the solvents are \(M_X\) and \(M_Y\), respectively where \(M_X = \dfrac{3}{4}M_Y\). The relative lowering of vapour pressure of the solution in X is \"m\" times that of the solution in Y. Given that the number of moles of solute is very small in comparison to that of solvent, the value of \"m\" is -"),
  opts(r"\(\dfrac{3}{4}\)", r"\(\dfrac{1}{2}\)", r"\(\dfrac{1}{4}\)", r"\(\dfrac{4}{3}\)"),
  ["A"],
  p(r"The relationship between molar masses of the two solvents is \(M_X = \dfrac{3}{4}M_Y\) ...(i)",
    r"The relative lowering of vapour pressure of the two solutions is \(\left(\dfrac{\Delta P}{P}\right)_X = m\left(\dfrac{\Delta P}{P}\right)_Y\)",
    "But, the relative lowering of vapour pressure of solutions is directly proportional to the mole fraction of solute. Given 5 molal solution, means 5 mole of solute are dissolved in 1 kg (or 1000 g) of solvent.",
    r"The number of moles of solvent \(= \dfrac{1000\ \mathrm{g}}{M}\)",
    r"The mole fraction of solute \(= \dfrac{5}{1000/M} = M\times\dfrac{5}{1000}\)",
    "Hence",
    r"\(M_X\times\dfrac{5}{1000} = m\times M_Y\times\dfrac{5}{1000}\) ...(ii)",
    "Substitute equation (i) in equation (ii)",
    r"\(\dfrac{3}{4}\times M_Y\times\dfrac{5}{1000} = m\times M_Y\times\dfrac{5}{1000}\)",
    r"\(m = \dfrac{3}{4}\)"))

q(48, ALC,
  p("On the treatment of the following compound with a strong acid, the most susceptible site for bond cleavage is -",
    img(48, 7, (785, 668, 960, 750),
        "A bicyclic compound: a six-membered ring containing a ring oxygen (numbered 2) next to a carbon-carbon double bond (carbon 1) and carbon 3, fused to a cyclohexene ring, which carries at C4 an ether oxygen (numbered 5) bonded to an ethyl group (carbon 6)")),
  opts("O2 &ndash; C3", "O5 &ndash; C6", "C4 &ndash; O5", "C1 &ndash; O2"),
  ["B"],
  p("The lone pair of electrons on O2 is involved in resonance with C = C. Hence O2 will not be protonated.",
    "The lone pair of electrons on O5 is not involved in resonance with C = C. O5 will be protonated. Chloride ion will then attack least substituted C atom (C6)",
    img(48, 19, (735, 935, 1110, 1112),
        "Reaction with HCl: the bicyclic ether is cleaved at the O5-C6 bond, giving the bicyclic alcohol (OH at position 5) and chloroethane")))

q(49, "The Solid State",
  p("All of the following share the same crystal structure except -"),
  opts("RbCl", "NaCl", "CsCl", "LiCl"),
  ["D"],
  p("RbCl, NaCl and CsCl share the same crystal structure except LiCl.",
    r"LiCl is deliquescent. It crystalises as a hydrated \(\mathrm{LiCl\cdot 2H_2O}\). Other alkali metal chlorides do not form hydrates."))

q(50, COORD,
  p(r"The total number of possible isomers for square-planar \(\mathrm{[Pt(Cl)(NO_2)(NO_3)(SCN)]^{2-}}\) is-"),
  opts("16", "12", "8", "24"),
  ["B"],
  p(r"The square planar complex of the type \(\mathrm{[Mabcd]^{n\pm}}\), where all four ligands are different, has 3 geometrical isomers. But if one of the ligands is abidentate, then \(2\times 3 = 6\) geometrical isomers are possible. But if two ligands are ambidentate, then \(4\times 3 = 12\) geometrical isomers are possible.",
    r"In the given example, \(\mathrm{NO_2^-}\) and \(\mathrm{SCN^-}\) are ambidentate ligands."))

q(51, GOC,
  p("Two compounds I and II are eluted by column chromato-graphy (adsorption of I &gt; II). Which one of the following is a correct statement ?"),
  opts(r"II moves slower and has higher \(R_f\) value than I",
       r"II moves faster and has higher \(R_f\) value than I",
       r"I moves faster and has higher \(R_f\) value than II",
       r"I moves slower and has higher \(R_f\) value than II"),
  ["B"],
  p("Since, adsorption of I &gt; II, I is firmly attached to column (stationary phase). Hence, it will move slowly and will move little distance. Also II is loosely attached to column (stationary phase). Hence, it will move faster and will move large distance."))

at(8)

q(52, PB,
  p(r"The number of P&ndash;O bonds in \(\mathrm{P_4O_6}\) is -"),
  opts("9", "6", "12", "18"),
  ["C"],
  p(r"The number of P&ndash;O bonds in \(\mathrm{P_4O_6} = 12\)",
    img(52, 20, (288, 440, 430, 572),
        "Cage structure of P4O6: four phosphorus atoms joined in pairs through six bridging oxygen atoms")))

q(53, ALC,
  p("The major product formed in the following reaction is -",
    img(53, 8, (150, 315, 590, 430),
        "Reactant: a cyclopentene ring with OCOCH3 on one carbon, a CH2OH group (HO-CH2) on the double-bond carbon, and on the opposite carbon a cyclohexane ring bearing OH (spiro-like link through the carbon carrying OH); the reagent is PCC (pyridinium chlorochromate) in CHCl3")),
  opts(img(53, 8, (215, 455, 420, 568),
           "A cyclopentenone with a carboxylic acid on the ring carbon carrying the double bond arm (HO and a C=O) and a COOH-type group (C=O with OH) on the carbon next to the ring carbonyl, no cyclohexane ring"),
       img(53, 8, (215, 568, 410, 700),
           "A cyclopentenone bearing an aldehyde group (O=CH) on the double-bond carbon, and attached to a cyclohexane ring carrying OH"),
       img(53, 8, (215, 700, 410, 832),
           "A cyclopentene bearing OCOCH3 and an aldehyde group (O=CH) on the double-bond carbon, attached to a cyclohexane ring carrying OH"),
       img(53, 8, (215, 832, 440, 965),
           "A cyclopentenone bearing a carboxylic acid group (HO-C=O) on the double-bond carbon, attached to a cyclohexane ring carrying OH")),
  ["B"],
  p("PCC oxidizes primary alcohols to aldehydes and secondary alcohols to ketones.",
    r"In the above reaction, \(\mathrm{-OCOCH_3}\) group is hydrolyzed to secondary alcohol which is then oxidized (with PCC) to ketone.",
    img(53, 20, (160, 742, 590, 980),
        "Reaction: the OCOCH3, CH2OH cyclopentene with cyclohexanol, treated with PCC in CHCl3, gives the cyclopentenone with an aldehyde group (O=CH) on the double bond carbon, still attached to the cyclohexane ring bearing OH")))

q(54, "Some Basic Concepts of Chemistry",
  p(r"For per gram of reactant, maximum quantity of \(\mathrm{N_2}\) gas is produced in which of the following thermal decomposition reactions ? (Given : Atomic wt. : Cr = 52 u, Ba = 137 u)"),
  opts(r"\(\mathrm{Ba(N_3)_2(s) \rightarrow Ba(s) + 3N_2(g)}\)",
       r"\(\mathrm{(NH_4)_2Cr_2O_7(s) \rightarrow N_2(g) + 4H_2O(g) + Cr_2O_3(s)}\)",
       r"\(\mathrm{2NH_3(g) \rightarrow N_2(g) + 3H_2(g)}\)",
       r"\(\mathrm{2NH_4NO_3(s) \rightarrow 2N_2(g) + 4H_2O(g) + O_2(g)}\)"),
  ["C"],
  p(r"(a) Molar mass of \(\mathrm{Ba(N_3)_2(s)} = 221\) g/mol. 1 mole of \(\mathrm{Ba(N_3)_2(s)}\) will give 3 moles of \(\mathrm{N_2}\). Hence \(\dfrac{1\ \mathrm{g}}{221\ \mathrm{g/mol}}\) moles of \(\mathrm{Ba(N_3)_2(s)}\) will give \(3\times\dfrac{1}{221} = 0.014\) moles of \(\mathrm{N_2}\)",
    r"(b) Molar mass of \(\mathrm{(NH_4)_2Cr_2O_7} = 252\) g/mol. 1 mole of \(\mathrm{(NH_4)_2Cr_2O_7}\) will give 1 mole of \(\mathrm{N_2}\). Hence \(\dfrac{1\ \mathrm{g}}{252\ \mathrm{g/mol}}\) moles of \(\mathrm{(NH_4)_2Cr_2O_7}\) will give \(1\times\dfrac{1}{252} = 0.0039\) moles of \(\mathrm{N_2}\)",
    r"(c) Molar mass of \(\mathrm{NH_3} = 17\) g/mol. 2 mole of \(\mathrm{NH_3}\) will give 1 mole of \(\mathrm{N_2}\). Hence \(\dfrac{1\ \mathrm{g}}{17\ \mathrm{g/mol}}\) moles of \(\mathrm{NH_3}\) will give \(\dfrac{1}{2\times 17} = 0.0294\) moles of \(\mathrm{N_2}\).",
    r"(d) Molar mass of \(\mathrm{NH_4NO_3} = 80\) g/mol. 1 mole of \(\mathrm{NH_4NO_3}\) will give 1 mole of \(\mathrm{N_2}\). Hence \(\dfrac{1\ \mathrm{g}}{80\ \mathrm{g/mol}}\) moles \(\mathrm{NH_4NO_3}\) will give \(1\times\dfrac{1}{80} = 0.0125\) moles of \(\mathrm{N_2}\)",
    r"Hence thermal decomposition of \(\mathrm{NH_3}\) will produce maximum amount of \(\mathrm{N_2}\)."))

q(55, "Surface Chemistry",
  p(r"If x gram of gas is adsorbed by m gram of adsorbent at pressure P, the plot of \(\log\dfrac{x}{m}\) versus log P is linear. The slope of the plot is : (n and k are constants and n &gt; 1)"),
  opts(r"log k", r"\(\dfrac{1}{n}\)", "2k", "n"),
  ["B"],
  p("According to Freundlich adsorption isotherm.",
    r"\(\dfrac{x}{m} = kP^{\frac{1}{n}}\)",
    r"\(\log_{10}\dfrac{x}{m} = \dfrac{1}{n}\log_{10}P + \log_{10}k\)",
    r"This is the equation of straight line of type \(y = mx + c\).",
    r"Hence slope is \(1/n\) (m) and intercept is \(\log_e k\)."))

q(56, "Environmental Chemistry",
  p("Biochemical oxygen demand (BOD) value can be a measure of water pollution caused by the organic matter. Which of the following statements is correct ?"),
  opts("Polluted water has BOD value higher than 10 ppm.",
       "Aerobic bacteria decreases the BOD value",
       "Anaerobic bacteria increases the BOD value",
       "Clean water has BOD value higher than 10 ppm."),
  ["A"],
  p("Clean water has BOD value less than 5 ppm. Polluted water has BOD value higher than 10 ppm."))

q(57, "General Principles and Processes of Isolation of Elements",
  p(r"In the leaching method, bauxite ore is digested with a concentrated solution of NaOH that produces 'X', when \(\mathrm{CO_2}\) gas is passed through the aqueous solution of 'X', a hydrated compound 'Y' is precipitated. 'X' and 'Y' respectively are -"),
  opts(r"\(\mathrm{Na[Al(OH)_4]}\) and \(\mathrm{Al_2(CO_3)_3\cdot xH_2O}\)",
       r"\(\mathrm{Al(OH)_3}\) and \(\mathrm{Al_2O_3\cdot xH_2O}\)",
       r"\(\mathrm{NaAlO_2}\) and \(\mathrm{Al_2(CO_3)_3\cdot xH_2O}\)",
       r"\(\mathrm{Na[Al(OH)_4]}\) and \(\mathrm{Al_2O_3\cdot xH_2O}\)"),
  ["D"],
  p(r"\(\mathrm{Al_2O_3(s) + 2NaOH(aq) + 3H_2O(l) \xrightarrow[35-36\ bar]{473-523\ K} 2Na[Al(OH)_4](aq)}\)  (Alumina; Sodium aluminate, X)",
    r"\(\mathrm{2Na[Al(OH)_4](aq) + CO_2(g) \rightarrow Al_2O_3\cdot xH_2O(s) + 2NaHCO_3(aq)}\)  (Hydrated alumina, Y)"))

q(58, "Polymers",
  p("Which of the following statements is not true ?"),
  opts("Chain growth polymerization involves homopoly-merisation only",
       "Chain growth polymerization includes both homo-polymerisation and copolymerization",
       "Nylon 6 is an example of step-growth polyerisation",
       "Step growth polymerization requires a bifunctional monomer"),
  ["B"],
  p("The statement (2) is not true. Chain growth polymerization (or addition polymerisation) involves homopolymerisation only examples of such polymers include polythene, orlon and teflon."))

at(9)

q(59, "Biomolecules",
  p(r"The dipeptide, Gln-Gly, on treatment with \(\mathrm{CH_3COCl}\) followed by aqueous work up gives."),
  opts(img(59, 9, (222, 240, 500, 388),
           "Glutamine-glycine dipeptide with the amino group of glutamine acetylated (CH3-CO-NH), the peptide link CONH to glycine ending in COOH, and the side chain (CH2)2-CO-NH2 left as a free amide"),
       img(59, 9, (217, 392, 500, 538),
           "Glutamine-glycine dipeptide with both the alpha amino group acetylated (CH3-CO-NH) and the side-chain amide acetylated, ending in (CH2)2-CO-NH-COCH3, peptide link CONH to glycine COOH"),
       img(59, 9, (185, 560, 600, 715),
           "Dipeptide drawn with the acetylated glycine amino group (CH3-CO-NH-CH2), peptide link CONH to the glutamine residue bearing COOH, whose side chain (CH2)2-CO-NH-COCH3 is acetylated"),
       img(59, 9, (218, 742, 600, 885),
           "Dipeptide drawn with the acetylated glycine amino group (CH3-CO-NH-CH2), peptide link CONH to the glutamine residue bearing COOH, whose side chain (CH2)2-CO-NH2 is a free amide")),
  ["A"],
  p("Amino group of glutamine is acetylated. Amide group of glutamine is not acetylated.",
    "Note : Acetalation of amide requires activation of amides and / or acyl donors, since the nitrogen atom of amides is less basic than that of the corresponding amines due to amide resonance."))

q(60, "Aldehydes, Ketones and Carboxylic Acids",
  p("The increasing order of the acidity of the following carboxylic acids is -",
    img(60, 9, (215, 981, 570, 1115),
        "Four para-substituted benzoic acids: I has NO2 para to CO2H; II has a methyl group (CH3) para to CO2H; III has OH para to CO2H; IV has Cl para to CO2H")),
  opts(r"III \(\lt\) II \(\lt\) IV \(\lt\) I", r"I \(\lt\) III \(\lt\) II \(\lt\) IV",
       r"IV \(\lt\) II \(\lt\) III \(\lt\) I", r"II \(\lt\) IV \(\lt\) III \(\lt\) I"),
  ["A"],
  p(r"The increasing order of the acidity of the carboxylic acids is III \(\lt\) II \(\lt\) IV \(\lt\) I. In aromatic acids, electron withdrawing groups like \(\mathrm{-Cl}\), \(\mathrm{-CN}\), \(\mathrm{-NO_2}\) increases the acidity, whereas electron releasing groups like \(\mathrm{-CH_3}\), \(\mathrm{-OH}\), \(\mathrm{-OCH_3}\), \(\mathrm{-NH_2}\) decreases the acidity."))

paper.save()
