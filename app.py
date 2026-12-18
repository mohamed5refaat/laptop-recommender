"""Knowledge-Based Laptop Recommender System."""

NAME = "Mohamed Ahmed Mohamed Refaat"
STUDENT_ID = "220250053"
DOCKER_HUB_USERNAME = "mohamedrefaat55"

CATALOG = [
    {"id": 1, "name": "Laptop A", "price": 500, "ram": 8, "storage": 256, "weight": 1.5, "type": "Office"},
    {"id": 2, "name": "Laptop B", "price": 800, "ram": 16, "storage": 512, "weight": 2.0, "type": "Gaming"},
    {"id": 3, "name": "Laptop C", "price": 1200, "ram": 32, "storage": 1024, "weight": 2.5, "type": "Gaming"},
    {"id": 4, "name": "Laptop D", "price": 650, "ram": 16, "storage": 512, "weight": 1.3, "type": "Office"},
    {"id": 5, "name": "Laptop E", "price": 400, "ram": 8, "storage": 128, "weight": 1.8, "type": "Student"},
    {"id": 6, "name": "Laptop F", "price": 950, "ram": 16, "storage": 1024, "weight": 1.4, "type": "Office"},
]

RANGES = {
    "price": 800.0,    # 1200 - 400
    "ram": 24.0,       # 32 - 8
    "storage": 896.0,  # 1024 - 128
    "weight": 1.2,     # 2.5 - 1.3
}

WEIGHTS = {
    "price": 0.25,
    "ram": 0.25,
    "storage": 0.20,
    "weight": 0.15,
    "type": 0.15,
}


def sim_lower_is_better(value: float, target: float, attr_range: float) -> float:
    """Compute similarity in [0, 1] when lower values are preferred."""
    if value <= target:
        score = 1.0 - (target - value) / attr_range
    else:
        score = 1.0 - 1.5 * (value - target) / attr_range
    return max(0.0, min(1.0, score))


def sim_higher_is_better(value: float, target: float, attr_range: float) -> float:
    """Compute similarity in [0, 1] when higher values are preferred."""
    if value >= target:
        score = 1.0 - 0.5 * (value - target) / attr_range
    else:
        score = 1.0 - (target - value) / attr_range
    return max(0.0, min(1.0, score))


def sim_categorical(value: str, target: str) -> float:
    """Compute exact categorical similarity (1.0 on match, 0.0 otherwise)."""
    return 1.0 if value.strip().lower() == target.strip().lower() else 0.0


def compute_similarity(laptop: dict, req: dict) -> float:
    """Compute total weighted similarity in [0, 1] between a laptop and user requirements."""
    sp = sim_lower_is_better(laptop["price"], req["budget"], RANGES["price"])
    sr = sim_higher_is_better(laptop["ram"], req["ram"], RANGES["ram"])
    ss = sim_higher_is_better(laptop["storage"], req["storage"], RANGES["storage"])
    sw = sim_lower_is_better(laptop["weight"], req["weight"], RANGES["weight"])
    st = sim_categorical(laptop["type"], req["type"])

    total = (
        WEIGHTS["price"] * sp
        + WEIGHTS["ram"] * sr
        + WEIGHTS["storage"] * ss
        + WEIGHTS["weight"] * sw
        + WEIGHTS["type"] * st
    )
    return max(0.0, min(1.0, total))


def main() -> None:
    print(f"Name: {NAME}")
    print(f"ID: {STUDENT_ID}")
    print(f"Docker Hub: {DOCKER_HUB_USERNAME}")

    budget = float(input("Budget (USD): ").strip())
    ram = float(input("RAM (GB): ").strip())
    storage = float(input("Storage (GB): ").strip())
    max_weight = float(input("Max weight (kg): ").strip())
    laptop_type = input("Type (Gaming/Office/Student): ").strip()

    requirements = {
        "budget": budget,
        "ram": ram,
        "storage": storage,
        "weight": max_weight,
        "type": laptop_type,
    }

    scored = [
        (laptop["name"], compute_similarity(laptop, requirements))
        for laptop in CATALOG
    ]
    scored.sort(key=lambda item: item[1], reverse=True)

    print("\nTop 3 recommendations:")
    for rank, (name, score) in enumerate(scored[:3], start=1):
        print(f"{rank}. {name} - similarity {score:.2f}")


if __name__ == "__main__":
    main()
