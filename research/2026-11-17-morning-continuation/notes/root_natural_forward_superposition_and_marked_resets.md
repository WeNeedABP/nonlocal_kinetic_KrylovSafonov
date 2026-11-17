# Natural forward laws admit a marked reset realization

Date: 2026-11-17 UTC. Author: `/root`.
Identifier: **NRS27**, version 1.
Status: auxiliary theorem application and marked-path construction;
independent audit requested. The unrestricted Holder target is unresolved.

CWG27 retains a common forward row and a spacetime spatial color graph.
This note realizes those marginals by actual paths and identifies the
genuine constant receiver channel on those paths. It uses a published
superposition theorem with its growth condition checked below. It does
not infer a martingale problem by passing a merely Borel coefficient
through weak convergence, and does not assert a common Markov selection.

## 1. Exact input and conclusion

Fix a finite interval J=[t0,t1], a dimension D, 0<sigma<2, and

    g(v)=c <v>^(-D-sigma),    eta(v)=g(v)^2/integral g^2.

Let q(t,x,v,w) be Borel, increment-even, and between fixed positive
lambda and Lambda. Its full natural row is

    Q(t,x,v,w)=q(t,x,v,w)g(v+w)/g(v),
    nu(dw)=|w|^(-D-sigma)dw.                              (NRS1)

Suppose mu_i(t), i=0,1, are narrowly continuous finite positive phase
measures, with constant masses pi_i, whose sum has mass one. Each obeys
the conservative forward equation for

    A_t phi=v.grad_x phi+PV integral [phi(x,v+w)-phi(x,v)]Q nu(dw)

with the paired-increment PV convention. Suppose also that a Borel
theta(t,Px) takes values in {0,1} and

    integral_J mu_i(t){theta(t,Px)!=i} dt=0.              (NRS2)

There is an actual conservative cadlag law (X,V,I,U) on J such that:

* I is the original immutable color, P(I=i)=pi_i, and its colored phase
  marginals are exactly mu_i(t). The position is continuous and
  X_t-X_s=integral_s^t V_r dr.
* U takes values in {-1,1}. Its flips identify a genuine channel of the
  full physical velocity row, with compensator

      a_* dt eta(v')dv'                                  (NRS3)

  for the new velocity v'. The rate a_*>0 is structural. All remaining
  marks and the canonical natural drift are retained.
* The spatial color graph holds for almost every physical time on
  almost every path, and also at every flagged reset, almost surely.
* For every nonnegative Borel F,

      E sum_(flagged T in J) F(T,X_T,I,V_T)
       =a_* sum_i integral_J dt integral rho_i(t,dx)
                              integral eta(v')F(t,x,i,v')dv',         (NRS4)

  where rho_i is the spatial marginal of mu_i. Thus these actual reset
  births have the literal product receiver eta and retain their color.

The construction preserves the listed marginals and color. It does not
recover any original birth timestamp or hidden prelimit history that
CWG deliberately mixed out. The newly marked births are ordinary resets
inside the retained complete row, not replacements for a prelimit source.

## 2. Published input and its precise use

Roeckner--Xie--Zhang, *Superposition principle for non-local
Fokker--Planck--Kolmogorov operators*, Theorem 1.5, realizes a narrowly
continuous probability solution by a cadlag martingale solution under
their global growth condition (1.18). It permits Borel coefficients and
degenerate jump directions. The condition controls the small-jump second
moment divided by 1+|z|^2, the drift divided by 1+|z|, and the large-jump
integral of log(1+|jump|/(1+|z|)). Their Definition 1.1 specifies the weak
equation and its tail integrability. No uniqueness conclusion is used.

Primary source checked: https://bibos.math.uni-bielefeld.de/preprints/19-10-562.pdf
(Definitions 1.1 and 1.3, (1.18)--(1.19), Theorem 1.5).

The inherited stopped-superposition audits
`../../2026-10-28/audits/segregation_superposition_independent_audit.md`
(`0ec7a39d6a9de6f75d9b82eb016386ddb37fe167`) and
`segregation_superposition_projection_audit.md`
(`550e07ffcf0af5ca1d960b2d42e8bc218447e9eb`) were read before this
application. They already distinguish representation from no-segregation
and uniqueness. Here the input is a conservative time-dependent full
natural row; no resurrection or outer-domain exit identification is needed.

## 3. Full natural growth bounds

Use a fixed truncation radius ell=1/2 in phase jump space. The phase jump
is (0,w). In this convention the velocity drift is

    b_ell(t,x,v)=1/2 integral_(|w|<=ell)
             w q(t,x,v,w)[g(v+w)-g(v-w)]/g(v) nu(dw).       (NRS5)

Since the logarithmic derivatives of g are bounded and its ratios over
unit shifts are uniformly bounded above and below,

    |b_ell|<=C,    integral_(|w|<=ell)|w|^2 Q nu(dw)<=C.    (NRS6)

The full phase drift (v,b_ell) has at most linear growth. The paired
formula in NRS5 is essential; the transformed row itself is not even.

For the full tail, one has

    sup_(t,x,v) integral_(|w|>ell) Q nu(dw)<=C.             (NRS7)

For |v| bounded this follows directly from g(v)>c on that compact set.
For |v| large split at |w|=|v|/2. In the inner region g(v+w)/g(v)<=C.
In the outer region |w|^(-D-sigma)/g(v)<=C, so integrating g(v+w)
finishes the bound. No receiving velocities are discarded.

Write z=(x,v). The same split proves the required logarithmic growth:

    sup_(t,z) integral_(|w|>ell)
          log(1+|w|/(1+|z|)) Q(t,z,w) nu(dw)<=C.          (NRS8)

On the inner region the logarithm is bounded. On the outer region put
v'=v+w and use

    log(1+|w|/(1+|z|))<=log(2+|v'|),
    integral g(v')log(2+|v'|)dv'<infinity.

For bounded v the same integrable logarithmic tail applies. Consequently
the exact nonsymmetric version (1.19), not its symmetric shortcut, is
bounded. NRS6--8 verify (1.18) globally and also make the weak test
integrability automatic. No initial moment is required for this
representation step. Moment estimates used later remain separate inputs.

## 4. A visible reset channel, with the correct drift subtraction

The elementary bound

    g(v)g(v')|v'-v|^(D+sigma)<=C

follows from |v'-v|<=2<v><v'>. Therefore, after decreasing a structural
a_*>0 if necessary,

    Q(t,x,v,v'-v)|v'-v|^(-D-sigma)>=a_* eta(v')           (NRS9)

for every v'!=v. Subtract exactly this finite channel from the full row
and denote its nonnegative residual kernel by Q_res nu. A reset is
implemented by changing (v,u) to (v',-u), with v' drawn from eta. Its
flag jump has size two on the actual flag set, so it is outside ell.

In the ell-truncation convention the residual ordinary drift must be

    b_res=b_ell-a_* m_ell(v),
    m_ell(v)=integral_(|v'-v|<=ell)(v'-v)eta(v')dv'.       (NRS10)

The full flagged generator is thus transport, this residual drift, the
compensated residual jumps, and the UNCOMPENSATED finite reset generator

    a_* integral [Phi(x,v',-u)-Phi(x,v,u)]eta(v')dv'.      (NRS11)

For tests independent of u, NRS10 exactly cancels the compensation
removed with the reset channel, leaving A_t. Omitting NRS10 would change
the process. No negative or artificially even residual row is asserted.

To apply the external theorem in Euclidean space, extend the flag
destination off {-1,1} by kappa(u)=-1 for u>=0 and kappa(u)=1 for u<0.
Then |kappa(u)-u|>=1, so every reset remains outside ell, and its jump
magnitude is at most C(1+|(x,v,u)|+|v'|). Its logarithmic growth cost is
bounded by C+a_* integral eta(v')log(2+|v'|)dv'. The residual small-jump
moment is no greater than the original one, m_ell is bounded, and the
remaining growth bounds are NRS6--8. This verifies (1.18) for the flagged
operator as well.

For pi_i>0, the curve (mu_i(t)/pi_i) tensor fair_flag solves its forward
equation: averaging a flagged test over the two signs reduces the
identity to the original A_t equation. Apply superposition to that
curve, separately for the two colors, and mix with probabilities pi_i.
Zero-mass colors may simply be omitted. This preserves an immutable I
while giving the SAME state-only physical q under each color. If an
infinite time domain is desired in the theorem, set the entire flagged
operator to zero after t1 and hold its marginal fixed there; shift t0
to zero. This extension has no effect on J.

## 5. Characteristics and genuine receiver identities

The martingale problem identifies the local semimartingale
characteristics. The x-coordinate has drift v and neither jump nor
continuous martingale part, hence the stated kinetic path identity.
The flag can change only at NRS11 jumps. Marginals supported on {-1,1}
at all rational times and cadlag paths keep it on that closed set.
Its marked flip process consequently has compensator NRS3.

In particular its total count has deterministic intensity a_*. The
bounded-intensity exponential formula, or its probability generating
function, gives a Poisson count of parameter a_*|J| and finite moments
of every fixed order. This does not make future phase paths independent
of the pre-reset history. NRS4 is directly the marked compensator identity
for a predictable receiver test; it uses continuity of X and immutable I.
Nonnegative Borel tests follow by a monotone-class argument.

By NRS2 and the prescribed one-time marginals,

    E integral_J 1_{I!=theta(t,PX_t)}dt=0.

Hence the time graph holds almost surely. The same indicator evaluated
at a reset has expected sum a_* times that zero integral, proving the
graph at every reset. This is a direct compensator argument for a fixed
Borel graph, not transfer through weak path convergence. Since X does
not jump at a velocity reset, both its pre- and post-reset positions
give the same graph value.

One may disintegrate the reset-counted future law against the product
birth measure on the right of NRS4. For almost every such birth, its
conditional future is a martingale solution of the same physical row
and follows the same I graph for almost every later physical time.
For precision, enumerate resets, apply optional sampling to bounded
localized physical test martingales after each reset, multiply by
bounded tests of the reset time/state and subsequent past cylinder,
then sum. The finite expected count permits this sum. Disintegrate
using a countable determining family of tests and a monotone class.
This supplies the assertion without invoking a strong Markov property.

## 6. Exact use and remaining obstruction

NRS applies to the complete CWG27 v2 common forward equation and its
spatial graph, with the same fixed ambient dimension and color masses.
It closes the actual-path and marked-reset representation interface.
It makes fixed finite changes of the flagged reset intensity, and
fixed finite-band jump deletions, meaningful on an actual path law.
Their likelihood calculations still have to be written for the
particular change; no limiting Borel transfer is supplied for free.

The count-weighted descendant identities in RCD27 can now be applied to
this realization. Their shrinking-age density constants still diverge.
In particular a true product receiver at a reset is not automatically
dominated by the ordinary occupation at age zero, and its future law
need not be one common Markov transition function for all births.

The unresolved assertion is communication of the two positive colors
under these actual laws. No spatial occupation density, uniqueness,
Harnack estimate, classical target counterexample, or no-segregation
conclusion follows merely from this representation.

Fixed project window: 2026-11-17 08:04:46--18:04:46 UTC.
