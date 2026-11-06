# A buffered square-root estimate transfers actual native purity to ballistic tests

Date: 2026-11-06. Author: /root/kjn_audit.
Abbreviation: QBT.
Status: auxiliary actual-to-ballistic observable estimate and explicit
parameter ledger; independent audit requested.
The unrestricted target and the common-overlap gate remain unresolved.

Inputs read completely: OEG, 071c35ad2341df54ff0f8a12f5eabbf892149953
and audit 773db4293cc75a30f91356ff98d740dc1dbdb43f;
[QOC](krylov_actual_own_field_source_cohort_budget.md),
617affca3c5a2a761eb3aa143c6b5f3201bb4f9b;
CBT, 239c508d0cffbe2ac68c96eef6e21a68cfe696ff and audit
d0fb3d94026b375fedb41b5c630eb2d3a3840745.

The new point relative to a generic weak ballistic coupling is the
nonnegative native observable. A good-event restriction loses only a
fixed multiplicative factor, rather than an additive bad-event
probability that could dominate the small native exponent.

## 1. A finite-buffer square-root lemma

Let \(U\ge0\) on a convex open neighborhood of a compact convex set
\(K\subset\mathbb R^m\). Suppose \(U\) is semiconcave there with
constant \(L>0\): \(U(z)-L|z|^2/2\) is concave.
Assume \(U\le M\) on \(K\), and every point of \(K\) has a
neighborhood ball of radius

\[
                         R\ge\sqrt{2M/L}
 \tag{QBT1}
\]

within the nonnegative semiconcavity domain.
At a differentiability point \(z\in K\), the supergradient inequality
at \(z-\sqrt{2U(z)/L}\,\nabla U(z)/|\nabla U(z)|\) gives

\[
                         |\nabla U(z)|^2\le2L U(z).
 \tag{QBT2}
\]

If \(U(z)=0\), nonnegativity and differentiability imply
\(\nabla U(z)=0\). The radius in QBT1 guarantees that the displayed
test point is allowed. One can equivalently minimize
\(U(z)-r|\nabla U(z)|+Lr^2/2\) over \(0\le r\le R\).

To pass from the almost-everywhere bound to a pointwise statement,
apply the chain rule to \(\sqrt{U+\varepsilon}\), which is locally
Lipschitz and has gradient bounded by \(\sqrt{L/2}\).
Integrate on segments inside \(K\), then let \(\varepsilon\downarrow0\).
Thus

\[
 |\sqrt{U(z)}-\sqrt{U(z')}|
             \le\sqrt{L/2}\,|z-z'|,
 \qquad
 U(z)\le2U(z')+L|z-z'|^2,\quad z,z'\in K.
 \tag{QBT3}
\]

Local Lipschitz regularity and differentiability almost everywhere
follow directly from finite semiconcavity on the open domain.
No Hessian density or smoothness is required.

## 2. The native envelopes meet the buffer hypothesis

Use QOC's nonnegative corrected own deficits

\[
 U_i(t,z)=(1-2i)F_i(t,z)+i+K_T\alpha q(z)+\epsilon_n,
 \quad F_0=H_n,\quad F_1=G_n.
 \tag{QBT4}
\]

At a fixed time, before OEG's far auxiliary cutoff is encountered,
both raw own deficits are semiconcave in the physical phase
coordinates. In the Galilean coordinates \((x-tv,v)\), their
semiconcavity constant is \(2\alpha b\).
The linear change of variables on \(0\le t\le T\) and the bounded
Hessian of \(q\) therefore give

\[
                   L_\alpha=C_T\alpha(b+1)\le C_T'\alpha b.
 \tag{QBT5}
\]

Fix a compact phase set \(K\) containing all prospective ballistic
points and their good-event perturbations. On \(K\), OEG12 gives
\(U_i\le M_K\), with \(M_K\) bounded uniformly for small \(\alpha\)
and large \(n\). Choose an additional phase buffer of radius

\[
                R_{\alpha,b,K}
                        \ge\sqrt{2M_K/L_\alpha}+1.
 \tag{QBT6}
\]

This choice is made at fixed \(\alpha,b,K\), before the native index.
OEG's growing valid and cutoff neighborhoods can contain that entire
finite buffer, including the active-input neighborhoods required
there. On it the cutoff is identically one, so its derivatives do
not enter QBT5. The nonnegative QOC corrector is global.

Consequently QBT3 applies uniformly on the fixed inner \(K\), with

\[
 U_i(t,z)\le2U_i(t,z')+C_T\alpha b|z-z'|^2.
 \tag{QBT7}
\]

The buffer may grow as \(\alpha\downarrow0\); no uniform native
index or physical cutoff is being held through that limit.
This is allowed by OEG's original order. The constants in QBT7
are independent of the size of the outer buffer.

## 3. Actual future versus its full ballistic phase

Take a genuine actual source stopping time \(s\), its postjump
phase \(Z_s=(x,v)\) in a fixed compact, and an age \(0<u\le h_0\)
with \(s+u\le T\). The same argument applies at any retained
ordinary stopping time. Define

\[
             z_u^{\rm bal}=(x+uv,v).
\]

The actual stable-upper maximal estimate, conditional on the
postjump history, gives

\[
 P_i\!\left(\sup_{0\le a\le u}|V_{s+a}-v|
                              >A u^{1/\sigma}
                    \,\middle|\,\mathcal F_s\right)
                       \le C A^{-\sigma}.
 \tag{QBT8}
\]

Choose \(A\) once so the right side is at most \(1/2\), then choose
\(h_0\) so the entire good trajectory remains in the fixed compact
enlargement contained in the validity region.
The actual transport identity gives on that event

\[
 |V_{s+u}-v|\le A u^{1/\sigma},\qquad
 |X_{s+u}-x-uv|\le A u^{1+1/\sigma}.
 \tag{QBT9}
\]

No row is frozen, and no additive noise law is assigned to this
state-dependent continuation. Its conditional good-event probability
is at least \(1/2\), uniformly in the core radius.

Apply QBT7 at the fixed final time \(s+u\), with the deterministic
conditional point \(z_u^{\rm bal}\) and the actual endpoint.
Multiplying by the good-event indicator and conditioning gives

\[
 U_i(s+u,z_u^{\rm bal})
 \le4E_i[1_{\{s+u<\zeta_n\}}U_i(s+u,Z_{s+u})
                 \mid\mathcal F_s]
                         +C_{T,A}\alpha b u^{2/\sigma}.
 \tag{QBT10}
\]

The velocity contribution in QBT9 is \(u^{2/\sigma}\), and the
position contribution is \(u^{2+2/\sigma}\).
For \(u\le h_0\le1\), the former bounds their sum.
Crucially there is no additive bad-event probability in QBT10:
the left side is a nonnegative number fixed by the incoming history,
and the probability of the good event divides it by at most two.

Use QOC9 and the conditional Lyapunov bound to obtain

\[
 \boxed{\quad
 U_i(s+u,z_u^{\rm bal})
 \le4U_i(s,Z_s)
   +C_T\alpha u[q(Z_s)+b r^{2-\sigma}]
   +C_T\eta_n u+C_T\alpha b u^{2/\sigma}.
       \quad}
 \tag{QBT11}
\]

All quantities refer to the actual OEG law; the ballistic point
itself is only a test location for its own native envelope.

## 4. A velocity-aligned variant retains its true scope

For comparison, on the same good event define

\[
            z_u^{\rm al}=(x+uv,V_{s+u}).
\]

This point keeps the actual final velocity, so QBT7 gives

\[
 1_{\rm good}U_i(s+u,z_u^{\rm al})
       \le2\,1_{\rm good}U_i(s+u,Z_{s+u})
                  +C_T\alpha b u^{2+2/\sigma}1_{\rm good}.
 \tag{QBT12}
\]

This has the better spatial noise exponent.
The left side is now random, so QBT12 does not bound its unrestricted
expectation by dropping the good-event restriction. In particular it
does not turn the aligned population into a deterministic ballistic
phase kernel, or align two different laws' final velocities.
Any use of \(u^{2+2/\sigma}\) in a full matching argument must
supply that additional velocity interface.

## 5. Source-averaged ballistic purity

Use uniform ages \(k_h=h^{-1}1_{(0,h)}\), \(h\le h_0\).
Restrict source births to the compact incoming/receiving set just
used, and retain any causal bounded source weights.
Define the deterministic-flight pushforward of the actual birth
measure by

\[
 \mathcal B_{i,h}(t)=E_i\sum_{\substack{s<t\\s\ {\rm source}}}
 a_s1_{\{s<\zeta_n\}}\,
 k_h(t-s)\,
 \delta_{(X_s+(t-s)V_s,V_s)}.
 \tag{QBT13}
\]

No future survival indicator is put into this ballistic measure:
its birth weights are causal. The good event used to prove QBT11
already guarantees actual survival for the needed comparison.

Integrate QBT11 over these births and ages.
QOC14 pays the postbirth \(U_i\), QOC15 pays the birth \(q\) moment,
and the source mass is bounded by \(\kappa a_*T\).
The mean powers of the uniform age are \(O(h)\) and \(O(h^{2/\sigma})\).
Writing \(D_n\) as in QOC10 gives

\[
 \boxed{\quad
  \int_0^T\int U_i(t,z)\,d\mathcal B_{i,h}(t,z)\,dt
                \le C_{T,g,\kappa,a_*}
                         [D_n+\alpha b h^{2/\sigma}].
       \quad}
 \tag{QBT14}
\]

The same holds for the clipped own-color error.
An exponential age may be truncated to \((0,h_0)\) with its
literal tail recorded; uniform ages avoid that separate term.

Thus the native source-sensitive deficit, plus semiconcavity,
controls these ballistic tests with an explicit small noise cost.
This is stronger than applying CBT's generic \(O(\varepsilon/h)\)
path-likelihood transfer. It is not a total-variation comparison
of the actual and ballistic populations.

## 6. Exact large-mark cost for a macroscopic displacement

The scale issue can now be checked quantitatively.
Fix an even smooth probability density \(g_1\) supported in
\(1<|w|<2\), and put

\[
       g_R(w)=R^{-d}g_1(w/R),\qquad
       \kappa_R=c R^{-\sigma},\qquad R\ge1,
 \tag{QBT15}
\]

with \(c>0\) sufficiently small that
\(\kappa_Rg_R\,dw\) lies below the fixed stable floor.
Then \(C_{g_R}=C R^\sigma\) in QOC3.
The actual source rate is of order \(R^{-\sigma}\).

Choose a bounded incoming compact and time window with old
occupation mass bounded below. For example OEG13 and a sufficiently
large fixed compact give this uniformly before the vanishing
validity exit. Retain all marks of \(g_R\).
The total birth and age-averaged ballistic mass, on a window
buffered by \(h\), is then comparable to \(\kappa_R\).
Normalizing that population to probability makes the QOC13
curvature payment at most of order

\[
                        C D_n/\kappa_R
                             \le C D_n R^\sigma.
 \tag{QBT16}
\]

The corrector moment contributes at most \(C\alpha R^{\beta/2}\),
which is bounded by \(C\alpha R^\sigma\).
This is a proved upper bound, not a lower bound on the actual
fidelity error.

A velocity mark of size \(R\asymp1/h\) supplies a spatial
displacement of order one within age \(h\).
With that choice QBT14, after normalization and the fixed-\(h,b,r\)
native limits, gives the sufficient error coefficient

\[
       C\alpha\left[
          h^{-\sigma}(1+b r^{2-\sigma})
                         +b h^{2/\sigma}\right].
 \tag{QBT17}
\]

The coefficient of the noise term does not carry the source-rate
loss: its unnormalized contribution is proportional to source mass.
The precise same-time envelope separation available for comparison
is only \(\Delta_{\alpha,b}\sim\alpha D_{b,T}\), where
\(D_{b,T}\asymp\log b\).
Even with \(b r^{2-\sigma}\to0\), the displayed sufficient
smallness would require

\[
                  \frac{h^{-\sigma}+b h^{2/\sigma}}
                                {\log b}\longrightarrow0.
 \tag{QBT18}
\]

These two terms have no compatible \(b\to\infty\) choice.
Indeed their minimum over \(h>0\) is a positive structural
multiple of

\[
                 b^{\sigma^2/(\sigma^2+2)},
 \qquad h\asymp b^{-\sigma/(\sigma^2+2)}.
 \tag{QBT19}
\]

Thus this new source-sensitive estimate still does not close a
macroscopic large-mark matching argument. It has removed the
generic inverse-age likelihood loss, but the source-rate cost
and the envelope observation scale remain explicit.

Even if an additional legitimate velocity interface allowed
replacement of the noise term by \(b h^{2+2/\sigma}\), the minimum
would still be of order

\[
                         b^{\sigma^2/(\sigma^2+2\sigma+2)},
 \tag{QBT20}
\]

rather than logarithmic. QBT20 is only an accounting statement
about that hypothetical stronger pair of sufficient bounds.
QBT12 alone does not provide the required interface.

This calculation does not prove that every actual matching strategy
fails, nor that the true native error has these lower bounds.
It specifies the remaining improvement needed in this one route:
a source-dependent comparison with a better normalized birth cost,
a direct paid alignment avoiding the \(b\)-scale noise error, or a
quantitatively close positive-time low-height pair of loci.
No such close low-height pair is assumed here.

