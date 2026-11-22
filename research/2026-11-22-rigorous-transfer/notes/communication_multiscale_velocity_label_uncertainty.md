# All velocity scales of the exact native label are paid

Date: 22 November 2026. Author: `/root/original_communication`.
Identifier: **MVC35**.
Status: **proved multiscale native-label and jump-current estimate;
independent audit requested**.

The exact smooth live classifier supplies more than a bound at the
implementation mesh. Its original absolute jump action pays the true
label Brier uncertainty at ALL velocity observation scales, with the
critical fractional weight. For a heavy-tailed observation with bounded
relative derivatives, it also pays the accumulated negative part of
the full rough-row jump current over all logarithmic velocity scales.
The observer leaves (t,x) unchanged. The kinetic horizontal current is
not controlled by this result, and true killing terms cannot be summed
over infinitely many scales using their total mass alone.

## 1. Actual classifier and exact ancestry

Use the actual native law and exact saturation from SCP35-contact,
`contact_separated_label_posterior_and_two_direction_current.md`, exact
**b5c0031a012264a08b63ebb68981af038d1dc6cc**, Sections 1--3. Its input
COL35, exact **2fe65b2d223cddbe7a7cf99210bc10fcca835cdc**, was fully
audited at **07a8f1523e9e55e565e4f871706a201cfc99f42e**. Let mu be
any positive submeasure of the actual live physical or whole operational
occupation, including any retained held-row index. The common original
smooth phase function X=psi(G0) satisfies

    0<=X<=1 globally,
    X=I in {0,1} at every actual live source,
    D_X(mu):=int mu(dz)int |Delta_w X(z)|nu(dw)<infinity,
    nu(dw)=|w|^(-d-sigma)dw,     0<sigma<2.            (M1)

The full native resource gives D_X(mu)=O(alpha). It holds at every
fractional order because psi is flat on each live range: at such a
sender |Delta X|<=C|Delta G0|^2 for EVERY complete receiver. No generic
first-variation assumption on a smooth function at sigma>=1 is made.
All source and receiving values in M1 are the original complete X.

The exact full-mark Brier identity used below is NPC35-contact,
`contact_native_feature_posterior_full_mark_current.md`, exact
**215895212b035ea72f3ebee7ce3910887cafc093**, audited at
**6bf413f76eb3d2065f953ae0b1cfd5f6dc37df75**. We give its elementary
velocity-only specialization, with the true bit rather than an
approximate feature.

The earlier faithful-velocity mechanism and its unresolved horizontal
term are VCC,
`../../2026-11-04-window/core_velocity_observation_colored_current.md`,
exact **73692896ea51051c34296cea82fb197c2dc4f5b7**. Its COMPLETE source
was reread. VCC pays a bounded-jump matrix current at one faithful
velocity scale by its decoder error, and retains the mixed current.
The new assertion here is the critical ALL-SCALE summation from M1
for the full stable jump row. No novelty is claimed for VCC's relative
derivative argument or for NPC's exact sourcewise current identity.

## 2. Fiberwise velocity observation and exact Brier interpretation

Fix an integer or real m>(d+sigma)/2 and use the probability density

    phi_r(w)=c_m r^(-d)(1+|w|^2/r^2)^(-m),   r>0.    (M2)

The strict inequality on m will be used in the scale integral. One
may choose m>(d+sigma+4)/2 once if additional moments are convenient.
This observation fixes the BASE (t,x). Disintegrate mu over that base
and retain any hidden index in its conditional source law. Define
on each nonzero base fiber

    u_r(v)=int phi_r(v-v0)mu(dv0,dIheld),
    u_(1,r)(v)=int X(t,x,v0)phi_r(v-v0)mu(dv0,dIheld),
    p_r=u_(1,r)/u_r,
    B_r=int u_r p_r(1-p_r).                         (M3)

The last integral also integrates the BASE marginal. A zero fiber
contributes zero. No density of that base marginal is assumed. The
strict positivity of phi_r supplies the velocity posterior on every
nonzero fiber. Since X is exactly binary on mu, p_r is the actual
immutable-label posterior for this SAME source prior.

Conditional variance is no larger than mean square error with any
receiving predictor, in particular the original X(t,x,v). Therefore

    B_r <= int mu(dz)int phi_r(w)|Delta_w X(z)|^2dw
         <= int mu(dz)int phi_r(w)|Delta_w X(z)|dw.   (M4)

The receiver need not be live or binary. Its value is simply a bounded
competitor for the conditional mean. This is not a replacement of a
posterior by that competitor in a derivative or generator identity.

## 3. The critical scale integral is exactly the original jump kernel

For every w!=0 a change of variables u=|w|/r gives

    int_0^infinity r^(-1-sigma)phi_r(w)dr
       =C_(d,sigma,m)|w|^(-d-sigma),                 (M5)

    C_(d,sigma,m)
       =c_m int_0^infinity u^(d+sigma-1)(1+u^2)^(-m)du<infinity.

The integral converges at zero since d+sigma>0 and at infinity since
2m>d+sigma. Tonelli applied to the NONNEGATIVE right side of M4 now
gives the main all-scale bound

    int_0^infinity B_r r^(-sigma) dr/r
                         <=C_(d,sigma,m) D_X(mu).    (M6)

In the native regime this is O(alpha), with no implementation mesh h
and no fine-scale cutoff. The individual estimate B_r<=C r^sigma D_X
is valid but is insufficient by itself to obtain M6: integrating that
crude bound would introduce a false logarithmic divergence. M5 is the
exact scale summation that removes it.

For dyadic r_j=2^j, j in Z, the same conclusion is

    sum_j r_j^(-sigma) B_(r_j)<=C D_X(mu).           (M7)

Indeed sum_j r_j^(-sigma)phi_(r_j)(w)<=C|w|^(-d-sigma): split the
geometric sum at r_j comparable with |w|. The smaller scales converge
because 2m>d+sigma and the larger scales because d+sigma>0. Neither
the integral nor the dyadic estimate silently discards large velocities.

M4--M7 also hold for a Gaussian velocity observation. For the rough
current in Section 5 we retain M2, since its global relative derivative
and local translation bounds are available uniformly. A Gaussian
cannot be substituted into that argument without an additional proof.

Every statement remains valid after multiplying mu by a fixed
nonnegative Borel BASE weight, with the corresponding weighted original
jump budget on the right. Arbitrary radius-dependent weights require
their own displayed bound and are not implicit in M6.

## 4. All-scale posterior derivatives on their own carrier

The density M2 satisfies |D_v^j phi_r|<=C_j r^(-j)phi_r for every fixed
order, and its logarithmic gradient is bounded by C/r. The centered
quotient formula and its iterates give

    r^j |D_v^j p_r|
       <=C_j E[|I-p_r| | receiving v]
       =2C_j p_r(1-p_r),           j>=1.            (M8)

For higher derivatives one differentiates u_r p_r=u_(1,r), subtracts
the centered source bit in the highest kernel derivative and uses the
bounded relative derivatives of u_r for the lower quotient terms.
This is the same exact-prior argument as NPC/SCP, in velocity only.

For example M6 and p_r(1-p_r)<=1 give

    int_0^infinity dr/r int u_r
       [r^(2-sigma)|D_v p_r|^2
                    +r^(2-sigma)|D_v^2 p_r|]
                                          <=C D_X(mu). (M9)

More generally int dr/r r^(j-sigma)int u_r|D_v^j p_r| is bounded by
C_j D_X(mu). The squared first derivative in M9 uses its own weighted
carrier u_r; no carrier broadening or source refitting is involved.
There is no assertion about spatial derivatives.

## 5. The full rough-row negative jump current is summable

Retain every latent source and its even row q(z,w), with

    0<=q(z,w)=q(z,-w)<=Lambda_*.

For a finite symmetric mark annulus A define its exact frozen-label
Brier first variation as in NPC:

    J_(r,q,A)=int mu(dz)int_A q(z,w)nu(dw)int
      [phi_r(v-v0-w)-phi_r(v-v0)](I-p_r(v))^2dv.     (M10)

Here z=(t,x,v0) with any retained hidden index, and the posterior is
the one in M3. The identity follows by expanding the Brier Euler tests
and adding the zero sourcewise mass weighted by I^2. In particular
the row is not redefined after observing v.

For |w|<=r, paired Taylor expansion, evenness, and the relative/local
translation bounds of M2 show that the absolute inner current is at
most C Lambda_* r^(-sigma)B_r. On |w|>r the entire incoming term in
M10 is NONNEGATIVE; the outgoing loss is bounded by the same quantity.
The incoming integral is finite because its integrand is bounded by
one and that tail has finite rate. Thus the full current exists and

    J_(r,q)>=-C Lambda_* r^(-sigma)B_r.             (M11)

Consequently its accumulated negative part is genuinely finite:

    int_0^infinity (J_(r,q))_- dr/r
                               <=C Lambda_* D_X(mu). (M12)

If q>=c_*>0, splitting off the constant row gives the exact positive
floor current c_* int u_r Gamma_1(p_r). Apply M11 to the remaining
nonnegative even row. For every 0<epsilon<R<infinity,

    int_epsilon^R J_(r,q)dr/r
      >=c_* int_epsilon^R dr/r int u_r Gamma_1(p_r)
                             -C Lambda_* D_X(mu).   (M13)

The constant is independent of epsilon,R. The full positive integral
may be infinite as those endpoints are removed; M12 controls the
negative part, not an unproved finite total current or dissipation.
One can also retain an r-dependent even row with the SAME upper/lower
bounds inside M10--M13, since the estimate uses M6 independently of the
row. This alone does not supply an evolution law for such moving rows.

## 6. Exact obstruction still retained

This is a velocity observation at the ORIGINAL base. It can use the
collapsed physical row from COL/SCP or any explicitly retained original
bounded row, but it is only its jump contribution that M12 pays.

Velocity smoothing does not commute with kinetic transport. The exact
Gaussian mixed current and the distinct heavier-tail identity were
already derived in VCC Sections 4--5. Their horizontal terms remain
present, and M9 does not bound them: no spatial derivative estimate
has been proved here. Nor has M6 been proved for a natural-size
kinetic/spatial observation at arbitrary ages.

Finally, a separate killing measure of mass O(alpha) cannot simply be
integrated against dr/r down to zero. Its logarithmic scale mass may
diverge. In a full information identity its actual outgoing/receiving
edge pairing and true terminal record must be kept; M12 is not an
automatic bound on that boundary term. These qualifications prevent
turning the all-scale jump-current gain into an unproved communication
or unrestricted Holder conclusion.
