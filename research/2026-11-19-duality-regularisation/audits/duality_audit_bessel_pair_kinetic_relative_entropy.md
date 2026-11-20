# Independent audit: kinetic relative entropy of the original/Bessel pair

Date: 2026-11-19. Auditor: `/root/adjoint_duality`.

Reviewed source:
`../notes/challenge_bessel_pair_kinetic_relative_entropy.md`, Git blob
`3a2f9c2341e592457f00e3a39e6ae46c079be981`.

Audit result: **NO_GAP_FOUND in the stated auxiliary estimates.** The review
reconstructs the covariance comparison, the two-solution auxiliary identities,
the weighted endpoint calculation, and the fixed-scale passive-label claim.
It does not establish a physical-time entropy inequality or the target theorem.

## 1. Covariances and the all-prior comparison

In each coordinate, the covariance has determinant `h^4`; its inverse velocity
entry is `2/h`. Its derivative divided by two is

    B(h) = [[3 h^2, -h], [-h, 1/2]].

After scaling the spatial variable by `h`, its eigenvalues are
`(7-sqrt(41))/4` and `(7+sqrt(41))/4`, both positive. Thus the Gaussian
convolutions solve the same positive, spatially constant auxiliary diffusion.
No physical-time Markov assertion is being used here.

Adding velocity covariance `q I` gives the determinant factor
`(1+2q/h)^d`. The inverse covariance decreases in the positive-matrix order,
so the ratio of the broader Gaussian to the narrower one is at least
`(1+2q/h)^(-d/2)` at every point. Integrating only `0<q<=h/2` against the
Gamma shape-`b`, rate-`m` mixture gives exactly

    g_h >= 2^(-d/2-b) exp(-1/2)/Gamma(b+1) (mh)^b mu_h,

when `mh<=1`. Convolution against any finite nonnegative original measure
preserves this pointwise bound. A density, phase moment, or nonconcentration
assumption on that measure is unnecessary. The bound goes in the stated
direction only.

## 2. Entropy identity without a moment assumption

For positive densities `u=mu_h`, `v=g_h` evolving by the same auxiliary
diffusion, direct differentiation of `F(u,v)=u log(u/v)` gives

    -d/dh integral F(u,v)
       = integral u |grad log(u/v)|^2_B.

There is no factor of two in this logarithmic identity. Equal masses make
the relative entropy nonnegative. Its negative integrand is bounded in
absolute value by `v/e`, while its positive part is bounded using the
pointwise upper bound for `u/v`. Hence the entropy is finite at every
positive auxiliary time under review.

Gaussian convolution also gives, for any finite nonnegative measure `rho`,

    integral (S_h rho) |grad log(S_h rho)|^2
       <= mass(rho) trace(Q(h)^(-1)).

This follows from conditional Jensen applied to the Gaussian score, not
from a moment of `rho`. The cross score has carrier `u` and is bounded by
`sup(u/v)` times the corresponding Fisher integral with carrier `v`.
Consequently both sides of the differentiated identity are locally
integrable for auxiliary time bounded away from zero. Truncated relative
entropy and expanding mass cutoffs justify the identity without assuming
finite ordinary entropy or a finite velocity moment. Equivalently one may
apply the finite-relative-entropy diffusion identity starting at any
positive time and then use the displayed score bounds.

The source's proposed future functional containing `H(g_h)` needs its own
finiteness or renormalization argument: an arbitrary finite prior can have
infinite negative ordinary entropy. The note does not assert that functional
is already defined or that its physical derivative is controlled, so this is
an explicit future obligation rather than a gap in its present conclusions.

## 3. Auxiliary weights and endpoints

For `theta>0`, integration by parts gives

    integral_epsilon^H h^theta I(h) dh
      = epsilon^theta D(epsilon) - H^theta D(H)
        + theta integral_epsilon^H h^(theta-1) D(h) dh.

The lower boundary tends to zero because `D(epsilon)=O(log(1/epsilon))`.
Integrating the logarithm gives the precise `b/theta` term in (R11).
This checks the all-prior bound for every strictly positive auxiliary
power, including `theta=b=1-sigma/2`. It supplies no bound at `theta=0`.

For the power perspective `P_q=integral v(u/v)^q`, the chain rule gives

    -P_q' = q(q-1) integral v (u/v)^(q-2)
                                      |grad(u/v)|^2_B.

The upper envelope is `C M (mh)^(-b(q-1))`. Its weighted integral closes
exactly under `theta>b(q-1)` and produces the factor
`theta/(theta-b(q-1))` in (R15). At equality the envelope is not integrable;
the note correctly makes no endpoint assertion. Choosing `q` close to one
does not allow an unweighted estimate by taking a limit without tracking
the factors and boundary term.

## 4. Fixed-scale coefficient label

At one fixed Bessel scale, both `g_h=S_h g` and
`B_h=S_h(A g)` solve the same auxiliary equation. Applying the quadratic
perspective componentwise gives

    -d/dh integral g_h |B_h/g_h|_F^2
       = 2 integral g_h |grad(B_h/g_h)|^2_B.

The matrix quotient remains elliptic because it is a conditional average
of the original elliptic matrix. Its energy is at most
`d Lambda0^2 M`, so the stated time-integrated dissipation is valid. No
source row is changed. This argument does not apply to a moving Bessel
scale whose numerator changes with the scale.

## 5. The unresolved carrier and physical derivative

The logarithmic relative-Fisher estimate has carrier `mu_h`; the finite
matrix flux has carrier `g_h`. The proved comparison is
`mu_h <= C(mh)^(-b) g_h`, which transfers `g_h`-weighted estimates to
`mu_h` with a cost. It does **not** transfer an estimate paid under `mu_h`
to one paid under `g_h`.

Thus (R11) cannot by itself absorb a physical cross term requiring

    integral g_h |grad log(mu_h/g_h)|^2.

Nor does a weight `h^b` repair a change of carrier without another
inequality. The note preserves this issue by leaving the complete
physical-time derivative and its coercivity unresolved. That is the next
concrete mathematical test.
