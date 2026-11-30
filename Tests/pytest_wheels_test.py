from VehicleFactory.Classes.wheel_class import Wheel
import pytest

@pytest.fixture

def new_wheels():
    c: Wheel = Wheel("Rrotat")
    return c

def test1(new_wheels):
    assert new_wheels.is_neutral()== True

def test2(new_wheels):
    new_wheels.go_forward()
    assert new_wheels.is_neutral() == False
    assert new_wheels.is_directed_forward() == True

def test3(new_wheels):
    new_wheels.go_backward()
    assert new_wheels.is_neutral() == False
    assert new_wheels.is_directed_forward() == False
    assert new_wheels.is_directed_backward() == True

def test4(new_wheels):
    new_wheels.speed_up(50)
    assert new_wheels.speed == 250

def test5(new_wheels):
    new_wheels.speed_up(50)
    new_wheels.speed_down(25)
    assert new_wheels.speed == 125





