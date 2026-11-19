# Actual-velocity centered own envelopes: no penalty source and a conditional-row budget

Date: 2026-11-19. Author: `/root/kinetic_mollification`.
Status: auxiliary extension of the current conditional-Jensen ledger.
Independent audit requested. No unrestricted regularity theorem is claimed.

The Galilean full-phase envelope and its exact penalty cancellation are
ALREADY in JSE, `research/2026-11-04-window/core_joint_stable_envelope_actual_law.md`,
blob `e63712914b06e38720522aef1134762d1bae7f0c`, and OEG,
`research/2026-11-04-window/regularization_upper_core_ordered_envelopes.md`,
blob `071c35ad2341df54ff0f8a12f5eabbf892149953`. Both complete files were
read. The extension here applies the present own-envelope conditional
forecast-row construction to that geometry, with its precise Bihari
cost. The all-order small-spatial-gap native gate was also already
proved conditionally by VSG32, blob
`d886512797f8cd866949ad27751d2138b5a099c5`; it must not be announced anew
as a full velocity Holder theorem.

## 1. Full-phase envelope and exact physical comparisons

At one fixed classical stage let `0<=g_i<=M`, i=0,1, with original
full receiving fields and source

    (partial_t+v.grad_x+L_(k_i))g_i<=s,
    lambda<=k_i(t,x,v,w)=k_i(t,x,v,-w)<=Lambda,
    s>=0.                                                   (V1)

All active contacts under discussion must lie in the original source
region. Take `c(t)=T_*-t`, Q,B>0, and write the actual forecast as
`Y=X+cV`. Define

    U_i(t,Y,V)=inf_(a,v) [g_i(t,a-cv,v)
                         +Q|Y-a|^2+B|V-v|^2].              (V2)

At a true contact let `x*=a-cv` and let P be the displayed penalty.
Then `g_i(x*,v)+P=U_i`, `P<=U_i`, and

    |v-V|<=sqrt(U_i/B),
    |x*-X|<=sqrt(U_i/Q)+|c|sqrt(U_i/B).                    (V3)

Positive Q,B and the bounded nonnegative input make every infimum
attained when the input is continuous. For a local classical input
with only Borel exterior, low contacts are first confined inside the
classical source buffer by (V3); the same finite-compact construction
and original-tail restoration as JSE/OEG applies. No Borel exterior
extremum is assumed attained without this localization.

At fixed `(Y,V,a,v)`, differentiating in t follows the original kinetic
direction because `(a-c(t)v)'=v`. Thus at differentiability points
`partial_t U_i=T g_i` at any active contact. This is the exact output
kinetic derivative in the forecast chart.

A physical velocity jump w changes `(Y,V)` by `(cw,w)`. Use the input
competitor `(a+cw,v+w)`. Its original position is still x*, and BOTH
penalties are unchanged. Consequently, with

    a_w=delta_(cw,w)^2 U_i(t,Y,V),
    d_w=delta_w^2 g_i(t,x*,v),
    G_w=g_i(t,x*,v+w)+P-U_i(t,Y+cw,V+w),

one has `G_w>=0` and

    d_w-a_w=G_w+G_-w>=0.                                  (V4)

The finite-stage bounded fields make every large-mark receiving gap
integrable. At an Alexandrov twice-differentiability point of U_i,
the original classical curvature and the output curvature are both
locally integrable against the stable measure. The semiconcavity/BV
argument in the existing mollification notes supplies their local
source-space L1 interpretation before convolution.

For the widened row `q*=m-(Lambda/2) sign(a_w)`,
`m=(Lambda+lambda)/2`, the same scalar algebra as the bounded-penalty
note gives

    q* a_w-k_i d_w
       <=-(lambda/4)(|a_w|+|d_w|)
                         -(3lambda/4)(G_w+G_-w).           (V5)

For verification, put D=d_w-a_w>=0. The difference between the left
side's elementary upper bound and the right side in (V5) is at most
`(Lambda/2-lambda/4)(|d_w|-|a_w|-D)<=0`.
Thus the penalty creates NO positive source, at any stable order.
All original curvature and full receiving gaps remain favorable.

## 2. Smoothing and the common conditional forecast row

The output envelope is semiconcave with quadratic form
`Q|dY|^2+B|dV|^2`. In particular

    delta_(cw,w)^2 U_i<=2 K(t)|w|^2,
    K(t)=Q c(t)^2+B.                                      (V6)

Mollify in `(Y,V)` with a fixed compact probability kernel supported
where `Q|dY|^2+B|dV|^2<=eta^2`, obtaining V_i. The transport is
`partial_t` in this chart, and the physical jump direction is constant
in the spatial variables at each fixed time, so both linear operations
commute with this convolution. The square-root estimate gives the
same guarded low-contact implication as in the earlier notes, with
`sqrt(U_i(shift))<=sqrt(V_i)+2eta`.

The source is first convolved at the Alexandrov/BV level. Minimizing
the averaged output curvature introduces its existing spatial
mollification Jensen debit. With the SCM exponents beta>0 and theta_0
from that source it is bounded by

    C Lambda K(t)^(sigma/2)
                         eta^beta(V_i+eta^2)^theta_0.       (V7)

Now retain the immutable own label I, actual V, and honest alive
record. Conditional on the conservative Y marginal, set

    A=E[alive delta_(cw,w)^2 V_I(t,Y,V)|Y],
    Cabs=E[alive |delta_(cw,w)^2 V_I(t,Y,V)||Y],
    H=E[alive V_I(t,Y,V)|Y].                              (V8)

The same two scalar bounds as in the audited own-envelope note are

    0<=Cabs-|A|<=4 min(K(t)|w|^2,H).

Hence the extra conditional-label cost is

    J_tag=(Lambda/4)integral(Cabs-|A|)nu(dw)
         <=C_(d,sigma) Lambda K(t)^(sigma/2)
                                             H^(1-sigma/2). (V9)

All fiber dimensions, including the actual velocity V, are retained
inside this conditional expectation. The coefficient depends only on
`(t,Y,w)` AFTER this averaging; it is not a different coefficient for
the two tags.

At fixed positive inner/outer mark radii and fixed smooth sign
parameter, the finite-proposal construction of
`mollification_own_envelope_conditional_jensen.md` applies verbatim
to the enlarged state `(I,Y,V,alive)`. Its baseline has the physical
jump `(cw,w)` and its additional finite proposals use the common
conditional Y row. The accepted-measure TV estimate is unchanged:
the bounded observable is now a function of `(I,Y,V,alive)`, whose
conditional average is taken over Y. This gives one actual
self-consistent conservative law. Once its deterministic row is
fixed, the Y marginal is constructed from one consistent Markov
family and its canonical kinetic lift. Source and height stops are
imposed on actual histories, and the same full row continues after
them. No weak-limit discontinuous stopping argument is required.

An upper row on the whole omitted core and outer tail costs

    C Lambda [K(t) r^(2-sigma)+M R^(-sigma)],              (V10)

with the usual structural denominators understood. Sign errors and
(V7) remain separately priced. For fixed Q,B,T and a fixed classical
stage, all these errors can be sent to zero in their declared order.
Each new row is charged on its OWN actual law.

## 3. The complete useful height scale

Let y(t) be the expectation of the true stopped own value, and retain
the original-curvature and receiving-gap reserves from (V5), after
their convolution. Nonnegative stopped endpoints and (V9) give

    y(t)+paid reserves
       <=birth+s t+errors
           +C integral_0^t K(r)^(sigma/2)y(r)^(1-sigma/2)dr.
                                                               (V11)

This includes all source-validity and height stops and their literal
postjump exit values. Concavity only uses that the live height is at
most the complete stopped height. Bihari comparison therefore yields

    sup_(t<=T)y(t)+total reserves
       <=C [birth+sT+errors
                +(integral_0^T K(t)^(sigma/2)dt)^(2/sigma)].
                                                               (V12)

For `c=-t` or `c=T-t`, elementary subadditivity/comparability of positive
powers gives the explicit version

    sup y+total reserves
       <=C [birth+sT+errors
                        +Q T^(2+2/sigma)+B T^(2/sigma)].   (V13)

The gain is exact removal of the anchored velocity-penalty source.
The new B term is the conditional curvature cancellation generated
by retaining the actual velocity in the output envelope. Its ratio
to B is `T^(2/sigma)`, but it is not an arbitrarily small error at a
fixed time while B increases. The original native source remains:
uncapped normalized ZBU fields have s approaching C0, and the bounded
cap normalized by H has s approaching C0/H.

For globally nonnegative native fields h, a bounded smooth increasing
concave cap eta_L, with `0<=eta_L'<=1`, `eta_L(r)=r` below L, and
`eta_L(r)>=min(r,L)`, gives `g=eta_L(h)` and preserves the source
upper bound. It also preserves a full receiving lower bound up to
L, because `eta_L(r0)+eta_L(r1)>=min(r0+r1,L)`. Choose L and every
geometric parameter BEFORE the classical and native limits.

## 4. Same-position births and the already established gate

If both births have the same position and `c=-t`, their initial Y
values agree. The same actual Y family then permits identical Y
paths from birth, and the canonical lifts have constant velocity
difference. Their positions differ by t times that initial velocity
difference. This removes a rare common-mass factor in that geometry.

Combined with low-contact estimates, (V13), and the full shared
receiver calculation in `mollification_near_focus_shared_receivers.md`,
this supports the expected O(T) versus T log(1/T) sharp-native gate.
It is not a new resolution: VSG32 already obtains that gate for every
stable order by a simpler constant-row pair with original-position
winner transport, and even allows a small fixed spatial birth gap.

Neither gate supplies the missing extraction of an exact unit-sharp
family with those anchor positions from an arbitrary failure of the
original estimate. The known velocity-to-spatial interpolation has
a nonunit constant, and the anisotropic source/entrance charges in
ASP32, FAN32, PAF32 and MSE32 remain relevant. Those charges are not
removed by (V13).
