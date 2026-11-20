# A finite change of jump intensity gives a native curvature lower bound

Date: 20 November 2026. Author: `/root/kinetic_mollification`.
Identifier: **FJR34**.
Status: a source-specific finite-scale kinetic regularization lemma on the
declared fixed-height experiment. It rules out vanishing ORIGINAL live
absolute curvature divided by alpha. Consequently it excludes diverging
alpha times the fixed-band dual multiplier. It does not exclude the
remaining finite, positive rescaled multipliers, and is not a generic
adjoint density theorem.

Complete inputs read: literal ZBU32
**13364903477669cc33c67f721b252a011b191c57**; FHK34
**7b81965cc5ec5ba73192298b41fda9f6c459033a**; FCM34;
OCR34 **26335f1b58d610186129b4d3e03395256a3a29f5** and its audit;
PFR34/RHP34; and the full prior AVS
**5f78f1e140f75db3cb166590e10f0c04935012a6**. AVS specifically
prevents inferring phase absolute continuity after a smooth original
receiving jump. The argument below instead uses the native fixed-height
separation and a finite, explicitly priced change of path law.

## 1. Statement and parameter order

Fix a positive comparison time T strictly inside the resource interval,
for example the FHK wedge time T_w. The two initial native anchors lie in
a fixed compact and have nonzero fixed cohort probabilities p_i>=p_*>0.
At each finite classical stage let P be the ACTUAL conservative common
state-only law of FHK, with even row

    ell <= q_j(t,z,w) <= U.                               (J1)

The row is frozen after its feedback construction. Let tau_i be the
declared box/own-height stopping time, and let

    A_j(t,z)=int |delta_w^2 W_j(t,z)| nu(dw),
    D_j(alpha)=E_P int_0^(T wedge tau_I) A_j(t,Z_t)/alpha dt. (J2)

The original equation has row k_j in [lambda,Lambda]; q_j need not equal
k_j. On every fixed source compact,

    |Y W_j| <= Lambda A_j/2 + h_j,                       (J3)

and the native globally nonnegative fields are

    alpha H_i=i+(1-2i)W_j+G_i+E_j.                       (J4)

The literal barrier has absolute stable curvature and material derivative
O(alpha) on fixed source compacts. Inside a sufficiently large classical
box E_j is the constant delta_j for all bounded receivers used below.
The own initial heights tend to zero in the stated classical/native
passage. Full A_j always retains every original mark.

There exists a FIXED structural height level M0, which may be chosen
larger than FHK's initial-face/exit requirement, and a number c_FJR>0 such
that every such declared FHK experiment with this level obeys

    liminf_(alpha->0) liminf_j D_j(alpha) >= c_FJR.        (J5)

The assertion includes the usual j-first source and cutoff debts. In
particular one cannot have D_j(alpha)->0 along an admissible diagonal.

The choices are: reference finite jump channel; M0; separation tolerance;
small retained mark radius epsilon; and only then the native/classical
limits. The likelihood constant may be enormous after epsilon is fixed.
It multiplies a quantity tending to zero, not the O(1/M0) height-exit
bound from the old law. This distinction removes a false circular
requirement that epsilon be small while its likelihood remain cheap.

## 2. An explicit two-jump reference with a common terminal part

Choose an even smooth probability density gamma_V supported in B_V,
bounded above by C V^(-d), and bounded below by c V^(-d) on B_(V/2).
Let

    g(dw)=rho gamma_V(w)dw.                             (J6)

The reference velocity has only this additive compound Poisson noise;
the position is its ordinary time integral. This is an INCREMENT channel,
not a receiving-velocity reset. Its evenness will retain zero drift.

Choose times s1 in [T/4,T/3] and s2 in [2T/3,3T/4], and retain exactly two
reference jumps before T. Starting from z_i=(x_i,v_i), the terminal phase is

    v=v_i+w1+w2,
    x=x_i+T v_i+(T-s1)w1+(T-s2)w2.                     (J7)

The Jacobian of (w1,w2) to (x,v) has absolute determinant (s2-s1)^d.
For (x,v) in one fixed common phase box B_1 x B_1, the inverse marks are

    w1=[x-x_i-Tv_i-(T-s2)(v-v_i)]/(s2-s1),
    w2=v-v_i-w1.

Choose V large enough, depending only on T and the initial anchor compact,
that both marks lie in B_(V/2) for both anchors and all these times and
terminal phases. Taking any fixed rho>0, the retained terminal measures
then dominate the same positive multiple of Lebesgue measure on that
box. Denote a common subprobability by nu_ref and its mass by m_ref>0.
For instance its density has the positive lower bound obtained from

    exp(-rho T) rho^2 |J1| |J2| c^2 V^(-2d) T^(-d).

All retained reference paths stay in one fixed source phase compact.
Disintegrating the retained path measures over their terminal phase
gives a coupling of the TWO reference path laws whose terminal phases
are exactly equal with probability at least m_ref. On that matching
event both reference paths stay in the declared compact. Nothing about
the original rough row is used to create this reference common part.

The channel satisfies the original stable domination

    g <= B_g nu,    B_g=C rho V^sigma,                   (J8)

at all sources, because it is additive and has bounded increments.

## 3. A finite change of intensity, with its exact likelihood cost

For a fixed 0<epsilon<1 define a new kernel

    K_j^epsilon(t,z,dw)
       =1_(|w|<=epsilon) q_j(t,z,w)nu(dw)+g(dw).         (J9)

It keeps the actual small-mark row, removes only a finite-rate set of
larger original marks, and adds the finite EVEN channel g. It is an
auxiliary comparison law, not a new solution of the original selector
problem. Its lower stable bound at large marks is not asserted.

Write K=q_j nu and theta=dK_j^epsilon/dK. Then theta is even and
0<=theta<=1+B_g/ell. The change of intensity has finite total variation,
and

    int (theta-1)^2 K
       <=C U epsilon^(-sigma)+C rho^2 V^sigma/ell
       =:C_lik(epsilon,rho,V).                         (J10)

Indeed the added part contributes int g^2/K<=B_g rho/ell; the removed
part has rate at most C U epsilon^(-sigma). This estimate is uniform in
the finite stage, the frozen feedback and alpha.

The compensated jump product with intensity ratio theta defines a
mean-one likelihood L_T. Zero ratios simply enforce absence of the
corresponding finite-rate jumps. The small-mark product is well-defined
because int |theta-1|K is finite. The elementary jump-product square
identity, localization and Gronwall give

    E_P L_T^2 <= exp[T C_lik].                         (J11)

Equivalently one may first cut off all marks at positive radius, prove
the finite-jump likelihood identity, and pass to the original small-mark
limit using the uniform bound in J11. Evenness makes the change in every
symmetric truncated first-moment drift exactly zero. Thus no compensating
velocity drift has been omitted.

Under Q_j^epsilon=L_T P, the coordinate process has exactly kernel J9.
For every path event E,

    Q_j^epsilon(E) <= exp[T C_lik/2] sqrt(P(E)).         (J12)

At the actual finite stages, both this identification and the independent
compound-Poisson representation are unambiguous: the retained constant
small-jump baseline plus the remaining finite annular proposal operator
have the same bounded-operator interlacing uniqueness as ODP/FHK. Adding
g uses an independent finite clock. No uniqueness assertion for an
unrestricted limiting rough martingale problem is needed.

## 4. The retained small jumps perturb the reference paths uniformly

Couple Q_j^epsilon with the reference using the same additive g clock and
marks. Their velocity difference is exactly the centered small-jump
martingale M^epsilon, and their position difference is its time integral:

    V_t^Q-V_t^ref=M_t^epsilon,
    X_t^Q-X_t^ref=int_0^t M_s^epsilon ds.                (J13)

The small row is still even and bounded above by U. Therefore

    E_Q sup_(t<=T)|M_t^epsilon|^2
                         <=C U T epsilon^(2-sigma).    (J14)

This holds for every 0<sigma<2, with no velocity first-moment premise.
The finite small-jump second moment, not the full stable second moment,
is used. It also remains valid with source-state dependence of arbitrary
measurability. The associated reference has its original independent
compound-Poisson law even though M^epsilon depends on the reference path.

Lift the reference coupling from Section 2 by the conditional laws of the
two small-jump paths given their respective reference paths. This retains
the correct Q marginals. Except for a set of probability at most

    C U T epsilon^(2-sigma)/r^2,                       (J15)

both velocity errors are at most r and both position errors at most Tr.
On the reference matching event, small r also keeps the Q paths in a
fixed slightly larger source compact. We will choose r to imply that
the two terminal phases are closer than the native fixed-core gap.

## 5. The changed law receives its OWN native height estimate

This is the decisive source step. We do not transfer the old normalized
height expectation by the possibly huge likelihood in J11.

On the fixed compact, use J3, the evenness of the retained row and g,
J8, and the literal barrier bounds directly. For sufficiently large j,
every receiver of J9 is still in the constant-cutoff part of E_j. Hence

    (Y+L_(K_j^epsilon)) H_i
        <=C_0+C_1 A_j/alpha+h_j/alpha.                 (J16)

C_0,C_1 are fixed after the reference channel and source compact are
chosen. They are independent of epsilon, M0, alpha and j. In particular
the barrier contribution of the removed original large marks is NOT
estimated by its rate epsilon^(-sigma): its full absolute stable second
difference is O(alpha). The added even finite channel is treated by
J8 against that same absolute curvature. This is where increment
evenness and the full receiving convention are used.

Fix a positive source-cost cap eta, say eta=1. Stop Q at the first of:
the original own-height/box exit tau_i; departure from the fixed source
compact; or the time when

    int_0^t A_j(s,Z_s)/alpha ds reaches eta.             (J17)

Before stopping, the source is an original live source. The pathwise
cost at the cost stop is at most eta, since the accumulated dt integral
is continuous. Stopped Dynkin for the globally nonnegative literal H_i
and J16 therefore imply

    Q(height exit before T and before the other stops)
       <=[H_i(0,z_i)+C_0 T+C_1 eta+T h_j/alpha]/M0.     (J18)

True jump receivers are retained. Finite-stage localization and the
subcritical receiving growth justify Dynkin exactly as in ZBU/FHK;
the new jumps are bounded and do not create a new tail problem.

On the other hand, the source-cost stopping event is bounded using its
ORIGINAL-law budget. Conditional on cohort i, Markov and J12 give

    Q_i(cost stop before T and tau_i)
       <=exp[T C_lik/2] sqrt[D_j(alpha)/(p_* eta)].     (J19)

Only this vanishing source cost is multiplied by the likelihood constant.
No source posterior, mean constraint, square-work budget or conditional
height estimate is borrowed from the old law.

## 6. Separation, coupling and the positive lower bound

Choose M0 so large that it satisfies the prior FHK exit requirement and

    2(C_0 T+C_1 eta+1)/M0 <= m_ref/8.                  (J20)

Declare the FHK feedback experiment with this M0 before optimizing its
objective. FHK/GAP give a number d_core(M0)>0 such that the two live
supports at each common physical time are separated by at least this
kinetic distance, for the stated small-alpha/classical range.

Choose a fixed r>0 so small that terminal coordinate errors (Tr,r) for
each path produce kinetic distance less than d_core(M0) between the two
actual terminals whenever their reference terminals coincide. Also take
r<1 so the reference good paths remain inside the chosen compact after
perturbation. NOW choose epsilon so small that J15 is at most m_ref/8.
These choices do not alter C_0,C_1 or M0.

On the reference matching event, if neither actual path has hit a height
exit or the source-cost cap and neither has a large small-jump error,
the two actual terminal phases lie in the two live cores and are closer
than their required separation. This is impossible. Thus the coupling,
J15, J18 and J19 yield, after the j-first height/source errors,

    m_ref <=m_ref/4
       +2 exp[T C_lik/2] sqrt[D_j(alpha)/(p_* eta)].    (J21)

Reducing the positive constant to retain all finite-stage errors gives
J5, for example with any sufficiently small constant below

    p_* eta (m_ref/8)^2 exp[-T C_lik].                 (J22)

No density of the ACTUAL perturbed law has been claimed. Its weak path
closeness is legitimate here because the compared native live supports
have a fixed positive separation. The explicit reference density is
only used to build a common terminal coupling. The approximation is
never tested against an arbitrary changing Borel decoder.

## 7. Consequence for the actual fixed-band dual

FHK's exact annular residual and deterministic fixed-band kernel envelope
give, for a near-minimizing multiplier tau on its separately declared
actual law,

    E_P int_0^(T wedge tau_I) A_j
         <=C_band/tau + E_ext,j,                     (J23)

where the full receiving exterior curvature debt is retained and tends
to zero at fixed alpha. J23 includes only the objective horizon on which
T_*-t is bounded below. Combine it with J5 to obtain the genuine upper
bound

    alpha tau <=C_band/c_FJR                         (J24)

in the admissible ordered limiting regime for multipliers responsible
for the fixed negative current gate. In particular alpha*tau cannot
diverge. No positive source allowance was needed for this upper bound.

Together with FCM34, this confines the remaining rescaled multiplier
to a fixed positive compact interval. The normalized own-height
curvature remains O(1) there. The proof does not eliminate that case,
make the original adjoint occupation absolutely continuous, or turn
PFR's exact full-fibre identity into a quantitative near-null theorem.

## Remaining obligation

The finite-jump argument is a genuine actual-source regularization
step: a vanishing normalized material/curvature defect cannot support
two native separated height cores over the fixed interval. Its price
is a structural constant that may be very small. To close the theorem,
one still needs to rule out the fixed-band optimized current when
alpha*tau stays between two positive structural constants, or find a
stronger source mechanism making J2 vanish in that regime.
