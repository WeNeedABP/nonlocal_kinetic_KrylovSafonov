# Buffered ballistic forecasts versus actual scalar crossings

Date: 3 November 2026. Author: `/root/alternative_mechanism`.
Status: complete auxiliary comparison; independent audit requested.
This supplies a finite-horizon, interior-forecast comparison. It does NOT
pay grazing/end-point forecasts, identify a receiving trace, or give a
favorable signed EWR current estimate.

The actual upper maximal estimate and positive-age PTC used below are
the inherited ones. The new point is their combination with a PAST-tagged
crossing average and the exact time-averaged cost of genuine deaths or
extra events. No future-conditioned compensator is used.

## FBC1. Actual law, forecast event, and counted crossings

Let `D_t=X_t-X'_t` and `W_t=V_t-V'_t` for two actual scalar kinetic paths,
so `D` is continuous, `D'=W`, and `W` is cadlag. Suppose the relative
velocity has no continuous martingale part, zero symmetric drift, and an
increment-even predictable row with the global upper bound

    K_t^rel(w)<=Lambda_rel |w|^(-1-sigma),  0<sigma<2.

Independent original paths have `Lambda_rel=2Lambda`; full history
dependence of the individual rows is permitted. The first assertion below
only uses this upper bound. The positive-age refinement also assumes

    sup_(t in [a,b]) P(|D_t-z|<=r)<=C_PTC r^beta,
    0<r<=1, z in R,                                (FBC1)

for some fixed `a>0`, `beta>0`. Original independent lower-active paths
have this by applying PTC to one member and conditioning on the other at
the deterministic observation time. The note does not infer FBC1 for
arbitrary coupled or future-selected laws without its own valid input.

Fix `0<theta_0<theta_1<1`, `0<c<=R<infinity`, and `0<h<b-a`. For
`a<=t<=b-h`, define the PRESENT-MEASURABLE forecast event

    E_h(t)={c<=|W_t|<=R,
                 theta_0 h<=-D_t/W_t<=theta_1 h}.    (FBC2)

The ratio is only evaluated when `|W_t|>=c`. Its sign says the pair is
inward. It predicts an actual free-flight zero strictly inside the next
interval, rather than merely near its terminal edge.

Let `N_c` count actual transverse zeros of D with speed at least `c/2`.
For this note a transverse zero tau has a neighborhood on both sides in
which W has one fixed sign and absolute value at least `c/2`; interval
endpoints can be handled by one-sided neighborhoods when needed. Counting
more actual visits, as in the inherited UCR convention, only enlarges the
right sides below. Such zeros are locally isolated. No crossing is
manufactured by replacing the real future by a free trajectory.

## FBC2. A present forecast has a high conditional chance of a real crossing

Choose

    delta=(1-theta_1)/2,  0<delta<1/2,
    G_h(t)={sup_(0<=u<=h)|W_(t+u)-W_t|<=delta |W_t|}.

The conditional upper maximal estimate gives on E_h(t)

    P(G_h(t)^c | F_t)<=C h |W_t|^(-sigma)
                                <=C h c^(-sigma).   (FBC3)

The estimate at a random threshold `delta|W_t|` follows by conditioning on
the present sigma field; delta is fixed and structural in this statement.
It is valid for the unchanged actual future with its possibly adaptive
row. No independence from E_h(t) is claimed or needed.

On `E_h(t) intersect G_h(t)`, W keeps the sign of W_t and has magnitude
at least `c/2`. At t, D has the opposite sign. At t+h,

    sign(W_t) D_(t+h)
       >=(1-theta_1-delta)h |W_t|>0.                (FBC4)

Thus continuity of D gives exactly one zero in `(t,t+h)`, and this is an
actual transverse crossing counted by N_c. In particular

    1_(E_h(t)) <= 1_(E_h(t)) N_c((t,t+h))
                         +1_(E_h(t))1_(G_h(t)^c).   (FBC5)

This pathwise inequality has neither a source law nor a receiver-law
substitution. The parameter theta_0 separates the zero from the left
endpoint; theta_1 pays the positive terminal margin in FBC4.

## FBC3. Time averaging retains the exact earlier history tag

Let `0<=Z_t<=1` be a jointly measurable adapted present-time tag. For each
actual crossing time tau define its preceding-window average

    Zbar_(h,tau)=(1/h) integral_(max(a,tau-h))^(min(b-h,tau)) Z_t dt,

with zero value if the lower limit exceeds the upper. This depends on the
actual history strictly before tau. It is not replaced by a Borel value
at the crossing, by a terminal posterior, or by the current-time tag Z_tau.

Multiply FBC5 by Z_t, take conditional expectation only for its last term,
and integrate deterministic t. Tonelli gives the exact multiplicity
identity for the first term after dropping its forecast indicator:

    E integral_a^(b-h) Z_t 1_(E_h(t)) dt/h
       <= E integral_(a,b) Zbar_(h,tau) N_c(d tau)
          +C c^(-sigma) integral_a^(b-h)
                              E[Z_t 1_(E_h(t))]dt. (FBC6)

Every crossing may contribute to multiple starting windows; the factor
`1/h` and the ACTUAL truncated interval in Zbar account for this exactly.
There is no selected single-crossing convention hidden in the formula.

With FBC1, the forecast inclusion `E_h(t) subset {|D_t|<=Rh}` gives,
whenever `Rh<=1`,

    last term in FBC6
       <=C (b-a)c^(-sigma) C_PTC (Rh)^beta.          (FBC7)

It therefore vanishes at fixed c,R as h tends to zero. The use of the
conditional failure probability BEFORE the time integral is important:
the failure probability is multiplied by the present forecast mass.
Subtracting an unconditional O(h) failure probability would lose this
positive-age improvement after division by h.

For Z=1, `0<=Zbar<=1`, so the principal term is bounded by
`E N_c((a,b))`. With only the upper row bound, this count has a finite
structural expectation, as reconstructed next.

## FBC4. A direct finite-speed crossing count bound

This paragraph records a self-contained upper-bound check; it is not a
replacement for UCR's stronger, separately scoped assertions. Let

    psi(w)=arctan(2w/c).

Its even-row generator is uniformly bounded by `C c^(-sigma)`, by scaling
the bounded C2 test and splitting small and large marks. Let phi_e be a
smooth nondecreasing approximation to the spatial Heaviside function,
with derivative nonnegative, supported in `[-e,e]`, and of total mass one.
The product formula for `phi_e(D_t)psi(W_t)` has no jump or quadratic
cross correction involving D, because D is continuous finite variation.
After expectation it gives

    E integral_a^b phi_e'(D_t) W_t psi(W_t)dt
                                  <=pi+C(b-a)c^(-sigma).       (FBC8)

The integrand is nonnegative. One may first stop at bounded velocity and
use bounded-test Ito, then remove that stop; the right side is uniform.
On a neighborhood of any transverse zero counted by N_c, change variables
from t to D_t. For all sufficiently small e that neighborhood traverses
the entire support of phi_e', while `|psi(W)|>=pi/4` throughout. Its
contribution is therefore at least pi/4, including when W has a jump at
the zero. Disjoint neighborhoods of any finite collection of such
crossings and Fatou therefore imply

    E N_c((a,b))<=4+C(b-a)c^(-sigma).                (FBC9)

The same argument applies when W has nonzero jumps at other times; no
continuity of velocity or finite first stable moment is required. The
counted zeros are transverse on BOTH sides, so no half-contribution from
an uncounted initial departure is used in FBC9.

## FBC5. Genuine deaths and finitely many extra events cost their total mass

Suppose the comparison uses an alive subpopulation, with actual killing
time zeta, and E_h(t), Z_t are restricted to `t<zeta`. On the event
`zeta>=t+h`, the preceding proof counts only crossings before death. If
death occurs during `(t,t+h]`, retain that event explicitly. FBC6 then has
the additional term

    E integral_a^(b-h) 1_(t<zeta<=t+h) dt/h
       <=P(zeta in (a,b]) .                          (FBC10)

For a pair killed at either coordinate's death, zeta is their first actual
death; a union bound may replace its probability by the two true death
masses. Crucially FBC10 has NO inverse-h loss: one death lies in starting
windows of total length at most h.

More generally, if W is the sum of a baseline process obeying the even
upper-row hypothesis and actual finite extra jumps, apply FBC2 only when
there is no extra event in `(t,t+h]`. The additional error after time
averaging is at most

    E number of actual extra events in (a,b].        (FBC11)

Indeed Tonelli gives at most one unit per event, irrespective of its
intensity near a block endpoint. This applies to an explicitly constructed
compensator splitting, such as NIB's extra first-event thinning, when the
baseline remains an actual even upper-bounded martingale component in the
enlarged filtration. It does not treat all designated source marks as
extra if they already belong to the original row.

The source and death errors in FBC10--11 preserve their genuine event
times and labels. They do not justify conditioning on their absence and
then using the old compensator. Under NIB, the total extra-event count is
the already computed `m_N=Nq exp(-q)/(1-exp(-q))`, not the N original first
marks or the Nq entire-channel count.

## FBC6. Relevance to the forecast information current and remaining debt

For a frozen actual prior `(X,V,I)` and independent scalar Gaussian G with
variance `2a h^3/3`, the forecast observation is `Y=X+hV+G`. At FIXED
Gaussian variance, differentiating its shear parameter gives exactly

    derivative_h integral q^2/p
          =2 integral p (partial_y b) Cov(I,V | Y=y)dy. (FBC12)

Changing the variance along `2a h^3/3` adds
`-2a h^2 integral p|partial_y b|^2`. Thus a spatial-only Gaussian version
of CGL retains a ballistic refitting current. Increasing h changes the
projection of the physical prior, not merely the amount of independent
noise on one fixed projected prior.

Posterior opposite-color pairs near an interior forecast crossing can
now be compared to an ACTUAL crossing measure by FBC6, once their weight
is represented as an allowed present tag and all normalizations are
retained. This is an inequality for nonnegative bounded tags; it is not
an equality for a signed Gaussian score, and unbounded score/derivative
constants have not been paid.

Even with Z=1, FBC6 provides an order-one crossing budget. A subsequent
integral against `dh/h` need not converge. Forecasts grazing the terminal
or initial edge, velocity gaps tending to zero, the signed score pairing,
and the source/ordinary trace interface remain separate obligations.
In particular this note supplies no vanishing macroscopic EWR current.

## Provenance

- Positive-age concentration: `../2026-10-28-continuation/source_power_terminal_projection_concentration.md`,
  blob `b2e48bd3e2adf15c23fc469d1f9b6860b004ccca`.
- Actual even-row upper maximal estimate and strict crossing conventions:
  `../2026-11-02-evening/root_uniform_crossing_restart_without_velocity_stop.md`,
  blob `ef151b6dc274e24aa4acc1c7bd1acc4ced13b291`.
- NIB's actual extra-event splitting:
  `alternative_near_identity_block_conditioning_and_current_transfer.md`,
  blob `04b48a7b0b0181166032b649127b8db50910bbad`.

FBC2--11 are derived above rather than imported from a frozen future or
a free-flight reference. The original target hypotheses are unchanged.
