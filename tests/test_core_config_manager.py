from timdo.core.config_manager import DefaultPriority

VALID_PRIORITIES = {'low', 'medium', 'high', 'veryhigh'}

def test_get_default_priority():
    ins = DefaultPriority()
    default_priority = ins.get()

    assert default_priority in VALID_PRIORITIES


def test_set_default_priority():
    ins = DefaultPriority()
    
    for priority in VALID_PRIORITIES:
        ins.set(priority)
        assert ins.get() == priority
