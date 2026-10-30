# Actual stationary realization and same-law attachment of the Stein dilation bridge

Date: 2026-10-30. Author: `/root/bridge_intrinsic_energy`.
Status: proved joint-parameter stationary construction and actual-atom
attachment, subject to independent audit. The original physical law is
preserved. No spatial trace or Holder conclusion is asserted.

Input: [SDK](clock_bounded_stein_dilation_kernel.md), frozen Git blob
`793d9e87978f113b1b146d3c265e72f5d867919b`, and the existing-law clock/Palm
construction [SLC](clock_same_law_infinite_activity_lift.md). SDK supplies
an explicit symmetric kernel tau_f satisfying

    ell I<=tau_f<=L I,
    div(tau_f p_f)=-z p_f,
    p_f=f g,

for every normalized even bounded Gaussian tilt, with common structural
constants. This note pays the realization and measurability that a
forward density identity alone would not supply.

## SDR1. A Polish parameter space and its regularizations

Fix the structural normalized bounds `0<a<=1<=b`. Let F be the closed
subset of `L1(g dz)` consisting of normalized even equivalence classes
f with `a<=f<=b`. Thus F is Polish. Use SDK6's jointly Borel representative
and explicit jointly Borel tau_f. Let

    f_n=P_(epsilon_n)^OU f,    epsilon_n decreases to zero,
    p_(f,n)=f_n g,
    tau_(f,n)=tau_(f_n).

The regularization preserves normalization, evenness and the same
bounds. SDK14 gives

    p_(f,n)->p_f in L1(dz),
    tau_(f,n)->tau_f in L1(g dz).                         (SDR1)

These convergences also hold after averaging over ANY fixed probability
pi on F, by their uniform bounds and dominated convergence. The same
pi will be kept throughout the construction; it need not be chosen
before the existing actual physical law.

For fixed n, tau_(f,n) is smooth, uniformly positive, and has bounded
spatial derivatives of every fixed order, uniformly over f in F. Here
is a convenient check of the global derivative assertion, supplementing
SDK6's local assertion. Write the residual density as `r=rho g`, with
rho smooth and all derivatives bounded after OU regularization. In SDK6's
Gaussian conditional representation, set

    v_t=t^2+(1-t)^2,
    beta_t=(2t-1)/v_t,
    c_t=t(1-t)/v_t,
    D=beta_t z+v_t^(-1/2)G.

Then M_r(z)/g(z) is one half the integral over t of

    v_t^(-d/2) exp(-c_t|z|^2)
      E[D D^T rho(t z/v_t+(1-t)G/sqrt(v_t))
                  rho((1-t)z/v_t-tG/sqrt(v_t))].          (SDR2)

All coefficients multiplying z and G are bounded uniformly in t. A
fixed-order derivative of the rho factors is bounded by their fixed
C_b^m norms. Derivatives of D D^T have degree at most two in z,G.
Derivatives of the Gaussian exponential are bounded by constants times
`(1+(sqrt(c_t)|z|)^m)exp(-c_t|z|^2)`; its additional powers of c_t are
bounded. Absorb this polynomial by half the exponential and use

    sup_z (1+|z|^2) integral_0^1 exp[-c_t|z|^2/2]dt<infinity.

The latter follows from `c_t>=t(1-t)` exactly as in SDK7. Gaussian G
moments pay the remaining polynomial factors. This proves bounded
fixed-order derivatives of M_r/g. Division by f_n>=a proves the
assertion for tau_(f,n). Its positive matrix square root has the same
bounded-derivative property, since all eigenvalues lie in [ell,L].

All these coefficient maps are Borel in f. For fixed n they are also
continuous in f in C^m on each compact, by the Gaussian kernel formulas
and SDK's dominated secant formula. No pointwise evaluation on arbitrary
L1 equivalence classes is being used.

## SDR2. Smooth stationary reversible Ornstein--Uhlenbeck laws

For fixed f,n consider

    dZ_t=-(1/2)Z_t dt+tau_(f,n)(Z_t)^(1/2)dW_t.           (SDR3)

The smooth diffusion coefficient is bounded and globally Lipschitz;
the drift is linear. Picard construction and the usual localization
therefore give a unique nonexplosive strong solution from every point.
Nonexplosion also follows directly from

    L_(f,n)|z|^2=tr tau_(f,n)(z)-|z|^2<=dL-|z|^2.

The generator is

    L_(f,n)=(1/2)tau_(f,n):D^2-(1/2)z.grad
           =[1/(2p_(f,n))]div(p_(f,n)tau_(f,n)grad).       (SDR4)

In particular p_(f,n) is an invariant probability and the diffusion is
reversible. For completeness these claims can be checked directly at
the smooth level, without invoking a nonsmooth martingale uniqueness
theorem. The bounded derivatives in SDR1 give bounded first and second
spatial derivatives of the semigroup P_t applied to a compact smooth
test on every finite time interval, by differentiating the stochastic
flow. Gaussian decay of p_(f,n) then justifies

    d/dt integral P_t phi p_(f,n)
         =integral L_(f,n)P_t phi p_(f,n)=0.

Integration by parts uses SDK10; cutoff errors vanish by that Gaussian
decay and the derivative bounds. This proves invariance on determining
tests and hence on all bounded Borel tests. The same integration by parts
gives symmetry of L. Differentiating
`int P_s phi P_(t-s)psi p_(f,n)` proves symmetry of P_t and therefore
reversibility. These arguments use the smooth regularizations, not an
assumption of uniqueness for the final Borel tau_f.

Starting SDR3 from p_(f,n) gives its stationary Markov law. Stationarity
makes the laws on all finite intervals of the real line consistent;
Kolmogorov extension, with the continuous path versions on finite
intervals, gives a two-sided stationary reversible law

    R_(f,n) on C(R,R^d).

This is a Borel probability kernel in f. For example the forward
finite-window laws follow from the Borel Picard construction and the
Borel initial density p_(f,n); their consistent stationary extensions
are determined by countably many cylinder events. There is no selection
among nonsmooth solutions at this stage.

## SDR3. One joint-parameter subsequence is enough

Let pi be any fixed probability on F. Form the joint laws

    J_n(df,domega)=pi(df) R_(f,n)(domega).

They are tight on the Polish product `F x C(R,R^d)`, with local-uniform
path topology. The parameter marginal is the one fixed tight measure pi.
All stationary state marginals have density at most b g. For |t-s|<=1,
BDG and the bounded covariance in SDR3 give

    E_(J_n)|Z_t-Z_s|^4<=C|t-s|^2,

using the uniform Gaussian fourth moment to pay the linear drift.
Kolmogorov's criterion on each finite interval and a countable diagonal
prove path tightness. Extract ONE subsequence with joint limit J.

At every fixed t the joint marginal is exactly

    J(df,Z_t in dz)=pi(df)p_f(z)dz.                       (SDR5)

Indeed the corresponding J_n marginal converges in total variation by
SDR1, while path evaluation is continuous in the chosen topology.
Stationarity and reversibility, with f retained, pass to J through their
finite-window distributional identities. Disintegrate J over pi to obtain
a Borel kernel R_f of stationary reversible continuous-path laws, for
pi-almost every f. Rational times and continuity give one full-measure
parameter set on which all those assertions hold.

This joint construction deliberately avoids choosing a pointwise
subsequence separately for every f. It requires neither nonsmooth
martingale uniqueness nor a universal all-parameter solution selector.

## SDR4. The exact Borel coefficient passes through stationary occupation

For a compact smooth test phi, retain f in every bounded past test in
the martingale identity for SDR3. The coefficient replacement error is
bounded, on a finite time interval [s,t], by a constant times

    integral_s^t integral pi(df) integral p_(f,n)(z)
                    |tau_(f,n)(z)-tau_f(z)| dz dr,

which tends to zero by `p_(f,n)<=b g` and the averaged SDR1 convergence.
To pass tau_f itself through joint weak convergence, approximate its
bounded Borel entries by bounded continuous functions on `F x R^d` in
L1 of the finite Radon measure `pi(df)g(z)dz`. Such approximation holds
on this Polish space. Both J_n and J have one-time occupation dominated
by b times that measure. Hence its integrated approximation error is
uniformly small. For a bounded continuous coefficient the integrated
martingale functional is continuous on finite path windows, so ordinary
weak convergence applies.

It follows that, under J and conditionally for pi-almost every f,

    phi(Z_t)-phi(Z_s)
       -integral_s^t [(1/2)tau_f:D^2 phi-(1/2)Z.grad phi](Z_r)dr

is a martingale relative to the natural past retaining f. Take a
countable core of tests, rational times and past cylinder tests before
disintegration; localization and approximation then extend to all
compact smooth tests and all finite times. This produces one common
parameter null set. The coordinate and product-coordinate tests, after
localization, show that Z has drift -Z/2 and continuous covariance
`tau_f(Z_t)dt`. This identifies the EXACT Borel kernel tau_f, not a
relaxed or state-averaged substitute.

The stationary domination in SDR5 is what pays this passage. No generic
Krylov estimate for arbitrary Borel diffusion coefficients is inserted.

## SDR5. Dilation is an actual continuous martingale from zero

For a parameter in the preceding full-measure set, define for u>0

    Y_u=sqrt(u) Z_(log u).

On every compact interval bounded away from zero, Ito's formula and
the drift -Z/2 cancel the deterministic derivative of sqrt(u). Thus Y
is a continuous local martingale with

    d<Y>_u=tau_f(Y_u/sqrt(u))du,
    ell I<=d<Y>_u/du<=L I,                               (SDR6)

and its one-time density is exactly

    p_(f,u)(y)=u^(-d/2)p_f(y/sqrt(u)).                    (SDR7)

No claim about an adapted two-sided Brownian value at time zero is
needed: this calculation uses the local martingale problem on each
finite logarithmic-time window.

The martingale extends continuously to `Y_0=0`. Indeed SDR7 gives
`E|Y_u|^2=u E|Z_0|^2<=C u`. On `[a,u]`, a>0, the bounded bracket makes
it a true L2 martingale, and Doob's inequality gives

    E sup_(a<=r<=u)|Y_r|^2<=4 E|Y_u|^2<=C u.

Let a decrease to zero, and then apply this bound on dyadic u. It gives
almost-sure convergence to zero and continuity there; it also gives
L2 convergence. Conditional expectation passes to the limit, so the
extension is a true continuous martingale on [0,1], with covariance
SDR6 and endpoint law p_f. The transformation from Z paths to these
continuous Y paths is Borel, defined by rational times and continuous
extension; a harmless fixed path can be assigned on its null failure set.

Stationarity and reversibility also give SDK17 exactly. The coordinate
martingale problem implies `E[Z_t|Z_s]=e^(-(t-s)/2)Z_s` for t>s.
Reversibility gives the same regression backwards. Therefore

    E[Y_v|Y_u]=(v/u)Y_u,      0<v<u<=1,
    E[Y_u|Y_1]=uY_1.                                     (SDR8)

These are conditional means, not Gaussian conditional-law assertions.

## SDR6. Choose pi to cover every atom of one existing actual law

Now take the EXISTING kinetic law with the SLC common clock on a fixed
physical horizon [0,T]. At each actual clock atom `(t_j,q_j)`, let
`Q_j=Q_(k_j)(q_j)` be the unchanged GTC transported variance and set the
normalized endpoint parameter

    f_j(z)=k_j(sqrt(Q_j)z)/a_(k_j)(Q_j).

It belongs to F with structural a,b. Its mapping into L1(g) is measurable
by joint measurability and separability; q_j and the row are known before
the private endpoint is sampled. Define the finite measure

    nu_F(A)=E sum_(t_j<=T) min(q_j,1) 1_(f_j in A),
    pi=nu_F/nu_F(F).                                    (SDR9)

Its total mass is
`T integral min(q,1)nu(dq)`, positive and finite for 0<sigma/2<1.
Every weight is strictly positive. Hence a pi-null parameter set occurs
at NO actual atom, almost surely: the expected nonnegative weighted
count of such atoms is zero. All pi-almost-everywhere assertions from
SDR3--5 consequently apply at every actual atom of this law.

Apply the preceding joint construction with this pi. Disintegrate the
resulting joint law `pi(df)Law_f(Y)` once more over `(f,Y_1)` to obtain
a Borel conditional bridge kernel

    K(f,y,dgamma),   gamma in C([0,1],R^d).

It is supported on `gamma(0)=0,gamma(1)=y` for
`pi(df)p_f(y)dy`-almost every pair. SLC's conditional endpoint/Palm
identity shows that the normalized actual endpoints
`y_j=Delta V_(t_j)/sqrt(Q_j)` have precisely this joint weighted law:
for nonnegative test psi,

    E sum_(t_j<=T) min(q_j,1) psi(f_j,y_j)
      =nu_F(F) integral pi(df) integral p_f(y)psi(f,y)dy.  (SDR10)

Thus its endpoint-kernel exceptional set is also encountered at no
actual atom, almost surely. This pays the actual endpoint selection;
parameter almost-everywhere existence alone would not have sufficed.

## SDR7. Attach the bridges without altering any physical path

On an auxiliary product extension, independently sample at every actual
atom a path gamma_j from `K(f_j,y_j,.)`, conditionally on the complete
original path and clock. A Borel enumeration of the countable clock atoms
and independent uniform seeds realizes these samples. Define the filled
velocity on its operational interval by

    M_(S_(t_j-)+q_j u)
          =V_(t_j-)+sqrt(Q_j) gamma_j(u),  0<=u<=1.

Its endpoints are the ORIGINAL velocity endpoints. The original physical
position, velocity, initial label and complete path law have not changed.
Reveal only the original strict past, the complete clock, and the current
auxiliary path progressively; do not reveal future original coordinates.
SLC's endpoint law and SDR10 imply that, conditional on this past and the
clock, the current path averaged over its endpoint is exactly the
martingale law in SDR5. The auxiliary sampling depends only on its frozen
parameter and endpoint, so it discloses no extra original-future variable
once that endpoint is retained.

Consequently the filled path has covariance per operational time

    C=(Q_j/q_j)tau_(f_j)(gamma_j(u)/sqrt(u)),

between fixed positive structural matrices. The infinite concatenation
is justified exactly as in OBC2: endpoint second moments cost C q_j,
`sum q_j<infinity` on each fixed clock horizon, and Doob controls the
small-interval tails. The maximal excursion bound needed for continuity
also holds for this new bridge: bounded quadratic variation and the
continuous-martingale exponential inequality give

    P(sup_(0<=u<=1)|sqrt(Q_j)Y_u|>r | past,clock)
                                <=C_d exp(-c r^2/q_j).

Its sum over sufficiently small q_j is finite for every r>0. Thus the
filled path is continuous and has no additional singular quadratic
variation on the clock range. All OBC position and Galilean identities
remain exact because the physical endpoints and clock are unchanged.

If an infinite physical horizon is needed, replace SDR9 by the same
weighted count with an additional strictly positive integrable factor
such as exp(-t_j). It is again finite in expectation and covers every
actual atom on every finite horizon. The construction can then be made
once for that one actual law, rather than choosing incompatible bridges
on separate horizons.

## SDR8. The exact gain and the remaining mathematical task

SDK12 and SDR7 give the zero-remainder combined velocity score for the
ACTUAL inserted bridges. It survives arbitrary conditional prehistory
mixtures and full Gaussian observation exactly as in SDK15--16. The
previous BIE/UFS error estimates remain valid for their original bridge
choice; this alternative makes that error identically zero instead.

What remains is the universal incoming-velocity posterior and its signed
spatial score, together with any chronological weight edges. The new
bridge does not make the evolving prior Gaussian, does not replace
physical d t transport by operational d u transport, and does not prove
spatial uniform integrability. It removes one genuine representation
obstruction while preserving the exact original-law requirement.
