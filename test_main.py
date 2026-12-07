import pytest
from main import simulate

def test_t():
    x,y,t =  simulate(20,45,9.81,0,0)
    rannge = x[-1]
    assert rannge == pytest.approx(40.77, abs=0.01)

def test_2():
    x,y,t = simulate(20,0,9.81,20,0)
    rannge = x[-1]
    assert rannge == pytest.approx(40.38, abs=0.01)

def test_3():
    x,y,t = simulate(20,-20,9.81,20,0)
    rannge = x[-1]  
    assert rannge == pytest.approx(27.05, abs=0.01)

def test_4():
    x,y,t = simulate(20,45,1.62,0,0)
    rannge = x[-1]
    assert rannge == pytest.approx(246.914,abs=0.01)

def test_drag():
    x,y,t = simulate(20,45,9.81,0,0)
    rannge = x[-1]
    x,y,t = simulate(20,45,9.81,0,0.01)
    rannge_1 = x[-1]
    assert (rannge > rannge_1) == True

def test_5():
    x,y,t = simulate(20,45,9.81,0,0.01)
    assert y[-1] == 0 and (x[-1] > x[-2])
