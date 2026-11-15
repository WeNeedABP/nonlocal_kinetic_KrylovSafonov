# Audit of the compact-parent polynomial fine approximation

Date: 2026-11-15 UTC. Auditor: `/root/independent_route`.
Status: **CHECKED; NO_GAP_FOUND in the stated conditional scope.**

Audited CPF version 1,
`../notes/lag_compact_parent_polynomial_fine_approximation_and_its_native_tail_gate.md`,
blob `d1270639a0d174f3f426333ec7afe93c6d728c79`.
The actual native population has not been shown to meet CPF14.

## Classifier and polynomial estimates

The distance-ratio classifier equals the appropriate bit on its own
separated level set and has Lipschitz constant bounded by a fixed
multiple of the inverse separation. Empty level sets are handled by
the specified constant choices. The weighted displacement second
moment uses `sup_v g(v)|v|^2<infinity` and independence only of the
auxiliary Gaussian; it makes no moment or independence assumption
about the actual parent coordinates. This proves CPF3.

The tensor Bernstein probabilistic representation gives mean-square
spatial sampling error at most `d R^2/n`, hence the uniform error
in CPF4. Its coefficients lie in [0,1]. Summing absolute Bernstein
weights outside the cube gives exactly
`product_j max(1,|f_j|/R)^n`; the resulting total-degree bound is
`dn`. With `n=ceil(exp(5z/8))`, squaring the Lipschitz approximation
error yields `C_R exp(-z/8)`, as stated.

## Full tails for compact parent positions

On the compact-parent event, `|F|_infinity<=R_0+a+b'`. The
polynomial is therefore bounded by `(1+a+b')^(dn)` and its square
by `(1+a)^K(1+b')^K`, where `K=2dn`. Leaving the enlarged cube
forces `a>=1` or `b'>=1`.

For beta=3/4, `log(1+a)<=C_beta a^beta` for all a>=0. The exponent
comparison `5/8<3/4` absorbs the complete velocity polynomial
growth into half the endpoint ground; it gives a residual factor
`exp(-1/(2tau^beta))` when a>=1. For the Gaussian factor,
`K epsilon<=1` gives its uniform full exponential moment, and
`K epsilon^2<=1/4` absorbs its growth into one half of the Gaussian
tail when `|Z|>=epsilon^(-1)`. This proves CPF9 without discarding
any physical or Gaussian tail. The mass bound suffices after the
pointwise velocity-ground estimate; no density of the parent law
is used.

## Fine integration and the degree-independent current

CPF10 follows by inserting the constructed polynomial into the
global least-squares infimum. Reopened JBP
`8435117a14ed78899841d99957ccb64c3d01d5e1`, especially JBP12--18,
and fetched and read LFB v2
`c70dd6a3dca90da8b3718f11048982872a779bbe`.
The time change `t=T-exp(-z)` places the threshold error in one
fixed physical strip. Tonelli bounds its z integral by the
weighted fidelity divided by `b alpha`. At each fixed alpha the
classical residual is removed first, as required; the exponential
approximation error is integrable independently of the finite
prefix endpoint.

JBP16's positive lower bound applies independently at every finite
degree and every fixed fine floor, with constants independent of
that degree. Thus one can first apply it at `N=N_z` for each floor
and then integrate in z. This does not differentiate a varying
polynomial space or create a hidden degree-change face. A single
Gaussian epsilon can be fixed below the lowest floor of each finite
prefix before the native limit. The claimed conditional compact-
parent contradiction is valid at exactly that scope.

## Native tail interface

For arbitrary parent positions the bad-parent polynomial loss is
bounded by the nonnegative CPF12 quantity, while the good-parent
proof is unchanged. This yields CPF13. Each CPF12 integral is
finite at a fixed degree because the output ground absorbs every
polynomial, independent of unweighted position moments.

The required bound CPF14 is substantially stronger than tightness
or an ordinary polynomial position moment. The factor obtained by
maximizing `r^(2dn)exp(-r^beta)` indeed has logarithm of order
`n log n`. No native uniform tail control of that factor is supplied.
The note explicitly retains this gap and correctly distinguishes
one structural compact parent box from CPB's growing boxes.

OST's independently audited actual old-source annular lower bound
is compatible with these conclusions and explains why compact
births or an endpoint velocity ground alone cannot justify CPF14.
It does not, by itself, give a lower bound for the classifier's
optimal polynomial approximation defect. No such inference is
part of CPF or this audit.

The new established results are CPF10--13 and their explicit
unproved native tail interface. The authoritative target remains
unresolved.
