# Root audit of the fixed-floor gamma transport estimate

Date: 2026-11-09 UTC. Auditor: `/root`.
Frozen source: GTF,
`notes/gamma_resolvent_transport_refit_at_fixed_copy_floor.md`,
blob `a3bc2cce5aff504b131d53db6d4468c32f977156`.

Verdict: **CHECKED in the stated compact-receiver, original-tag,
positive-copy-floor scope, with 1 < sigma < 2.** The estimate removes
GTR's fixed-floor transport/prior remainder in this scope. It does
not give a uniform zero-copy bound or a closing decreasing-age
characteristic inequality.

## Source and age normalization

QSR's exact source is retained: a smooth compact incoming multiplier,
a compact product receiver, first-source survival, and the original
immutable tag. No spatial selection or recoloring is inserted. Its
uncolored positive mass and uniform descendant moment give a common
polynomial lower bound for every copied descendant, independently of
the birth and arrival times. This is a bound for the analytic copy,
not for the unsmoothed physical population.

The normalized exponential and gamma-two age distributions have
conditional mean at most min(jh,t-a) on the birth strip. Applying
QSR's separate source-time and actual-motion estimates proves GTF7,
including the sharper initial-edge factor. Dividing only the two
colors by a common scalar changes no posterior. The quotient
comparison uses an uncolored lower bound and needs no positive
lower bound for either individual color.

## Logarithmic age ratio and the postbirth subtraction

In GTF9, the descendant density lies between a polynomial phase
floor and a fixed upper bound. For age cutoff at least one, its
tilted exponential tail is bounded by
min(1,C times phase-weight times exp(-y)); integrating that tail
gives the stated logarithm. A shorter age interval has ratio at
most one. This proves GTF10 without a 1/h loss.

After the birth strip, subtracting ((t-b)/h)P from Q leaves a
nonnegative measure because every contributing age is at least
t-b. It leaves Q_1-uQ unchanged exactly. Repeating the tail
argument for the residual age proves GTF13. This is not a uniform
postbirth bound for the original Q/P, which really contains the
large deterministic age part.

## Weighted transport equation

Convolution of the true exponential occupation equation gives
the positive signed-kernel term
int N(dz) (o_v-z_v).grad_x k(o-z).
Thus the sign of j in GTF14--15 is correct. The full collision
term is bounded in weighted L1 by two kernel derivatives at small
marks and the sub-sigma weighted large-mark integral. The signed
kernel hypothesis gives the corresponding commutator bound.

Subtracting u times the uncolored equation cancels -P_i/h before
an estimate is made. On the birth strip the remaining numerator
b_1-ub is bounded by twice the sum of the normalized colorwise
differences. GTF7 therefore pays its weighted norm divided by h,
uniformly through the initial layer. There is no inflow after b;
the descendant weight there is bounded by exp(-(t-b)/h).
This proves GTF18, including its postbirth improvement. Local
time absolute continuity and positivity justify the quotient rule;
the global bound concerns P|T_0u|, not a fictitious uniform
pointwise bound on partial_t u.

## Integration and exact remainder

On a phase ball of radius R, the posterior refit is at most
C h R^m. The logarithmic gamma ratio is integrable against the
weighted transport estimate. Outside that ball, the logarithm
is bounded by C R^(-beta/2) times the beta weight. Balancing
h R^m and R^(-beta/2) gives precisely
gamma=beta/(2m+beta). The postbirth scalar subtraction and
exponential weight give an additional O(h), with no hidden
factor 1/h.

The integration-by-parts sign in GTF22 is correct. The same
QSR source/motion proof applies to its signed kernel because
positivity was not used in those difference estimates. The
integrated initial normalization difference is at most h, and
both postbirth total masses are O(h). This proves the stated
O(h) total-variation bound for the commutator measure.

Together these estimates prove GTF25 for exactly GTR's interior
transport/prior action. The cap remains a separate exponential
tail with the compatible current-posterior trace already checked
in GTR. The declared polynomial copy-scale dependence follows
from the finite collection of kernel norms and the polynomial
lower floor; no uniform bound as tau tends to zero follows.

The compact physical receiver and the moment restriction are part
of this frozen theorem. A Student physical receiver or an all-order
signed-kernel argument needs a separate proof. In particular the
small-age estimate cannot be substituted unchanged along a path
h=ell-tau near its tau=0 face, where h stays positive.
