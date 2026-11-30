"""2013 (offline) Chemistry (Q61-Q90), from Career Point's whole-paper questions-and-solutions PDF (Code S)."""
from transcribe.kit import Paper, opts, p

paper = Paper("2013-offline-che")
q, img, at = paper.q, paper.img, paper.at

CLASS = "Classification of Elements and Periodicity in Properties"
BOND = "Chemical Bonding and Molecular Structure"
GOC = "Organic Chemistry: Some Basic Principles and Techniques"
HAL = "Haloalkanes and Haloarenes"
DF = "The d- and f-Block Elements"
SOLID = "The Solid State"

at(32)

q(61, CLASS,
  p(r"Which of the following represents the correct order of increasing first ionization enthalpy for Ca, Ba, S, Se and Ar ?"),
  opts(r"\(\mathrm{Ba \lt Ca \lt Se \lt S \lt Ar}\)", r"\(\mathrm{Ca \lt Ba \lt S \lt Se \lt Ar}\)",
       r"\(\mathrm{Ca \lt S \lt Ba \lt Se \lt Ar}\)", r"\(\mathrm{S \lt Se \lt Ca \lt Ba \lt Ar}\)"),
  ["A"],
  p(r"\(\mathrm{Ba \lt Ca \lt Se \lt S \lt Ar}\).",
    "s-block metals have low value of IE. In a period, from left to right IE increases. Noble gases have highest IE."))

q(62, "Some Basic Concepts of Chemistry",
  p(r"A gaseous hydrocarbon gives upon combustion 0.72 g. of water and 3.08 g. of \(\mathrm{CO_2}\). The empirical formula of the hydrocarbon is -"),
  opts(r"\(\mathrm{C_6H_5}\)", r"\(\mathrm{C_7H_8}\)", r"\(\mathrm{C_2H_4}\)", r"\(\mathrm{C_3H_4}\)"),
  ["B"],
  p(r"\(\mathrm{C_xH_y + (x + y/4)O_2 \longrightarrow xCO_2 + \frac{y}{2}H_2O}\)",
    r"\(\mathrm{H_2O} = \frac{0.72}{18} = 0.04\) mol \(= 0.08\) mol &#8220;H&#8221;.",
    r"\(\mathrm{CO_2} = \frac{3.08}{44} = 0.07\) mol \(= 0.07\) mol &#8220;C&#8221;.",
    r"\(x : \frac{y}{2} = 7 : 4\)",
    r"\(x : y = 7 : 8 \Rightarrow \mathrm{C_7H_8}\)"))

q(63, "Chemical Kinetics",
  p(r"The rate of a reaction doubles when its temperature changes from 300 K to 310 K. Activation energy of such a reaction will be : (R = 8.314 \(\mathrm{JK^{-1}\,mol^{-1}}\) and log 2 = 0.301)"),
  opts(r"58.5 \(\mathrm{kJ\,mol^{-1}}\)", r"60.5 \(\mathrm{kJ\,mol^{-1}}\)", r"53.6 \(\mathrm{kJ\,mol^{-1}}\)", r"48.5 \(\mathrm{kJ\,mol^{-1}}\)"),
  ["C"],
  p(r"\(\log_{10}\left(\frac{k_2}{k_1} = 2\right) = \frac{E_a}{2.303 \times 8.314 \times 10^{-3}} \times \left\{\frac{10}{300 \times 310}\right\}\)",
    r"\(0.3 = \frac{10E_a}{2.303 \times 8.314 \times 93}\)",
    r"\(E_a = 53.6\) kJ"))

q(64, "Environmental Chemistry",
  p("The gas leaked from a storage tank of the Union Carbide plant in Bhopal gas tragedy was -"),
  opts("Ammonia", "Phosgene", "Methylisocyanate", "Methylamine"),
  ["C"],
  p("Methyl isocyanate (MIC)"))

at(33)

q(65, "Amines",
  p(r"An organic compound A upon reacting with \(\mathrm{NH_3}\) gives B. On heating, B gives C. C in presence of KOH reacts with \(\mathrm{Br_2}\) to give \(\mathrm{CH_3CH_2CH_2}\). A is -"),
  opts(r"\(\mathrm{CH_3-CH(CH_3)-COOH}\)", r"\(\mathrm{CH_3CH_2COOH}\)", r"\(\mathrm{CH_3COOH}\)", r"\(\mathrm{CH_3CH_2CH_2COOH}\)"),
  ["B"],
  p(r"\(\mathrm{CH_3CH_2COOH \xrightarrow{NH_3} CH_3CH_2COO^{\ominus}\overset{\oplus}{N}H_4 \xrightarrow{\Delta} CH_3CH_2CONH_2 \xrightarrow{Br_2 + KOH} CH_3CH_2NH_2}\)",
    "(A) is propanoic acid, (B) is ammonium propanoate and (C) is propanamide."),
  note="The question prints the product as CH3CH2CH2 (amine group missing); the solution shows the product CH3CH2NH2.")

q(66, HAL,
  p(r"Compound (A), \(\mathrm{C_8H_9Br}\), gives a white precipitate when warmed with alcoholic \(\mathrm{AgNO_3}\). Oxidation of (A) gives an acid (B), \(\mathrm{C_8H_6O_4}\). (B) easily forms anhydride on heating. Identify the compound (A)."),
  opts(img(66, 33, (212, 520, 312, 668), "Benzene ring with CH2Br at the top and CH3 at the bottom (para, 1,4-disubstituted)"),
       img(66, 33, (432, 545, 585, 632), "Benzene ring with CH2Br and CH3 on adjacent carbons (ortho, 1,2-disubstituted)"),
       img(66, 33, (645, 540, 800, 660), "Benzene ring with CH2Br at the upper right and CH3 at the bottom (meta, 1,3-disubstituted)"),
       img(66, 33, (862, 545, 1000, 632), "Benzene ring with C2H5 and Br on adjacent carbons (ortho, 1,2-disubstituted)")),
  ["B"],
  p(img(66, 33, (180, 735, 870, 915),
        "Reaction scheme: ortho-methylbenzyl bromide (CH2Br and CH3 on adjacent ring carbons) with alcoholic AgNO3 gives AgBr precipitate; with [O] it gives phthalic acid (two adjacent COOH groups), which on heating with loss of H2O gives phthalic anhydride")))

q(67, "Amines",
  p(r"A compound with molecular mass 180 is acylated with \(\mathrm{CH_3COCl}\) to get a compound with molecular mass 390. The number of amino groups present per molecule of the former compound is -"),
  opts("4", "6", "2", "5"),
  ["D"],
  p(r"\(\mathrm{R-\ddot{N}H_2 + CH_3-CO-Cl \longrightarrow R-NH-CO-CH_3}\)",
    r"Due to reaction of one \(\mathrm{-NH_2}\) gp with \(\mathrm{CH_3COCl}\) difference in mass is 42. (increase)",
    r"Mass of the compound having x-\(\mathrm{NH_2}\) gp is given = 180",
    "After reaction mass of the product = 390",
    "Total increase in mass = 390 &#8722; 180 = 210",
    r"Total no. of \(\mathrm{-NH_2}\) gp present = \(\frac{210}{42} = 5\)"))

at(34)

q(68, BOND,
  p("Which one of the following molecules is expected to exhibit diamagnetic behaviour ?"),
  opts(r"\(\mathrm{O_2}\)", r"\(\mathrm{S_2}\)", r"\(\mathrm{C_2}\)", r"\(\mathrm{N_2}\)"),
  ["C", "D"],
  p(r"\(\mathrm{C_2}\) : \(\sigma 1s^2 \sigma^* 1s^2 \sigma 2s^2 \sigma^* 2s^2 \pi 2p_x^2 = \pi 2p_y^2\)",
    r"\(\mathrm{N_2}\) : \(\sigma 1s^2 \sigma^* 1s^2 \sigma 2s^2 \sigma^* 2s^2 \pi 2p_x^2 = \pi 2p_y^2 \sigma 2p_z^2\)",
    "Both have zero unpaired electrons. Thus, they are diamagnetic."))

q(69, BOND,
  p("In which of the following pairs of molecules/ions, both the species are not likely to exist ?"),
  opts(r"\(\mathrm{H_2^{2+}}\), \(\mathrm{He_2}\)", r"\(\mathrm{H_2^{-}}\), \(\mathrm{He_2^{2+}}\)",
       r"\(\mathrm{H_2^{+}}\), \(\mathrm{He_2^{2-}}\)", r"\(\mathrm{H_2^{-}}\), \(\mathrm{He_2^{2-}}\)"),
  ["A"],
  p(r"\(\mathrm{H_2^{2+}}\), \(\mathrm{He_2}\)", "Both have zero bond order. Thus, they do not exist."))

q(70, "Coordination Compounds",
  p("Which of the following complex species is not expected to exhibit optical isomerism ?"),
  opts(r"\(\mathrm{[Co(NH_3)_3Cl_3]}\)", r"\(\mathrm{[Co(en)(NH_3)_2Cl_2]^+}\)", r"\(\mathrm{[Co(en)_3]^{3+}}\)", r"\(\mathrm{[Co(en)_2Cl_2]^+}\)"),
  ["A"],
  p(r"\(\mathrm{[Co(NH_3)_3Cl_3]}\)", r"\(\mathrm{Ma_3b_3}\) do not show optical isomerism because its both geometries have plane of symmetry."))

q(71, "Surface Chemistry",
  p(r"The coagulating power of electrolytes having ions \(\mathrm{Na^+}\), \(\mathrm{Al^{3+}}\) and \(\mathrm{Ba^{2+}}\) for arsenic sulphide sol increases in the order -"),
  opts(r"\(\mathrm{Ba^{2+} \lt Na^+ \lt Al^{3+}}\)", r"\(\mathrm{Al^{3+} \lt Na^+ \lt Ba^{2+}}\)",
       r"\(\mathrm{Al^{3+} \lt Ba^{2+} \lt Na^+}\)", r"\(\mathrm{Na^+ \lt Ba^{2+} \lt Al^{3+}}\)"),
  ["D"],
  p(r"\(\mathrm{As_2S_3} \Rightarrow\) negative sol",
    "Coagulation power &#8733; Magnitude of opposite charge",
    r"\(\Rightarrow \mathrm{Na^+ \lt Ba^{2+} \lt Al^{3+}}\)"))

q(72, "Redox Reactions",
  p("Consider the following reaction :",
    r"\(x\mathrm{MnO_4^-} + y\mathrm{C_2O_4^{2-}} + z\mathrm{H^+} \rightarrow x\mathrm{Mn^{2+}} + 2y\mathrm{CO_2} + \frac{z}{2}\mathrm{H_2O}\)",
    "The values of x, y and z in the reaction are, respectively -"),
  opts("2, 5 and 16", "5, 2 and 8", "5, 2 and 16", "2, 5 and 8"),
  ["A"],
  p(r"\(\mathrm{MnO_4^- \longrightarrow Mn^{2+}}\) ; \(e^-\) gain = 5 .....(1)",
    r"\(\mathrm{C_2O_4^{2-} \longrightarrow CO_2}\) ; \(e^-\) loss = 2 .....(2)",
    r"(1) &#215; 2 (To balance \(e^-\)), (2) &#215; 5",
    r"\(2\mathrm{MnO_4^-} + 5\mathrm{C_2O_4^{2-}} + z\mathrm{H^+} \longrightarrow 2\mathrm{Mn^{2+}} + 10\mathrm{CO_2} + \frac{z}{2}\mathrm{H_2O}\)",
    "On balancing charge, z = 16",
    "x = 2, y = 5, z = 16"))

at(35)

q(73, SOLID,
  p("Which of the following exists as covalent crystals in the solid state ?"),
  opts("Sulphur", "Phosphorus", "Iodine", "Silicon"),
  ["D"],
  p("Si has a regular covalent network structure.",
    r"\(\Rightarrow\) \(\mathrm{S_8}\), \(\mathrm{P_4}\) and \(\mathrm{I_2}\) all are molecular solids."))

q(74, HAL,
  p(r"A solution of (&#8722;) &#8722; 1 &#8722; chloro &#8722; 1 &#8722; phenylethane in toluene racemises slowly in the presence of a small amount of \(\mathrm{SbCl_5}\), due to the formation of -"),
  opts("carbocation", "free radical", "carbanion", "carbene"),
  ["A"],
  p(r"\(\mathrm{SbCl_5}\) is a Lewis acid which forms carbocation on reaction with alkyl halide.",
    r"\(\mathrm{C_6H_5-CH(Cl)-CH_3 \xrightarrow[\Delta]{SbCl_5} C_6H_5-\overset{\oplus}{C}H-CH_3}\)"))

q(75, "Alcohols, Phenols and Ethers",
  p("An unknown alcohol is treated with the \"Lucas reagent\" to determine whether the alcohol is primary, secondary or tertiary. Which alcohol reacts fastest and by what mechanism -"),
  opts(r"secondary alcohol by \(\mathrm{S_N2}\)", r"tertiary alcohol by \(\mathrm{S_N2}\)",
       r"secondary alcohol by \(\mathrm{S_N1}\)", r"tertiary alcohol by \(\mathrm{S_N1}\)"),
  ["D"],
  p(r"Lucas reagent is conc. HCl + anhy. \(\mathrm{ZnCl_2}\). 3&#176; alcohols are most reactive because",
    "Reactivity &#8733; Stability of carbocation formed",
    r"\(\mathrm{3^\circ R-OH \xrightarrow[anhy.\,ZnCl_2]{HCl} 3^\circ R^{\oplus} \xrightarrow{Cl^{\ominus}} R-Cl}\) (white turbidity)"))

at(36)

q(76, "Equilibrium",
  p("How many litres of water must be added to 1 litre of an aqueous solution of HCl with a pH of 1 to create an aqueous solution with pH of 2 ?"),
  opts("2.0 L", "9.0 L", "0.1 L", "0.9 L"),
  ["B"],
  p(r"HCl ; pH = 1 ; \([\mathrm{H^+}] = 10^{-1}\)",
    r"Final pH = 2 ; \([\mathrm{H^+}] = 10^{-2}\)",
    r"\(M_1 \times V_1 = M_2 \times V_2\)",
    r"\(10^{-1} \times (1\ \text{lit.}) = 10^{-2} \times V_2\)",
    r"\(V_2 = 10\) lit.",
    r"\(V_{water} = V_2 - V_1 = 9\) lit."))

q(77, "Solutions",
  p("The molarity of a solution obtained by mixing 750 mL of 0.5(M) HCl with 250 ml of 2(M) HCl will be -"),
  opts("1.75 M", "0.975 M", "0.875 M", "1.00 M"),
  ["C"],
  p(r"\(M_{res.} = \frac{M_1V_1 + M_2V_2}{V_1 + V_2}\)",
    r"\(= \frac{(0.5 \times 750) + (2 \times 250)}{250 + 750}\)",
    r"\(= \frac{375 + 500}{1000} = 0.875\) M"))

q(78, "Thermodynamics",
  p(r"A piston filled with 0.04 mol of an ideal gas expands reversibly from 50.0 mL to 375 mL at a constant temperature of \(37.0^\circ\)C. As it does so, it absorbs 208 J of heat. The values of q and w for the process will be - (R = 8.314 J/mol K) (\(\ell\)n 7.5 = 2.01)"),
  opts(r"\(q = -208\) J, \(w = +208\) J", r"\(q = +208\) J, \(w = +208\) J",
       r"\(q = +208\) J, \(w = -208\) J", r"\(q = -208\) J, \(w = -208\) J"),
  ["C"],
  p(r"By I<sup>st</sup> law of thermodynamics, \(q = \Delta E - W\)",
    r"At constt T, \(\Delta E = 0\)",
    r"\(q = -W\)",
    "Heat absorbed = 208 J",
    r"\(\therefore\) \(q = +208\) J",
    r"\(W = -208\) J"))

at(37)

q(79, SOLID,
  p(r"Experimentally it was found that a metal oxide has formula \(\mathrm{M_{0.98}O}\). Metal M, is present as \(\mathrm{M^{2+}}\) and \(\mathrm{M^{3+}}\) in its oxide. Fraction of the metal which exists as \(\mathrm{M^{3+}}\) would be -"),
  opts("6.05%", "5.08%", "7.01%", "4.08%"),
  ["D"],
  p(r"\(\mathrm{M_{0.98}O \rightarrow M_x^{(+2)}M_y^{(+3)}O}\)",
    "Atoms : x + y = 0.98 ......(1)",
    "Charge : 2x + 3y &#8722; 2 = 0, so 2x + 3y = 2 ......(2)",
    "On solving, x = 0.94, y = 0.04",
    r"\(\%\ \mathrm{M^{+3}} = \frac{y}{x + y} \times 100 = \frac{0.04}{0.98} \times 100 = 4.08\%\)"))

q(80, "States of Matter",
  p(r"For gaseous state, if most probable speed is denoted by \(C^*\), average speed by \(\overline{C}\) and mean square speed by C, then for a large number of molecules the ratios of these speeds are -"),
  opts(r"\(C^* : \overline{C} : C = 1 : 1.128 : 1.225\)", r"\(C^* : \overline{C} : C = 1 : 1.225 : 1.128\)",
       r"\(C^* : \overline{C} : C = 1.225 : 1.128 : 1\)", r"\(C^* : \overline{C} : C = 1.128 : 1.225 : 1\)"),
  ["A"],
  p(r"\(U_{mp} = \sqrt{\frac{2RT}{M}} = C^*\)",
    r"\(U_{av.} = \sqrt{\frac{8RT}{\pi M}} = \overline{C}\)",
    r"\(U_{rms} = \sqrt{\frac{3RT}{M}} = C\)",
    r"\(C^* : \overline{C} : C \Rightarrow \sqrt{2} : \sqrt{\frac{8}{\pi}} : \sqrt{3}\)",
    "= 1.41 : 1.61 : 1.73",
    "= 1 : 1.12 : 1.22"))

q(81, GOC,
  p("Arrange the following compounds in order of decreasing acidity :",
    img(81, 37, (180, 1135, 575, 1315),
        "Four para-substituted phenols, each with OH at the top of the ring: (I) with Cl at the bottom, (II) with CH3, (III) with NO2, (IV) with OCH3")),
  opts(r"III \(\gt\) I \(\gt\) II \(\gt\) IV", r"IV \(\gt\) III \(\gt\) I \(\gt\) II",
       r"II \(\gt\) IV \(\gt\) I \(\gt\) III", r"I \(\gt\) II \(\gt\) III \(\gt\) IV"),
  ["A"],
  p(img(81, 38, (180, 140, 650, 335),
        "The four para-substituted phenols with the effects of each substituent marked: (I) Cl, -I and +M; (II) CH3, +H and +I; (III) NO2, -M and -I; (IV) OCH3, +M and -I"),
    "III &gt; I &gt; II &gt; IV"))

at(38)

q(82, GOC,
  p("The order of stability of the following carbocations :",
    img(82, 38, (185, 435, 558, 595),
        "Three carbocations: I, allyl cation CH2=CH-CH2 with positive charge on the last carbon; II, propyl cation CH3-CH2-CH2 with positive charge on the last carbon; III, benzyl cation, a benzene ring bearing a CH2 group with positive charge"),
    "is -"),
  opts(r"I \(\gt\) II \(\gt\) III", r"III \(\gt\) I \(\gt\) II", r"III \(\gt\) II \(\gt\) I", r"II \(\gt\) III \(\gt\) I"),
  ["B"],
  p(r"\(\mathrm{CH_2{=}CH-\overset{\oplus}{C}H_2}\) (I) : Less conjugation, less stable",
    r"\(\mathrm{CH_3-CH_2-\overset{\oplus}{C}H_2}\) (II) : Non conjugated, least stable",
    "Benzyl cation (III) : More conjugation, more stable",
    r"III \(\gt\) I \(\gt\) II"),
  key="Verified on review (Career Point key: option 3)",
  note="The printed key is option 3 (III > II > I) but its own solution gives III > I > II: the benzyl cation (III) is delocalised over the ring, the allyl cation (I) over one double bond and the propyl cation (II) not at all, so option 2.")

q(83, CLASS,
  p(r"The first ionisation potential of Na is 5.1 eV. The value of electron gain enthalpy of \(\mathrm{Na^+}\) will be -"),
  opts("&#8722; 10.2 eV", "+ 2.55 eV", "&#8722; 2.55 eV", "&#8722; 5.1 eV"),
  ["D"],
  p(r"\(\mathrm{Na \rightarrow Na^+ + e^-}\) ; \((\Delta H)_{IE} = +5.1\) eV",
    "On reversing, (By Lavoisier &#8211; Laplace law)",
    r"\(\mathrm{Na^+ + e^- \rightarrow Na}\) ; \((\Delta H)_{eg} = -5.1\) eV"))

q(84, DF,
  p(r"Four successive members of the first row transition elements are listed below with atomic numbers. Which one of them is expected to have the highest \(E^0_{M^{3+}/M^{2+}}\) value ?"),
  opts("Fe(Z = 26)", "Co(Z = 27)", "Cr(Z = 24)", "Mn(Z = 25)"),
  ["B"],
  p(r"The value of \(E^0_{M^{3+}/M^{2+}}\) for Co is + 1.97 V which is highest among these elements."))

at(39)

q(85, BOND,
  p(r"Stability of the species \(\mathrm{Li_2}\), \(\mathrm{Li_2^-}\) and \(\mathrm{Li_2^+}\) increases in the order of -"),
  opts(r"\(\mathrm{Li_2 \lt Li_2^- \lt Li_2^+}\)", r"\(\mathrm{Li_2^- \lt Li_2 \lt Li_2^+}\)",
       r"\(\mathrm{Li_2 \lt Li_2^+ \lt Li_2^-}\)", r"\(\mathrm{Li_2^- \lt Li_2^+ \lt Li_2}\)"),
  ["D"],
  p(r"\(\mathrm{Li_2^- \lt Li_2^+ \lt Li_2}\)",
    r"\(\mathrm{Li_2} = \sigma_{1s}^2 \sigma_{1s}^{*2} \sigma_{2s}^2\) ; B.O. = 1",
    r"\(\mathrm{Li_2^+} = \sigma_{1s}^2 \sigma_{1s}^{*2} \sigma_{2s}^1\) ; B.O. = 0.5",
    r"\(\mathrm{Li_2^-} = \sigma_{1s}^2 \sigma_{1s}^{*2} \sigma_{2s}^2 \sigma_{2s}^{*1}\) ; B.O. = 0.5",
    "Bond order &#8733; stability of molecules",
    r"Because, \(\mathrm{Li_2^-}\) has greater no. of anti-bonding \(e^-\) hence, \(\mathrm{Li_2^-}\) is less stable than \(\mathrm{Li_2^+}\)."))

q(86, "Structure of Atom",
  p(r"Energy of an electron is given by \(E = -2.178 \times 10^{-18}\) J \(\left(\frac{Z^2}{n^2}\right)\). Wavelength of light required to excite an electron in an hydrogen atom from level n = 1 to n = 2 will be : (h = \(6.62 \times 10^{-34}\) Js and c = \(3.0 \times 10^8\ \mathrm{ms^{-1}}\))"),
  opts(r"\(6.500 \times 10^{-7}\) m", r"\(8.500 \times 10^{-7}\) m", r"\(1.214 \times 10^{-7}\) m", r"\(2.816 \times 10^{-7}\) m"),
  ["C"],
  p(r"\(E_1 = -2.178 \times 10^{-18}\)",
    r"\(E_2 = -2.178 \times 10^{-18} \times \left(\frac{1}{4}\right)\)",
    r"\(\Delta E = |E_2 - E_1| = 2.178 \times 10^{-18} \times \frac{3}{4}\)",
    r"\(\Delta E = \frac{hc}{\lambda}\)",
    r"\(2.178 \times 10^{-18} \times \frac{3}{4} = \frac{6.6 \times 10^{-34} \times 3 \times 10^8}{\lambda}\)",
    r"\(\lambda = \frac{19.8 \times 10^{-26} \times 4}{2.178 \times 3 \times 10^{-18}} = 12.12 \times 10^{-8}\) m \(= 1.21 \times 10^{-7}\) m"))

q(87, "Biomolecules",
  p("Synthesis of each molecule of glucose in photosynthesis involves -"),
  opts("8 molecules of ATP", "6 molecules of ATP", "18 molecules of ATP", "10 molecules of ATP"),
  ["C"],
  p(r"One \(\mathrm{CO_2}\) requires 3 ATP molecules, one glucose molecule gives 6 \(\mathrm{CO_2}\) molecules. Each glucose molecule involves 18 ATP molecules in photosynthesis."))

at(40)

q(88, "The p-Block Elements",
  p("Which of the following is the wrong statement ?"),
  opts("Ozone is violet-black in solid state", "Ozone is diamagnetic gas",
       r"ONCl and \(\mathrm{ONO^-}\) are not isoelectronic", r"\(\mathrm{O_3}\) molecule is bent"),
  ["A", "B", "C", "D"],
  p("All statement are correct and we have to chose wrong statement."),
  status="BONUS",
  note="The source gives the answer as 'No option correct': all four statements are true, so the question has no correct option.")

q(89, DF,
  p(r"Which of the following arrangements does <strong>not</strong> represent the correct order of the property stated against it ?"),
  opts(r"\(\mathrm{Co^{3+} \lt Fe^{3+} \lt Cr^{3+} \lt Sc^{3+}}\) : stability in aqueous solution",
       r"Sc \(\lt\) Ti \(\lt\) Cr \(\lt\) Mn : number of oxidation states",
       r"\(\mathrm{V^{2+} \lt Cr^{2+} \lt Mn^{2+} \lt Fe^{2+}}\) : paramagnetic behaviour",
       r"\(\mathrm{Ni^{2+} \lt Co^{2+} \lt Fe^{2+} \lt Mn^{2+}}\) : ionic size"),
  ["C"],
  p(r"\(\mathrm{V^{2+} \lt Cr^{2+} \lt Mn^{2+} \lt Fe^{2+}}\)",
    r"\(\mathrm{V^{2+}}\) = [Ar] \(4s^0\,3d^3\) ; unpaired \(e^-\) = 3",
    r"\(\mathrm{Cr^{2+}}\) = [Ar] \(4s^0\,3d^4\) ; unpaired \(e^-\) = 4",
    r"\(\mathrm{Mn^{2+}}\) = [Ar] \(4s^0\,3d^5\) ; unpaired \(e^-\) = 5",
    r"\(\mathrm{Fe^{2+}}\) = [Ar] \(4s^0\,3d^6\) ; unpaired \(e^-\) = 4"))

q(90, "Electrochemistry",
  p(r"Given \(E^0_{Cr^{3+}/Cr} = -0.74\) V; \(E^0_{MnO_4^-/Mn^{2+}} = 1.51\) V",
    r"\(E^0_{Cr_2O_7^{2-}/Cr^{3+}} = 1.33\) V; \(E^0_{Cl/Cl^-} = 1.36\) V",
    "Based on the data given above, strongest oxidizing agent will be -"),
  opts(r"\(\mathrm{Mn^{2+}}\)", r"\(\mathrm{MnO_4^-}\)", r"\(\mathrm{Cl^-}\)", r"\(\mathrm{Cr^{3+}}\)"),
  ["B"],
  p(r"Highest SRP \(\rightarrow\) Bottom of E.C.S \(\Rightarrow\) Strongest oxidising agent = \(\mathrm{MnO_4^-}\)"))

paper.save()
