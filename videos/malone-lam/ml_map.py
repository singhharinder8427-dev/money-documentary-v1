"""The locked rough world map outlines (from videos/jho-low/jl_props.py, stylised, not to scale), kept here so this video does not import that whole file."""
LAND = (   # rough continent blobs on a 1920x1080 equirectangular-ish layout (stylised, not to scale)
    [(150, 220), (420, 160), (620, 230), (560, 380), (470, 470), (380, 520), (300, 430), (200, 360)],   # North America
    [(470, 560), (590, 600), (640, 720), (560, 900), (500, 920), (470, 760)],                         # South America
    [(860, 200), (1060, 170), (1080, 300), (980, 340), (880, 320)],                                      # Europe
    [(880, 380), (1080, 370), (1140, 520), (1060, 760), (980, 800), (900, 600), (860, 460)],             # Africa
    [(1080, 170), (1600, 150), (1760, 260), (1660, 420), (1520, 500), (1420, 560), (1300, 520), (1180, 440), (1090, 330)],   # Asia
    [(1180, 380), (1260, 400), (1250, 470), (1200, 470)],                                                # Arabia
    [(1290, 430), (1400, 440), (1350, 580)],                                                             # India
    [(1380, 560), (1480, 600), (1560, 620), (1500, 650), (1400, 610)],                                   # SE Asia islands
    [(1560, 720), (1720, 700), (1780, 820), (1660, 880), (1560, 820)],                                   # Australia
)
CITY = {'singapore': (1424, 566), 'texas': (372, 440), 'los_angeles': (262, 392), 'miami': (505, 452), 'new_york': (520, 330)}
