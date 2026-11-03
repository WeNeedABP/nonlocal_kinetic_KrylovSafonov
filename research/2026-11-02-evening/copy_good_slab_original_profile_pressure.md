# The selected first-source law retains the original profile on pressure

Date: 2026-11-03. Author: /root/copy_current.
Status: auxiliary theorem; independent audit requested.
This is a source-law extension of PET, not an inverse-gap or tagged-current
theorem. GSC's simultaneous original square-error selection is essential.

## GSP1. Actual selected laws and the assertion

Use GSL/GSC's SAME selected slab [s,T], T-s=ell h, h<=1, for the two
immutable labels. The original compensated profile is

    M_t=U(t,X_t,V_t)-int_a^t f(r,X_r,V_r)dr.

Let Q and Q' be either two independent copies of one selected law or
independent selected laws for the two labels. Write e=M-I, e'=M'-I'.
Let Delta and Delta' denote the original endpoint absolute-plus-square
budgets supplied to GSC. Its constants may depend on the fixed source
rate lambda, ell and original macroscopic horizon [a,b], but not on h.
In particular, GSC gives under EACH selected law

    sup_(actual stopping theta in [s,T]) E e_theta^2<=C Delta,
    E[M^Q]_T<=C Delta,
    E int_s^T |e_(t-)| |b_t|dt<=C Delta,             (GSP1)

where de=dM^Q+b dt is the TRUE new-law decomposition. At its actual
distinguished first source tau it also gives E e_tau^2<=C Delta.
No assertion that e itself is a Q martingale is used.

For definiteness retain GSC's bounded-jump EOS scope, one active position
coordinate, and its genuine even bounded annular source j_A. The bounded
velocity tests below also admit the full stable upper row whenever the
same GSC input has separately been established there. This extension is
not needed to claim the present result.

Take the genuine strict pair exit

    eta_R=inf{t>=s: |V_t|>R or |V'_t|>R},

with inf empty infinity. A pair initially outside the ball is removed
at s. Choose a bounded smooth psi_R equal to the active velocity on
the velocity ball of radius R. Put

    D=X-X',      W=V_1-V'_1,
    Z=psi_R(V)-psi_R(V').

Before eta_R, Z=W. The standard bounded-test generator bounds for the
ORIGINAL upper row, and hence also for K-j_A, provide constants

    |Z|<=B_R,     |a^0|<=A_R,     d<N^0>_t<=G_R dt.   (GSP2)

Here N^0 and a^0 will be the residual decomposition specified below;
their constants are independent of the unbounded forced-source hazard.
For every nonnegative smooth g with finite L1 norm,

    E_(Q x Q') int_s^(T wedge eta_R) g(D_t)W_t^2
                                  [e_t^2+e_t'^2]dt
      <=C ||g||_1 [B_R+ell h A_R+sqrt(ell h G_R)]
                                                (Delta+Delta'). (GSP3)

Increasing C to cover the fixed source and profile constants is
understood. In particular the right side is C_R(Delta+Delta'), uniformly
as h decreases. The actual forced event, the original row after it,
and both true initial/terminal or exit faces are retained.

## GSP2. Remove the one forced velocity jump, not its compensator

In the honest GSC flagged filtration, before tau the unselected physical
row is K-j_A, the distinguished event has hazard q_h(t) and mark law
j_A nu/lambda, and after tau the original row K resumes. There is exactly
one distinguished event in each selected path. Therefore the exact
bounded-test decomposition of the PAIR is

    dZ=dN^0+a^0 dt+dJ^*,                              (GSP4)

where J^* is the sum of the actual distinguished psi_R increments,
with the minus sign for the primed path. It has at most TWO jumps, each
bounded in magnitude by 2 B_R. The residual N^0 is a martingale for the
remaining physical marks; its row is bounded by the original stable
upper row and it satisfies GSP2. The residual source mark and the
distinguished mark are disjoint marked channels, so their simultaneous
jumps have probability zero. The usual localization covers infinite
activity in the residual row.

The point of GSP4 is that J^* is kept as actual finite variation. Its
hazard q_h is not inserted into G_R or A_R. Such insertion would lose
the uniform h estimate and would encounter the terminal hazard blowup.

Let F(y)=int_(-infinity)^y g(z)dz. Then |F|<=||g||_1 and
dF(D)=g(D)W dt. Apply the exact product formula to F(D) Z e^2, stopped
at T wedge eta_R and initially with bounded stochastic localizations.
Its nonnegative continuous transport term is g(D)W^2 e^2 dt. The other
finite-variation terms are

    F e_-^2 a^0 dt,
    2F Z_- e_- b dt,
    F Z_- d[M^Q],
    2F e_- d[N^0,M^Q],
    F sum Delta N^0 (Delta M^Q)^2,
    F sum Delta J^* e_t^2.                            (GSP5)

The final term contains the TRUE POSTERROR. Indeed the entire forced
velocity contribution is

    e_-^2 dJ^*+d[J^*,e^2]=sum Delta J^* e_t^2.

The profile square's own forced-jump bracket is already retained in
F Z_- d[M^Q]. Thus GSP5 has neither deleted nor double-counted a
quadratic or cubic jump term. There is no bracket with F(D), which is
continuous finite variation. Any continuous martingale bracket in
the profile remains in the displayed bracket terms.

## GSP3. Pay every term using the actual selected-law budgets

GSC's stopping-square estimate pays the actual two product endpoints
by C B_R ||g||_1 Delta. This is valid even at the true post-exit value:
psi_R is bounded, so no velocity overshoot moment is substituted.

The first three lines of GSP5 cost respectively

    C ell h A_R ||g||_1 Delta,
    C B_R ||g||_1 Delta,
    C B_R ||g||_1 Delta,

by the deterministic-time square estimate, GSC's drift cross term,
and its full Q bracket estimate. Since |Delta N^0|<=2B_R, the residual
cubic term has the same C B_R ||g||_1 Delta bound.

For the cross bracket, predictable compensation and Cauchy--Schwarz
give, exactly as in PET but for the residual velocity martingale,

    E int |e_-| d|[N^0,M^Q]|
      <=[E int e_-^2 d[N^0]]^(1/2)[E[M^Q]_T]^(1/2)
      =[E int e_-^2 d<N^0>]^ (1/2)[E[M^Q]_T]^(1/2)
      <=C sqrt(ell h G_R) Delta.                     (GSP6)

For the last line of GSP5 use that J^* has at most two actual jumps
and the uniform stopping-square estimate. In particular the jump of
the SAME path samples its paid distinguished postvalue e_tau^2. The
jump time of the other independent path is also legal: enlarge the
original filtration by that independent path. Original optional
submartingality and the source-clock density calculation used in GSC2
are unchanged under this independent enlargement. GSC's stopping-square
bound therefore applies to every bounded stopping time of the pair,
including its pair exit and either distinguished event. Alternatively,
at the other path's forced time, independence and the deterministic-time
bound give the same estimate. Nonnegative exit restrictions can be
discarded when taking these upper bounds.

Consequently the entire forced term costs C B_R ||g||_1 Delta. Fatou
removes the stochastic localizations using the nonnegative transport
integrand. Repeating the proof for e' and adding proves GSP3.

All identities may be multiplied by a nonnegative initial pair tag
bounded by one, measurable at s, without normalizing the tagged laws.
The same upper budgets dominate the resulting expectations. This
permits an actual compact initial-position restriction. A future
survival or source tag is never promoted to an initial tag.

## GSP4. Actual pressure and its original continuous-profile trace

The unweighted pressure mass is uniformly bounded as well. Apply the
same argument to F(D)Z without e^2. Endpoints cost C B_R, the residual
drift costs ell h A_R, and the at-most-two actual forced increments
cost C B_R. Therefore

    E int_s^(T wedge eta_R) g(D)W^2 dt
                    <=C ||g||_1(B_R+ell h A_R).        (GSP7)

At each time take the ACTUAL genuinely surviving one-particle laws
t<eta_R^single, with any fixed bounded initial compact tag. Observe
position by independent Gaussian noise of width epsilon. Let p_i,e
be their unnormalized spatial densities and nu_i,e their conditional
laws of the actual marks (V,I,M). For a pair i,j define

    dLambda_(ij,R,e)
      =(1/2)p_i,e p_j,e (v_1-v'_1)^2
                  nu_i,e(dv,di,dm)nu_j,e(dv',di',dm')dt dx.

This covers a fixed mixture by bilinear summation. It does not replace
one selected color law by another color's posterior. The Gaussian
overlap identity, GSP3 and GSP7 imply

    int [(m-i)^2+(m'-i')^2]dLambda_(ij,R,e)
                                <=C_R(Delta+Delta'),
    Lambda_(ij,R,e)(all)<=C_R,                         (GSP8)

uniformly in epsilon and h<=1.

For each FIXED original continuous profile, fixed h and R, first
remove epsilon. Compact initial positions plus genuine bounded
velocity survival keep latent positions in a fixed compact set.
Uniform continuity of U and Gaussian overlap localization replace
its latent position by the common observed position. Gaussian tails
are removed by the same compact localization as PET3, or by the
original paid polynomial growth when global tests are desired.

If f=0, EVERY resulting marked pressure subsequential limit satisfies

    int [(U(t,x,v)-i)^2+(U(t,x,v')-i')^2]dLambda_(ij,R)
                                  <=C_R(Delta+Delta'),          (GSP9)

and therefore the analogous squared pair-difference estimate. If
||f||_infinity<=epsilon_f on [a,b], the compensated-profile identity
in GSP1 instead gives the explicit bound

    C_R[Delta+Delta'+(b-a)^2 epsilon_f^2]               (GSP10)

for GSP9, with the sum of the two source-square costs if they differ.
No untruncated profile error is inferred from an L1 budget alone.

In particular a genuine original square budget O(alpha), together
with a paid negligible original source, remains O(alpha) on this
selected-law pressure uniformly in the shrinking slab length. This
includes any singular pressure component by positive domination.

## GSP5. Scope and the remaining obstruction

For a normalized alpha-Hoelder profile, GSP9 gives the PET4 bound

    Lambda_(ij,R){i!=i', |v-v'|<=delta}
       <=C_R[Delta+Delta'+(b-a)^2 epsilon_f^2]
                                      /[1-delta^alpha]^2,

for 0<delta<1. Exponentially small delta=e^(-c/alpha) gives a fixed
denominator; a fixed delta does not. The selected-slab gain removes
the fixed-launch inverse-h error from CBT, but it does not remove
this inverse-gap issue.

This theorem preserves the ORIGINAL continuous U on a genuinely
selected first-source law, its original postfuture, its actual new
quadratic energy, and its genuine pressure approximation. It gives
no automatic born-only positive subcurrent in the mixture chart,
no equality with a history-tagged threshold lift, and no signed
receiving-log cancellation. Those identifications still require
their actual chronological and chart arguments; IMS/EMD are not
bypassed by finite pressure fidelity.

Proof provenance: PET1--3 provides the bounded-test pressure argument
for an original martingale. GSL/GSC provides the new SAME-slab stopping,
postsource, drift and full-row energy inputs. The new step here is
GSP4--6: split off the finitely many actual forced velocity increments
and pay their true posterrors, instead of placing the divergent forced
hazard in a velocity bracket estimate.
