# An accumulated actual upper-source population cancels the top face

Date: 2026-11-13 UTC. Author: /root/smooth_baseline.
Abbreviation: **LCP**, version 2.
Status: exact actual-population reduction with a critical iterated-log
normalization; independent audit requested. The new physical current
and the immutable fine budget remain open.

Inputs:
- LKB v2 370bddce4075afc00690479bd4b027b43a1d878c, including its unchanged
  ordinary natural row and same-predictor endpoint losses;
- SAC 8cb7aba2f85ab5f2476d59afb802e22eeabde1df and PCB
  baf9ee27beb960309a751597b31b319747d9d51a for actual additive marks and
  SAME-field receiving/future-potential budgets;
- NLA v2 a0b78dd9cf86ae5c47327a3028c7754b878fd8e9 and NGB v2
  2c07b3240b5265ba83bfe59e03f373e114d57ef8.

## 1. Exact literal upper births on the unchanged law

Keep LKB's fixed structural A, tau_* and horizon
\(L\in[L_0,L_1]\), with \(0<L_0<L_1\le1\).
Set
\[
 Z(u)=\log(\tau_*/u),\qquad
 \ell_+=A\tau_*^{1/\sigma},\qquad
 f(u)={\sigma\over uZ(u)}.
\]
The upper VELOCITY scale \(\ell_+\) is fixed.
Let \(\mu_c\), \(0\le c\le L_1\), be the same ordinary tagged natural
cohort, with full generator \(v\cdot\nabla_x+L_Q\).
The original birth coordinate remains observed as before.

Reserve an actual state-independent additive channel
\(\kappa\Gamma_{\ell_+}(w)dw\) in this natural row, with its original-even
companion retained. For this one FIXED finite \(\ell_+\), SAC's construction
works after reducing the positive constant \(\kappa\).
Indeed the original-even completion is
\[
 \kappa\Gamma_{\ell_+}(w)g(v)
          [g(v+w)^{-1}+g(v-w)^{-1}],
\]
and the Peetre bound and Student tail make its ratio to the original
stable lower density bounded uniformly in \(v,w\).
No uniformity as \(\ell_+\to\infty\) is needed.

Let \(K_{\ell_+}\) be its normalized velocity convolution and write
\[
 B_s=K_{\ell_+}^*\mu_s .
\]
This is the LITERAL additive-birth phase measure, carrying the same I,
position, and original birth coordinate. Its future is the complete
unchanged Q evolution \(P_{s,c}\).

For every positive floor \(\tau_{\min}\), define on
\(c\le L-\tau_{\min}\)
\[
 M_c^L=\int_0^c f(L-s)\,B_sP_{s,c}\,ds,\qquad M_0^L=0 .
 \tag{LCP1}
\]
This is an UNKILLED accumulated birth population, not an exponentially
recent one. It is positive and has the exact forward equation
\[
 \partial_cM_c^L=A_c^*M_c^L+f(L-c)B_c .                 \tag{LCP2}
\]
No law change is used.

More explicitly, if \(R_k\) are the actual marked additive events of
the ordinary path, Campbell's formula gives
\[
 M_c^L(\Phi)=E_\mu\left[
 {1\over\kappa}\sum_{R_k\le c} f(L-R_k)\,
                         \Phi(Z_c,I)\right].
 \tag{LCP3}
\]
The weight is adapted, nonnegative and finite at the fixed floor.
Every later mark, large receiver, companion branch and true native
exit convention remains in the original continuation.

For unit-mass \(\mu\), the mass of \(M_c^L\), at \(c=L-\tau\), is
\[
 w_L(\tau)=\int_\tau^L f(u)\,du
      =\sigma\log{Z(\tau)\over Z(L)},\qquad
 w_L'(\tau)=-f(\tau).
 \tag{LCP4}
\]
For a finite tagged cohort all measures and risks scale by its original
mass; no birth fiber is divided out.

## 2. The combined observation and exact cancellation

Let \(P^0_{\tau,i}\) be LKB's instantaneous logarithmic-source output
from \(\mu_{L-\tau}\), with kernel
\(H_{\tau,A}*k_\tau\).
Let \(P^M_{\tau,i}\) be the ordinary TBC output from \(M_{L-\tau}^L\):
\[
 O=X+\tau V+W_\tau .
\]
There is NO extra H convolution in the M branch.
Define the UNREVEALED sum
\[
 P_{\tau,i}=P^0_{\tau,i}+P^M_{\tau,i},\qquad
 u=P_{\tau,1}/(P_{\tau,0}+P_{\tau,1}),\qquad
 E(\tau)=\sum_i\int P_{\tau,i}(i-u)^2 .
 \tag{LCP5}
\]
The component label, additive birth timestamp and source receiver are
not revealed. The original birth coordinate remains observed.

All losses below use this ONE posterior u. Let
\[
 L_0=\sum_i\int P^0_{\tau,i}(i-u)^2,\quad
 L_M=\sum_i\int P^M_{\tau,i}(i-u)^2,
\]
so \(E=L_0+L_M\).
Let \(L_{\rm lo},L_{\rm hi}\) be the losses of the ordinary parent
under the lower and upper endpoint kernels, but evaluated with u.

The upper endpoint density of the ordinary branch is exactly the
TBC observation of \(B_c=K_{\ell_+}^*\mu_c\), because
\(\tau\ell_+=b\). Thus the positive
\(f(\tau)L_{\rm hi}\) from the derivative of H is cancelled, at the
COLORED DENSITY level, by the negative birth term
\(-f(\tau)B_c\) in reverse LCP2.
There is no posterior refit in this cancellation.

It is important to combine the common physical operators before taking
the Brier envelope. Choose the same fixed
\(\rho=Q-(A_0+c_1)\ell\ge0\) as in LKB.
Write
\[
 J_M=-\sum_i E_{M_{L-\tau,i}^L}\int
 (i-u(y))^2 T_{\rho,\tau}k_\tau(y-X-\tau V)\,dy ,
 \tag{LCP6}
\]
with the complete frozen ordinary parent row at each M particle.
Let
\[
 D_{\rm tot}=\int P(y)\int\ell(w)|u(y+\tau w)-u(y)|^2
                                             \nu(dw)\,dy .
\]
Only the SUM of the two common operators yields exactly
\(-c_1D_{\rm tot}\); the posterior is not separately optimal for either
component, so no componentwise posterior cancellation is assumed.

The exact combined current, before applying the logarithmic barrier,
is
\[
 E'=
 -\sum_iE_{\mu_i}\int(i-u)^2T_{\rho,\tau}(H*k_\tau)
       +J_M-c_1D_{\rm tot}
       +{L_0-(\sigma+1)L_{\rm lo}\over\tau Z}.
 \tag{LCP7}
\]
The entire upper endpoint has disappeared.

LKB's pointwise LOWER kernel estimate can be multiplied by this
nonnegative same-predictor loss, regardless of whether u is the
posterior of the ordinary branch. Hence
\[
 \boxed{\quad
 E'\le\left(C_1+{1\over\tau Z}\right)E
       -{\sigma+1-C_2A^{-\sigma}\over\tau Z}L_{\rm lo}
       -c_1D_{\rm tot}+J_M .
 \quad}                                                  \tag{LCP8}
\]
We used only \(L_0\le E\). For structural large A the lower endpoint
remains favorable. The NEW unpaid term is the complete actual
heterogeneous physical current \(J_M\).

## 3. Exact iterated-log normalization

Normalize the combined measure by
\[
 N_L(\tau)=1+w_L(\tau),\qquad R=E/N_L.
\]
The posterior u is unchanged and its homogeneous Brier risk is divided
by \(N_L\). Since \(N_L'=-f\), LCP8 becomes
\[
 \boxed{\quad
 R'\le\left[
 C_1+{1\over\tau Z}
       +{\sigma\over\tau ZN_L(\tau)}\right]R
 -{\sigma+1-C_2A^{-\sigma}\over\tau ZN_L}L_{\rm lo}
 -{c_1\over N_L}D_{\rm tot}+{J_M\over N_L}.
 \quad}                                                  \tag{LCP9}
\]
For fixed L in the prescribed interval, \(N_L\asymp1+\log Z\) at the
fine face. Thus the extra normalization is a CRITICAL ITERATED-LOG
clock, rather than an additional full \(C/\tau\) clock.

Its exact amplification is
\[
 G_L(\tau)=Z(\tau)N_L(\tau),\qquad
 {G_L'\over G_L}
  =-{1\over\tau Z}-{\sigma\over\tau ZN_L}.
 \tag{LCP10}
\]
Multiplication by \(e^{-C_1\tau}G_L\) removes precisely the displayed
positive clocks. No asymptotic replacement of \(N_L\) is needed.

At the coarse face \(\tau=L\), \(M=0\) and \(N_L=1\).
Thus the original LKB positive coarse product-birth face is unchanged.

A CONSTANT integrated fine budget for R would be compatible with this
clock. For example, if \(\int \overline R(e^{-z})\,dz\le C\), one could
average deterministic floors with density proportional to
\[
 {dz\over z\log(e+z)}
\]
over an interval whose integral diverges, while keeping amplified
native errors small. This is only a conditional endpoint observation:
the necessary fine budget and \(J_M\) estimate have NOT been proved.

## 4. What SAC/PCB do give for the SAME U and F

There is a rigorous horizon--birth Fubini estimate for SAME-field
fidelity, despite the nonrecent age distribution. It must be distinguished
from a spatial decoder or observation-risk estimate.

Before the reward support, let U be the same NLA harmonic value and
F the same NGB limiting Bellman value. At a literal upper-channel birth
state define the nonnegative conditional future error
\[
 e(s,z,i)=E_{s,z}|Y_{\rm reward}-i|+(F-U)(s,z).
\]
For classical Bellman cutoffs the second term is the exact conditional
future J-work; limits are taken through the already established
local-uniform/Fatou procedure. Harmonic calibration and the nonnegative
future-work identity imply, for every later pre-reward time t,
\[
 E_{s,z}|F(t,Z_t)-i|\le e(s,z,i),\qquad
 E_{s,z}|U(t,Z_t)-i|\le e(s,z,i).
 \tag{LCP11}
\]
This uses the SAME baseline fields; no identity is rerun for a changed law.

The fixed-channel SAC/PCB literal receiving and count bounds give
\[
 \int_0^{L_1}\int B_s(dz,di)\,e(s,z,i)\,ds\le C d_j ,
 \tag{LCP12}
\]
where \(d_j\) is the native error with its retained classical remainder.
Constants may depend on the one fixed \(\ell_+\), which is structural.

For fixed \(\tau\le L_0/2\), use LCP1, LCP11 and Tonelli:
\[
 \begin{split}
 \int_{L_0}^{L_1}M_{L-\tau}^L|F-I|\,dL
 &\le\int_0^{L_1}\int B_s e(s)\,ds
        \int_\tau^{L_1}f(u)\,du\\
 &\le C d_j[1+\log Z(\tau)] .
 \end{split}                                             \tag{LCP13}
\]
The same holds for U. Since \(N_L\asymp1+\log Z\) uniformly over the
fixed horizon interval, normalization gives
\[
 \int_{L_0}^{L_1}{M_{L-\tau}^L|F-I|\over N_L(\tau)}\,dL
       \le C d_j .                                      \tag{LCP14}
\]
The original ordinary branch also has its established linear
integrated same-field error. Consequently replacing I by the SAME
bounded field in the normalized combined observation costs at most
\(C d_j\), after horizon integration, at each fixed copy scale.

This does NOT prove a fine Brier budget. F and U do not inherit the
original spatial decoder's sharp modulus. Equation LCP14 is a phase
fidelity statement, not a claim that the observation decodes that field.

## 5. A corresponding amplified native-work estimate

The same argument supplies a useful general interface.
Suppose \(A_{s,t}\) is a nonnegative additive future-work functional
on the unchanged path, with conditional future potential
\[
 E_{s,z}A_{s,H}\le C e(s,z,i)
\]
and the literal receiving bound LCP12.
The established full D_g-curvature, full bracket and continuous
Bellman-compensator/kinetic-variation potentials have this form,
with their precise classical-to-limit conventions retained.

After multiplying normalized errors by the exact amplification
\(G_L=ZN_L\), the M-branch work appears with weight Z:
\[
 \int_{L_0}^{L_1}\int_{\tau_{\min}}^L
     Z(\tau)\,M_{L-\tau}^L(dA_{L-\tau})\,dL .
\]
Interpreting this as the actual time/variation measure and applying
Tonelli first to birth, then to the future work, its deterministic
kernel is bounded by
\[
 \sup_{r\ge0}\int_{\tau_{\min}}^{L_1}
       Z(\tau)f(r+\tau)\,1_{\{r+\tau\le L_1\}}\,d\tau
 \le \sigma\int_{\tau_{\min}}^{L_1}{d\tau\over\tau}
 \le C Z_{\max}.                                      \tag{LCP15}
\]
Here \(Z_{\max}=Z(\tau_{\min})\), and f is decreasing on \((0,L_1]\),
because \(Z\ge1\). Thus \(f(r+\tau)\le f(\tau)\) and
\(Z(\tau)f(\tau)=\sigma/\tau\).
It follows that the amplified native work is bounded by
\[
 C d_j Z_{\max}.                                       \tag{LCP16}
\]
For an absolutely continuous work density this is ordinary Fubini.
For a continuous compensator or variation measure, the same nonnegative
Tonelli argument is applied to the actual random measure; no anticipative
count is inserted into a stochastic drift.

This bound can pay field-substitution errors of an appropriate exact
ledger. It does NOT bound \(J_M\), which is an immutable physical
row/posterior current rather than one of these native field works.

## 6. Why an exponentially recent fine theorem cannot be inserted

The normalized birth distribution in M is explicit.
In the variable \(u=L-s\in[\tau,L]\), it is proportional to
\[
 f(u)\,du={\sigma\,du\over uZ(u)}.
\]
Equivalently \(r=Z(u)\) has density
\[
 {dr\over r\log[Z(\tau)/Z(L)]},\qquad Z(L)\le r\le Z(\tau).
 \tag{LCP17}
\]
It is uniform in \(\log r\), not concentrated at a single recent age.
Its median has
\[
 r_{\rm med}=\sqrt{Z(L)Z(\tau)},\qquad
 u_{\rm med}=\tau_*e^{-\sqrt{Z(L)Z(\tau)}}.
\]
For fine tau, this is much larger than every fixed power \(\tau^p\).
A fixed old birth strip has normalized mass of order \(1/\log Z\).

Thus a theorem for common exponentially shrinking recent ages does
not apply merely by naming an effective \(h\).
Nor can a separately refitted upper or M-branch Bayes risk upper-bound
the losses of the combined current posterior.

In generic mixing examples an old descendant cohort can have positive
spatial Bayes risk at the fine face. Its \(1/\log Z\) weight alone would
make \(\int R(e^{-z})\,dz\) diverge. The native common-profile hypotheses
might rule out that example, but the required SAME-family scale-weighted
classifier/layer-cake argument must be proved; LCP14 does not supply it.

## 6a. Exact path-weight non-uniform-integrability

There is a further scoped obstruction to a generic path-prior comparison.
Fix one horizon L and a unit-mass original cohort. On the SAME ordinary
path probability space put
\[
 {\mathcal W}_L(c)=\kappa^{-1}\sum_{R_k\le c}f(L-R_k).
\]
The actual additive count has deterministic finite rate \(\kappa\).
Therefore there are almost surely finitely many marked events before L,
and no event occurs exactly at the deterministic time L.
Consequently
\[
 {\mathcal W}_L(L-\tau)\longrightarrow
 {\mathcal W}_L(L-)
 =\kappa^{-1}\sum_{R_k<L}f(L-R_k)<\infty
 \quad\hbox{almost surely as }\tau\downarrow0 .
\]
Each summand is finite on that event; no integrability of the limiting
sum is asserted. In fact Campbell's formula gives
\[
 E{\mathcal W}_L(L-\tau)=w_L(\tau)
       =\sigma\log[Z(\tau)/Z(L)]\longrightarrow\infty .
\]
Thus the normalized actual source weights satisfy
\[
 {{\mathcal W}_L(L-\tau)\over w_L(\tau)}
      \longrightarrow0\quad\hbox{almost surely},\qquad
 E{{\mathcal W}_L(L-\tau)\over w_L(\tau)}=1 .
 \tag{LCP18}
\]
They are NOT uniformly integrable. Otherwise their expectations would
converge to zero. The almost surely finite limiting unnormalized weight
has infinite mean, consistently with monotone convergence.

This is an exact fact about the actual finite-rate marked path, not a
generic unrelated prior example. It rules out an automatic uniformly
integrable or arbitrary-Borel comparison of this normalized path source
family with the ordinary path law. It does not by itself disprove a
native fine budget, a phase-projected comparison, or the SAME-field
horizon-integrated estimates LCP13--16. Those use additional structure
and a different order of integration.

## 7. Exact remaining obligations

The construction has accomplished a literal density-level cancellation
of LKB's adverse top, retained the favorable lower endpoint, preserved
the unchanged coarse face, and produced the critical normalization
\(G_L=Z(1+w_L)\).

The two unresolved gates are:
1. an upper bound for the ACTUAL M physical current \(J_M\), together
   with an explicitly retained share of \(D_{\rm tot}\) if used;
2. a sufficiently strong immutable fine budget for the UNREVEALED
   normalized combined population, or an alternative directly paid
   fine-face selection.

The entire ordinary row at each M descendant is retained.
It is not replaced by the source parent row, a free-flight kernel, a
recent-law approximation, or an independent-label row.
Any such comparison needs its own exact current and error estimate.

All fixed-floor identities precede the native classical/exit limit.
The top additive scale is fixed structurally; no unproved uniformity
over growing source width is invoked. No target resolution is claimed.

Provenance: /root requested a genuine second-population test after the
positive parameter-averaging obstruction. The accumulated source in
LCP1 cancels the top without a refit. /root emphasized retaining its
nonrecent birth distribution and both new gates; Sections 4--5 provide
the further SAME-field horizon--birth estimates.

Version record: v1 6e1af8ead75ecf0c1e804bbe2043d75c50d6338d is preserved. Version 2 adds only Section 6a, the exact actual path-weight non-uniform-integrability statement, at /root's request. The current, native-work estimates and two open gates are unchanged.
