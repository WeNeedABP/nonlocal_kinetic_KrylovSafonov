# Direct source domination for actual pair traces under spatial density gains

Date: 2026-11-01. Author: `/root/direct_route/audit_ock`.
Status: proved sufficient criteria and their controlled-oblique applications.
These criteria do not assert a spatial density for a general stable kinetic
law. They identify nontrivial classes where the arbitrary Borel source
weight can be paid without assigning its values at random crossing times.

## PSD1. Notation and the direct prelimit estimate

Work on a positive-time strip [a,T] in dimension one. Let r_t(x) be
the spatial density of the actual one-particle law, whenever such a
density is supplied by a separate theorem. The phase law may remain
singular in velocity. For a deterministic Borel source set F define

    R(F)=integral_a^T P((t,X_t,V_t) in F)dt,
    m_t=P((t,X_t,V_t) in F).

The spatial source submeasure
P(X_t in dx,(t,X_t,V_t) in F) has a density g_t satisfying

    0<=g_t<=r_t,       integral g_t=m_t<=1.

One may choose these densities jointly almost everywhere via the
Radon--Nikodym derivative of the corresponding spacetime measure.
Let nu_delta(F) denote the actual independent-pair trace with the
extra first-particle source indicator 1_F, spatial separation
0<X_t-X'_t<delta, bounded velocities |V_t|,|V'_t|<=B, and weight
(V_t-V'_t)_+^p. Put

    A_delta r(x)=delta^(-1) integral_(x-delta)^x r(y)dy.

Independence and the bound on the velocity weight give directly

    nu_delta(F)
      <=(2B)^p integral_a^T integral g_t(x) A_delta r_t(x)dx dt. (PSD1)

The bound is uniform for every delta>0. It does not involve a limiting
crossing count, a pointwise representative of F at a random time, or a
new predictable-test assertion. The velocity patch could also be
inserted into g_t, which only reduces its mass.

## PSD2. Uniform source powers from L2 in time and Lr in space

Suppose r belongs to L2([a,T];L^r(R)) for some 2<r<infinity. Define

    alpha=(r-2)/(r-1),       A=r/(r-1).

Young's convolution inequality and spatial Holder give

    integral g_t A_delta r_t
       <=||g_t||_(r/(r-1)) ||r_t||_r.

Interpolate the source subdensity between L1 and Lr, using g_t<=r_t:

    ||g_t||_(r/(r-1))
       <=m_t^alpha ||r_t||_r^(1/(r-1)).

Thus the per-time expression is at most m_t^alpha ||r_t||_r^A.
Apply Holder in time with exponents 2/A and 2/alpha; these are conjugate
because A+alpha=2. Since m_t^2<=m_t,

    sup_(delta>0) nu_delta(F)
       <=(2B)^p ||r||_(L2_t Lr_x)^A R(F)^(alpha/2).   (PSD2)

The same formula extends to r=infinity by its direct limiting proof,
with A=alpha=1. If the spatial density is uniformly bounded in both
time and space, the stronger immediate bound is

    sup_delta nu_delta(F)<=(2B)^p ||r||_infinity R(F). (PSD3)

These estimates hold for arbitrary Borel F, including irregular phase
sets, and for singular conditional velocity distributions.

For example, the bounded-spatial-write theorem in
`direct_packet_spatial_reset_gain.md` gives a uniform bounded spatial
density away from the initial time and hence PSD3. The single-focal
occupation theorem gives L2_t H^b_x for every b<beta/2. For any
2<r<2/(1-2b), the elementary Fourier-weight and Hausdorff--Young bound
embeds H^b into Lr. Applying PSD2 and then taking b and r toward these
strict endpoints proves every source power

    0<zeta<beta/(1+beta)                              (PSD4)

in that class. Exact endpoint embedding is unnecessary for this claim.
The same reasoning for an occupation shell exponent beta_eff gives
all zeta<beta_eff/(1+beta_eff).

## PSD3. L2 spacetime density alone supplies a uniform qualitative modulus

Suppose only r in L2([a,T]xR). Let

    Tail(K)=integral_(r>K) r(t,x)^2 dx dt.

Since g<=r,

    ||g||_2^2<=integral g r<=K R(F)+Tail(K).

The operator A_delta is an L2 spacetime contraction. Therefore PSD1
gives the uniform-all-delta estimate

    sup_delta nu_delta(F)
      <=(2B)^p ||r||_2 [K R(F)+Tail(K)]^(1/2),        (PSD5)

for every K>0. First make Tail(K) small and then R(F) small. This
proves uniform absolute continuity of the source traces with respect
to actual phase occupation, without requiring an explicit power modulus.

For the limiting small-delta expression one can sharpen the formula.
Spatial translations are strongly continuous on spacetime L2, so
A_delta r->r in L2. Since ||g||_2<=||r||_2, uniformly in source F,

    limsup_(delta->0) nu_delta(F)
       <=(2B)^p integral g r
       <=(2B)^p [K R(F)+Tail(K)].                    (PSD6)

No product is evaluated on a randomly selected crossing time.

There is also a time-density consequence. The unweighted-source trace
densities are bounded by
(2B)^p integral r_t A_delta r_t dx. These upper densities converge in
L1(dt) to (2B)^p integral r_t^2 dx, by the same spacetime L2 estimate.
Every weak time-measure limit of the traces is therefore absolutely
continuous and bounded by that integrable time density. This conclusion
uses the additional L2 spatial occupation input; PCT or PTF alone do
not supply it.

## PSD4. Time-Frostman plus off-focus Lr control gives another source power

Assume the unweighted pair traces obey a uniform interval estimate

    nu_delta(I)<=C |I|^theta,       theta>0,           (PSD7)

as proved in `direct_pair_crossing_time_frostman.md`. Suppose also that
for one fixed focus tau and some r>2,

    ||r_t||_r<=C |t-tau|^(-(1-1/r)),
                                      t!=tau, t in [a,T].   (PSD8)

The r=infinity version is permitted. Put alpha=(r-2)/(r-1), with
alpha=1 at infinity. On the strip |t-tau|<=h, the weighted trace is
at most the unweighted trace, hence at most C h^theta. Outside it,
PSD1 and the spatial interpolation from PSD2 give

    integral_(|t-tau|>h) pair_source_density(t)dt
       <=C h^(-1) integral_a^T m_t^alpha dt
       <=C h^(-1)(T-a)^(1-alpha) R(F)^alpha.

The power h^(-1) is exact: raising PSD8's norm to r/(r-1) cancels
the r dependence. Optimizing h=R(F)^(alpha/(1+theta)) for small R(F)
and paying larger R(F) by total mass yields

    sup_delta nu_delta(F)
       <=C R(F)^(alpha theta/(1+theta)).             (PSD9)

If the strip meets an endpoint, its intersection is still an interval
of length at most 2h. If tau is outside [a,T], the same proof applies
with an empty or truncated strip. Constants can be chosen uniformly
for tau in a bounded set.

## PSD5. Application to bounded and moment-controlled oblique defects

The audited single-focus and bounded-oblique-defect bounds give

    |f_X(t,xi)|<=min(1,C exp[-c|(t-tau)xi|^rho]),
    rho=sigma/(1+sigma).

Fourier inversion implies PSD8 with r=infinity. Hence PTF and PSD9
give the arbitrary-Borel-source power theta/(1+theta), uniformly in
delta, even on an interval containing the possible singular focal
terminal time. That single time has zero prelimit time measure, and
PTF controls the entire shrinking strip around it.

For the controlled-oblique gamma-moment class, the audited pointwise
bound is instead

    |f_X(t,xi)|<=min(1,C exp[-c Z^rho]+C_gamma Z^(-gamma)),
    Z=|(t-tau)xi|.

If gamma>1/2, choose an exponent s in [1,2) with gamma s>1, and let
r=s/(s-1)>2. The displayed profile belongs to Ls as a function of Z.
Changing frequency variables and applying inverse Hausdorff--Young
gives

    ||r_t||_r<=C |t-tau|^(-1/s)
              =C |t-tau|^(-(1-1/r)),

which is PSD8. When 1/2<gamma<=1 one can choose any

    0<alpha<min(1,2-1/gamma).

When gamma>1, the profile is integrable and r=infinity, alpha=1 is
available. Therefore PSD9 proves positive arbitrary-source domination
throughout the robust oblique-moment range gamma>1/2. In some moment
regimes it gives a larger power than the direct Sobolev application
of PSD2; either sufficient estimate is legitimate.

The later independently audited critical product theorem
`carrier_packing_pair_trace_critical_power.md` supplies the time-Frostman
input with theta=beta for every p>=2. The complementary range
p>1+sigma when sigma<1 follows from pure-jump variation. Thus all the
source conclusions above include the critical quadratic pair weight.
The concentration exponent and
all constants depend on the relevant structural, moment, and buffer
parameters. These are substantive extra classes where the source-weight
step is paid. They do not supply PSD8, an L2 spatial occupation density,
or arbitrary-source domination for unrestricted measurable stable rows.
