# An even-jump Gaussian information remainder uniform over the actual prior

Date: 3 November 2026. Author: /root.
Status: complete auxiliary derivation; independent audit requested.
This supplies a quantitative finite-covariance comparison at positive copy
resolution. It does not assert a terminal density, a TV approximation by a
diffusion, or the missing original-profile trace at arbitrarily fine scales.

## EGR1. Actual marked prior and the two physical generators

Work in d velocity dimensions and 2d free kinetic phase coordinates
Z_t=(X_t-t V_t,V_t), with X'=V. Write

    L_t=(-t I_d,I_d)^T,       D_t=L_t^T grad_z.

At a fixed physical time t, let P_t be the joint law of the actual phase z,
an immutable mark I in [0,1], and the predictable velocity row J(dw).
No Markov disintegration or density of z is assumed. The row is even,
supported on |w|<=epsilon, and satisfies

    A=(1/2) integral w tensor w J(dw),
    lambda I_d <= A <= Lambda I_d.                   (EGR1)

Thus integral |w|^4 J(dw)<=2d Lambda epsilon^2. This is an actual
normalized bounded-jump law; epsilon is its maximum jump size. The moment
bounds alone, not a radial formula or a finite coefficient factorization,
are the hypotheses of this lemma.

Let C be a positive definite 2d by 2d covariance matrix, and let g_C be the
probability density of N(0,C). Define

    p(y)=E g_C(y-Z),       q(y)=E[I g_C(y-Z)],
    b(y)=q(y)/p(y) in [0,1].                           (EGR2)

The Gaussian makes p strictly positive. Define the actual row contributions

    F_J(y)=E integral [g_C(y-Z-L_t w)-g_C(y-Z)] J(dw),
    F_J^I(y)=E I integral [g_C(y-Z-L_t w)-g_C(y-Z)] J(dw),

and their covariance-matrix surrogates

    F_A=D_(t,i) D_(t,j) E[A_ij g_C(y-Z)],
    F_A^I=D_(t,i) D_(t,j) E[I A_ij g_C(y-Z)].          (EGR3)

The first integrals are interpreted with the exact even pairing, which is
absolutely integrable after convolution. Their departure row and label
are the original ones. The covariance surrogate is a TESTING expression
on this same prior; a diffusion with that law has not been manufactured.

## EGR2. Exact fourth-order remainder and its L1 bound

For a smooth scalar function f and a direction u, the paired Taylor formula
with integral remainder gives

    (f(y+u)+f(y-u)-2f(y))/2 - (u.grad)^2 f(y)/2
      = (1/12) integral_0^1 (1-r)^3
          [(u.grad)^4 f(y+r u)+(u.grad)^4 f(y-r u)] dr. (EGR4)

The coefficient is checked by taking f to be a quartic polynomial: the
right side is (u.grad)^4 f/24. The equality uses no derivative of J.
Apply it with u=L_t w to the Gaussian and integrate the TRUE even row.
The second-order term is exactly EGR3 because of the factor one half in A.

Whitening the Gaussian and differentiating in the resulting one-dimensional
direction gives

    ||(u.grad)^4 g_C||_1 <= C_4 |C^(-1/2)u|^4,        (EGR5)

where C_4 is the finite absolute fourth Hermite moment of a standard
one-dimensional Gaussian. Translations do not change this norm. If
kappa_C=||C^(-1/2)L_t||_op^2, Tonelli and EGR1 therefore prove

    ||F_J-F_A||_1 + ||F_J^I-F_A^I||_1
                  <=C_d Lambda epsilon^2 kappa_C^2. (EGR6)

This holds for EVERY prior and every admissible predictable dependence of
J on it. In particular no lower bound for p, relative score bound for a
rough physical kernel, or weak-to-Borel convergence argument occurs.

For the free kinetic Gaussian covariance

    Sigma_(t,t+h)=integral_t^(t+h) L_r L_r^T dr,
    C=2 a Sigma_(t,t+h),       a>0,

one has L_t^T Sigma_(t,t+h)^(-1)L_t=4 I_d/h. Consequently

    ||F_J-F_A||_1 + ||F_J^I-F_A^I||_1
                         <=C_(d,Lambda) epsilon^2/(a^2 h^2).
                                                               (EGR7)

The leverage identity follows by conjugating with the free shear and
inverting [[h^3/3,-h^2/2],[-h^2/2,h]] tensor I_d. It remains true at
every physical t, so no loss grows with the free-coordinate shear.

## EGR3. Binary information has a bounded first variation

Let E(p,q)=integral q^2/p. If (F,F^I) is a row contribution to (partial_t p,
partial_t q), its corresponding instantaneous information contribution is

    T(F,F^I)=integral [2 b F^I-b^2 F]dy.              (EGR8)

This is the derivative of the perspective q^2/p, with its ACTUAL common
posterior b. It is legitimate first after Gaussian observation, since F
and F^I are L1 and both derivative coefficients are bounded. Localization
or a positive-denominator regularization gives the same identity.

Comparing the two testing expressions at this same p,q, EGR6 gives

    |T(F_J,F_J^I)-T(F_A,F_A^I)|
                  <=2||F_J^I-F_A^I||_1+||F_J-F_A||_1
                  <=C_d Lambda epsilon^2 kappa_C^2. (EGR9)

Thus for the kinetic copy in EGR7,

    |T_J^I(t,h)-T_A^I(t,h)| <=C epsilon^2 h^(-2),     (EGR10)

uniformly over the actual prior, immutable binary label, and rough row.
The fixed copy amplitude a is included in C. Stream and moving-copy terms
are identical in the two expressions; when present, they cancel in their
DIFFERENCE and have not been discarded from either full balance.

For a fixed physical interval of length T and any 0<h0<H,

    integral_0^T integral_(h0)^H |T_J^I-T_A^I| dh dt
                         <=C T epsilon^2/h0.         (EGR11)

A bounded nonnegative deterministic weight costs its supremum. All actual
physical-time and copied-horizon faces stay in the underlying information
identity. The comparison is on the same prior and copy, not between the
transition laws of a jump process and a diffusion.

## EGR4. A widened Gaussian also controls the density-power remainder

There is a useful stronger POINTWISE estimate when

    epsilon^2 kappa_C <= c0,                          (EGR12)

for one fixed c0. The fourth Gaussian derivative in EGR4 is a polynomial
in C^(-1/2)(y-Z +/- r L_t w) times that Gaussian. A polynomial times a
Gaussian with bounded shift is bounded by a fixed constant times the
Gaussian with twice the covariance. Hence

    |F_J-F_A|(y)+|F_J^I-F_A^I|(y)
                   <=C_(d,Lambda,c0) epsilon^2 kappa_C^2
                                                 (mu*g_(2C))(y).
                                                               (EGR13)

The row fourth moment was bounded before taking the prior expectation;
no prior-dependent shift is pulled outside its row. Let p_2=mu*g_(2C).
For every 1<power<2,

    integral p^(power-1) p_2
       <=||p||_power^(power-1)||p_2||_power
       <=||p||_power^power,                          (EGR14)

because p_2=p*g_C. Therefore the row Taylor error in the density-power
balance obeys

    power |integral p^(power-1)(F_J-F_A)|
        <=C epsilon^2 kappa_C^2 ||p||_power^power.   (EGR15)

For a fixed kinetic copy amplitude, EGR12 requires only h>=C epsilon^2.
This is the local quantitative input for the companion coarse Gaussian
occupation theorem. Its finite-matrix amplitude telescope and absorption
are separate steps, not conclusions of a weak central-limit theorem.
The widened-Gaussian improvement was independently identified by the
alternative-mechanism worker while root derived EGR6--11.

## EGR5. What the comparison does and does not pay

EGR11 vanishes if epsilon^2/h0 tends to zero. It cannot by itself pass to
h0=0 at fixed epsilon, and it has no factor equal to the original sharp
profile's fidelity parameter. Any claim of a profile-sensitive improvement
needs an additional argument. The covariance-matrix surrogate may retain
a nontrivial coefficient/label covariance and all its true information
faces. It is not automatically favorable.

The inherited fixed-order small-jump diffusion note SD proves qualitative
Lindeberg compactness and finite-resolution occupation information. Here
EGR provides an explicit positive-resolution generator/information error,
using actual increment evenness. The genuine no-large-proposal reduction
still has probability exp(-C epsilon^(-2)). A direct original-profile
receiver classifier must pay its constants and its small separation
threshold; simply multiplying a logarithmic trace by that likelihood
factor does not close the target. No density or target Holder theorem is
claimed in this note.

## Source and review ledger

The displayed Taylor/perspective argument is derived here. For the local
finite-matrix density-power mechanism, the exact imported source is
Hao--Zhang, arXiv:2609.15534v1, Section 2.1, Lemmas 2.2--2.5 and Theorem
2.7, equations (2.8), (2.13), (2.17), (2.20)--(2.24):
https://arxiv.org/html/2609.15534v1 . Those complete statements and proofs
were opened and checked during this run. That paper concerns local Ito
processes; applying its telescope to EGR15 is a new remainder calculation,
not an asserted published nonlocal theorem.

SD: ../../fixed_order_small_jump_diffusion_occupation_20261027a.md,
blob 594586eb126f0f7e219687fdefefd6939fffda12, was recovered in this window.
Its exact physical normalization, true suppression cost and finite-resolution
limitation are retained. EGR does not supply SD's unresolved receiving-set
or original-profile bridge.
