# A strict-future clock experiment retains the outgoing concavity gap

Date: 20 November 2026. Author: `/root/kinetic_mollification`.
Identifier: **SFC34**.
Status: exact finite-band marginal-law/independent-observer identity,
with its genuine original Palm carriers and additional nonnegative
outgoing test gaps. The same-base common-Gaussian action and the
residual bridge action are not counted twice. The operational history
and full native closing estimate remain separate.

## F1. Prior check and what changes

The complete prior moving-future-clock note MFC was read:
`research/2026-11-01-window/stable_diagnostic_moving_future_clock.md`,
exact blob **a9cfe9ae3aaf487ea462300e0c070b500ef91d03**. Its MFC1--4
already keep the deletion/Jensen gain and no-event survival. It warns
correctly that forgetting a clock does not manufacture coercivity.

The new use here is a CURRENT-height, strictly-future-only experiment
with the original past clock averaged out. Its physical law evolves
by its averaged original generator. The exact concavity gap then has
a useful joint tested-source KL interpretation. This connects the
finite FCH action to the larger tangent action on ONE declared law.

Other exact inputs: FCH34 v2,
`root_finite_common_channel_height_contraction.md`,
**1ca0462642aaafe0772c3341afc44a5672f9162f**; JKT34,
`challenge_joint_source_measure_kl_transfer.md`,
**dfaada24738f9608d8d816efbbb89f748d158a39**; and the original causal
two-branch clock construction used in FCH11--12. Its original endpoint
row at each Q is `c G_Q+(1-c)R_(j,Q)`, with deterministic exogenous
rates `c nu_a(dQ)` and `(1-c)nu_a(dQ)`. Both endpoint laws and all true
receiving values remain unchanged below.

## F2. Actual parent law and strictly future observation

At an ordinary deterministic physical time t, let mu_t be the ACTUAL
law of the original physical past, averaged over all past Q labels.
It may retain an incoming history j as a LATENT variable; write z_j
for its current physical phase. No Markov state reduction is needed.
The original row R_(t,j,Q) is kept in each current Palm insertion.

The exogenous residual Q clock has independent future increments
relative to the actual physical past. Hence, at each deterministic t,
the joint law of mu_t's source variables and the strictly future
residual clock is a product. This is the causal exogenous-clock
property, not conditioning on an actual future coefficient bracket.

The two current capped height fields satisfy 1<=u_i(t,z)<=U and
F(u)=u^(-p). For clarity work in terminal-forecast coordinates

    M_r(x,v)=(x+rv,v),    D_r w=(rw,w),
    H=t+r.

Along fixed terminal H, physical transport leaves M_(H-t)Z_t
unchanged between velocity jumps. A physical increment w shifts it
by D_r w. Let an independent observer copy N^o of the residual Q
clock define the heat matrix

    C_(t,r)=C_floor+b int_(t,t+r]
                         Q D_(t+r-s)D_(t+r-s)^T N^o(ds,dQ),
    C_floor>0.                                      (F1)

The floor is constant in these forecast coordinates along fixed H.
Actual Gaussian covariance is 2C. In current coordinates, conjugating
by M_r gives the usual future Gramian with directions (-uI,I)^T;
the shear has determinant one and does not change Hellinger entropy.

Define, on a fixed future-clock realization,

    n_i(t,r,C;y)=int F(u_i(t,z_j))
                          K_C(y-M_r z_j)mu_t(dj),
    E(t,r,C)=int sqrt(n_0n_1)dy,
    Ebar(t,r)=E_(N^o) E(t,r,C_(t,r)).                (F2)

At every deterministic (t,r), F2 equals the entropy obtained by
retaining ONLY the original strictly future residual clock as a common
output tag. The independent copy is a calculation device for these
one-time averages. It is NOT asserted to preserve the joint law of
the original physical process and its clock at several times.

In particular mu_t evolves continuously in the weak generator sense;
it does not make a finite conditional population jump when the
independent observer copy has an atom. Applying both such a jump and
the averaged generator would double count the physical motion.

## F3. Physical tangent and the observer deletion: finite-slab proof

First take a finite mark measure nu on a fixed band, a finite classical
source localization, the common cap and a positive covariance floor.
Every quantity below is then finite and the displayed derivatives may
equivalently be interpreted in integrated weak time form.

Fix the strictly remaining observer covariance C after a possible
current atom. For either physical branch P_Q=G_Q or R_(j,Q), put

    n_i^(+,P,Q)(y)=int mu_t(dj) int P_(j,Q)(dw)
       F(u_i(t,z_j+(0,w)))K_C(y-M_r z_j-D_r w),
    E_P^+(Q,C)=int sqrt(n_0^(+,P,Q)n_1^(+,P,Q))dy,
    T_i^0(y)=sqrt(n_0n_1)/(2n_i),
    X_P(Q,C)=sum_i int T_i^0(y)[n_i^(+,P,Q)(y)-n_i(y)]dy.
                                                               (F3)

X_P is the tangent of the TRUE averaged physical population generator.
The continuous height contribution is

    H_C=sum_i int T_i^0(y) int mu_t(dj)K_C(y-M_r z_j)
                   F'(u_i) mathfrak T u_i(t,z_j)dy,              (F4)

where mathfrak T is the material derivative along the actual physical
transport convention. For dX=Vdt it is partial_t+v.grad_x; if the
native height parametrization reverses physical time, its actual
material derivative is used consistently instead. Forecast transport
of the observation itself has already canceled along fixed H.

The copy atom of size Q removes the heat matrix
`B_Q=bQ D_rD_r^T`. Its exact frozen-pre loss is

    Heat_pre(Q,C)=E(t,r,C+B_Q)-E(t,r,C)>=0.          (F5)

Here is a direct chronology check. On a slab (t,t+dt], condition on
the observer copy after t+dt and call its covariance C_rest. The
outgoing entropy is E(mu_(t+dt),C_rest). The incoming averaged
entropy is the mean of E(mu_t,C_rest+C_slab). Add and subtract
E(mu_t,C_rest). The first difference gives the averaged physical
generator at C_rest; the second gives the copy deletion. At finite
rate, the no-event probability is `1-(1-c)nu_total dt+O(dt^2)`.
Consequently

    E_slab E(mu_t,C_rest+C_slab)
       =E(mu_t,C_rest)
         +(1-c)dt int [E(mu_t,C_rest+B_Q)-E(mu_t,C_rest)]nu(dQ)
         +o(dt).                                             (F6)

This includes the no-event survival term. No conditional population
at an observer stopping time is substituted for the ordinary marginal
mu_t. The original process's compensated generator, not the observer
copy, supplies F3--4. Passing through the slab identity gives exactly

    (partial_t-partial_r)Ebar
       =E_C[H_C+c int X_G(Q,C)nu(dQ)
                  +(1-c)int (X_R(Q,C)-Heat_pre(Q,C))nu(dQ)].    (F7)

The distribution of C on the right is the strictly remaining original
future-clock law, equivalently the independent copy law. At a current
physical Palm insertion, mu_t, current Q and that future clock are
independent in precisely the causal sense already used in FCH.
Thus all row-dependent endpoint and height terms in F7 have their true
original source parents; F7 is not a fresh controlled physical law.

## F4. The exact extra outgoing concavity gap

For either branch define

    D_P(Q,C)=sum_i int T_i^0 n_i^(+,P,Q)-E_P^+(Q,C)>=0.          (F8)

The sign follows from the variational formula for Hellinger affinity:
the old optimal test is an admissible test for the post population.
Euler homogeneity gives sum_i int T_i^0 n_i=E(t,r,C), and hence

    X_P(Q,C)=E_P^+(Q,C)-E(t,r,C)+D_P(Q,C).          (F9)

Combining F9 with the copy deletion is the exact identity

    X_R(Q,C)-Heat_pre(Q,C)
       =E_R^+(Q,C)-E(t,r,C+B_Q)+D_R(Q,C).          (F10)

The first two terms are the actual residual bridge's endpoint
entropy difference, from the frozen-pre mirrored observer to the
original receiving state at the base observer. The additional D_R is
nonnegative. It was absent from the fully clock-conditioned finite-jump
ledger, whose conditional incoming populations are different.

Let m_i^P(j)=int P_(j,Q)(dw)u_i(t,z_j+(0,w)) and define the base native
height tangent

    L_P(Q,C)=DJ_C(u)[m^P-u].                       (F11)

The common branch satisfies FCH's exact equality

    X_G-L_G=A_G+D_G,
    A_G=B_G+C_G>=0.                               (F12)

Thus the larger tangent action equals the full finite FCH action PLUS
the outgoing concavity gap. This is also the complete same-population
LHG tangent action N_G+R_G, when that notation is used. They are ONE
quantity: A_G+D_G and N_G+R_G may not both be added as independent
reserves.

For the residual branch insert its actual arithmetic-height bridge
from m^R at covariance C+B_Q to the true receiver at C. Its exact
entrance after subtracting L_R is

    J_(C+B_Q)(m^R)-J_(C+B_Q)(u)-L_R
       =R_entr(Q,C)-Heat_pre(Q,C),
    R_entr=B_C(u,m^R)+[J_(C+B_Q)(m^R)-J_C(m^R)]>=0. (F13)

The remaining entropy difference is its genuine operational bridge
action, including the original matrix, height current/source and
mirror antiheat. EBI/ICT or the unmodified audited bridge may be used,
but all terms must use the densities of that chosen bridge. The extra
D_R from F10 is retained independently of that calculation.

Finally F4 plus the ORIGINAL weighted branch means F11 combine to
the original native height drift. Indeed their sum is the base test
applied to F'(u)[mathfrak T u+L_original u]. This is the same signed
physical mean as before, with its actual full receivers and its test
at the base channel C. The source-bound allocation is unchanged.

## F5. The concavity gap is an exact tested-source KL budget

Fix either branch's actual post joint carrier (j,w,y), with endpoint
feature F(u_i(t,z_j+(0,w))) and observation K_C at that actual receiver.
Define two measures on this SAME joint carrier by using respectively
the post-optimal test T_i^+(y) and the physical-base test T_i^0(y):

    dL_post=T_i^+(y)F(u_i(receiver))mu_t(dj)P_(j,Q)(dw)K_Cdy,
    dL_base-at-post=T_i^0(y)F(u_i(receiver))mu_t(dj)P_(j,Q)(dw)K_Cdy.

The post-optimal colour marginals at each y equal E_P^+(y)/2. Since
both test products are 1/4, the integrated log test-ratio is zero.
Therefore the unnormalized relative entropy is EXACTLY

    KL(L_post||L_base-at-post)=D_P(Q,C).             (F14)

For every common bounded tag 0<=h<=H, JKT's square-root comparison
then gives

    M_post(h)<=2 M_base-at-post(h)+2H D_P(Q,C),      (F15)

and the reverse-direction inequality with the same cost. The tag may
retain the true incoming parent, original Q and receiver. In F15 the
second test is evaluated at the RECEIVING output. It is not the
physical-pre tested source measure. Any further transfer must keep
that distinction.

Unlike a generic nonlinear posterior comparison, the middle term in
F15 is linear in the actual endpoint row when the base test is fixed.
This makes positive row domination by a common Gaussian a legitimate
next operation for that term. It does not prove an operational-fraction
version of F15 or a generic stability of the whole action under parent
reweighting.

## F6. Rectangle faces, limits and the precise additional scope

Integrating F7 against the same physical time and age weights gives
the exact ordinary rectangle identity used in CWT8. The new physical
entropy is Ebar from F2. Its positive residual source/Fisher/entrance
terms are those of its actual bridge; it additionally retains

    (1-c) int physical-time/age/Q weights D_R,
    c int physical-time/age/Q weights [A_G+D_G].     (F16)

Any CTA incoming-heat allocation which holds pointwise for an arbitrary
physical base population and common future observer can use A_G from
this SAME experiment. It is not borrowed from a fully clock-conditioned
population. The unused D_G and D_R are then genuine separate reserves.

At deterministic physical faces, forgetting past Q labels is a common
coarsening, so the new coarse entropy is at least the corresponding
full-clock entropy when the same phase observer and current features
are used. A native fine upper bound must still be applied directly to
the physical receiver/height barrier; a coarse-graining inequality is
not a fine upper bound. The current global barrier does not require a
past-clock tag. No different physical terminal law is introduced.

For infinite activity, do the algebra at finite Q bands, positive
observer floor, finite classical source localization and common cap.
If the original law retains marks outside the band, their exact
generator and observer terms remain in the identity until passage;
they are not deleted from the physical equation. At that finite stage,
evenness and the original Gaussian second-moment comparison give O(Q)
for the signed small-Q physical tangent and height mean. The positive
floor gives O(Q) for observer heat loss. Large-Q rates are finite and
capped features/tests are bounded. These supply the ordinary dominated
passage for the signed averaged generator terms. The nonnegative D_P
and A_G terms pass by their exact tangent bounds and monotone limits;
residual operational source and history terms retain their own stated
finite-band limiting obligations. No subtraction of divergent positive
terms is licensed by F7 alone.

At each fixed positive age, remove the auxiliary floor only after the
appropriate clock inverse-moment/localization bounds have been checked.
The actual future observer remains unstopped. Honest source exits keep
their complete crossing mark and true endpoint, with their original
bounded-feature removal cost. This note neither changes that ordering
nor supplies a missing rough limiting law selection.

The additional resolved point is the exact source carrier of a positive
outgoing test gap in a rigorously defined strictly-future experiment.
The residual operational-to-post tagged comparison, intrinsic incoming
score and final signed history payment are still open. In particular
F14 is an endpoint KL identity, not an asserted bound for an arbitrary
interior PMG posterior.
