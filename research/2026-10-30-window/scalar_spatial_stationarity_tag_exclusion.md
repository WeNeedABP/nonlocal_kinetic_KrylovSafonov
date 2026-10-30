# Spatial stationarity alone excludes an immutable spatial bit

Date: 2026-10-30. Author: `/root/scalar_defect`.
Status: complete auxiliary theorem; proposed by `/root` and independently
reconstructed here. Independent audit requested. No stationary reduction
of the original ancient sharp family is asserted.

This strengthens SAE5: neither the phase law nor the tagged phase law
needs to be stationary. A fixed UNTAGGED spatial marginal is enough.
The row may be time dependent and depend predictably on all retained past.

## SST1. Exact statement

Let an existing conservative one-dimensional actual kinetic law on a
nonempty open finite interval I satisfy

    dX=(V-kappa X)dt,         dV=-beta Vdt+dM,
    beta,kappa>=0,

with no continuous velocity martingale, zero symmetric-truncation drift
for M, and a predictable increment-even stable jump multiplier in
[lambda,Lambda], where 0<lambda<=Lambda and 0<sigma<2. Let a retained
initial bit J have 0<P(J=1)<1.

Assume only that the law of X_t is the same probability mu for every
deterministic t in I. Then no Borel function chi can satisfy

    J=chi(t,X_t)                for dt times P-a.e. (t,omega). (SST1.1)

The process need not be Markovian. No phase stationarity, moment, density,
or coefficient continuity premise is imposed. The same conclusion holds
if spatial stationarity is initially asserted only for almost every time,
because X has continuous paths.

## SST2. Local absolute flux is integrable without stationarity

Fix a compact spatial interval [-R,R] and a closed time interval inside I.
The bounded escape test of SOA3a is valid before any use of stationarity:
choose a bounded monotone smooth Phi_R with nonnegative compactly supported
derivative, equal to one on [-R,R], and a bounded smooth sign approximation
psi with `v psi(v)>=|v|-C` and compactly supported first derivative.
For `f=Phi_R(x)psi(v)`, its full actual generator obeys

    A_t f >= |v|1_(|x|<=R)-C_R.

Both deterministic OU correction terms and the stable bounded-test
generator are paid exactly as in SOA3a. Stopped Ito, bounded endpoints,
and Fatou give

    E integral_a^b |V_t|1_(|X_t|<=R)dt < infinity       (SST2.1)

for every compact [a,b] inside I. The initial phase may be unbounded;
the test is bounded, so no initial moment is used.

Consequently the spatial flux is a well-defined locally finite signed
spacetime measure

    j(dt,dx)=E[(V_t-kappa X_t)delta_(X_t)(dx)]dt.        (SST2.2)

Its total variation on compact sets is controlled by the absolute flux
in SST2.1 plus the bounded local x contribution. It disintegrates as
`dt j_t(dx)` for almost every t, with locally finite signed slices.
The same statements hold with the bounded initial factor 1_(J=i).

Dependency: `scalar_stationary_kinetic_ou_spatial_ac.md`, frozen
`d7392f7d01a3cdf5a0d9f9b6396c949cddb9a65f`, SOA3a only. This section
does not use its stationary conclusion or the PSH rank theorem.

## SST3. A fixed spatial marginal forces zero flux at almost every time

For any compact smooth spatial test phi, let Phi be a bounded smooth
antiderivative, so Phi'=phi. The pathwise chain rule and SST2.1 give

    E[Phi(X_b)-Phi(X_a)]
          =integral_a^b integral phi(x)j_t(dx)dt.       (SST3.1)

The left side is zero for every a,b inside I because law(X_t)=mu.
Thus the locally integrable function `t -> integral phi dj_t` vanishes
for almost every t. First use a countable determining family of compact
smooth tests on an exhaustion of the line, then local finiteness of the
slices, to obtain

    j_t=0 for a.e. t,        equivalently j=0.          (SST3.2)

The bounded antiderivative is material. Testing only with compact Phi
would initially show that j_t is a constant spatial flux, and without
global first moments one could not simply discard that constant. The
bounded noncompact antiderivative is legitimate because its derivative
has compact support and SST2.1 pays the chain-rule integral.

## SST4. Readability makes both tagged spatial marginals stationary

Suppose SST1.1 held, and put chi_1=chi, chi_0=1-chi on its full-measure
binary domain. Define tagged masses and fluxes by

    mu_i(t,dx)=P(J=i, X_t in dx),
    j_i(dt,dx)=E[1_(J=i)(V_t-kappa X_t)delta_(X_t)(dx)]dt.

Because J is determined by (t,X_t) at occupation-almost every point,
and local absolute flux is integrable,

    j_i=chi_i j=0.                                    (SST4.1)

This multiplication is an equality of locally finite measures. It is
not multiplication of an undefined distributional derivative.

The immutable initial tag and the continuous X path give the usual
tagged continuity identity

    partial_t mu_i + partial_x j_i=0

in spacetime distributions. Therefore each mu_i(t) is independent of
t for almost every time. More explicitly, for every compact smooth
test phi the function `t -> E[1_(J=i)phi(X_t)]` has distributional
derivative zero. It is also continuous by bounded convergence along
the continuous paths X. Hence it is constant at EVERY time in I.
A countable determining family identifies fixed finite measures mu_i
with total masses P(J=i)>0.

No conclusion about the conditional velocity laws is needed. In
particular this step does not infer phase stationarity from spatial
stationarity.

## SST5. Conditional time-erased minorization supplies the contradiction

Condition the entire actual law on J=i. Since J was initially known,
the same predictable characteristics and stable bounds remain valid
under this conditioning, on their corresponding retained paths. The
conditional spatial marginal is the fixed probability

    bar mu_i=mu_i/P(J=i).

Apply the time-erased lower bound UTM1 on any positive compact interval
[a,b] inside I. Under the conditional law choose a compact phase box
with positive probability at time a; such a box exists because both
coordinates are finite. Its time-erased spatial occupation is exactly
`(b-a) bar mu_i`, since the spatial marginal is fixed. Integrating UTM1
over that initial compact event gives, for every R<infinity, a constant
c_(i,R)>0 such that

    bar mu_i(E)>=c_(i,R)|E|,        E subset [-R,R].    (SST5.1)

The required source is `scalar_uniform_time_erased_minorization.md`,
frozen `0e5f43bceb9c9a246216dde257a026596339b993`, independently audited
in `current_audit_time_erased_minorization.md`, blob
`ca1130167835e93caaa84567630c2e0ed3446d21`. Only its NONSTATIONARY
time-erased lower bound is used; its phase-stationarity conclusions
are not being applied. Alternatively SAE6's reverse absolute continuity
would suffice. In particular this contradiction does not need PTC,
PSH, or an upper density estimate.

By Fubini, almost every deterministic t is a good decoder time under
both conditional laws. At such a t, chi(t,x) must be one on a full
bar mu_1 set and zero on a full bar mu_0 set. The reverse absolute
continuity in SST5.1 makes both sets full Lebesgue sets, a contradiction.
This proves SST1. No assertion of tagged phase stationarity was used.

## SST6. Scope and the remaining stationarity issue

The result excludes the exact time-dependent Borel spatial label under
the single extra hypothesis that the untagged spatial marginal is fixed.
It needs no joint (tag,phase) stationarity and no density integrability
threshold such as L2. Its proof uses the full actual jump activity through
the conservative time-erased equivalence theorem.

The original sharp failure family is not known to have a spatially
stationary law. Averaging its time translates can make the spatial law
stationary while mixing its different decoders. Keeping the discarded
absolute-time or coefficient environment in the observation changes the
conditional stationarity question. Neither this theorem nor its
dependencies prove that such an averaging retains SST1.1.

A nonlinear spatial quantile change would formally freeze the spatial
marginal, but its path chain rule and transformed characteristics are
additional obligations at the present regularity. SST does not perform
that change implicitly. A justified stationary spatial reduction, or a
direct replacement for zero flux in the nonstationary case, remains the
concrete original-family gate.
