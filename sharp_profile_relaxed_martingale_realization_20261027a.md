# A sharp ancient profile has a whole-space martingale realization

Date: 2026-10-27. Author: `/root/physical_winners`.
Status: complete auxiliary candidate; independent reconstruction requested.
The compactness outline was independently reached and discussed by
`/root/fresh_noise`. This note supplies an actual-law interface preserving the
EXACT profile modulus. It does not claim a common Markov kernel for separately
conditioned initial branches, nor a positive overlap theorem.

Inputs: TVA/TRC's two-sided classical realization; STF's ancient continuous
same-time sharp profiles; STE's global two-anchor range; and the exact raw
contact fibre-purity statement DSC3. All physical generators below use
`K= k(w)|w|^(-d-sigma)`, lambda<=k<=Lambda. If the saved extremals include
(2-sigma), first replace their normalized lambda,Lambda by the corresponding
physical bounds; no parameter changes occur in the construction below.

## MRP1. Statement and the preserved information

Fix d,sigma,lambda,Lambda and a finite T>0. Choose once
`0<beta<min(1,sigma)` and restrict `0<alpha<=alpha_0<beta/4`.
Let u be a continuous ancient homogeneous viscosity Pucci-sandwich profile
on `(-infinity,0] x R^(2d)` with the STF same-time sharp modulus, a low
anchor u(0,0,0)=0 and a unit-separated high anchor with value one.
The same-time modulus is bounded by

    |u(t,x,v)-u(t,y,w)|<=d_k((x,v),(y,w))^alpha,
    d_k=|v-w|+|x-y|^(1/(1+sigma)).                       (MRP1.1)

This follows directly from STF's smaller eighth-power gauge. STE supplies,
uniformly on -T<=t<=0,

    |u(t,z)|<=C_T(1+|z|)^alpha,
    dist(u(t,z),[0,1])
       <=C_T alpha[1+log(2+|z|)](2+|z|)^alpha.           (MRP1.2)

Here enlarging the Euclidean phase radius only weakens the stated estimate.
All constants in the final budgets may depend on T and the fixed initial
moment bound, but not on alpha in the stipulated small range.

Let (Z_0,I), I in {0,1}, have a prescribed joint initial law satisfying

    E|Z_0|^beta<=C_init,
    E|u(0,Z_0)-I|<=D alpha.                              (MRP1.3)

There exists a conservative actual kinetic semimartingale on [0,T], with
initial data (Z_0,I), transport `dX=-V dt`, no continuous velocity martingale,
zero symmetric-truncation velocity drift, and a PREDICTABLE even jump density

    lambda |w|^(-d-sigma)<=K_t(omega,w)<=Lambda |w|^(-d-sigma),

such that

    M_t=u(-t,X_t,V_t)

is a true square-integrable martingale in a filtration retaining the fixed
initial I. Its full martingale energy and its original jump energy satisfy

    E(M_T^2-M_0^2)<=C alpha,
    E int_0^T int |u(-t,X_t,V_t+w)-u(-t,X_t,V_t)|^2
                                         K_t(w)dw dt<=C alpha.       (MRP1.4)

Set `b(t,x,v)=clip_[0,1] u(-t,x,v)`. This globally defined continuous color
retains the sharp same-time modulus (MRP1.1). Along the constructed law it
has a semimartingale decomposition

    b(t,Z_t)=b(0,Z_0)+N_t+B_t,

where N is a square-integrable martingale and B is a continuous predictable
finite-variation process, with

    E TV(B;[0,T])<=C alpha,
    E int_0^T Gamma_K b(t,Z_t)dt<=C alpha,
    sup_(0<=t<=T) E|b(t,Z_t)-I|<=C alpha.                 (MRP1.5)

Thus the ACTUAL color has the exact global modulus, not a modulus inferred
from uniform approximation. The source is a paid finite-variation measure;
it need not possess a bounded density in physical time. The live posterior
identities extend to this source as explained in MRP7.

A spatial reflection changes the transport to X'=V and permits direct use
of the copy conventions in LCB/SFC/NBM.

## MRP2. Whole-space approximations with a vanishing source

Fix alpha during the construction. Let R_n tend to infinity. On a slightly
larger time strip clip u to [-M_n,M_n], where
`M_n=C_T(1+R_n)^alpha` with a fixed sufficiently large prefactor. It agrees
with u on the equation cylinder `|x|,|v|<=R_n` and all receiving velocities
up to a fixed larger multiple of R_n at those spatial points. The changed
velocity tail, at base velocities in that cylinder, is bounded by

    H_n<=C_T R_n^(alpha-sigma) ->0.                     (MRP2.1)

For example leave receivers up to 4R_n unchanged and integrate the bound
`C_T(1+|v'|)^alpha` against the stable tail beyond 4R_n. The two-sided
viscosity inequalities are changed by at most that tail amount; no claim
is made at points where the clipping itself changes u inside the equation.
The clipping threshold was chosen to avoid exactly those points.

Handle the top-time cap by a small shift delta_n>0. Uniform continuity on
each growing compact allows delta_n to be so small that
`u(t-delta_n,z)-u(t,z)` is at most 1/n on the desired compact strip. TVA is
then applied strictly before the ancient cap. It yields ONE global smooth
bounded realization w_n, with exact physical bounds lambda,Lambda and
constant stable small-jump part plus finite adaptive remainder, such that

    sup_(0<=t<=T, |x|,|v|<=R_n)
       |w_n(-delta_n-t,x,v)-u(-t,x,v)|<=2/n,
    ||w_n||_infinity<=C_T(1+R_n)^alpha,
    |h_n|<=H_n

on a neighborhood of that whole equation cylinder. All receiving tails
are included. A slightly larger cutoff and compact in the construction
leave the margins needed by TVA. No Hölder bound for w_n is claimed.

Run its global finite-adaptive actual law with X'=-V and the prescribed
initial (Z_0,I), using the SAME w_n/kernel for the mixed initial law. Such
a law is constructed by a stable baseline and interlaced finite-rate
proposals. Let tau_n be its first exit from the growing phase cylinder,
including an initial exit if needed. Then

    Y_n(t)=w_n(-delta_n-(t wedge tau_n),Z_(t wedge tau_n)^n)

has drift -h_n until tau_n. Consequently
`Y_n(t)-Y_n(0)+int_0^(t wedge tau_n) h_n ds` is a true martingale.
The post-exit value is the actual overshoot value; it is not discarded.

## MRP3. Uniform moments, compact containment, and color integrability

The uniform stable upper bound gives, for every beta in (0,min(1,sigma)),

    E sup_(t<=T) |V_t^n|^beta<=C_(T,beta)(1+E|V_0|^beta),
    E sup_(t<=T) |X_t^n|^beta<=C_(T,beta)(1+E|Z_0|^beta). (MRP3.1)

For a direct proof split velocity jumps at size one. The compensated
small-jump martingale has quadratic variation rate bounded by a constant,
so its maximal L2 estimate controls its beta moment. Large jumps have
finite rate and finite beta moment; because beta<=1, the beta power of
their sum is bounded by the sum of beta powers. The transport integral
is bounded by T times the velocity supremum. All bounds use the original
upper intensity and hold uniformly over the adaptive controls.

In particular P(tau_n<=T)<=C R_n^(-beta). Before exit, the uniform compact
approximation bounds Y_n by `C_T(1+|Z_t^n|)^alpha+2/n`. At the exit,
its global bound is at most `C_T(1+R_n)^alpha`, while the exited phase
radius is at least R_n. This proves a uniform polynomial-growth bound
for the stopped color in terms of the phase supremum. Since 4alpha<beta,
its fourth moments are uniformly bounded, and its squares are uniformly
integrable. Initial points already outside the cylinder satisfy the
same bound using their actual radius. Equivalently, the worst exit
contribution is controlled by `R_n^(2alpha) P(tau_n<=T)`, which tends
to zero; the stronger moment argument also pays all needed UI tails.

For stopping times tau<=T and small delta, splitting jumps at r/2 and
using the small-jump maximal inequality gives

    P(|V_(tau+delta)^n-V_tau^n|>r)<=C delta r^(-sigma),

with a harmless fixed enlargement of C when r is large. The estimate
uses symmetry to eliminate the compensating first-order drift. Together
with compact containment it gives Aldous tightness in the cadlag path
space. The spatial coordinates are their transport integrals, which
are tight and continuous in the limit. These same estimates exclude
fixed deterministic jump times in a limit.

## MRP4. Retain the control as a compact variable

This step avoids taking a pointwise limit of the state-dependent kernels.
Let

    m(dw)=(1 wedge |w|^2)|w|^(-d-sigma)dw,
    U={k in L_infinity(m): lambda<=k<=Lambda, k(w)=k(-w)}.

The measure m is finite. Give U its weak-star topology. Since L1(m) is
separable, U is compact and metrizable. Along each actual path put
`k_t^n(w)=K_n(-delta_n-t,Z_(t-)^n,w)/|w|^(-d-sigma)` and retain the relaxed
occupation control

    eta_n(dt,dk)=dt delta_(k_t^n)(dk).

The space of these measures, with time marginal dt on [0,T], is compact.
Take a joint weakly convergent subsequence of `(I,Z^n,eta_n)` in the
product of the finite label space, cadlag path space, and control-measure
space. Use the same symbols without n for the limit.

For each phi in C_c^infinity(R^(2d)), the controlled generator is

    A^k phi(x,v)=-v.grad_x phi(x,v)
       +(1/2)int [phi(x,v+w)+phi(x,v-w)-2phi(x,v)]
                                                k(w)|w|^(-d-sigma)dw.

It is bounded and jointly continuous in (z,k). Indeed its normalized
second difference divided by `(1 wedge |w|^2)` is continuous in z in
L1(m), by Taylor's theorem near zero and dominated convergence elsewhere.
The transport term is bounded because phi has compact phase support.

The test martingales pass to the joint limit. Here are the specific
continuity points needed for this familiar compactness argument. Under
a Skorokhod representation, Z_s^n tends to Z_s at almost every time s.
On the compact range of a converging path, continuity of A^k phi is
uniform in the compact control variable. The resulting integrand error
therefore tends to zero in dt by dominated convergence. The remaining
integral against eta_n converges weakly, because its possible time
discontinuities lie at the countably many jumps of Z and every eta has
Lebesgue time marginal. Bounded continuous tests of the past, including
past restrictions of eta and I, may be multiplied into the martingale
identities. Restrictions at a fixed time have no control-measure atom.
A countable smooth core and a monotone-class argument give the full
martingale problem in the joint natural filtration.

Disintegrate eta as `dt q_t(dk)`. A predictable version is obtained by
left time averages of the past control measure, using Lebesgue
differentiation on a countable family of continuous functions on U.
Its barycenter `bar k_t=integral k q_t(dk)` lies in U. A jointly
measurable representative in (t,omega,w) can be built from refining
finite partitions of the finite m space; symmetrization and truncation
preserve the exact bounds. Thus the limit has a predictable even
stable-comparable jump compensator.

The generator martingale problem identifies the stated characteristics:
the spatial part is -V dt, the velocity truncation drift is zero, the
jump compensator is bar k_t(w) nu(dw)dt, and the continuous velocity
covariance is zero. One may verify this by localized coordinate and
coordinate-product tests and smooth tests supported away from the jump
diagonal. No Brownian covariance can appear from the small jumps: their
uniform second-moment rate below epsilon is at most
`C epsilon^(2-sigma)`, which tends to zero. This is also the direct
characteristic check behind the martingale-problem identification.

No uniqueness or Markov-selection theorem is being invoked. This
construction only needs one limit law with these characteristics.

## MRP5. The EXACT original profile becomes a true martingale

The exit probabilities in MRP3 vanish, and the compact approximation
is on the entire growing cylinder. Continuity of u and the joint path
convergence therefore show, at every fixed time,

    Y_n(t) -> u(-t,Z_t)

in distribution jointly with bounded continuous past tests. The same
holds at pairs of times. Uniform square integrability from MRP3 permits
passage of expectations, while the stopped drift is at most T H_n,
which tends to zero. The limit is consequently a martingale, including
when the past test contains the fixed initial label I. Its square
integrability follows from the same uniform moments and the growth of u.
Right-continuity extends the rational-time identities to every time.

This passage does not require differentiability of u or preservation
of its modulus by w_n. It realizes u ITSELF. Its continuous martingale
part is not asserted to vanish: the velocity has no such part, but
u is only continuous. That distinction causes no loss below.

By STE and MRP3, uniformly in t and alpha,

    E dist(M_t,[0,1])<=C alpha,
    E [dist(M_t,[0,1])]^2<=C alpha^2.                    (MRP5.1)

Logarithmic factors are paid by a fixed small spare power of the beta
moment; 4alpha<beta leaves this power uniformly. Since
`r^2-r<=dist(r,[0,1])+dist(r,[0,1])^2` for every real r,

    E M_T^2<=E M_T+C alpha=E M_0+C alpha.

Also, for I in {0,1},
`M_0-M_0^2=(1-2I)(M_0-I)-(M_0-I)^2<=|M_0-I|`.
Subtracting E M_0^2 and using MRP1.3 proves the first part of MRP1.4.

The jump of M at an actual velocity jump is exactly the corresponding
increment of u. Its compensated square-jump integral is bounded by the
full martingale bracket, even if M has an additional continuous part.
The actual jump compensator therefore proves the second part of MRP1.4.
There is no assumption that every continuous function of a pure-jump
process is itself a purely discontinuous martingale.

## MRP6. Clip AFTER the martingale realization, and pay its BV source

Use the identity

    clip_[0,1](r)=r+r^- -(r-1)^+.

The two convex functions of the square-integrable martingale M have
Tanaka/Doob--Meyer decompositions into martingales plus nondecreasing
predictable processes A^- and A^+. Their expected increments are

    E A^-_T=E M_T^- -E M_0^-,
    E A^+_T=E(M_T-1)^+ -E(M_0-1)^+.

The predictable compensators of jump corrections are continuous,
because the velocity jump compensator has a dt density. The continuous
martingale local-time contributions are continuous as well. Thus
`B=A^- -A^+` is continuous predictable finite variation, with

    E TV(B)<=E(A^-_T+A^+_T)
                    <=E dist(M_T,[0,1])<=C alpha.

The clipped color's jumps are its actual field increments. Its original
jump energy is no larger than that of u, since clipping is 1-Lipschitz.
A spatial reflection, if used, has no effect on this conclusion.

Finally, retaining I in the martingale filtration gives
`E[(1-2I)M_t]=E[(1-2I)M_0]`. Clipping changes a value by at most its
distance from [0,1]. Therefore

    E|b(t,Z_t)-I|
       <=E|M_0-I|+E dist(M_t,[0,1])<=C alpha.

The same globally defined clipping is used at every t,z. It is
1-Lipschitz in value and hence preserves the sharp spatial/velocity
modulus exactly. This proves all of MRP1.5.

## MRP7. Posterior identities with this source and exact scope

For smooth test psi(Z), the product rule for the live color b is

    d E[b psi(Z)]
       =E[b A psi]dt
          +E[int K delta_w b delta_w psi dw]dt
          +E[psi(Z_t)dB_t].

The continuous martingale part of b has zero covariation with smooth
functions of Z, whose martingale parts are purely discontinuous. B is
continuous finite variation, so there is no additional source jump
product. Define the signed source measure by the last expectation.
Its total variation is at most E TV(B)<=C alpha.

Convolving with a positive-horizon copy, testing by the bounded posterior
perspective derivatives and integrating 0<h<H therefore pays this source
by at most `2 H E TV(B)`. The mixed original jump term is paid by
`C sqrt(H T alpha)` exactly as in LCB. Time derivatives are understood as
measures; the relevant positive-horizon densities and posterior energies
are continuous in time and locally BV after the weak equations are
combined, so the ordinary continuous-BV chain rule applies. All rectangle
edges are retained. This supplies the finite-variation-source version of
the hypotheses used by SFC/NBM for this constructed sharp family.

If desired, the predictable kernel may be averaged conditionally on the
current (t,Z_t) under the MIXTURE occupation. Its Radon--Nikodym density
remains Borel, even, and between lambda and Lambda; it gives the same
uncolored equation, live-color jump current and original energy because
b(t,z) is single valued. This is not a claim that conditioning separately
on I yields two Markov processes with that same state kernel. The limit
law can retain history in its control, and the corresponding stronger
common-Markov assertion is not needed for the displayed entropy identities.

The theorem does not solve the macroscopic branch-reveal or overlap
problem. Its contribution is to remove the sharp-modulus/local-stopping
interface for an ACTUAL predictable-kernel entropy realization of each
fixed-alpha ancient profile, before taking alpha to zero.
