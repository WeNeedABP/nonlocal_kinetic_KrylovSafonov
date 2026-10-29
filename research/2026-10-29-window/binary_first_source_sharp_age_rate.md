# One first receiver supplies O(alpha) source budgets and the sharp NBM age rate

Date: 2026-10-29. Author: `/root/binary_current`.

**Status:** written strengthening of CAR; author reconstructed;
independent review requested. The exact mixed-current upper bound
and unrestricted target remain unresolved.

Root suggested that a sufficiently thin channel lets the first
selected receiver alone retain both tag masses. The calculation
below verifies this and removes the count-entropy loss from the
source-cohort estimates. The original full-phase trace input is
NBM, whose priority and stronger rate are retained explicitly.

## FSR1. Thin the marked source, not the physical dynamics

Use the original law and fresh receiving density r_ell from CAR1.
Choose R0 so that P(|V_t|>R0)<=p_*/4 uniformly in t, and a smooth
chi_R equal to one on B_R0 and zero outside B_(2R0). Choose q>0
small enough both to make

    J_z(dv')=q chi_R(v)r_ell(v')dv'

a subkernel of the original jump measure and to ensure qT<=p_*/4.
Mark this channel. Let tau be its FIRST selected jump time and
record its receiver if tau<=S, with S+A<=T. After tau continue
the FULL original process through age A, including all later jumps.

The first-receiver source density in birth time is

    rho_s^1(dx,dI,dv')
      =q E[1_(N_(s-)=0)chi_R(V_s)delta_(X_s,I)](dx,dI)
                                             r_ell(v')dv'. (FSR1.1)

Since P(N_s>=1)<=E N_s<=qT, each tag has source mass at least

    q[p_*-P(|V_s|>R0)-P(N_s>=1)]>=q p_*/2.

Thus the total birth mass r_s^1 lies between q p_* and q, and
the normalized source still has both tag probabilities at least
p_*/2. Its phase beta moments are uniformly bounded as in CAR1.
The source is exactly a spatial tagged measure times the common
fresh-velocity density, despite the no-earlier-selection factor.
That factor is past-measurable and does not depend on the new mark.

No survival normalization is imposed after the birth. The future
cohort has the original even stable characteristics by optional
sampling and disintegration, exactly as in CAR1. The physical
coefficient is never replaced or reduced by the generally
non-even receiving channel.

## FSR2. First-receiver color and energy cost only O(alpha)

The capped-count identity OLU1 with n=1 gives directly

    E[1_(tau<=S)|b_alpha(tau,Z_tau)-I|]<=C alpha.    (FSR2.1)

Indeed the exact unclipped identity is
E[1_(tau<=S)d_tau^u]=E[1_(tau<=S)d_T^u]; the clipped terminal
deficit costs O(alpha), and terminal/receiver overshoots cost
O(alpha). No logarithmic count factor is necessary for one birth.

If delta_s is the normalized initial clipped deficit of the
first-receiver cohort, then

    integral_0^S r_s^1 delta_s ds<=C alpha.

The same original unclipped martingale and uniform cohort moments
give CAR2.3 on each cohort. Hence the birth-integrated later
clipped deficits and full color bracket are O(alpha). The
continuous martingale part of the color is included in this
bracket estimate, not silently excluded.

## FSR3. NBM's already established full-phase trace transfers without loss

NBM2--3, blob fb6d9edbeccc4dc30efbe578a274903e74ef5add, already
give a bounded classifier of the original immutable tag from the
full independent phase-copy observation with loss

    E loss_t(h)<=C/s,
    h=exp(-s),       S0<=s<=sigma/alpha,             (FSR3.1)

uniformly in physical time. This follows directly from its
near-binary level-set argument, before the comparison with the
live color. It is stronger here than ORT's spatial-only estimate.

Use that SAME original classifier on every first-receiver cohort.
At each original physical time there is at most one recorded birth
whose future cohort contributes. Therefore conditional-mean
optimality and the exact source bookkeeping give

    integral_0^S integral_0^A D_s^1(a,exp(-s0))da ds
       <=E integral_0^T loss_t(exp(-s0))dt
       <=C/s0,
    S0<=s0<=sigma/alpha.                             (FSR3.2)

The estimator's loss is nonnegative, so restricting to paths
after the first recorded birth can only decrease its integral.
There is no posterior monotonicity assertion under conditioning
and no count-entropy loss: the multiplicity is at most one.

## FSR4. Exact source-age lower bounds with the stronger rate

Keep CAR3--4's notation, now for the first-receiver cohort. Its
exact identity is still

    (partial_a-partial_h)D_s^1=-T_s^1.

For 0<a0<H<=A and epsilon=exp(-s0), CAR4's log-strip identity,
uniform coarse initial overlap, the lower bound r_s^1>=q p_*,
and (FSR3.2) yield

    integral_0^S integral_(Strip_(epsilon;a0,H))
                     R_s^1(a,h)da dh ds
                  >=S(H-a0) log s0-C.               (FSR4.1)

Here R_s^1 is the normalized positive-before-mark paired binary
current from CBR1. The same lower bound holds for its
curvature-sensitive upper envelope B_s^1. All receiving marks
are retained, with the exact original coefficient.

The unnormalized triangle identity likewise yields

    integral_0^S integral_(Triangle_(epsilon,H))
                              T_s^1(a,h)da dh ds
                            >=c_(S,H)-C/s0,          (FSR4.2)

where c_(S,H)>0 follows from both initial tag masses and the
positive copy on h in [H/2,H]. In contrast the literal initial
fresh-source curvature edge has the uniform upper bound

    integral_0^S integral_0^H B_s^1(0,h)dh ds
                      <=C S log(1+H/ell^sigma).       (FSR4.3)

For example choose s0=alpha^(-r) with any fixed 0<r<1.
Then (FSR4.1) grows at least as r S(H-a0) log(1/alpha)-C.
Alternatively any s0 tending to infinity with
alpha^gamma s0 tending to zero is compatible with a paid
one-color error C alpha^gamma log(1/epsilon). Thus the source
age debt persists at those affordable cutoffs; it is not caused
by the weaker count transfer previously used in CAR5.

## FSR5. Exact remaining obligation

The first source has O(alpha) color energy, a genuinely common
fresh velocity, and a finite normalized curvature edge. Its
actual original-law descendants nevertheless must supply the
diverging interior budget (FSR4.1) if a sharp failure family exists.
No upper estimate propagating (FSR4.3) into that interior has
been proved. The directed entropy identity alone does not
provide such an estimate.

This strengthens the source and scale quantifiers of CAR; it
does not manufacture overlap, does not invoke a newly realized
law, and does not settle the exact Holder problem.

Dependencies: CAR blob 9da361ce0edc205eed5a4e49bb0c1246426fb187;
CBR blob 5dd3b3572b229db29b7b87e036d95964a0d24507;
ORT blob 6f4bb53e0c99b94fac3487e471218befbbbdd5ee;
OLU blob dff516979027fa63cb85d0d789f7e5fd17514f06;
NBM blob fb6d9edbeccc4dc30efbe578a274903e74ef5add.
