# Fixed-truncation realization and audit of the bounded-jump density countertest

Date: 2026-10-29. Author/reviewer: /root.
Status: the new fixed-truncation realization extension is written and
awaits independent review. The two source calculations audited below
have NO_GAP_FOUND in their stated scopes. No Holder counterexample.

## TNR1. The fixed-truncation extension of NSR3

Fix a symmetric translation-invariant velocity Levy measure

    nu_R(dw)=c_sigma |w|^(-d-sigma) 1_{|w|<=R}dw,
    0<sigma<2, R>0, c_sigma>0,

and write I_R for its centered generator. Suppose a is Borel,
lambda<=a<=Lambda, q is a probability density with a finite positive
subunit moment, and for some C>=0

    S=Cq+I_R(aq)-v.grad_x q

is a finite nonnegative measure of total mass C. Then there is an actual
conservative kinetic law on every finite horizon, initially q, with
predictable scalar multiplier a_t in [lambda,Lambda], zero symmetric
velocity drift, no Brownian velocity component and jumps bounded by R,
whose marginals satisfy

    P_t>=e^(-Ct)q dz.                                      (TNR1.1)

Its unchanged marginals also have a realization with one Borel
time-and-state scalar coefficient in the same bounds. Equality with
the original coefficient a is not claimed.

This is NSR3--5 with I_sigma replaced by I_R, except that the smooth
dynamics must be reconstructed rather than obtained by scaling a stable
amplitude. Scaling jump amplitudes would change the cutoff and would
not prove this statement.

## TNR2. Exact smooth dynamics by operational time

For the smooth coefficient a_epsilon(t,x,v) produced by the NSR
free-transport mollifier, use a Levy process L_u^R with measure nu_R,
zero symmetric drift and no Brownian part. Starting at physical time s
and phase (x0,v0), set

    W_u=v0+L_u^R,
    dT_u/du=1/a_epsilon(T_u,Y_u,W_u),  T_0=s,
    dY_u/du=W_u/a_epsilon(T_u,Y_u,W_u), Y_0=x0.

For each fixed cadlag path W, these are Caratheodory ODEs in (T,Y).
On compact ranges their right sides are locally Lipschitz in (T,Y),
uniformly for the bounded path W on each finite operational interval.
The measurable time dependence comes only from W. Picard/ODE
localization therefore gives a unique adapted solution. It is global:
T_u is between s+u/Lambda and s+u/lambda, and the change of Y over
a finite operational interval is bounded by lambda^-1 integral |W_u|du.

Let A_t be the inverse of T_u and put

    V_t=W_(A_t),       X_t=Y_(A_t),       t>=s.

Then dA_t/dt=a_epsilon(t,X_t,V_t) almost everywhere and X'=V.
The time-changed jump measure has compensator
a_epsilon(t,X_(t-),V_(t-)) nu_R(dw)dt. Every physical jump still
has size at most R. Symmetry pays every change of truncation convention,
so the symmetric velocity drift remains zero. Optional sampling of
the compensated small-jump martingales, first at bounded stops,
identifies the same generator directly. This gives the required
Borel transition family; no change of physical jump amplitudes occurs.

## TNR3. Remaining NSR steps and moments

The operator I_R commutes with phase convolution. Thus the exact
identity with g_(epsilon,t)(x,v)=g_epsilon(x-tv,v), the positive
immigration curve, and its unit mass remain unchanged. The Rockner--
Xie--Zhang Theorem 1.5 hypotheses remain satisfied: the small-jump
quadratic rate and large-jump logarithmic rate are bounded, with
linear kinetic drift. Superposition gives the smoothed actual laws.

Retain the compact scalar control interval and pass to a relaxed limit
exactly as in NSR5. The compact-test generators
v.grad_x phi+c I_R phi are bounded and jointly continuous in (z,c).
Uniform small-jump quadratic mass below r tends to zero with r.
The limiting jump compensator has support |w|<=R, a property also
identified by compact jump tests away from that closed ball.
No Brownian covariance or forbidden large jumps appear. The lower
marginals pass at every deterministic time, as in NSR5.

The usual finite beta moment gives tightness. If q has a specified
finite polynomial moment, the bounded-jump martingale inequalities
propagate it on finite horizons: quadratic variation rates and every
higher jump moment rate are bounded. Apply the stopped BDG
inequality for moment orders at least two, and then Holder/Jensen
for smaller orders. The transport integral transfers these bounds to X.
Consequently all initial polynomial moments are preserved if q has them.
A final conditional state average and ordinary superposition preserve
the one-time marginals and the same bounded-jump scalar class.

The exact inherited NSR source is
root_nonlocal_subsolution_realization.md,
e0d60aaaa37b3b0b3fa403748f12b392847bdce1, independently audited in
binary_nonlocal_subsolution_realization_audit.md,
bdb10d869d380c1dd01df7823a84e4e4bb6e6570. The present new obligation
for review is the fixed-truncation dynamics above and its application,
not a redefinition of that frozen source.

## TNR4. Independent audit of the compact-velocity subsolution BCV

CANDIDATE_VERSION: trace_bounded_jump_compact_velocity_subsolution.md,
158b90a4783de17b9d10f801ac1dba5c5b9060b7.
SCOPE: BCV1--4 analytic construction, assuming the precisely stated
NSA/NTP profile. NO_GAP_FOUND. The actual-law implication needs TNR1--3.

Write F=a mu, p=1+sigma, 2<gamma<p, and r=|x|^(1/p).
The compact velocity weight chi is even, decreasing in |v|, one on
[-1/2,1/2], positive inside (-1,1), and flat at the support boundary.
The spatial weight eta=exp(-sqrt(1+x^2)) has bounded logarithmic
derivative. For the mark cutoff four, the exact product identity is

    (L^j)*(eta chi mu)
        =eta [I^j,chi]F-eta chi I^far F-v eta' chi mu.

For |v|<=1 and |h|>4, the receiving velocity has absolute value
greater than three. Profile comparison bounds F(v+h)/F(v) uniformly.
The far rate is finite and symmetric compensation is zero; hence
the omitted channel costs at most C eta chi mu. The transport-weight
term has the same bound because |v|<=1 on the support.

The commutator's negative integrand requires |v+h|>|v|. Its F ratio
is therefore bounded. On |v|<=1/4 small marks see constant chi and
all negative remaining marks have a fixed finite rate. On a compact
velocity region away from zero and from the cutoff boundary, symmetric
Taylor estimation uses bounded F'/F and F''/F, and a positive lower
bound for chi converts the lower bound to -C chi F.

Near |v|=1 the missing boundary ratio is paid by a POSITIVE fixed
inward receiving interval |v+h|<=1/4. Its marks stay a fixed distance
from zero, below four, and give at least c F(v). For sufficiently
small fixed epsilon, the paired |h|<=epsilon integral is arbitrarily
small compared with F(v), since chi' and chi'' vanish at the boundary.
For |h|>epsilon all negative terms are bounded by
C_epsilon chi(v)F(v), also arbitrarily small after moving closer to
the boundary. The fixed inward source dominates both. This proves
a nonnegative commutator near the boundary and closes the global
-C chi F bound. It does not require evenness of F.

For absolute integrability use

    [I^j,chi]F=F I^j chi
       +integral delta_h chi delta_h F nu_j(dh).

Both eta F and eta |F_v| are integrable: their velocity integrals
scale respectively as r^(1-gamma) and r^-gamma, and gamma<p.
For small marks, integrate the fundamental-theorem representations of
both differences to obtain C h^2 integral eta |F_v|. Large bounded
marks have finite rate. This proves an L1 commutator and a valid
distributional product rule across the origin. The far and transport
terms are L1 as well. The adjoint source has support |v|<=5 and all
polynomial spatial moments because eta decays exponentially.
Testing by cutoffs gives zero total mass using the bounded-jump second
moment. Every premise of TNR1 is thus supplied.

## TNR5. Audit of the fast full-stable tempering FST

CANDIDATE_VERSION: trace_nonlocal_finite_source_tempering.md,
5467103a2bc346823b2f575a3c63c6cad3cccdfe.
SCOPE: FST1--4 under the same explicit profile hypotheses.
NO_GAP_FOUND. Its actual-law bridge is the independently audited NSR3.

For w=(1+x^2+|v|^(2p))^-m, small marks below
R0/4, R0=|x|^(1/p)+|v|, have paired commutator bound
C wF R0^(2p-2)h^2 when R0<=1 and C wF h^2/R0^2
when R0>=1. Stable integration is bounded relative to wF.
For the other marks, negative weight differences require outward
receivers, with F(v+h)<=CF(v). At R0<=1 the relative weight loss
is at most C min(|h|^(2p),1), integrable against the stable measure.
At R0>=1 the remaining rate is bounded. Thus the lower bound is valid.

The L1 proof correctly keeps positive imports. With
b=(1+x^2)^(1/(2p)) and W(u)=(1+|u|^(2p))^-m,
the stable bound |I_sigma^epsilon W(u)|<=C(1+|u|)^(-1-sigma)
is uniform for 0<epsilon<=1. This pays F I_sigma w after scaling.
For the small-mark cross term, sup |w_v|<=C b^(-2pm-1) and
integral |F_v|dv<=C r^-gamma; gamma<p makes the singular x integral
finite. Large cross terms reduce to F times the finite-rate convolution
of w, paid by the same scaled stable bound with cutoff 1/b.
Hence the full commutator is L1, not only bounded from below.
The polynomial moment condition and cutoff mass identity are correct.

## TNR6. Checked consequence after the new extension is reviewed

BCV and TNR give a bounded-jump actual law with compact initial velocity
support, every polynomial initial moment, and spatial density domination
by the singular q near x=0. To put singularities densely in (-1,1),
take bounded dense spatial shifts and positive weights. Average their
q and a q fluxes; their positive sources add, with the same mass C.
All moments and compact initial velocity support persist.
Apply TNR once to the resulting finite-source subsolution. The actual
law then has no L2 spatial occupation on any nonempty open rectangle
inside (0,T) times (-1,1).

This is a newly constructed truncated-operator law. It is not obtained
by conditioning away large jumps from a full-stable law. The resulting
coefficient need not equal the original autonomous one; time-and-state
scalar ellipticity is all that the compactness bridge asserts.

The initial spatial density is singular, and no two-anchor tagged
near-binary profile is supplied. These diagnostics therefore rule out
generic moment/ellipticity-only pressure arguments, while leaving the
special sharp-family pressure and signed-current obligations open.

