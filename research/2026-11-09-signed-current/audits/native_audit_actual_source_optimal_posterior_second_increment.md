# Independent audit of the actual-source optimal-posterior second increment

Date: 2026-11-09 UTC. Auditor: `/root/native_regularization`.
Source: `../notes/actual_source_optimal_posterior_second_increment.md`,
blob `4c9c87d0b9046441de799182cc14574cc4e430f0` (PSO).
Verdict: **NO_GAP_FOUND in the stated operator-obstruction scope**.

This audit independently reconstructs the new PSO argument. The periodic
resolvent identity in PSR and the quantitative posterior interpolation in
QSR were also read and checked at their exact interfaces. It does not
certify a counterexample to the repository target. PSO supplies neither
a common native folded field nor a fixed-horizon near-bit budget tending
to zero, and the source note explicitly retains that distinction.

## 1. Uniform copied-test corrector

The resonance is exact: with `h=e^sigma/c_sigma`,
`h L_nu f(v/e)=A f(v/e)`. If `a=L_nu F` and
`u-q A u=q`, then applying `Id-h q_e L_nu` to
`F+h u(v/e)a(v)` cancels its two first-order terms. The product
commutator obeys

    int min(|w|/e,1) min(|w|,1) |w|^(-1-sigma)dw
           <= C(1+e^(1-sigma)),   1<sigma<2.

Its residual is therefore `O(h e+h^2)`. The full actual resolvent is
a sup-norm contraction. Applying the same computation to `g=R u`
gives the second-resolvent expansion in PSO8. Bounded derivatives of F
through order four suffice for all the displayed `L_nu a` and
commutator norms; no uniform derivative of `q_e` is used.

For a bounded output test, `F=C psi` has these derivative bounds
uniformly in `||psi||_infinity<=1`. Averaging a fixed periodic corrector
against the compact smooth receiver costs `O(e)` by integration against
its bounded periodic primitive. These facts prove the TOTAL-VARIATION
statements PSO10, uniformly over copied bounded tests and spatial
translates. The coefficients are `bar u` and `bar u+bar g`; their second
difference is `bar g-bar u=bar H`, without an extra factor two.

The sign identity from PSR is correct. Set `T=q^(-1)-A` and
`u=T^(-1)1`. Then

    <1,Ru>-<1,u>=<u,q^(-1)u>-<1,u>=<u,A u><0.

Strictness follows because a constant u would force q constant.

## 2. Actual transport, source time, and the cap

The uniform upper stable bound gives
`E|V_t-v|<=C t^(1/sigma)` when `sigma>1`, using the large-jump and
bounded-jump martingale split. Consequently replacing actual position
by `x+t v` costs `C t^(1+1/sigma)` after the fixed copy. The remaining
collision difference at position `x+t v` may be replaced by its value
at x with cost `C t^2`: keep the INITIAL v as a bounded parameter,
integrate one spatial derivative, and apply the actual velocity Dynkin
formula to that smooth copied test. This proves PSO11 without changing
the physical row or differentiating its phase dependence.

For the collision kernel `K_(e,t)`, the full even collision generator
acting on the copy gives both its L1 norm and its spatial derivative
norm bounded by `C t`. The killed first-source calculation tests
`kappa(v)K_(e,t)(x,o)`. Its three terms are precisely
`v kappa partial_x K`, `(L_q kappa)K`, and
`-kappa bar kappa K`. They prove the `C t|s-s'|` source-time estimate
in PSO13, separately for the original colors. In particular, the
survival term is present and no derivative of the continuation law is
asserted.

At a birth-strip edge the affected physical-time interval has width
at most the age t and the collision kernel has L1 norm `O(t)`, so the
edge contributes `O(t^2)`. After exponential or gamma-two averaging,
these estimates give the error in PSO14. The true terminal phase can
be compared with the uncapped extension in total variation by its
actual tail mass, respectively `exp(-(T-b)/h)` and
`(1+(T-b)/h)exp(-(T-b)/h)`. This is a comparison of two complete
measures, not an identification of their endpoint phases. Division by
h is bounded by the stated `C h^(-2) exp(-(T-b)/h)` remainder.

## 3. Replacement by the current optimal loss

The reference-weighted QSR interpolation and its own-weighted variant
are both valid. On the inner ball of radius
`L=epsilon^(-1/(m+beta))`, the sup error is smaller than the polynomial
reference lower bound for sufficiently small epsilon; hence `p<=2q`
there. On the complement, the identity
`p(u-beta)=(p_1-q_1)-beta(p-q)` pays the own-weighted square by the
weighted L1 difference. The result is `O(epsilon^(1+gamma))`, not only
an L1 posterior error. Initial-time scalar normalization preserves the
posterior and avoids an artificial birth-edge difference quotient.

For `u=posterior(mu C)`, `v=posterior(nu C)`, and the extended birth
posterior beta, conditioning each original tag gives exactly

    mu[(I-u)^2-(I-beta)^2]=-mu|u-beta|^2,
    B [(I-u)^2-(I-beta)^2]= B |u-beta|^2,
    nu[(I-u)^2-(I-beta)^2]
        =nu[(u-beta)^2-2(v-beta)(u-beta)].

QSR and Cauchy--Schwarz thus give PSO17 with error
`O(h^(1+gamma))`. There is no linear error of order `sqrt(h)` divided
by h. The nu-weighted square of `u-beta` is paid by the receiving refit
and the nu posterior's own comparison to beta. Postbirth fibers and
the actual cap retain their distinct measures.

## 4. Free-flight second action

After changing the observed time `s+t` back to the actual birth time s,
the free-flight density has first and second age derivatives obtained
by placing `-v partial_x` and `v^2 partial_x^2` on the fixed copy.
The receiver velocity is compact. The needed global relative spatial
derivative bounds for this fixed copy hold for the genuine kinetic
kernel and are preserved by positive convolution.

For this input I checked the primary source directly:
Hou--Zhang, *Heat kernel estimates for nonlocal kinetic operators*,
arXiv:2410.18614v1, Theorem 1.1(i)--(ii) at unit time and Remark 1.3,
<https://arxiv.org/html/2410.18614v1>. The matching positive profile
in the lower and all-order derivative upper bounds gives bounded
relative derivatives. Exact Fourier scaling supplies the fixed-age
version; the printed time prefactor is not needed here. This source
concerns the additive observation, not the arbitrary physical row.

Writing the quadratic risk density as `p_0 p_1/(p_0+p_1)`, the
relative first and second bounds imply `|r_0''(t)|<=C B(total)`.
The signed exponential/gamma-two age law has zeroth and first moments
zero, so its action on this risk is `O(h^2)`. Its deterministic-age
posterior refit to beta is `O(t^(1+gamma))` by the same copied-birth
interpolation, including the shifted postbirth strip. The exact
projection identity then proves PSO19. No time derivative of a Borel
posterior is taken.

## 5. Collision sign and strictly positive coefficient

For the common translation-invariant `L_nu`, symmetry and conditioning
at the incoming observed phase give

    sum_i int (i-beta)^2 L_nu(P_B)_i
      =int P_B(do) int |beta(o+(0,w))-beta(o)|^2 nu(dw).

This has the positive sign in PSO20. Paired small-mark differences are
integrable using the fixed copy scores; bounded losses pay the full
large-mark tail. Combining it with `bar H<0`, PSO15, and PSO17--19
gives the positive limit of MINUS the current-loss second-prior action,
as claimed in PSO6.

The genuine-copy nondegeneracy argument also checks. If the posterior
of two translates at `+/-a_x` were independent of v, the conditional
velocity law of their common kernel would be `2a_x`-periodic in x.
Its mean is continuous by the relative spatial derivative bound and
the finite first moment, so it would be bounded. Direct differentiation
of the characteristic function gives

    E[V exp(i xi X)]
      =-i C sign(xi)|xi|^(sigma-1)+o(|xi|^(sigma-1)),
    C>=A_0 c_sigma tau_*^sigma>0.

The compact even receiver contributes zero first derivative at zero;
the optional oblique stable-tail Student contributes with the SAME
sign. A bounded conditional mean and finite `E|X|` would instead give
`O(|xi|)`, contradicting `1<sigma<2`. Hence a compact observed set and
a fixed nonzero-mark annulus have strictly positive dissipation.

Actual first births remain spatial translates of the same killed
source law. Their normalized displacement from their initial anchors
is `O(b^(1+1/sigma))`, using the original stable upper estimate and
the uniform lower source mass. Fixed-copy bounded derivatives transfer
this to compact uniform convergence of the colored densities and
posteriors. Choosing one sufficiently small FIXED b preserves the
positive compact contribution. This establishes PSO7 uniformly in e.

## 6. Exact conclusion

PSO rules out a uniform vanishing bound for
`-B(R_h^T-Id)^2 C(current optimal copied loss)/h` on this general
actual first-source class, even at a fixed positive genuine copy age.
All constants keep `sigma>1`, the fixed copy, source parameters,
nonconstant periodic q, source strip, and terminal gap as dependencies.

The two favorable refit squares being smaller than first order does
not erase the surviving optimal-risk action. The example does not
have the additional common native folded field or shrinking native
fixed-horizon budget. A full native signed identity remains a possible
route and is not excluded by this audit.

Frozen supporting inputs checked:

- PSR `8f917f560f1fcf41b868c7738746a5b7e46fce31`.
- QSR v2 `021ee2f2971ff65903a2f6c544bf7c9f722fa710`.
- SCW `6cb0c6842ea7db8081ee4385c8851b937975a7bb`.
- TFV `68c81526cb857e6d7cbc8a123e24260e9ea595f0`.

