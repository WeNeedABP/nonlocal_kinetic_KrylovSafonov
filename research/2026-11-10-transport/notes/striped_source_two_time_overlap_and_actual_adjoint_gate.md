# A striped-source two-time overlap test and the remaining actual adjoint gate

Date: 2026-11-10 UTC. Author: /root/repository_recovery.
Abbreviation: **SOT**.
Status: auxiliary reference calculation and exact conditional native
criterion. No extension-independent native overlap theorem is claimed.

This follows RFA's replicated array rather than the earlier single
concentrated block. It answers a narrower, executable question: what
would rule out EVERY future field extension of that array, and which
comparison is still missing? The reference calculation below retains
all later homogeneous stable jumps. Its reference kernel is never
substituted for the actual rough-row source continuation.

## 1. Exact inputs and conventions

The RFA source is
`replicated_frostman_array_and_full_signed_current.md`,
blob `3da73618f27b9ac7c6d38ca000e4152c2ed4ce65`, with independent
root audit `30cadd9543b9e09b9a4bb8c340e0f6a0e811bf28`.
We use only its explicit initial phase law, not a positive-age
realizability assertion.

Write
\[
 \delta=\tau^2,\quad
 \omega=N_\tau m_\tau\asymp[\log(e/\tau)]^{-1},\quad
 \gamma_i=\int\rho_i(z)\,dz>0,\qquad \gamma_0+\gamma_1=1.
 \tag{SOT1}
\]
The fixed smooth compact profiles \(\rho_i\), the velocity density
\(\zeta\), and periodic masks \(\chi_i\) are those of RFA.
All constants below may depend on these FIXED choices. They do not
depend on \(\alpha,\tau,N_\tau\).

For finite signed measures, \(\|\cdot\|_{\rm TV}\) denotes the mass
of the total variation measure. Thus densities use the full L1 norm.
For positive measures \(\mu,\nu\), \(\mu\wedge\nu\) is their common
part, defined against \(\mu+\nu\).

The native consequence uses CWF, exact source
`41e902b8db9f8a77f6255e2abbb16c97e4156c9e`, audit
`c069203ce56402fc11bf375d545d49fe03fa2772\), and the actual
natural law GSR, source
`3e8d0d10144da0b1b380ba4f0c4e7e58f1cf2cf4`.
It keeps CWF's true exits, observed birth coordinates and prescribed
fixed-alpha then classical-prelimit order.

## 2. The actual initial spatial array has an explicit oscillatory form

Let \(m_i^0\) be the spatial marginal of RFA's ACTIVE color-i
subpopulation, so its mass is \(\gamma_i\omega\). Define
\[
 E_\tau(x)=\sum_{k=1}^{N_\tau}
       {m_\tau\over\tau}\zeta((x_k-x)/\tau).
 \tag{SOT2}
\]
This common nonnegative envelope has
\[
 \|E_\tau\|_1=\omega,\qquad
 \|E_\tau'\|_1\le C\omega/\tau.
 \tag{SOT3}
\]
No separation of the physical envelopes is assumed; these estimates
remain true when many envelopes overlap.

The exact RFA phase lift gives the density
\[
 m_i^0(x)=\chi_i(x/\delta)
     \int \rho_{i,\tau}^{\rm arr}(x+\tau v)
                  {\zeta(v)\over Z_{i,\tau}(x+\tau v)}\,dv .
 \tag{SOT4}
\]
RFA's uniform \(Z_{i,\tau}=\bar\chi_i+O(\tau)\), followed by
the change \(y=x_k+\delta z\), yields
\[
 \left\|m_i^0-
       \gamma_i{\chi_i(\cdot/\delta)\over\bar\chi_i}
                       E_\tau\right\|_1\le C\omega\tau .
 \tag{SOT5}
\]
Here is the entire error calculation. Replacing \(Z^{-1}\) by
\(\bar\chi_i^{-1}\) costs at most \(C\omega\tau\), because
the masks are bounded and \(\rho_i\) have fixed L1 masses.
Replacing
\(\tau^{-1}\zeta((x_k+\delta z-x)/\tau)\) by
\(\tau^{-1}\zeta((x_k-x)/\tau)\) costs, after integrating x,
at most \(C\delta|z|/\tau\) per unit mass. The profiles have a
fixed finite first moment. Summing over all blocks gives
\(C\omega\delta/\tau=C\omega\tau\).
There is no factor \(N_\tau\tau\).

In particular the two colors have nearly the SAME coarse envelope,
although their literal spatial supports are initially disjoint
periodic mask sets.

## 3. Literal product birth followed by a complete additive stable motion

This section is a REFERENCE calculation. At a birth, sample
\(V_0\) independently from a fixed probability density \(\eta\)
with \(\|\eta'\|_1<\infty\). The natural Student receiver has
this property. Evolve
\[
 V_r=V_0+S_r,\qquad
 X_u=x+uV_0+\int_0^u(u-r)\,dS_r ,
 \tag{SOT6}
\]
where S is a symmetric Cauchy process with a fixed positive rate.
All its marks are retained, including its large marks.
The spatial displacement has probability density
\[
 k_u=\eta_u*c_{\kappa u^2},\qquad
 \eta_u(y)=u^{-1}\eta(y/u),\qquad
 \|k_u'\|_1\le C/u .
 \tag{SOT7}
\]
Here \(c_b\) denotes the Cauchy density of scale b and
\(\kappa>0\) is the fixed integrated-noise scale coefficient.

Let \(a_i=\chi_i/\bar\chi_i-1\). It is smooth periodic of mean
zero and has a bounded periodic primitive A_i. Since
\(a_i(x/\delta)=\delta\,\partial_x A_i(x/\delta)\),
integration by parts gives, for every smooth E with finite
\(\|E\|_1+\|E'\|_1\),
\[
 \|(a_i(\cdot/\delta)E)*k_u\|_1
 \le C\delta\{\|E'\|_1+\|E\|_1\|k_u'\|_1\}.
 \tag{SOT8}
\]
The derivative acts once on E or once on the kernel. This is an
L1 estimate and does not require Fourier decay of the array centers.

Combining SOT3,5,7,8 proves
\[
 \boxed{\quad
 \|m_i^0*k_u-\gamma_i E_\tau*k_u\|_1
       \le C\omega(\tau+\delta/u).
 \quad}                                                   \tag{SOT9}
\]
Consequently, for a sufficiently large FIXED C0, all sufficiently
small tau, and every \(u\in[C_0\delta,u_*]\),
\[
 (m_0^0*k_u)\wedge(m_1^0*k_u)(\mathbb R)
                  \ge c_*\omega .                         \tag{SOT10}
\]
One may use any fixed \(u_*>0\). Indeed the common comparison
density \(E_\tau*k_u\) has mass omega and each color is within
the error SOT9 of its fixed positive multiple. The common-part
functional loses at most the sum of these two L1 errors.

This is a genuine quantitative overlap calculation for the
entire array, not a claim that individual small blocks overlap
one another. It also does not delete subsequent homogeneous
stable jumps. The Cauchy convolution improves, rather than
worsens, the derivative estimate used in SOT8.

## 4. Source times shortly after the initial array

Now let the ACTIVE population actually evolve under a natural
GSR law with an arbitrary admissible common original even row.
Write \(m_i(s)\) for its spatial color marginals at physical
time s, before making any reference replacement. Initial
velocities lie in the fixed compact set of RFA.

There is a structural first-moment estimate
\[
 E^g[1_{\rm act}|V_s|]\le C_T\omega,\qquad 0\le s\le T.
 \tag{SOT11}
\]
For clarity, this does not assume the RFA law is a product birth.
Condition on each initial phase point and use the exact
natural density
\[
 {g(V_s)\over g(V_0)}
      \exp\!\left(-\int_0^s{\cal V}(r,Z_r)\,dr\right).
\]
The potential is bounded below, \(g(V_0)\) is bounded below on
the common initial velocity compact set, and
\(\sup_v |v|g(v)<\infty\) for the d=sigma=1 natural weight.
Integrating the resulting bound over the active initial
subpopulation gives SOT11. Predictable rows may be treated
on their original enlarged filtration; no Markov reduction
is required for this conditional density estimate.

Since X is continuous with derivative V,
\[
 E^g[1_{\rm act}|X_s-X_0|]\le C_T\omega s.
\]
The translation estimate for k_u therefore gives
\[
 \|m_i(s)*k_u-m_i^0*k_u\|_{\rm TV}
                      \le C_T\omega s/u.                  \tag{SOT12}
\]
This comparison is ONLY after the explicit smooth reference
convolution. It is not a total-variation continuity assertion
for the original marginals \(m_i(s)\).

Fix a structural \(u_0>0\) with \(3u_0<T\). Choose a sufficiently
small structural epsilon and put
\[
 J=[0,\epsilon u_0],\qquad U=[u_0,2u_0].
\]
For all sufficiently small tau, SOT9,12 imply
\[
 \inf_{s\in J,\ u\in U}
   (m_0(s)*k_u)\wedge(m_1(s)*k_u)(\mathbb R)
                       \ge c_0\omega .                    \tag{SOT13}
\]
Thus the reference overlap survives a genuine early source-time
window. The proof did not assume that an actual initial reset
occurred at the deterministic time zero.

## 5. An exact native criterion that would exclude every field extension

Let the natural marked product reset have constant rate a and
receiver eta. For a reset at S, retain its actual receiver and
ALL later actual jumps. Define finite positive endpoint measures
\({\cal C}_i(s,u)\), for almost every s, by the Campbell identity
\[
 a\int_J\int \psi(s,u,x)\,{\cal C}_i(s,u)(dx)\,ds
 =E^g\!\sum_{S\in J}
       1_{\rm act}1_{\{I=i\}}\psi(S,u,X_{S+u}) .
 \tag{SOT14}
\]
The equality may first be used for bounded measurable tests and
then integrated in u. These are the actual reset-born descendant
measures; their total masses are \(\gamma_i\omega\).
Their birth spatial marginals are exactly \(m_i(s)\), and their
birth velocities have law eta independent of the immutable tag
conditional on the full prebirth record. Future rough rows may
depend on that record. Equation SOT14 includes this possibility.

For EVERY measurable candidate spatial field
\(0\le\theta(t,x)\le1\),
\[
 a\int_J\int_U
   ({\cal C}_0(s,u)\wedge{\cal C}_1(s,u))(\mathbb R)\,du\,ds
 \le E^g\!\sum_{S\in J}1_{\rm act}
            \int_U|\theta(S+u,X_{S+u})-I|\,du .
 \tag{SOT15}
\]
At a common receiving point the two losses are theta and
1-theta, whose sum is one. This proves the inequality against
the common part, with no regularity assumption on theta.

The right side is at most
\[
 E^g\int_0^T N_t|\theta(t,X_t)-I|\,dt.                       \tag{SOT16}
\]
Each reset included in the sum contributes one of the events
counted by \(N_t\); restrictions to the active population,
the source window J, and the age window U only decrease a
nonnegative integral.

If this is a native field extension with CWF's fidelity, take
its SAME receiving average
\(\theta_\alpha(t,x)=\int\eta(v)f(t,x,v)\,dv\). Then
\[
 a\int_J\int_U
   ({\cal C}_0\wedge{\cal C}_1)(\mathbb R)\,du\,ds
                 \le C_T\alpha+o_j(1).                   \tag{SOT17}
\]
True exits and the postexit count convention are exactly those
of CWF14. The error is removed at fixed alpha; no fictitious
restart or postexit source deletion is made.

One sufficient new premise would be
\[
 {\cal C}_i(s,u)\ge\kappa\,m_i(s)*k_u,\qquad i=0,1,           \tag{SOT18}
\]
on the displayed source/age window, for a structural kappa>0.
A weaker sufficient premise is any estimate implying the
integrated actual overlap is at least
\(c\,|J||U|\omega\). For example an integrated L1 comparison to
the two reference marginals with error less than half the
lower bound SOT13 suffices.

Under any such premise, SOT17 would give
\[
 C_T\alpha+o_j(1)\ge c\,a|J||U|\omega .                      \tag{SOT19}
\]
This contradicts the RFA diagonal
\(\alpha\log(e/\tau)\to0\). It excludes EVERY future field
extension satisfying the counted receiving budget, independently
of its chosen phase rotation or later decoding geometry.
No particular canonical continuation is used.

**SOT18 and its weaker overlap alternative have NOT been
proved for the arbitrary actual rough row.** The reference
calculation alone does not establish SOT19 for that row.

## 6. Why the available weak comparison cannot supply SOT18

Suppose an actual/free-flight or actual/reference coupling only
gives an algebraic spatial accuracy, for example a mean or
mean-square estimate at scale \(u^\kappa\), with a fixed finite
\(\kappa>0\). Using solely the native spatial modulus
\([\theta]_{C^{\alpha/2}}\le1\), the corresponding estimate for
the bounded receiving test has the form
\[
 C\omega\,u^{c\alpha}                                    \tag{SOT20}
\]
for some fixed c>0, apart from any separately paid bad event.

On the stripe-mixing range \(u\ge C_0\delta\), with u bounded
above by a fixed constant at most one, RFA's required
\(\alpha\log(C/\delta)\to0\) implies
\[
 u^{c\alpha}\longrightarrow1
\]
uniformly over that range. Thus the bound SOT20 is of order
omega, whereas the native allowance is of order alpha and
\(\alpha/\omega\to0\). Such an estimate does not give a small
fraction of the reference overlap.

This is an incompatibility of THIS weak-transfer estimate
with the actual stripe and native-parameter scales. It is not
a proof that every possible coupling fails, nor a lower bound
on the true comparison error. A direct measure domination,
a new information contraction, or a paid estimate using more
than the spatial Holder modulus could still succeed.

The existing SRS terminal construction,
`../../2026-11-03-window/communication_small_residual_terminal_singularity.md`,
blob `aa54c044fbf495b6b355afd07b5bd6f9cdceae55`,
independently prevents replacing this missing argument by a
generic assertion that small path noise preserves receiving
densities. Its conclusion is about a terminal time, not this
time-averaged colored source test; it does not refute SOT18
in the required native scope.

## 7. The exact adjoint term that would need payment

For a fixed smooth bounded terminal spatial test theta,
let \(U_{r,t}\theta\) be its backward extension by the additive
stable reference used in SOT6. On the enlarged actual
filtration, Ito's formula, with the actual full natural
generator \({\cal A}^g_r\), gives
\[
 E^g[\theta(X_t)\mid\hbox{a source at s}]
   -E^{\rm ref}[\theta(X_t)\mid\hbox{that product source}]
 =
 E^g\int_s^t
  [\,{\cal A}^g_r-{\cal A}^{\rm ref}\,]
                    U_{r,t}\theta(Z_r)\,dr .
 \tag{SOT21}
\]
This identity can be localized and proved first with terminal
smoothing and finite classical derivative bounds. It retains
the actual natural drift, its full tails, and every later jump.
It does not identify the natural row with the original even row.

A uniform bound by the native work would have to control the
generator difference applied to THIS backward reference test.
CWF/NCJ/NMS instead control the native field and its actual
optional sums or actual drift. They do not furnish such a
bound for \(U_{r,t}\theta\). Its derivatives may grow near the
terminal face, and inserting a fixed classical derivative norm
would violate the native order.

For a source-at-s comparison, the same initial product measure
is used in both expectations. If future coefficients are
predictable rather than Markov, the actual conditional law
retains its prebirth record; the reference conditional law
uses its x-coordinate and newly sampled velocity. This is
precisely the averaged Campbell comparison in SOT14.

SOT21 locates a concrete possible next calculation. A paid
bound on the two signed color versions strong enough to retain
the overlap SOT13 would close this specific RFA-extension
test. No such bound is supplied here.

## 8. Scope relative to the temporal probes and the target

ATB,
`adaptive_temporal_bridge_and_paid_large_velocity_transport.md`,
blob `623312c6bb0bf48c287845dcfa4021af76c008e1`,
audit `56b85f1e280d8fb689c63ed99c8d842b51709188`,
shows that a rotated short-time continuation can evade the
earlier canonical DTE lower bound on a vanishing interval.
The present criterion instead uses arbitrary theta and an
actual early source window followed by a fixed future age
window. ATB supplies neither its needed overlap nor a
counterexample to it.

The established new conclusions are SOT5,9,13 and the exact
actual necessity SOT17, together with the quantified weakness
of SOT20. They isolate the same-law receiver or adjoint bridge.
They do NOT establish that RFA has an admissible fixed-horizon
extension, and do NOT establish that every such extension is
impossible. The authoritative Holder target remains open.
