# Squared native source energy survives a finite jump change, but not a rough path substitution

Date: 20 November 2026. Author: `/root/duality_bridge`.
Identifier: **SJE34**.
Status: exact finite-change energy comparison and a precise remaining
order obstruction in the last FJR/NMP probe. It neither proves a phase
density nor rules out a future source-energy transport argument.

Complete sources read: FJR34
**a0af6c20a9a60f2af23ddf1748d4f48c4c046728**, NMP34
**75902ae8b2e1f86589aef94864a9748420ce5ddd**, literal ZBU32
**13364903477669cc33c67f721b252a011b191c57**, NSW34
**6bc2fc1ac33733a9c7648e3db8fc3568e0d1b5c0**. The finite jump
likelihood and two-jump reference construction are FJR's unchanged
ones, now applied to the bounded ORIGINAL reference prefix.

## 1. What the new majority source does give

Use NMP's physical majority sender J_0 and freeze it throughout each
original bounded-row prefix. Sender time may be sampled from a fixed
interior interval; all estimates below can equivalently be integrated
over that time. The actual reference row is between ell and Lambda,
and its full discrepancy from the literal original source tends to zero
in the declared finite-stage order. NMP gives

    E F_(J_0)(start)<=C,
    E F_(J_0)(s wedge exit)<=C+C s,                 (J1)

with the understood normalized sender-time expectation. Its full
coercive moment is bounded as well. The original bit I has been
replaced by the genuine fixed physical tag J_0, not by a signed measure.

At a finite native stage use the actual classical W_j. On the source
box its material-plus-original-generator residual tends to zero.
Clipping/barrier comparison as in NMP and a higher subcritical moment
give

    E|W_j(s wedge exit,Z_(s wedge exit))-J_0|^2
                                                  <=C alpha+o_j(1). (J2)

To check the square rather than just the first moment, split W_j into
its clip in [0,1] and its overshoot. The clipped square is at most the
clipped absolute error, paid by alpha times J1. The native overshoot is
bounded by C alpha log(2+|z|)(1+|z|)^alpha plus the classical error.
Choose, for example, 4alpha<beta_P<min(1,sigma); its square is then
bounded in expectation by C alpha^2(1+P). True source-box exit tails
vanish j-first using that same higher subcritical moment. No full
velocity second moment is used.

The original finite-stage square Dynkin formula now gives

    E int_0^(h wedge exit) Gamma_k(W_j)(s,Z_s)ds
                                                   <=C alpha+o_j(1), (J3)
    Gamma_k(W)(z)=int |W(z+(0,w))-W(z)|^2 k(z,w)nu(dw).

The initial square is subtracted and is nonnegative. The residual term
is bounded using J1--2 and the actual source residual. This proves a
vanishing SQUARED jump energy. It does not prove
int |delta_w^2 W_j|nu/alpha tends to zero: FJR's normalized absolute
curvature and J3 are different resources.

## 2. A fixed finite change transfers the vanishing energy

Fix epsilon>0 and FJR's even additive finite increment channel g, with
g<=B_g nu. Replace the original reference kernel K=k nu by

    K_epsilon=1_(|w|<=epsilon)K+g,
    theta=dK_epsilon/dK.

The original physical law is P; the changed comparison law is Q.
Evenness retains zero truncation-drift change. FJR supplies

    0<=theta<=Theta,
    int (theta-1)^2 K<=C_epsilon,
    E_P L_h^2<=exp(h C_epsilon),
    C_epsilon<=C epsilon^(-sigma)+C_g.              (J4)

The constants are independent of alpha at fixed epsilon. Under Q the
extra drift of W is exactly

    B_W=int (theta-1)[W(z+(0,w))-W(z)]K(dw).

Consequently the SAME actual source energy gives

    |B_W|<=sqrt(C_epsilon) sqrt(Gamma_k W).          (J5)

This estimate uses the first increment and Cauchy--Schwarz, not an
unproved bound of an absolute second increment by its square.

Stop when the accumulated Gamma_k W exceeds a chosen eta>0. Original
Markov inequality and the actual likelihood imply

    Q(energy stop)<=exp(h C_epsilon/2)
                          sqrt((C alpha+o_j(1))/eta). (J6)

Before that stop the changed martingale bracket is at most Theta eta,
and the total added drift has magnitude at most
sqrt(h C_epsilon eta). Doob's inequality and J5 therefore make W remain
close to its initial frozen bit under Q, up to a bound of the form

    C_delta(Theta+h C_epsilon)eta
       +exp(h C_epsilon/2)sqrt((C alpha+o_j(1))/eta)
       +o_stage(1).                                (J7)

Here delta is the fixed tolerated change of W. The small original
source residual and initial error J2 are included in the last terms.
True finite-stage localizations are retained. On expanding boxes the
changed row has a structural upper stable bound Lambda+B_g, so its
subcritical moment/exit estimates are uniform in epsilon; the source
estimate itself is stopped before using any field outside its valid
box.

The order is sound: fix epsilon, then choose eta small, then send the
native/classical errors and alpha to zero. Thus the changed paths can
carry the correct almost-binary native value even without FJR's stronger
vanishing normalized absolute curvature premise. This is a real gain
in the finite-change ledger.

## 3. The remaining comparison is against the reference path, not Q

Couple Q with the pure compound-Poisson g reference R using the same
added marks. Their phase difference is FJR's retained-small-jump
martingale and its time integral:

    E_Q sup_(s<=h)|V_s^Q-V_s^R|^2<=C h epsilon^(2-sigma),
    X_s^Q-X_s^R=int_0^s(V_u^Q-V_u^R)du.             (J8)

The two pure references have a positive common terminal phase part
after two added jumps. J7, however, controls W_j at Q's phases. It says
nothing by itself about W_j evaluated on those pure-reference phases.
The native field changes with alpha and can oscillate on exponentially
small spatial scales.

Using only the actual same-time native modulus, with w=clip U, would
bound the expected substitution error in J8 by a quantity of order

    C_h epsilon^(c_sigma alpha),
    c_sigma=(2-sigma)/(2(1+sigma))>0,               (J9)

or by the corresponding probability/localization version. The kinetic
metric may be bounded by a fixed-h constant times the Euclidean error
to the power 1/(1+sigma); Jensen and J8 give J9. At fixed epsilon this
bound tends to a non-small constant when alpha tends to zero.

To make J9 smaller than one fixed separation tolerance by this argument
requires epsilon at most exp(-c/alpha), with c depending on that
tolerance. Then C_epsilon has order at least on the scale
exp(c sigma/alpha) in the available likelihood upper estimate. The
factor exp(h C_epsilon/2) in J6 is double exponential in 1/alpha and
cannot be paid by the proved O(alpha) source energy.

Equivalently, keeping the finite-likelihood use of O(alpha) effective
allows at best a logarithmic-size C_epsilon relative to 1/alpha in this
estimate, hence a slowly shrinking epsilon. For such choices
epsilon^(c_sigma alpha) tends to one. This is an incompatibility of
THESE PROVED BOUNDS and orders, not a theorem that every comparison
method must fail.

## 4. What would actually close this last probe

J3--7 legitimately transfer native constancy to each changed actual
path. To use the two-jump common reference, one still needs an estimate
of the native field BETWEEN those paths, paid by the same source energy
or by a receiving/transport regularization mechanism. Weak path closeness
cannot be tested against the changing U_alpha without that estimate.

FJR avoided this step by producing fixed-height live cores with a fixed
phase gap BEFORE choosing epsilon. Its new-law source bound was uniform
in epsilon because a normalized absolute-curvature cost was stopped and
shown to vanish. NMP/J3 currently provides neither that normalized cost
nor a uniform changed-law fixed-height budget. Transferring the old
O(1/M0) height tail through the huge likelihood would recreate the
M0/core-gap/epsilon circularity that FJR explicitly avoided.

Thus the remaining executable action is a source-energy estimate for
the receiving/transport error in J8, or a different same-time original
communication lower bound. Neither a fixed positive observed overlap
nor the exact Holder target follows solely from J7 and the reference
coupling.

