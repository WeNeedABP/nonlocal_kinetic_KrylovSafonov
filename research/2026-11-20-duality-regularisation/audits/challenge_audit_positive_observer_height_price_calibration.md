# Independent audit of the positive-observer height-price calibration

Date: 20 November 2026. Auditor: `/root/native_challenge`.

Candidate: `notes/root_positive_observer_height_price_calibration.md`,
exact current Git blob **76e44d7c848f49d16d5152820efa8e2c8710e85a**.
The complete initial source **08fa7357be569b46ffe8b051de1ca20e7dc05f57**
was read, the required integrability of the observer derivatives was
requested, and the current amended source/hash was checked. The change
adds the regular-kernel assumption needed for the claimed smooth fields;
the displayed algebra is unchanged.

**Verdict: NO_GAP_FOUND in the stated algebraic diagnostic scope.**

## Same source, same observer, same actual posterior

The mixed physical populations give exactly pi=theta+(1-2theta)r after
the common observation. Thus the first variations in P2 are those of
these populations, not separately assigned test functions. Since K is a
probability kernel, its adjoint preserves constants. With c=1-2theta,

    (theta+c r)^2-c r=theta^2-c^2 r(1-r),

and the same identity with r replaced by 1-r proves P4 for both labels.
The current derivative-integrability assumption permits differentiating
the bounded posterior convolutions. Nonnegativity and exact complement
F0+F1=L require only positivity and mass one.

## Objective, resource and source-carrier slack

Adjointness gives the height integrand
r(1-pi)+(1-r)pi=theta+2c r(1-r). The quadratic risk integrand is
pi(1-pi)=theta(1-theta)+c^2 r(1-r). Subtracting tau=c/L times
the former proves P8 with exactly one remaining minus c^2 E.
Integrating P against the sum of the source measures gives c^2 E
again, so P9 uses the literal original source carrier.

The base-anchor height equals 2L E by the same adjoint calculation.
For two separated atoms and an approximate identity, the error bound
in P10 tends to zero; choose the first neighbourhood with closure
disjoint from the second atom. Thus strict positivity at every finite
resolution is fully compatible with arbitrarily small original-source
slack and arbitrarily small initial own-height values.

## Exact limitations

For a nonvanishing Fourier transform the injectivity statement in P5
is the usual bounded-function convolution injectivity; it only applies
after an exact global equality has been obtained. The candidate does
not infer that equality from a weakly phase-flat costate. Its displayed
P is expressly a possible limiting defect, not the finite-U positive
increment penalty of an exactly constant value (which would be zero).

No controlled forward law, attained optimum, or uniform original kinetic
source is asserted. This distinction is essential: with a product
observer and base atoms sharing their velocity but separated in position,
r and F are velocity-independent, so every velocity jump operator
annihilates F while v.grad_x F is nonzero and grows with the height
scale. Such a configuration cannot supply a uniform native bounded
source on expanding velocity boxes. The diagnostic therefore rules out
the proposed purely algebraic inference, not the target theorem.
