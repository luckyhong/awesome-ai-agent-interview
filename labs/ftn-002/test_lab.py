from lab import loss,grad,optimize
import math
def test_loss_values():
    assert abs(loss(0)-math.log(2))<1e-12
    assert abs(loss(2)-.126928)<1e-6 and abs(loss(-2)-2.126928)<1e-6
def test_reference_margin():
    assert abs(loss(2,2)-math.log(2))<1e-12
def test_grad_finite_difference():
    x=.7;eps=1e-5
    assert abs(grad(x)-(loss(x+eps)-loss(x-eps))/(2*eps))<1e-8
def test_gradient_descent():
    m=optimize()
    assert m>0 and loss(m)<loss(0)
def test_numerical_stability():
    assert math.isfinite(loss(-1000)) and loss(-1000)==1000

if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn()
            print(f"✓ {name}")
    print("全部自检通过")
