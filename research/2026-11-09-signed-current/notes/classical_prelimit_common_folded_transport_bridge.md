# Classical prelimits admit a common folded law with a paid transport derivative

Date: 2026-11-09 UTC. Author: `/root`.
Abbreviation: CPB.
Status: **written auxiliary realization; independent audit requested**.

This retains the original classical approximation before passing to the
ancient continuous sharp field. Its purpose is to make the absolute
transport derivative available on the SAME law as the native curvature
budget. No derivative is assigned to the continuous ancient limit, and no
copy-prior refit or communication estimate is asserted.

## 1. Exact input and claimed interface

Fix a finite horizon T, a small alpha with 4 alpha < beta < min(1,sigma),
and the normalized ancient sharp field U_alpha in the convention X'=V.
Use its two-anchor range envelope and a prescribed compact initial tagged
law, with E|U_alpha(0,Z0)-I| <= C alpha. The original normalized classical
sequence supplies bounded global functions W_j(t,x,v), each C^1 in time
and position and C^2 in velocity with compact phase support, and radii
R_j tending to infinity. For each fixed j all required derivatives are
bounded; no uniform derivative norm is assumed. The relevant properties
are:

1. W_j converges to U_alpha uniformly on the growing box
   [0,T] x {|x|,|v|<=2R_j}, with error delta_j tending to zero.
2. Its global bound is M_j <= C_T(1+R_j)^alpha.
3. On a neighborhood of {|x|,|v|<=R_j}, for an increment-even original
   row k_j in [lambda,Lambda],

       |T W_j + L_(k_j) W_j| <= h_j,    h_j ->0,
       T=partial_t+v dot grad_x,
       L_k W=(1/2) int delta_w^2 W k(w) nu(dw).

   This residual may initially be an almost-everywhere statement.

These are the classical cutoff and true-tail interfaces of ROR2, after
the stated spatial reflection; its additional row-window assumption is
not needed in this note. Their exact sources are recorded below. They
are not deduced from an unproved smoothing theorem for the ancient limit.

For every fixed j form the FPR row from the actual W_j:

    H_j^fold=min(W_j,1-W_j),
    q_j=m-(Lambda/2) psi(delta_w^2 H_j^fold/[epsilon(t) r(w)]),
    m=(Lambda+lambda)/2, r(w)=min(|w|^2,1),
    psi(a)=a/sqrt(1+a^2), epsilon(t)=alpha²/(1+t)².       (CPB1)

There is one common strong Markov Hunt family with this exact row,
independent of the initial tag. Let tau_j be its first exit from the
open box {|x|,|v|<R_j}, including the true overshoot. Then

    E int_0^(T wedge tau_j) A_j(t,Z_t) dt <= C Delta_j,
    E int_0^(T wedge tau_j)
          (|T W_j|+|L_(q_j)W_j|)(t,Z_t) dt <= C Delta_j, (CPB2)

where A_j=int|delta_w² W_j|nu and, at fixed alpha,

    Delta_j = C D_alpha(T)+C alpha²+o_j(1),
    D_alpha(T)=alpha[1+log(2+T)](2+T)^(alpha/sigma).     (CPB3)

All estimates use the same actual row and original classical field.
The constants in CPB2 are structural on the fixed strip. The o_j(1)
includes the stated cutoff, source, approximation and true-exit errors;
it is taken to zero at FIXED alpha before choosing alpha smaller.

For the OPRT/OPS applications in Section 5, carry out this fixed-strip
construction on [0,T+1] and use the displayed estimates on [0,T]. The
classical source recovery is available on every prescribed finite strip.
This supplies the strict future buffer for the canonical posterior trace;
no right-averaging argument is applied at the terminal cap of its family.
Constants on that enlarged strip still depend only on the stated fixed T.

## 2. Essential-source exceptions can be removed before constructing the law

For a fixed smooth bounded W_j with the indicated compact support, both
Pucci extremals

    M^+W_j=(1/2)int[Lambda(D_w)_+-lambda(D_w)_-]nu,
    M^-W_j=(1/2)int[lambda(D_w)_+-Lambda(D_w)_-]nu,
    D_w=delta_w² W_j,

are continuous in (t,x,v). The proof is dominated convergence, using
the fixed-j bounded velocity Hessian at small marks and bounded W_j
on the full tail. T W_j is continuous as well. The almost-everywhere
original equation implies

    -T W_j in [M^-W_j-h_j, M^+W_j+h_j]               (CPB4)

almost everywhere in the open interior region. A violation at one point
would persist on a nonempty open set, by continuity, and contradict that
statement. Thus CPB4 holds at EVERY interior point.

Equivalently, one can select an admissible Borel even row k_j^* pointwise
so that

    T W_j+L_(k_j^*)W_j=g_j,      |g_j|<=h_j.          (CPB5)

To see this, take the two extremal sign rows for D_w and interpolate
them by the clipped scalar fraction placing -T W_j in their integral
interval. If the interval has zero length, use either endpoint. Its
integral is the nearest point of that interval to -T W_j, giving CPB5.
This is an algebraic comparison row, not a law or a change of measure.
In particular a possibly singular q_j-law never needs to be assumed to
avoid the exceptional set of the original measurable row.

## 3. The full classical folded row has a common actual realization

At every nonzero mark q_j is continuous in (t,x,v), is increment-even,
and lies in [lambda/2,Lambda+lambda/2]. For a smooth compact phase test
phi its kinetic generator is continuous and bounded. The same integrable
r(w)nu(dw) majorant used in FPR5 proves this assertion.

For existence, let l=lambda/2 and use

    q_(j,r)=l+(q_j-l) 1_(|w|>r).

It is a full additive l-stable baseline plus a nonnegative finite-rate
perturbation, so ordinary finite-proposal interlacing constructs a law
from every birth. Its smooth-test generator differs from the q_j
generator by at most C_phi r^(2-sigma). The stable maximal moments and
stopping-time increment bounds are uniform in r. Their tight limit
therefore solves the EXACT fixed continuous-generator martingale problem.
No density bound uniform in r is needed for this step.

The all-birth closed-graph, conditioning and pasting selection used in
FPR5--6 applies to this fixed generator. Here W_j itself is smooth, so
its stopped martingale formula and the inequalities below hold for every
such solution; no hidden tag or original row must be retained in the
selection. This gives one common strong Markov Hunt continuation Q_j.
This use of the inherited selection theorem is explicit; no uniqueness
or uniform Feller modulus is asserted.

The inner-core cutoff r has now been sent to zero for this fixed j.
It is NOT the fixed-radius CFC density argument. The latter's uniform
radius/overlap obligation is not removed by this construction.

## 4. Stopped folded coercivity, with the actual receiving value

Use CPB5 only before tau_j. Write s(W)=+1 below and at 1/2 and -1
above, and set

    R_w=s(W_j)delta_w²W_j-delta_w²H_j^fold >=0.

The FPR algebra gives, pointwise in w,

    (q_j-k_j^*)delta_w²H_j^fold-k_j^* R_w
       <=-(lambda/2)|delta_w²H_j^fold|-lambda R_w
                       +(Lambda/2)epsilon(t)r(w).

Since |delta_w²W_j| <= |delta_w²H_j^fold|+R_w, the concave
Tanaka formula on the actual q_j-law yields, stopped at tau_j,

    H_j^fold(t wedge tau_j,Z_(t wedge tau_j))
       =H_j^fold(0,Z0)+N_t-K_t
                 +int_0^(t wedge tau_j)[h_j+eta(s)]ds,
    dK_t >= (lambda/4)1_(t<=tau_j) A_j(t,Z_t)dt,
    eta(t)=(Lambda/4)epsilon(t) int r(w)nu(dw),        (CPB6)

with K continuous increasing. The residual s(W_j)g_j is bounded
above by h_j and is absorbed into K with the correct nonnegative
orientation. Every receiving tail remains in the displayed algebra.

One need not presume pointwise integrability of the folded cusp's
second differences at W_j=1/2. Apply the jump/Tanaka formula first
locally; its nonnegative concavity compensator is integrable because
W_j is bounded and has bounded fixed-j generator. Pair the finite
annulus algebra and use monotone convergence for its nonnegative losses.
This gives CPB6 on the actual occupation. Smooth W_j has no continuous
martingale part here; retaining an additional nonnegative continuous
Tanaka term would only improve the inequality.

Let O_j=sup_(t<=T)dist(W_j(t wedge tau_j,Z_(t wedge tau_j)),[0,1]).
The pointwise AHB range envelope, applied before the exit on the actual
upper-bounded-row path, and the bound M_j at the true overshoot imply

    E O_j <= C D_alpha(T)+C delta_j+C R_j^(alpha-beta),
    E O_j² <= C D_alpha(T)²+C delta_j²+C R_j^(2alpha-beta),
    P(tau_j<=T)<=C_T R_j^(-beta).                     (CPB7)

The actual overshooting velocity is not truncated to the boundary.
Its W_j value is bounded by M_j, and the displayed vanishing powers
follow from the uniform stable maximal beta-moment. Since alpha<beta/4,
both powers vanish at fixed alpha. The compact initial support lies
inside the box for sufficiently large j and has near-bit error
C alpha+C delta_j.

Taking expectations in CPB6 now gives

    E K_T <= C D_alpha(T)+C alpha²
                      +C delta_j+C R_j^(alpha-beta)+T h_j. (CPB8)

This proves the first part of CPB2. It is an estimate on the new law
itself, not a transfer using a cutoff likelihood constant.

For the second part, CPB5 and evenness give everywhere in the interior

    |T W_j| <= h_j+(Lambda/2)A_j,
    |L_(q_j)W_j| <= (Lambda+lambda/2)A_j/2.           (CPB9)

Integrate on that SAME pre-exit occupation and use CPB8. Thus the two
absolute contributions are separately paid; the bound is stronger than
paying only their sum as the drift of W_j(t,Z_t).

## 5. Native clipped label and its small fine-face defect

Put F_j(t)=clip(W_j(t wedge tau_j,Z_(t wedge tau_j))). Its stopped
raw drift satisfies

    |dB_j| <= h_j dt+C A_j dt <= h_j dt+C dK

before tau_j. The standard FPR integration by parts in the bounded-above
folded height gives

    E K_T² <= C[E K_T+E O_j²+(T h_j+int eta)²].       (CPB10)

Indeed at a bounded localization, one half E K_T² is bounded by
a fixed multiple of E K_T plus E[K_T(O_j+T h_j+int eta)].
Cauchy--Schwarz absorbs the last K_T factor. CPB7 then pays all
unclipped square products. The same clipping/Tanaka calculation used
in FPR13--19, retaining the true stopped value, consequently gives

    sup_(t<=T)E|F_j(t)-I|
        +E TV(B_j^F;[0,T])+E[M_j^F]_T
                   <= C D_alpha(T)+C alpha²+o_j(1).  (CPB11)

For completeness, near-bit fidelity follows by multiplying the raw
drift identity by 1-2I and paying its variation, then paying the
clipping error by O_j. Squaring the raw identity uses
U²-U<=dist(U,[0,1])+dist(U,[0,1])² and CPB10 to pay
the O_j K_T product. This bounds the raw bracket. The two clipping
compensators have expected increase bounded by overshoot plus raw
variation. Their subtraction is the continuous predictable clipped
source; the full clipped bracket is then paid by the bounded-square
identity. No derivative norm M_j multiplies the final native error.

F_j is a stopped live label and need not be a single-valued function
of the un-stopped phase after exit. This distinction is harmless only
when its error is kept. The phase estimator
f_j(t,z)=clip(W_j(t,z)) agrees with F_j on {t<tau_j}, so

    E|f_j(t,Z_t)-I| <= C D_alpha(T)+C alpha²+o_j(1)
                                      +P(tau_j<=T).  (CPB12)

The un-stopped Q_j still has a common continuation for the initial
tags, hence the OPRT/OPS ordinary-posterior results apply to it with
this small risk. On any independent copy tending to the identity,

    limsup_(tau downarrow0) E Var(F_j(t)|O_tau)
                              <=P(tau_j<=T),         (CPB13)

for fixed j,t: use the continuous bounded estimator f_j(t,O_tau),
then its almost-sure/in-probability convergence and bounded convergence.
This small fine-face error is retained; it is not asserted to be zero
for the stopped label. The same statement holds after integrating over
a bounded physical-time strip by dominated convergence.

## 6. Exact remaining use-point

CPB supplies the classical transport hypothesis of
`classical_native_transport_and_collision_payment.md` on a common
actual law, before a controlled true exit. A bounded predictable test
against T W_j on this occupation is paid by CPB2. A test whose norm
depends on the shrinking copy scale must keep that dependence.

It remains invalid to evaluate T W_j at an independent copied receiver
and pay it with this bound without a proved change-of-prior estimate.
Likewise, passing j to infinity does not identify T U_alpha as a
function or transport measure. A proposed signed identity can instead
be proved at each fixed classical j, with uniform estimates and the
displayed true-exit/fine-face errors, and only then take the stated
limits. No such final copied-current identity is proved here.

Exact inherited sources used:

- ROR: `research/2026-10-28-continuation/row_original_classical_martingale_realization.md`, blob `e1d7c45d9de47a7899638bd64c6e40d005e209c3`, especially ROR1--2 and its full-tail cutoff bounds. Its row-budget conclusion is not used.
- MRP: `research/legacy-root/notes/2026-10-27a/sharp_profile_relaxed_martingale_realization_20261027a.md`, blob `24bf43568433987c8b6f000bae1ca60d227d8b25`, for the exact prescribed initial law, stopped native algebra, and classical-versus-continuous distinction.
- AHB: `research/2026-10-30-window/current_ancient_horizon_curvature_budget.md`, blob `1f03dfed40ed048469ae409ca9921d6bc36be82c`, AHB2--3 for the actual-law moment and pointwise range envelope.
- FPR: `research/2026-11-08-endpoint-communication/notes/pointwise_folded_pucci_row_native_realization.md`, blob `7c1ff7b4ed5a69584c75f81e158f04698308def3`, for the folded algebra and fixed-generator common selection.

The original target and all of its quantifiers remain unchanged.

Version record: the initial unbuffered wording is preserved at
`../versions/classical_prelimit_common_folded_transport_bridge_v1.md`,
blob `4129d40f1a484094a4fe6b7704a830d5d8e45897`. The present version makes
the strict finite future buffer required by OPRT/OPS explicit.
