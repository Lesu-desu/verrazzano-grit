"""
Portfolio data for Verrazzano & Grit.

EXACT MEDIA MAPPING
-------------------
All images and videos live in  static/portfolio/

Photos:
- 1.jpg to 6.jpg    -> Mainstreet Capital (Corporate Office Fit-Out)
- 7.jpg to 12.jpg   -> Shoe Store (Retail Fit-Out Boutique)
- 13.jpg to 18.jpg  -> Security Surveillance Room (24/7 Operations)   (19.jpg and 20.jpg were deleted)
- 21.jpg to 24.jpg  -> Residential House (Life Camp, Abuja)
- 25.jpg            -> Luxury Kitchen & Joinery Fit-Out (Ikoyi, Lagos)
- 26.jpg            -> Commercial Reception & Lobby Outfitting (VI, Lagos)
- 27.jpg            -> Contemporary Villa Living Fit-Out (Maitama, Abuja)
- 28.jpg            -> Executive Boardroom Turnkey Fit-Out (Abuja)
- 29.jpg to 32.jpg  -> Lekki Residence
- 34.jpg to 41.jpg  -> Bolt HQ                                         (33.jpg is not used)

Profile photos (added from the Nov 2026 company profile): vg-*.jpg
- Each vg-*.jpg name describes the photo. They are listed per project in PROJECTS below.

Videos:
- mainstreet.mp4    -> Mainstreet Capital
- tour.mp4          -> Residential House & Featured Site Walkthrough
- security.mp4      -> Security Surveillance Room
- Projects without a video (Shoe Store, Lekki Residence, Bolt HQ) simply use "videos": []
  and show no film link or film card.
- A video listed below but missing from static/media/ is skipped automatically, so the
  Films section only ever shows the videos you really have.
"""

IMAGE_URL = "/static/media/"     # URL path of the media folder
MEDIA_DIR = "media"              # folder under static/


import os

_STATIC_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "static", MEDIA_DIR)


def _video_exists(name):
    """Local video files must exist in static/<MEDIA_DIR>/ to be shown.
    Full URLs (http/https or a leading /) are trusted as they are."""
    if name.startswith(("/", "http://", "https://")):
        return True
    return os.path.isfile(os.path.join(_STATIC_DIR, name))


GROUPS = [
    "Office & Institutional",
    "Retail & Hospitality",
    "Residential",
    "Technical",
    "Civil & Structural",
    "Furniture & Joinery",
]

# Page-wide hero & closing CTA background images
HERO_IMAGE = "1.jpg"      # Mainstreet Capital flagship photo
CTA_IMAGE = "26.jpg"     # Commercial reception outfitting photo

# Walkthrough video section on the portfolio page
WALKTHROUGH = {
    "youtube": "",
    "file": "tour.mp4",        # Video file inside static/portfolio/
    "poster": "21.jpg",        # Still preview image before clicking play
    "label": "Featured Walkthrough",
}

# ---------------------------------------------------------------
# HOME PAGE: the scroll gallery in the "Selected work" section.
# Order here is the order on the page. Add or remove lines freely;
# the slide count and the "01 / 06" counter follow automatically.
# Images live in static/media/ (same folder as the portfolio photos).
# ---------------------------------------------------------------
HOME_GALLERY = [
    # EDIT the category and title of each line so they describe the photo.
    {"image": "42.jpg", "category": "INTERIOR DESIGN",        "title": "Interior Spaces"},
    {"image": "43.jpg", "category": "INTERIOR CONSTRUCTION AND FIT-OUT", "title": "Workplace Fit-out"},
    {"image": "44.jpg", "category": "INTERIOR DESIGN",        "title": "Residential Interiors"},
    {"image": "45.jpg", "category": "BESPOKE FURNITURE",   "title": "Bespoke Joinery"},
    {"image": "46.jpg", "category": "INTERIOR CONSTRUCTION AND FIT-OUT", "title": "Finished Spaces"},
    {"image": "30.jpg", "category": "INTERIOR DESIGN",        "title": "Lekki Residence"},
    # From the company profile
    {"image": "vg-bolt-lounge.jpg",        "category": "INTERIOR CONSTRUCTION AND FIT-OUT", "title": "Reception and Lounge, Bolt Lagos Office"},
    {"image": "vg-civil-earthworks.jpg",   "category": "BUILDING, CIVIL AND RENOVATION WORKS", "title": "Earthworks on a Lagos Construction Site"},
    {"image": "vg-parastatal-office.jpg",  "category": "INTERIOR CONSTRUCTION AND FIT-OUT", "title": "Federal Government Parastatal, Abuja"},
]

# ---------------------------------------------------------------
# HOME PAGE: client marquee under the gallery ("who we worked for").
# EDIT: add every client you are happy to name. The strip repeats
# the names automatically, so even a short list fills the width.
# ---------------------------------------------------------------
CLIENTS = [
    "Bolt",
    "Moniepoint",
    "PricewaterhouseCoopers",
    "Mainstreet Capital",
    "TigerLogic Africa",
    "CraigWal PetroShore",
    "Government of Nigeria Projects",   # government clients are deliberately not named
    "FCT Administration",
    "VIO",
    "All Things Contracting",
    "Nigerstar 7",
    "Ibile Holdings",
    "Infinera Agribusiness",
    "Quanteq Technology",
    "One Kobo Technologies",
    "YF Construction",
    "Serplat",
    "Zephyr Training Center",
    "Athena Centre",
    "Meed Networks",
    "Whanedoe",
    "Kitchen Muse",
    "Kids and Bibs",
    "Private Homes",
    "Private Shops",
]

PROJECTS = [
    {
        "name": "Mainstreet Capital",
        "category": "Corporate Fit-Out & Furnishing",
        "group": "Office & Institutional",
        "location": "Central Business District, Abuja · 2025",
        "images": [f"{i}.jpg" for i in range(1, 7)],
        "videos": ["mainstreet.mp4"],
        "desc": "Building and fit-out of the Abuja office, 6th Floor, Sterling Plaza, with bespoke executive desks, boardroom furniture and custom workstations.",
        "featured": True,
    },
    {
        "name": "Shoe Store",
        "category": "Retail Fit-Out",
        "group": "Retail & Hospitality",
        "location": "Jahi, Abuja",
        "images": [f"{i}.jpg" for i in range(7, 13)],
        "videos": [],  # no video; to add one later: ["shoestore.mp4"]
        "desc": "Custom retail display units, modular shelving systems, integrated display lighting, and customer seating for a luxury footwear boutique.",
    },
    {
        "name": "Security Surveillance Room",
        "category": "Technical Outfitting",
        "group": "Technical",
        "location": "Abuja, FCT",
        "images": [f"{i}.jpg" for i in range(13, 19)],
        "videos": ["security.mp4"],
        "desc": "Ergonomic control room workstations, specialized equipment housing, monitoring consoles, and cable management for 24/7 operations.",
    },
    {
        "name": "Residential House",
        "category": "Residential Fit-Out & Joinery",
        "group": "Residential",
        "location": "Life Camp, Abuja",
        "images": [f"{i}.jpg" for i in range(21, 25)],
        "videos": ["tour.mp4"],
        "desc": "Full turnkey residential interior outfitting, bespoke cabinetry, customized bedroom suites, and architectural woodwork.",
    },
    {
        "name": "Lekki Residence",
        "category": "Residential Fit-Out & Joinery",
        "group": "Residential",
        "location": "Lekki, Lagos",
        "images": [f"{i}.jpg" for i in range(29, 33)],
        "videos": [],
        "desc": "Residential interior fit-out with custom joinery and furnishing.",   # EDIT: describe the actual work
    },
    {
        "name": "Bolt HQ",
        "category": "Corporate Fit-Out & Furnishing",
        "group": "Office & Institutional",
        "location": "Lagos",
        "images": [f"{i}.jpg" for i in range(34, 42)],
        "videos": [],
        "desc": "Corporate office fit-out and furnishing for Bolt App Support Nigeria, Lagos.",
    },
    # ---------------- FROM THE NOV 2026 COMPANY PROFILE ----------------
    {
        "name": "Bolt Lagos Office, The Post Square",
        "category": "Corporate Fit-Out & Furnishing",
        "group": "Office & Institutional",
        "location": "Victoria Island, Lagos · 2023",
        "images": ["vg-bolt-post-square.jpg", "vg-bolt-lounge.jpg", "vg-glass-bolt-corridor.jpg", "vg-glass-bolt-door.jpg"],
        "videos": [],
        "desc": "Building and fit-out of a 362 sqm Lagos office for Bolt App Support Nigeria, with framed 10 mm tempered glass partitions and integrated doors.",
    },
    {
        "name": "Bolt Main Office, Lekki",
        "category": "Design, Furnishing & Fit-Out",
        "group": "Office & Institutional",
        "location": "Lekki, Lagos · 2026",
        "images": ["vg-bolt-lekki-office.jpg"],
        "videos": [],
        "desc": "Set-up of the new Lagos main office for Bolt App Support Nigeria: design, furnishing, acoustic ceiling and partitions.",
    },
    {
        "name": "Bolt Driver Engagement Centre",
        "category": "Workplace Fit-Out",
        "group": "Office & Institutional",
        "location": "Lekki, Lagos",
        "images": ["vg-bolt-driver-reception.jpg", "vg-bolt-driver-waiting.jpg"],
        "videos": [],
        "desc": "Reception, waiting area, workstations and glazed offices for Bolt's driver hub.",
    },
    {
        "name": "VIO Driver Training Centre",
        "category": "Public Sector Training Facility",
        "group": "Office & Institutional",
        "location": "Lugbe, Abuja",
        "images": ["vg-vio-training-1.jpg", "vg-vio-training-2.jpg"],
        "videos": [],
        "desc": "Training room furniture, workstations and offices for a public sector training facility.",
    },
    {
        "name": "Federal Government Parastatal",
        "category": "Executive Offices & Conference Room",
        "group": "Office & Institutional",
        "location": "Abuja",
        "images": ["vg-parastatal-office.jpg", "vg-parastatal-conference.jpg", "vg-parastatal-executive.jpg"],
        "videos": [],
        "desc": "Executive offices, conference room and open office furniture with feature ceilings and lighting.",
    },
    {
        "name": "Conference and Meeting Rooms",
        "category": "Corporate Interiors",
        "group": "Office & Institutional",
        "location": "",
        "images": ["vg-conference-1.jpg", "vg-conference-2.jpg"],
        "videos": [],
        "desc": "Boardroom tables, seating, acoustic wall finishes and linear lighting for corporate clients.",
    },
    {
        "name": "Open Plan Workstations",
        "category": "Corporate Interiors",
        "group": "Office & Institutional",
        "location": "",
        "images": ["vg-openplan-1.jpg", "vg-openplan-2.jpg"],
        "videos": [],
        "desc": "Benching workstations and general work areas designed for density, cable management and collaboration.",
    },
    {
        "name": "Staff Lounges and Cafeterias",
        "category": "Kitchenette Joinery & Seating",
        "group": "Office & Institutional",
        "location": "",
        "images": ["vg-staff-kitchen.jpg", "vg-furn-cafeteria.jpg"],
        "videos": [],
        "desc": "Kitchenette joinery, cafeteria seating and breakout spaces.",
    },
    {
        "name": "Glass Partitions: PwC and Ibile Holdings",
        "category": "Partitioning & Glazing",
        "group": "Office & Institutional",
        "location": "Victoria Island, Lagos",
        "images": ["vg-glass-pwc.jpg", "vg-glass-ibile.jpg"],
        "videos": [],
        "desc": "Frosted glass partitions for PwC, Victoria Island, and glass and board partitions for Ibile Holdings.",
    },
    {
        "name": "Tech Hub and School Interiors",
        "category": "Learning Spaces",
        "group": "Office & Institutional",
        "location": "",
        "images": ["vg-techhub.jpg", "vg-school-nook.jpg"],
        "videos": [],
        "desc": "Collaborative workspaces, reading nooks, shelving and school furniture.",
    },
    {
        "name": "Shop Design and Interiors",
        "category": "Retail Fit-Out",
        "group": "Retail & Hospitality",
        "location": "",
        "images": ["vg-shop-1.jpg", "vg-shop-2.jpg"],
        "videos": [],
        "desc": "Retail and pastry shop interiors including counters, display joinery and finishes.",
    },
    {
        "name": "Residential Kitchens and Wardrobes",
        "category": "Bespoke Joinery",
        "group": "Residential",
        "location": "",
        "images": ["vg-kitchen-residential.jpg", "vg-wardrobe-residential.jpg"],
        "videos": [],
        "desc": "Fitted kitchens, closets, shelving and drawers for private residences.",
    },
    {
        "name": "Interior Design and Decoration",
        "category": "Interior Design",
        "group": "Residential",
        "location": "",
        "images": ["vg-interior-living.jpg", "vg-interior-boardroom.jpg"],
        "videos": [],
        "desc": "Complete living spaces and work areas designed, furnished and finished by our team.",
    },
    {
        "name": "Civil and Structural Works",
        "category": "Building, Civil & Renovation Works",
        "group": "Civil & Structural",
        "location": "Nigeria",
        "images": ["vg-civil-excavator.jpg", "vg-civil-earthworks.jpg", "vg-civil-site-prep.jpg",
                   "vg-civil-concrete-plant.jpg", "vg-civil-drainage.jpg", "vg-civil-asphalt.jpg"],
        "videos": [],
        "desc": "Site clearance, excavation and earthworks, concrete, drainage, kerbs and asphalt surfacing, executed to approved engineering drawings with every stage inspected before the next begins.",
    },
    {
        "name": "Production Workshop",
        "category": "Bespoke Furniture Design & Manufacture",
        "group": "Furniture & Joinery",
        "location": "",
        "images": ["vg-workshop-cad.jpg", "vg-workshop-preassembly.jpg", "vg-workshop-installation.jpg"],
        "videos": [],
        "desc": "Concept and technical drawings in CAD, precision cutting on CAM machinery, pre-assembly and inspection at the workshop, then delivery and installation by our own crews.",
    },
    {
        "name": "Bespoke Furniture Range",
        "concept": True,   # product renders from the company profile, not photographs of installed work
        "category": "Bespoke Furniture Design & Manufacture",
        "group": "Furniture & Joinery",
        "location": "",
        "images": ["vg-furn-office.jpg", "vg-furn-auditorium.jpg", "vg-furn-school.jpg", "vg-furn-laboratory.jpg", "vg-furn-hotel-home.jpg"],
        "videos": [],
        "desc": "Office, auditorium, school, laboratory, hotel and home furniture, designed to the client's space, brand and use, then produced in our workshop.",
    },
    {
        "name": "Executive Boardroom Fit-Out",
        "concept": True,   # AI-generated visualisation, shown in its own section
        "category": "Interior Construction & Fit-Out",
        "group": "Office & Institutional",
        "location": "Central Business District, Abuja",
        "images": ["28.jpg"],
        "videos": [],
        "desc": "Turnkey post-shell commercial outfitting: acoustic fluted wall paneling, architectural recessed linear lighting, and custom conference table joinery.",
    },
    {
        "name": "Luxury Kitchen & Joinery Installation",
        "concept": True,   # AI-generated visualisation, shown in its own section
        "category": "Bespoke Joinery & Fit-Out",
        "group": "Residential",
        "location": "Ikoyi, Lagos",
        "images": ["25.jpg"],
        "videos": [],
        "desc": "Full interior finishing and cabinetry outfitting, featuring dark fluted timber joinery, waterfall marble island, and precision appliance integration.",
    },
    {
        "name": "Commercial Reception & Lobby Outfitting",
        "concept": True,   # AI-generated visualisation, shown in its own section
        "category": "Interior Construction & Fit-Out",
        "group": "Office & Institutional",
        "location": "Victoria Island, Lagos",
        "images": ["26.jpg"],
        "videos": [],
        "desc": "Comprehensive turnkey lobby finishing: curved fluted reception counter, acoustic wood baffle ceiling, and architectural terrazzo flooring installation.",
    },
    {
        "name": "Contemporary Villa Living Fit-Out",
        "concept": True,   # AI-generated visualisation, shown in its own section
        "category": "Interior Finishing & Outfitting",
        "group": "Residential",
        "location": "Maitama, Abuja",
        "images": ["27.jpg"],
        "videos": [],
        "desc": "Post-shell interior outfitting including floating architectural credenza, custom timber wall cladding, and indirect cove lighting systems.",
    },
]


# ---------------------------------------------------------------
# PORTFOLIO PAGE: "Key contracts" and "Case studies" (Nov 2026 company profile).
# The government clients are deliberately NOT named; they appear as
# "Government of Nigeria Project". Do not add their names back.
# ---------------------------------------------------------------
KEY_CONTRACTS = [
    {"client": "TigerLogic Africa", "where": "Victoria Island, Lagos", "year": "2026",
     "title": "Interior Fit-out Works, 4th Floor, The Post Square"},
    {"client": "Government of Nigeria Project", "where": "Lafia, Nasarawa State", "year": "2024",
     "title": "Construction of Two Blocks of Two Classrooms with Office, Store, Furnishing and Solar Power"},
    {"client": "Government of Nigeria Project", "where": "Kwara State", "year": "2023",
     "title": "Construction and Installation of Small Milk Processing Plants for Cluster Dairy Farmers"},
    {"client": "Mainstreet Capital", "where": "Central Business District, Abuja", "year": "2025",
     "title": "Building and Fit-out of Abuja Office, 6th Floor, Sterling Plaza"},
    {"client": "CraigWal PetroShore", "where": "Victoria Island, Lagos", "year": "2026",
     "title": "Office Furnishing and Fit-out, Frameless Glass Partitions and Wall Cladding"},
    {"client": "Bolt App Support Nigeria", "where": "Victoria Island, Lagos", "year": "2023",
     "title": "Building and Fit-out of 362 sqm Lagos Office, The Post Square"},
    {"client": "Bolt App Support Nigeria", "where": "Lekki, Lagos", "year": "2026",
     "title": "Set-up of New Lagos Main Office: Design, Furnishing, Acoustic Ceiling and Partitions"},
]

CASE_STUDIES = [
    {"client": "Government of Nigeria Project", "where": "Lafia, Nasarawa State", "year": "2024",
     "title": "New Classroom Blocks for Public Schools",
     "brief": "Construct two blocks of two classrooms, each with an office and store, at two schools in Lafia.",
     "scope": "Complete building construction, furnishing and installation of solar power at both schools, under a fixed-price contract with a 24-week completion period.",
     "why": "Awarded by a Federal Government tenders board, demonstrating our capability in public-sector educational infrastructure and renewable power."},
    {"client": "Government of Nigeria Project", "where": "Kwara State", "year": "2023",
     "title": "Small Milk Processing Plants for Cluster Dairy Farmers",
     "brief": "Construct and install small-scale milk processing plants to support cluster dairy farmers in Kwara State.",
     "scope": "Construction and installation works executed in strict compliance with the BOQ, under a fixed-price contract with an 18-week completion period.",
     "why": "Awarded by a Ministerial Tenders Board, demonstrating capability in agro-industrial facilities and equipment installation."},
    {"client": "TigerLogic Africa", "where": "The Post Square, Victoria Island, Lagos", "year": "2026",
     "title": "Interior Fit-out of a Corporate Office Floor",
     "brief": "Deliver a complete interior fit-out of the client's 4th floor office within a tight programme.",
     "scope": "Turnkey fit-out under a fixed lump-sum contract, on an 8-week programme with a 12-month defects liability period.",
     "why": "Awarded after technical and commercial evaluation, demonstrating our standing with multinational technology clients."},
]


def get_projects():
    """Returns projects with fully resolved media URLs."""
    out = []
    for i, p in enumerate(PROJECTS):
        item = dict(p)
        item["id"] = i
        photo_urls = [
            IMAGE_URL + img if not img.startswith(("/", "http://", "https://")) else img
            for img in p.get("images", [])
        ]
        video_urls = [
            IMAGE_URL + vid if not vid.startswith(("/", "http://", "https://")) else vid
            for vid in p.get("videos", [])
            if _video_exists(vid)          # a video file that is not there is simply not shown
        ]
        item["images"] = photo_urls
        item["videos"] = video_urls
        item["media"] = (
            [{"src": s, "type": "image"} for s in photo_urls]
            + [{"src": s, "type": "video"} for s in video_urls]
        )
        out.append(item)
    return out


def get_walkthrough():
    """Returns the featured walkthrough metadata."""
    w = dict(WALKTHROUGH)
    poster = w.get("poster", "")
    if poster and not poster.startswith(("/", "http://", "https://")):
        w["poster_url"] = IMAGE_URL + poster
    else:
        w["poster_url"] = poster

    video_file = w.get("file", "")
    if video_file and not _video_exists(video_file):
        video_file = ""                    # walkthrough file missing: hide the walkthrough card
    if video_file and not video_file.startswith(("/", "http://", "https://")):
        w["file"] = IMAGE_URL + video_file
    else:
        w["file"] = video_file

    w["ready"] = bool(w.get("youtube") or w.get("file"))
    return w


def get_media():
    """Returns site-wide media like hero and CTA backgrounds."""
    hero = HERO_IMAGE
    if hero and not hero.startswith(("/", "http://", "https://")):
        hero = IMAGE_URL + hero
    cta = CTA_IMAGE
    if cta and not cta.startswith(("/", "http://", "https://")):
        cta = IMAGE_URL + cta
    return {"hero": hero, "cta": cta}


def get_home_gallery():
    """Home page gallery slides with resolved image URLs."""
    out = []
    for item in HOME_GALLERY:
        img = item["image"]
        if not img.startswith(("/", "http://", "https://")):
            img = IMAGE_URL + img
        out.append({"src": img, "category": item["category"], "title": item["title"]})
    return out


def get_clients():
    """Client names for the home page marquee."""
    return [c for c in CLIENTS if c and c.strip()]