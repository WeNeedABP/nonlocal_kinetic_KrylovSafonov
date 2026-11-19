# Relative comparison on reserved jump cohorts and a fixed-metric common phase component

Date: 19 November 2026 UTC. Author: `/root/native_law`.
Identifier: **RCS32**, version 1.
Status: actual-law auxiliary comparison. The two-jump application below
has a useful small-order range but does NOT close the native metric
and color-retention parameters.

## 1. Exact law, source and what is conditioned upon

Use the original q_U law of UGL32/FSR32, continued by the midpoint m
after its honest original-domain exit tau. The actual raw profile,
contacts, full receivers and all pre-exit source costs are unchanged.
Assume

    0<sigma<2/3,   sigma<kappa<1-sigma/2,
    beta=1-kappa,  a_0=sigma/(2beta)<1,
    E U(t wedge tau,Z_(t wedge tau))<=B_t=b0+a t.       (RCS1)

The source rate a includes the actual regularizer payment
`C epsilon[1/(kappa-sigma)+1/sigma]`. It is not free when kappa or
epsilon is changed. The fixed metric has A_Q>=1; take 0<epsilon<=1.

Inputs read completely: FSR32 `e902634da45d332d37d2bb5cf6a71edfc9b4d89a`,
UGL32 `5c721217102b734b832735f360707121a55f0c78`, ZBU32
`13364903477669cc33c67f721b252a011b191c57`, and their reviews. OSF32
`7f2c7430ce2336c6fae9481dc4f597302ba64546` supplies the fixed-stage
local-action construction used below; its independent review is
`da167f6ceaa7bf6fba39b4f7089bbd3e26209592`.

The source-transfer warning in CBT, blob
`239c508d0cffbe2ac68c96eef6e21a68cfe696ff`, and the finite-total-rate
likelihood theorem FDG, blob `58483b2c8a38aed7e6c931d1e51c304f8ab0a0f3`,
audit `5492b5920106d481dec05c47895b687f5e0cb1a1`, were also read in full.
Neither is asserted to already prove the conditional comparison here.

Reserve an even STATE-INDEPENDENT finite channel

    j(w)nu(dw),   0<=j(w)<=lambda/4,   int j nu<infinity.

Its compound-Poisson path is denoted J, with schedule law Pi. Every
reserved jump is actually applied; this is not a state-dependent
accept/reject gate. The remaining predictable row is `q_actual-j`,
bounded below by lambda/4. The reference has additive residual row
`m-j` and the SAME reserved schedule J.

At a fixed classical stage this is an actual decomposition. Construct
the residual law conditionally on a fixed finite J path, using the
local bounded-action likelihood and its reverse on increasing compact
or height stops. The residual upper-row bound prevents explosion;
adding one fixed finite J path does not change that conclusion. The
row at time t uses only the already occurred portion of J, so these
conditional constructions are causal. Equivalently one can start from
independent additive residual and reserved Poisson drivers and change
only the residual compensator, first at a bounded-action stop.

The likelihood has conditional mean one for EVERY fixed reserved
schedule at those stops. Local uniqueness and nonexplosion remove the
stops, preserving the schedule marginal Pi. The reserved compensator
is unchanged in the joint causal filtration; summing the two channels
gives exactly q_actual. Stopped uniqueness therefore identifies this
law with the original UGL law before tau and its stated continuation
afterward. No different actual occupation is substituted.

A cohort is specified by a PREDECLARED Borel schedule weight

    0<=g(J)<=1,          m_g=int g dPi>0.               (RCS2)

It may depend on a fixed initial phase or known initial tag. It may
not depend on the residual path, a later height, an enabled receiver
gate or a native acceptance event. Such extra events have separate
costs. A weight can be realized by one additional independent uniform
variable; its only nontrivial information is the reserved schedule.

## 2. A sublinear full action paid by the actual source

The same capped radial integral used in FSR gives, at every live state,

    int |q_U-m|^2nu(dw)<=C(K_0+K_1 U^a_0),
    K_0=1+(A_Q/epsilon)^[sigma/(2-kappa)],
    K_1=(A_Q/epsilon^2)^a_0.                          (RCS3)

The constant depends only on the fixed order, kappa and structural
tuple; it retains the positive gap `2(1-kappa)-sigma` in its radial
integrals. To see (RCS3), use

    |delta_w^2 U|<=4sqrt(U A_Q)|w|+2A_Q|w|^2

for |w|<=1. After dividing by epsilon |w|^kappa, split the two terms
and keep the selector cap. The first radial integral is bounded by
`C(A_Q U/epsilon^2)^[sigma/(2beta)]`; the second by
`C(A_Q/epsilon)^[sigma/(2-kappa)]`. All large marks have finite
total rate and give the first constant in K_0.

The same right side bounds the rate relative entropy between
`q_actual-j` and `m-j`, because their difference is q_actual-m and
both rates remain in one fixed positive ellipticity interval. After
tau this difference is zero. Thus no post-exit U value or field growth
estimate is needed in the action itself; the actual exit state is
still retained in both full laws.

## 3. Relative comparison of the entire weighted cohort

Let P_g and Q_g denote the normalized joint laws of the reserved
schedule and the residual path, weighted by g/m_g, for the actual and
additive-reference constructions respectively. Their initial law and
reserved schedule distribution are identical.

Then

    KL(P_g||Q_g)
       <=C[K_0 h+K_1 m_g^(-a_0) int_0^h B_t^a_0 dt].  (RCS4)

Consequently the UNNORMALIZED endpoint submeasures, of common mass
m_g, satisfy

    ||mu_g-nu_g||_TV
       <=C m_g [K_0 h+K_1 m_g^(-a_0)
                                      int_0^h B_t^a_0dt]^(1/2). (RCS5)

This is a relative error bound. It is not obtained by subtracting a
whole-law Pinsker error from a much smaller cohort mass.

Here is the source and limiting justification. Temporarily change the
actual residual row to m-j after the first live height U>=N. Before
that stop the full action is deterministically bounded by (RCS3).
For each fixed schedule J, the marked likelihood has mean one and
the exact conditional relative-entropy formula. The pasting preserves
the reserved schedule law, including after the temporary stop.

The pre-stop source law agrees with the original law, even conditional
on J, by local stopped uniqueness for that fixed driving schedule.
In the full joint law, Hölder and g<=1 give at every time

    E[g 1_live U^a_0]
       <=(E[g 1_live U])^a_0 (E g)^(1-a_0)
       <=B_t^a_0 m_g^(1-a_0).                        (RCS6)

Only the ORIGINAL unconditional source bound is used for the second
line. No assertion that it survives future conditioning without a
cost is made. The inverse factor m_g^(-a_0) in (RCS4) records that
cost exactly.

Integrate the conditional likelihood entropy against g(J)Pi(dJ), use
(RCS3) and (RCS6), and divide by m_g. This proves (RCS4) for the
temporarily stopped comparison, uniformly in N. Under a coupling with
the same schedule, its unnormalized cohort differs from the original
one only on the height-hit event, whose weighted mass is at most B_h/N.
Let N increase to infinity. Total variation convergence and lower
semicontinuity of relative entropy give (RCS4); Pinsker gives (RCS5).

If b0=0, (RCS4) reads

    KL(P_g||Q_g)
       <=C[K_0 h+K_1 a^a_0 m_g^(-a_0) h^(1+a_0)].     (RCS7)

For the actual classical ZBU approximation add
`C K_1 m_g^(-a_0)b0^a_0 h`, which tends to zero when j tends to
infinity first at fixed alpha, metric, h and reserved channel.

## 4. Two reserved jumps give exactly the same reference phase packet

For a concrete unit-spatial-gap calibration take initial phases

    (x_0,v_0)=(-e/2,0),   (x_1,v_1)=(e/2,0),   |e|=1.

Small fixed perturbations of these phases only change the constants;
the displayed version suffices to make every scale and Jacobian exact.
For 0<h<=h_0 reserve the common even channel

    j_h(w)=j_0 1_(1/(2h)<=|w|<=3/h),   0<j_0<=lambda/4.

Its total rate is c_j h^sigma. Restrict its schedule to exactly two
jumps, with

    tau_1 in [h/8,h/4],    tau_2 in [h/2,5h/8],
    y in B_(1/100)(0),     c in B_(1/(100h))(0).

For initial tag i set

    d_tau=tau_2-tau_1,
    w_(1,i)=[y-x_i-(h-tau_2)c]/d_tau,
    w_(2,i)=c-w_(1,i).                                (RCS8)

The resulting ballistic terminal phase is exactly (y,c). The bounds
on the displayed box give

    0.96/h<=|w_(1,i)|<=2.08/h,
    0.95/h<=|w_(2,i)|<=2.09/h,

so every prescribed mark lies strictly inside the reserved annulus.
The change of variables `(y,c)->(w_1,w_2)` has absolute Jacobian
`d_tau^(-d)`. The ordered two-jump schedule density pulled back to
these parameters is

    p_i=e^(-c_j h^(1+sigma))
        j_0^2 |w_(1,i)|^(-d-sigma)|w_(2,i)|^(-d-sigma)
                                                    d_tau^(-d).

It is between two positive structural multiples of h^(d+2sigma).
Choose the common parameter measure with density min(p_0,p_1) on
this box, and push it into the two reserved schedule spaces using
(RCS8). These are schedule submeasures dominated by Pi; equivalently
they have weights g_i between zero and one. Their equal mass obeys

    c h^(2+2sigma)<=m_h<=C h^(2+2sigma).               (RCS9)

There are two h-sized time intervals, a fixed y-volume and a c-volume
of size h^(-d). Together with the pulled-back density h^(d+2sigma),
these prove the exponent in (RCS9). The dimension cancels from that
exponent, although the constants retain its dependence.

Under the additive reference, the residual row m-j_h is the same for
both tags and independent of the reserved schedule. The full terminal
phase is its integrated Lévy noise plus the ballistic terminal phase
(y,c). Since the latter has the SAME common parameter measure for
both cohorts, their reference endpoint submeasures are IDENTICAL:

    nu_(0,g_0)=nu_(1,g_1)=:nu_h,       mass(nu_h)=m_h.  (RCS10)

No receiving Jacobian of a state-dependent future or phase-density
minorization is used. The only Jacobian is the explicit finite
ballistic map (RCS8); all subsequent reference noise is independent
and additive. The actual state-dependent future is paid by (RCS5).

## 5. A genuine fixed-metric common phase component for sigma<1/2

Assume each actual entrance has the zero-birth source bound in (RCS1).
Combining (RCS7) and (RCS9) gives a relative endpoint error at most

    delta_h=C[K_0 h+K_1 a^a_0
                          h^[1-(1+2sigma)a_0]]^(1/2). (RCS11)

This tends to zero at each FIXED metric and selector provided

    a_0(1+2sigma)<1,
    sigma<kappa<1-sigma/2-sigma^2.                   (RCS12)

The interval in (RCS12) is nonempty exactly when sigma<1/2. For
sufficiently small h (depending on the retained constants), each
actual cohort of mass m_h is within m_h/2 of nu_h in total variation.
Hence the two actual cohort phase measures, and therefore the two full
actual endpoint phase measures, have a common component of mass at
least m_h/2. This follows from

    mass(mu_0 wedge mu_1)=m_h-(1/2)||mu_0-mu_1||_TV

for the equal-mass cohort measures and the triangle inequality through
nu_h. This is a full PHASE statement in this restricted selector class.

The constants are uniform in native indices at fixed metric and h;
the vanishing classical birth correction is paid as in Section 3.
The actual midpoint continuation at the original-domain exit was
included throughout. If a live-before-exit component is required,
subtract only the two actual domain-exit probabilities, which vanish
in the native exhaustion order. Literal receiving phases were kept.

## 6. The remaining metric and retention conflict

The lower component just proved is not uniform in the sharp metric:
K_0 and K_1 in (RCS3) retain their positive powers of A_Q. To use the
existing ZBU color-retention certificate against m_h, one still needs
at least

    a h/H < c h^(2+2sigma),
    H>=c a h^(-1-2sigma),
    L>2H+2c_0+C_B e^(-L).                            (RCS13)

The metric also satisfies `A_Q>=b>=4H e^(2L)`. Thus the smallness
condition in (RCS11) generally asks for a time exponentially small
in L, whereas (RCS13), with the positive baseline source in a, allows
only a polynomially small h in L. For fixed positive order, sharpening
L along the current certificate strategy does not reconcile these
requirements. Varying epsilon retains its regularizer source in a;
SSD32 supplies the corresponding source/metric tradeoff.

This is an identified conflict of SUFFICIENT CERTIFICATES. It does not
say that the actual source error equals a h/H, that the actual relative
entropy saturates (RCS11), or that a better complementary-field estimate
is impossible. In particular it does not settle the exact target even
in the stated small-order selector range.

The useful new interface is the relative actual-law comparison on a
reserved schedule and its exact common reference phase packet. A
closing native argument would have to improve its source-sensitive
metric cost, its actual retained-color/receipt-height error, or both.
