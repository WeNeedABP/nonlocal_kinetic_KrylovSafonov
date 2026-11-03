# Weak critical observed-velocity tails for the actual full law

Date: 3 November 2026. Author: `/root/copy_current`.
Status: complete auxiliary derivation from the actual endpoint occupation
lemma in `root_weak_critical_streaming_velocity_tail.md` (VCW), restated
in WCT1; independent audit requested. The original row is
not replaced by an additive row. Only the independent observation noise
uses an additive heat kernel.

## WCT1. Actual endpoint input and its precise scope

Let the actual adapted law on [0,T] have X'=V, an increment-even stable
upper row, zero symmetric-truncation velocity drift, no continuous
velocity martingale, and bounded initial velocity. The root endpoint
occupation argument gives, for every coordinate j and every Borel E,

    E integral_0^T |V_t^j| 1_(|V_t^j|>=R) 1_E(X_t^j)dt
                       <=C R^(-sigma) |E|,     R>=R_*.       (WCT1)

Consequently the positive coordinate measure

    mu_(j,R)(E)=E integral_0^T 1_(|V_t^j|>=R)1_E(X_t^j)dt

has density at most C R^(-1-sigma). Constants may depend on the bounded
initial velocity, T, d, sigma, and the original upper-row constant.
Neither an initial-position moment nor a phase density is assumed.

For clarity, the endpoint test behind WCT1 is
psi_R(v)=R^sigma chi(v/R), where chi is smooth, odd, nondecreasing,
zero on [-1/2,1/2], and equal to sign(v) outside [-1,1]. The even
second-difference generator has |L psi_R|<=C uniformly in R. The actual
weak-sigma MAXIMAL tail gives E sup_(t<=T)|psi_R(V_t)|<=C for R>=R_*.
Apply the localized product formula to F(X)psi_R(V), with F'=phi>=0
and 0<=F<=||phi||_1. Its nonnegative transport term is at least
R^sigma |V|1_(|V|>=R)phi(X). Fatou yields WCT1. The maximal tail pays
the random localization endpoints; a deterministic-time tail alone
would not justify that step. Coordinate projections retain an even
stable upper row, as already checked in LVM2.

The result is a bound AFTER physical time is integrated out. It does
not assert domination by dt dx for arbitrary current-time tests.
Inherited GCO used a bounded velocity test at a fixed scale; LVM used
unbounded substable powers and gave strong q moments for q<1+sigma.
WCT1 is their critical weak-tail refinement using a scale-R flat test.

## WCT2. The independent copy has the same weak endpoint uniformly in h

Let (G_h^x,G_h^v) be the reflected additive isotropic sigma-stable copy
with fixed amplitude A>0. Its j-th coordinate pair is a one-dimensional
additive kinetic stable copy. Normalize A to include the harmless
coordinate projection constant, and put

    a_h=(A h)^(1/sigma),        r_h=h a_h.

Hou--Zhang, [arXiv:2410.18614v2](https://arxiv.org/html/2410.18614v2),
Theorem 1.1, supplies the joint profile used in CVM. In dimension one,
discarding its distance factor (which is at most one) gives

    k_1(x,z)<=C(1+|x|+|z|)^(-2-sigma).

This source was checked directly on 3 November. It is invoked only for
this independent additive copy. Kinetic scaling therefore yields

    k_h(x,z)<=C/(h a_h^2)
                     (1+|x|/r_h+|z|/a_h)^(-2-sigma).

Integrating in |z|>R and dropping the x dependence gives, for ALL R,h>0,

    sup_x integral_(|z|>R) k_h(x,z)dz
       <=C/r_h (1+R/a_h)^(-1-sigma)
       <=C a_h^(1+sigma)/r_h R^(-1-sigma)
       =C A R^(-1-sigma).                            (WCT2)

Thus for every deterministic shift x and every interval E of length |E|,

    P(x+G_h^(x,j) in E, |G_h^(v,j)|>R)
                          <=C A |E| R^(-1-sigma).    (WCT3)

The constant is uniform down to h=0 and also for arbitrarily large h.
No unconditional (1+sigma)-moment, or even first moment at sigma<=1,
is used. The spatial restriction is essential.

## WCT3. Full observed velocity, no actual velocity killing

Set O_x=X_t+G_h^x and O_v=V_t+G_h^v, with the copy independent of the
actual law. For every Q>0, every R>=C_d R_*, and every FIXED h>0,

    integral_0^T P(|O_v|>R, |O_x|<=Q)dt
                  <=C(1+A T)Q R^(-1-sigma).           (WCT4)

To prove the actual-velocity part, use
{|V|>R/2} subset union_j {|V_j|>R/(2 sqrt(d))} and the inclusion
{|O_x|<=Q} subset {|O_x^j|<=Q}. Conditional on the original law,
the latter probability is the fixed convolution

    f_(h,Q)(X_j)=integral_(-Q)^Q kappa_h^j(y-X_j)dy.

It is nonnegative with integral 2Q over X_j. Pair it with the already
time-collapsed density bound following WCT1 to obtain
C Q R^(-1-sigma), then sum coordinates. For the noise part, condition
on X_t and use WCT3, again with the coordinate union bound. Its physical
time integral costs C A T Q R^(-1-sigma). The event |O_v|>R is contained
in those two parts, proving WCT4.

The same bound holds for every genuine surviving subpopulation by
positive domination, with no dependence on its killing radius. No
conditional phase density of the actual law appears. All h are handled
with the same constants, but the proof does not permit replacing h by
an arbitrary time-dependent h(t) in the actual-velocity convolution:
that would require a different use of the collapsed estimate.

Write p=1+sigma. On the finite observed measure

    dnu_(h,Q)=1_(|y|<=Q) p_Z(t,h,y,z) dt dy dz,

whose total mass is at most T, WCT4 says

    ||z||_(L^(p,infinity)(nu_(h,Q)))<=C_(Q,T),         (WCT5)

uniformly in h. For thresholds below C_d R_* use total mass T, absorbing
that fixed threshold into the constant. Thus the displayed weak norm
is a bound at every threshold, not just at high velocity.

## WCT4. Exact endpoint pairing and the remaining score loss

Let f be a measurable scalar or vector function with |f|<=1 and
e=integral |f|^2 dnu_(h,Q). For 0<e<=T, the decreasing rearrangements
satisfy

    |z|^*(s)<=K s^(-1/p),
    |f|^*(s)<=min(1,sqrt(e/s)),       0<s<T,

with K controlled in WCT5. The Hardy--Littlewood inequality, split at
s=e, gives the following uniform bounds:

    integral |z||f| dnu <=
      C K e^((p-1)/p),                         1<p<2;
      C K sqrt(e) [1+log(T/e)],                  p=2;
      C_p K T^(1/2-1/p) sqrt(e),                p>2. (WCT6)

The zero-error case follows by absolute continuity of the integral.
At p=2 a slightly sharper logarithm is available from a truncation and
ordinary Cauchy--Schwarz: since the weak tail gives
integral_(|z|<=M)|z|^2 dnu <=C K^2[1+log_+(M sqrt(T)/K)]
and integral_(|z|>M)|z|dnu <=C K^2/M, choose
M=K/sqrt(e). This improves the middle line to

    integral |z||f|dnu <=C K sqrt(e[1+log(T/e)]).      (WCT7)

In that truncation, thresholds below K/sqrt(T) are paid by total mass;
this is why the logarithm is dimensionless. Constants absorb fixed T.

Applied to a bounded posterior difference, WCT6--7 attain the limiting
innovation exponent sigma/(1+sigma) when sigma<1, the critical square
root with a logarithm at sigma=1, and a square root when sigma>1.
LVM and CVM previously permitted the strict subcritical q<1+sigma
version. This endpoint refinement does not alter the spatial score
|grad kappa_h|/kappa_h<=C h^(-1-1/sigma) in the actual signed RFX
transport current. It supplies no sign, no additional amplitude-band
telescope, and no permission to exchange the current's true time and
copied-horizon faces.

## WCT5. Critical strong moments are not claimed

CVM2 shows that for every fixed spatial copy output the independent
additive copy has infinite conditional moment of order 1+sigma.
Consequently the full copied bound cannot in general be upgraded to a
strong L^(1+sigma) estimate, even for a bounded latent phase prior.
The weak endpoint is the correct statement for this observer.

For the actual law alone the upper-row endpoint statement is also
only weak. The scaled test does not sum over dyadic R without a further
budget: its generator and endpoint costs are uniform for each R, and
their sum need not be finite. No strong critical moment is inferred.

## WCT6. The local original-profile trace reaches its endpoint exponent

This consequence uses HCT's already audited actual receiving clock,
original post-jump profile fidelity, sharp spatial modulus, and the
same predictable higher cap. Its proof requires a high-velocity TAIL,
not a strong velocity moment. Replace HCT2.2 by the actual-velocity
part of WCT3 and choose the fixed integer cap m so that
m sigma>=1+sigma. Writing p=1+sigma, the unchanged classifier gives

    integral_0^T r_Q(t,h)dt
       <=C[R^sigma/S+(1+Q)R^(-p)+R^(-m sigma)+exp(-cS)],
              S=log(1/h),     S0<=S<=c0/alpha.

Choose R of order [(1+Q)S]^(1/(sigma+p)), enlarged to the same fixed
lower threshold. HCT3's localized semigroup comparison for smaller h
then proves

    integral_0^T r_Q(t,h)dt
      <=C(1+Q)^(1-beta_*)[S^(-beta_*)+alpha^beta_*],
    beta_*=(1+sigma)/(1+2sigma)>1/2.                 (WCT8)

This statement is uniform in the original sharp family and concerns
its ORIGINAL spatial posterior. It retains HCT's fixed-T and sharp
modulus qualifications. No changed law or refitted original profile
has been introduced.

The same endpoint substitution is valid in HCT5's outgoing extension
Y=X+hV+N_a, uniformly for 0<a<=C0 h^sigma. On the good noise and
|V|<=1/h event, |Y|<=Q still implies |X|<=Q+2. Coordinate projection
of WCT1 gives the required actual bound

    integral_0^T P(|V_t|>R, |X_t|<=Q+2)dt
                         <=C(1+Q)R^(-p).

The discarded |V|>1/h and |N_a|>1 cases still cost C h^sigma.
Thus HCT5.1 holds with beta_loc replaced by beta_* and its existing
linear factor 1+Q unchanged.

For comparison with the still conditional band-current route, the
endpoint innovation exponent is gamma_*=min(1/2,sigma/(1+sigma)),
with WCT7's logarithmic correction at sigma=1. Its margin is

    beta_*+gamma_*-1 =
       sigma^2/[(1+2sigma)(1+sigma)],       0<sigma<=1;
       1/[2(1+2sigma)],                    1<=sigma<2.

Both expressions agree at sigma=1 and are positive. This removes a
strict-subcritical choice of q from that comparison; it does not
provide either the missing critical spatial score or a genuine
amplitude/shear information decrement. The local response work already
had an exponent above one half, so no previously failed summability
gate is claimed to close merely from this endpoint improvement.
