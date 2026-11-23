# Buffered linear crossing trace and bounded variation of actual ranks

Date: 2026-11-02. Author: `/root/carrier_packing`.
The endpoint cancellation was independently identified by `/root`
and `/root/lower_activity`; the averaged cutoff payment below uses
buffered spatial PTC. Status: complete candidate, audit requested.

## BLT1. Statement, including the essential time buffer

Use AAP's one fixed near-constant row class at any 0<sigma<2, with
bounded initial phase. The conclusion also holds for its small-mark
version: the near-constant representation is required only below a
fixed r_*>0, and the row outside has an arbitrary even stable upper
bound. Let two independent actual paths be (X,V),(X',V'), and set

    D=X-X'-z,  Y=V-V'.

On every buffered deterministic strip [s,T], s>0, and for z in a fixed
compact set, the normalized smooth one-sided tube satisfies

    sup_(0<delta<=1) E integral_s^T
                      eta_delta(D_t)|Y_t|dt<infinity. (BLT1)

The constant can depend on the buffer, compact level set, horizon,
initial bound, row bounds, and r_*. It is uniform in delta. Consequently
the expected number of right-moving visits to a fixed level z on this
strip is finite; the same is true for left-moving visits. This is a
BUFFERED ordinary-source assertion, not a conditional bound uniform
over a source at D=Y=0, and it has no conflict with the p=1 scaling
obstruction from that joint origin.

For one actual path, its rank R_t=F_t(X_t) is continuous and

    E TV(R;[s,T])<infinity.                            (BLT2)

This conclusion does not require a finite first velocity moment;
BLT1 itself supplies the necessary Fubini estimate. No p=1
time-Frostman exponent is asserted here.

## BLT2. Keep and renormalize the initial potential

In AAP choose its multiplier EXACTLY M_q=M_*/q, with one sufficiently
large fixed M_*, for every 0<q<=q_0. This is allowed by AAP6. Put
k=1+sigma and r=(b|D|)^(1/k). The even part of its kinetic potential is

    r^q E_q(sgn(D)Y/r)
      =E_G |Y+sgn(D)r(1+G)|^q=:B_q(D,Y),

where G is a standard Gaussian. The odd part, denoted C_q(D,Y), has
absolute value at most B_q. Thus

    U_q=(M_*/q)B_q+C_q,
    W_q=U_q-M_*/q.

Choose a fixed 0<q'<sigma and reduce q_0<=q'/2. Uniformly in these q,
for r>0,

    (B_q-1)/q >= E_G log|Y+sgn(D)r(1+G)|
                    >=log(|Y|+r)-C,                  (BLT3)
    [(B_q-1)/q]_+ <=C[1+|Y|^q'+r^q'],
    |C_q|<=C[1+|Y|^q'+r^q'].

The first inequality is exp(qh)>=1+qh. For the second, the function
g(a)=E log|a+G| is continuous, finite, and differs from
log(1+|a|) by a bounded amount; split its Gaussian integral near and
away from its logarithmic singularity. Scaling and the fixed shift
give the displayed bound. For the positive quotient use
(x^q-1)/q<=C(1+x^q') for x>=1, uniformly q<=q'/2, then average.

In particular, with D!=0,

    (W_q)_+<=C[1+|Y|^q'+|D|^(q'/k)],
    (W_q)_-<=C[1+|Y|^q'+|D|^(q'/k)
                                      +log_+(1/|D|)]. (BLT4)

The bounds pass through the two nonnegative mollifiers in AAP7,
with the corresponding shifts in D,Y. Crucially the SAME constant
M_*/q is preserved by those mollifiers and cancels between the two
Ito endpoints.

## BLT3. Ordinary buffered sources pay the negative logarithm

Buffered PTC and independence imply, uniformly in the level and all
its bounded mollifier shifts,

    P(|D_t-c|<rho)<=C rho^beta,
    E log_+(1/|D_t-c|)<=C/beta,       s<=t<=T.          (BLT5)

The second estimate follows by layer cake with rho=exp(-a).
Only a fixed positive exponent is needed. Upper-row maximal estimates
from bounded initial phase give uniformly finite q' moments of V,X
and their independent differences on the finite horizon. Thus BLT4
pays a uniform lower bound for the expected RENORMALIZED initial
potential and a uniform upper bound for its expected terminal
potential. This remains true under D shifts of size <=1 and Y shifts
of size <=1.

The positive moment of D includes the compact level z; the present
argument is not claimed uniform as |z| tends to infinity.

## BLT4. The large-mark cutoff error is uniformly integrable in q

For the small-mark version extend the actual row outside r_* by the
fixed reference row. The extension lies in the global AAP class.
The difference from the actual row is supported on |w|>r_* and has
absolute value bounded by C|w|^(-1-sigma).

Second differences annihilate the subtracted constant M_*/q. Using
BLT4 at Y and Y+w, and the Gaussian moment bounds, yields

    |delta_w^2 U_q(D,Y)|
      <=C[1+|Y|^q'+|w|^q'+|D|^(q'/k)
                                      +log_+(1/|D|)]. (BLT6)

The constant is INDEPENDENT of q. Integrating over |w|>r_* is finite
because q'<sigma. Therefore the error in the actual generator is
bounded by

    C_(r_*)[1+|Y|^q'+|D|^(q'/k)+log_+(1/|D|)].

Its expectation over the buffered strip is uniformly finite by BLT5.
After D and Y smoothing the identical conclusion follows with shifted
arguments; BLT5 is uniform in those shifts. This is an averaged
ordinary-occupation payment, not a false pointwise uniform bound near
the joint origin. No future-dependent event is used in compensation.

## BLT5. Ordered limits prove the linear tube and finite visit count

Use the fully smooth AAP test U_(q,delta,epsilon). For fixed q, apply
the already paid stopped Ito argument, but retain BOTH endpoints.
Subtract M_*/q from each. BLT3--6 bound their expectation difference
and the large-mark error uniformly in q,delta,epsilon. The centered
transport commutator is C_q epsilon^(1+q)/delta. Let epsilon->0 FIRST
at fixed q,delta, exactly as in AAP7. We obtain

    E integral_s^T eta_delta(D_t)|Y_t|^(1+q)dt<=C,
                             0<q<=q_0, 0<delta<=1,    (BLT7)

with no 1/q loss. Fatou as q decreases to zero proves BLT1. The
integrands are nonnegative; no monotonicity in q is required.

The outgoing-segment argument for a one-sided tube then gives a unit
weight for every right-moving visit D=0,Y>0. Finite collections have
disjoint sufficiently short outgoing segments; Fatou and exhaustion
show that their expected total count is bounded by BLT1. A negative
visit is handled by reflection. Tangent visits Y=0 are not counted.

The proof uses the deterministic positive-time buffer at its initial
source. It does not supply a uniform conditional count starting with
arbitrarily small nonzero Y at D=0. Nor does the fixed-strip bound
automatically give the earlier |I|^beta time modulus at p=1.

## BLT6. Actual rank BV and the sharpened current interface

Define R_delta=E'[H_delta(X-X')] as in RLV. For each pair path the
primitive is absolutely continuous, with derivative eta_delta(D)Y.
BLT1 makes the absolute derivative integrable over dt dP dP'. Fubini
therefore proves absolute continuity of R_delta for almost every first
path, even when E|V_t| is infinite. It gives

    E TV(R_delta)<=C

uniformly in delta. PTC still gives the deterministic uniform error
|R_delta-R|<=C delta^beta. Lower semicontinuity of total variation
under uniform convergence, followed by Fatou, proves BLT2.

Hence the expected unweighted rank current is now a FINITE signed
Borel measure, and its vanishing on smooth tests from RLV4 implies

    E integral psi(t,R_t)dR_t=0

for every bounded Borel psi. On finite-moment auxiliary laws the
velocity-weighted smooth-test current is still exactly the MAP
pressure, as proved in RLV6. The new BV conclusion does not justify
replacing V by a Borel graph representative inside that current:
ordinary graph equality is only dt dP-almost everywhere, whereas
d|R| can charge exceptional rank-motion times. That is now a precise
finite-measure trace issue rather than a formal Young-product issue.

The whole-graph quantile commutator RLV7 remains valid in its stated
finite-moment scope. Neither it nor rank BV supplies a common lower
Stieltjes measure for the time-dependent quantile maps. Mixed
graph/complement source domination and the unrestricted Holder target
remain open.
