# Fixed product sources do not restore uniform phase occupation estimates

**FSO30, version 2. 18 November 2026.**
Author: /root/repository_identity.
Status: recovered fixed-source obstruction, with a complete alternate finite-law proof. **The fixed smooth product-source conclusion is inherited, not a new theorem-scope advance.**

After v1, an exact earlier source was recovered and read in full:
\`research/legacy-root/notes/2026-10-25b/fixed_initial_forward_concentration_20261025b.md\`,
blob \`250b9711a583fab99f4065d3afe7f30d28383f69\` (FIC), with its complete independent audit \`6f3ca9fb2e57304a8727089826278aefba567c02\`. FIC already proves nonuniform integrability, every \(L^p\) blowup for \(p>1\), and entropy blowup from one fixed smooth compact product seed, even for killed laws and at every time of any prescribed window bounded away from zero. It uses the same uniform original Haar-reset mechanism. Section 8 below records the precise overlap and the minor tight-source extension.

The proof below is preserved as a direct long-window reconstruction using the nested finite heads and a singular invariant limit. It uses only finite-shell laws and one genuine original reset channel. No infinite-law uniqueness, path-limit identification, or glued Borel row is needed. PVO's narrower source statement was not the full inherited repository scope.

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
unclaimed. That limitation belongs to PVO alone: the earlier FIC already
establishes the fixed smooth-source obstruction through the reset
argument reconstructed next.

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

This is the same reset-transfer step already proved in FIC: the
source g remains fixed, while the genuine reset channel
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

### Exact FIC overlap and corrected status

FIC, blob \`250b9711a583fab99f4065d3afe7f30d28383f69\`, was read completely, together with its audit \`6f3ca9fb2e57304a8727089826278aefba567c02\`. Its FIC1 proves the same total-variation reset contraction for arbitrary initial laws. FIC2 uses one fixed microscopic acceleration to reach the invariant concentration at every time in any prescribed strip \([\tau,T]\), \(\tau>0\). FIC3 localizes the real velocity with the original stable maximal estimate and derives non-UI, \(L^p\), and entropy consequences from the same fixed smooth seed. FIC4 adds the literal kinetic position and a fixed bounded killing domain, retaining the same fixed smooth product source.

Accordingly, the smooth compact-source conclusion of Sections 1--6 is already contained in FIC, which is stronger in its explicit killed-law and prescribed-window statements. The present long-window proof does not enlarge that conclusion. Its use of one nested invariant sequence and open neighborhoods of its limiting carrier is an alternate organization of the inherited mechanism.

The extension here to any one fixed velocity density, including a Student density, uses only tightness of that one initial probability in Section 5. FIC's reset estimate already applies to arbitrary initial laws; replacing its initial support bound by this fixed tightness cutoff gives the same extension immediately. It is a minor explicit scope extension, not a new concentration mechanism or a new obstruction to the target.

FIC itself records an even earlier fixed bounded box-seed, time-averaged obstruction in \`finite_time_nonconcentration.md\`, blob \`1adc77b7c3f27f9bce7f4ffe81a709b7b60e4b2d\`. That additional citation is reported as FIC's provenance; it is not needed for the fully read FIC comparison above.

Version 1 is preserved as blob
\`64832f877725ca236158dff937b1e61f4cdfd281\`.
Its new root reconstruction, blob
\`5c490473f2b79ad1d9f34b3d7fe4085cc72c0cfe\`,
audits the mathematics of the finite-law deduction. Version 2 corrects the novelty claim after the older exact FIC theorem and audit were recovered. The proof and quantifiers in Sections 1--7 are unchanged.

No additional theorem about the unrestricted classical target is claimed.
