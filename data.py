users = {}  # Simple user storage: username: password

species_data = {
    "Chelonia mydas": {
        "common_name": "Green Turtle",
        "scientific_name": "Chelonia mydas",
        "average_weight": "110-315 kg",
        "average_size": "80-150 cm",
        "conservation": "Endangered",
        "description": "Herbivorous, nests on beaches in the Caribbean coast of Costa Rica such as Tortuguero.",
        "coordinates": [10.5, -83.5],  # Tortuguero, Caribe
        "group": "tortugas"
    },
    "Dermochelys coriacea": {
        "common_name": "Leatherback Turtle",
        "scientific_name": "Dermochelys coriacea",
        "average_weight": "300-700 kg",
        "average_size": "150-200 cm",
        "conservation": "Critically Endangered",
        "description": "The largest marine turtle, migrates long distances.",
        "coordinates": [10.4, -83.4],  # Caribe
        "group": "tortugas"
    },
    "Lepidochelys olivacea": {
        "common_name": "Olive Ridley Turtle",
        "scientific_name": "Lepidochelys olivacea",
        "average_weight": "30-50 kg",
        "average_size": "60-70 cm",
        "conservation": "Vulnerable",
        "description": "Nests on beaches in the Pacific coast of Costa Rica.",
        "coordinates": [9.6, -84.6],  # Pacífico
        "group": "tortugas"
    },
    "Eretmochelys imbricata": {
        "common_name": "Hawksbill Turtle",
        "scientific_name": "Eretmochelys imbricata",
        "average_weight": "50-100 kg",
        "average_size": "70-90 cm",
        "conservation": "Critically Endangered",
        "description": "Hawksbill turtle, nests on remote beaches.",
        "coordinates": [10.3, -83.3],
        "group": "tortugas"
    },
    "Caretta caretta": {
        "common_name": "Loggerhead Turtle",
        "scientific_name": "Caretta caretta",
        "average_weight": "80-200 kg",
        "average_size": "80-100 cm",
        "conservation": "Vulnerable",
        "description": "Loggerhead turtle, nests on sandy beaches.",
        "coordinates": [10.2, -83.2],
        "group": "tortugas"
    },
    "Lepidochelys kempii": {
        "common_name": "Kemp's Ridley Turtle",
        "scientific_name": "Lepidochelys kempii",
        "average_weight": "30-50 kg",
        "average_size": "60-70 cm",
        "conservation": "Critically Endangered",
        "description": "Kemp's ridley turtle, nests on Gulf beaches.",
        "coordinates": [10.1, -83.1],
        "group": "tortugas"
    },
    "Sphyrna lewini": {
        "common_name": "Hammerhead Shark",
        "scientific_name": "Sphyrna lewini",
        "average_weight": "80-150 kg",
        "average_size": "250-400 cm",
        "conservation": "Critically Endangered",
        "description": "Characterized by its hammer-shaped head, inhabits coastal waters.",
        "coordinates": [25.0, -80.0],  # Florida, USA - Last sighted
        "group": "tiburones"
    },
    "Rhincodon typus": {
        "common_name": "Whale Shark",
        "scientific_name": "Rhincodon typus",
        "average_weight": "10,000-20,000 kg",
        "average_size": "600-1200 cm",
        "conservation": "Endangered",
        "description": "The largest fish in the world, filters plankton in coastal waters.",
        "coordinates": [20.0, -87.0],  # Yucatán, Mexico - Last sighted
        "group": "tiburones"
    },
    "Galeocerdo cuvier": {
        "common_name": "Tiger Shark",
        "scientific_name": "Galeocerdo cuvier",
        "average_weight": "200-600 kg",
        "average_size": "300-400 cm",
        "conservation": "Near Threatened",
        "description": "Tiger shark, apex predator.",
        "coordinates": [21.0, -157.0],  # Hawaii, USA - Last sighted
        "group": "tiburones"
    },
    "Carcharhinus leucas": {
        "common_name": "Bull Shark",
        "scientific_name": "Carcharhinus leucas",
        "average_weight": "90-160 kg",
        "average_size": "200-300 cm",
        "conservation": "Near Threatened",
        "description": "Bull shark, tolerates freshwater.",
        "coordinates": [-23.0, -43.0],  # Rio de Janeiro, Brazil - Last sighted
        "group": "tiburones"
    },
    "Carcharhinus limbatus": {
        "common_name": "Blacktip Shark",
        "scientific_name": "Carcharhinus limbatus",
        "average_weight": "20-50 kg",
        "average_size": "150-200 cm",
        "conservation": "Near Threatened",
        "description": "Blacktip shark, common in reefs.",
        "coordinates": [25.0, -77.0],  # Bahamas - Last sighted
        "group": "tiburones"
    },
    "Triaenodon obesus": {
        "common_name": "Whitetip Reef Shark",
        "scientific_name": "Triaenodon obesus",
        "average_weight": "20-30 kg",
        "average_size": "160-200 cm",
        "conservation": "Vulnerable",
        "description": "Whitetip reef shark, inhabits reefs.",
        "coordinates": [3.2, 73.2],  # Maldives - Last sighted
        "group": "tiburones"
    },
    "Isurus oxyrinchus": {
        "common_name": "Shortfin Mako Shark",
        "scientific_name": "Isurus oxyrinchus",
        "average_weight": "Up to 570 kg",
        "average_size": "Up to 4 m",
        "conservation": "Endangered",
        "description": "Oceanic shark, very fast and migratory; preys on pelagic fish and squids; sensitive to overfishing.",
        "coordinates": [34.0, -120.0],  # California, USA - Last sighted
        "group": "tiburones"
    },
    "Carcharhinus obscurus": {
        "common_name": "Dusky Shark",
        "scientific_name": "Carcharhinus obscurus",
        "average_weight": "160-180 kg",
        "average_size": "3.2-4.2 m",
        "conservation": "Endangered",
        "description": "Coastal and pelagic shark, slow-growing and long gestation; vulnerable to fishing.",
        "coordinates": [-34.0, 18.0],  # South Africa - Last sighted
        "group": "tiburones"
    },
    "Carcharias taurus": {
        "common_name": "Sand Tiger Shark",
        "scientific_name": "Carcharias taurus",
        "average_weight": "95-110 kg",
        "average_size": "Up to 3.2 m",
        "conservation": "Vulnerable",
        "description": "Looks fearsome but relatively docile; frequents reefs and rocky bottoms.",
        "coordinates": [-33.0, 151.0],  # Australia - Last sighted
        "group": "tiburones"
    },
    "Carcharhinus albimarginatus": {
        "common_name": "Silvertip Shark",
        "scientific_name": "Carcharhinus albimarginatus",
        "average_weight": "Up to 160 kg",
        "average_size": "Up to 3 m",
        "conservation": "Vulnerable",
        "description": "Oceanic shark near reefs, identified by white edges on its fins.",
        "coordinates": [21.0, -157.0],  # Hawaii, USA - Last sighted
        "group": "tiburones"
    },
    "Nebrius ferrugineus": {
        "common_name": "Tawny Nurse Shark",
        "scientific_name": "Nebrius ferrugineus",
        "average_weight": "Moderate weight",
        "average_size": "Up to 3.2 m",
        "conservation": "Vulnerable",
        "description": "Nocturnal benthic shark that inhabits sandy or rocky bottoms near reefs.",
        "coordinates": [35.0, 139.0],  # Japan - Last sighted
        "group": "tiburones"
    },
    "Hexanchus griseus": {
        "common_name": "Bluntnose Sixgill Shark",
        "scientific_name": "Hexanchus griseus",
        "average_weight": "200-500 kg",
        "average_size": "Up to 6 m",
        "conservation": "Near Threatened",
        "description": "Deep-water shark, large size, slow growth and varied diet.",
        "coordinates": [-37.0, 174.0],  # New Zealand - Last sighted
        "group": "tiburones"
    },
    "Mitsukurina owstoni": {
        "common_name": "Goblin Shark",
        "scientific_name": "Mitsukurina owstoni",
        "average_weight": "Several hundred kg",
        "average_size": "Up to 5 m",
        "conservation": "Least Concern",
        "description": "Deep-water shark, with elongated snout and protrusible jaws; considered a living fossil.",
        "coordinates": [35.0, 139.0],  # Japan - Last sighted
        "group": "tiburones"
    },
    "Chlamydoselachus anguineus": {
        "common_name": "Frilled Shark",
        "scientific_name": "Chlamydoselachus anguineus",
        "average_weight": "Not documented",
        "average_size": "Up to 2 m",
        "conservation": "Least Concern",
        "description": "Deep-water shark with serpentine body and sharp teeth; hunts cephalopods.",
        "coordinates": [41.0, -8.0],  # Portugal - Last sighted
        "group": "tiburones"
    },
    "Alopias pelagicus": {
        "common_name": "Pelagic Thresher Shark",
        "scientific_name": "Alopias pelagicus",
        "average_weight": "70-88 kg",
        "average_size": "Up to 3.8 m",
        "conservation": "Vulnerable",
        "description": "Pelagic shark with long tail used to stun prey; migratory species.",
        "coordinates": [21.0, -157.0],  # Hawaii, USA - Last sighted
        "group": "tiburones"
    },
    "Orectolobus maculatus": {
        "common_name": "Wobbegong Shark",
        "scientific_name": "Orectolobus maculatus",
        "average_weight": "10-40 kg",
        "average_size": "Up to 3 m",
        "conservation": "Least Concern",
        "description": "Camouflaged bottom shark, hides among rocks and corals to ambush prey.",
        "coordinates": [-33.0, 151.0],  # Australia - Last sighted
        "group": "tiburones"
    },
    "Chiloscyllium punctatum": {
        "common_name": "Brownbanded Bamboo Shark",
        "scientific_name": "Chiloscyllium punctatum",
        "average_weight": "Less than 15 kg",
        "average_size": "Up to 1.3 m",
        "conservation": "Near Threatened",
        "description": "Small reef shark, nocturnal, feeds on invertebrates and small fish.",
        "coordinates": [-8.0, 115.0],  # Indonesia - Last sighted
        "group": "tiburones"
    },
    "Etmopterus lucifer": {
        "common_name": "Blackbelly Lanternshark",
        "scientific_name": "Etmopterus lucifer",
        "average_weight": "Less than 2 kg",
        "average_size": "40-50 cm",
        "conservation": "Least Concern",
        "description": "Bioluminescent shark of mid-waters; hunts small fish and cephalopods.",
        "coordinates": [36.0, 3.0],  # Mediterranean Sea - Last sighted
        "group": "tiburones"
    },
    "Pseudocarcharias kamoharai": {
        "common_name": "Crocodile Shark",
        "scientific_name": "Pseudocarcharias kamoharai",
        "average_weight": "4-6 kg",
        "average_size": "Up to 1.1 m",
        "conservation": "Near Threatened",
        "description": "Small mesopelagic shark with large eyes; inhabits tropical deep waters.",
        "coordinates": [21.0, -157.0],  # Hawaii, USA - Last sighted
        "group": "tiburones"
    },
    "Hydrolagus spp.": {
        "common_name": "Chimaera",
        "scientific_name": "Hydrolagus spp.",
        "average_weight": "Variable",
        "average_size": "Up to 1.5 m",
        "conservation": "Variable",
        "description": "Cartilaginous fish of deep waters; feed on crustaceans and mollusks.",
        "coordinates": [60.0, 5.0],  # Norway - Last sighted
        "group": "tiburones"
    },
    "Atelomycterus marmoratus": {
        "common_name": "Coral Catshark",
        "scientific_name": "Atelomycterus marmoratus",
        "average_weight": "Less than 3 kg",
        "average_size": "Up to 70 cm",
        "conservation": "Near Threatened",
        "description": "Small and nocturnal reef shark of the Indo-Pacific.",
        "coordinates": [3.2, 73.2],  # Maldives - Last sighted
        "group": "tiburones"
    },
    "Lamna ditropis": {
        "common_name": "Salmon Shark",
        "scientific_name": "Lamna ditropis",
        "average_weight": "200-450 kg",
        "average_size": "Up to 3 m",
        "conservation": "Vulnerable",
        "description": "Cold-water predator; hunts salmon and pelagic fish; physiology similar to great white shark.",
        "coordinates": [60.0, 5.0],  # Norway - Last sighted
        "group": "tiburones"
    },
    "Mobula birostris": {
        "common_name": "Giant Manta",
        "scientific_name": "Mobula birostris",
        "average_weight": "1,350-2,000 kg",
        "average_size": "4-7 m",
        "conservation": "Vulnerable",
        "description": "Largest ray species, filter feeder in tropical waters.",
        "coordinates": [21.0, -157.0],  # Hawaii, USA - Last sighted
        "group": "rayas"
    },
    "Aetobatus narinari": {
        "common_name": "Spotted Eagle Ray",
        "scientific_name": "Aetobatus narinari",
        "average_weight": "Up to 230 kg",
        "average_size": "Up to 3.5 m",
        "conservation": "Near Threatened",
        "description": "Eagle ray with distinctive spots, inhabits coastal waters.",
        "coordinates": [25.0, -80.0],  # Florida, USA - Last sighted
        "group": "rayas"
    },
    "Dasyatis americana": {
        "common_name": "Southern Stingray",
        "scientific_name": "Dasyatis americana",
        "average_weight": "Up to 90 kg",
        "average_size": "Up to 1.5 m",
        "conservation": "Least Concern",
        "description": "Common stingray in coastal waters, with venomous barb.",
        "coordinates": [25.0, -80.0],  # Florida, USA - Last sighted
        "group": "rayas"
    },
    "Taeniura meyeni": {
        "common_name": "Blotched Fantail Ray",
        "scientific_name": "Taeniura meyeni",
        "average_weight": "Up to 15 kg",
        "average_size": "Up to 70 cm",
        "conservation": "Near Threatened",
        "description": "Colorful ray with blotched pattern, inhabits reefs.",
        "coordinates": [3.2, 73.2],  # Maldives - Last sighted
        "group": "rayas"
    },
    "Chaetodon humeralis": {
        "common_name": "Threebanded Butterflyfish",
        "scientific_name": "Chaetodon humeralis",
        "average_weight": "Up to 100 g",
        "average_size": "Up to 12 cm",
        "conservation": "Least Concern",
        "description": "Colorful reef fish, forms pairs, feeds on coral polyps.",
        "coordinates": [25.0, -80.0],  # Florida, USA - Last sighted
        "group": "peces"
    },
    "Scarus ghobban": {
        "common_name": "Bluebarred Parrotfish",
        "scientific_name": "Scarus ghobban",
        "average_weight": "Up to 1 kg",
        "average_size": "Up to 90 cm",
        "conservation": "Least Concern",
        "description": "Parrotfish that grazes on algae, important for reef health.",
        "coordinates": [25.0, -80.0],  # Florida, USA - Last sighted
        "group": "peces"
    },
    "Sphyraena barracuda": {
        "common_name": "Great Barracuda",
        "scientific_name": "Sphyraena barracuda",
        "average_weight": "Up to 50 kg",
        "average_size": "Up to 2 m",
        "conservation": "Least Concern",
        "description": "Predatory fish with sharp teeth, inhabits reefs.",
        "coordinates": [25.0, -80.0],  # Florida, USA - Last sighted
        "group": "peces"
    },
    "Caranx latus": {
        "common_name": "Horse-eye Jack",
        "scientific_name": "Caranx latus",
        "average_weight": "Up to 25 kg",
        "average_size": "Up to 1 m",
        "conservation": "Least Concern",
        "description": "Fast-swimming fish, forms schools in coastal waters.",
        "coordinates": [25.0, -80.0],  # Florida, USA - Last sighted
        "group": "peces"
    },
    "Lutjanus argentiventris": {
        "common_name": "Yellow Snapper",
        "scientific_name": "Lutjanus argentiventris",
        "average_weight": "Up to 4 kg",
        "average_size": "Up to 60 cm",
        "conservation": "Least Concern",
        "description": "Yellow-colored snapper, inhabits reefs and mangroves.",
        "coordinates": [25.0, -80.0],  # Florida, USA - Last sighted
        "group": "peces"
    }
}
