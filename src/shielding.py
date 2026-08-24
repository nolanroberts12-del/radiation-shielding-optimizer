import math
import csv
from pathlib import Path
import matplotlib.pyplot as plt
def required_thickness(initial_intensity, final_intensity, mass_attenuation, density):
    if initial_intensity <= 0:
        raise ValueError("Initial intensity must be greater than zero.")
    if final_intensity <= 0:
        raise ValueError("Final intensity must be greater than zero.")
    if final_intensity >= initial_intensity:
        raise ValueError("Final intensity must be less then initial intensity.")
    if mass_attenuation <= 0:
        raise ValueError("Mass attenuation coefficient must be greater than zero.")
    if density <= 0:
        raise ValueError("Density must be greater than zero.")
    linear_attenuation = mass_attenuation * density
    thickness = -math.log(final_intensity / initial_intensity) / linear_attenuation
    return thickness
def get_material_density(material_name):
    data_path = Path(__file__).parent.parent / "data" / "materials.csv"
    with open(data_path, "r") as file:
        reader = csv.DictReader(file)
        for row in reader:
            if row["material"].strip().lower() == material_name.strip().lower():
                return float(row["density_g_cm3"])

    raise ValueError(f"material '{material_name}' not found.")
def get_mass_attenuation(material_name, energy_mev):
    data_path = Path(__file__).parent.parent / "data" / "attenuation_coefficients.csv"

    data_points = []

    with open(data_path, "r") as file:
        reader = csv.DictReader(file)

        for row in reader:
            if row["material"].lower() == material_name.lower():
                energy = float(row["energy_mev"])
                coefficient = float(row["mass_attenuation_cm2_g"])

                data_points.append((energy, coefficient))
    if len(data_points) <2:
        raise ValueError(f"Not enough attenuation data for {material_name}.")
    data_points.sort()

    for energy, coefficient in data_points:
        if energy == energy_mev:
            return coefficient

    for i in range(len(data_points) -1):
        energy_1, mu_1 = data_points[i]
        energy_2, mu_2 = data_points[i + 1]

        if energy_1 < energy_mev < energy_2:
            log_mu = (
                math.log(mu_1)
                + (
                    (math.log(energy_mev) - math.log(energy_1))
                    / (math.log(energy_2) - math.log(energy_1))
                )
                *(math.log(mu_2) - math.log(mu_1))
            )

            return math.exp(log_mu)
    raise ValueError(
        f"Energy {energy_mev} MeV is outside the available data range."
    )
if __name__ == "__main__":
    print("\nRadiation Shielding Optimizer")
    print("------------------------------")

    initial_intensity = float(input("Enter initial radiation intensity: "))
    final_intensity = float(input("Enter desired final radiation intensity: "))
    energy_mev = float(input("Enter photon energy (MeV): "))
    area_cm2 = float(input("Enter shielding area (cm^2): "))

    if area_cm2 <= 0:
        raise ValueError("Shielding area must be greater than Zero.")
    print()

    materials = ["Lead", "Aluminum", "Iron", "Copper", "Tungsten", "Concrete"]
    results = []
    print("\nRadiation Shielding Comparison")
    print("-" * 78)
    print(
        f"{'Material':<12}"
        f"{'Thickness (cm)':>16}"
        f"{'Mass Atten. (cm^2/g)':>22}"
        f"{'Mass (kg)':>14}"
    )
    print("-" * 78)
    for material in materials:
        density = get_material_density(material)
        mass_attenuation = get_mass_attenuation(material, energy_mev)
        thickness = required_thickness(
            initial_intensity,
            final_intensity,
            mass_attenuation,
            density
        )
        volume_cm3 = area_cm2 * thickness
        mass_g = volume_cm3 * density
        mass_kg = mass_g / 1000
        results.append({
            "material": material,
            "thickness": thickness,
            "mass_kg": mass_kg
        })
        print(
            f"{material:<12}"
            f"{thickness:>16.3f}"
            f"{mass_attenuation:>22.5f}"
            f"{mass_kg:>14.2f}" 
        )
    optimal = min(results, key=lambda x: x["mass_kg"])

    print("-" * 78)

    print("\nOptimal material by mass:")
    print(f"Material: {optimal['material']}")
    print(f"Thickness: {optimal['thickness']:.3f} cm")
    print(f"Mass: {optimal['mass_kg']:.2f} kg")

    material_names = [item["material"] for item in results]
    thickness = [item["thickness"] for item in results]
    plt.figure(figsize=(10, 6))
    plt.bar(material_names, thickness)

    plt.title("Required Shielding Thickness by Material")
    plt.xlabel("Material")
    plt.ylabel("Required Thickness (cm)")

    plt.tight_layout()

    results_path = Path(__file__).parent.parent / "results"
    results_path.mkdir(exist_ok=True)

    plt.savefig(results_path / "shielding_thickness.png")
    plt.show()

    masses = [item["mass_kg"] for item in results]
    plt.figure(figsize=(10, 6))
    plt.bar(material_names, masses)

    plt.title("Shield Mass by Material")
    plt.xlabel("Material")
    plt.ylabel("Shield Mass (kg)")

    plt.tight_layout()

    plt.savefig(results_path / "shield_mass1.png")
    plt.show()