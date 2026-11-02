# Uniform normalized posterior clocks and the full-phase logarithmic split

Date: 2026-11-02. Author: /root/entropy_dissipation.
Status: complete auxiliary derivation, with independent audit requested.
All objects use the ONE EOS-selected actual law and genuine ASP source.
No source dimension, clock continuity, or uniform current bound is assumed.

## UNC1. Scope and normalization

Use RBE/FPE's scalar bounded-jump whole-ordinary-graph setting on [0,T],
with actual constant-rate source count N, the same independent source
coins, and the same future phase/source-mark filtration G_t^T as RTP.
Write

    T_h(t)=h^(-1) sum_(tau<=t) exp(-(t-tau)/h),
    a_h(t,z)=E[T_h(t)|Z_t=z],
    A_h(t)=the canonical regulated temporal projection,
    U_h=h A_h,       L_h=log(1/h),       0<h<=exp(-1).

Physical left and right versions are used exactly as in RBE/FPE.
All supremum estimates below bound both versions. The actual count
N_T has every finite moment; the phase moments required for FPE
remain its inherited premises. No uniform bound for A_h itself is claimed.

## UNC2. One reverse count martingale dominates all normalized tags

RTP1 and actual future independence give, at ordinary times,

    U_h(t)=E[h T_h(t)|G_t^T]
                 <= E[N_T|G_t^T]=:B_t.                     (UNC1)

This uses h T_h(t)<=N_t<=N_T and the SAME future filtration for every
h. In decreasing physical time, B is one nonnegative martingale,
independent of h. Its terminal value at physical time zero is N_T,
because G_0^T includes all actual future source marks. After the usual
reverse-filtration regularization, the ordinary-time inequality
extends to both one-sided traces by a dense set of good times.
Consequently, for every p>1,

    E[(sup_(0<=t<=T) |U_h(t)|)^p]
       <= E[(sup_t B_t)^p]
       <= [p/(p-1)]^p E[N_T^p].                            (UNC2)

The inequality does not assert that U_h is a martingale or that its
paths can be chosen independent of h. For a sequence of h values one
uses one common full-measure set; that is enough for all limits below.
This avoids a factor proportional to the number T/h of local windows.

## UNC3. The ordinary projected source clock has all uniform moments

Set

    C_h(t)=integral_0^t a_h(s,Z_s) ds,
    D_h(t)=integral_0^t T_h(s) ds.

Then D_h(T)<=N_T pathwise. For n finite put c_n=min(a_h,n),
r_n=c_n/a_h on {a_h>0}, zero otherwise, and

    C_n(t)=integral_0^t c_n(s,Z_s)ds,
    D_n(t)=integral_0^t r_n(s,Z_s) T_h(s)ds <=D_h(t).

The future tail C_n(T)-C_n(t) is G_t^T-measurable. Conditional
expectation RTP1 therefore gives, for every bounded measurable
function F of that tail,

    E integral F(C_n(T)-C_n(t))dC_n(t)
       =E integral F(C_n(T)-C_n(t))dD_n(t).

Take F(x)=p x^(p-1), which is bounded on [0,nT], and use the continuous
Stieltjes substitution identity. Holder yields

    E C_n(T)^p
       <=p E[C_n(T)^(p-1)N_T]
       <=p (E C_n(T)^p)^((p-1)/p)(E N_T^p)^(1/p).

Monotone convergence as n increases proves

    E C_h(T)^p <=p^p E N_T^p,                 p>1.          (UNC3)

This is an ordinary-time version of the projected-clock estimate.
It requires no pressure-clock activity, no source/pressure domination,
and no replacement of the actual physical continuation.

## UNC4. A uniformly bounded reverse semimartingale decomposition

Reverse time by r=T-t and use the reverse cadlag version Y_h(r)=U_h(T-r).
Multiplying RBE2 by h gives, locally and hence after patching,

    dY_h=(Y_(h,-)/h)dr+dK_h-dN^left.                       (UNC4)

Here K_h is the local reverse martingale obtained from the RTP martingale
term. Define it by this equality on the full interval. Its supremum is
bounded by

    sup_r |K_h(r)| <=2 sup_t B_t+C_h(T)+N_T,

up to the harmless choice K_h(0)=0. UNC2--3 imply a uniform Lp bound
for every p>1. Thus the local martingale is a true Lp martingale, and
the martingale maximal/quadratic-variation inequalities give

    sup_h E [K_h]_T^q <infinity               for every q>=1. (UNC5)

Also [Y_h]_T<=2[K_h]_T+2N_T. These bounds concern the normalized
posterior, not A_h. They do not imply continuity or a uniform
stopping-time modulus: a bounded number of narrow excursions remains
consistent with all of them.

## UNC5. Uniform moments of the ENTIRE normalized reverse entropy cost

Let psi(a)=(1+a)log(1+a)-a and define the convex function

    F_h(y)=h psi(y/h)/L_h.

For y>=0,

    0<=F_h'(y)=log(1+y/h)/L_h<=1+log(1+y)<=1+y,
    0<=F_h(y)<=y(1+y).                                   (UNC6)

Its curvature is not bounded uniformly in h; no such assertion is
needed. Apply reverse Ito to F_h(Y_h). Its nonnegative full convex
remainder is exactly

    Rhat_h = (h/L_h) R_psi,all.                           (UNC7)

The source jump is the complete reverse jump, including the simultaneous
martingale jump. From UNC4,

    Rhat_h(T)=F_h(Y_h(T))-F_h(Y_h(0))
      -integral F_h'(Y_(h,-)) A_h dr
      -integral F_h'(Y_(h,-))dK_h
      +integral F_h'(Y_(h,-))dN^left.

The first negative term and the nonnegative drift may be dropped for
an upper bound. The remaining endpoint and source terms have every
uniform moment by UNC2 and the source count moments. The martingale
integral has every uniform moment by UNC5, UNC6, and Holder followed
by the martingale maximal inequality. Therefore

    sup_(0<h<=exp(-1)) E[Rhat_h(T)^p] <infinity
                                          for every finite p>=1. (UNC8)

The same bound holds for h R_psi,non/L_h, since it is no larger.
This is stronger than fixed-h finiteness, but is still the critical
logarithmic scale and does not give the desired O(1/h) current bound.

## UNC6. Fixed physical bands disappear strongly at this normalization

For a fixed finite annular category, JRS5/8 gives bounded expectation
of h times its sum of reverse psi remainders. Divide by L_h to obtain
convergence to zero in L1(P). Each such contribution is nonnegative
and bounded by Rhat_h(T), whose higher moments are uniform by UNC8.
Interpolation therefore gives convergence to zero in every finite Lp.

In particular the normalized genuine-source remainder vanishes in
every Lp, and full and non-source normalized remainders have the same
limits. No finite collection of fixed bands contributes to a limiting
normalized clock. This argument takes h to zero at each fixed band;
it does not interchange the band cutoff and age limits.

## UNC7. The full-phase positive splitting at the logarithmic scale

Define finite nonnegative phase measures on a fixed buffered strip by

    Ehat_h(dt,dz) = psi(a_h(t,z))/L_h * dt mu_t(dz),
    Rhat_h^phase  = (h/L_h) E[delta_(t,Z_t) dR_psi,all(t)],

where the second uses FPE's actual physical POSTphase convention.
Let beta be the genuine post-source measure and put

    ell_h(z)=log(1+g_h^src(z))/L_h.

RBE/FPE may be written with the FULL remainder as

    (partial_t+v partial_x)E_h^psi
       =L_k^*E_h^psi -(a_h/h)log(1+a_h)mu dt
           +(1/h)log(1+g_h^src) beta-R_psi,all^phase.      (UNC9)

This is just FPE3--5 before absorbing the source remainder into a
shifted Bregman divergence. It keeps the same actual row, both faces,
and the same source trace.

For every smooth compact phase test, multiply UNC9 by h/L_h. The
distributional transport/generator terms vanish as h decreases:
the test's kinetic generator is bounded and Ehat_h has uniformly
bounded total mass. Generic endpoint faces have size O(h), by the
actual shot-noise entropy bound and conditional Jensen. Moreover

    a log(1+a)-psi(a)=a-log(1+a),

whose integral divided by L_h tends to zero because the ordinary
recent mass is bounded. It follows that

    Ehat_h + Rhat_h^phase - ell_h beta ->0
                  in phase distributions.                       (UNC10)

The entrance-mass bound gives
0<=ell_h<=1+log(1+Q)/L_h. Hence the source densities are uniformly
integrable, and every subsequence has a further weak-L1 subsequence
ell_h ->q, with 0<=q<=1 beta-almost everywhere. The positive phase
measures have subsequential vague limits Ehat and Rhat by their
bounded masses. UNC10 identifies them exactly:

    Ehat + Rhat = q beta,       Ehat>=0, Rhat>=0.             (UNC11)

Thus BOTH limiting measures are dominated by the actual POSTsource
phase measure. This is a full-phase identity, not just a base/time
marginal relation. If the local entrance-age exponent d exists
beta-almost everywhere, EDR proves strong L1 convergence of ell_h
and fixes q=(1-d)_+ for every such subsequence.

For precision, uniform mass of Ehat_h follows from
psi(a_h)<=E[psi(T_h)|Z_t] and
psi(T_h)<=T_h[L_h+log(1+N_T)]. Its time integral is bounded by an
integrable multiple of N_T. The same inequality with a bounded phase
tail test, together with the inherited phase moments, supplies
tightness when a global rather than local statement is desired.
The remainder mass is bounded by UNC8. No unsupported interchange
with a sharp Borel graph test is used in UNC10--11.

## UNC8. Exact remaining issue

The target entropy gate would in particular require Ehat=0 in UNC11,
so that the entire leading source coefficient is paid by Rhat. Neither
positivity nor source-phase domination forces that conclusion. The
ordinary measures Ehat_h live on the old whole graph, but a weak limit
of increasingly concentrated weights on a fixed Borel graph need not
remain on that graph. Testing UNC10 by its discontinuous indicator
would therefore be invalid.

UNC6 says the dissipation measure Rhat cannot be captured by finitely
many fixed physical jump bands. Any further use must retain shrinking
physical scales, continuous reverse dissipation, or other information
jumps and the actual limiting order. Even proving Ehat=0 would cancel
only the leading logarithm; EDR's dimension-one calibration shows why
the original additive-constant current estimate remains stronger.

Dependencies and source locations: RTP1--2 in
../2026-11-02-window/root_reverse_tag_projection_time_regularity.md;
RBE2--5 in ../2026-11-02-window/current_reverse_entropy_source_bregman.md;
FPE1--5 in ../2026-11-02-window/current_full_phase_reverse_entropy_balance.md;
ASP18--19 in ../2026-11-02-window/current_additive_source_poisson_score.md;
JRS1--8 in ../2026-11-02-window/current_source_jump_remainder_scale.md;
EDR in entropy_entrance_dimension_and_required_dissipation.md.
All new estimates use the already specified source chronology and
conditional independence, with no new law-selection premise.
