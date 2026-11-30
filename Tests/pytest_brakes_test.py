from VehicleFactory.Classes.brakes_class import Brakes
import pytest

@pytest.fixture
def new_brakes():
    b: Brakes = Brakes()
    return b

def test1(new_brakes):
    assert new_brakes.is_activated() == False

def test2(new_brakes):
    new_brakes.activate(2)
    assert new_brakes.is_activated() == True

def test3(new_brakes):
    new_brakes.activate(5)
    assert new_brakes.press_level == 5

def test4(new_brakes):
    new_brakes.activate(5)
    new_brakes.deactivate(6)
    assert new_brakes.press_level == 0

def test5(new_brakes):
    new_brakes.activate(120)
    print(new_brakes.press_level)
    print(new_brakes.PRESS_LEVEL_MAX)
    assert new_brakes.press_level == 100