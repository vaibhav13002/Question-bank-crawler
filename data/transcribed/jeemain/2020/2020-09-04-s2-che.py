"""4 Sep 2020 Shift 2, Chemistry (Q1-Q25), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2020-09-04-s2-che")
q, img, at = paper.q, paper.img, paper.at
L = 215

at(3)

q(1, "Amines",
  p("In the following reaction sequence, [C] is :",
    img(1, 3, (170, 490, 545, 712), "p-toluidine (4-methylaniline) treated with (i) NaNO2 + HCl at 0-5 C and (ii) Cu2Cl2 + HCl to give [A]; then Cl2 with light (h nu) gives [B]; then Na with dry ether gives [C], the major product", level=L)),
  opts(img(1, 3, (200, 725, 550, 790), "Cl-C6H4-CH2-C6H4-CH2-Cl, two benzene rings joined by CH2, with Cl on one ring and CH2-Cl on the other", level=L),
       img(1, 3, (705, 725, 1000, 790), "CH3-C6H4-C6H4-CH3, a biphenyl with a methyl group on each ring", level=L),
       img(1, 3, (205, 795, 495, 900), "ClCH2-C6H4-C6H4-CH2Cl, a biphenyl with a CH2Cl group on each ring", level=L),
       img(1, 3, (705, 805, 1045, 870), "Cl-C6H4-CH2-CH2-C6H4-Cl, two chlorobenzene rings joined by a CH2-CH2 bridge", level=L)),
  ["D"],
  p(img(1, 3, (170, 940, 780, 1240), "p-toluidine with NaNO2/Cu2Cl2 gives the diazonium chloride and then p-chlorotoluene; Cl2/h nu gives p-chlorobenzyl chloride (ClC6H4CH2Cl); Na/ether (Wurtz-Fittig type coupling) gives 1,2-bis(4-chlorophenyl)ethane, Cl-C6H4-CH2-CH2-C6H4-Cl, the final product", level=L)))

at(4)

q(2, "Haloalkanes and Haloarenes",
  p("Among the following compounds, which one has the shortest C-Cl bond ?"),
  opts(img(2, 4, (202, 160, 335, 268), "tert-butyl chloride, (CH3)3C-Cl, drawn with a central carbon bearing H3C, CH3 and Cl", level=L),
       img(2, 4, (490, 160, 585, 268), "vinyl chloride, CH2=CH-Cl", level=L),
       img(2, 4, (705, 160, 835, 268), "allyl chloride, CH2=CH-CH2-Cl", level=L),
       r"\(\mathrm{H_3C{-}Cl}\)"),
  ["B"],
  p(r"Due to conjugation of the lone pair of chlorine with the \(\pi\) bond of C-C, partial double bond character develops and the bond length decreases; that is why \(\mathrm{CH_2{=}CH{-}Cl}\) has the shortest C-Cl bond length."))

q(3, "Equilibrium",
  p(r"If the equilibrium constant for \(\mathrm{A \rightleftharpoons B + C}\) is \(K_{eq}^{(1)}\) and that of \(\mathrm{B + C \rightleftharpoons P}\) is \(K_{eq}^{(2)}\), the equilibrium constant for \(\mathrm{A \rightleftharpoons P}\) is :"),
  opts(r"\(K_{eq}^{(1)} / K_{eq}^{(2)}\)", r"\(K_{eq}^{(1)} + K_{eq}^{(2)}\)", r"\(K_{eq}^{(2)} - K_{eq}^{(1)}\)", r"\(K_{eq}^{(1)} K_{eq}^{(2)}\)"),
  ["D"],
  p(r"On adding the 1st and 2nd reactions we get \(\mathrm{A \rightleftharpoons P}\), with \(K_{eq} = K_{eq}(1) \cdot K_{eq}(2)\)."))

q(4, "Chemical Bonding and Molecular Structure",
  p("The molecule in which hybrid MOs involve only one d-orbital of the central atom is :"),
  opts(r"\(\mathrm{[Ni(CN)_4]^{2-}}\)", r"\(\mathrm{XeF_4}\)", r"\(\mathrm{[CrF_6]^{3-}}\)", r"\(\mathrm{BrF_5}\)"),
  ["A"],
  p(r"Hybridisation: (1) \(\mathrm{[Ni(CN)_4]^{2-}}\): \(dsp^2\); (2) \(\mathrm{XeF_4}\): \(sp^3d^2\); (3) \(\mathrm{[CrF_6]^{3-}}\): \(sp^3d^2\); (4) \(\mathrm{BrF_5}\): \(sp^3d^2\)."))

q(5, "Coordination Compounds",
  p(r"The one that can exhibit highest paramagnetic behaviour among the following is :",
    r"gly = glycinato ; bpy = 2, 2'-bipyridine"),
  opts(r"\(\mathrm{[Fe(en)(bpy)(NH_3)_2]^{2+}}\)", r"\(\mathrm{[Pd(gly)_2]}\)", r"\(\mathrm{[Ti(NH_3)_6]^{3+}}\)",
       r"\(\mathrm{[Co(OX)_2(OH)_2]^{-}}\) \((\Delta_0 \gt P)\)"),
  ["D"],
  p(r"(1) \(\mathrm{[Fe(en)(bpy)(NH_3)_2]^{2+}}\): \(\mathrm{Fe^{2+}} = 3d^6 = t_{2g}^{2,2,2}, e_g^{0,0}\); unpaired electrons 0.",
    r"(2) \(\mathrm{[Pd(gly)_2]}\): \(\mathrm{Pd^{2+}} = 4d^8\); unpaired electrons 0.",
    r"(3) \(\mathrm{[Ti(NH_3)_6]^{3+}}\): \(\mathrm{Ti^{3+}} = 3d^1\); unpaired electrons 1.",
    r"(4) \(\mathrm{[Co(OX)_2(OH)_2]^{-}}\) (\(\Delta_0 \gt P\)): \(\mathrm{Co^{5+}} \Rightarrow 3d^4 \Rightarrow t_{2g}^{2,1,1}, e_g^{0,0}\); unpaired electrons 2."))

at(5)

q(6, "The d- and f-Block Elements",
  p("The incorrect statement(s) among (a) - (c) is (are) :",
    "(a) W(VI) is more stable than Cr(VI).",
    "(b) in the presence of HCl, permanganate titrations provide satisfactory results.",
    "(c) some lanthanoid oxides can be used as phosphors."),
  opts("(a) only", "(b) and (c) only", "(b) only", "(a) and (b) only"),
  ["C"],
  p("(a) In transition metals, on moving down the group, higher oxidation states are more stable because of the smaller size of the atoms, due to lanthanide and actinide contractions.",
    r"(b) \(\mathrm{KMnO_4}\) can oxidise chloride into chlorine, so it will give incorrect results.",
    "(c) It is a fact."))

q(7, "Chemical Bonding and Molecular Structure",
  p("The reaction in which the hybridisation of the underlined atom is affected is :"),
  opts(r"\(\mathrm{H_2\underline{S}O_4 + NaCl \xrightarrow{420\ K}}\)",
       r"\(\mathrm{\underline{N}H_3 \xrightarrow{H^+}}\)",
       r"\(\mathrm{H_3\underline{P}O_2 \xrightarrow{Disproportionation}}\)",
       r"\(\mathrm{\underline{Xe}F_4 + SbF_5 \longrightarrow}\)"),
  ["D"],
  p(img(7, 5, (170, 655, 700, 1075), "hybridisation of the underlined atom before and after each reaction: H2SO4 + 2NaCl gives Na2SO4 + 2HCl, S is sp3 in both; NH3 + H+ gives NH4+, N is sp3 in both; H3PO2 gives H3PO4 + PH3, P is sp3 in both; XeF4 + SbF5 gives [XeF3]+[SbF6]-, Xe changes from sp3d2 to sp3d", level=L)))

q(8, "The s-Block Elements",
  p(r"An alkaline earth metal 'M' readily forms water soluble sulphate and water insoluble hydroxide. Its oxide MO is very stable to heat and does not have rock-salt structure. M is :"),
  opts("Sr", "Mg", "Ca", "Be"),
  ["D"],
  p(r"\(\mathrm{BeSO_4}\): soluble in water.", r"\(\mathrm{Be(OH)_2}\): insoluble in water.", "Structure of BeO is hexagonal wurtzite."))

at(6)

q(9, "Haloalkanes and Haloarenes",
  p("Which of the following compounds will form the precipitate with aq. AgNO<sub>3</sub> solution most readily ?"),
  opts(img(9, 6, (201, 160, 295, 272), "N-(bromomethyl)piperidine: a piperidine ring whose nitrogen carries a CH2-Br group", level=L),
       img(9, 6, (637, 160, 810, 312), "N-ethyl-N-(2-bromoethyl)-4-methoxyaniline: an N-ethyl, N-CH2CH2Br group on a benzene ring carrying OCH3 para to nitrogen", level=L),
       img(9, 6, (202, 310, 365, 418), "N-ethyl-N-(2-bromoethyl)aniline: an N-ethyl, N-CH2CH2Br group on a benzene ring", level=L),
       img(9, 6, (630, 345, 795, 395), "an ether, CH3CH2-O-CH2-Br (bromomethyl ethyl ether)", level=L)),
  ["A"],
  p(r"The given reaction is an example of an \(\mathrm{S_N1}\) reaction, which depends upon the stability of the carbocation.",
    img(9, 6, (170, 495, 820, 735), "four carbocations: A, a carbocation attached to a dialkylamino nitrogen; B, an ethoxy-substituted carbocation CH3CH2-O-CH2+; C, an N-ethyl-N-phenyl aminomethyl carbocation; D, an N-ethyl-N-phenyl aminoethyl carbocation. A is marked as the most stable by the +M effect of the amine nitrogen lone pair", level=L)))

q(10, "Alcohols, Phenols and Ethers",
  p("The major product [B] in the following reaction is :",
    img(10, 6, (170, 815, 560, 970), "2-methylbutyl ethyl ether, CH3CH2-CH(CH3)-CH2-O-CH2-CH3, treated with HI and heat to give alcohol [A], which on heating with H2SO4 gives [B]", level=L)),
  opts(r"\(\mathrm{CH_2{=}CH_2}\)",
       img(10, 6, (635, 980, 840, 1050), "CH3-CH=C(CH3)-CH3 written with CH3 above the double-bonded carbon, i.e. 2-methylbut-2-ene", level=L),
       img(10, 6, (203, 1058, 415, 1128), "CH3-CH2-C(CH3)=CH2, i.e. 2-methylbut-1-ene", level=L),
       r"\(\mathrm{CH_3{-}CH_2CH{=}CH{-}CH_3}\)"),
  ["B"],
  p(img(10, 7, (170, 125, 700, 600), "2-methylbutyl ethyl ether with HI (SN2) gives 2-methylbutan-1-ol and ethyl iodide; the alcohol with H2SO4 and heat gives the primary carbocation CH3CH2CH(CH3)CH2+ (E1), which rearranges to the tertiary carbocation CH3CH2C+(CH3)2", level=L)))

at(7)

q(11, "Classification of Elements and Periodicity in Properties",
  p("The process that is NOT endothermic in nature is :"),
  opts(r"\(\mathrm{H_{(g)} + e^- \rightarrow H^-_{(g)}}\)", r"\(\mathrm{Ar_{(g)} + e^- \rightarrow Ar^-_{(g)}}\)",
       r"\(\mathrm{O^-_{(g)} + e^- \rightarrow O^{2-}_{(g)}}\)", r"\(\mathrm{Na_{(g)} \rightarrow Na^+_{(g)} + e^-}\)"),
  ["A"],
  p(r"\(\mathrm{H_{(g)} + e^- \xrightarrow{exothermic} H^-_{(g)}}\), \(\Delta H_{eg} = -72\) kJ/mol",
    r"\(\mathrm{O^-_{(g)} + e^- \xrightarrow{endothermic} O^{2-}_{(g)}}\), \(\Delta H_{eg} = +744\) kJ/mol",
    r"\(\mathrm{Ar_{(g)} + e^- \xrightarrow{endothermic} Ar^-_{(g)}}\), \(\Delta H_{eg} = +96\) kJ/mol",
    r"\(\mathrm{Na_{(g)} \xrightarrow{endothermic} Na^+_{(g)} + e^-}\), IE = 495.8 kJ/mol"))

q(12, "Chemistry in Everyday Life",
  p('The mechanism of action of "Terfenadine" (Seldane) is :'),
  opts("Helps in the secretion of histamine", "Inhibits the secretion of histamine",
       "Activates the histamine receptor", "Inhibits the action of histamine receptor"),
  ["D"],
  p("Seldane acts as an antihistamine and interferes with the natural action of histamine by competing with histamine for binding sites of the receptor."))

q(13, "Electrochemistry",
  p(r"250 mL of a waste solution obtained from the workshop of a goldsmith contains 0.1 M \(\mathrm{AgNO_3}\) and 0.1 M AuCl. The solution was electrolyzed at 2 V by passing a current of 1 A for 15 minutes. The metal/metals electrodeposited will be : \(\left(E^\circ_{Ag^+/Ag} = 0.80\,\mathrm{V},\ E^\circ_{Au^+/Au} = 1.69\,\mathrm{V}\right)\)"),
  opts("silver and gold in proportion to their atomic weights", "silver and gold in equal mass proportion", "only silver", "only gold"),
  ["A"],
  p(r"Charge \(q = \frac{it}{96500}\,F = \frac{1 \times 15 \times 60}{96500} = \frac{900}{96500} = \frac{9}{965}\,F = 0.0093\,F\)",
    r"No. of moles of \(\mathrm{Au^+}\) = 0.025 and no. of moles of \(\mathrm{Ag^+}\) = 0.025.",
    "Species with the higher value of SRP will get deposited first at the cathode.",
    r"(i) \(\mathrm{Au^+(aq) + e^- \longrightarrow Au(s)}\): 0.025 mol of \(\mathrm{Au^+}\) and 0.0093 mol of \(\mathrm{e^-}\), so only Au will get deposited."),
  status="NEEDS_REVIEW",
  key="NTA answer as quoted by Resonance (Resonance's own answer: option 4)",
  note="Resonance prints \"(4) {NTA answer given is (1)}\" and its solution concludes that only gold is deposited (option 4). The NTA key option 1 (silver and gold in proportion to their atomic weights) is used as the answer here; the solution supports option 4, so the key is disputed.")

at(8)

q(14, "General Principles and Processes of Isolation of Elements",
  p("The processes of calcination and roasting in metallurgical industries, respectively, can lead to :"),
  opts("Photochemical smog and ozone layer depletion", "Photochemical smog and global warming",
       "Global warming and acid rain", "Global warming and photochemical smog"),
  ["C"],
  p(r"In calcination and roasting \(\mathrm{CO_2}\) and \(\mathrm{SO_2}\) are released, which are responsible for global warming and acid rain."))

q(15, "Hydrocarbons",
  p("The major product [R] in the following sequence of reaction is :",
    img(15, 8, (180, 860, 610, 1100), "acetylene HC triple bond CH treated with (i) LiNH2 in ether and (ii) isobutyl-type bromide (CH3)2CH-CH(CH3)-Br to give [P]; then (i) HgSO4/H2SO4 and (ii) NaBH4 give [Q]; then conc. H2SO4 with heat gives [R]", level=L)),
  opts(img(15, 8, (200, 1120, 430, 1228), "(CH3)2CH-C(CH3)=CH-CH3, a trisubstituted alkene", level=L),
       img(15, 8, (640, 1120, 885, 1228), "(CH3)2CH-CH(CH3)-CH=CH2, a terminal alkene", level=L),
       img(15, 8, (200, 1250, 410, 1350), "CH2=C(CH(CH3)2)-CH2-CH3, a 1,1-disubstituted alkene", level=L),
       img(15, 8, (635, 1250, 825, 1350), "CH3CH2-C(CH3)=C(CH3)2, a tetrasubstituted alkene", level=L)),
  ["D"],
  p(img(15, 9, (170, 125, 780, 745), "acetylide ion from LiNH2 reacts with 2-chloro-3-methylbutane to give 3,4-dimethylpent-1-yne; Hg2+/H2SO4 hydration gives the methyl ketone (CH3)2CH-CH(CH3)-CO-CH3; NaBH4 gives the secondary alcohol; conc. H2SO4 and heat (E1) give a secondary carbocation, which rearranges by a hydride shift to the tertiary carbocation and loses a proton to give the tetrasubstituted alkene CH3CH2-C(CH3)=C(CH3)2", level=L)))

at(9)

q(16, "Hydrocarbons",
  p("The major product [C] of the following reaction sequence will be :",
    img(16, 9, (170, 818, 600, 962), "CH2=CH-CHO treated with (i) NaBH4 and (ii) SOCl2 to give [A]; then benzene with anhydrous AlCl3 gives [B]; then DBr gives [C]", level=L)),
  opts(img(16, 9, (205, 972, 355, 1095), "a benzene ring attached to CHBr-CH(D)-CH3, with Br on the carbon next to the ring and D on the middle carbon", level=L),
       img(16, 9, (635, 1010, 845, 1085), "a benzene ring attached to CH2-CH(D)-CH2-Br, with D on the middle carbon and Br on the end carbon", level=L),
       img(16, 9, (207, 1100, 400, 1212), "a benzene ring attached to CHBr-CH2-CH2-D, with Br on the carbon next to the ring and D on the terminal carbon", level=L),
       img(16, 9, (635, 1140, 830, 1215), "a benzene ring attached to CH2-CHBr-CH2-D, with Br on the middle carbon and D on the terminal carbon", level=L)),
  ["C"],
  p(img(16, 10, (170, 135, 710, 520), "CH2=CH-CHO with NaBH4 gives CH2=CH-CH2-OH; SOCl2 gives CH2=CH-CH2-Cl [A]; Friedel-Crafts alkylation with benzene gives allylbenzene C6H5-CH2-CH=CH2 [B]; DBr adds D+ to the terminal carbon to give the benzylic-stabilised carbocation after a shift, and Br- then gives C6H5-CHBr-CH2-CH2-D [C]", level=L)))

at(10)

q(17, "Thermodynamics",
  p("Five moles of an ideal gas at 1 bar and 298 K is expanded into vacuum to double the volume. The work done is :"),
  opts(r"\(-RT(V_2 - V_1)\)", "Zero", r"\(-RT \ln \frac{V_2}{V_1}\)", r"\(C_v(T_2 - T_1)\)"),
  ["B"],
  p(r"\(W = -P_{ext}\Delta V\)", r"In expansion against vacuum \(P_{ext} = 0\), so work done is zero."))

q(18, "Surface Chemistry",
  p("A sample of red ink (a colloidal suspension) is prepared by mixing eosine dye, egg white, HCHO and water. The component which ensures stability of the ink sample is :"),
  opts("HCHO", "Water", "Eosine dye", "Egg white"),
  ["D"],
  p("Blue ink is a colloidal sol, so it can be stabilised by material like natural gum or egg white/albumen."),
  note="The solution says \"Blue ink\" where the question is about red ink; it does not change the answer.")

q(19, "Structure of Atom",
  p(r"The shortest wavelength of H atom in the Lyman series is \(\lambda_1\). The longest wavelength in the Balmer series of \(\mathrm{He^+}\) is :"),
  opts(r"\(\frac{9\lambda_1}{5}\)", r"\(\frac{36\lambda_1}{5}\)", r"\(\frac{5\lambda_1}{9}\)", r"\(\frac{27\lambda_1}{5}\)"),
  ["A"],
  p(r"For hydrogen atom : for the Lyman series \(n_1 = 1\) and \(n_2 = \infty\).",
    r"\(\frac{1}{\lambda_H} = R_H\left[\frac{1}{1} - \frac{1}{\infty}\right]\), so \(\lambda = \frac{1}{R_H}\)",
    r"For \(\mathrm{He^+}\) ion : Balmer series \(n_1 = 2\) and \(n_2 = 3\).",
    r"\(\frac{1}{\lambda_{He^+}} = R_H \times Z^2\left[\frac{1}{4} - \frac{1}{9}\right]\)",
    r"\(\frac{1}{\lambda_{He^+}} = R_H \times 4 \times \frac{5}{36}\)",
    r"\(\frac{1}{\lambda_{He^+}} = \frac{5}{9}R_H = \left(\frac{5}{9}\right)\frac{1}{\lambda}\)",
    r"\(\left(\lambda_{He^+}\right) = \frac{9}{5}\lambda\)"))

at(11)

q(20, "Coordination Compounds",
  p(r"The Crystal Field Stabilization Energy (CFSE) of \(\mathrm{[CoF_3(H_2O)_3]}\) (\(\Delta_0 \lt P\)) is :"),
  opts(r"\(-0.4\,\Delta_0\)", r"\(-0.8\,\Delta_0\)", r"\(-0.4\,\Delta_0 + P\)", r"\(-0.8\,\Delta_0 + 2P\)"),
  ["A"],
  p(r"\(\mathrm{[Co(H_2O)_3F_3]}\): \(\mathrm{Co^{3+}} = 3d^6 4s^0 \Rightarrow t_{2g}^{2,1,1}, e_g^{1,1}\)",
    r"CFSE \(= [-0.4\,n_{t_{2g}} + 0.6\,n_{e_g}]\Delta_0 + n(P)\)",
    r"\(= [-0.4 \times 4 + 0.6 \times 2]\Delta_0 + 0\)",
    r"\(= -0.4\,\Delta_0\)"))

at(12)

q(21, "Chemical Kinetics",
  p(r"The number of molecules with energy greater than the threshold energy for a reaction increases five fold by a rise of temperature from \(27^\circ\) C to \(42^\circ\) C. Its energy of activation in J/mol is ............. (Take \(\ln 5 = 1.6094\); \(R = 8.314\ \mathrm{J\ mol^{-1}}\))"),
  [],
  {"value": 84297, "tolerance": 0},
  p(r"\(k = Ae^{-\frac{E_a}{RT}}\)",
    r"\(\ln\left(\frac{K_2}{K_1}\right) = \frac{E_a}{R}\left[\frac{1}{T_1} - \frac{1}{T_2}\right]\)",
    r"\(\ln(5) = \frac{E_a}{8.314}\left[\frac{1}{300} - \frac{1}{315}\right]\)",
    r"\(1.6094 = \frac{E_a}{8.314}\left[\frac{15}{300 \times 315}\right]\)",
    r"\(E_a = 84297\) J"))

q(22, "Solutions",
  p(r"The osmotic pressure of a solution of NaCl is 0.10 atm and that of a glucose solution is 0.20 atm. The osmotic pressure of a solution formed by mixing 1 L of the sodium chloride solution with 2 L of the glucose solution is \(x \times 10^{-3}\) atm. \(x\) is ............. (nearest integer)"),
  [],
  {"value": 167, "tolerance": 0},
  p(r"\(\Pi = iCRT = i\left[\frac{n}{V}\right]RT\)",
    r"\(\Pi_{final} = \frac{(\pi_1 V_1) + (\pi_2 V_2)}{V_1 + V_2}\)",
    r"\(\Pi_{final} = \frac{(0.1 \times 1) + (0.2 \times 2)}{3} = \frac{(0.1 + 0.4)}{3} = \frac{0.5}{3} = \frac{500}{3} \times 10^{-3}\) atm",
    r"so \(x = 167\)"))

q(23, "Some Basic Concepts of Chemistry",
  p(r"A 100 mL solution was made by adding 1.43 g of \(\mathrm{Na_2CO_3 \cdot xH_2O}\). The normality of the solution is 0.1 N. The value of \(x\) is ........... (The atomic mass of Na is 23 g/mol)"),
  [],
  {"value": 10, "tolerance": 0},
  p(r"Equivalent of solute \(= 0.1 \times 0.1\)",
    r"Mole of solute \(\mathrm{(Na_2CO_3 \cdot xH_2O)} = [0.1 \times 0.1]\frac{1}{2}\)",
    r"Mass of \(\mathrm{Na_2CO_3 \cdot xH_2O} = [0.1 \times 0.1]\frac{1}{2} \times [106 + 18x] = 1.43\)",
    r"\(\Rightarrow [106 + 18x] = 286\)", r"\(18x = 180\)", r"\(x = 10\)"))

at(13)

q(24, "Biomolecules",
  p("The number of chiral centres present in threonine is ............."),
  [],
  {"value": 2, "tolerance": 0},
  p(r"Threonine, \(\mathrm{CH_3{-}\overset{*}{C}H(OH){-}\overset{*}{C}H(NH_2){-}COOH}\), has two chiral carbon atoms."))

q(25, "Redox Reactions",
  p("Consider the following equations :",
    r"\(\mathrm{2Fe^{2+} + H_2O_2 \rightarrow xA + yB}\) (in basic medium)",
    r"\(\mathrm{2MnO_4^- + 6H^+ + 5H_2O_2 \rightarrow x'C + y'D + z'E}\) (in acidic medium)",
    "The sum of the stoichiometric coefficients x, y, x', y' and z' for products A, B, C, D and E, respectively, is ..........."),
  [],
  {"value": 19, "tolerance": 0},
  p(r"(i) \(\mathrm{2Fe^{2+} + H_2O_2 \longrightarrow 2Fe^{3+} + 2OH^-}\)",
    r"(ii) \(\mathrm{2MnO_4^- + 5H_2O_2 + 6H^+ \longrightarrow 2Mn^{2+} + 5O_2 + 8H_2O}\)",
    r"So the sum of \((x + y + x' + y' + z') = 2 + 2 + 2 + 5 + 8 = 19\)"))

paper.save()
