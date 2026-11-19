# Independent audit of the sheared Bessel three-density ledger

Date: 2026-11-19. Auditor: `/root/kinetic_mollification`.

Candidate: `../notes/challenge_sheared_bessel_three_density_ledger.md`,
frozen Git blob `47a7da9f7dcf89165252625868829279c1a38a6d`.
Dependency: `../notes/root_bessel_reciprocal_source_bound.md`,
frozen Git blob `16b355f6f9e7ebe0b444a5687b4eab15ff7aa25c`.

Verdict: **NO_GAP_FOUND in the asserted auxiliary identities, comparisons,
and source estimates, and in the smooth physical ledger.** The full
physical collision inequality (T14) is explicitly an unproved obligation.
This audit does not extend a smooth chain rule to arbitrary weak priors.

## 1. Commutator and rectangle signs

For `J_l f(x,v)=integral Psi_m(w)f(x+l w,v-w)dw`, differentiation gives

    partial_l J_l f = integral Psi_m(w) w.grad_x f(x+l w,v-w)dw
                    = [T,J_l]f.

The sign is positive: the multiplier v in `T J_l` differs from the
multiplier `v-w` in `J_l T` by w. The kernel is even, so J_l is
self-adjoint on phase Lebesgue measure. Its added random displacement is
`(-l W,W)`, as used throughout the candidate.

For

    Q=h^p [[2h^2,-h],[-h,1]] tensor I_d,

I reconstructed the inverse

    Q^(-1)=h^(-p) [[h^(-2),h^(-1)],[h^(-1),2]] tensor I_d,

the auxiliary matrix `B=Q'/2`, and the physical Gaussian commutator
`C=h^(p+1) Delta_x-h^p D_x.D_v`. In the entropy Hessian tensor (T8),
the eta term is `grad z tensor grad z/(1+z)` and the perspective term
is `w q(q-1) z r^(q-2) grad r tensor grad r`; both have the displayed
positive sign.

At fixed h the physical moving-observation term is R, whereas the
auxiliary derivative contains kappa R. Subtracting `kappa^(-1) partial_h`
therefore cancels the whole term exactly. The weight reaction becomes
`-kappa^(-1) w' P_q`, favorable for an increasing weight. Integrating
this operator on `[t0,t1] x [epsilon,H]` places
`kappa^(-1) integral Phi_epsilon dt` on the left, with a positive sign.
There is no discarded absolute `1/h` reaction.

## 2. Schur target and its precise status

Direct subtraction gives (T12). For its augmented matrix the rescaled
two-by-two block is

    [[a0,-b0],[-b0,a-c0]].

Since `a0>0`, positivity is exactly `a>c0+b0^2/a0`. A strict margin
controls `h^(p+1)|xi|^2+h^(p-1)|eta|^2`. Thus the claimed implication
from the signed collision estimate (T14) to coercivity is correct.

This calculation does not establish (T14). In particular, ellipticity
of A_h relative to g_h cannot be read as ellipticity relative to z_h,
and the nonlocal first variation U_h remains inside the actual
collision. The candidate states both limitations explicitly. Multiplying
Q by a fixed amplitude scales B and C by that amplitude; it also changes
the Gaussian comparison constants, as the candidate notes.

## 3. The sheared reciprocal and common-source bounds

Use coordinates `(y,v)=(x+l v,v)`. This map has determinant one and
turns J_l into convolution by Psi_m in v at fixed y. Its velocity
direction in the original coordinates is `E_l=(-l,1)`. Consequently

    E_(kappa h)^T Q^(-1) E_(kappa h)
      =(kappa^2-2kappa+2)h^(-p) I_d.

The conditional Gaussian variance at fixed y is the inverse of this
matrix, so (T16) is exact. Positive disintegration of an arbitrary
finite prior gives a positive Gaussian mixture on each such fiber;
no original moment or density assumption is used.

I inspected the dependency's reciprocal-kernel proof. Its near ball
uses the sharp small-ball bound; each dyadic annulus contributes a
uniform constant by radial comparability; fixed-size tail cubes use
the exponential kernel tail. The fiberwise argument therefore remains
valid after this determinant-one coordinate change. This proves (T17),
including the logarithmic and bounded-kernel dimensions.

With `w=M_m(epsilon_h)^(q-1)`, one has `w ||r||_infinity^(q-1)<=C`.
Retaining one unsupremised ratio in

    J_l r^q <= ||r||_infinity^(q-1) J_l r

gives the logarithmic bound for the negative perspective source term.
The positive perspective derivative is bounded. Finally
`||z_h||_infinity<=M ||G_Q||_infinity`, so the eta derivative costs at
most `C_M[1+|log h|]`. Probability convolution by `S_h^*` preserves
this bound. This checks (T19) for bounded original mass, common signed
original source, and fixed positive parameters. An independently
inserted source in z would not have this certificate.

## 4. Exponential carrier mismatch

At the point prior and `(x,v)=(0,e)`, with |e|=1, the integral defining
g_h over `|w-e|<=c h^(p/2)` is bounded below by a positive Bessel
density times the Gaussian normalization and the ball volume. This
gives (T21). For z_h, its Gaussian exponent is

    (2h^p)^(-1)
      [kappa^2 |w|^2+2kappa w.(e-w)+2|e-w|^2].

The bracket equals
`a_kappa |w+(kappa-2)e/a_kappa|^2+kappa^2/a_kappa`.
The probability normalization of Psi_m then gives (T22), and division
gives (T23). Thus no fixed polynomial bound in h transfers g_h to z_h.

## 5. Sharp entropy transfer scale

Couple the same original prior and the same Bessel variable W before
discarding the latent variables. The two conditional Gaussians differ
by the deterministic mean displacement `(-kappa h W,0)` and have the
same Q. Their relative entropy in either orientation is
`kappa^2 |W|^2/(2h^p)`. Since `E|W|^2=db/m`, data processing proves
(T24) for arbitrary finite priors, with the stated mass factor and no
prior moment assumption.

For the point prior, project to `Y=x+kappa h v`. Under z_h this is
Gaussian with covariance `a_kappa h^(p+2) I_d`; under g_h it is that
Gaussian plus `kappa h W`. The variance ratio is `1+rho_h` with
`rho_h=b kappa^2/(m a_kappa h^p)`. The maximum-entropy property of a
Gaussian at fixed covariance, followed by data processing, gives
`D(g_h||z_h)>=d[rho_h-log(1+rho_h)]/2`. This establishes (T25) and
the matching h^(-p) order in that orientation.

The cancellation is therefore a valid new structural identity. The
candidate correctly retains, rather than erases, its remaining
physical carrier and collision obligations.
