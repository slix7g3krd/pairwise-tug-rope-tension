import pytest
import game.tugrope as mod

CASES = [
    ("tgr_tension_substep", (1,)),
    ("tgr_input_authority", (1,)),
    ("tgr_rope_continuous", (1,)),
    ("tgr_judge_clock", (1,)),
    ("tgr_stamina_step", (1,)),
    ("tgr_event_rebuild", (1,)),
    ("load_tugrope", (1,)),
    ("build_tugrope", (1,)),
    ("step_tugrope", (1,)),
    ("validate_tugrope", (1,)),
    ("metrics_tugrope", (1,)),
    ("audit_tugrope", (1,)),
    ("fallback_tugrope", (1,)),
    ("determinism_tugrope", (1,)),
    ("replay_tugrope", (1,)),
]

@pytest.mark.parametrize("fn_name,args", CASES)
def test_contract(fn_name, args):
    fn = getattr(mod, fn_name)
    assert fn(*args) is not None
