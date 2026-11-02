# Source-born tagged entropy primitives have a Sobolev Minty lift

Date: 2026-11-02. Author: /root/rank_source.
Status: new proper-class auxiliary candidate; independent audit requested.
Unlike PPA's untagged lift, this uses CIE's inverse crossing-speed bound.

## TSL1. Exact scope

Use PPA's scalar bounded-jump actual martingale law, finite first position
moment and E sup|V|^6<infinity, on a buffered nonatomic strip. Assume the
whole ordinary graph. In addition impose ONE fixed proper coefficient
class covered by CIE: its sufficiently near-constant class at any
0<sigma<2, or its stated strict low-order contrast class. Keep all CIE
negative/positive profile restrictions. This theorem is not an
arbitrary-row extension of the tagged current.

Let a_0>0 be one admissible CIE negative exponent. Choose

    0<a<min(a_0/2,1/2),       p=1+a>1.              (TSL1)

Let T_t be an adapted tag in [0,1]. It may start as an arbitrary bounded
F_s-measurable tag and stay constant thereafter. More generally allow
bounded predictable time drift and tag changes at a genuine finite-rate
category of actual velocity jumps, with uniformly bounded intensity.
Its tag increment may depend on the actual source mark. No separate
mark is sampled for the two-copy construction.

For bounded smooth eta with bounded first and second derivatives put

    C_(T eta)(t,m)=E[T_t eta(V_t)1_(R_t<=m)].

Let A_(T eta) denote its actual predictable generator/drift source and
G_(T eta)(t,m)=integral_0^m E[A_(T eta)|R_t=r]dr. This source is bounded.
For example, a selected jump contributes the correction
Delta T eta(V_-+w), in addition to T_- L eta(V_-); its bounded category
intensity pays this correction. Thus source/mark dependence is retained.

On every PPA common physical-observation Minty chart,

    C_(T eta) circ z belongs to W^(1,p)_loc.        (TSL2)

This includes tags born at actual finite-rate sources. It is an
aggregate Sobolev statement; it does not assert that an arbitrary
off-graph restriction of the resulting current is normal.

## TSL2. CIE pays a velocity-weighted inverse crossing moment

For a fixed nearby spatial level z, let N^z be the all-speed pair
crossing count and

    B_0^z=sum_(meetings with level z) |W_tau|^(-a_0).

CIE4 and the buffered PTC payment give E B_0^z<=C; CIE10 gives a
uniform exponential moment of N^z. Let L=1+sup|V|+sup|V'| and
theta=a/a_0<1/2. Concavity of the power theta gives

    sum |W_tau|^(-a)
       <=(N^z)^(1-theta) (B_0^z)^theta.

Holder followed by Cauchy--Schwarz therefore yields

    E[L^p sum |W_tau|^(-a)]
       <=(E B_0^z)^theta
          (E[L^(p/(1-theta)) N^z])^(1-theta)
       <=C.                                        (TSL3)

The required ordinary velocity moment is 2p/(1-theta)<6, paid by
TSL1 and the displayed H^6 scope. The count's second moment follows
from its exponential moment. This estimate uses the original law;
it is not a martingale calculation under a future velocity cutoff.

Coarea now gives the same uniform bound for the nonnegative tube

    E integral g_e(D_t) |W_t|^(1-a) L^p dt.         (TSL4)

For a compactly supported spatial mollifier only the nearby-level
bounds are used. For PPA's Gaussian observation, the same argument
applies: CIE's initial positive phase weight has at most polynomial
growth in the shifted level, while its negative phase payment is
uniform in the spatial center. The Gaussian integrates that polynomial
uniformly for widths at most one. Thus TSL4 applies to the exact
Gaussian overlap g_(sqrt(2)e) as well.

## TSL3. The joint tag/velocity pressure law

Retain the two tags in PPA's observed pair measure:

    lambda_e(dy,dv,dv',dT,dT')
       =sigma_e (v-v')^2/(2 Var_(nu_e)V)
                     nu_e(dv,dT)nu_e(dv',dT')dy,

where nu_e is the conditional joint law given the observed rank.
The base density is still sigma_e<=1. TSL4 and the Gaussian overlap
formula prove

    integral (1+|v|+|v'|)^p |v-v'|^(-p) dlambda_e
                        <=C.                       (TSL5)

Indeed the pressure pair has the tube weight W^2 and p=1+a, leaving
the tube power |W|^(1-a). A zero W contributes zero to that tube;
the displayed measure is defined by this weighted formula there.

After extraction, retain a limit lambda with the same bounded base
density. The estimate implies no diagonal pair mass and pays
small-gap removal for unweighted endpoint currents. For example
integral_(|W|<epsilon) |W|^(-1) dlambda_e<=C epsilon^a.
Velocity tails are paid by the spare H^6 moment and TSL3 with a
slightly larger negative exponent still below a_0/2. Thus the tagged
secants below converge in distributions, not merely along tests
separated from W=0.

The measure agrees with the actual crossing law retaining both tags.
At a crossing neither velocity jumps. A selected tag jump at the same
time is also excluded by its bounded predictable source intensity and
the nonatomic independent-partner spatial law. Tags with bounded time
drift are continuous there. WCP/PWM's transverse Gaussian limit thus
retains the two tag values, and TSL5 removes the inverse-gap cutoff.

## TSL4. Secants, the vanishing extra q factor, and Sobolev compactness

Write

    s_(T eta)=[T eta(v)-T' eta(v')]/(v-v'),
    L_(T eta)(.;0)=[v' T eta(v)-v T' eta(v')]/(v'-v),
    ell_(T eta)=integral s_(T eta) dlambda_y,
    I_(T eta)=integral L_(T eta)(.;0) dlambda_y.

The observed covariance formulas in PPA hold verbatim with
b_e=E[T eta(V)|R_e] and j_e=rho_e Cov(T eta(V),V|R_e).
Both secant and interpolant are controlled by the integrand in TSL5.
Jensen with lambda_e's base at most one gives uniform L^p chart
bounds for ell_e and I_e.

The extra factor in the a derivative is

    q_e ell_e=Cov(T eta(V),V|R_e)/D_e.

Its chart L1 norm is at most the ordinary rank integral of that
covariance. Since T eta is bounded, Cauchy--Schwarz bounds it by
C(integral Var(V|R_e))^(1/2), which tends to zero by CPP and the graph.
It is uniformly L^p: after chart change the pth power is bounded by
the ordinary rank integral of the covariance's pth power, because
D_e>=1. Conditional moments and p<2 pay this integral.

The remaining derivative terms are exactly

    (c_e)_a=G_e alpha_e-b_e beta_e-ell_e-q_e ell_e,
    (c_e)_b=G_e beta_e+b_e J_e+I_e.                  (TSL6)

Bounded b_e and bounded source G_e, together with the inverse matrix
bound, pay all of them. Thus the lifted observed primitives have a
uniform local W1,p norm. Their values converge locally uniformly:
the proof of PPA6 applies because T_t eta(V_t) is bounded and
deterministic-time L2 continuous, and rank indicators have the same
uniform convergence. This identifies the weak Sobolev limit with
C_(T eta) circ z and proves TSL2.

## TSL5. Exact identities and the tagged regular-pressure anchor

Let a_T(t,m)=E[T_t|R_t=m]. Under the ordinary graph,

    E[T_t eta(V_t)|R_t=m]=a_T(t,m) eta(u(t,m)).

Conditional-observation contractions converge strongly for this
bounded function and for the actual bounded source. PPA's cofactor
source argument and weak Jacobian passage are valid with p>1.
Therefore

    Jac(t,c_(T eta))=a_T(z) eta(u(z))J,
    Jac(m,c_(T eta))=ell_(T eta)-G_(T eta)(z)J,

    (c_(T eta))_b=G_(T eta)(z)beta
                     +a_T(z)eta(u(z))J+I_(T eta).   (TSL7)

The identical two-by-two algebra on J>0 gives

    I_(T eta)+u ell_(T eta)
                  =sigma a_T(z) eta(u(z)).          (TSL8)

PPA says each regular-pressure pair has an endpoint v=u or v'=u;
TSL5 excludes diagonal pairs, so exactly one is that endpoint.
Call its tag T_*. The left side of TSL8 is
integral T_* eta(u) dlambda_y. In particular eta=1 gives

    integral T_* dlambda_y=sigma a_T(z).            (TSL9)

Thus, for every admitted bounded past/source tag, the anchored
endpoint has the ordinary conditional tag distribution. This
identifies more of the actual anchored path than its velocity alone.
It does not identify the other endpoint or give an ordinary trace on
the collapsed singular pressure. Those limitations are unchanged.

## TSL6. Why this is useful but not yet a normal-kernel argument

The exponent p>1 is enough to pair these tagged aggregate currents
with the untagged entropy potentials in W1,r for r>=p/(p-1), provided
the additional PWM velocity moments for that r are explicitly paid.
Ordinary Sobolev product rules then apply to the aggregate chart
densities; no a.e. gradient is multiplied into a singular BV measure.

For sigma<1 the actual bounded-jump velocity source can additionally
be represented by a finite signed velocity flux, since its first jump
moment is finite. Together with CIE's finite unweighted crossing count,
this permits a finite full phase current. It still does not make a
restriction to the off-graph set normal: its boundary may contain an
uncontrolled trace across that Borel set. Injectivity of the physical
Minty map annihilates a NORMAL current lying entirely in its derivative
kernel, but cannot be applied to an arbitrary restriction of a normal
current. TSL does not make that missing restriction step.

## Sources

- PPA, CPP, MEC, PWM and WCP in this window.
- `../2026-11-01-window/lower_activity_conditional_inverse_speed_exponential_count.md`,
  CIE1--10, blob `ebeca23f1453866481f99f0cceca154e5ea692bb`.
- `../2026-11-01-window/carrier_packing_positive_rank_collision_measure.md`,
  PRC7, blob `8b8ea6ec5a7cbdeab56b3f9c06f34dad8506afb2`.
