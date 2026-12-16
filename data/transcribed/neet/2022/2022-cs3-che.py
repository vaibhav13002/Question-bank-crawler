"""NEET (UG) 2022, code S3, Chemistry (Q51 - Q100 as printed, Section A and Section B), from Resonance's paper with answers and solutions."""
from transcribe.kit import Paper, opts, p

paper = Paper("2022-cs3-che")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(51, "Electrochemistry",
  p("Given below are half cell reactions :",
    r"\(\mathrm{MnO_4^- + 8H^+ + 5e^- \rightarrow Mn^{2+} + 4H_2O}\), \(E^\circ_{\mathrm{Mn^{2+}/MnO_4^-}} = -1.510\) V",
    r"\(\frac{1}{2}\mathrm{O_2 + 2H^+ + 2e^- \rightarrow H_2O}\), \(E^\circ_{\mathrm{O_2/H_2O}} = +1.223\) V",
    r"Will the permanganate ion, \(\mathrm{MnO_4^-}\) liberate \(\mathrm{O_2}\) from water in the presence of an acid ?"),
  opts(r"Yes, because \(E^\circ_{cell} = +2.733\) V",
       r"No, because \(E^\circ_{cell} = -2.733\) V",
       r"Yes, because \(E^\circ_{cell} = +0.287\) V",
       r"No, because \(E^\circ_{cell} = -0.287\) V"),
  ["C"],
  p(r"\(E^\circ_{cell} = (E^\circ_{RP})_C - (E^\circ_{RP})_A\)",
    r"\(= E^\circ_{\mathrm{MnO_4^-|Mn^{2+}}} - E^\circ_{\mathrm{O_2|H_2O}}\)",
    r"\(= 1.51 - 1.223 = 0.287\) V",
    r"As \(E^\circ_{cell}\) is positive so \(\mathrm{MnO_4^-}\) liberates \(\mathrm{O_2}\) from water."))

q(52, "Classification of Elements and Periodicity in Properties",
  p("Identify the incorrect statement from the following"),
  opts("Ionisation enthalpy of alkali metals decreases from top to bottom in the group.",
       "Lithium is the strongest reducing agent among the alkali metals.",
       "Alkali metals react with water to form their hydroxides.",
       r"The oxidation number of K in \(\mathrm{KO_2}\) is + 4"),
  ["D"],
  p(r"Incorrect statement : In \(\mathrm{KO_2}\) the oxidation number of K is +1"),
  note="Syllabus: s-Block Elements (alkali metals), listed under Classification of Elements and Periodicity in Properties in the NEET 2026 syllabus.")

q(53, "Structure of Atom",
  p("Identify the incorrect statement from the following."),
  opts("In an atom, all the five 3d orbitals are equal in energy in free state",
       r"The shapes of \(d_{xy}\), \(d_{yz}\) and \(d_{zx}\) orbitals are similar to each other ; and \(d_{x^2-y^2}\) and \(d_{z^2}\) are similar to each other.",
       "All the five 5d orbitals are different in size when compared to the respective 4d ortibals.",
       "All the five 4d orbitals have shapes similar to the respective 3d orbitals."),
  ["B"],
  p(r"Correct statement : Shape of \(d_{xy}\), \(d_{yz}\) and \(d_{xz}\) are same but shape of \(d_{x^2-y^2}\) and \(d_{z^2}\) is different",
    img(53, 3, (170, 205, 580, 375), "the four-lobed d(x2-y2) orbital along the x and y axes beside the d(z2) orbital with two lobes along z and a ring in the xy plane")))

at(3)

q(54, "The d- and f-Block Elements",
  p("Gadolinium has a low value of third ionisation enthalpy because of"),
  opts("high electronegativity", "high basic character", "small size", "high exchange enthalpy"),
  ["D"],
  p(r"Gd = \([_{54}\mathrm{Xe}]\) \(4f^7\, 5d^1\, 6s^2\)",
    r"After removal of the 3rd electron it gains the half filled electronic configuration \(4f^7\).",
    "So due to high exchange enthalpy, this state acquires extra stability."),
  note="The source prints the configuration as 4p7 5d1 6s2; Gd is [Xe] 4f7 5d1 6s2 and the solution's half-filled argument refers to 4f7, so it is corrected to 4f7.")

q(55, "Classification of Elements and Periodicity in Properties",
  p("The IUPAC names of an element with atomic number 119 is :"),
  opts("ununnunnium", "ununoctium", "ununennium", "unnilennium"),
  ["C"],
  p("Atomic number 119 : IUPAC name Ununennium"))

q(56, "Classification of Elements and Periodicity in Properties",
  p("Match List-I with List-II.",
    "<table><tr><th></th><th>List-I (Hydrides)</th><th></th><th>List-II (Nature)</th></tr>"
    r"<tr><td>(a)</td><td>\(\mathrm{MgH_2}\)</td><td>(i)</td><td>Electron precise</td></tr>"
    r"<tr><td>(b)</td><td>\(\mathrm{GeH_4}\)</td><td>(ii)</td><td>Electron deficient</td></tr>"
    r"<tr><td>(c)</td><td>\(\mathrm{B_2H_6}\)</td><td>(iii)</td><td>Electron rich</td></tr>"
    r"<tr><td>(d)</td><td>HF</td><td>(iv)</td><td>Ionic</td></tr></table>",
    "Choose the correct answer from the options given below :"),
  opts("(a) - (i), (b) - (ii), (c) - (iv), (d) - (iii)",
       "(a) - (ii), (b) - (iii), (c) - (iv), (d) - (i)",
       "(a) - (iv), (b) - (i), (c) - (ii), (d) - (iii)",
       "(a) - (iii), (b) - (i), (c) - (ii), (d) - (iv)"),
  ["C"],
  p("<table><tr><th></th><th>Hydride</th><th>Nature</th></tr>"
    r"<tr><td>(a)</td><td>\(\mathrm{MgH_2}\)</td><td>Ionic</td></tr>"
    r"<tr><td>(b)</td><td>\(\mathrm{GeH_4}\)</td><td>Electron precise</td></tr>"
    r"<tr><td>(c)</td><td>\(\mathrm{B_2H_6}\)</td><td>Electron deficient</td></tr>"
    r"<tr><td>(d)</td><td>HF</td><td>Electron rich</td></tr></table>",
    "Meaning of electron precise hydride : a hydride which contains exactly the number of electrons required for covalent bond formation."),
  note="Syllabus: Hydrogen (hydrides), listed under Classification of Elements and Periodicity in Properties in the NEET 2026 syllabus.")

at(4)

q(57, "Aldehydes, Ketones and Carboxylic Acids",
  p(r"\(\mathrm{RMgX + CO_2 \xrightarrow{dry\ ether} Y \xrightarrow{H_3O^+} RCOOH}\)", "What is Y in the above reaction?"),
  opts(r"\(\mathrm{RCOO^-X^+}\)", r"\(\mathrm{(RCOO)_2Mg}\)", r"\(\mathrm{RCOO^-Mg^+X}\)", r"\(\mathrm{R_3CO^-Mg^+X}\)"),
  ["C"],
  p(img(57, 4, (170, 550, 590, 715), "RMgX adds to the C=O of carbon dioxide in dry ether to give R-CO-O(-) Mg(+) X, which on H3O+ gives R-COOH")))

q(58, "Biomolecules",
  p("Match List-I with List-II.",
    "<table><tr><th>List-I (Drug class)</th><th>List-II (Drug molecule)</th></tr>"
    "<tr><td>(a) Antacids</td><td>(i) Salvarsan</td></tr>"
    "<tr><td>(b) Antihistamines</td><td>(ii) Morphine</td></tr>"
    "<tr><td>(c) Analgesics</td><td>(iii) Cimetidine</td></tr>"
    "<tr><td>(d) Antimicrobials</td><td>(iv) Seldane</td></tr></table>",
    "Choose the correct answer from the options given below:"),
  opts("(a) - (i), (b) - (iv), (c) - (ii), (d) - (iii)",
       "(a) - (iv), (b) - (iii), (c) - (i), (d) - (ii)",
       "(a) - (iii), (b) - (ii), (c) - (iv), (d) - (i)",
       "(a) - (iii), (b) - (iv), (c) - (ii), (d) - (i)"),
  ["D"],
  p(r"Antacids \(\rightarrow\) Cimetidine", r"Antihistamines \(\rightarrow\) Seldane",
    r"Analgesics \(\rightarrow\) Morphine", r"Antimicrobials \(\rightarrow\) Salvarsan"),
  note="Syllabus: Chemistry in Everyday Life (listed under Biomolecules in the NEET 2026 syllabus).")

q(59, "The p-Block Elements",
  p("Which of the following statement is not correct about diborane?"),
  opts("The four terminal Hydrogen atoms and the two Boron atoms lie in one plane.",
       r"Both the Boron atoms are \(sp^2\) hybridised.",
       "There are two 3-centre-2-electron bonds.",
       "The four terminal B-H bonds are two centre two electron bonds."),
  ["B"],
  p(r"Not correct statement about \(\mathrm{B_2H_6}\)",
    img(59, 5, (170, 195, 400, 305), "structure of diborane with two bridging hydrogens and four terminal hydrogens, each boron labelled sp3"),
    r"In \(\mathrm{B_2H_6}\) both Boron are \(sp^3\) hybridised."))

at(5)

q(60, "Biomolecules",
  p("The incorrect statement regarding enzymes is:"),
  opts("Enzymes are polysaccharides.",
       "Enzymes are very specific for a particular reaction and substrate.",
       "Enzymes are biocatalysts.",
       "Like chemical catalysts enzymes reduce the activation energy of bio processes."),
  ["A"],
  p("Enzymes are globular proteins."))

q(61, "Chemical Bonding and Molecular Structure",
  p("Given below are two statements : one is labelled as Assertion (A) and the other is labelled as Reason (R)",
    "<b>Assertion (A) :</b> In a particular point defect, an ionic solid is electrically neutral, even if few of its cations are missing from its unit cells.",
    "<b>Reason (R):</b> In an ionic solid, Frenkel defect arises due to dislocation of cation from its lattice site to interstitial site, maintaining overall electrical neutrality",
    "In the light of the above statements, choose the most appropriate answer from the options given below."),
  opts("(A) is correct but (R) is not correct",
       "(A) is no correct but (R) is correct",
       "Both (A) and (R) are correct and (R) is the correct explanation of (A)",
       "Both (A) and (R) are correct but (R) is not the correct explanation of (A)"),
  ["D"],
  p(r"Assertion is true \(\Rightarrow\) after the defect the ionic solid is electrically neutral.",
    r"Reason is true \(\Rightarrow\) Frenkel defect is dislocation of an ion from its lattice site.",
    "Assertion is true and Reason is true, but Reason is not the correct explanation of Assertion."),
  note="Syllabus: Solid State (not in the NEET 2026 syllabus); placed under Chemical Bonding and Molecular Structure as the closest chapter.")

q(62, "Thermodynamics",
  p("Which of the following p-V curve represents maximum work done?"),
  opts(img(62, 5, (215, 960, 400, 1145), "p-V diagram labelled Isothermal: a vertical line at a fixed volume, with no area under it"),
       img(62, 5, (640, 942, 880, 1145), "p-V diagram labelled Isothermal: a steep drop from high pressure, a decreasing curve and then a vertical drop to the V axis"),
       img(62, 5, (205, 1140, 415, 1348), "p-V diagram labelled Isothermal: a closed loop in the form of a tilted ellipse traversed by arrows"),
       img(62, 5, (640, 1145, 880, 1335), "p-V diagram labelled Isothermal: a horizontal line at high pressure, then a decreasing curve, then a vertical drop to a flat line enclosing a large area")),
  ["D"],
  p("In a P-V diagram work done is the area under the curve. So the maximum area under the curve means maximum work done."))

at(6)

q(63, "Amines",
  p("Given below are two statements:",
    r"<b>Statement I:</b> Primary aliphatic amines react with \(\mathrm{HNO_2}\) to give unstable diazonium salts",
    "<b>Statement II:</b> Primary aromatic amines react with \\(\\mathrm{HNO_2}\\) to form diazonium salts which are stable even above 300 K.",
    "In the light of the above statements, choose the most appropriate answer from the options given below:"),
  opts("Statement I is correct but Statement II is incorrect",
       "Statement I is incorrect but Statement II is Correct.",
       "Both Statement I and Statement II are correct.",
       "Both Statement I and Statement II are incorrect"),
  ["A"],
  p(r"\(\mathrm{R{-}NH_2 \xrightarrow{HNO_2} RN_2^+Cl^-}\) (unstable)",
    r"\(\mathrm{C_6H_5{-}NH_2 \xrightarrow[HNO_2]{273-278\ K} C_6H_5N_2^+Cl^-}\) (stable) but unstable at 300 K."))

q(64, "Coordination Compounds",
  p(r"The IUPAC name of the complex \(\mathrm{[Ag(H_2O)_2][Ag(CN)_2]}\) is:"),
  opts("dicyanidosilver(I) diaquaargentate(I)", "diaquasilver(I) dicyanidoargentate(I)",
       "dicyanidosilver(II) diaquaargentate(II)", "diaquasilver(II) dicyanidoargentate(II)"),
  ["B"],
  p(r"\(\mathrm{[Ag(H_2O)_2][Ag(CN)_2] \longrightarrow [Ag(H_2O)_2]^+ + [Ag(CN)_2]^-}\)",
    "IUPAC name : diaquasilver(I) dicyanidoargentate(I)"))

q(65, "Hydrocarbons",
  p("Which compound amongst the following is not an aromatic compound?"),
  opts(img(65, 6, (205, 812, 277, 880), "cyclopropenyl cation, a three-membered ring with one double bond and a positive charge"),
       img(65, 6, (420, 817, 477, 878), "cycloheptatriene, a seven-membered ring with three double bonds and one CH2"),
       img(65, 6, (633, 803, 697, 880), "cyclopentadienyl anion, a five-membered ring with two double bonds and a negative charge"),
       img(65, 6, (848, 808, 922, 880), "tropylium cation, a seven-membered ring with three double bonds and a positive charge")),
  ["B"],
  p(img(65, 6, (170, 910, 250, 1020), "cycloheptatriene with the CH2 carbon labelled sp3"),
    r"Not aromatic because it is not planar due to \(sp^3\) hybridised carbon atom."))

q(66, "Solutions",
  p("Given below are two statements:",
    r"<b>Statement I:</b> In the coagulation of a negative sol, the flocculating power of the three given ions is in the order - \(\mathrm{Al^{3+} > Ba^{2+} > Na^+}\)",
    r"<b>Statement II:</b> In the coagulation of a positive sol, the flocculating power of the three given salts is in the order - \(\mathrm{NaCl > Na_2SO_4 > Na_3PO_4}\)",
    "In the light of the above statements, choose the most appropriate answer from the options given below:"),
  opts("Statement I is correct but Statement II incorrect.",
       "Statement I is incorrect but Statement II is correct",
       "Both Statement I and Statement II are correct",
       "Both Statement I and Statement II are incorrect."),
  ["A"],
  p("<b>Statement I :</b> For a negative sol, the greater the charge on the cation, the greater is the flocculation power.",
    "<b>Statement II :</b> For a positive sol, the greater the charge on the anion, the greater is the flocculation power.",
    "<b>Result :</b> Statement I is correct and Statement II is incorrect."),
  note="Syllabus: Surface Chemistry, colloids (not in the NEET 2026 syllabus); placed under Solutions as the closest chapter.")

at(7)

q(67, "Classification of Elements and Periodicity in Properties",
  p("Match List-I with List - II.",
    "<table><tr><th>List-I</th><th>List-II</th></tr>"
    "<tr><td>(a) Li</td><td>(i) absorbent for carbon dioxide</td></tr>"
    "<tr><td>(b) Na</td><td>(ii) electrochemical cells</td></tr>"
    "<tr><td>(c) KOH</td><td>(iii) coolant in fast breeder reactors</td></tr>"
    "<tr><td>(d) Cs</td><td>(iv) photoelectric cell</td></tr></table>",
    "Choose the correct answer from the options given below:"),
  opts("(a) - (i), (b) - (iii), (c) - (iv), (d) - (ii)",
       "(a) - (ii), (b) - (iii), (c) - (i), (d) - (iv)",
       "(a) - (iv), (b) - (i), (c) - (iii), (d) - (ii)",
       "(a) - (iii), (b) - (iv), (c) - (ii), (d) - (i)"),
  ["B"],
  p("<table><tr><th>List I</th><th>List II</th></tr>"
    "<tr><td>(a) Li</td><td>Electrochemical Cell</td></tr>"
    "<tr><td>(b) Na</td><td>Coolant in Fast breeder reactors</td></tr>"
    "<tr><td>(c) KOH</td><td>Absorbent for carbondioxide</td></tr>"
    "<tr><td>(d) Cs</td><td>Photo electric cell</td></tr></table>"),
  note="Syllabus: s-Block Elements (listed under Classification of Elements and Periodicity in Properties in the NEET 2026 syllabus).")

q(68, "The p-Block Elements",
  p("Given below are two statements : one is labelled as <b>Assertion (A)</b> and the other is labelled as <b>Reason (R)</b>.",
    "<b>Assertion (A):</b> ICl is more reactive than \\(\\mathrm{I_2}\\).",
    "<b>Reason (R) :</b> I-Cl bond is weaker than I-I bond.",
    "In the light of the above statements, choose the most appropriate answer from the options given below:"),
  opts("(A) is correct but (R) is not correct", "(A) is not correct but (R) is correct.",
       "Both (A) and (R) are correct and (R) is the correct explanation of (A).",
       "Both (A) and (R) are correct but (R) is not the correct explanation of (A)"),
  ["C"],
  p(r"<b>Assertion :</b> Interhalogens are more reactive than \(\mathrm{I_2}\).",
    r"<b>Reason :</b> I-Cl has partial ionic character due to the electronegativity difference between I and Cl, whereas \(\mathrm{I_2}\) forms a covalent bond."))

q(69, "Chemical Bonding and Molecular Structure",
  p("Amongst the following which one will have maximum lone pair - lone pair electron repulsions?"),
  opts(r"\(\mathrm{SF_4}\)", r"\(\mathrm{XeF_2}\)", r"\(\mathrm{ClF_3}\)", r"\(\mathrm{IF_5}\)"),
  ["B"],
  p(img(69, 7, (170, 1225, 380, 1350), "SF4 with its single lone pair in the equatorial position of a trigonal bipyramid"),
    img(69, 8, (170, 117, 380, 478), "XeF2 with three equatorial lone pairs, ClF3 with two equatorial lone pairs and IF5 with one lone pair on a square pyramid"),
    r"Maximum \(\ell p \leftrightarrow \ell p\) repulsion is in \(\mathrm{XeF_2}\)"))

at(8)

q(70, "Alcohols, Phenols and Ethers",
  p("Given below are two statements:",
    "<b>Statement I:</b> The acidic strength of monosubstituted nitrophenol is higher than phenol because of electron withdrawing nitro group.",
    "<b>Statement II:</b> o-nitrophenol, m-nitrophenol and p-nitrophenol will have same acidic strength as they have one nitro group attached to the phenolic ring.",
    "In the light of true above statements choose the most appropriate answer from the options given below:"),
  opts("Statement I is correct but Statement II is incorrect.",
       "Statement I is incorrect but Statement II is correct.",
       "Both Statement I and Statement II are correct.",
       "Both Statement I and Statement II are incorrect."),
  ["A"],
  p(r"<b>Statement I :</b> Due to the \(-I\), \(-M\) effect of the \(\mathrm{-NO_2}\) group a monosubstituted nitrophenol is more acidic than phenol.",
    r"<b>Statement II :</b> At the meta position only the \(-I\) effect of \(\mathrm{-NO_2}\) acts, but at the ortho and para positions both \(-I\) and \(-M\) effects are present."))

q(71, "Some Basic Concepts of Chemistry",
  p("Which one is not correct mathematical equation for Dalton's Law of partial pressure? Here p = total pressure of gaseous mixture"),
  opts(r"\(p_i = x_i p\), where \(p_i\) = partial pressure of \(i^{th}\) gas, \(x_i\) = mole fraction of \(i^{th}\) gas in gaseous mixture",
       r"\(p_i = x_i p_i^\circ\), where \(x_i\) = mole fraction of \(i^{th}\) gas in gaseous mixture, \(p_i^\circ\) = pressure of \(i^{th}\) gas in pure state",
       r"\(p = p_1 + p_2 + p_3\)",
       r"\(p = n_1\frac{RT}{V} + n_2\frac{RT}{V} + n_3\frac{RT}{V}\)"),
  ["B"],
  p("Not correct statement :",
    r"(1) \(p_i = x_i p\) is correct.",
    r"(2) \(p_i = x_i p_i^\circ\) is incorrect",
    r"(3) \(p = p_1 + p_2 + p_3\) is correct",
    r"(4) \(p = n_1\frac{RT}{V} + n_2\frac{RT}{V} + n_3\frac{RT}{V}\), i.e. \(p = p_1 + p_2 + p_3\), is correct"))

at(9)

q(72, "The p-Block Elements",
  p("Given below are two statements:",
    r"<b>Statement I:</b> The boiling points of the following hydrides of group 16 elements increases in the order - \(\mathrm{H_2O \lt H_2S \lt H_2Se \lt H_2Te}\).",
    "<b>Statement II:</b> The boiling points of these hydrides increase with increase in molar mass.",
    "In the light of the above statements, choose the most appropriate answer from the options given below:"),
  opts("Statement I is correct but Statement II is incorrect",
       "Statement I is incorrect but Statement II is correct",
       "Both Statement I and Statement II are correct",
       "Both Statement I and Statement II are incorrect"),
  ["D"],
  p("<b>Statement I :</b> Boiling point order of group 16 hydrides.",
    img(72, 9, (250, 480, 470, 640), "plot of boiling point of group 16 hydrides: H2O highest, then a fall to H2S, and a rise through H2Se to H2Te"),
    r"So the correct order is \(\mathrm{H_2S \lt H_2Se \lt H_2Te \lt H_2O}\)",
    r"<b>Statement II :</b> Boiling point increases with increase in molar mass but \(\mathrm{H_2O}\) has the highest boiling point due to hydrogen bonding."),
)

q(73, "Solutions",
  p("In one molal solution that contains 0.5 mole of a solute, there is"),
  opts("100 mL of solvent", "1000 g of solvent", "500 mL of solvent", "500 g of solvent"),
  ["D"],
  p(r"One molal solution \(\Rightarrow\) 1 mole of solute dissolved in 1 kg of solvent.",
    "so 0.5 mole of solute is dissolved in 0.5 kg of solvent."))

q(74, "The p-Block Elements",
  p("Choose correct statement:"),
  opts(r"Diamond is \(sp^3\) hybridised and graphite is \(sp^2\) hybridized.",
       "Both diamond and graphite are used as dry lubricants.",
       "Diamond and graphite have two dimensional network.",
       "Diamond is covalent and graphite is ionic."),
  ["A"],
  p("Correct statement",
    r"(1) Diamond \(\Rightarrow sp^3\) hybridised, Graphite \(\Rightarrow sp^2\) hybridised",
    "(2) Only graphite is used as dry lubricant",
    "(3) Diamond has a 3D network structure.",
    "(4) Both diamond and graphite are covalent"))

at(10)

q(75, "Some Basic Concepts of Chemistry",
  p(r"What mass of 95% pure \(\mathrm{CaCO_3}\) will be required to neutralise 50 mL of 0.5 M HCl solution according to the following reaction?",
    r"\(\mathrm{CaCO_{3(s)} + 2HCl_{(aq)} \rightarrow CaCl_{2(aq)} + CO_{2(g)} + 2H_2O_{(l)}}\)",
    "[Calculate upto second place of decimal point]"),
  opts("3.65 g", "9.50 g", "1.25 g", "1.32 g"),
  ["D"],
  p(r"Moles of HCl = \(0.5 \times 50\) = 25 millimole, so millimoles of \(\mathrm{CaCO_3}\) = \(\frac{25}{2}\)",
    r"Mass of pure \(\mathrm{CaCO_3}\) = \(\frac{25}{2} \times 100 \times 10^{-3} = \frac{2.5}{2}\) gram.",
    r"Let the mass of 95% pure \(\mathrm{CaCO_3}\) be x gram. So \(x \times \frac{95}{100} = \frac{2.5}{2}\)",
    r"\(x = \frac{2.63}{2} = 1.315\) gram \(\approx 1.32\) g"))

q(76, "Haloalkanes and Haloarenes",
  p("Which of the following is suitable to synthesize chlorobenzene?"),
  opts(img(76, 10, (205, 825, 267, 895), "benzene ring") + ", HCl",
       img(76, 10, (205, 905, 335, 985), "aniline, a benzene ring bearing NH2") + ", HCl, Heating",
       "Benzene, \\(\\mathrm{Cl_2}\\), anhydrous \\(\\mathrm{FeCl_3}\\)",
       r"Phenol, \(\mathrm{NaNO_2}\), HCl, CuCl"),
  ["C"],
  p(img(76, 10, (170, 1072, 500, 1200), "benzene reacting with Cl2 in the presence of anhydrous FeCl3 to give chlorobenzene")))

q(77, "Equilibrium",
  p(r"The pH of the solution containing 50 mL each of 0.10 M sodium acetate and 0.01 M acetic acid is [Given \(pK_a\) of \(\mathrm{CH_3COOH}\) = 4.57]"),
  opts("4.57", "2.57", "5.57", "3.57"),
  ["C"],
  p(r"\(\mathrm{CH_3COOH}\) (0.01 M, 50 mL) + \(\mathrm{CH_3COONa}\) (0.1 M, 50 mL) act as a buffer solution.",
    r"\(pH = pK_a + \log\frac{[\mathrm{CH_3COONa}]}{[\mathrm{CH_3COOH}]} = 4.57 + \log\left(\frac{0.1}{0.01}\right) = 4.57 + \log 10 = 4.57 + 1 = 5.57\)"))

at(11)

q(78, "Chemical Bonding and Molecular Structure",
  p("Which amongst the following is incorrect statement?"),
  opts(r"\(\mathrm{H_2^+}\) ion has one electron.",
       r"\(\mathrm{O_2^+}\) ion is diamagnetic.",
       r"The bond order of \(\mathrm{O_2^+}\), \(\mathrm{O_2}\), \(\mathrm{O_2^-}\) are 2.5, 2, 1.5 and 1, respectively.",
       r"\(\mathrm{C_2}\) molecule has four electrons in its two degenerate \(\pi\) molecular orbitals."),
  ["B"],
  p("Incorrect statement.",
    r"(i) \(\mathrm{H_2^+}\) ion has 1 electron",
    r"(ii) \(\mathrm{O_2^+}\) ion is paramagnetic",
    r"(iii) Species \(\mathrm{O_2^+}\), \(\mathrm{O_2}\), \(\mathrm{O_2^-}\), \(\mathrm{O_2^{2-}}\) have bond order 2.5, 2, 1.5, 1",
    r"(iv) Electronic configuration of \(\mathrm{C_2}\) is \((\sigma 1s)^2(\sigma^* 1s)^2(\sigma 2s)^2(\sigma^* 2s)^2(\pi 2p_x^2 = \pi 2p_y^2)\)"),
  note="The source prints the configuration of C2 with a pi*2s term where sigma*2s is meant; it is read as sigma*2s.")

q(79, "Biomolecules",
  p("Which statement regarding polymers is not correct?"),
  opts("Thermoplastic polymers are capable of repeatedly softening and hardening on heating and cooling respectively.",
       "Thermosetting polymers are reusable.",
       "Elastomers have polymer chains held together by weak intermolecular forces.",
       "Fibers posses high tensile strength."),
  ["B"],
  p("Thermosetting polymers are not reusable because on extensive heating they form cross linking."),
  note="Syllabus: Polymers (listed under Biomolecules in the NEET 2026 syllabus).")

q(80, "Aldehydes, Ketones and Carboxylic Acids",
  p("Match List-I with List-II.",
    "<table><tr><th>List-I (Products formed)</th><th>List-II (Reaction of carbonyl compound with)</th></tr>"
    "<tr><td>(a) Cyanohydrin</td><td>(i) \\(\\mathrm{NH_2OH}\\)</td></tr>"
    "<tr><td>(b) Acetal</td><td>(ii) \\(\\mathrm{RNH_2}\\)</td></tr>"
    "<tr><td>(c) Schiff's base</td><td>(iii) Alcohol</td></tr>"
    "<tr><td>(d) Oxime</td><td>(iv) HCN</td></tr></table>",
    "Choose the correct answer from the options given below:"),
  opts("(a)-(i), (b)-(iii), (c)-(ii), (d)-(iv)", "(a)-(iv), (b)-(iii), (c)-(ii), (d)-(i)",
       "(a)-(iii), (b)-(iv), (c)-(ii), (d)-(i)", "(a)-(ii), (b)-(iii), (c)-(iv), (d)-(i)"),
  ["B"],
  p(img(80, 12, (170, 120, 570, 500), "a carbonyl compound with HCN gives a cyanohydrin; with R-OH gives a hemiacetal and then with a second R-OH an acetal; with NH2-OH gives an oxime")))

at(12)

q(81, "Aldehydes, Ketones and Carboxylic Acids",
  p("Given below are two statements:",
    "<b>Statement I:</b> The boiling points of aldehydes and ketones are higher than hydrocarbons of comparable molecular masses because of weak molecular association in aldehydes and ketones due to dipole - dipole interactions.",
    "<b>Statement II:</b> The boiling points of aldehydes and ketones are lower than the alcohols of similar molecular masses due to the absence of H-bonding.",
    "In the light of the above statements, choose the most appropriate answer from the options given below:"),
  opts("Statement I is correct but Statement II is incorrect",
       "Statement I is incorrect but Statement II is correct",
       "Both Statement I and Statement II are correct",
       "Both Statement I and Statement II are incorrect"),
  ["C"],
  p("<b>Statement I :</b> Hydrocarbons are non polar, but aldehydes and ketones are polar due to the polar >C=O bond. Therefore dipole - dipole interaction is present.",
    "<b>Statement II :</b> Alcohols have H-bonding but aldehydes and ketones do not have H-bonding."))

q(82, "Chemical Kinetics",
  p("The given graph is a representation of kinetics of a reaction.",
    img(82, 12, (240, 1065, 440, 1212), "graph with y on the vertical axis and x on the horizontal axis showing a horizontal line labelled Constant temperature T"),
    "The y and x axes for zero and first order reactions, respectively are"),
  opts(r"zero order (y = rate and x = concentration), first order (y = \(t_{1/2}\) and x = concentration)",
       r"zero order (y = rate and x = concentration), first order (y = rate and x = \(t_{1/2}\))",
       r"zero order (y = concentration and x = time), first order (y = \(t_{1/2}\) and x = concentration)",
       "zero order (y = concentration and x = time), first order (y = rate constant and x = concentration)"),
  ["A"],
  p(img(82, 13, (170, 150, 345, 305), "graph with y against x showing a horizontal line"),
    r"For zero order, Rate = \(k[A]^0\)",
    r"For 1st order, \(t_{1/2} = \frac{\ln 2}{k}\)"))

at(13)

q(83, "Haloalkanes and Haloarenes",
  p("The incorrect statement regarding chirality is:"),
  opts("Enantiomers are superimposable mirror images on each other.",
       "A racemic mixture shows zero optical rotation.",
       r"\(S_N1\) reaction yields 1:1 mixture of both enantiomers.",
       r"The product obtained by \(S_N2\) reaction of haloalkane having chirality at the reactive site shows inversion of configuration."),
  ["A"],
  p("Enantiomers are not superimposable mirror images of each other."))

q(84, "Organic Chemistry: Some Basic Principles and Techniques",
  p("The Kjeldahl's method for the estimation of nitrogen can be used to estimate the amount of nitrogen in which one of the following compounds?"),
  opts(img(84, 13, (205, 745, 280, 865), "aniline, a benzene ring bearing NH2"),
       img(84, 13, (633, 795, 860, 865), "azobenzene, two benzene rings joined by N=N"),
       img(84, 13, (205, 875, 280, 1002), "nitrobenzene, a benzene ring bearing NO2"),
       img(84, 13, (633, 915, 705, 1000), "pyridine, a six-membered aromatic ring containing one nitrogen")),
  ["A"],
  p(r"\(\mathrm{-NO_2}\), diazo and pyridine cannot be converted into ammonium sulphate."))

q(85, "Electrochemistry",
  p(r"At 298 K, the standard electrode potentials of \(\mathrm{Cu^{2+}/Cu}\), \(\mathrm{Zn^{2+}/Zn}\), \(\mathrm{Fe^{2+}/Fe}\) and \(\mathrm{Ag^+/Ag}\) are 0.34 V, -0.76 V, -0.44 V and 0.80 V, respectively.",
    "On the basis of standard electrode potential, predict which of the following reaction can not occur?"),
  opts(r"\(\mathrm{FeSO_4(aq) + Zn(s) \rightarrow ZnSO_4(aq) + Fe(s)}\)",
       r"\(\mathrm{2CuSO_4(aq) + 2Ag(s) \rightarrow 2Cu(s) + Ag_2SO_4(aq)}\)",
       r"\(\mathrm{CuSO_4(aq) + Zn(s) \rightarrow ZnSO_4(aq) + Cu(s)}\)",
       r"\(\mathrm{CuSO_4(aq) + Fe(s) \rightarrow FeSO_4(aq) + Cu(s)}\)"),
  ["B"],
  p(r"\(E^0_{\mathrm{Cu^{2+}/Cu}} = 0.34\) V, \(E^0_{\mathrm{Zn^{2+}/Zn}} = -0.76\) V, \(E^0_{\mathrm{Fe^{2+}/Fe}} = -0.44\) V, \(E^0_{\mathrm{Ag^+/Ag}} = 0.80\) V",
    "Reaction which cannot occur:",
    r"(1) \(E^0_{cell} = -0.44 - (-0.76)\) = +ve, possible",
    r"(2) \(E^0_{cell} = 0.34 - (+0.80)\) = -ve, not possible",
    r"(3) \(E^0_{cell} = 0.34 - (-0.76)\) = +ve, possible",
    r"(4) \(E^0_{cell} = 0.34 - (-0.44)\) = +ve, possible"))

at(14)

q(86, "The d- and f-Block Elements",
  p("Match List-I with List-II.",
    "<table><tr><th>List-I (Ores)</th><th>List-II (Composition)</th></tr>"
    r"<tr><td>(a) Haematite</td><td>(i) \(\mathrm{Fe_3O_4}\)</td></tr>"
    r"<tr><td>(b) Magnetite</td><td>(ii) \(\mathrm{ZnCO_3}\)</td></tr>"
    r"<tr><td>(c) Calamine</td><td>(iii) \(\mathrm{Fe_2O_3}\)</td></tr>"
    r"<tr><td>(d) Kaolinite</td><td>(iv) \(\mathrm{[Al_2(OH)_4Si_2O_5]}\)</td></tr></table>",
    "Choose the correct answer from the options given below:"),
  opts("(a)-(iii), (b)-(i), (c)-(iv), (d)-(ii)", "(a)-(i), (b)-(iii), (c)-(ii), (d)-(iv)",
       "(a)-(i), (b)-(ii), (c)-(iii), (d)-(iv)", "(a)-(iii), (b)-(i), (c)-(ii), (d)-(iv)"),
  ["D"],
  p("<table><tr><th>List-I (Ores)</th><th>List-II (Composition)</th></tr>"
    r"<tr><td>(a) Haematite</td><td>\(\mathrm{Fe_2O_3}\)</td></tr>"
    r"<tr><td>(b) Magnetite</td><td>\(\mathrm{Fe_3O_4}\)</td></tr>"
    r"<tr><td>(c) Calamine</td><td>\(\mathrm{ZnCO_3}\)</td></tr>"
    r"<tr><td>(d) Kaolinite</td><td>\(\mathrm{[Al_2(OH)_4Si_2O_5]}\)</td></tr></table>"),
  note="Syllabus: General Principles and Processes of Isolation of Elements (metallurgy, not in the NEET 2026 syllabus); placed under The d- and f-Block Elements as the closest chapter.")

at(15)

q(87, "Aldehydes, Ketones and Carboxylic Acids",
  p("Which one of the following is not formed when acetone reacts with 2-pentanone in the presence of dilute NaOH followed by heating?"),
  opts(img(87, 15, (170, 200, 450, 295), "option 1: CH3-C(=CH...) enone with a CH3 branch on the carbon bearing a propyl chain, conjugated to a C=O that carries CH3"),
       img(87, 15, (600, 195, 830, 320), "option 2: enone in which a C(CH3)2 group is double bonded to a carbon bearing an ethyl group and an acetyl group"),
       img(87, 15, (170, 350, 400, 440), "option 3: CH3-C(=O)-CH=CH-CH3, pent-3-en-2-one"),
       img(87, 15, (600, 320, 880, 440), "option 4: a ketone with ethyl groups, C(=O) flanked by an ethyl group and a C(CH3)=C(Et)2 unit")),
  ["D"],
  p(img(87, 15, (170, 480, 520, 1290), "aldol condensation of 2-pentanone and acetone: acetone with 2-pentanone gives the products of options (1), (2) and (3) after loss of water"),
    img(87, 16, (170, 120, 520, 540), "aldol condensation of two acetone molecules to give mesityl-type enone, and the structure of option 4"),
    "Option (4) is the self condensation product of pentan-3-one."))

at(16)

q(88, "Alcohols, Phenols and Ethers",
  p("Given below are two statements:",
    r"<b>Statement I:</b> In Lucas test, primary, secondary and tertiary alcohols are distinguished on the basis of their reactivity with conc. \(\mathrm{HCl + ZnCl_2}\), known as Lucas Reagent.",
    "<b>Statement II:</b> Primary alcohols are most reactive and immediately produce turbidity at room temperature on reaction with Lucas Reagent.",
    "In the light of the above statements, choose the most appropriate answer from the options given below:"),
  opts("Statement I is correct but Statement II is incorrect",
       "Statement I is incorrect but Statement II is correct",
       "Both Statement I and Statement II are correct",
       "Both Statement I and Statement II are incorrect"),
  ["A"],
  p(r"Lucas reagent is conc. HCl + anhydrous \(\mathrm{ZnCl_2}\).",
    r"The reactivity order of alcohols towards Lucas reagent is \(3^\circ > 2^\circ > 1^\circ\)."))

q(89, "Structure of Atom",
  p(r"If radius of second Bohr orbit of the \(\mathrm{He^+}\) ion is 105.8 pm, what is the radius of third Bohr orbit of \(\mathrm{Li^{2+}}\) ion?"),
  opts("1.587 pm", r"158.7 \(\mathrm{\AA}\)", "158.7 pm", "15.87 pm"),
  ["C"],
  p(r"\(r = 0.529 \times \frac{n^2}{Z}\)",
    r"\((r_{\mathrm{He^+}})_{n=2} = 0.529 \times \frac{2^2}{2} = 0.529 \times 2 = 105.8\) pm",
    r"\((r_{\mathrm{Li^{2+}}})_{n=3} = 0.529 \times \frac{3^2}{3} = 1.587\) \(\mathrm{\AA}\) = 158.7 pm"))

at(17)

q(90, "Some Basic Concepts of Chemistry",
  p(r"A 10.0 L flask contains 64 g oxygen at \(27^\circ\)C. (Assume \(\mathrm{O_2}\) gas behaving ideally). The pressure inside the flask in bar is",
    r"(Given R = 0.0831 L bar \(\mathrm{K^{-1}\,mol^{-1}}\))"),
  opts("49.8", "4.9", "2.5", "498.6"),
  ["B"],
  p(r"\(PV = nRT\)",
    r"\(P \times 10 = \left(\frac{64}{32}\right) \times 0.0831 \times 300\)",
    r"\(P = 4.986\) bar"))

q(91, "Electrochemistry",
  p(r"Find the emf of the cell in which the following reaction takes place at 298 K",
    r"\(\mathrm{Ni(s) + 2Ag^+ (0.001\ M) \rightarrow Ni^{2+} (0.001\ M) + 2Ag(s)}\)",
    r"(Given that \(E^0_{cell} = 1.05\) V, \(\frac{2.303RT}{F} = 0.059\) at 298 K)"),
  opts("0.9615 V", "1.05 V", "1.0385 V", "1.385 V"),
  ["A"],
  p(r"\(E_{cell} = E^0_{cell} - \frac{0.059}{2}\log\frac{[\mathrm{Ni^{2+}}]}{[\mathrm{Ag^+}]^2}\)",
    r"\(= 1.05 - \frac{0.059}{2}\log\frac{10^{-3}}{(10^{-3})^2}\)",
    r"\(= 1.05 - \frac{0.059}{2}\log 10^3 = 1.05 - \frac{0.059}{2} \times 3\)",
    r"\(= 1.05 - 0.0885 = 0.9615\) V"),
  note="The source prints E0 cell as 10.5 V, which Resonance's working treats as a typing error for 1.05 V (no option fits 10.5 V); 1.05 V is used here. Answer (1).")

q(92, "Organic Chemistry: Some Basic Principles and Techniques",
  p("The correct IUPAC name of the following compound is:",
    img(92, 17, (170, 1120, 400, 1225), "skeletal structure of a six carbon chain with Cl on carbon 5, a methyl branch on carbon 4, OH on carbon 3 and Br at the end of a two carbon arm")),
  opts("1-bromo-4-methyl-5-chlorohexan-3-ol", "1-bromo-4-methyl-2-chlorohexan-4-ol",
       "1-bromo-5-chloro-4-methylhexan-3-ol", "6-bromo-2-methyl-4-chlorohexan-4-ol"),
  ["C"],
  p("1-Bromo-5-chloro-4-methylhexan-3-ol"))

at(18)

q(93, "The d- and f-Block Elements",
  p(r"In the neutral or faintly alkaline medium, \(\mathrm{KMnO_4}\) oxidises iodide into iodate. The change in oxidation state of manganese in this reaction is from"),
  opts(r"+7 to +3", r"+6 to +5", r"+7 to +4", r"+6 to +4"),
  ["C"],
  p("In neutral or faintly alkaline medium",
    r"\(\mathrm{\overset{+7}{Mn}O_4^- + I^- \longrightarrow \overset{+4}{Mn}O_2 + IO_3^-}\)",
    "Change in oxidation state of Mn is from +7 to +4"))

q(94, "Equilibrium",
  p(r"\(\mathrm{3O_2(g) \rightleftharpoons 2O_3(g)}\)",
    r"for the above reaction at 298 K, \(K_c\) is found to be \(3.0 \times 10^{-59}\). If the concentration of \(\mathrm{O_2}\) at equilibrium is 0.040 M then concentration of \(\mathrm{O_3}\) in M is"),
  opts(r"\(2.4 \times 10^{31}\)", r"\(1.2 \times 10^{21}\)", r"\(4.38 \times 10^{-32}\)", r"\(1.9 \times 10^{-63}\)"),
  ["C"],
  p(r"\(K_c = \frac{[\mathrm{O_3}]^2}{[\mathrm{O_2}]^3} = 3 \times 10^{-59}\)",
    r"\(\frac{[\mathrm{O_3}]^2}{(4 \times 10^{-2})^3} = 3 \times 10^{-59}\)",
    r"\([\mathrm{O_3}]^2 = 64 \times 3 \times 10^{-6} \times 10^{-59} = 192 \times 10^{-65} = 19.2 \times 10^{-64}\)",
    r"\([\mathrm{O_3}] = 4.38 \times 10^{-32}\) M"))

q(95, "Chemical Bonding and Molecular Structure",
  p(r"Copper crystallises in fcc unit cell with cell edge length of \(3.608 \times 10^{-8}\) cm. the density of copper is 8.92 g \(\mathrm{cm^{-3}}\). Calculate the atomic mass of copper."),
  opts("60 u", "65 u", "63.1 u", "31.55 u"),
  ["C"],
  p(r"fcc unit cell, \(Z = 4\)",
    r"\(d = \frac{Z \times M}{N_A \times \text{Volume}}\)",
    r"\(8.92 = \frac{4 \times M}{6.02 \times 10^{23} \times [3.608 \times 10^{-8}]^3}\)",
    r"\(8.92 = \frac{4 \times M}{6.02 \times 10^{23} \times 46.97 \times 10^{-24}}\)",
    r"\(M = 63.05\)"),
  note="Syllabus: Solid State (not in the NEET 2026 syllabus); placed under Chemical Bonding and Molecular Structure as the closest chapter.")

at(19)

q(96, "The p-Block Elements",
  p("The pollution due to oxides of sulphur gets enhanced due to the presence of:",
    "(a) particulate matter", "(b) ozone", "(c) hydrocarbons", "(d) hydrogen peroxide",
    "Choose the most appropriate answer from the options given below:"),
  opts("(b), (c) (d) only", "(a), (c), (d) only", "(a), (d) only", "(a), (b), (d) only"),
  ["D"],
  p(r"Particulate matter, \(\mathrm{O_3}\), \(\mathrm{H_2O_2}\) enhance the oxidation process.",
    r"(i) \(\mathrm{2SO_2(g) + O_2(g) \rightarrow 2SO_3(g)}\)",
    r"(ii) \(\mathrm{SO_2(g) + O_3(g) \rightarrow SO_3(g) + O_2(g)}\)",
    r"(iii) \(\mathrm{SO_2(g) + H_2O_2(l) \rightarrow H_2SO_4(aq)}\)"),
  note="Syllabus: Environmental Chemistry (not in the NEET 2026 syllabus); placed under The p-Block Elements as the closest chapter.")

q(97, "Amines",
  p("The product formed from the following reaction sequence is",
    img(97, 19, (170, 590, 525, 690), "benzonitrile C6H5-CN treated with (i) LiAlH4, H2O (ii) NaNO2 + HCl (iii) H2O")),
  opts(img(97, 19, (200, 695, 350, 765), "benzyl chloride, a benzene ring bearing CH2Cl"),
       img(97, 19, (633, 695, 790, 765), "benzyl alcohol, a benzene ring bearing CH2OH"),
       img(97, 19, (200, 775, 360, 890), "benzamide, a benzene ring bearing CONH2"),
       img(97, 19, (633, 805, 800, 880), "benzyldiazonium chloride, a benzene ring bearing CH2N2(+) Cl(-)")),
  ["B"],
  p(img(97, 19, (170, 950, 620, 1170), "benzonitrile reduced by LiAlH4 and water to benzylamine, which with NaNO2 and HCl gives benzyldiazonium chloride, which with water gives benzyl alcohol")))

q(98, "Hydrocarbons",
  p(r"Compound X on reaction with \(\mathrm{O_3}\) followed by Zn/\(\mathrm{H_2O}\) gives formaldehyde and 2-methyl propanal as products. The compound X is :"),
  opts("2-Methylbut-2-ene", "Pent-2-ene", "3-Methylbut-1-ene", "n-Methylbut-1-ene"),
  ["C"],
  p(img(98, 20, (170, 120, 460, 340), "3-methylbut-1-ene treated with O3 and then Zn/H2O gives formaldehyde and 2-methylpropanal")))

at(20)

q(99, "Chemical Kinetics",
  p(r"For a first order reaction A \(\rightarrow\) Product initial concentration A is 0.1 M, which becomes 0.001 M after 5 minutes. Rate constant for the reaction in \(\mathrm{min^{-1}}\) is"),
  opts("0.4606", "0.2303", "1.3818", "0.9212"),
  ["D"],
  p(r"First order reaction A \(\longrightarrow\) product, initially 0.1 M, after 5 min 0.001 M",
    r"\(k = \frac{2.303}{t}\log\frac{a}{a-x} = \frac{2.303}{5}\log\left(\frac{0.1}{0.001}\right) = \frac{2.303}{5}\log 10^2\)",
    r"\(= 0.4606 \times 2 = 0.9212\ \mathrm{min^{-1}}\)"))

q(100, "Coordination Compounds",
  p("The order of energy absorbed which is responsible for the colour of complexes",
    r"(A) \(\mathrm{[Ni(H_2O)_2(en)_2]^{2+}}\)", r"(B) \(\mathrm{[Ni(H_2O)_4(en)]^{2+}}\) and", r"(C) \(\mathrm{[Ni(en)_3]^{2+}}\)", "is"),
  opts("(C) > (A) > (B)", "(B) > (A) > (C)", "(A) > (B) > (C)", "(C) > (B) > (A)"),
  ["A"],
  p("Order of absorbed energy.",
    "Strong field ligands cause more splitting, so the complex absorbs high energy. Order of splitting:",
    r"\(\mathrm{[Ni(en)_3]^{2+} > [Ni(H_2O)_2(en)_2]^{2+} > [Ni(H_2O)_4(en)]^{2+}}\)",
    "So the order of absorbed energy is (C) > (A) > (B)"),
  note="The source's working prints the splitting order as (C) > (B) > (A) but concludes (C) > (A) > (B); en is a stronger field ligand than water, so more en gives larger splitting, i.e. (C) > (A) > (B). The working is corrected to match the answer (1).")

paper.save()
