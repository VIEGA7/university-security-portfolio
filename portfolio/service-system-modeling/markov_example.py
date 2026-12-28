"""Compute the state probabilities from two semester-seven lab reports."""

PROCESSOR = (
    (0.7, 0.1, 0.2),
    (0.4, 0.0, 0.6),
    (0.2, 0.5, 0.3),
)
GENERATOR = (
    (-7.3, 3.2, 4.1, 0.0),
    (1.8, -4.5, 0.0, 2.7),
    (3.6, 4.7, -8.3, 0.0),
    (0.0, 4.8, 3.7, -8.5),
)


def multiply_state(state, matrix):
    return tuple(sum(value * coefficient for value, coefficient in zip(state, column))
                 for column in zip(*matrix))


def advance(initial, matrix, steps):
    state = initial
    for _ in range(steps):
        state = multiply_state(state, matrix)
    return state


def shifted(state, derivative, scale):
    return tuple(value + scale * slope for value, slope in zip(state, derivative))


def integrate(initial, generator, step, steps):
    state = initial
    for _ in range(steps):
        k1 = multiply_state(state, generator)
        k2 = multiply_state(shifted(state, k1, step / 2), generator)
        k3 = multiply_state(shifted(state, k2, step / 2), generator)
        k4 = multiply_state(shifted(state, k3, step), generator)
        state = tuple(value + step * (a + 2*b + 2*c + d) / 6
                      for value, a, b, c, d in zip(state, k1, k2, k3, k4))
    return state


def main():
    def display(state):
        return "  ".join(f"{value:.6f}" for value in state)

    for count in (1, 2, 4, 8, 100):
        print(f"Processor, step {count:3d}: {display(advance((1, 0, 0), PROCESSOR, count))}")
    for initial in ((0.2, 0.25, 0.3, 0.25), (1, 0, 0, 0)):
        for count in (10, 100, 1000):
            state = integrate(initial, GENERATOR, step=0.01, steps=count)
            print(f"Continuous, t={count / 100:4.1f}, start={initial}: {display(state)}")


if __name__ == "__main__":
    main()
