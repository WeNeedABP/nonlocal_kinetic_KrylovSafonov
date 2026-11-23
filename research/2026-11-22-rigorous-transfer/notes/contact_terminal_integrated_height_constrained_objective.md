# One actual law for an integrably terminal-averaged entropy objective

Date: 22 November 2026. Author: /root/contact_envelope.
Identifier: **TIO35**.
Status: proved extension of the audited finite-annular self-consistent
optimizer construction to the averaged objective below. Independent
audit requested. No positivity of its optimized complete current is
asserted.

## 1. Exact antecedents and fixed data

The COMPLETE SLO35 source
communication_self_consistent_height_constrained_annular_law.md,
exact **4ffe43a1adbaaf37816e643bd8aa0240c35c258b**, was read.
The preceding SLO version fad83064 was also read; its sole revision is
the explicit vanishing mixed-cutoff commutator rates in S17. This
source's prior version f269ba706538d70ac8b82d8e8c0c38bb3069a061 is
preserved without alteration; the present delta updates that citation.
Its theorem in fact uses only a uniformly bounded, jointly continuous,
even mark objective. A uniformly positive Gaussian covariance band
was one sufficient way to obtain that hypothesis. This note supplies
another: an integrable average over terminal times whose individual
kinetic Gaussian covariances collapse at their fine faces.

Also retained are JCL35
contact_joint_convex_gray_loss_and_height_constrained_selector.md,
exact **c3aaaaf860bce0fd447a14af6e8a5dca8e0a2e58**, and HAC35
root_terminal_averaging_future_height_history.md,
exact **b741aea3bfc75136751afb155084fad8094ce21b**.
HAC is a conditional current criterion; this note does not prove its
missing current hypothesis.

Fix once and for all a finite calendar strip [0,T_1], one classical
stage, the two bounded caps, one finite symmetric controlled annulus
E, a full constant stable floor outside and inside E, and the positive
source slack eta of SLO. Keep its reference feasible row, both height
constraints, and the full original receiving tails. Fix

    0<T_0<T_1<infinity,  0<=gamma<1,
    omega in L^infinity([T_0,T_1]),  omega>=0.

The terminal measure is omega(T)dT. It is selected BEFORE the law and
is not subsequently retuned. The density hypothesis excludes terminal
atoms on a moving singular diagonal.

Let Gamma(t,T) be a continuous positive definite phase covariance on

    0<=t<T<=T_1,  T in [T_0,T_1],

uniformly bounded above there, and bounded below by a positive
multiple of the identity on each closed subregion T-t>=epsilon>0.
The usual deterministic kinetic covariance satisfies these conditions.
No positive lower bound is imposed as T decreases to t.

Fix entropy parameters, in particular p,B and the cap H. Put

    g_i(t,z)=exp[-B f_i(t,z)/H],   ell=exp(-B),
    ell<=g_i<=1.

The fields are jointly continuous and have the fixed-stage classical
regularity of SLO. Priors mu are probability measures on full phase
space with the weak topology. They need not have densities, bounded
support, or finite first moments.

The observation at (t,T) is convolution by the centered Gaussian
K_(t,T)=K_(Gamma(t,T)). Actual physical velocity marks translate
z=(x,v) to z+(0,w). In a fixed continuous moving coordinate chart one
can instead use its corresponding continuous linear mark map; all
arguments below are unchanged.

## 2. Bounded tests and a general functional template

The following template includes both the JSC joint-sum Jensen gap
and the JCL signed gray correction. For t<T define

    a_i=K_(t,T)*(g_i(t,.) mu),
    F(t,T;mu)=int Hcal(a_0(y),a_1(y))dy
                         +int b(t,z)mu(dz).                 (I1)

Here Hcal is C^1 on the positive quadrant, homogeneous of degree one,
and its first derivatives are bounded on the ratio cone

    ell<=a_0/a_1<=ell^(-1).

The source-only b is bounded and jointly continuous. Homogeneity and
the derivative bound give |Hcal(a)|<=C(a_0+a_1).
Its exact first-variation source test is

    Psi_(t,T,mu)(z)
       =sum_i g_i(t,z) K_(t,T)^*
                      [partial_i Hcal(a)](z)+b(t,z).         (I2)

All constants here may depend on the fixed entropy parameters and
stage. Crucially there is one constant C_Psi such that

    |Psi_(t,T,mu)(z)|<=C_Psi                                (I3)

for EVERY t<T, every probability mu, and every phase point z.
The bound is independent of the smallest eigenvalue of Gamma.

For the joint-sum Jensen gap use

    Hcal(a)=(a_0+a_1)^(1-p)(a_0^p+a_1^p),
    b=-Hcal(g_0,g_1).

These are the TOTAL two-input Euler derivatives. In particular their
limit as p decreases to zero on a fixed posterior band is 2, not 1.

For the JCL signed gray functional use

    Hcal(a)=2 sqrt(a_0 a_1),
    b=-2 sqrt(g_0 g_1)
                   +R(g_0+g_1-1-ell).

This reproduces the source test C_z(f(z)) of JCL. The gray constant
and the true baseline remain in the source test; neither is silently
discarded.

To check I2, interpolate between two probability measures. The
derivative of Hcal is bounded on the entire interpolating ratio cone.
Its variation is therefore dominated by a constant times the sum of
the convolutions of the total variation of the signed measure.
Their output integrals are finite. Differentiation under the output
integral is legitimate, giving I2. This is a first variation in the
PRIOR at a fixed t,T, not a calendar differentiation.

The raw paired-mark objective is

    A(t,T,z,w;mu)
      =Psi(z+(0,w))+Psi(z-(0,w))-2Psi(z).                     (I4)

It is even in w and obeys the global bound

    |A(t,T,z,w;mu)|<=4 C_Psi.                               (I5)

No Gaussian derivative is needed for this bound.

## 3. Joint weak continuity away from the diagonal

On T-t>=epsilon, both F and Psi are jointly continuous in all their
listed variables; Psi convergence is locally uniform in its phase
source. Consequently A is jointly continuous on compact source and
mark sets there.

Here are the details, including the output-tail issue for F. If
(t_n,T_n,mu_n) converges with mu_n weakly convergent, the input
probabilities are uniformly tight. The bounded continuous fields
g_i(t_n,.) converge locally uniformly to g_i(t,.). On a fixed positive
covariance band their Gaussian convolutions a_i,n converge locally
uniformly in output y. This follows by first restricting the input
to a compact and then using its uniformly small omitted mass.

Every limiting a_i is strictly positive on each output compact.
Its minimum on that compact is positive. Thus the bounded total Euler
tests partial_i Hcal(a_n) converge locally uniformly. Their global
bound is uniform. In I2, output tails can be discarded uniformly for
source z in a compact by Gaussian tail bounds on the covariance band.
This proves local uniform convergence of the backprojections and Psi.

For F itself, the measures with densities a_i,n are uniformly tight:
they are convolutions of uniformly tight bounded-weight input
measures with uniformly tight Gaussians. Since
|Hcal(a_n)|<=C(a_0,n+a_1,n), its output tail is uniformly integrable.
Local convergence plus this tail control proves convergence of the
first integral in I1. The source-only integral converges by boundedness,
local uniform field convergence and weak input tightness. This proves
the asserted joint continuity of F without assuming a global lower
bound for the output density.

The same proof is uniform on compact sets of the parameter/prior
space. Thus it supplies precisely the compact-local continuity
hypothesis used in SLO's lagged-marginal and occupation passage.

## 4. The integrable terminal average

Fix delta>0 and one smooth function h_delta with

    chi_delta=h_delta',  0<=chi_delta<=1.

For example h_delta is a smooth approximation to the positive part.
Only its derivative bound and continuity are needed. Define

    mathcal F_t(mu)
       =int_(max(t,T_0))^T_1
              omega(T)(T-t)^(-gamma)
                         h_delta(F(t,T;mu))dT.               (I6)

At every fixed t<T_1 this is finite, because F is uniformly bounded
on probability priors and the weight is integrable. Set
mathcal F_(T_1)=0. The exact source first variation is

    bar Psi_(t,mu)(z)
       =int_(T>t) omega(T)(T-t)^(-gamma)
            chi_delta(F(t,T;mu)) Psi_(t,T,mu)(z)dT,           (I7)

where the terminal integral is restricted to [T_0,T_1].
Dominated differentiation in the interpolation argument of section 2
proves I7. Therefore its RAW annular objective is exactly

    bar A(t,z,w;mu)
       =int_(T>t) omega(T)(T-t)^(-gamma)
           chi_delta(F(t,T;mu)) A(t,T,z,w;mu)dT.              (I8)

In particular there is no extra derivative of chi_delta in I8:
I7 is the first derivative of h_delta(F), and the mark translation
in I8 acts on the source point, with the actual prior fixed.

The objective is even in w and globally bounded by

    |bar A|<=4 C_Psi ||omega||_infinity
                         T_1^(1-gamma)/(1-gamma).            (I9)

More importantly, its near-diagonal part satisfies UNIFORMLY over
all t,z,w and priors

    int_(0<T-t<epsilon)
       omega(T)(T-t)^(-gamma)
                     |chi_delta(F) A|dT
       <=4 C_Psi ||omega||_infinity
                              epsilon^(1-gamma)/(1-gamma).  (I10)

This is the only estimate used at a collapsing fine face.

To prove joint continuity of bar A, choose a continuous cutoff
rho_epsilon(tau) equal to zero for tau<=epsilon and one for
tau>=2epsilon. Insert it in I8. The truncated integrand lies on a
positive covariance band, so section 3 and continuity of chi_delta
give joint continuity. It is dominated by an integrable fixed bound.
The terminal density omega need only be bounded and measurable;
dominated convergence in T is sufficient. The changing integration
boundary causes no difficulty because the cutoff vanishes near it.

The difference between the truncated and untruncated objectives is
uniformly O(epsilon^(1-gamma)) by I10. Thus bar A is the uniform limit
of continuous objectives. It is jointly continuous on the FULL closed
calendar strip [0,T_1], locally in source and mark variables and with
weak topology in mu. In particular bar A(T_1,.,.;mu)=0 continuously.

Exactly the same argument proves continuity of I6 and I7. No
uniform bound on derivatives of the collapsing Gaussian, on the
derivatives of the output posterior, or on a minimum output density
has been used.

## 5. One genuine self-consistent optimizing history

Apply SLO's general-objective theorem with bar A in place of A.
All its feasible sets and the strictly feasible source constraints
are unchanged. I9 supplies its global bound; section 4 supplies its
joint continuity and evenness. Therefore there is ONE deterministic
Borel even row q=a outside E and a<=q<=b on E, with its actual
conservative original-calendar kinetic Markov law mu_t, such that

    (Y+L_q)f_i+delta_source J_i<=C+eta

at every source after the usual occupation-null-set repair, and
for mu_t(dz)dt-almost every (t,z), q maximizes

    int_E q(t,z,w) bar A(t,z,w;mu_t) nu(dw)/2                 (I11)

over precisely these two source constraints and row bounds.
Here delta_source is the curvature-reserve parameter of SLO,
distinct from the fixed smoothing delta in h_delta.

This is optimality of the TERMINAL-INTEGRATED raw current with its
actual smooth positive-part multiplier. It is not a collection of
separately optimized terminal laws. The same initial prior, row and
calendar history are used for every terminal T in the predetermined
average. A fixed finite bundle of such integrably averaged objectives
can also be combined before the law is constructed.

SLO's proof passes the value gap through actual row occupations. No
exchange of an unregularized argmax and the terminal integral is
required. Indeed an optimizer of the average need not optimize any
one terminal integrand. The full stable floor, all true receiving
velocities and both original height ledgers are retained.

## 6. Exact limitations

This extension removes the uniformly positive covariance-band
requirement for THIS integrably averaged objective. It does not
construct a law optimizing an individual singular terminal clock,
and it does not assert a bound for gamma>=1 or for arbitrary atomic
terminal measures.

The smoothing delta is fixed throughout construction. Passing
delta down to zero requires a further actual-law/value passage;
one cannot simply insert the discontinuous indicator 1_(F>0) in
the continuity proof. A future compactness argument might supply
that passage, but none is claimed here.

Nor does existence of I11 show that its optimized complete current
pays a positive copy reserve, a relative fine-face clock, or the
future-height debit in HAC. The material contribution, fixed source
terms, covariance copy and terminal boundary terms all remain in
the actual entropy calculation. In particular I7 is a prior first
variation; differentiating I6 in calendar time near its moving
singular boundary is a separate analytic task.

The positive result is that any valid estimate of this integrated
raw current can now be tested on one actual source-feasible law,
without terminal-dependent retuning or an unproved positive-band
exhaustion.

This source was written and preserved through the GitHub blob API
during the observed execution-environment outage. No local write,
branch update, or resolution of the target is claimed.
