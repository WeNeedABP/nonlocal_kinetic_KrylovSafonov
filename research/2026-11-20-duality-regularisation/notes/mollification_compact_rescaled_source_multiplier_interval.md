# Compactness of the rescaled fixed-core source multipliers

Date: 20 November 2026. Author: `/root/kinetic_mollification`.
Identifier: **CSM34**.
Status: corollary of the audited actual-source finite-jump lemma and the
aligned fixed-core dual. It isolates a compact, positive multiplier
regime; it does not prove a favorable current sign there.

Complete sources read: FJR34
**a0af6c20a9a60f2af23ddf1748d4f48c4c046728**, independently audited by
`/root/duality_bridge` at **e8cac87608b45d776104fdc95a9842ebc1615a56**;
ABD34 **3fd8291652fc0a88bc74a4100e04e9964a523882**;
FCM34 **75ce5366c717b56e11421cf8a0343d5546aae833**; FHK34;
and BHK34 **c5d23242e18393b6e62fc5cea0ace44c053789eb**, independently
audited by this author at **f3858efb8b60a2dbd130cb355ecff94b52fe1f8d**.
BHK's later change to M0>=max(1,c0) does not affect this calculation.

## 1. One fixed core level may satisfy all requirements

Before declaring the actual law, increase its structural height level
M0 to meet FJR's requirement as well as the relevant FHK or BHK sink
requirement. Then choose the fixed current age band h0 as in those
notes, and only afterward construct the feedback law and pass through
its finite parameters. FJR uses no mean-height or birth constraint on
the original law: it only needs the declared literal height stop,
the row bounds, the original native equation and full receiving
nonnegativity. Consequently it applies to the mean-only, birth-only,
and two-constraint versions once their actual laws have been constructed.

Write a_i=-G'(H_i), with the capped feature
G(H)=(1+theta M H/(M+H))^(-p), M=alpha^(-K), K>1. At every live
source of colour I, the fixed-core geometry gives

    H_I<M0,   H_(1-I)>=c/alpha-M0,
    c_(M0,theta) p<=d:=a_I-a_(1-I)<=theta p.       (C1)

The lower bound is the same one checked in ABD: the own derivative is
at least p theta/[4(1+theta M0)^2], whereas the opposite derivative is
at most C p alpha^(p+1). This estimate includes receiving heights beyond
the feature cap, since the cap derivative only reduces that opposite
derivative. The literal live source posterior is pure, s=1-2I.

## 2. The aligned source coefficient has one scale

For nonnegative height and birth multipliers, with absent constraints
represented by zero multipliers, the complete source coefficient is

    s m(t,z)delta_w^2 W_j,
    m=tau_H(T_*-t)+tau_B d/alpha.                 (C2)

On the objective horizon t<=T<T_*, define

    xi=alpha tau_H+p tau_B.

Then

    c xi/alpha<=m(t,z)<=C xi/alpha.               (C3)

This comparability keeps the actual own-height profile d(t,z). It does
not replace it by a constant inside a signed integral. Both coefficients
have the same sign on each live component, so no cancellation between
the two nonnegative global multipliers is possible.

## 3. The support function gives a normalized curvature upper bound

Let c_band be the actual fixed-band passive coefficient and let A_j be
the controlled original annulus. Its exact residual is

    R=c_band-s m delta_w^2W_j.

The control interval contains [-lambda/2,lambda/2], so the one-half
support is at least lambda |R|/4. On a near-minimizing dual sequence
responsible for the fixed negative current gate, the bounded reference
current and objective bound therefore give

    int M int_(A_j)|R|nu dt<=C_band+o(1).

The same deterministic fixed-band envelope bounds the integral of
|c_band|. Thus C3 proves

    E int_0^(T wedge tau_I) A_Wj/alpha dt
          <=C_band/xi+E_ext,j/alpha+o(1).         (C4)

Every full receiving exterior debt is retained. Its normalized value is
sent to zero in the original j-first passage at fixed native parameters.
Finite quadratic control penalties contribute only their explicitly
vanishing support error; no hard-dual attainment is required.

## 4. FJR rules out an unbounded rescaled multiplier

FJR gives a positive lower bound c_FJR on the left side of C4, uniformly
over these actual laws in the admissible limiting regime. Consequently

    xi<=C_band/c_FJR                              (C5)

after reducing constants to retain all finite-stage errors. In particular
xi cannot tend to infinity. This upper bound requires no positive source
allowance. It applies to:

* mean-only FHK: xi=alpha tau_H;
* birth-only BHK: xi=p tau_B;
* aligned two-constraint FHK/GBC: xi=alpha tau_H+p tau_B.

FCM and ABD separately prove that a fixed negative current gate excludes
xi tending to zero. Therefore every remaining negative-gate sequence
lies, after the stated passages, in

    0<c_<=xi<=C_<infinity,                        (C6)

with structural constants depending on the declared fixed geometry and
height/age thresholds. The unscaled multipliers may still diverge as
1/alpha or 1/p. Source costs of order alpha or p can therefore have a
nonvanishing dual product.

## 5. What has and has not been gained

C6 removes both the small rescaled mode and the unbounded rescaled mode.
The latter exclusion uses genuine finite original-law intensity changes,
an explicit two-jump full-phase reference coupling, and a newly derived
height estimate; it does not rely on generic phase density bounds or on
exact parallel-fibre coverage.

The remaining native normalized height curvature is generally O(1),
not o(1). Neither the vanishing unscaled birth nor the vanishing unscaled
curvature permits discarding its product with the multipliers in C6.
A complete solution still needs a favorable constrained-current
comparison on this positive compact interval, or an additional matched
source estimate that makes the normalized curvature vanish there.
