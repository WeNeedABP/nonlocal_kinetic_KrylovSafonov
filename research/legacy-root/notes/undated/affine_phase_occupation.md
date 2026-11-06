# Occupation for one affine spacetime phase in spatial dimension one

Version APO1, 2026-10-24. **Complete auxiliary candidate; author
reconstructed, whole independent review requested.** Root proposed the
autonomous x-clock route and then the necessary Galilean-closed extension
to one affine spacetime phase. The author and root jointly developed
the band, small-jump and absolute-continuity interfaces. Theorem-interface
and a child reviewer have separately reconstructed the nonlinear Fourier
lemma before this complete source was frozen. Those discussions are not
a substitute for a whole-candidate audit.

This note proves uniform projected occupation and qualitative joint
occupation absolute continuity for a specifically constructed cutoff
family. The additional one-phase hypothesis is essential to this proof.
The root worker owns the separate PDE Holder consequence.

The audited dependencies are SHF1–SHF6 in
`spatially_homogeneous_fourier.md`, frozen
`e9de79a9fab9997e16dfa03e76c0e0ac93eed51e`, and SCP1–SCP6 in
`scalar_coupling_probe.md`, frozen
`45292c4a2feb92d0188446803beb88193493c48b`. SCP1 explicitly allows a
common deterministic additive excess over its stable baseline. The
velocity-slab input is TVB1–TVB2 in
`terminal_velocity_barrier.md`, frozen
`46ebd30b42b974c06cb65a1b933ec09c62d2e3bf`, reconstructed completely
in `terminal_affine_barrier_audit.md`, frozen
`529d2f51b0a15b689ec3491a262a765b19c80666`. Qualitative last-proposal
absolute continuity is the elementary argument of TR3, reproduced in
the relevant forms below.

## APO1 — A monotone bi-Lipschitz transport coordinate

Let V be the explicit scalar velocity process with Borel coefficient

\[
 k(q,v,w)=k(q,v,-w),\qquad \ell\le k\le L,
 \qquad k(q,v,w)=c\quad(|w|<\delta),
 \quad \ell\le c\le L.
 \tag{APO1.1}
\]

Its reference measure is `nu(dw)=|w|^(-1-sigma)dw`, 0<sigma<2. There
is no dependence on the accumulated transport coordinate. Let b:R->R
be globally monotone and bi-Lipschitz:

\[
 m|u-v|\le |b(u)-b(v)|\le M|u-v|,
 \qquad 0<m\le M<\infty.
 \tag{APO1.2}
\]

For arbitrary bounded Borel complex f,

\[
 P_{s,t}^{\xi}f(v)=\mathbb E_{s,v}
       [e^{i\xi\int_s^t b(V_q)dq}f(V_t)]
\]

satisfies

\[
 \|P_{s,t}^{\xi}\|_{\infty\to\infty}
 \le C\exp[-c_1(t-s)|\xi|^{\sigma/(1+\sigma)}],
 \tag{APO1.3}
\]

uniformly in delta, the coefficient, s and v. Constants depend only
on sigma,ell,L,m,M. No derivative of b is assumed.

**Construction and coupling.** Decompose the additive part as the full
ell-stable density plus the common density
`(c-ell)1_(|w|<delta)nu`. The remaining density
`(k-ell)1_(|w|>=delta)nu` is nonnegative and has finite proposal rate.
SCP1 couples the additive excess synchronously. Its meeting and maximum
estimates therefore give, for suitable structural gamma and
beta=gamma/2,

\[
 \mathbb P(\tau>H)\le C|u-u'|^\gamma H^{-\gamma/\sigma},
 \quad
 \mathbb E\sup_{q\le\tau}|V_q-V'_q|^\beta
       \le C|u-u'|^\beta.
 \tag{APO1.4}
\]

The coupling is measurable in the initial pair and starting time and
uses synchronous paths after meeting.

**Exact nonlinear steering.** From v0 choose the unique amplitudes
A_+,A_- satisfying

\[
 b(v_0+A_\pm)-b(v_0)=\pm\pi.
\]

They exist because a global monotone bi-Lipschitz function maps onto R,
and `pi/M<=|A_pm|<=pi/m`. The skeleton jumping by A_pm at time 1/4 and
by -A_pm at 3/4 returns to v0 and has

\[
 \int_0^1[b(V_q)-b(v_0)]dq=\pm\pi/2.
\]

Choose sufficiently small time and mark neighborhoods of these two
jumps. Their sizes can be chosen uniformly using m,M and a desired
error eta. Prescribe exactly these two large proposals, with acceptance
marks below ell/2, and no other large proposal. All large marks lie in
one structural annulus. Condition on the whole large-proposal
configuration. The remaining accepted small-jump sum is still a
martingale, and its conditional expected squared maximum is at most
`C L r0^(2-sigma)` when the split radius is r0. Choose r0 small enough
that this maximum is below eta/(a fixed multiple of M) with conditional
probability at least one half. This is exactly SHF3's conditional
argument; the phase error is bounded by M times the velocity error.
Consequently each of the disjoint Borel events

\[
 |V_1-v_0|<\eta,
 \qquad \left|\int_0^1[b(V_q)-b(v_0)]dq\mp\pi/2\right|<\eta
 \tag{APO1.5}
\]

has probability at least p_eta>0 uniformly in all initial parameters.

Restrict the two events to sublaws of the same structural mass p and
extend each with its original future law. Couple their future velocities
by APO1.4 over `H=A eta^sigma`, first choosing A large and then eta
small. Meeting fails with probability at most 1/16. The probability that
the future phase difference exceeds 1/8 is at most

\[
 8^\beta M^\beta H^\beta C(2\eta)^\beta,
\]

also at most 1/16 for sufficiently small eta. On the complementary
event the terminal velocities are equal and the total phase difference
is within 1/4 of pi. For any complex terminal f of norm at most one,
the paired sum then has magnitude at most 1/4; on failure it is at most
two. The remaining sublaw has mass 1-2p. Thus one block of length
`L0=1+H` contracts the operator norm by a structural factor 1-p.
All restrictions and conditional couplings are the explicit Borel
kernels of SHF4; no choice of an optimal coupling is involved.

For general xi put `r=|xi|^(-1/(1+sigma))`. Under the velocity/time
scaling by r,r^sigma, the transport function becomes

\[
 b_r(z)=\frac{b(v_0+rz)-b(v_0)}r.
\]

It has exactly the same two bi-Lipschitz constants. The rescaled
coefficient has the same ellipticity bounds and cutoff delta/r.
The removed term involving b(v0) contributes only a constant phase.
The one-block argument therefore applies at every scale without a
Taylor error. The additive-functional semigroup identity and iteration
give APO1.3, precisely as in SHF5.

**Density and joint absolute continuity.** The accumulated coordinate
`Z_t=z+integral_s^t b(V_q)dq` has a bounded continuous density, with

\[
 \|\rho_{Z_t}\|_\infty\le C(t-s)^{-Q},
 \qquad Q=(1+\sigma)/\sigma.
 \tag{APO1.6}
\]

Moreover the entire pair (Z_t,V_t) has a joint density for each fixed
delta and t>s; no uniform joint-density bound is asserted. To see this,
condition on the complete finite residual proposal configuration. After
its last proposed time (set equal to s if there are no proposals),
strictly before t almost surely, the final
velocity contains an independent increment of the additive reference
process. That process contains a full ell-stable summand, so its
positive-time increment has a density. Acceptance before the last
proposal uses only past additive increments. Integrating the
conditional laws proves `Law(V_t)<<dv`.

Disintegrate the pair law as `pi_v(dz) f_V(v)dv` and set
`q(xi,v)=f_V(v) integral exp(i xi z)pi_v(dz)`. This is jointly measurable,
and continuous in xi for almost every v. Its L1(v) norm is the total
variation of the velocity-valued Fourier measure, so APO1.3 makes q
integrable in (xi,v). Fourier inversion in z and Fubini yield a joint
measurable density; testing rectangles and scalar Fourier uniqueness
identify it with the original positive law. These arguments need no
first velocity moment, because the integrated path is finite on each
compact sample interval and all characteristic functions are bounded.

The law killed on leaving any velocity interval J is a submeasure of
the full endpoint law. Both APO1.6 and joint absolute continuity
therefore remain true for this killed endpoint, with the same bounds.

## APO2 — One fixed admissible small-jump modification

Work in d=1 and fix a unit vector theta=(a,b) in R2. The original
increment coefficient has the form

\[
 k(t,x,v,w)=A(a t+b x,v,w),
 \qquad \lambda\le A\le\Lambda,
 \qquad A(y,v,w)=A(y,v,-w),
 \tag{APO2.1}
\]

with A globally Borel. The comparison region is a fixed bounded
time-position-velocity rectangle, the elapsed horizon is at most one,
and its stopped velocities satisfy |v|<=R. Constants will be uniform
in theta. A Borel extension outside the comparison range may be made
with coefficient lambda.

Put `ell_theta(v)=a+bv` and fix any logarithmic offset u in [0,1).
Use dyadic bands, so rho=2 throughout the formulas below. For ell_theta(v)!=0 set

\[
 n(v)=\lfloor\log_\rho|\ell_\theta(v)|-u\rfloor,
 \qquad
 a_0(v)=\lambda\,|\ell_\theta(v)|/\rho^{n(v)+u+1},
 \tag{APO2.2}
\]

and set a0=lambda/2 at ell_theta(v)=0. At geometric endpoints either
adjacent admissible value may be used; fix the displayed convention.
The function is Borel and

\[
 \lambda/2\le a_0(v)\le\lambda.
 \tag{APO2.3}
\]

This definition also covers b=0: then |a|=1 and a0 is one constant
in [lambda/2,lambda]. The proof will be uniform over the offset u.
Including this parameter records the effect of multiplying the
transport covector by a positive factor under a coordinate scaling.

Most importantly, this function is chosen ONCE from theta and the
comparison geometry. Once the offset u is fixed, it does not depend on a receiving set,
an error tolerance or the physical cutoff delta. Define

\[
 k_\delta(t,x,v,w)=
 \begin{cases}
 a_0(v),&|w|<\delta,\\
 A(at+bx,v,w),&|w|\ge\delta.
 \end{cases}
 \tag{APO2.4}
\]

This has ellipticity bounds lambda/2,Lambda and preserves the
one-phase structure and increment evenness. The factor-two enlargement
is fixed and structural, including when lambda=Lambda. The original
operator is recovered on classical tests as delta tends to zero; no
lower bound depending on a discarded band width is introduced.

**Explicit actual law.** In an auxiliary operational time q, take a
full additive symmetric stable velocity process with density nu. Between
the additional large proposals set

\[
 \frac{dt}{dq}=1/a_0(V_q),\qquad
 \frac{dX}{dq}=V_q/a_0(V_q).
 \tag{APO2.5}
\]

Use an independent marked Poisson measure on |w|>=delta with uniform
mark range [0,2Lambda/lambda], accepting a proposal when its mark is at
most `[A(a t+b X,V_-,w)-a0(V_-)]/a0(V_-)`. This is nonnegative since
a0<=lambda<=A. Its rate is finite. This is a direct measurable recursion
even when a0 has countably many discontinuities: the integrands are
Borel, sample velocities are bounded on each compact operational
interval, and the physical clock is continuous strictly increasing,
with derivative between 1/lambda and 2/lambda. Inverting it gives an
actual nonexplosive strong Markov physical-time law with `dX=V dt`
and jump density k_delta nu. On any bounded physical horizon the
operational horizon is at most lambda times that horizon, so only
finitely many additional proposals occur. The strong Markov and Borel
starting-kernel properties follow directly from independent noise
increments and this positive additive clock. The bounded-test Dynkin
formula follows first in operational time and then by substitution.
The full a0-stable baseline plus the finite nonnegative remainder is
exactly k_delta: below delta only a0 remains, and above it the two
coefficients sum to A.

## APO3 — Rotation and a velocity-band clock

Rotate the time-position plane orthogonally:

\[
 y=at+bx,\qquad z=-bt+ax.
 \tag{APO3.1}
\]

Along the actual path, `dy/dt=ell_theta(V)` and `dz/dt=-b+aV`.
Let J be any open velocity interval on which
`a0(v)=c_J|ell_theta(v)|` and

\[
 0<d_J\le|\ell_\theta(v)|\le D_J<\infty.
 \tag{APO3.2}
\]

Its sign epsilon is fixed. Until exit from J, use the increasing clock
`q=epsilon(y-y_start)`. The new transport and velocity jump coefficient
are

\[
 \frac{dz}{dq}=B_J(v)=\frac{-b+av}{|a+bv|},
 \qquad
 \widetilde k(q,v,w)
   =\frac{k_\delta(t,x,v,w)}{|a+bv|}.
 \tag{APO3.3}
\]

The right coefficient depends on q and v,w alone, since
`y=y_start+epsilon q`; it is independent of z. Below delta it is the
constant c_J. On J its stable bounds are
`lambda/(2D_J)` and `Lambda/d_J`. In fact the full
additive baseline in this clock is c_J, and its remainder above delta
is nonnegative. Also

\[
 B_J'(v)=\frac{\epsilon}{(a+bv)^2},
 \quad
 D_J^{-2}\le|B_J'(v)|\le d_J^{-2}.
 \tag{APO3.4}
\]

Extend B_J to all velocities by the affine tangent continuation at
each finite endpoint of J. In the applications J is a bounded interval;
the extension is globally monotone bi-Lipschitz with the same derivative
bounds. Extend the jump coefficient outside J by c_J at all increments,
while retaining c_J below delta everywhere. APO1 applies to this full
extended evolution. The original time-changed law, killed on leaving
J, agrees with its killed law: the operational clock in APO2.5 satisfies
`dq_band/dq_oper=|ell_theta(V)|/a0(V)=1/c_J` there. Thus the band clock
is a deterministic linear rescaling of that same additive stable noise
and finite-proposal recursion until exit; no rough martingale-problem
uniqueness assertion is needed. There is no
uniqueness assumption for an unconstructed limiting rough process.

Consequently, from every band entrance state, for q>0 the killed
endpoint z has density at most `C_J q^(-Q)`, uniformly in delta, and
the pair (z,V) has a joint density for each fixed delta. Physical
occupation along this band is

\[
 dt=\frac{dq}{|a+bV_q|}\le d_J^{-1}dq.
 \tag{APO3.5}
\]

The rotation has Jacobian one, also after reversing y when epsilon=-1.
Thus the Lebesgue measure of any receiving set in (t,x) is unchanged.
Although the full extension need not have a positive physical clock
outside J, only its law killed inside J is used. On J the inverse
rotation gives `dt/dq=1/|a+bV|>0` exactly.

## APO4 — A quantitative bound on separated excursions

Let I be a closed subinterval of J at distance at least eta>0 from
its complement. Count successive visits to I, each followed by the
first exit from J, until the physical comparison stop (exit from D
or horizon T<=1). Let N denote the number of these entrance intervals,
including a possibly unfinished final interval. Uniformly in the
starting state, delta and the original coefficient,

\[
 \mathbb E N\le C(1+T\eta^{-\sigma}).
 \tag{APO4.1}
\]

Here and below replacing eta by min(eta,1) only changes constants.
To prove this, split actual jumps at eta/4. The expected number of
larger accepted jumps is at most `C Lambda T eta^(-sigma)`. The
remaining compensated velocity M is a square-integrable martingale
with expected bracket at most `C Lambda T eta^(2-sigma)`.
Each completed entrance-to-exit interval either contains a larger
jump or has velocity displacement at least eta entirely supplied by
M. The intervals are disjoint. The sum of their squared martingale
increments has expectation at most the total expected bracket, by
the stopped martingale isometry; restricting this nonnegative sum to
the intervals without a larger jump only decreases it. Each larger
jump belongs to at most one interval. Add one for a final incomplete
interval. This proves APO4.1 first for finitely many intervals and
then by monotone convergence, and also rules out infinitely many
counted intervals with positive probability. Symmetry removes every
finite-annulus drift; no first moment of the full large jumps is used.

For a band with d_J>=d>0 and density constant C_J, discard the first
h>0 units of q-clock on each entrance interval. Their physical time
is at most h/d per interval. On the rest, condition at that entrance
and use APO3's density, `q>=h`, and rotation invariance of area. For
any deterministic Borel receiving set E in the comparison time-position
rectangle,

\[
 \mathbb E\int_{\text{these excursions}}1_E(t,X_t)dt
 \le C(1+\eta^{-\sigma})d^{-1}
                     [h+C_J h^{-Q}|E|],\qquad 0<h\le1.
 \tag{APO4.2}
\]

For the density term, the conditional q-integral over the entire
available spatial-clock range is at most
`C_J h^(-Q) integral 1_E(t,x)dt dx`, regardless of the random entrance
time and position. This uses the transformed sections of E, not
sections in a randomly sheared coordinate. Multiplying by the
entrance probability and summing gives the factor E N. The q-range
is bounded by the diameter of the fixed time-position rectangle;
this only changes the structural constant. All later starts are
the actual strong Markov entrance states of the same cutoff law.

## APO5 — A genuine uniform projected-occupation modulus

There exists a deterministic modulus omega(m), depending only on
sigma,lambda,Lambda and the fixed comparison rectangle, with
`omega(m)->0` as m decreases to zero, such that the single family
APO2.4 satisfies

\[
 \boxed{\quad
 \mathbb E_{t_0,x_0,v_0}
       \int_0^{T\wedge\tau_D}1_E(t_0+s,X_s)ds
       \le\omega(|E|),
 \quad}
 \tag{APO5.1}
\]

uniformly in theta, the logarithmic offset u, delta>0, every starting state in the comparison
rectangle, and T<=1. The coefficient A is arbitrary within APO2.1.

If b=0, the coefficient and its constant small-jump modification are
independent of x. SHF, with its allowed common additive excess, gives
spatial density `C t^(-Q)`. Discarding the initial time layer gives
`C[h+h^(-Q)|E|]` and hence a power modulus.

Suppose b!=0. TVB's integrated velocity-slab bound supplies structural
constants kappa>0,C such that

\[
 \mathbb E\int_0^{T\wedge\tau_D}
       1_{\{|V_s-v_*|<r\}}ds\le C r^\kappa
 \tag{APO5.2}
\]

for every deterministic v_* and 0<r<=1. This applies to APO2.4 with
the FIXED structural bounds lambda/2,Lambda, independent of any
receiving set, band threshold or analysis tolerance.
For 0<r<=1/4, if the set `|a+bv|<r`, |v|<=R, is nonempty, then

\[
 1\le |a|+|b|\le r+(R+1)|b|,
 \quad |b|\ge \frac{3}{4(R+1)}.
\]

Thus its physical velocity width r/|b| is at most C_R r, and
APO5.2 bounds its expected occupation by `C r^kappa`. If the set is
empty the bound is automatic. This argument is uniform even as b
approaches zero; it makes no global lower-bound assumption on |b|.

For a fixed small r>0, only finitely many geometric bands from APO2.2
can meet `|v|<=R` and `|a+bv|>=r`. Include all such bands, of both
signs. Their number N_r is at most `C(1+|log r|)`, uniformly in theta.
Throughout each included full band,

\[
 r/\rho\le|a+bv|\le \rho(1+R).
 \tag{APO5.3}
\]

Every included velocity-band width is at least
`(rho-1)r/rho`, since |b|<=1. Choose eta smaller than one fourth of
this lower bound, and remove velocity neighborhoods of radius eta
around their finitely many endpoints. Their total expected occupation
is at most `C N_r eta^kappa` by APO5.2. Trim the included bands by eta
to make their closed inner intervals. All remaining times with
`|a+bV|>=r` belong to one of these inner intervals and hence to the
corresponding excursions of APO4. No change of process occurs when
r or eta is changed: only this accounting changes.

The lower speed, upper speed, transformed ellipticity and bi-Lipschitz
constants in APO3 are now bounded using r and structural parameters
alone, uniformly over the logarithmic offset u. Summing APO4.2 gives finite constants C_r,eta, independent of
theta, delta, A and E, such that

\[
 \mathbb E\int_0^{T\wedge\tau_D}1_E(t_0+s,X_s)ds
 \le C r^\kappa+C N_r\eta^\kappa
                 +C_{r,\eta}[h+h^{-Q}|E|].
 \tag{APO5.4}
\]

To make the right side less than any prescribed epsilon>0, first
choose r, next eta, next h, and finally a positive threshold for |E|.
Every choice is structural once epsilon is fixed. Taking the infimum
of these bounds and the trivial bound one defines a nondecreasing
modulus omega tending to zero. This is a modulus for ONE already
chosen function a0(theta), not a re-selection of a new process for
each receiving set or accuracy. No power rate for omega is asserted.

## APO6 — Joint occupation absolute continuity and the comparison interface

For every fixed delta, the actual cutoff process APO2 has spacetime
occupation absolutely continuous with respect to `dt dx dv`, up to
the comparison stop. No bound uniform in delta on its density is
asserted or needed.

If b=0, the usual last-proposed-jump argument with the additive
stable-containing kinetic reference gives full endpoint absolute
continuity at every positive physical time, hence occupation absolute
continuity. The common additional truncated stable noise does not
alter that argument.

If b!=0, the countably many open geometric velocity bands cover R
except their countably many endpoints and the single point ell=0.
These exceptional velocity levels have zero occupation by APO5.2
and countable additivity.

Inside each band use a countable exhaustion by closed inner intervals
and their successive entrance/exit intervals. This covers almost every
occupied time with V in the open band. Indeed a cadlag velocity has
only countably many discontinuities; at every remaining time whose
velocity is in the band, a time neighborhood lies in that band and
contains values in some inner interval. The corresponding Markov
excursion construction covers it, apart from irrelevant interval
endpoints. On every such interval the conditional (z,V) endpoint
law at positive q has a density by APO3, and physical occupation
has the bounded weight 1/|ell(V)|. Tonelli, rotation and a countable
union prove joint occupation absolute continuity. This also covers
arbitrarily small nonzero clock speeds; constants may depend on the
particular band in this purely qualitative argument.

Consequently a bounded Borel a.e. source inequality for a classical
test G can be integrated by the actual stopped Dynkin formula from
every starting point. In particular the cutoff changes only |w|<delta,
so on a fixed compact comparison base, evenness gives

\[
 |L_{k_\delta}G-L_kG|
 \le C\Lambda\|\partial_{vv}G\|_{\infty,\mathrm{compact}}
                           \delta^{2-\sigma}\longrightarrow0.
 \tag{APO6.1}
\]

For small enough delta the compact here includes all receiving
velocities at distance delta from the comparison velocities. This
is a test-dependent vanishing error, not a regularity assumption on
the kernel. An essential source bound is legitimate because its
exceptional base set has zero actual spacetime occupation.

The additional one-phase class is closed under the affine kinetic
translations, Galilean shifts, anisotropic scalings and time/spatial
reflections used in the repository's comparison argument: substituting
such a map into `at+bx` gives another nonzero linear combination of
the new t,x plus a constant. Normalize its two coefficients to a unit
vector and absorb the nonzero factor and translation into A; the
velocity and increment rescalings are also absorbed into A. Uniformity
in theta in APO5 is therefore necessary. A claim only for autonomous
coefficients A(x,v,w) without this closure would not by itself justify
the Holder iteration around nonzero velocities.

This note supplies projected occupation, an actual cutoff family and
essential-source compatibility for the one-phase class. It makes no
claim that an arbitrary measurable coefficient of both t and x has
this structure, and no unrestricted-target conclusion follows here.
