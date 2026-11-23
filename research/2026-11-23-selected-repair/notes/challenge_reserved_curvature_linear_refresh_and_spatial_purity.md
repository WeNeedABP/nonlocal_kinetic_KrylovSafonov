# Full reserved curvature pays a linear-height refresh and spatial purity

Date: 23 November 2026. Author: `/root/proof_frontier`.
Identifier: **RSP37**.
Status: **written auxiliary lemmas; independent audit requested**.
The refresh changes the physical law. No raw optimization property is
transferred, and no spatial overlap lower bound or target theorem is claimed.

## 1. Exact inputs and distinction from earlier refresh resources

The complete DCC35 source
`../../2026-11-22-rigorous-transfer/notes/communication_direct_capped_common_calendar_law.md`,
blob `5cf0aecc91c7266e5a5dd228a410b92bfa9ee9b6`, and its matching audit
`971f57c4998fad5e06cdca9f182b39d5b36fb543` were read in this window.
The actual RTO law has the same pointwise cap inequalities, with its
declared source allowance and positive slack included in C below.

For comparison, the complete SPR35/RVR35 source
`../../2026-11-22-rigorous-transfer/notes/communication_spatial_purity_and_source_paid_velocity_resets.md`,
blob `38964f4d982e8d9c0745faa7ac9ad0a7fbc78ec3`, and its exact audit
`7e4d1a736e5189d6da424a84dfe617209f185a4a` were read. The complete HMR35
source `communication_unscaled_height_moments_through_scheduled_resets.md`,
blob `1b02a828c2ad3a66d2845ff2f461da6e701c13e1`, and audit
`7d0195d4b13cfaf93cc5940768a06133225baa75` were also read. Those lemmas
start from the original source upper bound without DCC's absolute-curvature
reserve. HMR retains a fixed fractional unscaled height moment through a
specified reset schedule. The calculation here uses that additional reserve
to retain the first moment through a continuous finite-rate refresh.

Fix one classical stage. On all phase space let 0<=f_i<=H, i=0,1,
with max(f_0,f_1)=H everywhere. Set

    nu(dw)=|w|^(-d-sigma)dw,  m=nu/2,
    J_i(t,x,v)=int |delta_w^2 f_i(t,x,v)| m(dw).

Let one fixed common finite-interlacing row q satisfy a<=q<=b, be even,
and have a full constant stable floor, as in DCC/RTO. Assume globally

    (Y+L_q)f_i+delta J_i <= C(t),  delta>0.              (S1)

C is nonnegative and integrable on the fixed horizon. All receivers are
the true global cap values. Neither immutable entrance labels nor a realized
future covariance enter q. After q has been selected, it is kept fixed as
a state/calendar function in every auxiliary construction below.

## 2. A literal receiving inequality from full paired curvature

Fix a probability density psi supported in |u|<=L, with finite supremum,
and a source velocity bound |v|<=R. Define

    C_psi=||psi||_infinity (R+L)^(d+sigma).             (S2)

For every nonnegative receiving field f and every such source,

    int psi(u) f(t,x,u) du <= 2 f(t,x,v)+2 C_psi J_f.  (S3)

Indeed the reflected receiver is nonnegative, and therefore

    int psi(u)f(t,x,u)du
      <=int psi(u)[f(t,x,u)+f(t,x,2v-u)]du
      =2f(t,x,v)+int psi(u)delta_(u-v)^2 f(t,x,v)du.

On this receiving support, psi(v+w)<=C_psi |w|^(-d-sigma).
The last integral is at most 2C_psi J_f. There is no deleted large
receiver and no arbitrary extension at a source-box boundary.

## 3. A paired even refresh retains the first-height ledger without growth

Let g(t,x,v) be any Borel gate in [0,1], supported where |v|<=R.
Independently add Poisson proposals at a constant rate theta. At each
proposal draw U with density psi and a fair sign. If the gate accepts
(with probability g), replace v by U for the positive sign and by 2v-U
for the negative sign; otherwise leave the phase unchanged. Position and
actual calendar time are unchanged at the event.

This finite-rate operation has the even increment density

    j_z(w)=theta g(z)[psi(v+w)+psi(v-w)]/2.             (S4)

At every source it is bounded above by theta C_psi nu(dw). Its generator is

    L_j f(z)=(theta g(z)/2)int psi(u)delta_(u-v)^2 f(z)du,
    |L_j f(z)|<=theta C_psi J_f(z).                    (S5)

Choose theta C_psi<=delta/2. The new common row q+j/nu is then even,
lies in [a,b+delta/2], and satisfies the global inequality

    (Y+L_q+L_j)f_i+(delta/2)J_i <= C(t).              (S6)

The construction is literal finite interlacing of the existing q process
and an independent finite proposal stream. It retains the full stable
background. For every bounded honest stop s<=T, stopped Dynkin gives

    E f_i(s,Z_s)+(delta/2)E int_0^s J_i(t,Z_t)dt
      <=E f_i(0,Z_0)+E int_0^s C(t)dt.                (S7)

Thus any number of refresh events during a fixed horizon retains the
same first-height budget. This is a Poisson process with finitely many
events almost surely, not an infinite-rate limit. The two signs are
essential: (S6) uses the even pair, and it does not hold on the conditioned
positive-sign cohort alone. A positive-sign event really has the common
absolute receiving law psi, but its receiving height is priced only in
the complete unconditioned paired ledger.

An optional source-box stop keeps its true exit value, including a
reflected refresh receiver outside that box. No exited path is revived.
The global caps make such stopping unnecessary for (S7).

The new row need not lie in the original optimizer's declared [a,b] box,
and it is not asserted to optimize any entropy on its new prior. It is an
auxiliary common even law with structural bounds and the same literal
native fields. An optimizer with this channel built into its feasible
class would require its own existence and comparison argument.

## 4. Pure absolute refresh: the exact extra first-height growth

If instead every accepted proposal replaces v by U, the added generator
is theta g R_psi, where R_psi f=int psi f-f. Equation (S3) gives

    theta g R_psi f <= theta f+2theta C_psi J_f.

For 2theta C_psi<=delta/2, the resulting, generally non-even auxiliary
law satisfies

    A_new f_i+(delta/2)J_i <= C(t)+theta f_i.           (S8)

Applying Dynkin to exp(-theta t)f_i retains every true receiver and gives

    E exp(-theta s)f_i(s,Z_s)
      +(delta/2)E int_0^s exp(-theta t)J_i(t,Z_t)dt
      <=E f_i(0,Z_0)+E int_0^s exp(-theta t)C(t)dt.    (S9)

This is a fixed-horizon first-moment estimate independent of H and of
the realized count. Evenness must not be attributed to this variant.

## 5. A direct linear observability inequality at the same spatial point

Let mu_0,mu_1 be finite source measures on the SAME calendar-phase
space, with |v|<=R. Passive labels can be included and erased. Write
m_i for the (t,x) projection, m=m_0+m_1, p_i=dm_i/dm, and

    Omega_X=int min(p_0,p_1)dm,
    M=sum_i int f_i dmu_i,  K=sum_i int J_i dmu_i.

The spatial receiver averages B_i(t,x)=int psi(u)f_i(t,x,u)du obey
B_0+B_1>=H, because max(f_0,f_1)=H at EVERY common receiver. Hence

    H Omega_X <=sum_i int B_i dm_i <=2M+2C_psi K.      (S10)

The first inequality integrates B_0+B_1 against the maximal common
submeasure of m_0,m_1. The second is (S3) on each actual source.
Equivalently,

    K >= (H Omega_X-2M)/(2C_psi).                      (S11)

No density of m_i, velocity regularity, or independent-pair coupling is
assumed. This is a full-curvature form of the older spatial-purity
principle, not a claim that spatial purity itself is a new mechanism.

For own-cohort occupation measures of either the original q law or the
paired refreshed law, (S7) and the own first-height bound give an actual
calendar-time overlap upper bound C/H on fixed source compacts. The
retained source completion beta R delta g_i J_i has coefficient at least
a structural multiple of R/H when beta=B/H and g_i>=exp(-B).
Consequently (S11) identifies the precise kind of spatial overlap that
can be charged to that retained reserve, with the displayed M debit.

## 6. The shrinking-layer gate is still present

The Gaussian posterior in RTO mixes different spatial positions. Its
opposite-color ambiguity is not Omega_X in (S10): two spatially disjoint
measures can have positive Gaussian-observed ambiguity. No inequality
in this note compares those two quantities or transfers material action
to a spatially shifted source.

The full PRF32 two-reset source and audit were read:
`../../2026-11-19-morning-continuation/notes/receiving_two_reset_polynomial_spatial_overlap.md`,
blob `2fe7af6a15423793a9d6baa98e517cdb3e1b04d3`, audit
`52f38c6f4e30f6217c67a05dfc46a6226f2b164f`. Its future translation smoothing
requires a row independent of position in its declared forecast chart.
The general RTO row does not have that property. The added refresh above
does not remove this phase dependence, and that overlap theorem cannot
be imported into (S7) solely from the presence of a refresh channel.

A new history argument must connect the actual shrinking-layer hard
decision current to the common-calendar receiving geometry in (S10), or
control it by another genuine source/decision reserve. The first-height
refresh resource is a positive auxiliary estimate; it does not provide
that missing connection or resolve the unrestricted target.
