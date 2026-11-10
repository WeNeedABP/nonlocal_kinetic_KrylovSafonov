# Independent audit of the exact bounded-reference native current

Date: 2026-11-10 UTC. Auditor: /root/old_prior_current.
Verdict: **NO_GAP_FOUND in the exact identity and conditional closing scope**.

Exact audited source:
notes/bounded_reference_exact_current_and_native_closing_interface.md,
blob f2cdcb0798bb547a06b8761f67ddaaaa61b6386a (**BRCI**).

The complete source was read. The complete BRP
eac97c5503aef4ae3a4c8e34e9c179c865c9896e, BLF
ac8cd75cd6697e1f0ecc2d3b5ca778bdd5cd1a46, TBC
f23d3bc7796fb18dc49b423d1a43ad40fd456cfc, GSR
3e8d0d10144da0b1b380ba4f0c4e7e58f1cf2cf4, and HSR v2
ac8b718cba3b10c30a065b11cb26356039796d72 were inspected.
LFC v2 and BSC v2 are the auditor's exact prior constructions;
their current frozen sources and independent audits are those
listed by BRCI. The checks below concern the new combination.

## 1. Population, sender density, and density-tangent sign

The success and failure populations use the actual stopped F
and the same un-stopped physical phase, with the same W_h.
After the original exit F is frozen; a live exiting jump retains
its true receiving value. The reference depends only on their
sum P, so a field-only change does not change S or Q.

The original natural row has the global tempered lower floor.
Subtracting the genuine independent-copy coefficient A_0 ell
leaves positive sender densities G_i. Choosing the structural
a(w)=a_*ell strictly below that remaining floor gives Z_i>=0.
The original q is conditioned only through the displayed actual
sender expectation. No different conditional posterior is used.

Forward physical phase motion gives the gain-minus-loss
sender density G_i(y-tau w,w)-G_i(y,w), while the focal
characteristic reverses physical time. The independent copy
has already been subtracted inside G_i. Consequently BRCI9
has its stated external minus sign. Flight cancellation
occurs before applying this density identity.

At a symmetric mark cutoff, pairing BRCI9 with the local
raw-color derivative A_i yields exactly
int G_i(y,w)[A_i(y)-A_i(y+tau w)].
The c dotP component of dotQ is included in
A_i=Psi_i+c Psi_Q. The remaining reference derivative is
(1-c)int Psi_Q D_hom S, giving BRCI10.

## 2. Artificial reference action and full defect

At every incoming y,w the augmented sender is
N=(G_0,G_1,c(G_0+G_1)+(1-c)aS).
Using Q=cP+(1-c)S, it decomposes exactly as
N=aY+Z with Z=(Z_0,Z_1,c(Z_0+Z_1)).
Thus Z lies in the same cone and no hidden third residual
coordinate is present.

For the homogeneous concave potential,
D(Y|Y')=gradPsi(Y') dot Y-Psi(Y)>=0 and
Y dot[gradPsi(Y)-gradPsi(Y')]=-D(Y|Y').
This is Euler's identity plus the supporting-plane inequality.
There is no additional mass-flux term.

The added reference sender contributes
(1-c)int aS(y)[Psi_Q(y)-Psi_Q(y+tau w)]nu(dw)dy
=-(1-c)int Psi_Q L_(a,tau)S.
The equality uses the actual even structural convolution a(w).
Therefore returning from the augmented sender to the original
one ADDS +(1-c)int Psi_Q L_(a,tau)S.
This is precisely the plus sign in BRCI14.

Expanding aY+Z now yields BRCI13 with the complete negative
common-flow defect and the displayed signed Z_i remainder.
The positivity of Z_i does not give that remainder a sign;
BRCI correctly leaves it unresolved. The algebra never
assigns a physical generator to S.

## 3. The entire reference correction is paid

HSR v2 gives |D_hom S|<=CS on the actual natural mixture,
uniformly in h and the copy floor, after the one fixed
common birth-ball restriction. Its polynomial envelope and
relative fixed-scale derivatives also give
|L_(a,tau)S|<=CS: pair the small marks using second
differences, and use the finite p_0 moment of ell nu on the
whole tail. Here p_0=d+beta<d+sigma<d+2sigma.

For r=Q/P, Psi_Q=H_eta f'(r), with
f'(r)=gamma a r^(-a-1).
Since (1-c)S<=Q and r>=c,
(1-c)Psi_Q S is bounded by a constant times
P H_eta r^(-a), hence by a constant times Psi itself
using the positive lower bound f(c).
The clock in BRCI15 is independent of eta, h and the
positive floor. Both D_hom S and the artificially added
convolution action are included once.

HSR's birth restriction is a time-zero common spatial
indicator. It preserves the product velocity receiver and
reduces all original nonnegative work as finite measures.
It also leaves both birth-color masses positive by BPS3.
No future event or new descendant conditional law is selected.

## 4. Positive-floor PV legality

For each fixed eta and positive copy floor, the first two
relative output scores of P_i and Q are bounded by the
TBC scales. The logarithmic ratio Q/P therefore has bounded
first and second derivatives at those scales. Derivatives
of f with respect to log r are bounded for r>=c, and the
regularized H_eta has bounded fixed-eta derivatives.
Thus the first two spatial derivatives of A_i have the
bounds needed for symmetric second differences.

The even small-mark part of G_i or Z_i is bounded by C P_i.
The odd part is bounded by C|w|P_i, because the original q
is even and the natural Student ratio has a bounded
logarithmic derivative. Pairing w and -w therefore gives
an integrable |w|^2 nu majorant for both the even
second-difference and odd first-difference terms.
No derivative of q or of a latent conditional row is used.

The complete large-mark physical rate is uniformly bounded;
bounded fixed-eta potential gradients give full tail
integrability after incoming/output integration.
The structural a-row has finite large-mark mass as well.
For the defect one may either use its second-order
homogeneous Taylor bound or retain its nonnegative cutoff
integrals: the exact cutoff identity and the finite limits
of the raw and residual paired currents then give its
finite limit. Thus no positive infinite defect is subtracted
from an unverified infinite sender term.

These observations justify the same PV convention in
BRCI9--14. They are statements on positive floors; the final
fine limit uses the subsequent uniform estimates, not a
formal value of the generator at tau=0.

## 5. Native field, source, and age accounting

The success-minus-failure derivative is Psi_1-Psi_0.
The additional field/output jump term is therefore
-E Q_row DeltaF Delta(Psi_1-Psi_0).
For Brier this reduces to +2E Q_row DeltaF Delta u,
agreeing with LFC's independently audited sign.
The actual predictable field drift is separate and has
its reverse-time BV pairing. Neither is included in G_i.

BLF pays this jump cross by the ACTUAL transformed
full bracket and Cauchy--Schwarz, with logarithmic copy
cost eta^(p-1)sqrt(alpha log(e/tau_f)).
It does not consume BRCI's negative common-flow defect.
Its actual BV estimate and extended receiving source
retain the old true exit and postexit freezing convention.

The complete mixture source is B-nu_h, without a 1/h
factor. Its reference component is the same fixed
convolution of its uncolored part. The true reset
receiving field is used before comparison to I.
Fixed-h recent error is averaged in L first at each tau;
Tonelli then uses the correct fixed-h DCF estimate.
This avoids claiming an estimate along an arbitrary
varying-h physical diagonal.

The explicit h' variation and the fixed regularizer eta
are accounted for exactly as in BLF. There is no eta'
term because eta is constant along each differentiated
characteristic. These facts give BRCI16--17 with no
coefficient-current term hidden in the native error.

## 6. Fine and coarse faces and conditional Gronwall

At tau_f=alpha^(b_0), eta=alpha^k and epsilon_*=alpha^b,
the stated k<1/[2(1-p)] and b>k(1-p) make every term of
BRCI17 tend to zero. The NMS rate is at most logarithmic
and does not change this strict power choice.
All parameters are fixed before the prescribed classical
and true-exit limits.

The live-field Brier fine face differs from the immutable
one by O(alpha). BRP's power comparison and Jensen over
the finite L strip therefore give exactly
C[log(1/alpha)^(-p)+alpha^p+alpha^(kp)].
At coarse age the physical age is zero and W_h(0)=1.
The genuine product birth still supplies positive immutable
Brier risk; the initial field error is O(alpha), so its live
coarse face is positive for small alpha. BRP's lower
comparison then gives the fixed coarse potential floor.

If the explicitly UNRESOLVED BRCI19 holds along these
same actual families with uniformly bounded total clock
and vanishing averaged positive error, then BRCI15 adds
only a fixed bounded clock. The measure form of Gronwall
uses the total variation of the native signed BV error.
Its multiplicative constant is uniform in the complete
chosen limit. Integrating in L gives a vanishing upper
bound for the coarse face, a contradiction.

This is a correct sufficient implication. It requires
BRCI19 on the actual native families, with its uniformity
through the full limit; a frozen-prior estimate or a clock
depending divergently on eta or tau_f is insufficient.

## 7. Verdict scope

BRCI gives an exact, reviewable residual current with a
paid reference and live-field completion. The common-flow
defect has its full negative sign, and all source/reference
terms are counted once. No gap was found in that identity
or in its conditional closing implication.

The estimate of the heterogeneous Z_i sender term together
with the retained defect remains an explicit open premise.
This audit does not establish BRCI19, an overlap theorem,
or a resolution of the authoritative Hölder target.
