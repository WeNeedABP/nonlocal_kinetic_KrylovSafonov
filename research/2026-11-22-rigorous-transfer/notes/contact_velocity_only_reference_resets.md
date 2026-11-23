# Constant reference with velocity-only contact resets

Date: 22 November 2026. Author: `/root/contact_envelope`.
Identifier: **VCR35-contact**.
Status: **written auxiliary finite-hybrid theorem; independent audit requested**.
The construction retains the original exponential on actual paths, uses a
constant stable reference between resets, and never resets the position.
It improves the law interface of the full-phase contact lift. The remaining
same-calendar-time spatial communication problem is not solved here.

## 1. Setting and the exact new point

Use elapsed time r in [0,T] and kinetic drift epsilon v dot grad_x,
epsilon in {-1,1}. Let

    A_k=partial_r+epsilon v dot grad_x+L_k,
    A_lambda=partial_r+epsilon v dot grad_x+L_lambda,
    nu(dw)=|w|^(-d-sigma)dw,    0<sigma<2,
    lambda<=k(r,x,v,w)<=Lambda,
    k(r,x,v,w)=k(r,x,v,-w).

The first reviewed version is preserved at
`../versions/contact_velocity_only_reference_b80b8bb.md`, exact
`b80b8bbe2f291f21f2de8ffc341da42527d64193`. This revision adds the explicit
rough-exterior tail variant in Section 3 and narrows the concluding
resolvent limitation; the finite-hybrid construction is unchanged.

At a fixed native parameter alpha and fixed classical stage, the SAME
bounded global velocity field 0<G<=1 satisfies

    A_k G >= B_G-A alpha,    B_G>=0                 (V1)

on a bounded open source region O, for all relevant times, with its full
actual velocity receivers. Here A>=0. The closure of O has a classical
source buffer. Assume G is C1 in time and C2 in phase on the required
compact sets, continuous on all its velocity receiving domain, and
globally bounded there. Full receiving continuity is an explicit premise
of the clean fixed-stage statement, not an automatic consequence of the
target with merely bounded exterior data. Section 3 gives a paid variant
requiring continuity only in a prescribed finite receiving region.
The source may be pointwise, or almost everywhere
when the fixed-stage equation and stopped Dynkin are interpreted as
below. An original native exponential has G=exp(-alpha F/2), F>=0, and
B_G its complete convex-chain birth.

Only the velocity is convexified. For a deterministic q(r)>0 set

    U(r,x,v)=q(r)|v|^2/2
                -conv_v[q(r)|v|^2/2-G(r,x,v)].

At every (r,x,v), choose a Borel attained active velocity contact kernel
kappa_(r,x,v)(du), with mean v. Attainment and Borel selection are the
velocity-dimensional versions of the finite-stage envelope theorem
`contact_global_envelope_regularisation_and_deficit_price.md`, exact
`6f43b8bd441121bb327946470e9a6a07cb2aa831`. Define

    W=U-G>=0,
    V_q=(q/2) int |u-v|^2 kappa(du).

Then the exact reset gain is

    int G(r,x,u) kappa(du)-G(r,x,v)=W+V_q.          (V2)

This kernel does NOT move x. No time derivative of U, and hence no
uncontrolled velocity-envelope transport/pressure identity, is used.

At an actual velocity contact (r,x,u), semiconcavity of U and G<=U give

    (delta_w^2 G(r,x,u))_+
       <=min(q(r)|w|^2,2[1-G(r,x,u)]).             (V3)

With beta=sigma/2 and gamma=1-beta, define the continuous positive-curvature
functional of the ORIGINAL field

    P_G(r,x,v)=(1/2) int (delta_w^2 G(r,x,v))_+ nu(dw).

The full radial split yields at each contact

    P_G <= C_(d,sigma) q(r)^beta [1-G]^gamma.       (V4)

For every live source, whether it is a contact or not, V1 and the actual
row bounds give the exact pointwise/almost-everywhere estimate

    A_lambda G >= B_G-A alpha-(Lambda-lambda)P_G.  (V5)

Only positive paired curvature is lost when the original row is reduced
to lambda. All original negative curvature has a favorable sign.

## 2. A literal finite reset law

Fix a deterministic partition 0=r_0<r_1<...<r_N=T of mesh at most Delta.
At r_0 perform a velocity contact reset if the initial state is live; at
each r_j<T repeat that operation if still live immediately before r_j.
Between resets evolve with the constant lambda stable velocity process
and the exact kinetic drift. Stop at the first source exit from O or T.
An original stable jump or a contact reset can cause exit. In both cases
keep the actual receiving G value at the true exit; do not condition a
reset on staying in O and do not revive an exited path. Denote the stop
by tau and the hybrid by Z^Delta=(X^Delta,V^Delta).

This process exists directly: on each interval use independent increments
of one symmetric lambda stable Levy process, and at each of finitely many
reset times sample the Borel contact kernel. No limiting rough original
martingale problem is invoked. All contact receivers have the same x as
their source, so their actual velocity values are in the prescribed global
receiving domain. A reset receiver outside O is an honest exit.

Conditional on a post-reset state, the constant kinetic reference has a
smooth density at every positive elapsed time. Therefore, outside the
finite reset-time set, its live occupation is absolutely continuous in
(r,x,v); stopping only restricts that measure. This permits use of an
almost-everywhere original inequality V1 in V5. No source representative
is evaluated at a singular contact when V1 is only almost everywhere:
V3--4 at contacts are purely geometric, and V5 is used along the intervening
positive-time reference occupations.

## 3. The mesh error is small at each fixed classical stage

On the compact source closure, P_G is bounded and uniformly continuous.
To see this with the FULL tail, use a uniform local Hessian bound for
|w|<eta, continuity on a finite receiving annulus, and the global bound
0<G<=1 for |w|>R. First make the small and large integral tails small,
then use uniform continuity on the finite annulus. No original coefficient
continuity is needed, since P_G has the constant reference measure.

Let omega_G and omega_P be moduli of G and P_G on this source compact,
and let P_* bound P_G there. Let R bound the live source velocities.
For a point r in a mesh interval starting at r_j, on the event that
the lambda stable increment has supremum at most eta on that interval,

    |r-r_j|<=Delta,  |X_r-X_(r_j)|<=R Delta,
    |V_r-V_(r_j)|<=eta

until the actual source exit. The conditional complement probability is
at most C Delta eta^(-sigma), uniformly in the post-reset state. This is
the usual large-jump count plus small-jump maximal estimate; evenness
removes the truncation drift.

Assume q is nondecreasing and q<=q_f. At the interval's initial live
state V4 applies. The inequality |a^gamma-b^gamma|<=|a-b|^gamma on [0,1]
and monotonicity q(r_j)<=q(r) therefore imply

    E int_0^tau
       [P_G(r,Z_r^Delta)-C q(r)^beta(1-G(r,Z_r^Delta))^gamma]_+ dr
      <= T{omega_P(a_Delta)
              +C q_f^beta omega_G(a_Delta)^gamma
              +C P_* Delta eta^(-sigma)}
      =: e_Delta,                                (V6)

where a_Delta=(1+R)Delta+eta. Constants may be enlarged harmlessly for
the bounded bad-event term. Take, for example,
eta=Delta^(1/(2 sigma)). Then e_Delta->0 as Delta->0 at every fixed
alpha, q range, source compact and classical field.

This is an EXPECTED OCCUPATION estimate. It is not a pointwise claim
that every intervening state is a contact. It is sufficient for the
stopped Dynkin calculation. Its weighted error is at most

    err_Delta=(Lambda-lambda)e_Delta/q_0            (V7)

when q>=q_0>0. The mesh is chosen after q_0 and the fixed-stage moduli,
so err_Delta can be made smaller than any prescribed positive error.
There is no mesh-uniform derivative bound or premature native limit.

### A paid variant for a merely bounded exterior

If G is only bounded/measurable in the far velocity exterior, fix R>1
and use

    P_G^R=(1/2) int_(|w|<=R) (delta_w^2 G)_+ nu(dw).

Assume continuity on this FINITE receiving region, with the local C2
control at the source; the same small-mark/finite-annulus argument makes
P_G^R uniformly continuous. This region must ALSO contain all possible
velocity contacts over live sources. It is enough to choose

    R>2 sqrt(2/q_0)+1.

Indeed the common supporting-parabola argument, using only 0<=G<=1,
places every active contact within 2 sqrt(2/q_0) of its sender. The same
bound, with a vanishing enlargement, applies to a minimizing sequence:
if ell is the common supporting affine function, near equality
q|u|^2/2-G(u)-ell(u)->0 bounds its distance from the parabola center,
and the sender obeys the same bound. Continuity on this compact region
therefore supplies attained contacts; the finite-dimensional compact
minimization and its Borel selection are then the same as in Section 1.
An arbitrary discontinuous far exterior is not being used to assert
attainment of a raw Borel obstacle. Equivalently, one may retain attained
Borel contact kernels as an explicit premise.

The full bound 0<G<=1 gives, at every source,

    0<=P_G-P_G^R<=C_(d,sigma) R^(-sigma).          (V7a)

At contacts P_G^R<=P_G, so V4 still bounds its contact value. Repeating
V6 with its finite-region modulus gives e_Delta^R->0. The TOTAL normalized
error in all following estimates is then

    err_(Delta,R)=(Lambda-lambda)
                    [e_Delta^R+C T R^(-sigma)]/q_0. (V7b)

Replace err_Delta by err_(Delta,R) throughout. This does not remove any
receiver from V1, B_G, or the original/reference jump energies. It bounds
only the exterior part of the positive row-comparison error by its literal
bounded full-tail size.

For a native expanding classical-stage construction, the legal order is:
fix alpha and q_0; choose R above the contact-radius bound and with
T R^(-sigma)/q_0 below the desired error;
then choose the classical stage with the finite source-plus-receiver box
inside its classical region; finally choose the finite mesh for its actual
moduli. If a given source construction does not provide that receiving
region, the extra term V7b must be retained and no arbitrarily small native
error is asserted. This is the exact receiving-regularity premise.

## 4. Growing q pays the native field, the original birth and all resets

Fix l>0 and use

    q(r)=q_f exp[-l+(l/T)r],  q_0=q_f exp(-l),
    v_q=l/T.

Put delta=1-G and a=delta/q. The ordinary chain rule for the ORIGINAL
smooth field, V5, V6, and q'/q=v_q give the integrated upper bound

    A_lambda(delta/q)
       <= A alpha/q+C0 a^gamma-v_q a-B_G/q
             + the error paid in V7,              (V8)

where C0 is structural and contains Lambda-lambda. Since

    C0 a^gamma-v_q a <=K v_q^(-gamma/beta),
    K=beta C0^(1/beta) gamma^(gamma/beta),          (V9)

stopped Dynkin between the finite reset times, together with the exact
conditional gain V2 at EVERY reset including an exit reset, yields

    E[delta(tau,Z_tau^Delta)/q(tau)]
      + E int_0^tau B_G(r,Z_r^Delta)/q(r) dr
      + E sum_(performed resets j)
                  [W(r_j,Z_(r_j-)^Delta)/q(r_j)
                                      +(1/2)|Delta V_j|^2]
       <= D_0/q_0
          +A alpha(1-exp(-l))/(q_0 v_q)
          +K T^(1/beta)l^(-gamma/beta)
          +err_Delta
       =: E_alpha+err_Delta,                      (V10)

where D_0=E[1-G(0,Z_(0-))] is the pre-reset initial deficit. At a true
exit, freeze delta/q with its ACTUAL q(tau); do not re-evaluate the field
with the final q_f. The same bound holds at every smaller stopped horizon
using the same schedule and growth rate.

The term |Delta V_j|^2 in V10 is the sampled reset square; its expectation
equals the conditional quadratic variance. The equality V2 is used before
learning whether a sampled contact exits, so no barycentric cancellation
is lost. An initial reset is part of the same ledger and is paid by D_0.

For G=exp(-alpha F/2), an initial expectation E F<=C_H gives
D_0<=alpha C_H/2. The full original birth is paid under this NEW, explicitly
declared hybrid law by its pointwise source comparison, not by an asserted
transfer of an old occupation estimate. If B_G is the native convex birth,
Gamma_k(G)<=4B_G pays the COMPLETE original jump energy on this hybrid.

## 5. Reset feature variation is paid as well

For completeness the favorable reset gain also controls the fluctuation
of G at the resets; a mean gain alone is not silently treated as an
absolute fluctuation bound. The exact constant-row chain is

    A_lambda(G^2)=2G A_lambda G+Gamma_lambda(G).

Using 0<G<=1 and V5 gives

    A_lambda(G^2)
       >=-2A alpha-2(Lambda-lambda)P_G
                              +2G B_G+Gamma_lambda(G).

At a reset, if g_j=W+V_q is its conditional G gain, then

    E[G_after^2-G_before^2 | before]
       =2G_before g_j+E[|G_after-G_before|^2 | before].

Normalize 1-G^2 by q. Since 1-G^2>=1-G, its negative normalization term
is at most -v_q a, while its positive curvature price is at most
2C0 a^gamma. Applying the scalar maximum V9 with 2C0 yields

    E int_0^tau Gamma_lambda(G)/q(r) dr
       +E sum_j |G_after-G_before|^2/q(r_j)
       <=2D_0/q_0
          +2A alpha(1-exp(-l))/(q_0v_q)
          +K_2 T^(1/beta)l^(-gamma/beta)
          +2err_Delta,                            (V11)

where K_2=beta(2C0)^(1/beta)gamma^(gamma/beta). All omitted terminal,
birth and mean-reset-gain terms are nonnegative. Thus both the complete
reference jump energy and the extra reset-feature quadratic variation
are paid on the same actual law.

## 6. An exact coupling to a constant reference, with no x jumps

Use the same lambda stable Levy noise J for an untouched reference with
the same initial state, and for the hybrid between resets. Let

    M_r=sum_(performed j: r_j<=r) Delta V_j.

Each entire contact kernel has mean zero displacement conditional on
its pre-reset past, so M is a square-integrable martingale up to the
actual stop. From V10 and Doob,

    E sup_(r<=tau)|M_r|^2 <=8(E_alpha+err_Delta).  (V12)

Before and including the true exit, the two paths satisfy EXACTLY

    V_r^Delta=V_r^ref+M_r,
    X_r^Delta=X_r^ref+epsilon int_0^r M_s ds.      (V13)

Consequently

    E sup_(r<=tau)[|V_r^Delta-V_r^ref|^2
                    +T^(-2)|X_r^Delta-X_r^ref|^2]
       <=16(E_alpha+err_Delta).                  (V14)

Position remains continuous across every reset. There is no measurable-
coefficient evaluation mismatch in V13: the between-reset coefficient
is the SAME constant lambda on both paths. This is a coupling of the
declared hybrid to its constant reference, not to the original rough-row
law. Original source validity was used explicitly through V5 instead.

For a fixed interior buffer b>0, the probability of a hybrid source exit
while the reference stays at least b from the source boundary is at most
C_T(E_alpha+err_Delta)/b^2. This follows from V13--14, with the exit reset
included. It permits honest survival comparisons on reference interior
events without deleting actual exit values.

## 7. Native schedule, limiting order and precise remaining obligation

Let q_f=alpha^(r_*), l=c log(1/alpha), where r_*>=0, c>0 and r_*+c<1.
Then q_0=alpha^(r_*+c), and V10--11 give the same inverse-log scale as GQL35:

    E_alpha <=C alpha^(1-r_*-c)[C_H+AT/l]
                +K T^(2/sigma)[c log(1/alpha)]^(-(2-sigma)/sigma) ->0.

For each alpha fix q_0 and the legal source compact; in the rough-exterior
variant also choose R first, then a classical stage containing its finite
receiving box. Finally choose a finite mesh with the V7 or V7b error below
the desired native error. The inequalities themselves are stage-uniform
apart from this explicitly chosen mesh and receiving-tail bound. No infinite-reset process or arbitrary weak-limit generator
is needed to obtain this diagonal family of finite experiments.

The actual original own feature obeys E[1-G_stopped]<=q_f(E_alpha+err_Delta).
The unweighted birth and original jump energy have the same small bound,
and V11 pays reset-feature squares. This does not imply a bounded unscaled
height when q_f/alpha grows. Any such height/floor conclusion must retain
its actual q_f/alpha factor.

What remains is a communication/compactness statement for this much more
specific class: constant stable kinetic evolution interrupted only by
genuine barycentric VELOCITY contact resets, with V10--11 and vanishing
total reset quadratic variation. A spatial total-variation overlap conclusion is not established by these
bounds. At order sigma<2, changing dynamics below velocity scale r has
only O(r^(2-sigma)) quadratic cost, and the usual constant-reference
second-velocity-derivative estimate has the nonintegrable short-age scale
t^(-2/sigma). Thus a simple bounded-Hessian resolvent argument is unavailable,
and V14 alone does not justify substitution of the changing native field
along close paths. These observations do NOT refute time-integrated spatial
stability for this class; such a theorem remains a live possibility.

The reset geometry is more restrictive than an arbitrary martingale
perturbation. In one velocity dimension it is a mean-preserving balayage
between contacts of a convex envelope; in every dimension it has the exact
gain and feature-energy ledgers above. A useful next theorem would exploit
that geometry and the retained birth to obtain same-time spatial overlap,
or a direct native-field comparison, without appealing solely to V14.
