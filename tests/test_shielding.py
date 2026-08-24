import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent / "src"))

from shielding import required_thickness

def test_known_solution():
    result = required_thickness(
        initial_intensity=100,
        final_intensity=1,
        mass_attenuation=1,
        density=1
    )

    expected = 4.605170186

    assert abs(result - expected) < 1e-6

def test_invalid_intensity():
    try:
        required_thickness(
            initial_intensity=100,
            final_intensity=200,
            mass_attenuation=1,
            density=1
        )

        assert False

    except ValueError:
        pass

if __name__ == "__main__":
    test_known_solution()
    test_invalid_intensity()

    print("All shielding tests passed.")