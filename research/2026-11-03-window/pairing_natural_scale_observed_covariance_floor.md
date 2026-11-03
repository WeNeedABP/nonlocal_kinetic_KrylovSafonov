# Natural-scale averaged observed covariance in every order and dimension

Date: 2026-11-03. Author: /root/intrinsic_pairing.
Status: new actual-law quantitative theorem; independent audit requested.
Root proposed applying BGS to a copied posterior. Communication supplied
the exact posterior variance-comparability identity and the predictable
focal-center localization. The directional augmentation and proof below
retain every original future.

This is an AVERAGED covariance bound, with a conditional renewal version.
It is not a pointwise-in-output lower bound, an exact-position conditional
density theorem, or a solution of the unrestricted Holder target.

## NPF1. Actual law, observation and statement

Use the actual conservative full-row law BGS1 in dimension \(d\), order
\(0<\sigma<2\). Thus \(X'=V\), the actual velocity is pure jump with
zero symmetric-truncation drift, and its full predictable row is even
and stable-comparable. Complete history dependence is allowed.

Let \(k\) be a strictly positive \(C^1\) probability density on
\(\mathbb R^d\) satisfying
\[
 |\nabla k(z)|\le A k(z),\qquad z\in\mathbb R^d.       \tag{NPF1}
\]
For \(\ell>0\), put \(k_\ell(z)=\ell^{-d}k(z/\ell)\).
Let \(N_\ell\) have that density and be independent of the ENTIRE
original physical path. At a fixed terminal time \(T>0\), observe
\[
 Q=X_T+N_\ell.
\]
For \(R>0\), let \(F_R:\mathbb R^d\to\mathbb R^d\) be a bounded Borel
readout equal to the identity on \(\{|v|\le R\}\). Radial clipping
\(F_R(v)=v\min(1,R/|v|)\) is the principal example. Assume the actual
ordinary tail payment
\[
 P(|V_T|>R)\le1/8.                                  \tag{NPF2}
\]
Write \(W=F_R(V_T)\),
\[
 \rho(y)=E k_\ell(y-X_T),\quad
 m(y)=E[W\mid Q=y],\quad
 \Sigma(y)=\operatorname{Cov}(W\mid Q=y).
\]

There are \(c_0,c_1>0\), depending only on
\(d,\sigma,\lambda,\Lambda,A\), such that, whenever
\[
 0<\ell\le1,\qquad
 \delta=c_0\ell^{\sigma/(1+\sigma)}\le T,             \tag{NPF3}
\]
one has the matrix inequality
\[
 \boxed{\quad
 \int_{\mathbb R^d}\rho(y)\Sigma(y)\,dy
       \ \ge\ c_1\ell^{\,2/(1+\sigma)} I_d .
       \quad}                                      \tag{NPF4}
\]
The lower constant does not depend on \(R\) or on the amplitude of
the bounded readout once NPF2 and its identity-on-the-ball property
are satisfied. These premises are material; arbitrary constant
readouts are not covered.

The scalar trace consequence is
\[
 E|W-E[W\mid Q]|^2\ge d\,c_1\ell^{2/(1+\sigma)}.
\]
If \(E|V_T|^2<\infty\), the same matrix conclusion holds directly
for \(W=V_T\), without the clipping tail premise. This unbounded
finite-second-moment variant is justified in NPF6, not by assuming
a matrix ordering under radial clipping.

## NPF2. Exact posterior derivative and comparability identities

Fix a deterministic unit vector \(e\), and write
\[
 B=e\cdot W,\quad
 g(y)=E[B\mid Q=y],\quad
 s^2(y)=\operatorname{Var}(B\mid Q=y),\quad
 \eta=E s^2(Q)=E|B-g(Q)|^2.                          \tag{NPF5}
\]
For the conditional law given \(Q=y\), write \(E_y\), and put
\[
 a_y(X)=\nabla\log k_\ell(y-X),\qquad |a_y|\le A/\ell.
\]
Differentiation of the same numerator and denominator gives
\[
 \nabla g(y)=E_y[(B-g(y))a_y],                       \tag{NPF6}
\]
hence
\[
 |\nabla g(y)|\le (A/\ell)s(y).
\]
Differentiating the centered second moment, its mean-derivative term
vanishes because \(E_y(B-g)=0\). Therefore
\[
 \nabla s^2(y)
   =E_y[(B-g(y))^2(a_y-E_y a_y)],
 \qquad
 |\nabla s^2(y)|\le (2A/\ell)s^2(y).                \tag{NPF7}
\]
Equivalently, along a segment,
\[
 s^2(y)\le
       \exp(2A|y-z|/\ell)\,s^2(z).                 \tag{NPF8}
\]
This inequality remains valid when the variance is zero: use the
nonnegative differential inequality or compare posterior densities,
rather than divide by zero. No positive lower bound on \(\rho\)
or on \(s^2\) is needed.

The bounded readout permits all differentiations by domination.
A positive integrable density with a bounded logarithmic gradient
is itself bounded: a large value would give a comparable value
on a fixed-radius ball and contradict its unit integral. Thus the
usual convolution differentiations are also directly legitimate.

## NPF3. A graph chosen from the actual incoming history

Set \(S=T-\delta\), and enlarge the original filtration initially by
the independent noise \(N_\ell\). Independence from the ENTIRE
physical path preserves the original predictable row and martingale
characteristics. In this enlarged left history the focal center
\[
 C=X_S+\delta V_S+N_\ell                             \tag{NPF9}
\]
is known.

The actual kinetic remainder and velocity maximal estimate give
\[
 P(|Q-C|>\ell)
 \le C\delta^{1+\sigma}\ell^{-\sigma}
 =C c_0^{1+\sigma},                                \tag{NPF10}
\]
and, for \(M\ge1\),
\[
 P(|V_T-V_S|>M\delta^{1/\sigma})\le C M^{-\sigma}.
                                                               \tag{NPF11}
\]
Indeed \(|Q-C|\le\delta\sup_{S\le t\le T}|V_t-V_S|\).
Both bounds are conditional on the left original history as well;
the independent noise cancels from their events. No initial
velocity or position moment enters.

Choose a small number \(\epsilon>0\) later, and let
\[
 H=\{s(C)\le e^A\epsilon\}.
\]
This is measurable from the enlarged left history. On \(H\), NPF8
implies
\[
 \sup_{y\in B(C,\ell)}s(y)\le e^{2A}\epsilon.
\]
By NPF6, \(g\) restricted to this convex ball is Lipschitz with
constant
\[
 L_* = A e^{2A}\epsilon/\ell.                        \tag{NPF12}
\]

Let \(P_C\) denote Euclidean metric projection onto the closed ball
\(\overline B(C,\ell)\). It is 1-Lipschitz and jointly continuous
in its center and argument. Define the scalar global extension
\[
 h_C(y)=
 \begin{cases}
  g(P_C(y)),&\text{on }H,\\
  0,&\text{on }H^c .
 \end{cases}                                       \tag{NPF13}
\]
For every realized left history, it is globally \(L_*\)-Lipschitz,
and it agrees with \(g\) on that ball when \(H\) holds.
This explicit radial projection avoids a nonmeasurable selection
of Lipschitz extensions.

The full vector terminal graph used below is
\[
 G_S(x)
   =e\,h_C(x+N_\ell)+(I-e\otimes e)V_S.              \tag{NPF14}
\]
It is fixed by the enlarged left history and has the same
deterministic Lipschitz bound \(L_*\). The transverse part freezes
the ACTUAL incoming velocity. It is not the terminal transverse
posterior and is not chosen after seeing the future.

## NPF4. Directional straightening pays the transverse residual

Apply BGS's exact backward Burgers/matrix construction to \(G_S\)
on \([S,T]\), provided \(\delta L_*\le1/4\). Since \(G_S\) is only
Lipschitz, one may use smooth mollifications with the same bound
and pass their terminal approximation errors to zero exactly as
in BGS4. Equivalently the estimates below can first be read for
those smooth approximations.

Write the terminal residual as
\[
 E_T=V_T-G_S(X_T).
\]
The transformed scalar direction is \(e\cdot Z_T\), where
\(Z=A[V-b(t,X)]\) has the actual uniformly comparable stable row.
Besides BGS's uniform singular-value bounds, its ODE gives
\[
 \|A_T-I\|
 \le 2\delta L_* e^{2\delta L_*}
 \le C\delta L_* .                                 \tag{NPF15}
\]

Consider the intersection of the following five genuine events:
\[
 \begin{split}
 &|V_T|\le R,\qquad |Q-C|\le\ell,\\
 &|V_T-V_S|\le M\delta^{1/\sigma},\\
 &s(Q)\le\epsilon,\qquad |B-g(Q)|\le\epsilon .
 \end{split}                                       \tag{NPF16}
\]
On this event NPF8 gives \(H\). Thus \(h_C(Q)=g(Q)\),
and the original-velocity component satisfies
\[
 |e\cdot E_T|=|e\cdot V_T-g(Q)|\le\epsilon .
\]
Here NPF2's clipping event is used: \(B=e\cdot V_T\) on
\(\{|V_T|\le R\}\). Meanwhile
\[
 |(I-e\otimes e)E_T|
 =|(I-e\otimes e)(V_T-V_S)|
 \le M\delta^{1/\sigma}.
\]
Consequently
\[
 |e\cdot Z_T|
 \le\epsilon+
       C\delta L_*(\epsilon+M\delta^{1/\sigma}).     \tag{NPF17}
\]
The transverse error has not been discarded. It is precisely why
freezing the transverse incoming velocity is lawful only with
the actual maximal estimate.

Set
\[
 \epsilon=a\,\delta^{1/\sigma},\qquad 0<a\le1.
\]
Using NPF3 and NPF12,
\[
 \delta L_*
 =A e^{2A} a\,c_0^{\,1+1/\sigma},
\]
and
\[
 \delta L_* M\delta^{1/\sigma}
 =A e^{2A} M c_0^{\,1+1/\sigma}\epsilon.             \tag{NPF18}
\]
Choose \(M\) first, large enough that NPF11 is at most \(1/16\).
Choose \(c_0\) next, small enough that NPF10 is at most \(1/16\),
\(\delta\le1/8\) for \(\ell\le1\), \(\delta L_*\le1/8\) for \(a\le1\),
and the right side of NPF17 is at most \(3\epsilon\).
All these choices are structural and independent of the posterior.

The exact scalar transformed-row PTC theorem, conditional on the
enlarged left history, now gives
\[
 P(\text{NPF16})
 \le P\{|e\cdot Z_T|\le3\epsilon,\ H\}
 \le C(3a)^\beta .                                  \tag{NPF19}
\]
For a merely Lipschitz graph, take the mollified terminal event
with an arbitrarily small extra radius and then pass to the limit;
no limit of independently chosen matrices is needed.
Finally choose \(a>0\) structurally small so that NPF19 is at most
\(1/4\).

## NPF5. The two posterior error events force a risk lower bound

By NPF2, NPF10--11 and Markov's inequality applied to the TWO
posterior quantities in NPF5,
\[
 P(\text{NPF16})
 \ge 1-\tfrac18-\tfrac1{16}-\tfrac1{16}
               -\frac{\eta}{\epsilon^2}
               -\frac{\eta}{\epsilon^2}
 =\tfrac34-\frac{2\eta}{\epsilon^2}.                \tag{NPF20}
\]
Together with NPF19 this yields
\[
 \eta\ge\epsilon^2/4
 =\frac{a^2c_0^{2/\sigma}}4\ell^{2/(1+\sigma)}.
                                                               \tag{NPF21}
\]
The proof used a fixed unit direction \(e\), but every constant is
uniform in \(e\). Since
\(\eta=e^T[\int\rho\Sigma]e\), this is exactly NPF4.

The actual estimate is therefore a matrix lower bound after
integration in the copied output. It is not obtained by proving
only a trace bound and then asserting isotropy of an arbitrary
original law.

## NPF6. Variants that keep their exact hypotheses

### Finite second moment without clipping

If \(E|V_T|^2<\infty\), use \(B=e\cdot V_T\) directly.
All posterior differentiations still hold: the bounded kernel
and its relative derivative bound dominate the first and second
moment numerators. There is no clipping error in NPF16--20,
so the same proof gives NPF4 for the ordinary velocity covariance.
No matrix inequality between a radially clipped covariance and
the original covariance is assumed.

### Conditional fresh renewal

Let \(S_0\) be an actual bounded stopping history and let an interval
\([S_0,S_0+h]\) be available. Take spatial copy scale
\(\ell=h^{1+1/\sigma}\) for sufficiently small \(h\).
Condition on \(\mathcal F_{S_0}\) and subtract the known Galilean
motion:
\[
 \widetilde X_u=X_{S_0+u}-X_{S_0}-uV_{S_0},\qquad
 \widetilde V_u=V_{S_0+u}-V_{S_0}.
\]
The same actual row hypotheses hold. Choose a structural \(B_0\)
large enough that the conditional maximal estimate gives
\[
 P(|\widetilde V_h|>B_0h^{1/\sigma}
          \mid\mathcal F_{S_0})\le1/8.
\]
Let \(W_h\) be radial clipping of \(\widetilde V_h\) at radius
\(B_0h^{1/\sigma}\), and observe
\(Q_h=X_{S_0+h}+N_\ell\).
Applying NPF4 under that conditional original law gives
\[
 E\!\left[
   \operatorname{Cov}(W_h\mid Q_h,\mathcal F_{S_0})
       \,\middle|\,\mathcal F_{S_0}\right]
       \ge c h^{2/\sigma}I_d
 \quad\text{almost surely}.                         \tag{NPF22}
\]
Its internal straightening interval has length \(c_0h\), so it is
available inside the actual interval of length \(h\).
All conditional posterior functions are fixed by the incoming
conditional law before the auxiliary observation noise is revealed.
They are not chosen from a realized future label.

This is a temporal renewal statement, not merely a static
covariance coercivity assertion. It remains valid after a genuine
source POSThistory whose subsequent physical dynamics have the
original row. It is not automatically valid after conditioning on
a future source event or changing the future physical law.

### Small-mark lower floor and bounded jumps

Use SBG's actual small-floor hypotheses instead of a global lower
floor. Complete only the exactly transformed semimartingale by
its independent finite stable tail, as in SBG3. Restrict \(\ell\)
so that the internal \(\delta=c_0\ell^{\sigma/(1+\sigma)}\) also
obeys \(\delta\le(1+q)^{-1}\), where \(q\) is SBG's fixed completion
rate. The conditional PTC cost is then at most the same fixed
factor \(e\); reduce \(a\) if necessary.

Every other step uses the unchanged physical law and its stable
upper maximal estimate. Thus NPF4 and NPF22 also hold for the
inherited bounded-jump model, at sufficiently small scales
depending on its fixed lower-floor radius.

### Observation examples and EWR scale

The normalized Student kernel
\(k(z)=c_{d,p}(1+|z|^2)^{-(d+p)/2}\), \(p>0\), has bounded score
directly. The exact isotropic stable spatial copy also satisfies
NPF1 by the independently checked relative derivative bound in
ACS2. No original-law density theorem is used.

For EWR's reflected stable kinetic copy, ACS4--5 give
\[
 \ell_\tau=C_{\rm copy}\tau^{1+1/\sigma}.
\]
Therefore NPF4 reads
\[
 \int\rho_\tau\Sigma_\tau\ge
       c_{\rm copy}\tau^{2/\sigma}I_d              \tag{NPF23}
\]
while its internal actual physical interval is of order \(\tau\).
The physical terminal time \(T\), copy horizon \(\tau\), and
internal original interval \(\delta\) are distinct parameters.

## NPF7. Relation to inherited coercivity and the remaining gate

The complete inherited NVC source was read:
../2026-10-28-window/natural_scale_weighted_covariance_coercivity.md,
b64896b6faf6a2e5044ddf9d4c87f6c232829aae.
NVC proves a STRONGER pointwise-in-output weighted covariance lower
bound of natural order \(\ell^{2/(1+\sigma)}\), but in dimension one,
\(1<\sigma<2\), with a particular heavy-tailed observation whose
tail exponent lies between \(1\) and \(\sigma\).
Its conditional parent-to-child production is preserved there.

NPF does not reclassify that inherited result as new. The new
scope is an integrated matrix bound in EVERY dimension and EVERY
\(0<\sigma<2\), for any independent positive bounded-score spatial
observation, with an explicit clipped-tail payment and the
conditional fresh-renewal form NPF22. It does not provide NVC's
pointwise weighted matrix or its relative weighted source bound.

NVC7 also records SOC's warning: averaged power coercivity and
bounded current sources alone do not force communication.
The present original-row renewal proof adds a genuine conditional
input, but no signed EWR upper bound, common-coefficient current
identification, or birth-to-horizontal trace has yet been derived
from it. In particular the lower bound tends to zero as the copy
scale tends to zero; it does not by itself exclude an arbitrary
Borel exact-position graph.

The law here is conservative. Applying it to a stopped or selected
population requires preserving its actual future row and paying
its true boundary/selection changes. No source or death face is
silently dropped by an averaged observation theorem.

## Exact dependencies

- BGS: pairing_burgers_straightening_graph_tubes.md,
  a935b84da29d86a1e3d7c55344cef92f1fe33aad;
  independent audits root_audit_burgers_graph_tubes.md,
  26827d4dc011d7ba326be72087a82ec24407afee, and
  communication_audit_burgers_graph_tubes.md,
  1c654667c113c3419eb612ed82a242623f896319.
- PTC: ../2026-10-28-continuation/source_power_terminal_projection_concentration.md,
  b2e48bd3e2adf15c23fc469d1f9b6860b004ccca, especially its
  actual conditional maximal and scalar concentration statements.
- SBG: communication_small_floor_burgers_graph_tubes.md,
  0bd2280dd819daf034483a513641f8f91fe6c024, with its
  required Holder-scope companion8ca8aa822c4a52996c8dd7b7f9edd231b0f4fec4;
  independent audit pairing_audit_small_floor_graph_tubes.md,
  24ac6ea0a75ae8f2fcb5659db9c0fe6f941baaf3.
- ACS: alternative_audit_age_entropy_and_stable_copy_extension.md,
  4d432485ec57590189b82210ab8779f74d39a987, relative stable-copy
  score and exact spatial-copy scale.
- NVC: b64896b6faf6a2e5044ddf9d4c87f6c232829aae, read in full.

The posterior derivative identities, incoming-center localization,
directional frozen-transverse augmentation, and all-order/all-dimension
averaged renewal estimate are the new derivation recorded here.
