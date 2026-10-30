# Stationary one-dimensional kinetic OU laws have spatial densities at every order

Date: 2026-10-30. Author: `/root/scalar_defect`.
Status: complete auxiliary theorem; author reconstructed, independent audit
requested. The all-order local-flux and low-order BV extension was proposed
by `/root/fixed_cutoff` and independently reconstructed here. This uses
genuine stationarity. No stationarization of the ancient sharp tagged family
is asserted.

The new point is that the one-dimensional stationary spatial flux vanishes
as a measure. Combined with PSH, this puts every proposed spatial singular
component on a single zero set of a nondegenerate velocity semimartingale.
A direct shrinking-bump argument excludes that zero occupation for jump
orders at least one. Below order one a BV level-set argument reduces it
to the zero set of the velocity itself, which the same bump method excludes.
A bounded phase test supplies local velocity flux at every order, and
bounded spatial antiderivatives eliminate the need for global moments.

## SOA1. Actual-law theorem

Fix d=1, 0<sigma<2, beta>0, kappa>0 and 0<lambda<=Lambda. Let an existing
conservative cadlag kinetic semimartingale satisfy

    dX_t=(V_t-kappa X_t)dt,
    dV_t=-beta V_t dt+dM_t,                              (SOA1.1)

where M has no continuous martingale part and zero drift under symmetric
truncation. Its predictable jump compensator is

    k_t(w)|w|^(-1-sigma)dw dt,
    k_t(w)=k_t(-w),       lambda<=k_t(w)<=Lambda.        (SOA1.2)

The coefficient may depend on the entire retained past. Assume only that
the one-time law of (X_t,V_t) is the same probability pi for every t>=0.
No Markov property, coefficient uniqueness, phase density or smoothness
is required.

Then the spatial marginal mu=pi_X is absolutely continuous with respect
to one-dimensional Lebesgue measure.

There is no initial or stationary moment premise. The automatic global
moment argument in SOA3 is retained as an additional fact only when
sigma>1; the all-order proof uses SOA3a instead. The result is qualitative: no density
norm, uniform integrability modulus, positivity of the density, or overlap
between two different stationary laws is asserted.

## SOA2. A direct zero-occupation lemma for sigma>=1

Let Y be a real cadlag semimartingale with no continuous martingale part,
locally integrable drift b_t dt, and a predictable increment-even jump
density between the two bounds in SOA1.2. Localize so that

    E integral_0^tau |b_t|dt < infinity,
    tau<=T<infinity.

For any fixed y0,

    E integral_0^tau 1_(Y_(t-)=y0)dt=0,       1<=sigma<2. (SOA2.1)

### Proof

Translate y0 to zero. Choose a smooth function g with 0<=g<=1,
g(0)=1, g'(0)=0, and support in [-1,1]. Choose it identically one
near zero. Put f_delta(y)=g(y/delta), 0<delta<1. The paired stable
bound and the centered second difference give, uniformly in y and
in the actual coefficient,

    |delta^sigma L_(k_t) f_delta(y)|<=C_g Lambda.      (SOA2.2)

This follows by splitting marks at delta: use the Hessian bound
delta^(-2)||g''|| on the inner marks and the bounded function on
the outer marks.

At y=0 all increments are nonpositive, and those with |w|>delta
equal minus one in the unpaired receiving formula. Hence

    delta^sigma L_(k_t) f_delta(0)<=-2lambda/sigma.    (SOA2.3)

For each fixed y!=0, once delta<|y|/2 the departure value and its
derivatives vanish. Only receiving marks in the interval around -y
of length 2delta contribute. Consequently

    |delta^sigma L_(k_t) f_delta(y)|
                   <=C Lambda delta^(sigma+1)|y|^(-1-sigma) ->0. (SOA2.4)

The convergence is uniform over all rows with the stated upper bound.
The drift payment after multiplication by delta^sigma is

    delta^(sigma-1) b_t g'(Y_(t-)/delta).

For sigma>=1 it is bounded in absolute value by `||g'|| |b_t|`.
It tends to zero pointwise: away from zero the derivative eventually
vanishes, and at zero it vanishes for every delta. Dominated convergence
therefore removes the entire drift term, including at sigma=1.

Apply stopped Ito to f_delta and multiply its expectation identity by
delta^sigma. The bounded endpoint difference tends to zero. The drift
term tends to zero, so the integrated scaled generator tends to zero.
On {Y!=0}, SOA2.2 and SOA2.4 show its integral tends to zero. On {Y=0},
SOA2.3 bounds it above by a fixed negative constant times that set's
occupation mass. That mass must therefore vanish. A localization
sequence removes the finite expected drift assumption when the drift
is merely locally integrable. Values at Y_t and Y_(t-) have the same
dt occupation. QED.

The restriction sigma>=1 in this proof is real: the scaled drift bound
would be delta^(sigma-1) below order one. No claim for arbitrary drifts
at sigma<1 follows from this argument.

## SOA3. Stationarity automatically supplies first moments when sigma>1

The mild velocity formula is

    V_t=e^(-beta t)V_0+Z_t,
    Z_t=integral_0^t e^(-beta(t-s))dM_s.               (SOA3.1)

At each deterministic t the transformed jump compensator of Z has
upper density

    Lambda e^(-sigma beta(t-s))|w|^(-1-sigma)dw ds.

Its effective stable time is at most `1/(sigma beta)`. The usual
large-jump/small-martingale split, reconstructed in AHB, therefore
gives for every 0<p<sigma

    sup_t E|Z_t|^p <= C_(p,sigma,Lambda,beta).          (SOA3.2)

For clarity, split transformed marks at r. The chance of a mark larger
than r is at most C r^(-sigma), and the compensated smaller marks have
variance at most C r^(2-sigma). Symmetry gives zero compensating drift.
Chebyshev and then integration of `min(1,C r^(-sigma))` give SOA3.2.
This argument does not require independence of the row from the past.

Since V_t has the fixed law pi_V and e^(-beta t)V_0 tends to zero
in probability, Z_t converges in distribution to pi_V as t tends to
infinity. The lower semicontinuity of the nonnegative moment under
weak convergence yields

    integral |v|^p pi(dxdv)<=sup_t E|Z_t|^p<infinity.  (SOA3.3)

Choose 1<p<sigma. The analogous spatial formula is

    X_t=e^(-kappa t)X_0+W_t,
    W_t=integral_0^t e^(-kappa(t-s))V_s ds.

Minkowski and stationarity give

    sup_t ||W_t||_(L^p)<=kappa^(-1)||V_0||_(L^p).

Again the decaying initial term tends to zero in probability, and W_t
converges in law to pi_X. Thus pi_X has a finite p-moment too. In
particular both first moments needed below are finite. No initial
moment hypothesis was imposed.

Dependency for the stable split only: `current_ancient_horizon_curvature_budget.md`
(AHB), blob `1f03dfed40ed048469ae409ca9921d6bc36be82c`; the split is
also given above to expose exactly what is used.

## SOA3a. Bounded tests pay local spatial velocity flux at every order

This section supplies the replacement for global first moments. Fix R>0.
Choose a bounded smooth monotone function Phi_R whose derivative is
nonnegative, compactly supported, and equal to one on [-R,R]. Choose a
bounded smooth function psi, equal to sign(v) outside [-2,2], such that

    v psi(v)>=|v|-C.

All its first two derivatives are bounded, and its first derivative
vanishes outside a compact interval. For the bounded phase test

    f_R(x,v)=Phi_R(x)psi(v),

the full actual generator is

    A_t f_R=(v-kappa x)Phi_R'(x)psi(v)
          -beta v Phi_R(x)psi'(v)+Phi_R(x)L_(k_t)psi(v).

The first term is bounded below by
`|v|Phi_R'(x)-C_R`; compact support of Phi_R' pays its x factor.
The second term is bounded because v psi'(v) is bounded. The last
term is bounded by the stable upper bound and the bounded smooth-test
estimate. Hence, uniformly over actual predictable rows,

    A_t f_R >= |v|1_(|x|<=R)-C_R.                    (SOA3a.1)

Apply Ito after stopping on increasing compact phase sets. Boundedness
of f_R gives

    E integral_0^(T wedge tau_n) |V_t|1_(|X_t|<=R)dt
                                      <=2||f_R||_infinity+C_R T.

Conservativeness and Fatou remove the stopping. Under stationarity,

    integral_(|x|<=R) |v| pi(dx,dv)<infinity.          (SOA3a.2)

The constants are structural and depend on R, beta and kappa, but not
on initial moments or coefficient regularity. This proof uses bounded
tests only; large velocity jumps are paid by their finite stable rate.

## SOA4. PSH remains valid with the two linear drifts

The geometric input is `projected_singular_velocity_hyperplane_20261027a.md`
(PSH), blob `cbaf64d3d6e6802eb2ecc393ba7c44533eaeee07`, using the
De Philippis--Rindler matrix-measure rank theorem cited precisely there.
Here is the required adaptation, rather than a silent use of its original
zero-drift convention.

Let a(x,v)=(1,v-kappa x) and w(v)=exp(-v^2). On any compact spatial
set, form the positive two-by-two spacetime matrix measure

    M(dt,dx)=integral w(v) a(x,v) tensor a(x,v) pi(dx,dv)dt. (SOA4.1)

Its rows are the currents of the bounded-on-that-spatial-set velocity
tests `f_j(x,v)=w(v)a_j(x,v)`. Multiplying by a smooth compact spatial
cutoff makes the currents globally finite. Ito's product formula shows
their divergences are finite measures on bounded time intervals.
Indeed all terms from `-beta v partial_v f_j`,
`(v-kappa x)partial_x f_j`, and derivatives of the spatial cutoff are
bounded in v on its compact spatial support. The stable generator is
bounded by its usual bounded-Hessian and bounded-value estimates.
Actual endpoints are retained and paid by bounded tests.

The positive weighted matrix has the same null sets as dt mu locally,
since its (0,0) density is strictly positive. Its singular polar has
rank at most one by the same matrix-measure theorem. Positive variance
then forces the conditional velocity law to be a single point on the
spatial singular part:

    pi(dv|x)=delta_(b(x))(dv),             mu_s-a.e. x. (SOA4.2)

The argument is local in x, so no second moment of X or V is needed.
The linear change from v to v-kappa x does not change whether a
conditional law is a point mass.

## SOA5. The stationary flux and exclusion of singular mass

Define the locally finite signed spatial measure

    j(dx)=integral (v-kappa x)pi(dx,dv).               (SOA5.1)

For any smooth compactly supported test phi, choose the bounded smooth
antiderivative Phi with Phi'=phi. The ordinary chain rule for X has
integrable right side by SOA3a. Stationarity of the bounded observable
Phi(X) gives directly

    integral phi(x)j(dx)=0.

Thus j is zero, not merely a constant flux. The bounded antiderivative
is essential: no global integrability of the velocity or spatial flux
has been inserted. Local disintegration therefore gives

    E_pi[V|X=x]=kappa x,                         mu-a.e. x. (SOA5.2)

Choose a Lebesgue-null Borel carrier S of mu_s. By SOA4.2 and SOA5.2,

    pi{X in S, V=kappa X}=mu_s(R).                  (SOA5.3)

But Y=V-kappa X has exactly the same velocity jumps and the drift

    b_t=-(beta+kappa)V_t+kappa^2 X_t.

For sigma>=1 this drift can be localized on compact phase sets. SOA2
then gives zero time occupation of {V=kappa X}.

For 0<sigma<1, the small jumps have summable absolute variation on
every bounded time interval. Evenness makes their absolutely convergent
compensating first moment zero. Large jumps are finite in number on
such an interval. Thus V is pathwise BV and its almost-everywhere
time derivative is exactly `-beta V`. X is absolutely continuous, so
Y is BV and

    Y'_t=-(beta+kappa)V_t+kappa^2 X_t       for a.e. t.

At almost every point of the level set {Y=0}, a BV function's ordinary
derivative is zero: use differentiability and Lebesgue density points
of that level set. Therefore, on {Y=0} up to a dt-null set,

    0=-beta kappa X_t,       V_t=kappa X_t.

Since beta,kappa>0, this puts X=V=0 there. Finally apply the shrinking
bump proof of SOA2 directly to V at zero. Its scaled drift is now

    -beta delta^sigma (V_t/delta)g'(V_t/delta),

which is uniformly O(delta^sigma) for EVERY sigma>0. All other
generator and endpoint bounds are unchanged. Thus V has zero time
occupation at zero at every order, and so does Y in the low-order case.

We have proved zero time occupation of {V=kappa X} for all 0<sigma<2.
Stationarity says `pi{V=kappa X}=0`. Equation SOA5.3 forces mu_s=0,
proving SOA1 at every order.

## SOA6. Relation to the live research bottleneck

This is a genuine stationary spatial-density theorem for arbitrary
predictable even rows, not a Fourier-factorized subclass. It supplies
one exact setting where lower jump activity rules out the singular
component permitted by PSH. It does not give a quantitative density
estimate, and two spatially absolutely continuous laws can still have
disjoint measurable supports.

The current ancient sharp construction provides an actual global law
with a spatial bit readable from (physical time, position). It is not
already a stationary kinetic OU law. A Lamperti time/space change adds
the two linear drifts, but log-time averaging can mix decoders from
different times or environments. Keeping the environment in the state
preserves the bit while introducing an environment transport term;
one cannot then apply the one-dimensional zero-flux calculation to
each environment fiber. Dropping the environment permits SOA1 but may
destroy spatial readability of the bit.

Thus the concrete new result is SOA1 and its nonstickiness input. An
application to the exact original target still requires a proved
stationary reduction that retains the necessary tagged information,
or a nonstationary replacement for the zero spatial flux identity.
