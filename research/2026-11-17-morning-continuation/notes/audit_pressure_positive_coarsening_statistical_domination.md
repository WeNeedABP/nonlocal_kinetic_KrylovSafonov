# Scope addendum: positive coarsening is already paid statistically

Date: 2026-11-17 UTC. Author: `/root/audit_pressure`.
Identifier: **IPC27-A**, version 1.
Status: exact auxiliary comparison and scope correction; independent
audit requested. Frozen IPC27 v1 and GIC27 v1 are not modified.

The physical identities and integrated temporal-current estimates in
IPC27/GIC27 remain valid. Their FINAL positive-coarsened-risk inequalities,
however, are weaker than the following purely statistical comparison.
They must not be advertised as a new communication gain beyond the
observation kernel. A useful dynamical advance must retain another signed
face or improve on this critical observation cost.

## 1. Positive-kernel domination

Keep the scalar Student density

    k_epsilon(z)=c epsilon^nu(epsilon^2+z^2)^(-beta/2),
    beta>1,       nu=beta-1,

and a nonnegative compact smooth probability density p_delta supported
in [-delta,delta], with ||p_delta||_infinity<=C/delta. For delta>=epsilon
put L=delta/epsilon. The proof already contained in IPC6 gives

    k_epsilon*p_delta <=C L^nu k_epsilon               (IPC-A1)

pointwise on the WHOLE real line, including its tails.

Indeed on |z|<=2delta the convolution is at most C/delta, while
k_epsilon(z)>=c epsilon^nu delta^(-beta). Their ratio is C L^nu.
On |z|>2delta all shifted Student kernels are comparable to the
unshifted one, which gives the same bound since L>=1.

## 2. Any nonnegative decision loss has the same comparison

Take ANY fixed joint prior (X,V,I), with no dynamical or velocity
moment assumption. Compare the nested observations

    Y_f=X+epsilon Z,
    Y_c=X+epsilon Z+delta G0.

For a nonnegative loss ell(I,V,A(y)) and any declared class of
measurable decision functions A, let R_f and R_c be its optimized
expected losses under the two observations. Evaluating a fine
candidate under the coarse observation and applying IPC-A1 BEFORE
optimizing gives

    R_c<=C L^nu R_f.                                  (IPC-A2)

Approximate minimizers suffice when the infimum is not attained.
No posterior is identified across the two laws. The SAME candidate
is simply evaluated under the two explicitly declared noise kernels.

In particular,

    B_f<=B_c<=C L^nu B_f.                             (IPC-A3)

The lower bound is the ordinary data-processing inequality because
Y_c is an independent garbling of Y_f. The upper bound is IPC-A2
with the fine optimal conditional mean of I. The same upper bound
applies to a fixed affine-feature regression class with its ordinary
nonnegative squared-error loss. It does not automatically apply to
a penalty whose definition itself changes with conditional moments.

An equivalent pointwise decoder check is

    1-s(p_delta*H_epsilon)(x)
       <=C L^nu[1-sH_epsilon(x)],       s in {-1,1}.

Here the posterior under the fine experiment is kept inside both
outer kernels. Positivity of 1-sr makes IPC-A1 directly applicable.

## 3. Consequence for the preceding physical coarsening estimates

For 0<=b<=1/4, L>=1, theta<=1 and beta=nu+1,

    L^nu b <= L^beta b^theta,
    L^nu b <= L^beta b sqrt(log(C/b))

when C is fixed sufficiently large. Thus IPC-A3 is stronger than
the positive-Brier conclusions IPC14 and GIC6, even before their
nonnegative time-face/collision terms C delta are added.

This does NOT invalidate the independently audited full physical
identities, their retained collision terms, or the convolve-first
bound for the ordinary temporal primitive. It changes their research
interpretation: passing from the signed physical face to only the
positive coarsened Brier risk has discarded all improvement beyond
ordinary statistical kernel moderation.

For the pure Student width family, SEE27's concavity in epsilon^nu
already identifies the same critical observation power. If R is that
nonnegative concave function of epsilon^nu, then for delta>=epsilon
its secant monotonicity gives R_delta<=L^nu R_epsilon. The compact-noise
comparison above is consistent with that inherited boundary scale.

## 4. The exponent nu is sharp without a new dynamical premise

At a genuine product birth let the two original colors have equal
mass and positions X=-1/4 and X=+1/4, respectively. Draw V independently
from the true fixed Gaussian eta, and use the actual conservative
constant-q Gaussian natural law afterward. The following calculation
concerns its BIRTH statistical experiment only.

For fine Student noise, a threshold classifier and the positive compact
core lower bound give

    c epsilon^nu<=B_f<=C epsilon^nu.                    (IPC-A4)

For the upper bound an error requires |epsilon Z|>=1/4. For the lower
bound integrate the harmonic mean of the two Student densities on a
fixed interval lying strictly between the two atoms; both densities
there are bounded above and below by fixed multiples of epsilon^nu.

Fix delta=1/2 and choose p0 strictly positive on (-1,1). The two shifted
p_delta densities overlap on a nonempty fixed interval. As epsilon
tends to zero, k_epsilon*p_delta converges uniformly to p_delta, so

    B_c>=c0>0

for all sufficiently small epsilon. Hence B_c/B_f is bounded below
by c L^nu. No smaller power of L can replace nu uniformly for arbitrary
actual product-birth priors. Both colors, their source weights, the
true receiver, and the full available physical law are explicit.

This is sharpness of an algebraic observation comparison at birth.
It is not a fixed-positive-age native counterexample or a refutation
of any statement using additional physical chronology.

The next mathematical obligation is therefore stricter than merely
paying the positive coarsened posterior: retain and control a signed
same-field current, obtain a genuine gain relative to L^nu using
native chronology, or exploit a different observed quantity.

Sources: IPC27 v1 5f2eb46d920a092f5d9260846bff22c8633a1249;
GIC27 v1 8635e73b7d4f4e8f0c626b628b958a6ca3e427e5; SEE27 v1
bba22b78d98bab5da37db48fb3fcd6a37c871b9a; GLG27 v1
6b1c9bd46e05b4bc651b473158e90b86c73b57b8. The frozen source versions
remain available; this addendum explicitly narrows the interpretation
of their positive-risk corollaries.
