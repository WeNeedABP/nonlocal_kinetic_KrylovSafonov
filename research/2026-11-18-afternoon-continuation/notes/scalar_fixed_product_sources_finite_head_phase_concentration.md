# Fixed product sources do not restore uniform phase occupation estimates

**FSO30, version 1. 18 November 2026.**
Author: /root/repository_identity.
Status: proved finite-law source-scope extension; independent audit requested.

This extends PVO's varying-invariant-source obstruction to ONE FIXED
product source. The proof uses only finite-shell laws and one genuine
original reset channel. No infinite-law uniqueness, path-limit
identification, or glued Borel row is needed.

The conclusion concerns full (t,x,v) occupation. It does not refute a
spatial-only estimate, the synchronized native-field current, or the
authoritative classical Holder target.

## 1. Statement

Fix d=1, 0<sigma<2, and 0<lambda<Lambda. There is a sequence of
finite-shell original even rows q_N(v,w) in this ONE fixed interval
and a finite positive-time strip [H,2H] such that the following holds.

Choose ANY ONE velocity probability density g and ANY ONE compactly
supported spatial probability density h, independently of N. Start
every genuine kinetic law from the SAME product h(x)g(v), and keep
every original later jump. Then the full phase occupation measures

    eta_N(E)=E_N integral_H^(2H) 1_E(t,X_t,V_t)dt

admit no uniform absolute-continuity modulus with respect to
dt dx dv. In particular this holds when h and g are fixed smooth
compact probability densities, and when g is any one prescribed
Student probability density.

More precisely, there is a fixed bounded phase box K_x times K_v
and, for every epsilon>0, a measurable set E_epsilon in
(H,2H) times K_x times K_v with

    |E_epsilon|<=C epsilon,
    eta_N(E_epsilon)>=3H/4
                           for all N>=N(epsilon).          (1)

Every finite law has an L1 phase density. Those densities are not
uniformly integrable. For every p>1 their Lp norms on the same fixed
spacetime box tend to infinity; the local integrals of f_N log f_N
also tend to infinity.

The strip and box may depend on the fixed source and structural
tuple, but never on N or epsilon.

## 2. Exact inherited finite-shell input

Use the original singular-invariant frequency induction audited in
research/2026-10-28/AUDIT.md, section 6.2--6.3, blob
f86094a120c644f80c6bcbe84bd4f91f9aacf408. Its complete section was
read. Put

    P=2pi, a=(lambda+Lambda)/2, e=(Lambda-lambda)/2,

and take the inherited integer frequencies n_j with disjoint small
shells, all contained in |w|<P. The finite rows are

    q_N(v,w)=a+e sum_(j<=N)
                 1_(1/n_j<=|w|<2/n_j)cos(n_j v).           (2)

They are smooth in v, increment-even, and retain the full original
stable tail. Each has a literal finite-interlacing Feller law and
a smooth invariant circle probability mu_N. The inherited frequency
choice makes mu_N converge weakly, along the selected sequence,
to a probability mu carried by a Haar-null Borel set A.

These are exactly the finite rows used in PVO, blob
741a402823f80794aa585c59a676a1a902fc6923, read in full.
PVO starts from mu_N and explicitly leaves a fixed Student source
unclaimed. The next section removes that restriction.

## 3. One original reset gives a uniform circle coupling

Reserve the SAME finite real increment density for every N,

    J(w)=j0 1_(P<|w|<2P),
    0<j0<=lambda/[2(2P)^(1+sigma)],
    q=integral J(w)dw=2P j0>0.                            (3)

It lies below the original density q_N(v,w)|w|^(-1-sigma).
Subtracting it leaves a positive even residual kernel. Since N is
finite, this residual and an independent rate-q marked Poisson
channel construct the original law exactly.

Modulo P, a J mark sends the incoming velocity to Haar probability,
independently of the incoming phase. The positive and negative real
annuli each have length P and constant density, so their reduction
modulo P is uniform. No actual real jump is replaced or truncated.

Take two circle laws of the SAME q_N, with arbitrary initial
probabilities. Use a common rate-q reset clock. Before its first
event their residual paths may be independent. At that event choose
one common Haar receiving phase; conditional on either incoming
real velocity one can choose the appropriate real J increment with
its correct original distribution. Afterward use common residual
drivers and common finite proposal uniforms. Periodicity of q_N
makes the two circle paths identical thereafter.

Thus, with total variation convention
d_TV(mu,nu)=sup_E |mu(E)-nu(E)|,

    d_TV(P_N(t)rho_0,P_N(t)rho_1)<=exp(-qt).               (4)

The coupling uses the SAME finite Markov generator for the two
inputs. It makes no analogous claim for different rows or for a
glued nonunique limiting generator.

Taking rho_1=mu_N, which is invariant, gives

    d_TV(Law(V_t^N mod P),mu_N)<=exp(-qt)                  (5)

for EVERY initial velocity probability, including the fixed g.
The constant is independent of N, of that starting probability,
and of any derivative of the finite coefficient.

## 4. Transfer invariant concentration to the fixed source

Choose

    H>=q^(-1)log 16.

For every epsilon>0 choose a circle open set O_epsilon containing
A with circle Lebesgue measure below epsilon. Then mu(O_epsilon)=1,
and weak convergence gives

    mu_N(O_epsilon)>=15/16       for N>=N(epsilon).

Combining this with (5), for EVERY t in [H,2H],

    P_N(V_t^N mod P in O_epsilon)>=7/8.                    (6)

This is the step missing from the varying-source argument: the
source g has remained fixed, while the genuine reset channel
erases its circle dependence at a rate uniform over all finite
heads. There is no assumption that the real velocity distribution
itself has become stationary.

## 5. Full physical localization with true tails

Because g is one fixed probability, choose R_0 so that
P(|V_0|>R_0)<=1/16. The original even stable maximal estimate gives,
conditionally on every initial velocity,

    P(sup_(t<=2H)|V_t^N-V_0|>R)<=C H R^(-sigma),

uniformly in N. Choose one finite R so its right side is at most
1/16. With K_v=[-R_0-R,R_0+R], the entire velocity path remains
in K_v with probability at least 7/8.

Let h be supported in [-R_x0,R_x0] and set

    K_x=[-R_x0-2H(R_0+R), R_x0+2H(R_0+R)].

On the same event X_t=X_0+integral_0^t V_s ds remains in K_x.
The argument uses actual large-jump probabilities and the compensated
small-jump square estimate; it needs no large-jump first moment.
In particular sigma<=1 is included.

Define

    E_epsilon=(H,2H) times K_x times
                   [K_v intersect (O_epsilon+P Z)].       (7)

By (6) and the compact-path event, at every H<=t<=2H the probability
of membership in the indicated phase section is at least

    7/8+7/8-1=3/4.

Integrating time proves the second assertion of (1). The fixed K_v
meets only finitely many periods, so

    |E_epsilon|<=H |K_x| C_(K_v,P) epsilon,

which proves the first. No limit of path laws is used.

## 6. Density, Lp, and entropy consequences

For each fixed N, the perturbation away from the constant stable
kinetic generator has finite physical mark intensity. Its forward
gain-minus-loss operator is bounded on L1(dt-independent phase
space): after changing receiver variables, the gain and loss norms
are bounded by the finite retained mark rate. The constant kinetic
stable semigroup maps the initial L1 product density to an L1
density. Bounded-perturbation Duhamel iteration gives an L1 phase
density at every later time, agreeing with the positive actual
Markov law. Denote its spacetime density by f_N.

Equation (1) implies failure of uniform integrability even on the
one fixed box

    K=(H,2H) times K_x times K_v.

For 1<p<=infinity, Holder's inequality on E_epsilon gives

    ||f_N||_(Lp(K))
       >=(3H/4)|E_epsilon|^(-(1-1/p)),
                       N>=N(epsilon).                   (8)

Thus the norms tend to infinity as N increases.

For entropy, Jensen on E_epsilon and the bound z log z>=-1/e
on the rest of the fixed box yield, once epsilon is small,

    integral_K f_N log f_N
      >=(3H/4)log[(3H/4)/|E_epsilon|]-|K|/e.              (9)

The function m log(m/|E|) is increasing for m>=3H/4 when |E|
is sufficiently small, justifying the displayed fixed lower mass.
Hence these local entropy integrals also tend to infinity.
This is a concrete obstruction to a uniform full-phase entropy
estimate under the original stable row bounds and one fixed
smooth or Student product source.

## 7. Scope and elementary extensions

The same fixed-source conclusion holds for a finite positive
absolutely continuous mixture of birth times, provided the
observation strip is later than every birth by at least H.
Apply (5) conditionally to each birth and use one uniform physical
tail localization over the resulting bounded age interval.
No birth-time independence from the later actual row is imposed
beyond the stated autonomous q_N construction.

A fixed kinetic scaling places the old-time strip in any prescribed
positive macroscopic time range while preserving the ellipticity
tuple. The initial product source changes only by that one fixed
linear scaling, never with N.

The source remains an ordinary positive product law. No immutable
opposite tags, synchronized classical field, tiny native curvature
budget, or sharp alpha normalization is asserted. Thus this result
cannot be substituted for a counterexample to the target or to its
special actual-law communication criterion.

The obstruction includes velocity. Position-only estimates for
this position-independent coefficient class are compatible with
everything above and are established elsewhere in the repository.

## 8. Provenance

- Inherited finite invariant cascade:
  f86094a120c644f80c6bcbe84bd4f91f9aacf408, section 6.2--6.3.
- Inherited real-line finite construction and literal J reset:
  RLO, 26b7c0f7d7e7a2b22dad4939a4993b34905bcac7, sections 1--3.
- Earlier varying-source obstruction:
  PVO, 741a402823f80794aa585c59a676a1a902fc6923.
- Related ULS30 v2 diagonal and fixed-source weak-limit argument:
  d02f9fa2e48a7d9d35b7ef00b00b8983c0707691.

The new finite-law deduction is (4)--(9) with one fixed source.
The invariant cascade and original reset mechanism are inherited.
No additional theorem about the unrestricted classical target is
claimed.
