import importlib.util
from pathlib import Path
from types import ModuleType

EXAMPLE_SCRIPT = Path(__file__).parents[1] / "examples" / "csv-to-order" / "build_order.py"


def _load_example() -> ModuleType:
    spec = importlib.util.spec_from_file_location("build_order", EXAMPLE_SCRIPT)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_csv_example_builds_a_valid_order() -> None:
    actual_order = _load_example().build_order("00000000-0000-0000-0000-000000000000")
    actual_fields = {field.user_fid: field for field in actual_order.fields}
    assert set(actual_fields) == {"north_farm", "south_40", "creek_bottom"}
    assert actual_fields["north_farm"].fertilizer[0].types[0].rate.value == 29.93
    assert actual_fields["creek_bottom"].crop[0].type == "Alfalfa"
    assert actual_fields["creek_bottom"].tillage == []
    assert actual_fields["south_40"].geometry.startswith("POLYGON ((-89.")
