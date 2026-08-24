import tkinter as tk
from tkinter import ttk, messagebox

import matplotlib.pyplot as plt

from shielding import (
    get_material_density,
    get_mass_attenuation,
    required_thickness
)


materials = ["Lead", "Aluminum", "Iron", "Copper", "Tungsten", "Concrete"]

current_results = []


def calculate():
    global current_results

    try:
        initial_intensity = float(initial_entry.get())
        final_intensity = float(final_entry.get())
        energy_mev = float(energy_entry.get())
        area_cm2 = float(area_entry.get())

        if area_cm2 <= 0:
            raise ValueError("Shielding area must be greater than zero.")

        current_results = []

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
            mass_kg = (volume_cm3 * density) / 1000

            current_results.append({
                "material": material,
                "thickness": thickness,
                "mass_attenuation": mass_attenuation,
                "mass_kg": mass_kg
            })

        optimal = min(current_results, key=lambda x: x["mass_kg"])

        optimal_label.config(
            text=(
                f"Optimal Material: {optimal['material']}\n"
                f"Required Thickness: {optimal['thickness']:.3f} cm\n"
                f"Shield Mass: {optimal['mass_kg']:.2f} kg"
            )
        )

        update_table(optimal["material"])

        thickness_button.config(state="normal")
        mass_button.config(state="normal")

    except ValueError as error:
        messagebox.showerror("Input Error", str(error))


def update_table(optimal_material):
    for item in results_table.get_children():
        results_table.delete(item)

    for result in current_results:
        tag = "optimal" if result["material"] == optimal_material else ""

        results_table.insert(
            "",
            "end",
            values=(
                result["material"],
                f"{result['thickness']:.3f}",
                f"{result['mass_attenuation']:.5f}",
                f"{result['mass_kg']:.2f}"
            ),
            tags=(tag,)
        )


def show_thickness_graph():
    if not current_results:
        return

    names = [item["material"] for item in current_results]
    thicknesses = [item["thickness"] for item in current_results]

    plt.figure(figsize=(9, 5))
    plt.bar(names, thicknesses)
    plt.title("Required Shielding Thickness by Material")
    plt.xlabel("Material")
    plt.ylabel("Required Thickness (cm)")
    plt.tight_layout()
    plt.show()


def show_mass_graph():
    if not current_results:
        return

    names = [item["material"] for item in current_results]
    masses = [item["mass_kg"] for item in current_results]

    plt.figure(figsize=(9, 5))
    plt.bar(names, masses)
    plt.title("Shield Mass by Material")
    plt.xlabel("Material")
    plt.ylabel("Shield Mass (kg)")
    plt.tight_layout()
    plt.show()


root = tk.Tk()
root.title("Radiation Shielding Optimizer")
root.geometry("850x720")
root.minsize(750, 650)

main_frame = ttk.Frame(root, padding=20)
main_frame.pack(fill="both", expand=True)

title = ttk.Label(
    main_frame,
    text="Radiation Shielding Optimizer",
    font=("Arial", 20, "bold")
)
title.pack(pady=(0, 5))

subtitle = ttk.Label(
    main_frame,
    text="Photon shielding comparison and minimum-mass material selection",
    font=("Arial", 10)
)
subtitle.pack(pady=(0, 20))

input_frame = ttk.LabelFrame(
    main_frame,
    text="Input Parameters",
    padding=15
)
input_frame.pack(fill="x", pady=(0, 15))

ttk.Label(input_frame, text="Initial Radiation Intensity").grid(
    row=0, column=0, sticky="w", padx=5, pady=5
)

initial_entry = ttk.Entry(input_frame, width=20)
initial_entry.grid(row=0, column=1, padx=5, pady=5)

ttk.Label(input_frame, text="Desired Final Radiation Intensity").grid(
    row=1, column=0, sticky="w", padx=5, pady=5
)

final_entry = ttk.Entry(input_frame, width=20)
final_entry.grid(row=1, column=1, padx=5, pady=5)

ttk.Label(input_frame, text="Photon Energy (MeV)").grid(
    row=2, column=0, sticky="w", padx=5, pady=5
)

energy_entry = ttk.Entry(input_frame, width=20)
energy_entry.grid(row=2, column=1, padx=5, pady=5)

ttk.Label(input_frame, text="Shield Area (cm²)").grid(
    row=3, column=0, sticky="w", padx=5, pady=5
)

area_entry = ttk.Entry(input_frame, width=20)
area_entry.grid(row=3, column=1, padx=5, pady=5)

calculate_button = ttk.Button(
    input_frame,
    text="Calculate Optimal Shield",
    command=calculate
)
calculate_button.grid(
    row=4,
    column=0,
    columnspan=2,
    pady=(15, 5)
)

optimal_frame = ttk.LabelFrame(
    main_frame,
    text="Recommended Design",
    padding=15
)
optimal_frame.pack(fill="x", pady=(0, 15))

optimal_label = ttk.Label(
    optimal_frame,
    text="Enter parameters and run the optimizer.",
    font=("Arial", 12, "bold"),
    justify="left"
)
optimal_label.pack(anchor="w")

table_frame = ttk.LabelFrame(
    main_frame,
    text="Material Comparison",
    padding=10
)
table_frame.pack(fill="both", expand=True, pady=(0, 15))

columns = (
    "material",
    "thickness",
    "attenuation",
    "mass"
)

results_table = ttk.Treeview(
    table_frame,
    columns=columns,
    show="headings",
    height=6
)

results_table.heading("material", text="Material")
results_table.heading("thickness", text="Thickness (cm)")
results_table.heading("attenuation", text="Mass Atten. (cm²/g)")
results_table.heading("mass", text="Mass (kg)")

results_table.column("material", width=130, anchor="center")
results_table.column("thickness", width=140, anchor="center")
results_table.column("attenuation", width=170, anchor="center")
results_table.column("mass", width=130, anchor="center")

results_table.tag_configure(
    "optimal",
    background="#d8f3dc"
)

results_table.pack(fill="both", expand=True)

button_frame = ttk.Frame(main_frame)
button_frame.pack(pady=(0, 15))

thickness_button = ttk.Button(
    button_frame,
    text="Thickness Graph",
    command=show_thickness_graph,
    state="disabled"
)
thickness_button.pack(side="left", padx=5)

mass_button = ttk.Button(
    button_frame,
    text="Mass Graph",
    command=show_mass_graph,
    state="disabled"
)
mass_button.pack(side="left", padx=5)

note = ttk.Label(
    main_frame,
    text=(
        "Model: monoenergetic photon attenuation through homogeneous shielding "
        "using exponential attenuation and interpolated mass attenuation coefficients."
    ),
    wraplength=760,
    justify="center",
    font=("Arial", 9)
)
note.pack(pady=(5, 0))

root.mainloop()