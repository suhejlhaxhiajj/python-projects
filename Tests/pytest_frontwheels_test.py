from VehicleFactory.Classes.wheel_class import FrontWheel
import pytest

@pytest.fixture

def new_frontwheels():
    d: FrontWheel = FrontWheel("Rrotat para")
    return d

def test1(new_frontwheels):
    new_frontwheels.turn_right(10)
    assert new_frontwheels.steer == 10

def test2(new_frontwheels):
    new_frontwheels.turn_left(40)
    assert new_frontwheels.steer == -40

def test3(new_frontwheels):
    new_frontwheels.turn_right(50)
    assert new_frontwheels.steer == 45

def test4(new_frontwheels):
    new_frontwheels.turn_left(50)
    assert new_frontwheels.steer == -45