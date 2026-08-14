import random


# ============================================================
# OUTFIT PALETTES
# ============================================================

OUTFIT_PALETTES = {

    "Very Light": [
        {
            "shirt": ("Navy Blue", "#1E3A8A"),
            "bottom": ("Charcoal", "#374151"),
            "shoes": ("White", "#F8FAFC")
        },
        {
            "shirt": ("Forest Green", "#166534"),
            "bottom": ("Beige", "#D6C6A5"),
            "shoes": ("Brown", "#8B5E3C")
        },
        {
            "shirt": ("Burgundy", "#7F1D1D"),
            "bottom": ("Black", "#111827"),
            "shoes": ("White", "#F8FAFC")
        }
    ],

    "Light": [
        {
            "shirt": ("Deep Green", "#14532D"),
            "bottom": ("Cream", "#FFF7ED"),
            "shoes": ("Brown", "#8B5E3C")
        },
        {
            "shirt": ("Navy Blue", "#1E3A8A"),
            "bottom": ("Stone", "#78716C"),
            "shoes": ("White", "#F8FAFC")
        },
        {
            "shirt": ("Burgundy", "#7F1D1D"),
            "bottom": ("Charcoal", "#374151"),
            "shoes": ("Black", "#111827")
        }
    ],

    "Medium": [
        {
            "shirt": ("Olive Green", "#556B2F"),
            "bottom": ("Cream", "#FFF7ED"),
            "shoes": ("Brown", "#8B5E3C")
        },
        {
            "shirt": ("Navy Blue", "#1E3A8A"),
            "bottom": ("Light Grey", "#D1D5DB"),
            "shoes": ("White", "#F8FAFC")
        },
        {
            "shirt": ("Burgundy", "#7F1D1D"),
            "bottom": ("Dark Blue", "#1E3A5F"),
            "shoes": ("Brown", "#8B5E3C")
        }
    ],

    "Tan": [
        {
            "shirt": ("Emerald Green", "#047857"),
            "bottom": ("Cream", "#FFF7ED"),
            "shoes": ("Brown", "#8B5E3C")
        },
        {
            "shirt": ("Royal Blue", "#1D4ED8"),
            "bottom": ("Charcoal", "#374151"),
            "shoes": ("White", "#F8FAFC")
        },
        {
            "shirt": ("Burgundy", "#991B1B"),
            "bottom": ("Beige", "#D6C6A5"),
            "shoes": ("Brown", "#8B5E3C")
        }
    ],

    "Deep": [
        {
            "shirt": ("Emerald Green", "#047857"),
            "bottom": ("Cream", "#FFF7ED"),
            "shoes": ("Brown", "#8B5E3C")
        },
        {
            "shirt": ("Cobalt Blue", "#1E40AF"),
            "bottom": ("Charcoal", "#374151"),
            "shoes": ("White", "#F8FAFC")
        },
        {
            "shirt": ("Burgundy", "#991B1B"),
            "bottom": ("Beige", "#D6C6A5"),
            "shoes": ("Brown", "#8B5E3C")
        },
        {
            "shirt": ("Mustard", "#D97706"),
            "bottom": ("Dark Brown", "#3F2A1D"),
            "shoes": ("White", "#F8FAFC")
        }
    ]
}


# ============================================================
# HAIR COLOR PREFERENCES
# ============================================================

def get_hair_adjustment(hair_color):

    if hair_color == "Black":
        return [
            "Navy Blue",
            "Emerald Green",
            "Burgundy"
        ]

    elif hair_color == "Dark Brown":
        return [
            "Emerald Green",
            "Burgundy",
            "Cobalt Blue"
        ]

    elif hair_color == "Brown":
        return [
            "Olive Green",
            "Navy Blue",
            "Burgundy"
        ]

    elif hair_color == "Light Brown":
        return [
            "Forest Green",
            "Navy Blue",
            "Burgundy"
        ]

    else:
        return [
            "Navy Blue",
            "Forest Green",
            "Burgundy"
        ]


# ============================================================
# GENERATE OUTFIT
# ============================================================

def generate_outfit(
    skin_tone,
    hair_color,
    previous_outfit=None
):

    # Get palettes for detected skin tone
    palettes = OUTFIT_PALETTES.get(
        skin_tone,
        OUTFIT_PALETTES["Medium"]
    )

    # --------------------------------------------------------
    # Remove the previous outfit
    # --------------------------------------------------------

    if previous_outfit is not None:

        available = [
            outfit
            for outfit in palettes

            if not (
                outfit["shirt"][0]
                == previous_outfit["shirt"]

                and

                outfit["bottom"][0]
                == previous_outfit["bottom"]

                and

                outfit["shoes"][0]
                == previous_outfit["shoes"]
            )
        ]

        # Safety fallback
        if not available:
            available = palettes.copy()

    else:

        available = palettes.copy()


    # --------------------------------------------------------
    # Hair-based shirt preferences
    # --------------------------------------------------------

    preferred_shirts = get_hair_adjustment(
        hair_color
    )


    # --------------------------------------------------------
    # Prefer outfits whose shirt works with hair color
    # --------------------------------------------------------

    matching_outfits = [

        outfit
        for outfit in available

        if outfit["shirt"][0]
        in preferred_shirts

    ]


    if matching_outfits:

        outfit = random.choice(
            matching_outfits
        )

    else:

        outfit = random.choice(
            available
        )


    # --------------------------------------------------------
    # Return clean result
    # --------------------------------------------------------

    return {

        "shirt": outfit["shirt"][0],
        "shirt_hex": outfit["shirt"][1],

        "bottom": outfit["bottom"][0],
        "bottom_hex": outfit["bottom"][1],

        "shoes": outfit["shoes"][0],
        "shoes_hex": outfit["shoes"][1]
    }


# ============================================================
# TEST THE RECOMMENDATION ENGINE
# ============================================================

if __name__ == "__main__":

    skin_tone = input(
        "Enter skin tone (Very Light/Light/Medium/Tan/Deep): "
    )

    hair_color = input(
        "Enter hair color "
        "(Black/Dark Brown/Brown/Light Brown/Light): "
    )

    print("\nGenerating outfit recommendations...\n")

    previous = None

    for i in range(3):

        outfit = generate_outfit(
            skin_tone,
            hair_color,
            previous
        )

        print(f"Look {i + 1}:")

        print(
            f"  Shirt : "
            f"{outfit['shirt']} "
            f"{outfit['shirt_hex']}"
        )

        print(
            f"  Bottom: "
            f"{outfit['bottom']} "
            f"{outfit['bottom_hex']}"
        )

        print(
            f"  Shoes : "
            f"{outfit['shoes']} "
            f"{outfit['shoes_hex']}"
        )

        print()

        # Remember this outfit so the next
        # recommendation cannot immediately repeat it.
        previous = outfit