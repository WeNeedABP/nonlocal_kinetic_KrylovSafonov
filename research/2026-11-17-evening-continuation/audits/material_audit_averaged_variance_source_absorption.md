# Independent audit of sender-averaged variance-source absorption

Date: 2026-11-17 UTC. Auditor: `/root/material_time`.
Identifier: **AASC28**, version 1.
Verdict: **NO_GAP_FOUND in the fixed-regularization source improvement.**

Audited source: `../notes/root_averaged_variance_source_absorption.md`,
ASC28 v1, exact blob `9870481175f86d9f21dc627b0c05ac9355f09d49`.
The complete note and its complete MSC28 source were read. GMC28 and
DFG28 had already been independently reconstructed in this audit line.
The proof below checks the precise sender weighting, all-mark reserve,
source exponent and the limited endpoint conclusion.

## 1. Exact normalized moment Bregman divergence

For a normalized moment state S=(u,v), the variance is V=v-u^2.
Differentiating `(V+epsilon)^p` in (u,v), and using

    v_S-v_T=V_S-V_T+(u_S-u_T)^2+2u_T(u_S-u_T),

gives exactly ASC1. In particular the mean-shift square has the
RECEIVER coefficient p t^(p-1), while the centered-label variance
used later belongs to the actual SENDER. The orientations are
different and are correctly retained.

## 2. Weighted power co-coercivity

Scale s=rt in ASC3. After division by the common positive factor,
the desired assertion is ASC4. For r>=1, concavity of x^(2p)
with x=sqrt(r) gives

    r^p<=1-2p+2p sqrt(r),
    b(r)>=p(sqrt(r)-1)^2.

Also `1-r^(p-1)<=1-r^(-1)`, and therefore

    p r[1-r^(p-1)]^2
       <=p(r-1)^2/r<=4p(sqrt(r)-1)^2<=4b(r).

For 0<r<=1, the second derivative of -r^p on [r,1] is at least
p(1-p), so `b(r)>=p(1-p)(1-r)^2/2>=p(1-r)^2/4`.
After dividing the left side of ASC4 by r^(p-1), it is exactly

    p r^p[1-r^(1-p)]^2<=p(1-r)^2.

This proves the other side and the constant four. The equality
case r=1 follows continuously. Since p-1 is negative, s,t>=epsilon
implies `min(s,t)^(p-1)<=epsilon^(p-1)`, with the direction used
in the note. The improvement relies on the multiplier s on the
left; it is not a new uniform pointwise Hessian bound.

## 3. Average before applying Young

The exact label derivative difference is ASC5. Under the original
unnormalized sender posterior m_y, its centered label has second
moment `P_y V_S<=P_y s`. Keeping q inside the integral and using
q<=Lambda, the two pieces after `(a+b)^2<=2a^2+2b^2` cost at most

    8 Lambda p epsilon^(p-1) P_y[p t^(p-1)d^2],
    32 Lambda p epsilon^(p-1) P_y B_power(s,t),

respectively. The stated constant 40 in ASC6 is therefore valid
(it is not claimed sharp). No relation between q, the native
increment D and the sender label is assumed beyond the original
row bound.

Cauchy--Schwarz in the SAME measure q m_y, followed by scalar
Young, gives

    |integral q D Delta ell' dm_y|
      <=eta P_y B_g
         +(10 Lambda p/eta) epsilon^(p-1)
                                  integral q D^2 dm_y.

This is ASC7 with the correct coefficient. In particular there
is no posterior variance under an arbitrary source measure and
no replacement of the actual source by a receiving-normalized
population. The only averaging that produced s was the ordinary
sender label averaging, where it is an exact identity.

## 4. Retaining the reserve on all marks

MSC28's split `q=lambda/2+(q-lambda/2)` is algebraic on the same
prior and the same mark. Its first summand gives exactly
lambda D_h/4. The residual row stays in the positive interval
[lambda/2,Lambda-lambda/2], so GMC28 supplies the all-mark lower
clock for that summand without discarding a receiving gain.

The exact paired sender Bregman integral is D_h/2. Thus eta=lambda/4
in ASC7 spends lambda D_h/8 and leaves lambda D_h/8. The native
D^2 terms integrate to the actual full bracket measure. Gaussian
integration of the original sender kernel is one, explaining why
there is NO leverage or log-width factor multiplying that bracket.
The favorable receiving square remains explicitly present.

At fixed epsilon, the bounded tangent tests and their Gaussian
backprojections give the full stable paired majorant. The same
finite-annulus limit as in MSC/GMC is therefore legitimate. This
does not perform an unregularized subtraction of separate infinite
currents. The signed drift is independently bounded by
`2p epsilon^(p-1)` times its actual total variation, exactly as
stated.

The surviving discrete reserve is still a structural positive
multiple of the one used by GMC/DFG. Decreasing the covariance
amplitude structurally therefore absorbs the genuine backward
Gaussian derivative, and its resulting exponent C_*p remains
independent of epsilon. This checks the scope of ASC8.

## 5. Horizon and endpoint limitations

For fixed p,epsilon and gamma<1, the SAME native source measure
can be averaged in T by Tonelli. The integral of r^(-gamma) on
a bounded interval is finite, so this source payment is uniform
in the terminal Gaussian floor. This is the asserted gain over
MSC's epsilon^(p-2) bracket constant.

Literal receiving kills are additional. Their coefficients still
depend on the variance floor and cannot be replaced by the
ordinary sender variance averaging used in Section 3. The note
also retains the positive epsilon^p mass at the identity face.

The two elementary necessary inequalities for the age-dependent
floor schedule are

    beta p>gamma=C_*p,
    gamma+beta(1-p)<1.

Eliminating beta gives the stated necessary condition C_*<1.
This is only a schedule obstruction, not a sufficiency theorem
when C_*<1. In a genuine varying-floor argument the actual floor
derivative must also be retained; no such complete argument is
asserted by ASC28. Thus its final paragraph does not erase an
endpoint term or claim arbitrary-contrast closure.

## Supporting exact versions

- MSC28 v1: `11039302ef68962f96bc3bb8fcdb0cf55f3c1155`,
  `../notes/product_live_variance_bregman_source_absorption.md`.
- GMC28 v1: `84384f4090d427bf3c7e03e29db0a94ea8959f01`.
- DFG28 v1: `6c45f5ef67f64b5b5614a29d4c998a536cff4dde`.

Fixed authorized window: 2026-11-17 20:39:15--2026-11-18 04:39:15 UTC.
