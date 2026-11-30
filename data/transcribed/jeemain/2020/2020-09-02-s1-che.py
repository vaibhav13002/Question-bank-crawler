"""2 Sep 2020 Shift 1, Chemistry (Q1-Q25), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2020-09-02-s1-che")
q, img, at = paper.q, paper.img, paper.at

L = 215

at(3)

q(1, "Structure of Atom",
  p("The figure that is not a direct manifestation of the quantum nature of atom is :"),
  opts(img(1, 3, (200, 405, 495, 528), "graph of intensity of black body radiation against wavelength for two temperatures, T2 greater than T1, each curve peaking and falling", level=L),
       img(1, 3, (630, 395, 900, 530), "absorption spectrum: dark lines on a bright strip, with increasing wavelength shown by an arrow above", level=L),
       img(1, 3, (200, 530, 505, 672), "graph of kinetic energy of photoelectrons against frequency of incident radiation: three parallel straight lines for Rb, K and Na", level=L),
       img(1, 3, (630, 530, 900, 650), "graph of internal energy of Ar against temperature (300 to 600 K): a straight rising line", level=L)),
  ["D"],
  p("1, 2 and 3 are according to quantum theory but (4) is statement of kinetic theory of gases."))

q(2, "States of Matter",
  p("Which one of the following graphs is not correct for ideal gas ?",
    "d = Density, P = Pressure, T = Temperature"),
  opts(img(2, 3, (205, 795, 330, 915), "graph of d against T: a curve falling steeply and flattening, like a hyperbola", level=L),
       img(2, 3, (415, 790, 545, 915), "graph of d against T: a straight rising line", level=L),
       img(2, 3, (630, 785, 760, 915), "graph of d against 1/T: a straight rising line", level=L),
       img(2, 3, (845, 785, 970, 915), "graph of d against P: a straight rising line", level=L)),
  ["D"],
  p("For ideal gas", r"\(PM = dRT\)", r"\[d = \left[\frac{PM}{R}\right]\frac{1}{T}\]",
    "So graph between d Vs T is not straight line."))

q(3, "Equilibrium",
  p("For the following Assertion and Reason, the correct option is",
    r"<strong>Assertion (A) :</strong> When Cu (II) and sulphide ions are mixed, they react together extremely quickly to give a solid.",
    r"<strong>Reason (R) :</strong> The equilibrium constant of \(\mathrm{Cu^{2+}(aq) + S^{2-}(aq) \rightleftharpoons CuS(s)}\) is high because the solubility product is low."),
  opts("(A) is false and (R) is true.", "Both (A) and (R) are false.",
       "Both (A) and (R) are true but (R) is not the explanation for (A).",
       "Both (A) and (R) are true and (R) is the explanation for (A)."),
  ["C"],
  p("Rate of chemical reaction has nothing to do with value of equilibrium constant."))

at(4)

q(4, "Hydrocarbons",
  p("The major product in the following reaction is :",
    img(4, 4, (165, 195, 420, 295), "1-methyl-1-vinylcyclopentane, a cyclopentane ring whose one carbon carries CH3 and CH=CH2, treated with H3O+ and heat", level=L)),
  opts(img(4, 4, (200, 335, 370, 430), "cyclopentene ring with an isopropyl group, CH(CH3)2, on one of the double bond carbons", level=L),
       img(4, 4, (415, 315, 530, 425), "cyclohexene ring with two CH3 groups (H3C and CH3) on the single ring carbon next to the double bond", level=L),
       img(4, 4, (630, 325, 760, 430), "cyclohexene ring with CH3 groups on both carbons of the double bond (1,2-dimethylcyclohexene)", level=L),
       img(4, 4, (845, 290, 980, 420), "cyclopentane ring with one carbon bearing H3C and a CH(OH)CH3 group", level=L)),
  ["C"],
  p(img(4, 4, (170, 485, 950, 600), "1-methyl-1-vinylcyclopentane with H2O (electrophilic addition by Markovnikov rule) gives the secondary carbocation CH+-CH3 on the side chain; rearrangement by ring expansion gives a six-membered ring tertiary carbocation with CH3 groups; loss of H+ gives 1,2-dimethylcyclohexene", level=L)))

q(5, "Practical Chemistry",
  p("While titration dilute HCl solution with aqueous NaOH, which of the following will not be required ?"),
  opts("Clamp and phenolphthalein", "Burette and porcelain tile", "Bunsen burner and measuring cyclinder", "Pipette and distilled water"),
  ["C"],
  p("In this acid base Titrating there is no use of Bunsen burner and measuring cylinder other laboratory equipments will be required for getting the end point of titration."))

q(6, "The p-Block Elements",
  p(r"On heating compound (A) gives a gas (B) which is a constituent of air. This gas when treated with \(\mathrm{H_2}\) in the presence of a catalyst gives another gas (C) which is basic in nature. (A) should not be :"),
  opts(r"\(\mathrm{(NH_4)_2Cr_2O_7}\)", r"\(\mathrm{NH_4NO_2}\)", r"\(\mathrm{Pb(NO_3)_2}\)", r"\(\mathrm{NaN_3}\)"),
  ["C"],
  p(r"(1) \(\mathrm{Pb(NO_3)_2 \xrightarrow{\Delta} PbO + 2NO_2}\)",
    r"(2) \(\mathrm{NH_4NO_2 \xrightarrow{\Delta} N_2 + 2H_2O}\)",
    r"(3) \(\mathrm{(NH_4)_2Cr_2O_7 \xrightarrow{\Delta} N_2 + Cr_2O_3 + H_2O}\)",
    r"(4) \(\mathrm{NaN_3 \xrightarrow{300^\circ C} 3N_2 + 2Na}\)"),
  note="The solution lists the reactions in a different order from the options (its (1) is Pb(NO3)2, its (3) is (NH4)2Cr2O7), but the answer, Pb(NO3)2, is the option (3) of the question.")

q(7, "Haloalkanes and Haloarenes",
  p(r"Which of the following compounds will show retention in configuration on nucleophile substitution by \(\mathrm{OH^-}\) ion ?"),
  opts(img(7, 4, (200, 1170, 370, 1240), "CH3-CH(C2H5)-CH2Br", level=L),
       img(7, 4, (420, 1170, 550, 1240), "CH3-CH(CH3)-Br", level=L),
       img(7, 4, (635, 1140, 745, 1240), "CH3-C(Br)(H)-C6H13 with Br above the carbon and C6H13 below", level=L),
       img(7, 4, (850, 1170, 980, 1240), "CH3-CH(C6H5)-Br", level=L)),
  ["A"],
  p(r"Option (1): \(\mathrm{CH_3CH(C_2H_5)CH_2Br}\) is a primary halide, so \(\mathrm{OH^-}\) attacks the \(\mathrm{CH_2}\) carbon (S<sub>N</sub>2).",
    "The C-Br bond that breaks is not at the chiral carbon, so no bond to the stereocentre is broken and its configuration is retained.",
    "In (2) the carbon is not chiral, in (3) S<sub>N</sub>2 at the chiral carbon gives inversion, and in (4) the benzylic carbocation (S<sub>N</sub>1) gives racemisation."),
  key='Verified on review (Resonance: option (1))',
  note='Option (1), a primary bromide, is substituted by OH⁻ at the CH2 carbon (SN2); the bond to the stereocentre is never broken, so its configuration is retained. (2) is achiral, (3) inverts (SN2) and (4), a benzylic bromide, racemises (SN1). The printed solution (an SN1 scheme with rearrangement to a tertiary alcohol, which would destroy the stereocentre) was wrong and is replaced by this explanation.')

at(5)

q(8, "Alcohols, Phenols and Ethers",
  p("The major aromatic product C in the following reaction sequence will be :",
    img(8, 5, (170, 430, 700, 505), "2-methyl-2H-chromene (a benzene ring fused to a ring with an oxygen and a CH(CH3)-CH=CH unit) treated with excess HBr and heat to give A, then (i) alcoholic KOH, (ii) H+ to give B, then O3 and Zn/H3O+ to give C", level=L)),
  opts(img(8, 5, (200, 505, 340, 600), "benzene ring with OH and CHO on adjacent carbons (salicylaldehyde)", level=L),
       img(8, 5, (415, 515, 580, 600), "benzene ring with OH and CH2-CO2H on adjacent carbons", level=L),
       img(8, 5, (630, 510, 760, 600), "benzene ring with Br and CHO on adjacent carbons", level=L),
       img(8, 5, (850, 515, 1010, 600), "benzene ring with Br and CH2-CO2H on adjacent carbons", level=L)),
  ["A"],
  p(img(8, 5, (170, 625, 720, 945), "the chromene with excess HBr opens the ring to give a dibromide with a phenolic OH; alcoholic KOH on heating eliminates to the diene B, a phenol bearing a CH=CH-CH=CH2 chain; ozonolysis with Zn gives C, 2-hydroxybenzaldehyde, together with OHC-CHO and HCHO", level=L)))

q(9, "Aldehydes, Ketones and Carboxylic Acids",
  p("The increasing order of the following compounds towards HCN addition is :",
    img(9, 5, (170, 975, 780, 1155), "four substituted benzaldehydes: (i) 3-methoxybenzaldehyde (H3CO meta to CHO), (ii) 2-nitrobenzaldehyde (NO2 ortho to CHO), (iii) 2-methoxybenzaldehyde (OCH3 ortho to CHO), (iv) 3-nitrobenzaldehyde (O2N meta to CHO)", level=L)),
  opts("(iii) &lt; (i) &lt; (iv) &lt; (ii)", "(i) &lt; (iii) &lt; (iv) &lt; (ii)",
       "(iii) &lt; (iv) &lt; (ii) &lt; (i)", "(iii) &lt; (iv) &lt; (i) &lt; (ii)"),
  ["A"],
  p(r"\(-I, -M\) effect of \(\mathrm{NO_2}\) increase reactivity towards nucleophilic addition reaction with HCN."))

q(10, "Classification of Elements and Periodicity in Properties",
  p("In general, the property (magnitudes only) that shows an opposite trend in comparison to other properties across a period is :"),
  opts("Electronegativity", "Electron gain enthalpy", "Ionization enthalpy", "Atomic radius"),
  ["D"],
  p("On moving Left to Right along a period.",
    r"Atomic Radius \(\Rightarrow\) decreases.",
    r"Electronegativity \(\Rightarrow\) Increases.",
    r"Electron gain enthalpy \(\Rightarrow\) Increases.",
    r"Ionisation Enthalpy \(\Rightarrow\) Increases."))

at(6)

q(11, "Coordination Compounds",
  p(r"For octahedral Mn(II) and tetrahedral Ni(II) complexes, consider the following statements :",
    "(I) both the complexes can be high spin.",
    "(II) Ni(II) complex can very rarely be of low spin.",
    "(III) with strong field ligands, Mn(II) complexes can be low spin.",
    "(IV) aqueous solution of Mn(II) ions is yellow in color.",
    "The correct statements are :"),
  opts("(I) and (II) only", "(I), (II) and (III) only", "(I), (III) and (IV) only", "(II), (III) and (IV) only"),
  ["B"],
  p(r"With weak field ligands Mn(II) will be of high spin and with strong field ligands it will be of low spin. Ni(II) tetrahedral complexes will be generally of high spin due to \(sp^3\) hybridisation. Mn(II) is of light pink color in aqueous solution."))

q(12, "Organic Chemistry: Some Basic Principles and Techniques",
  p("In Carius method of estimation of halogen, 0.172 g of an organic compound showed presence of 0.08 g of bromine. Which of these is the correct structure of the compound ?"),
  opts(r"\(\mathrm{H_3C{-}Br}\)", r"\(\mathrm{H_3C{-}CH_2{-}Br}\)",
       img(12, 6, (630, 670, 710, 810), "4-bromoaniline: a benzene ring with NH2 at the top and Br at the bottom (para)", level=L),
       img(12, 6, (850, 670, 970, 810), "2,4-dibromoaniline: a benzene ring with NH2 at the top, Br on the upper left and Br at the bottom", level=L)),
  ["C"],
  p(r"Mole of Bromine \(= \dfrac{0.08}{80} = 10^{-3}\) mole",
    r"Molar mass of compound: \(\dfrac{0.172}{M} = 10^{-3}\)",
    r"\(M = \dfrac{0.172}{10^{-3}} = 172\) gm",
    r"Molar mass of " + img(12, 6, (300, 1025, 368, 1160), "4-bromoaniline structure", level=L) + r" \(= 80 + 72 + 6 + 14 = 172\) gm"))

q(13, "Solutions",
  p("An open beaker of water in equilibrium with water vapour is in a sealed container. When a few grams of glucose are added to the beaker of water, the rate at which water molecules :"),
  opts("leaves the vapour decreases", "leaves the solution decreases", "leaves the vapour increases", "leaves the solution increases"),
  ["C"],
  p("The vapour pressure of solution will be less than vapour pressure of pure solvent, so some vapour molecules will get condensed to maintain new equilibrium."))

at(7)

q(14, "Environmental Chemistry",
  p("The statement that is not true about ozone is :"),
  opts(r"in the stratosphere, CFCs release chlorine free radicals (Cl) which reacts with \(\mathrm{O_3}\) to give chlorine dioxide radicals.",
       "in the stratosphere, it forms a protective shield against UV radiation.",
       r"it is a toxic gas and its reaction with NO gives \(\mathrm{NO_2}\)",
       "in the atmosphere, it is depleted by CFCs."),
  ["A"],
  p(r"In presence of sunlight CFC's molecule divides &amp; release chlorine free radical, which react with ozone give chlorine monoxide radical (\(\mathrm{ClO^\bullet}\)) and oxygen.",
    r"\(\mathrm{CF_2Cl_2(g) \xrightarrow{UV} \overset{\bullet}{Cl}(g) + \overset{\bullet}{C}F_2Cl(g)}\)",
    r"\(\mathrm{Cl^\bullet(g) + O_3(g) \longrightarrow ClO^\bullet(g) + O_2(g)}\)",
    r"\(\mathrm{ClO^\bullet(g) + O(g) \longrightarrow Cl^\bullet(g) + O_2(g)}\)"))

q(15, "The s-Block Elements",
  p("The metal mainly used in devising photoelectric cells is :"),
  opts("Li", "Rb", "Cs", "Na"),
  ["C"],
  p("Cesium has lowest ionisation enthalpy and hence it can show photoelectric effect to the maximum extent hence it is used in photo electric cell."))

q(16, "Surface Chemistry",
  p("Which of the following is used for the preparation of colloids ?"),
  opts("Ostwald process", "Van Arkel Method", "Mond Process", "Bredig's Arc Method"),
  ["D"],
  p("Bredig's Arc Method is used for preparation of colloidal sol's of less reactive metal like Au, Ag, Pt."))

q(17, "Coordination Compounds",
  p(r"Consider that \(\mathrm{d^6}\) metal ion (\(\mathrm{M^{2+}}\)) forms a complex with aqua ligands, and the spin only magnetic moment of the complex is 4.90 BM. The geometry and the crystal field stabilization energy of the complex is :"),
  opts(r"tetrahedral and \(-1.6\Delta_t + 1P\)", r"octahedral and \(-2.4\Delta_0 + 2P\)",
       r"tetrahedral and \(-0.6\Delta_t\)", r"octahedral and \(-1.6\Delta_0\)"),
  ["C"],
  p(r"Since spin only magnetic moment is 4.90 BM so number of unpaired electrons must be 4. so If the complex is octahedral, then it has to be high spin complex with configuration \(t_{2g}^{2,1,1}e_g^{1,1}\), in that case",
    r"\(\mathrm{CFSE} = 4 \times (-0.4\Delta_0) + 2 \times 0.6\,\Delta_0 = -0.4\,\Delta_0\)",
    r"If the complex is tetrahedral then its electronic configuration will be \(e_g^{2,1}t_{2g}^{1,1,1}\) and CFSE will be \(= 3 \times (-0.6\,\Delta_t) + 3 \times (0.4\,\Delta_t) = -0.6\Delta_t\)"))

q(18, "Chemical Bonding and Molecular Structure",
  p(r"If \(\mathrm{AB_4}\) molecule is a polar molecule, a possible geometry of \(\mathrm{AB_4}\) is :"),
  opts("Square pyramidal", "Rectangular planar", "Square planar", "Tetrahedral"),
  ["A"],
  p(r"For \(\mathrm{AB_4}\) compound possible geometry are",
    "<table><tr><th>S. No.</th><th>Bond pair</th><th>Lone pair</th><th>Total</th><th>Hybridisation</th><th>Geometry</th><th>Polarity</th></tr>"
    r"<tr><td>1</td><td>4</td><td>0</td><td>4</td><td>\(sp^3\)</td><td>Tetrahedral</td><td>non polar</td></tr>"
    r"<tr><td>2</td><td>4</td><td>1</td><td>5</td><td>\(sp^3d\)</td><td>Sea-saw</td><td>Polar</td></tr>"
    r"<tr><td>3</td><td>4</td><td>2</td><td>6</td><td>\(sp^3d^2\)</td><td>Square Planar</td><td>non polar</td></tr></table>",
    "Square pyramidal can be polar due to lone pair moment as the bond pair moments will get cancelled out."))

at(8)

q(19, "Organic Chemistry: Some Basic Principles and Techniques",
  p("The IUPAC name for the following compound is :",
    img(19, 8, (170, 375, 440, 490), "a chain with CHO on one carbon, a CH3 branch, a C=C double bond, then a carbon bearing CH3 and COOH: OHC-CH(CH3)-CH=CH-CH(CH3)-COOH", level=L)),
  opts("2, 5-dimethyl-6-carboxy-hex-3-enal", "2, 5-dimethyl-5-carboxy-hex-3-enal",
       "6-formyl-2-methyl-hex-3-enoic", "2, 5-dimethyl-6-oxo-hex-3-enoic acid"),
  ["D"],
  p(img(19, 8, (168, 575, 350, 715), "the chain numbered from COOH as C1: C2 carries CH3, double bond between C3 and C4, C5 carries CH3, C6 is CHO", level=L),
    "2, 5-dimethyl-6-oxo-hex-3-enoic acid"))

q(20, "Biomolecules",
  p("Consider the following reactions :",
    r"(i) \(\text{Glucose} + \text{ROH} \xrightarrow{\text{dry HCl}} \text{Acetal} \xrightarrow[(\mathrm{CH_3CO})_2\mathrm{O}]{x\ \text{eq. of}} \text{acetyl derivative}\)",
    r"(ii) \(\text{Glucose} \xrightarrow{\mathrm{Ni/H_2}} \text{A} \xrightarrow[(\mathrm{CH_3CO})_2\mathrm{O}]{y\ \text{eq. of}} \text{acetyl derivative}\)",
    r"(iii) \(\text{Glucose} \xrightarrow[(\mathrm{CH_3CO})_2\mathrm{O}]{z\ \text{eq. of}} \text{acetyl derivative}\)",
    "'x', 'y' and 'z' in these reactions are respectively."),
  opts("5, 6 &amp; 6", "4, 5 &amp; 5", "4, 6 &amp; 5", "5, 4 &amp; 5"),
  ["C"],
  p(img(20, 9, (170, 117, 900, 545), "open-chain glucose OHC-(CHOH)4-CH2OH: with HNO3 (oxidation) it gives the dicarboxylic acid HOOC-(CHOH)4-COOH, which with (Ac2O) gives HOOC-(CH-OAc)4-COOH needing 4 moles of (Ac2O); with (Ac2O) directly it gives OHC-(CHOAc)4-CH2OAc needing 5 moles; with H2/Ni it gives HOCH2-(CHOH)4-CH2OH, which with (Ac2O) gives AcOCH2-(CH-OAc)4-CH2OAc needing 6 moles", level=L)),
  note="The solution works out the three acetylation counts from the open-chain structure (4, 5 and 6 moles of acetic anhydride) in an oxidation, direct and hydrogenation scheme; the printed answer is option (3), 4, 6 and 5.")

at(9)

q(21, "Surface Chemistry",
  p(r"The mass of gas adsorbed, x, per unit mass of adsorbate, m, was measured at various pressures, p. A graph between \(\log \dfrac{x}{m}\) and \(\log p\) gives a straight line with slope equal to 2 and the intercept equal to 0.4771. The value of \(\dfrac{x}{m}\) at a pressure of 4 atm is :",
    "(Given log 3 = 0.4771)"),
  [],
  {"value": 48, "tolerance": 0},
  p(img(21, 10, (740, 150, 1030, 350), "graph of log(x/m) against log p: a straight line of slope 2 with intercept log k = 0.477 on the log(x/m) axis", level=L),
    r"\(\left(\dfrac{x}{m}\right) = k(P)^{1/n}\)",
    r"\(\log\left(\dfrac{x}{m}\right) = \log k + \dfrac{1}{n}\log P\)",
    r"Slope \(= \dfrac{1}{n} = 2\), so \(n = \dfrac{1}{2}\).",
    r"Intercept \(\Rightarrow \log k = 0.477\), so \(k = \text{Antilog}(0.477) = 3\)",
    r"So \(\left(\dfrac{x}{m}\right) = k(P)^{1/n} = 3[4]^2 = 48\)"),
  key="Verified on review (Resonance: 48; NTA's answer as quoted by Resonance: 6)",
  note="With log(x/m) = log k + (1/n) log p, slope 2 gives 1/n = 2 and intercept 0.4771 gives k = 3, so x/m = 3 × 4² = 48 at 4 atm, as in Resonance's working; NTA's quoted 6 (3 × 4^(1/2)) uses the slope upside down.")

at(10)

q(22, "Redox Reactions",
  p(r"The oxidation states of iron atoms in compounds (A), (B) and (C), respectively, are x, y and z. The sum of x, y and z is ...............",
    r"\(\underset{(A)}{\mathrm{Na_4[Fe(CN)_5(NOS)]}}\)   \(\underset{(B)}{\mathrm{Na_4[FeO_4]}}\)   \(\underset{(C)}{\mathrm{[Fe_2(CO)_9]}}\)"),
  [],
  {"value": 6, "tolerance": 0},
  p("The oxidation states of iron in these compounds will be", "A = +2", "B = +4", "C = 0", "The sum of oxidation states will be = 6."))

q(23, "Thermodynamics",
  p(r"The internal energy change (in J) when 90 g of water undergoes complete evaporation at \(100^\circ\mathrm{C}\) is...............",
    r"(Given : \(\Delta H_{vap}\) for water at 373 K = 41 kJ/mol, \(R = 8.314\ \mathrm{JK^{-1}\,mol^{-1}}\))"),
  [],
  {"value": 189494, "tolerance": 0},
  p(r"\(\Delta H = \Delta U + \Delta n_g RT\)",
    r"\(41000 \times 5 = \Delta U + 5 \times 8.314 \times 373\)",
    r"\(205000 = \Delta U + 15505.61\)",
    r"\(\Delta U = 189494.39\ \mathrm{J} = 189494\ \mathrm{J}\)"))

q(24, "Electrochemistry",
  p(r"The Gibbs energy change (in J) for the given reaction at \(\mathrm{[Cu^{2+}] = [Sn^{2+}] = 1\ M}\) and 298 K is :",
    r"\(\mathrm{Cu(s) + Sn^{2+}(aq.) \rightarrow Cu^{2+}(aq.) + Sn(s)}\);",
    r"(\(E^0_{\mathrm{Sn^{2+}|Sn}} = -0.16\) V, \(E^0_{\mathrm{Cu^{2+}|Cu}} = 0.34\) V, Take \(F = 96500\ \mathrm{C\,mol^{-1}}\))"),
  [],
  {"value": 96500, "tolerance": 0},
  p(r"\(E^0_{cell} = E^0_{\mathrm{Sn^{2+}/Sn}} - E^0_{\mathrm{Cu^{2+}/Cu}}\)",
    r"\(= -0.16 - 0.34\)",
    r"\(= -0.50\ \mathrm{V}\)",
    r"\(\Delta G^0 = -nFE^0_{cell}\)",
    r"\(= -2 \times 96500 \times (-0.5)\)",
    r"\(= 96500\ \mathrm{J}\)",
    r"\(= 96.5\ \mathrm{kJ} = 96500\ \mathrm{J}\)"))

at(11)

q(25, "Organic Chemistry: Some Basic Principles and Techniques",
  p("The number of chiral carbons present in the molecule given below is...............",
    img(25, 11, (170, 168, 555, 365), "a quinoline ring with a CH(OH)CH3 group (H, C, H3C, HO) on the benzo ring and, on the other ring, a CH(O-C6H4-CH3) group attached to a bicyclic amine (a quinuclidine-type cage with an N and an ethyl group)", level=L)),
  [],
  {"value": 5, "tolerance": 0},
  p(img(25, 11, (170, 392, 455, 545), "the same molecule with five chiral carbons marked by asterisks: the CH(OH)CH3 carbon, the carbon bearing the aryl ether oxygen, and three carbons of the bicyclic amine", level=L)))

paper.save()
