# Exact capture-budget comparison for the quantile envelope

Date: 26 October 2026. Author: `/root/assignment_coupling`.
Status: elementary auxiliary argument, self-checked. The numerical use below
is diagnostic only. Inputs: WRC1--4 in
`whole_remainder_quantile_coupling_20261026b.md` and UBA1--3 in
`unequal_mass_barycentric_assignment_20261026b.md`.

## QBC1. The exact scalar tradeoff at a fixed angle

Fix `1<sigma<2`, `lambda<Lambda`, and put `e=Lambda-lambda`,
`p=1/sigma`. Fix a sufficiently smooth angular profile g, one angle z,
and an exact common-floor coupling rule whose action PER UNIT floor
intensity is `J<=0`. The rule may be UBA, KP6, KP13, or any other
admissible finite common control. Its intensity-c action is exactly cJ.
Let

    P=integral_0^infinity [delta_r^2 g(z)]_+ r^(-1-sigma) dr,
    E=integral_0^infinity sup_(0<=u<=r)[delta_u^2 g(z)]_+
                                                   r^(-1-sigma) dr.

Assume both are finite. Always `0<=P<=E`. Logarithmic angular profiles
with bounded smooth Gaussian corrections satisfy finiteness: the small
radius envelope is O(r^2), and the large radius envelope is O(log(2+r)).

The full common floor with independent mismatch gives the jump upper bound

    lambda J+e P.                                      (QBC1.1)

Reserve c for capture and b>0 for shared additive noise, with b+c<lambda.
Put `a=lambda-b-c>0` and

    C(a)=[(a+e)^p-a^p]^sigma.

WRC gives the alternative upper bound `cJ+C(a)E`. Their EXACT difference is

    (cJ+C(a)E) - (lambda J+eP)
       = (b+a)|J|+C(a)E-eP.                            (QBC1.2)

Thus the smaller tail coefficient is not by itself an improvement: it must
pay both the running-envelope increase and the lost capture floor. This
comparison is about two proved upper bounds, not their unknown optimality
among all couplings or the actual sign of the full generator.

## QBC2. A necessary condition and a strict-gain criterion

The function C(a) is strictly decreasing in a>0. This follows because
`(a+e)^p-a^p` has derivative
`p[(a+e)^(p-1)-a^(p-1)]<0`.
For a fixed positive b, every admissible a is less than lambda-b.
Consequently, if

    C(lambda-b) E >= eP,                               (QBC2.1)

then (QBC1.2) is nonnegative for EVERY reserve c in (0,lambda-b).
This is a concrete obstruction to improving this particular fixed-profile,
fixed-common-control upper bound by the WRC envelope. It is not an
obstruction to a different profile, the signed rank integral, or the target.

Conversely, when E=P>0, the comparison is strictly favorable for a small
enough a, with a legitimate positive baseline: take b=a and c=lambda-2a.
For `0<a<=e`, concavity gives

    (e+a)^p-e^p <= p e^(p-1)a,
    e^p-[(e+a)^p-a^p] >= a^p-p e^(p-1)a
                                  >=(1-p)a^p.

Since `0<[(e+a)^p-a^p]/e^p<1` and sigma>1,
`1-u^sigma>=1-u` implies

    e-C(a) >=(1-p)e^(1-p)a^p.                         (QBC2.2)

For general E>=P, (QBC1.2) with b=a therefore obeys

    difference <= 2a|J| -(1-p)e^(1-p)a^p P +e(E-P).    (QBC2.3)

In particular, if E=P>0 and

    0<a<lambda/2,  a<=e,
    a^(1-p) <= (1-p)e^(1-p)P/(4|J|)                  (QBC2.4)

(with the last restriction omitted if J=0), then the difference is at most
`-(1-p)e^(1-p)a^p P/2<0`. Every such choice has b,c,a strictly positive
and falls under WRC4's finite-proposal implementation. The improvement
can be very small and supplies no absolute negativity by itself.

## QBC3. Changed finite experiment

`quantile_envelope_profile_comparison_20261026b.py` performs one fixed
sigma=1.5, contrast-two comparison. It takes the saved sigma-one product
profile and changes only its logarithmic base to `(1+sigma)log(1+z^2)/2`.
The tested shared baseline is b=.001, with capture reserves .125, .25,
.5, .75 and .875. The floor rule is reoptimized by finite product transport,
KP6 and KP13 at each existing angular point; both residual integrals use
the same positive-log-radius quadrature and the envelope is a running maximum.

The observed ratios E/P ranged from 1 to 1.493804. The old full-floor
independent-mismatch sampled margin was -181.824542. The best fixed reserve
among these choices was c=.5, with margin -84.100315; no positive sign
was obtained. This reused profile is poorly adapted to sigma=1.5. These
large negative numbers are finite diagnostic margins, not lower bounds
on any continuum optimum.

The subsequent `quantile_assignment_policy_20261026b.py` is a changed
policy optimization: it may choose the old construction or any tested WRC
reserve separately at each sampled angle, and enforces the running-envelope
constraints in the profile LP. It completed ten iterations in about 74
seconds, with final reconstructed sampled margin -1.176201. The LP objective
was -1.140052; the discrepancy is retained rather than suppressed. Large
quadrature weights and floating feasibility are not certified. The final
policy used the old construction at 79 of 103 points and WRC at 24 points.
No contracting sampled profile was found. Cell quadrature, radial/angle
meshes, truncation tails, and positive exponent errors remain unverified.
This finite negative result is not an impossibility theorem.
