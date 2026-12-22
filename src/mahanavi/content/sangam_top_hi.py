"""Divine Mantra Sangam, 7 days of weekday mantra Shorts built from the channel's YouTube "Top searches" and the weekday
titles that work for Hindi bhakti channels ("... के दिन जरूर सुनें"), 23 to 29 Dec 2026 (owner 2026-12-22).

One complete, well-known mantra or shloka a day. Sanskrit is the standard published text; the Hindi and English meanings are plain
renderings written for this channel and need the owner's proofreading. No numbering, no subscribe line (SUBS present), positive wording only.
Order is Wed 23 Dec .. Tue 29 Dec, so day index 0 is Wednesday.
"""
from __future__ import annotations

# (Devanagari text, Hindi meaning)
VERSES: list[tuple[str, str]] = [
    ("वक्रतुण्ड महाकाय सूर्यकोटिसमप्रभ ।\nनिर्विघ्नं कुरु मे देव सर्वकार्येषु सर्वदा ॥",
     "हे वक्रतुण्ड, विशाल शरीर वाले, करोड़ों सूर्यों के समान तेजस्वी देव, मेरे सभी कार्य सदा बिना विघ्न के पूरे कीजिए।"),
    ("शान्ताकारं भुजगशयनं पद्मनाभं सुरेशं ।\nविश्वाधारं गगनसदृशं मेघवर्णं शुभाङ्गम् ।\n"
     "लक्ष्मीकान्तं कमलनयनं योगिहृद्ध्यानगम्यम् ।\nवन्दे विष्णुं भवभयहरं सर्वलोकैकनाथम् ॥",
     "जिनका रूप शांत है, जो शेषनाग पर शयन करते हैं, जो सारे संसार के आधार हैं, उन लक्ष्मीपति, कमलनयन, सब लोकों के एकमात्र स्वामी भगवान विष्णु को मैं प्रणाम करता हूँ।"),
    ("सर्वमङ्गलमाङ्गल्ये शिवे सर्वार्थसाधिके ।\nशरण्ये त्र्यम्बके गौरि नारायणि नमोऽस्तु ते ॥",
     "हे नारायणी, आप सब मंगलों में मंगल रूप, कल्याण करने वाली, सब कार्य सिद्ध करने वाली, शरण देने वाली, तीन नेत्रों वाली गौरी हैं। आपको नमस्कार है।"),
    ("ॐ त्र्यम्बकं यजामहे सुगन्धिं पुष्टिवर्धनम् ।\nउर्वारुकमिव बन्धनान्मृत्योर्मुक्षीय माऽमृतात् ॥",
     "हम तीन नेत्रों वाले शिव की उपासना करते हैं, जो सुगंध और पुष्टि देने वाले हैं। जैसे पका फल बेल से अपने आप छूट जाता है, वैसे ही हम मृत्यु के बंधन से मुक्त हों और अमृत से दूर न हों।"),
    ("ॐ भूर्भुवः स्वः । तत्सवितुर्वरेण्यं ।\nभर्गो देवस्य धीमहि ।\nधियो यो नः प्रचोदयात् ॥",
     "हम उन सविता देव के श्रेष्ठ तेज का ध्यान करते हैं, जो हमारी बुद्धि को सही मार्ग पर प्रेरित करें।"),
    ("नागेन्द्रहाराय त्रिलोचनाय भस्माङ्गरागाय महेश्वराय ।\nनित्याय शुद्धाय दिगम्बराय तस्मै न काराय नमः शिवाय ॥",
     "जिनके गले में नागराज का हार है, जो तीन नेत्रों वाले हैं, जिनके अंगों पर भस्म है, जो महेश्वर, नित्य, शुद्ध और दिगम्बर हैं, उन 'न' अक्षर रूप शिव को नमस्कार है।"),
    ("हरे कृष्ण हरे कृष्ण कृष्ण कृष्ण हरे हरे ।\nहरे राम हरे राम राम राम हरे हरे ॥",
     "यह महामंत्र भगवान कृष्ण और श्रीराम के नामों का जाप है। इसे शांत मन से, प्रेम के साथ दोहराने की परंपरा है।"),
]
MEANING_EN: list[str] = [
    "O Lord with the curved trunk and mighty form, radiant as a million suns, please keep all my work free of obstacles, always.",
    "I bow to Vishnu, the peaceful one who rests on the serpent, the support of the universe, lord of Lakshmi, lotus-eyed, the one sole master of all worlds.",
    "Salutations to you, Narayani: the auspicious one in all that is auspicious, fulfiller of every purpose, the three-eyed Gauri, refuge of all.",
    "We worship the three-eyed Shiva, fragrant and nourishing. As a ripe fruit slips free from its vine, may we be freed from the bonds of death and never from immortality.",
    "We meditate on the radiant light of the divine Savitar. May it inspire and guide our minds.",
    "Salutations to Shiva, who wears the king of serpents as a garland, the three-eyed, ash-smeared Maheshwara, eternal, pure and sky-clad: the syllable Na.",
    "The Maha Mantra, a chant of the names of Krishna and Rama, repeated calmly and with love.",
]
HEADS: list[str] = ["गणेश मंत्र", "विष्णु मंत्र", "माँ दुर्गा मंत्र", "महामृत्युंजय मंत्र", "गायत्री मंत्र", "शिव पंचाक्षर स्तोत्र", "हरे कृष्ण महामंत्र"]
SUBS: list[str] = [f"{d} के दिन जरूर सुनें" for d in ("बुधवार", "गुरुवार", "शुक्रवार", "शनिवार", "रविवार", "सोमवार", "मंगलवार")]
GODS: list[str] = ["ganesha", "vishnu", "durga", "shiva", "surya", "shiva", "krishna"]   # background pictures for each day

# Title tail: the exact wording of the channel's YouTube Top searches (and the Hindi weekday phrase above).
TITLES: list[str] = [
    "बुधवार के दिन जरूर सुनें | गणेश मंत्र | Divine Mantras and Slokas #Shorts",
    "गुरुवार के दिन जरूर सुनें | विष्णु मंत्र | Peaceful Mantra Chanting #Shorts",
    "शुक्रवार के दिन जरूर सुनें | माँ दुर्गा मंत्र | Bhakti Mantras India #Shorts",
    "शनिवार के दिन जरूर सुनें | महामृत्युंजय मंत्र | Divine Protection Mantra #Shorts",
    "रविवार के दिन जरूर सुनें | गायत्री मंत्र | Gayatri Mantra Vedic Chant #Shorts",
    "सोमवार के दिन जरूर सुनें | शिव पंचाक्षर स्तोत्र | Shiva Stotras and Mantras #Shorts",
    "मंगलवार के दिन जरूर सुनें | हरे कृष्ण महामंत्र | Divine Hare Krishna Mahamantra #Shorts",
]
TITLES_EN: list[str] = [
    "Ganesh Mantra for Wednesday | Divine Mantras and Slokas",
    "Vishnu Shantakaram Mantra | Peaceful Mantra Chanting",
    "Durga Mantra for Friday | Bhakti Mantras India",
    "Maha Mrityunjaya Mantra | Divine Protection Mantra",
    "Gayatri Mantra | Vedic Chant with Meaning",
    "Shiva Panchakshara Stotram | Shiva Stotras and Mantras",
    "Hare Krishna Mahamantra | Divine Hare Krishna Chant",
]
# Extra search words per day for the description (plain words people type).
SEARCH: list[str] = [
    "ganesh mantra, vakratunda mahakaya, ganpati mantra, budhwar ganesh mantra, divine mantras and slokas",
    "shantakaram bhujagashayanam, vishnu mantra, vishnu sahasranamam, peaceful mantra chanting, guruvar vishnu mantra",
    "sarva mangala mangalye, durga mantra, devi mantra, bhakti mantras india, shukravar durga mantra",
    "maha mrityunjaya mantra, divine protection mantra, shiv mantra, shaniwar mantra, sanskrit shloka chanting",
    "gayatri mantra, gayatri mantra vedic chant, om bhur bhuva swaha, ravivar surya mantra, sanskrit shloka chanting",
    "shiva panchakshara stotram, nagendraharaya, shiva stotras and mantras, om namah shivaya, somvar shiv mantra",
    "hare krishna hare rama, hare krishna mahamantra, divine hare krishna mahamantra, divine bhajans of lord krishna, krishna mantra",
]


def count() -> int:
    return len(VERSES)
