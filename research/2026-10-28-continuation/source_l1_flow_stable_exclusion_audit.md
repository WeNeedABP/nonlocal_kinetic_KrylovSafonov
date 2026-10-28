# Independent audit of the local L1 marginal-flow exclusion

Date: 2026-10-28. Auditor: `/root/source_geometry/anomaly_audit`.

**Verdict: NO_GAP_FOUND** for LFS1.4 under the explicit hypotheses in the
corrected `source_l1_flow_stable_exclusion.md`, reviewed Git blob
`8aecec6a2640b3d47143107aab33ee3b41030c6e`.

The initial supplied blob
`3230973d1812eb1bcea23d3b24c46ddfb5096cdd` did not explicitly require X
to be adapted. I reported that omission because the parameter selected
at t0 must be F_t0-measurable, and X'=V with adapted V does not alone
ensure that property. The author added the explicit adaptedness premise.
This verdict certifies only the corrected statement's argument and
makes no claim for the old standalone statement.

Dependencies checked locally:

- LOF at blob `4dd8583d6b18e719702aaf0ba8de8ea893569570`;
- RLD at blob `b73a9df44e28a7ab6fe24439c0e070482d0aeb7b`.

The reconstruction below verifies the geometric, staying-event,
measurability, and compensation interfaces directly. It does not
establish the ordered-marginal hypothesis for an unrestricted failure
law and is not formal proof certification.

## 1. Only marginal domination enters the geometry

The actual tag-0 occupation is absolutely continuous on U. Pulling it
back by the coordinate homeomorphism T gives a measure with density
beta_0 against dt da: if E is a null Borel set in coordinate space,
the locally Lipschitz map T sends E to a physical null set, which
the tag-0 occupation cannot charge. Countable compact localization
justifies this for the locally Lipschitz map and locally finite
occupations.

The reference submeasure identity gives exactly

    T^(-1)_# [dt nu_t(dx)] = dt rho(a) da.

Because `nu_t<=mu_1(t)` for almost every t, the actual spatial label
equals one for dt nu_t-almost every point. It equals zero for the
actual tag-0 occupation. With
`chi_tilde(t,a)=chi(t,Phi(t,a))`, these facts become

    chi_tilde beta_0=0,       (1-chi_tilde)rho=0,

and therefore `beta_0 rho=0` almost everywhere. Fubini gives

    rho(Psi(t,X_t))=0

for almost every time in U along almost every tag-0 path. A finite
Borel representative of rho may be fixed; the pulled-back tag-0
absolute continuity makes this assertion independent of null-set
changes of that representative.

On a compact subinterval of any open path-time component inside U,
X is absolutely continuous because it is the primitive of the cadlag,
hence locally bounded, velocity. Joint local Lipschitz regularity of
Psi makes `Z_t=Psi(t,X_t)` absolutely continuous there. If Z crossed
an interval (a,b) of positive rho mass, the positive-Lebesgue-measure
set `{rho>0} intersect (a,b)` would be contained in the image of
`{t:rho(Z_t)>0}`, which is a null time set. Absolute continuity gives
Z the Lusin-N property and forbids this. Full support of rho therefore
forces Z to be constant on every such component.

This checks LFS2.2 simultaneously on the components by a countable
exhaustion with rational compact subintervals and continuity. Neither
a chain rule evaluating F'=rho along an exceptional curve nor a
product-density estimate is used. No reference paths are claimed to
follow Phi, and no evolution equation is restricted to nu_t or U.

## 2. A positive fixed staying event really follows

Suppose `integral_J mu_0(t,U_t)dt>0`. After a compact time exhaustion
if necessary, Fubini provides a deterministic s in J with

    P(I=0,(s,X_s) in U)>0.

The open slice U_s has a countable cover by smaller spatial intervals
whose closures fit in deterministic spacetime rectangles with compact
closure in U. Choose one such smaller interval K0, a larger interval
K containing K0 in its interior, and h_max>0 such that

    [s,s+h_max] times K is compactly contained in U,
    P(I=0,X_s in K0)>0.

For every continuous path in that event, there is a path-dependent
positive right neighborhood of s on which X remains in K. Choose
deterministic h_n decreasing to zero with h_n<=h_max. The union of

    E_n={I=0,X_s in K0, X_t in K for all t in [s,s+h_n]}

contains that positive-probability event, so some E_n has positive
probability. The events are measurable using path continuity and
countably many time evaluations. Set t0=s, t1=s+h_n, and E=E_n.

Subtracting the null exceptional set from Section 1 does not change
positivity. Since the whole closed path segment stays in U, it lies
in one open path-time component, and its coordinate is one constant:

    a=Psi(t0,X_t0),       X_t=Phi(t,a), t in [t0,t1], on E.

This constructs exactly the fixed deterministic interval and positive
event used in LFS3; there is no selection of a random interval for
the later compensation argument.

## 3. The parameter is known at t0 on the whole space

Define a on the whole probability space by

    a(omega)=Psi(t0,X_t0(omega)) if X_t0(omega) in U_t0,
    a(omega)=a_* otherwise,

where a_* is one fixed element of A. The slice U_t0 is open and Psi
is Borel. The corrected assumption that X is adapted therefore makes
a F_t0-measurable, with values in A everywhere. The equality to the
constant coordinate is needed only on E.

For every q in a fixed countable dense set G containing t0 and t1,
`Phi(q,a)` is consequently F_t0-measurable. The complete sample vector
is past-known before any test of membership in E. The proof never
conditions the original stochastic law on E.

## 4. Borel reconstruction without differentiability of Phi

Let D be the usual cadlag path space on [t0,t1] with its standard
Borel structure. The subset

    D_c={w:w(t1)=w(t1-)}

is Borel: the terminal left limit is the limit of evaluations at a
fixed sequence increasing to t1. Define

    R(x0,w)_q=x0+integral_(t0,q)w_r dr,       q in G.

Each coordinate is Borel, for example by deterministic Riemann sums
of the bounded cadlag path; hence R is Borel into the countable
product R^G. It is injective on R times D_c. Agreement on G gives
agreement of the continuous indefinite integrals everywhere, including
the initial value. For s<t1, the right difference quotient of that
integral converges to w_s by right continuity. The no-terminal-jump
condition then recovers w_t1 from the left limit. Thus no endpoint
degree of freedom remains.

I independently opened the primary source cited in RLD:
[Jesse Peterson, Notes on operator algebras, April 27, 2020](https://math.vanderbilt.edu/peters10/teaching/spring2020/OperatorAlgebras.pdf),
Theorem 3.9.11, printed page 61. It states the standard-Borel
Lusin--Souslin result needed here: an injective Borel map has Borel
image and a Borel inverse onto its image. Its hypotheses apply to R.

Apply that inverse to the F_t0-measurable vector `(Phi(q,a))_(q in G)`
when the vector lies in the Borel image. Project to the velocity
coordinate; use the zero cadlag path off the image. This defines an
F_t0-measurable D-valued random path W globally. It requires no
ordinary derivative of Phi at the sampled parameter and no knowledge
of E.

The actual jump compensator has no deterministic-time atom. Counting
jumps above 1/n and taking a countable union proves
`P(Delta V_t1!=0)=0`. Therefore almost surely the actual restriction
`V|_[t0,t1]` lies in D_c. On E its integrated samples are the prescribed
Phi samples, so injectivity gives `V=W` everywhere on [t0,t1].

## 5. Coincidence is impossible under the original compensator

Because the entire W path is F_t0-measurable,

    D_W(t)=1_{Delta W_t!=0},            t0<t<t1,

is measurable for `F_t0 tensor Borel((t0,t1))`. That sigma-field is
contained in the predictable sigma-field on the interval: its
generators are products of an F_t0 event and a deterministic time
interval after t0. The cadlag jump-evaluation map is Borel, and each
sample path of W has only countably many jumps.

For a fixed epsilon>0 the actual jump channel
`epsilon<|w|<1` has finite uniformly bounded rate. The compensation
identity applied to D_W gives

    E sum_(t0<t<t1) D_W(t)1_{epsilon<|Delta V_t|<1}
      =E integral_(t0,t1) D_W(t)
                  integral_(epsilon<|w|<1)K_t(w)dw dt
      =0.

The channel |w|>=1 also has finite rate by the stable upper bound.
Together with a countable sequence epsilon decreasing to zero, the
same calculation shows that V has no jump at any jump time of W,
almost surely. On the event of pathwise coincidence, this leaves V
with no jump in the open interval (t0,t1).

The stable lower bound excludes that no-jump event without any
independence or conditional-Poisson assumption. Let N_epsilon count
the fixed channel epsilon<|w|<1 after t0, with predictable rate
a_epsilon(t). Its rate is bounded below by

    c_epsilon=2lambda(epsilon^(-sigma)-1)/sigma.

The predictable survival indicator `1_{N_epsilon(t-)=0}` and the
compensator identity give an absolutely continuous survival probability
S_epsilon with

    S_epsilon'(t)
      =-E[1_{N_epsilon(t-)=0}a_epsilon(t)]
      <=-c_epsilon S_epsilon(t),     S_epsilon(t0)=1.

Thus the probability of no jump in that channel by t1 is at most
`exp(-c_epsilon(t1-t0))`. The probability of no jump of any size is
bounded by this for every epsilon; since c_epsilon tends to infinity,
it is zero. Hence the coincidence event, and therefore E, has zero
probability, contradicting Section 2.

All compensation and survival calculations use the original actual
law. Neither the staying event E nor the marginal submeasure nu_t is
used as a change of law. Velocity martingality, finite velocity
moments, and evenness of K are not needed for this local argument.

## 6. Exact conclusion and limit of certification

The contradiction proves that the tag-0 occupation gives U zero mass
under LFS1's stated marginal-coordinate, density, and jump-compensator
assumptions. If the tag-0 spatial law has full support at almost every
time, each nonempty open slice U_t has positive tag-0 mass; this
supplies the contradictory positive-occupation premise.

The argument does not construct a jointly locally bi-Lipschitz
coordinate representation or a positive reference marginal submeasure
for a general stable failure law. Nonatomic full support, ordinary
L1 densities, and Dini label uncertainty alone do not supply that
geometric premise in this audit. No conclusion about the unrestricted
Holder target is certified.
