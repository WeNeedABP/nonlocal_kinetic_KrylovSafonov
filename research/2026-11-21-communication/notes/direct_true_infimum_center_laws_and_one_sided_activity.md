# TCM36 — True infimum center laws and one-sided height activity

21 November 2026 UTC. Author: `/root/direct_proof`. Version 2.
The exact first version `3cbcedff591ecd3696ee1a458b3a7d4eaccd6a35`
is preserved under `../versions/direct_true_infimum_center_laws_and_one_sided_activity_3cbcedff.md`.
**Auxiliary construction and compactness candidate; independent audit
requested. The unrestricted target is not proved.**

This construction uses genuine SINGLE-contact infima of the individual
native heights. These are different from EHT35's barycentric convex-envelope
deficits. It constructs actual finite-stage center paths before taking a
limit. No contact optimizer with added physical-feature constraints is
used, and no existing HSP auxiliary height is identified with an envelope.

The useful new constraint is a one-sided bound on every physical receiving
height. Its constant depends on the fixed regularization parameter c.
The last section retains the two unresolved costs of subsequently changing
c or comparing a shrinking good-age interval to a genuine coarse risk.

## 1. Original inputs and the genuine infimum

Fix a physical strip [0,T], 0<sigma<2, and

    Y=partial_t+v.grad_x,    nu(dw)=|w|^(-d-sigma)dw.

Let F_n>=0 be globally defined finite classical fields. On an exhausting
sequence of legal source boxes they obey

    (Y+L_(k_n))F_n<=A_n,       A_n -> A>=0,
    lambda<=k_n(t,a,w)<=Lambda,
    k_n(t,a,w)=k_n(t,a,-w).                              (T1)

All receiving values in T1 are the original ones. Local classical
derivative bounds may depend on n. A bounded smooth nonnegative minorant
Fhat_n<=F_n, equal to F_n on every declared source/contact compact, can
be used in the infimum below. At such a source

    (Y+L_(k_n))Fhat_n <= (Y+L_(k_n))F_n <= A_n,         (T2)

because their material derivatives agree and every receiving change is
favorable. This is an actual same-row comparison; the original exterior
height is not assigned to the center law. Choose the minorant's equality
region after the contact compact and before the late classical stage.
Below write F_n for this bounded classical input, retaining T2 as its
source justification. A sub-sigma global growth bound would also suffice.

Let P_t(x,v)=(x-tv,v), or more generally the inverse free flow followed by
one fixed invertible linear map. For fixed c>0 set

    m_(n,c)(t,z)=inf_a [ F_n(t,a)+c|P_t(a-z)|^2 ].       (T3)

The infimum is attained. For a minimizer a,

    F_n(t,a)<=m_(n,c)(t,z),
    |P_t(a-z)|<=sqrt(m_(n,c)(t,z)/c).                   (T4)

Consequently every minimizer at a center in a fixed phase compact with
height at most M is a legal source once that source box has the required
fixed margin C_T sqrt(M/c). A Borel minimizer can be selected: on each
such compact the argmin correspondence is nonempty, compact, and has a
closed graph. The resulting local selectors can be patched on a compact
exhaustion. No uniqueness is needed.

The native individual heights needed for T1 do exist in the saved
reduction: HNU35 H1--H2 records the two individual nonnegative heights
h_0,h_1 and the SAME original row, with the two-sided bound
|(Y+L_k)h_i|<=A_j. The harmonic union is a subsequent construction, not
a prerequisite for T1. The common entrance strip and anchor budgets
remain those of the native reduction.

## 2. Exact material and receiving comparisons

Follow a free characteristic z(t)=Phi_(t-s)z_s. In transported coordinates
a=Phi_(t-s)b the quadratic penalty in T3 is independent of t. At a fixed
classical stage, compact active sets and local classical regularity make
t -> m_(n,c)(t,z(t)) locally Lipschitz. At each time where this one-variable
function is differentiable, Danskin's elementary minimum rule gives

    d/dt m_(n,c)(t,z(t)) = Y F_n(t,a)                 (T5)

for EVERY active minimizer a. Indeed the left and right directional
derivatives are the maximum and minimum of the active derivatives; when
they agree all active derivatives agree. This is a statement along each
individual characteristic, rather than an assertion valid only at
Lebesgue-almost every phase point.

For every velocity mark w use the competitor a+(0,w) at z+(0,w).
The quadratic difference a-z is unchanged, so

    m_(n,c)(t,z+(0,w))-m_(n,c)(t,z)
       <=F_n(t,a+(0,w))-F_n(t,a).                      (T6)

Every far receiving mark is included. At a differentiability time in T5,
select the original source row k_n(t,a,w). On |w|>rho, T5--T6 give

    (Y+L_(k_n(t,a),|w|>rho))m_(n,c)(t,z)
       <= A_n+C_(n,R,M) rho^(2-sigma)                 (T7)

before the center leaves its declared phase/height compact. The omitted
small-mark integral on F_n is bounded using its finite classical C2_v
norm on the active-source neighborhood and increment evenness. The
constant in T7 may depend on n; rho is chosen AFTER that classical stage.

There is also a uniform geometric receiving bound. For each fixed a,

    z -> sqrt(F_n(t,a)+c|P_t(a-z)|^2)

is sqrt(c)||P_t||-Lipschitz. The infimum of functions with the same
Lipschitz constant has that constant. Hence

    |sqrt(m_(n,c)(t,z+(0,w)))-sqrt(m_(n,c)(t,z))|
                         <=L_c |w|,
    L_c=C_T sqrt(c).                                  (T8)

This bound is global, independent of n, and concerns actual center
receivers. It is stronger than an upper Hessian bound at differentiable
centers. No derivative of the minimizer map appears.

## 3. Actual finite-rate center laws

At fixed n,c,rho choose a Borel minimizer as above and use the physical
center row

    k_center(t,z,w)=k_n(t,a(t,z),w),       |w|>rho.      (T9)

This has finite total intensity. Poisson thinning from the fixed upper
row Lambda nu(dw)1_(|w|>rho), interlaced with free kinetic motion, constructs
a genuine path even though the selected coefficient is merely Borel.
It has X'=V and no compensating velocity drift, by evenness. Set

    H_t=m_(n,c)(t,Z_t),       r_t=H_t/(1+H_t).          (T10)

Stop at the first exit from the declared legal center/height region,
including its TRUE exit value, and then freeze. On each jump-free path
segment, T5 holds at almost every path time. Thus the ordinary finite-rate
chain rule and T7 prove

    H_t-(A_n+e_n)t is a supermartingale,
    phi_R(H_t)-(A_n+e_n)t is a supermartingale,
    phi_R(H)=RH/(R+H),       R>=1,                      (T11)

where rho can be chosen to make e_n<=1/n on the current compact. The
exit overshoot is not replaced by the pre-exit height. The nonnegative
terminal state also gives the usual maximal bound

    P(sup_(t<=T)H_t>=M)
                      <=[E H_0+(A_n+e_n)T]/M.         (T12)

As usual one may first use a threshold below M and increase it to M,
so a supremum existing only as a left limit is included. The same bound
for the transported physical p-moment, 0<p<min(1,sigma), follows from
Y<(x-tv,v)>^p=0 and the uniform upper stable generator bound. Therefore
the legal stopping regions can exhaust the strip with exit probability
tending to zero, provided the original source boxes are taken late
enough for T4. The order is: fix c and a finite source/height box, choose
its native/classical stage, then choose rho sufficiently small. A diagonal
exhausts boxes and sends rho to zero.

There is no optimizer-mismatch term in T11. These are actual pathwise
height coordinates of actual finite-rate processes.

## 4. A deterministic compactified jump-square bound

The map s -> s^2/(1+s^2) is globally Lipschitz on [0,infinity).
Thus T8 implies at every actual finite-stage physical jump

    |r'-r|<=min(1,C L_c|w|),
    Gamma_r:=integral (r'-r)^2 k_center(w)nu(dw)
                              <=C Lambda L_c^sigma=:C_c. (T13)

The truncation only reduces this integral. In particular, for each fixed c,

    integral_(|w|<=delta) (r'-r)^2 k_center(w)nu(dw)
                              <=C c delta^(2-sigma).  (T14)

The right side tends to zero uniformly in n. Hence this construction
cannot create vertical diffusion or nonzero vertical jumps out of a
vanishing physical mark. This special property is not true for the
general HSP35 height construction.

Write Abar_n=A_n+e_n and let P_n^rho r denote the actual stopped generator.
Concavity in T11 gives S_n=Abar_n-P_n^rho r>=0 and the decomposition

    r_t=r_0+M_t+Abar_n t-D_n(t),
    D_n(t)=integral_0^t S_n(s)ds,
    E D_n(T)<=1+Abar_n T,
    d<M>_t<=C_c dt.                                    (T15)

After a frozen legal exit, use P_n^rho r=0 in this formula. The exit
probability disappears in the exhaustion. Thus D_n is a genuinely
increasing path clock; it is not an expected non-path-carried activity.

## 5. Stretching the clock gives a genuine limiting law

This section gives the compactness argument explicitly to avoid imposing
martingale-problem existence for the discontinuous full selected row.
Put s=t+D_n(t), let t_n(s) be its inverse up to physical time T, and stop
the stretched path when t_n reaches T. Its total stretched duration
Theta_n satisfies

    E Theta_n<=T+1+Abar_n T.                            (T16)

Extend all coordinates constantly afterward with an inactive control.
Before the declared legal exit, q_n=dt_n/ds lies in (0,1], and the exact
stretched characteristics in state (t,x,v,r) are

    dt/ds=q_n,       dx/ds=q_n v,
    b_r=(Abar_n+1)q_n-1,
    J_n(dw,dzeta)=q_n k_center(w)1_(|w|>rho_n)nu(dw)
                                  delta_(r'-r)(dzeta). (T17)

At a finite-stage legal exit the physical and height coordinates are
frozen while physical time continues to T. On that frozen part put
q_n=1/(1+Abar_n), b_r=0, dx/ds=0, and J_n=0; equivalently, carry the
live indicator on the physical transport and jump terms of T17. The
formula b_r=(Abar_n+1)q_n-1 remains exact. The proved vanishing exit
probability removes this inactive part in the un-stopped limiting strip.
After physical T, every coordinate and the clock itself are frozen.

The joint truncation is (chi_0(w)w,zeta), with chi_0 smooth and even,
equal to one near zero. Its physical drift correction is zero by
evenness. The height drift b_r already includes the FULL height jump
generator; no additional height first-moment integral is inserted.

The drift in r is uniformly bounded, its martingale bracket rate is
at most C_c q_n, and its state stays in [0,1]. The physical velocity
increments have the usual uniform upper stable bound: split at a mark
radius eta, use the large-jump probability C delta eta^(-sigma), and
the compensated small-jump second moment C delta eta^(2-sigma).
After physical compact containment, the x drift is bounded. These
bounds give Aldous tightness of the joint stretched paths in the usual
cadlag J1 space. Compact containment in FINITE height follows from T12,
which remains valid after the clock change. T16 pays the unbounded
random stretched duration. Thus no height-infinity clock defect is lost.

Here is the characteristic identification needed in this compactness
step. Record q_n and the joint Levy measure multiplied by
min(|w|^2+|zeta|^2,1) as relaxed predictable controls. The bounds T13--T14,
the physical stable far-tail bound, and |zeta|<=1 make their closure
compact on a local state box. Small-joint-mark Taylor remainders vanish
uniformly by T14 and the corresponding physical second-moment estimate.
Consequently there is NO diffusion mass or vertical-jump mass at w=0.
On each fixed physical annulus, the limiting marginal is q k(w)nu(dw),
with lambda<=k<=Lambda and even k. Averaging any relaxed controls retains
these facts: the averaged marginal divided by the averaged q is again an
even row in the same interval. The source/receiver constraint in T8 is
closed at finite H and finite w. Smooth compact core evaluations are
continuous under this characteristic topology, with a common bounded
dominating constant on every local box. Passing the stopped martingale
identities against bounded continuous past-cylinder tests identifies the
limiting joint generator. Approximation then gives the full martingale
identities. This uses actual path laws throughout, so their controls are
carried by the actual pre-jump state.

In the active limiting stretched process, denote its averaged clock
rate by q. The generator has exactly the form T17 with A in place of
Abar_n and no small-mark defect. In particular,

    q=0  ==>  physical phase fixed, dr/ds=-1.          (T18)

The martingale bracket is absolutely continuous with respect to q ds;
it is constant on every flat interval of the physical clock. Hence such
an interval carries only a genuine downward height ramp. The same is
true of clock time on the zero-q set outside its open flat intervals.

Collapse the clock by the right-continuous inverse, choosing the END
of a flat interval for the physical-time state. The physical process is
cadlag, X'=V, and has an even full stable velocity row in [lambda,Lambda],
because q ds pushes forward exactly to physical dt. Downward height
ramps become downward jumps or downward singular continuous variation.
An ordinary physical jump can be adjacent to such a ramp; the additional
height loss only improves the following one-sided receiving constraint:

    sqrt(H') <= sqrt(H)+L_c|w|                         (T19)

at every physical jump in the compensator sense. There cannot be an
unpaid physical jump inside a collapsed flat interval: its physical
martingale bracket is constant there. Equivalently, pass T8 at each
physical annulus before collapsing, and retain only the favorable
downward height change on its adjacent flat clock piece.

The inequalities for every bounded phi_R in T11 pass in the same
characteristic limit as

    C phi_R<=Aq

on the active stretched clock. At q=0 their derivative is nonpositive.
After clock collapse, phi_R(H_t)-At is a supermartingale. Increasing R
therefore yields the honest optional inequality

    E[H_tau | F_theta] <= H_theta+A E[tau-theta | F_theta] (T20)

and the maximal bound T12 with A, including true exit values when a
further honest stop is made. This also excludes visits or approaches
to infinite height on any finite strip. All actual physical receiving
heights in T19 are the limiting center-law heights; no original F_n
receiver is substituted for them.

## 6. Finite-c native separation survives on the same actual law

Use two such constructions for the individual native heights, on the
same physical strip. Assume their exact saved pair barrier EHT E18:

    F_(0,n)(t,a)+F_(1,n)(t,b)
       >=[2 exp(-c_bar epsilon_n)-1-d_0(a,b)^(epsilon_n)]_+
                                                        /epsilon_n,
    epsilon_n ->0.                                    (T21)

At each fixed c and M, center heights at most M have genuine contacts
with F_(i,n)<=M and Euclidean displacement at most C_T sqrt(M/c).
For a same-time kinetic distance d_0, the center/contact distance error
is at most C_T (M/c)^(1/[2(1+sigma)]) when M/c<=1. Taking n to infinity
in T21 gives the closed finite-c center conclusion

    H_0,H_1<=M  ==>  d_0(Z_0,Z_1)
       >=c_1 exp[-C_1(M+1)]
                          -C_2(M/c)^(1/[2(1+sigma)]). (T22)

The constants include the fixed metric equivalences and the native
barrier constants. This assertion concerns any independent pair of the
two actual center laws at the same physical time. One way to pass it is
to use the joint stretched-path compactness above for the product laws.
The inverse clocks converge at almost every physical time; the
exceptional flat-clock values and cadlag jump times form a null set.
Thus the original closed pair constraint passes at almost every physical
time. The limiting physical and finite-height paths are cadlag, so
approaching an interior time from good later times extends T22 to every
interior time, first for strict height thresholds and then by increasing
rational thresholds. No convergence of a deterministic envelope field
at every exceptional time is assumed.

In particular, for each fixed M a sufficiently large FIXED c makes
the right side of T22 positive. There is no uniform positive gap for
arbitrarily large M at one fixed c. The required lower bound for c is
exponential in M (with the displayed kinetic exponent), not merely
polynomial.

## 7. The one-sided loss activity is locally deterministic

Let g be a positive decreasing C1 height weight and

    b(H)=-(log g)'(H).

Assume b is locally bounded and nonnegative. Define the actual physical
LOSS activity

    A_g^- = integral k(w) E[(sqrt(g(H))-sqrt(g(H')))_+^2
                                      | physical mark w]nu(dw). (T23)

Only this one-sided quantity is needed to retain FSP36's good original
receiving packet: a receiver with g(H')<g(H)/2 spends at least
(1-1/sqrt(2))^2 g(H) in T23. Favorable downward height changes need
not be charged to this packet reserve.

For H<=M, T19 gives H'<=H+2L_c sqrt(M)|w|+L_c^2|w|^2.
Put B_M=1+sup_(0<=a<=M+1)b(a). On
|w|<=[4L_c(1+sqrt(M))]^-1 the height increase is at most one, and

    1-sqrt(g(H')/g(H))
       <=C B_M L_c(1+sqrt(M))|w|

whenever H'>H. On all other marks the positive part is at most one.
Integration of min(C R|w|,1)^2 against the full stable measure gives

    A_g^-/g(H)
       <=C Lambda [L_c(1+sqrt(M))B_M]^sigma
       <=C c^(sigma/2)[(1+sqrt(M))B_M]^sigma,
                     on H<=M.                         (T24)

No factor 1/g(H) occurs beyond the displayed normalization. This is
precisely why controlling only the adverse receiving-height direction
is useful. T24 concerns the actual limiting physical receiver kernel.

For DHC36's double-exponential tail weight,
B_M<=C_epsilon exp(epsilon M), so one sufficient FSP good-age condition
on H<=M is

    h c^(sigma/2)(1+M)^(sigma/2)exp(epsilon sigma M)
                                      <=c_epsilon.    (T25)

The constants in T24 are fixed at c; they are not uniform as c increases.

## 8. Exact surviving schedule obligations

T22 and T25 can be made compatible at a SINGLE fine age. For example,
c=h^(-a), M=kappa log(1/h) permits strict inequalities of the schematic
form

    a>2(1+sigma)C_gap kappa,
    a/2+epsilon kappa<1/sigma,                          (T26)

after retaining all fixed metric constants. Small enough kappa allows
such an a. This algebra is not a complete current comparison.

With c fixed, the range of heights separated by T22 stops at a multiple
of log c. Also, the age at which T25 first covers all of those heights
shrinks with c. The actual risk at that entrance age is not bounded
below uniformly by this construction. Propagating a fixed coarse risk
with HCC36's generic C D log(m/D)/h clock retains its true c-dependent
loss. The high-height weighted source tail cannot be declared smaller
than that actual risk without a proved comparison.

If instead c varies along the observer diagonal, Danskin's parameter
identity is

    partial_c m_(n,c)=|P_t(a-z)|^2<=m_(n,c)/c           (T27)

at parameter differentiability points. An increasing curvature schedule
therefore contributes the adverse height drift at most (c'/c)H in the
physical direction where it increases. For a DHC weight, its Euler
integral can cost order (c'/c) D L log L, L=1+log(mass/D).
It is not the fixed source cost C epsilon A D L. A cancellation or a
different schedule must pay T27 before a changing-c argument is valid.

Thus TCM36 closes a finite-c ACTUAL receiving-activity interface. It
does not close the native coarse/fine ledger, does not identify an HSP
height with EHT's deficit, and does not prove the unrestricted target.

## Exact repository inputs

* ICG35, `research/2026-11-20-duality-contact/notes/alternative_inf_contact_curvature_and_genuine_map_increments.md`,
  `a70297b878b12548ae5f27d0ff2e3d3bdaf0851e`: single-contact transport and
  translated original-receiver comparison.
* HNU35, `research/2026-11-20-duality-contact/notes/envelope_harmonic_native_union_and_uniform_label_contacts.md`,
  `c14aa3b066bac8e77338f3b9a506d5b4d9cef99c`: individual nonnegative
  native source inequalities H1--H2 and actual cutoff/tail order.
* EHT35, `research/2026-11-20-duality-contact/notes/original_scaled_envelope_height_compactness.md`,
  `503304cdeba4d06b37e77bf1321ab7586672034a`: exact native pair barrier
  E18. Its barycentric envelope is not the object T3.
* HAT35, `research/2026-11-20-duality-contact/notes/alternative_height_activity_tightness_and_vertical_generator.md`,
  `e09c0f8d5240cef68dfb1918f84a290a5059cf9f`: compatible joint truncation
  and general normalized-characteristic conventions. T13--T18 remove
  the vertical jump/diffusion defects possible in that general setup.
* FSP36, `direct_original_row_far_score_packet_and_activity_gate.md`,
  `d2b9744e915a36cac07abac8cdf38f4420c0a508`, independently audited in
  `particle_audit_original_row_far_score_packet.md`,
  `69a943beae31c4c505323f9025597c366a8b0788`.
* HCC36, `direct_hardcap_copy_clock_and_native_noise_ceiling.md`,
  `4e832df0e8d5ec180915bb537d52f5bf02af307f`: the generic copy clock and
  the mandatory own-noise fine ceiling.
