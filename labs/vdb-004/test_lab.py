from lab import cosine, dot, euclidean, normalize


def test_same_direction_cosine_is_one_but_euclidean_is_not_zero():
    assert abs(cosine([1, 0], [3, 0]) - 1) < 1e-9
    assert euclidean([1, 0], [3, 0]) > 0


def test_normalized_dot_matches_cosine_order():
    q = normalize([1.0, 1.0])
    a = normalize([2.0, 0.0])
    b = normalize([1.0, 1.0])
    assert dot(q, b) > dot(q, a)
    assert cosine([1.0, 1.0], [1.0, 1.0]) > cosine([1.0, 1.0], [2.0, 0.0])


def test_invalid_inputs():
    for fn, args in ((dot, ([1], [1, 2])), (euclidean, ([1], [1, 2])),
                     (cosine, ([0, 0], [1, 2])), (normalize, ([0, 0],)),
                     (dot, ([float("nan")], [1]))):
        try:
            fn(*args)
        except ValueError:
            pass
        else:
            raise AssertionError("invalid vector accepted")


def test_normalized_euclidean_matches_dot():
    q = normalize([1, 1]); a = normalize([1, 0]); b = normalize([1, 1])
    assert euclidean(q, b) < euclidean(q, a)
    assert dot(q, b) > dot(q, a)


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn(); print(f"✓ {name}")
    print("全部自检通过")
