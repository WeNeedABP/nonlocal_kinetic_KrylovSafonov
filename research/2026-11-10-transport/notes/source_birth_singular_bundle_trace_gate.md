# The source-birth bundle trace is a separate measurable-field obligation

Date: 2026-11-10 UTC. Author: `/root/repository_recovery`.
Abbreviation: BTT.
Status: **exact reduction and auxiliary trace countertests; no native
singular-part exclusion has been proved**.

Root proposed using right continuity after an actual reset to transfer
the ordinary occupation tangent bundle to the fresh receiving velocity.
The calculation below states the precise required trace. It also shows
why right continuity of V and count-weight absolute continuity do not,
by themselves, supply it. The full stable native law remains the intended
scope of any future positive theorem.

## 1. A bounded measurable normal test from the paid moment matrix

Use RMG1--4 for the actual FGT occupation

    M(dt,dx,dv)=m(dt,dx)rho_(t,x)(dv).

The unweighted moment matrix is normal, and at m-singular-almost every
z=(t,x) its conditional matrix

    A(z)=int (1,v) tensor (1,v)rho_z(dv)

has a nontrivial kernel. Choose a Borel carrier E of the singular part
m^s, with Lebesgue measure zero and m^ac(E)=0. On E choose a Borel unit
kernel vector n(z)=(a(z),b(z)); finite-dimensional spectral projection
and a first nonzero coordinate choice provide such a selection. Null
exceptional sets can be discarded. Define the bounded Borel function

    F(z,v)=1_E(z) |a(z)+b(z).v|^2/(1+|v|^2).        (BTT1)

It satisfies 0<=F<=1 and

    int F dM=0.                                    (BTT2)

This version uses only the already checked normal-matrix theorem.
One may formulate the same issue with the decomposability bundle,
but no additional endpoint theorem is assumed here.

Let the genuine constant reset have rate a_*>0 and receiver r_h.
The fixed matrix

    H=int [(1,v) tensor (1,v)]/(1+|v|^2) r_h(v)dv

is positive definite, because r_h is positive on all velocity balls.
Writing c_h for its smallest eigenvalue gives

    int r_h(v)F(z,v)dv >= c_h 1_E(z).                (BTT3)

Thus an actual source-birth test has the definite lower bound

    E sum_(S<=T, reset) F(S,X_S,V_S)
          =a_* int m(dz)int r_h(v)F(z,v)dv
          >=a_* c_h m^s((0,T)xR^d).                (BTT4)

The equality is the genuine receiver compensator. X is continuous at
the reset, so its spatial input is the ordinary incoming spatial base.
F is a deterministic Borel function constructed from the law; it is
legal in that nonnegative mark integral. No hypothetical path or
free-flight receiver is used.

## 2. All positive-age descendant occupations give the opposite value

For h>0, restrict births to S<=T-h and use their actual descendants.
Since every path has finitely many resets on the finite horizon,
Tonelli and BTT2 give

    E sum_(S<=T-h, reset) h^(-1)
         int_0^h F(S+u,X_(S+u),V_(S+u))du =0.       (BTT5)

Indeed this is an ordinary occupation integral multiplied by a finite
count weight. Its measure is absolutely continuous with respect to
the original occupation. No bound uniform in h is necessary for the
zero statement.

Consequently a source-age trace assertion identifying the limit of
BTT5 with BTT4 would eliminate the singular spatial occupation.
This is an exact sufficient interface. It is NOT implied by weak
short-age convergence: BTT1 is a changing, merely Borel normal-field
test on a singular carrier.

Right continuity gives V_(S+u)->V_S and X_(S+u)->X_S. It does not
give convergence of 1_E(S+u,X_(S+u)) or of n(S+u,X_(S+u)). Nor does
mere absolute continuity of every positive-age descendant occupation
give uniform integrability of their densities as h tends to zero.

## 3. SNC directly falsifies that abstract endpoint inference

The exact source read is
`../../2026-10-30-window/cutoff_source_equivalence_normal_current_countermodel.md`,
blob `863d8fbc9ef67d17ea20fec401d84488979db066`.
It has X'=V, a bounded deterministic acceleration, constant Poisson
Gaussian resets, finite normal moment divergences, and a positive
singular spatial occupation on x=0. At ordinary times on that line
its velocity is zero. Take

    F(t,x,v)=1_(x=0) v^2/(1+v^2).                   (BTT6)

Its ordinary occupation is zero. Its source-birth integral is strictly
positive because a reset at the line draws a full Gaussian velocity.
Immediately after such a birth the curve leaves the line; when the
bounded control returns it to the line, its velocity is again zero.
Thus every positive-age integral in BTT5 is zero, while BTT4 is
positive. V is right-continuous. Every descendant occupation has the
claimed count-weight domination. The born source base is even
equivalent to born occupation, including after earlier resets.

The incoming line bundle is one-dimensional; the nearby absolutely
continuous portion of occupation has a full bundle. The receiving
velocity is transverse at the birth point and enters that latter
portion. There is no contradiction with the normal-current theorem.
An endpoint lies in a current's boundary measure, not necessarily
in a part of that current's mass dominating the source base.

SNC is not a native full stable law and does not carry the desired
nontrivial native spatial bit. It is a counterexample to the claimed
general endpoint inference from continuity and domination alone.

The separate half-line process in SRC14--16 does carry an exact
nontrivial all-time spatial bit. Its no-reset components at x=-1 and
x=1 give the same trace failure at the first Gaussian reset, using
the analogue of BTT6 on those two lines. That process still violates
the native full stable and zero-drift assumptions. These examples
must not be promoted to counterexamples to the exact target.

## 4. Relation to the native information results

SRC's paid physical Brier source controls a particular posterior
refit. DLF's linear classical fidelity and logarithmic noisy trace
control the particular native binary label. Neither identifies the
literal source value of the unrelated normal-field test BTT1 with
its positive-age trace.

For comparison, the canonical future trace of an occupation function
equal to zero can also be zero at source receivers. That statement
does not identify it with the pointwise expression BTT1 evaluated
using the ordinary spatial normal at the birth base. The latter is
precisely the additional measurable-field trace demanded by BTT4.
Changing the receiving version silently would erase the lower bound.

The full stable channel and the original zero symmetric-truncation
drift might exclude this trace mismatch for the actual native law.
Any such argument must use them explicitly, for instance by proving
the BTT4--5 trace identity or an appropriate source-to-current mass
domination. No derivative of the Borel normal n or of the spatial
bit has been paid by the existing moment estimates.

This reduction is the next concrete test for the qualitative gate.
It leaves intact RMG's rank conclusion, SRC's physical source
cancellation, and the original unrestricted Holder problem.
