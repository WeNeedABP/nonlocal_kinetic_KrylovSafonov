# An integrated logarithmic fine-face budget reaches the coefficient-one clock

Date: 2026-11-10 UTC. Author: /root/transport_alternative.
Abbreviation: **LFB**.
Status: new auxiliary fine-face bound and CONDITIONAL endpoint closing
criterion; independent audit requested. Version 2 explicitly defines the
immutable Brier functional and the nonnegative remainder clocks. Version 1,
b17bf2b3590aa298cf508f18c7fceee4205429d7, is preserved at
../versions/integrated_logarithmic_fine_budget_and_critical_clock_v1.md.
No heterogeneous-current estimate is proved.

CBF's classifier proof contains more information than its pointwise
C/log fine risk bound. Keeping the actual level-set tail and integrating
over logarithmic copy scales gives a finite total risk budget.
For a FIXED actual ordinary/recent mixture, this permits an endpoint
comparison clock with coefficient one. The physical signed current
bound required for that comparison remains open.

## 1. The same fixed actual population at every copy scale

Fix h_0 in (0,1] and the actual natural GSR ordinary/recent mixture
Xi_(h_0). Keep its original immutable bit I, the true stopped live
field F, un-stopped phase continuation, and revealed original birth
coordinate s. Keep the one common birth restriction used for the
positive coarse face. All source receivers, actual exit jumps and
postexit freezing have the established CWF/CGD conventions.

For each physical age c let M_(alpha,c) denote this SAME finite
cohort, of mass at most one. Let theta_alpha(t,x) be the common
deterministic spatial decoder. The exact native estimates are

\[
 |\theta_\alpha(t,x)-\theta_\alpha(t,y)|
 \le e^{C_1\alpha}|x-y|^{\alpha/(1+\sigma)},\qquad
 \int_0^{A}\int|\theta_\alpha(s+c,x)-I|\,dM_{\alpha,c}\,dc
                                                    \le C\alpha ,
 \tag{LFB1}
\]
\[
 \int_0^{A}\int|F_c-I|\,dM_{\alpha,c}\,dc\le C\alpha .
 \tag{LFB2}
\]

They hold after the prescribed classical/true-exit passage.
At fixed alpha the residual errors must be retained until that
passage, exactly as in CBF and CGD.

Let L in [L_0,2L_0], with 2L_0<=A, and observe, at c=L-tau,

\[
 O_{L,\tau}=X_c+\tau V_c+W_\tau^{copy}.
 \tag{LFB3}
\]

The genuine TBC noise and actual moments give CBF3 with displacement
exponent one: for some fixed beta>0,

\[
 \int_{L_0}^{2L_0}E|\tau V_{L-\tau}+W_\tau^{copy}|^\beta\,dL
                                                    \le C\tau^\beta .
 \tag{LFB4}
\]

The displacement may be correlated with the physical tag and position.
No independence between the latent V and I is needed.

Write p_I=E[I|s,O] and define the homogeneous BINARY BRIER risk

\[
 B^I_{\alpha,L}(\tau)=\int P(y)p_I(y)(1-p_I(y))\,dy\,ds.
\]

This specifies the squared-loss Bayes functional, not the minimum
misclassification error; the latter is an upper bound used by the
classifier argument below. Let B^F denote the analogous functional
of the live-field posterior u=E[F|s,O]:

\[
 B^F_{\alpha,L}(\tau)=\int P(y)u(y)(1-u(y))\,dy\,ds .
\]

Use bars to denote integration over L, for example
bar B^F_alpha(tau)=int B^F_(alpha,L)(tau)dL.
No cohort or birth fiber is divided out.

The fixed h_0 is essential here. A scale-dependent age h(tau) would
change the latent prior as z changes, and the layer-cake argument
below would require a new uniform same-prior estimate.

## 2. The classifier yields an integrated logarithmic-scale bound

Choose fixed z_0 sufficiently large that e^(-z_0)<=L_0/2.
Fix 0<c_*<1+sigma and put Z_max=c_*/alpha.
For z in [z_0,Z_max], set

\[
 \tau=e^{-z},\qquad
 \varepsilon_z=\frac{\alpha z}{16(1+\sigma)}\le1/16.
\]

The two CBF level sets of theta at heights epsilon_z and
1-epsilon_z are separated by at least C exp(-z/4).
The nearer-set classifier is correct whenever its incoming point
belongs to its own level set and the actual displacement is less
than one third of this separation.

Retain the exact bad-level probability, instead of applying Markov
to it at each z. The CBF proof gives

\[
 \begin{split}
 \overline B^I_\alpha(e^{-z})
 &\le C\int_{L_0}^{2L_0}
       \int 1_{\{|\theta_\alpha(s+L-e^{-z},x)-I|
                          >b\alpha z\}}\,
                          dM_{\alpha,L-e^{-z}}\,dL
                          +C e^{-b_1z},
 \end{split}
 \tag{LFB5}
\]

where b=1/[16(1+sigma)] and b_1>0 are fixed. Empty level sets are
handled exactly as in CBF: their wrong color is already counted
in the displayed bad-level term.

For each z change variables c=L-e^(-z). Its interval is contained
in the ONE fixed physical strip [L_0/2,2L_0]. Tonelli and layer cake
therefore give

\[
 \begin{split}
 &\int_{z_0}^{Z_{\max}}
    \int_{L_0}^{2L_0}
       \int1_{\{|\theta_\alpha(s+L-e^{-z},x)-I|>b\alpha z\}}
                            dM_{\alpha,L-e^{-z}}\,dL\,dz\\
 &\quad\le\int_{L_0/2}^{2L_0}
        \int\int_{z_0}^{Z_{\max}}
             1_{\{|\theta_\alpha(s+c,x)-I|>b\alpha z\}}
                                          dz\,dM_{\alpha,c}\,dc\\
 &\quad\le \frac1{b\alpha}
       \int_{L_0/2}^{2L_0}
           \int|\theta_\alpha(s+c,x)-I|\,dM_{\alpha,c}\,dc
 \le C .
 \end{split}
 \tag{LFB6}
\]

The exponentially small displacement term is integrable in z.
Thus the IMMUTABLE risk has the stronger bound

\[
 \int_{z_0}^{c_*/\alpha}
       \overline B^I_\alpha(e^{-z})\,dz\le C .
 \tag{LFB7}
\]

For the live field, the function u(1-u) is 1-Lipschitz on [0,1].
Conditional expectation gives at each L,tau

\[
 |B^F_{\alpha,L}(\tau)-B^I_{\alpha,L}(\tau)|
                 \le E_{M_{\alpha,L-\tau}}|F-I|.
\]

Using LFB2 and the same common physical strip, its integral over z
is at most C alpha Z_max<=C. Consequently

\[
 \boxed{\qquad
 \int_{z_0}^{c_*/\alpha}
          \overline B^F_\alpha(e^{-z})\,dz\le C .
 \qquad}
 \tag{LFB8}
\]

This is an actual same-law integrated fine-face budget. It is not
an entropy-current estimate or an assumption about a posterior
gradient. It neither differentiates the spatial decoder nor
changes the physical observation.

## 3. Endpoint improvement for the existing power potential

First keep the exact BRP potential exponent p in (0,1) and all
other parameters fixed. Let eta=sqrt alpha, constant along each
characteristic. CGD gives the same residual

\[
 {\cal H}_{1/2}={\cal Z}-\tfrac12{\cal D}_{common}
\]

and native error measure of averaged mass O(alpha^(p/2)).
The fine potential obeys

\[
 \overline E_\alpha(e^{-z})
       \le C\{[\overline B^F_\alpha(e^{-z})]^p+\eta^p\}.
 \tag{LFB9}
\]

Jensen is applied over the same finite L/birth/output measure;
its total mass has a fixed bound.

Choose two fixed exponents

\[
 0<r_0<r_1<1/2,\quad
 Z_-= \alpha^{-r_0},\quad Z_+=\alpha^{-r_1},\quad
 \tau_{\min}=e^{-Z_+},\quad
 D_\alpha=\log(Z_+/Z_-)
                       =(r_1-r_0)\log(1/\alpha).
 \tag{LFB10}
\]

For small alpha, this entire logarithmic-scale interval is inside
the range of LFB8. The minimum floor tau_min is fixed BEFORE
the original classical and true-exit errors are removed.

Suppose, still conditionally, that the ACTUAL residual satisfies

\[
 {\cal H}_{1/2,\alpha,L}(\tau)\,d\tau
 \le\left[A_{\alpha,L}(\tau)
       +\frac{p}{\tau\ell(\tau)}\right]
             E_{\alpha,L}(\tau)\,d\tau+de_{\alpha,L}(\tau),
 \quad
 \ell(\tau)=\log(e\tau_*/\tau),
 \tag{LFB11}
\]

on [tau_min,L], with fixed tau_*>=max(1,2L_0).
Here A_(alpha,L)>=0 (or it is replaced by its positive part), e is a
nonnegative finite measure, and the complete extra-error condition is

\[
 {\mathfrak e}_{p,\alpha}:=
 \int_{L_0}^{2L_0}\int_{[\tau_{\min},L]}
                 \ell(\tau)^p\,de_{\alpha,L}(\tau)\,dL
                                      \longrightarrow0.
 \tag{LFB12}
\]

Assume first the total A-clock is uniformly bounded in L and alpha.
Gronwall from EACH deterministic floor e^(-z), Z_-<=z<=Z_+,
followed by integration in L, gives

\[
 \overline E_\alpha^{coarse}
 \le C z^p\{[\overline B^F_\alpha(e^{-z})]^p+\eta^p\}
       +C Z_+^p\alpha^{p/2}
       +C{\mathfrak e}_{p,\alpha}.
 \tag{LFB13}
\]

The native error has its full worst-case amplification Z_+^p.
The extra error uses its actual location-sensitive weight.

Average LFB13 with the probability measure dz/(D_alpha z).
Holder's inequality with this logarithmic measure and LFB8 give

\[
 \begin{split}
 \frac1{D_\alpha}\int_{Z_-}^{Z_+}
       [z\overline B^F_\alpha(e^{-z})]^p\,\frac{dz}{z}
 &\le \frac1{D_\alpha^p}
       \left[\int_{Z_-}^{Z_+}
                   \overline B^F_\alpha(e^{-z})\,dz\right]^p\\
 &\le C D_\alpha^{-p}.
 \end{split}
 \tag{LFB14}
\]

The regularizer term is at most eta^p Z_+^p. Therefore

\[
 \boxed{\quad
 \overline E_\alpha^{coarse}
 \le C D_\alpha^{-p}
       +C\alpha^{p(1/2-r_1)}
       +C{\mathfrak e}_{p,\alpha}\longrightarrow0 .
 \quad}
 \tag{LFB15}
\]

This contradicts the same positive coarse product-birth face.
Thus, with this integrated fine information, the coefficient
kappa=p is sufficient, whereas CGO's use of only the pointwise
fine bound required kappa<p. CGO's stated optimization within
its pointwise power bounds is not contradicted; LFB8 is extra
information from the same classifier proof.

No fine floor has been selected after j or after inspecting an
individual trajectory. The argument averaged a fixed compact
interval of positive floors after proving all their same-law
identities above one previously fixed tau_min.

## 4. The unregularized Brier current has the required native reduction

There is a simpler endpoint potential which needs no reference and
no color regularizer:

\[
 \Psi_B(P_0,P_1)=\frac{P_0P_1}{P_0+P_1}
                   =P u(1-u).
 \tag{LFB16}
\]

Its raw derivatives are phi_0=u^2, phi_1=(1-u)^2, with
D_B=phi_1-phi_0=1-2u. The exact homogeneous supporting-plane
defect is

\[
 {\mathfrak D}_B(Y\mid Y')
          =P(u-u')^2 .
 \tag{LFB17}
\]

This is obtained by substituting phi_i(u') in
sum_i P_i phi_i(u')-Psi_B(Y); no ratio of sender and receiving
total masses appears. A third reference coordinate can simply
be ignored: Psi_B has zero derivative in that coordinate.

Use BRCI's actual sender densities G_i and structural common
coefficient a(w), and write Z_i=G_i-a(w)P_i>=0.
Its full homogeneous current is

\[
 {\cal Z}_B-{\cal D}_{B,common}
 =\int\!\!\int\!\!\int
   \left\{\sum_i Z_i(y,w)
         [\phi_i(u(y))-\phi_i(u(y+\tau w))]
       -a(w)P(y)|\Delta_{\tau w}u(y)|^2\right\}
                                       \nu(dw)\,dy\,ds .
 \tag{LFB18}
\]

All physical natural-row tails and the true copy subtraction are
inside G_i. There is no smooth-reference error for this potential.

Restore the true stopped live field F. Its exact cross is
+2 E[Q_row Delta F Delta u], as in LFC.
For small marks, Q_row<=C a(w), so conditional Cauchy--Schwarz
and Young give

\[
 |{\rm cross}(y,w)|
 \le\tfrac12 a(w)P(y)|\Delta u(y)|^2
                         +C\,{\cal B}(y,w),
 \qquad |w|\le1 ,
 \tag{LFB19}
\]

where B(y,w)=E[Q_row |Delta F|^2 k_tau(y-X-tau V)]
is the actual bracket density. The native bracket pays its
L/tau integral by C alpha. Thus half the common defect is retained.

For |w|>1, |Delta D_B|<=2 and the full natural jump rate is
uniformly bounded. The same complete large-mark Cauchy--Schwarz
bound as CGD gives C sqrt alpha. The actual field BV pairing
costs C alpha Phi_sigma(alpha), since |D_B|<=1.
The original exit receiver is kept and F is frozen after exit.

The fixed-age reverse source is bounded above by B^F/h_0:
Psi_B is nonnegative, homogeneous and concave, so the same
supporting-plane argument as CGD10 applies to its actual extended
birth and recent vectors. It uses the true postreset F and
does not replace it by I. There is no h' term.

Consequently the exact Brier upper comparison is

\[
 d B^F_{\alpha,L}
 \le\left[
      {\cal Z}_{B,\alpha,L}
        -\tfrac12{\cal D}_{B,common,\alpha,L}
        +C_{h_0}B^F_{\alpha,L}\right]d\tau+dR^B_{\alpha,L},
 \tag{LFB20}
\]
\[
 \int_{L_0}^{2L_0}R^B_{\alpha,L}([\tau_{\min},L])\,dL
       \le C\{\alpha+\sqrt\alpha+\alpha\Phi_\sigma(\alpha)\}
       \le C\sqrt\alpha .
 \tag{LFB21}
\]

This is proved directly at p=1; it is not a limit of BRP's strict
p<1 reference-concavity constants. Positive-floor PV legality
follows from the same TBC relative scores and the natural row's
paired small-mark/complete-tail bounds. No derivative of q is taken.

## 5. A coefficient-one logarithmic clock is a sufficient OPEN premise

Suppose the actual Brier residual in LFB20 satisfies

\[
 \left[{\cal Z}_{B,\alpha,L}
        -\tfrac12{\cal D}_{B,common,\alpha,L}\right]d\tau
 \le\left[A_{\alpha,L}(\tau)
       +\frac1{\tau\ell(\tau)}\right]
          B^F_{\alpha,L}(\tau)\,d\tau
                              +de_{\alpha,L}(\tau),
 \tag{LFB22}
\]

where A_(alpha,L)>=0 and e is a nonnegative finite measure, with

\[
 {\mathfrak e}_{1,\alpha}:=
 \int_{L_0}^{2L_0}\int_{[\tau_{\min},L]}
                   \ell(\tau)\,de_{\alpha,L}(\tau)\,dL
                                           \longrightarrow0.
 \tag{LFB23}
\]

This is an UNPROVED signed-current inequality on the actual
fixed-horizon native family, with its remaining half defect.

Repeating the preceding comparison with p=1, now without eta,
gives the explicit coarse bound

\[
 \boxed{\quad
 \int_{L_0}^{2L_0}B^F_{\alpha,L}(L)\,dL
   \le \frac{C}{(r_1-r_0)\log(1/\alpha)}
       +C\alpha^{1/2-r_1}
       +C{\mathfrak e}_{1,\alpha}\longrightarrow0 .
 \quad}
 \tag{LFB24}
\]

The initial genuine product birth gives a uniformly positive
coarse Brier face, so LFB22--23 would close this native
contradiction route. The fixed coefficient ONE, not merely
a coefficient strictly below one, is therefore admissible
at this improved interface.

For example r_0=1/8 and r_1=1/4 are legal. An unweighted extra
error mass o(alpha^(1/4)) on this common interval implies
LFB23, but the weighted condition is weaker when the error is
supported away from the fine endpoint.

No conclusion for a coefficient larger than one follows from
LFB8 and these estimates alone. No such current estimate,
including the coefficient-one case, has been proved here.

## 6. Tight horizon clocks, native order, and comparison scope

Uniform boundedness of the remainder clock in L is again
unnecessary. It suffices that

\[
 a_{\alpha,L}=\int_{\tau_{\min}}^L A_{\alpha,L}(\tau)\,d\tau
\]

is uniformly tight in L. For a fixed threshold K use the ONE
good horizon set {a_(alpha,L)<=K}. It works for EVERY fine
floor averaged in Sections 3 and 5, because all those floors
are above the common tau_min.

On this set all comparison constants are at most C e^K.
The integrated fine budget and native/extra error bounds on
that set are at most their nonnegative whole-strip bounds.
The coarse Brier risk is uniformly bounded by its cohort
mass divided by four; the BRP potential is likewise uniformly
bounded by a fixed multiple of its mass. Therefore the
discarded horizon set carries at most C_E times its Lebesgue
measure of the coarse face. First let alpha tend to zero at
fixed K, then let K tend to infinity. The tightness argument
from CGO applies without conditioning the physical law.

All potential parameters and the fixed source age h_0 are
chosen before the native limit. For each alpha, fix Z_-,Z_+
and the positive minimum floor tau_min before removing the
classical, inner-cutoff and true-exit errors. Their uniform
positive-floor identities can then be integrated over the
finite z interval. The layer-cake bounds use only nonnegative
same-law terms and the established linear spatial/phase
fidelity. Finally take alpha to zero. No rate for j(alpha),
no varying-age prior, and no derivative of the limiting
spatial classifier is assumed.

The new established result is the integrated logarithmic
fine Brier budget and its exact endpoint comparison interface.
The unresolved mathematical action is to prove LFB22 (or its
power analogue LFB11) using actual native transport/source
compatibility while retaining the complete signed sender
and the remaining common defect. A frozen-prior calculation
does not provide that estimate.

## Sources and provenance

- CBF, Correlated ballistic observations have a quantitative logarithmic
  fine face, 938529b7a5bb5f0cd8a5a514b8c591de0e652fa2, matching audit
  9f8af6b52c76020c67495b8534e8c2d90d712140: exact classifier,
  observed birth/time geometry and correlated displacement bound.
- CGD, regularized_color_gradient_defect_and_floor_independent_live_payment.md,
  339b9379c796492031a1436546be9062e866fc4d, audit
  185752ba1ffbb634798906207515c049f4d294a7: actual small/large
  cross payment and full fixed-age source.
- BRCI, bounded_reference_exact_current_and_native_closing_interface.md,
  f2cdcb0798bb547a06b8761f67ddaaaa61b6386a, audit
  55493b9f4c43dde9735a3b2ef4f8070ebe8767f8: exact full senders,
  common structural defect, PV convention and native coarse face.
- CGO, subcritical_logarithmic_clock_and_optimized_native_floor.md,
  c803b5d3eb2d358bc4b5345ff21143fd3bada4ed, root audit
  fefa8ea41906104c726a59359e58b8173e6f621b: the preceding
  pointwise-fine optimization and horizon-clock tightness.
- The earlier LSP source fc5d60fc9df3e06617f88ccbd0804a31ef7549d0
  and LCG 93a2e1a14c9b11f5b65b015c3963ac207eb4b2a4 were checked.
  LSP uses a weaker tail-truncated spatial fidelity. LCG concerns
  a distinct entropy current with an unpaid posterior-gradient
  level pairing. LFB differentiates neither such pairing nor
  the spatial level indicator; it integrates classifier errors.

The layer-cake/logarithmic-scale improvement was derived here
and independently checked algebraically by /root before freezing.
Written through the functioning GitHub connector during the local
executor outage. No local numerical execution is claimed.
