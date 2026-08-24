Radiation Shielding Optimizer

A Python-based engineering tool for comparing photon shielding materials and identifying a minimum-mass shielding design for a specified attenuation requirement.

Overview

The Radiation Shielding Optimizer calculates the shielding thickness required to reduce a monoenergetic photon field from an initial intensity to a specified final intensity.

The program compares multiple shielding materials, calculates the required thickness and total shield mass for each candidate, and recommends the material that produces the lowest-mass design.

Version 1.0 currently evaluates:

* Lead
* Aluminum
* Iron
* Copper
* Tungsten
* Ordinary Concrete

Physics Model

Photon attenuation is modeled using the exponential attenuation equation:

[
I = I_0 e^{-\mu x}
]

where:

* (I_0) = initial photon intensity
* (I) = transmitted photon intensity
* (\mu) = linear attenuation coefficient
* (x) = shielding thickness

The linear attenuation coefficient is calculated from the mass attenuation coefficient:

[
\mu = \left(\frac{\mu}{\rho}\right)\rho
]

Therefore, required shielding thickness is calculated as:

[
x =
\frac{-\ln(I/I_0)}
{(\mu/\rho)\rho}
]

Shield mass is calculated using:

[
m = \rho A x
]

where (A) is the shield area.

Attenuation Data

Photon mass attenuation coefficients are based on reference data from the National Institute of Standards and Technology (NIST).

The current Version 1 dataset covers photon energies between:

**0.600 MeV and 0.800 MeV**

For photon energies between stored data points, the optimizer estimates the mass attenuation coefficient using log-log interpolation.

Material densities are stored separately from energy-dependent attenuation coefficients.

Features

* Interactive graphical user interface
* Six candidate shielding materials
* Energy-dependent photon attenuation calculations
* Log-log interpolation between attenuation data points
* Required shielding thickness calculations
* Shield mass calculations
* Automatic minimum-mass material selection
* Material comparison table
* Thickness comparison graph
* Mass comparison graph
* Input validation
* External CSV-based material database

Project Structure

Radiation-Shielding-Optimizer/
│
├── data/
│   ├── materials.csv
│   └── attenuation_coefficients.csv
│
├── src/
│   ├── shielding.py
│   └── gui.py
│
├── tests/
│
├── results/
│   ├── shielding_thickness.png
│   └── shield_mass.png
│
├── README.md
└── requirements.txt
```

Example Scenario

Example inputs:

* Initial intensity: 100
* Desired final intensity: 1
* Photon energy: 0.662 MeV
* Shield area: 10,000 cm²

The optimizer evaluates all six candidate materials and returns their required shielding thicknesses and masses before identifying the minimum-mass design.

Model Assumptions

Version 1 uses a simplified narrow-beam photon attenuation model.

The current model assumes:

* Monoenergetic photons
* Homogeneous shielding materials
* Simple slab geometry
* Narrow-beam attenuation
* Uniform shield thickness
* No photon buildup correction
* No detailed scattering treatment
* No secondary radiation modeling
* No neutron transport

Because of these assumptions, the program is intended as an educational and engineering-analysis project rather than a substitute for validated radiation transport software or professional radiation protection design.

Validation

The calculation engine has been checked against manual calculations of the exponential attenuation equation.

A basic mathematical validation case produced:

[
x = 4.60517\text{ cm}
]

for:

[
I_0 = 100,\quad I = 1,\quad \mu = 1\text{ cm}^{-1}
]

which agrees with the analytical solution.

Reference-material calculations have also been checked manually during development.

Future Development

Potential future versions may include:

* Expanded photon energy datasets
* Additional shielding materials
* Multi-layer shielding optimization
* Alternative optimization criteria
* Photon buildup factors
* More advanced geometries
* Cost optimization
* Expanded visualization
* Automated report generation
* Comparison with radiation transport or Monte Carlo simulations
* Neutron shielding models

Technology

* Python
* Tkinter
* Matplotlib
* CSV-based material datasets

Data Source

Photon mass attenuation data are based on reference data published by the National Institute of Standards and Technology (NIST), including the XCOM and X-Ray Mass Attenuation Coefficient databases.

