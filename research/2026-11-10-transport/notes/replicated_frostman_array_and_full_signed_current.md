# Replicated positive currents survive every sublinear projection concentration bound

Date: 2026-11-10 UTC. Author: /root/repository_recovery.
Abbreviation: **RFA**. Status: new frozen-prior diagnostic;
independent audit requested.

This tests the proposed repair of the concentrated-current diagnostic
by PTC's native power small-ball estimate. A regular array of smaller
blocks satisfies a uniform Frostman bound, including EVERY normalized
linear phase projection. Nevertheless its full signed Brier current
and bounded-reference power current retain a positive
1/[tau log(e/tau)] scale. The proof controls the complete signed
generator tails and the literal fixed-reference tangent.

A smooth spatial-mask construction also realizes one common exact
FPR row and DNC's frozen native-sized field deficits. It gives NO
positive-age native history, no fixed-horizon CPB work estimate,
and no counterexample to the target. PTC remains valid and useful;
the conclusion is that its small-ball inequality alone does not
exclude replicated current concentration.

## 1. Fixed data and a compact positive-current prototype

Work in d=sigma=1 with
\[
 \nu(dw)=dw/(\pi|w|^2),\qquad
 g_{\rm nat}(v)=\epsilon_g(1+v^2)^{-1},\quad
 \ell(w)=(1+w^2)^{-1},\quad A_0=1/10.
 \tag{RFA1}
\]
The original row below lies in [1/2,7/2]; its natural transformed
row has the global floor (1/4)ell. Thus A_0 is below half this floor.

Fix one BRP reference parameter c in (0,1), exponent p in (0,1),
and its other potential parameters a,gamma in BRP3's strict range.
Write f_ref(r)=1+gamma-gamma r^(-a), and let K be a fixed bounded
smooth probability convolution density with D^2K in L1.
The heavy Student reference of HSR is allowed. The color
regularizer eta is initially fixed in (0,1/2].

Let k_tau be the actual tempered ballistic density. In this
normalization its scaled limit at delta=tau^2 is the Cauchy
density k_*=p_(A_0/2). Let L_* be the normalized Cauchy generator.

We use the compact prototype in CRD/SFR, with q_0=1 and q_1=3.
It can be chosen to have bounded smooth compactly supported
color densities rho_0,rho_1, total mass one and both color masses
positive. Put
\[
 p_i^*=\rho_i*k_*,\quad p^*=p_0^*+p_1^*,\quad
 u^*=p_1^*/p^*,\quad g_i^*=L_*p_i^*.
 \tag{RFA2}
\]
There is j_*>0 such that both
\[
 \begin{split}
 J_B^*&=\sum_i(A_0-q_i)\int h_{B,i}(u^*)g_i^*>j_*,\\
 J_{H,\eta}^*&=\sum_i(A_0-q_i)\int h_{\eta,i}(u^*)g_i^*>j_*,
               \qquad 0\le\eta\le1/2,
 \end{split}
 \tag{RFA3}
\]
where H_B(u)=u(1-u),
H_eta(u)=[u_eta(1-u_eta)]^p, u_eta=(1-eta)u+eta/2, and
h_{H,i}=H+(i-u)H'.

Here is why one prototype can serve both statements. The SFR
low-mode calculation in CRD5, for ANY such smooth strictly
concave H near 1/2, gives the first-order current
\[
 -H''(1/2)(q_1-q_0)B\epsilon/8+O(\epsilon^2)>0.
\]
For H_B and the family H_eta, eta in [0,1/2], the second
derivatives are uniformly negative and the nearby derivatives
are uniformly bounded. Choose the low-mode epsilon small once,
then the real-line compact interval large once, and then the
prototype approximation fine once. CRD's whole-current argument
and SFR's real-line construction preserve the strict margins.

The compact raw color densities may finally be smoothed in L1
inside a fixed slightly larger interval, preserving their masses.
Indeed both k_* and L_*k_* are in L1, and compact translations
of the Cauchy kernel are uniformly comparable to it. Hence the
copied posterior stays uniformly away from zero and one, the
generator densities converge in L1, and the currents in RFA3
are continuous under this approximation, uniformly in eta.
A literal physical bit will be supplied by the phase mask below;
the two prototype densities need not have disjoint supports.

The Cauchy formulas give fixed constants with
\[
 p_i^*(z)\le C(1+z^2)^{-1},\quad
 |g_i^*(z)|\le C(1+z^2)^{-1},\quad
 0<u_*\le u^*(z)\le1-u_* .
 \tag{RFA4}
\]
In particular the full signed generator densities are integrable.

## 2. An array with uniformly bounded small-ball mass

Fix ANY exponent 0<beta<1. Set
\[
 \delta=\tau^2,\quad {\cal L}_\tau^{\rm log}=\log(e/\tau),
 \quad m_\tau=\delta^\beta,\quad
 N_\tau=\left\lfloor\frac{\delta^{-\beta}}
                              {{\cal L}_\tau^{\rm log}}\right\rfloor,
 \quad \omega_\tau=N_\tau m_\tau
                      \sim1/\log(e/\tau).
 \tag{RFA5}
\]
The logarithm in this formula is not an operator. Below
L_tau denotes the actual velocity-to-output generator.

Place N_tau centers x_k on an equally spaced grid in [-1,1],
with spacing s_tau=2/(N_tau+1). Then
\[
 d_\tau:=s_\tau/\delta
       \asymp\delta^{\beta-1}\log(e/\tau)\longrightarrow\infty.
 \tag{RFA6}
\]
For small tau the fixed compact supports of the scaled
prototype blocks are disjoint. The active focal color measures are
\[
 \rho_{i,\tau}^{\rm arr}(y)
 =\frac{m_\tau}{\delta}
       \sum_{k=1}^{N_\tau}\rho_i((y-x_k)/\delta).
 \tag{RFA7}
\]
Their total mass is omega_tau.

The total focal array measure obeys
\[
 \sup_z\int_{|y-z|\le r}
       (\rho_{0,\tau}^{\rm arr}+\rho_{1,\tau}^{\rm arr})(y)dy
       \le C_\beta r^\beta,\qquad r>0,
 \tag{RFA8}
\]
with a constant independent of tau. For r<=delta, a ball meets
at most a fixed number of supports and its mass is at most
C delta^(beta-1)r<=C r^beta. For delta<r<s_tau its mass is
at most C delta^beta<=C r^beta. For r>=s_tau, the number of
intersected blocks is at most C(1+N_tau r), giving
C(delta^beta+omega_tau r)<=C r^beta for r<=1.
For r>=1 use the total mass bound. The fixed support diameter
of rho only changes the constants in these three ranges.

A fixed smooth background density also satisfies the same
r^beta bound. Thus a pure-color smooth background of total
mass 1-omega_tau can be added in two disjoint fixed intervals
far from [-1,1], with each color having a fixed positive mass.
All spatial supports then remain in one fixed compact interval.

## 3. A literal phase bit without velocity concentration

It would be insufficient to put V=0: PTC also controls velocity
and other linear phase projections. We use the following exact
phase lift instead.

Fix a smooth probability density zeta supported in [-1,1].
Let S be a smooth periodic function of period one, valued in
[0,1], with nonempty flat intervals on which S=0 and S=1.
Choose nonnegative smooth periodic masks chi_0,chi_1, not
identically zero, supported strictly inside those respective
flat intervals. Put
\[
 Z_{i,\tau}(y)
 =\int\zeta(v)\chi_i((y-\tau v)/\delta)dv .
 \tag{RFA9}
\]
The means bar chi_i are positive. A bounded periodic primitive
of chi_i-bar chi_i, followed by integration by parts, gives
\[
 |Z_{i,\tau}(y)-\bar\chi_i|
 \le C\delta/\tau=C\tau
 \tag{RFA10}
\]
uniformly in y. Therefore Z_i,tau is bounded above and bounded
strictly below for every sufficiently small tau.

For active color i define the JOINT law in (Y,V) by
\[
 M_{i,\tau}^{\rm act}(dy,dv)
 =\rho_{i,\tau}^{\rm arr}(y)\,
       \frac{\zeta(v)\chi_i((y-\tau v)/\delta)}
                           {Z_{i,\tau}(y)}\,dy\,dv,
 \qquad X=Y-\tau V.
 \tag{RFA11}
\]
Its Y marginal is exactly RFA7. Its total active phase law is
bounded above by
\[
 C(\rho_{0,\tau}^{\rm arr}+\rho_{1,\tau}^{\rm arr})(y)
                                      \zeta(v)\,dy\,dv.
 \tag{RFA12}
\]
On its support S(X/delta)=i, so I is a literal deterministic
function of X. The conditional velocity masks do not change the
desired focal color marginals.

For the background, choose independent X with a fixed smooth
density beta_i in its color's distant interval and V with density
zeta. Give these two backgrounds mass (1-omega_tau)/2 each.
Their positions are also in flat constant color plateaus of the
field constructed below. The complete probability law is denoted
M_tau. It has one compact phase support, independent of tau.

Every normalized scalar linear phase projection satisfies
\[
 \boxed{\quad
 \sup_z M_\tau\{|aX+bV-z|\le r\}\le C_\beta r^\beta,
 \qquad a^2+b^2=1,\quad r>0.
 \quad}
 \tag{RFA13}
\]
Indeed aX+bV=aY+(b-a tau)V. For tau<=1/4, at least one of
|a| and |b-a tau| is bounded below by a structural positive
constant. Under the dominating product measure RFA12, condition
on V and use RFA8 if |a| is bounded below. Otherwise condition
on Y and use the bounded density of zeta, obtaining Cr<=Cr^beta
for r<=1. The backgrounds satisfy the same estimate by their
fixed smooth product densities. For r>=1 the probability bound
suffices.

This is stronger than a small-ball estimate for the focal Y
alone. The constants do not depend on the later alpha or eta.
Adding the common independent copy preserves the focal bound.
For sigma=1, every sublinear exponent furnished by PTC can
therefore be matched by this frozen array. The assertion is
about the inequality, not about realizability as a native law.

## 4. Exact normalized field and FPR row on the support

This section checks the additional frozen DNC premises.

Set theta=alpha/2 and choose C_0 larger than the fixed Lipschitz
norm of S. On an interval containing every active X, define
\[
 A_{\alpha,\tau}=(\delta/C_0)^\theta,\qquad
 e_{\alpha,\tau}=(1-A_{\alpha,\tau})/2,\qquad
 b_{\alpha,\tau}(x)=e_{\alpha,\tau}
                         +A_{\alpha,\tau}S(x/\delta).
 \tag{RFA14}
\]
Cut the periodic pattern at flat points outside the active
support, continue the appropriate constant plateau for a fixed
buffer longer than one, and then use fixed-width monotone
joins of derivative at most one to the distant background
values B alpha^2 and 1-B alpha^2. Continue constantly outside.
The background intervals and buffers can all be chosen once
inside a fixed compact spatial region.

This construction has
\[
 0\le b\le1,\qquad [b]_{C^{\alpha/2}(\mathbb R)}\le1 .
 \tag{RFA15}
\]
For the patterned part, use
A min(1,||S'||_\infty |x-y|/delta)<=|x-y|^theta.
Cutting at flat points preserves the same range and Lipschitz
bound. A segment of length below one cannot meet both the
patterned derivative support and an outer join, because of
the buffers. At an outer join use its Lipschitz bound; for
distances at least one use the range bound. This is the same
normalization mechanism as DNC, now with many transitions.

Take DNC's fixed even nonnegative smooth phi, compactly
supported in [-3,3], equal to v^2 on [-2,2], and c_phi=1/sqrt(5).
Put
\[
 F_{\alpha,\tau}(x,v)
   =b_{\alpha,\tau}(x)+c_\phi\alpha^2\phi(v).
 \tag{RFA16}
\]
Choose B>2(1+c_phi||phi||_infinity) and
alpha log(C_0/delta)->0. For small parameters this field lies
in [0,1] everywhere, is smooth, and has the same normalized
spatial modulus, also after any fixed velocity averaging.

Let H=min(F,1-F) and use the EXACT common FPR selector
\[
 q_{\alpha,\tau}(x,v,w)
 =2-\frac32\psi\!\left(
       \frac{\delta_w^2H(x,v)}
                        {\alpha^2\min(w^2,1)}\right),
 \qquad \psi(z)=z/\sqrt{1+z^2}.
 \tag{RFA17}
\]
It is increment-even and in [1/2,7/2] everywhere. At every
prior point, X is on its bit's flat plateau. For all receiving
velocities, H is either F or 1-F there. Since |V|<=1,
for |w|<=1/4,
\[
 \delta_w^2H=(1-2I)2c_\phi\alpha^2w^2,\qquad
 q_{\alpha,\tau}=1+2I=q_I .
 \tag{RFA18}
\]
This equality uses the common phase row formed from F;
no coefficient is assigned from a hidden tag outside that row.

On the actual prior support b'(X)=0. Therefore
\[
 TF(X,V)=0,\quad {\cal A}_F\le C\alpha^2,\quad
 \int|\Delta F|^2q\,d\nu\le C\alpha^4 .
 \tag{RFA19}
\]
The full natural changed row on this compact incoming velocity
support also has |L_QF|<=C alpha^2 and jump square C alpha^4.
The denominator G+G_y+alpha is at least alpha, so the full
relative entropy energy is at most C alpha^3. These bounds
include all velocity receiving tails.

On an active point G=|F-I|<=e+C alpha^2, while on the
background G<=C alpha^2. Since
e<=C alpha log(C_0/delta) and
omega_tau log(C_0/delta)<=C,
\[
 E_{M_\tau}|F-I|
 +E_{M_\tau}\int\eta_{\rm rec}(y)|F(X,y)-I|dy
 +E_{M_\tau}|\theta_F(X)-I|
 \le C\alpha ,
 \tag{RFA20}
\]
where eta_rec can be the fixed natural Student receiver and
theta_F its velocity average. All phase moments are uniformly
bounded. These are frozen instantaneous statements; no future
transport or source-cohort estimate has been established.

## 5. Uniform cross-block control of the complete copy

Write tilde k_tau(z)=delta k_tau(delta z). CRD8--10, with the
common normalized Cauchy measure, give a finite signed measure
mathscr M_tau satisfying
\[
 \widetilde k_\tau=k_* *{\mathscr M}_\tau,\qquad
 \|{\mathscr M}_\tau-\delta_0\|_{\rm TV}\le C\tau,
 \tag{RFA21}
\]
and, for
\[
 p_i^\tau=\rho_i*\widetilde k_\tau,\qquad
 {\mathscr L}_\tau\varphi
    =\tfrac12\int\delta_z^2\varphi\,\ell(\tau z)\nu(dz),
\]
\[
 \|{\mathscr L}_\tau p_i^\tau-g_i^*\|_1\le C\tau.
 \tag{RFA22}
\]
The difference of the stable and tempered scaled copy Levy
measures has total mass C tau; inverting that compound-Poisson
convolution proves RFA21. It is a SIGNED finite-measure inverse,
not a probability change. RFA22 controls the entire signed
generator, including far receiving outputs.

A naive sum of pointwise O(tau) errors over N_tau blocks would
be inadequate. Instead define the complete stable array
\[
 {\cal P}_{i,\tau}^*(z)
   =\sum_{k=1}^{N_\tau}p_i^*(z-x_k/\delta).
\]
The summable Cauchy tails in RFA4 and the rescaled spacing
d_tau->infinity give
\[
 \sup_z|{\cal P}_{i,\tau}^*(z)|\le C
 \tag{RFA23}
\]
uniformly in N_tau. The actual scaled array is exactly
cal P_i,tau^* *mathscr M_tau. Consequently its ENTIRE uniform
error from the stable array is at most C tau, with no N_tau
factor.

For each fixed R and all k, the other stable blocks contribute
at most C_R d_tau^(-2) on z=x_k/delta+[-R,R]. If P_i denotes
the FULL observed color density, including background, then
\[
 \frac{\delta}{m_\tau}P_i(x_k+\delta z)
   =p_i^*(z)+o(1),\qquad |z|\le R,
 \tag{RFA24}
\]
uniformly in k. The three errors are bounded by constants
times tau, d_tau^(-2), and delta/m_tau, respectively.
The last one bounds the smooth background, whose convolution
density has a uniform supremum bound.

Since m_tau/delta=delta^(beta-1)->infinity,
P is large on each local block scale. But S_ref=K*P is bounded
by ||K||_infinity globally. Thus for the LITERAL full reference
\[
 Q_{\rm ref}=cP+(1-c)K*P,\qquad
 r=Q_{\rm ref}/P,
\]
\[
 u(x_k+\delta z)\to u^*(z),\qquad
 r(x_k+\delta z)\to c
 \tag{RFA25}
\]
uniformly in k on each fixed compact z interval. No separate
posterior for an isolated block is substituted into the current.

## 6. The complete ideal signed current adds

First compute the ideal frozen tangent
\[
 \dot P_i=(A_0-q_i)L_\tau P_i,\qquad
 L_\tau\varphi=\tfrac12\int\delta_{\tau w}^2\varphi\,
                                             \ell(w)\nu(dw).
 \tag{RFA26}
\]
This is a calculation device; the actual common FPR row is
compared to it in Section 7.

For the bounded-reference functional, its FULL derivative is
\[
 \begin{split}
 {\mathfrak J}^{\rm id}_{\eta,\tau}
 ={}&\sum_i\int
  [h_{\eta,i}(u)f_{\rm ref}(r)
       -H_\eta(u)(r-c)f_{\rm ref}'(r)]\dot P_i\\
 &+(1-c)\int H_\eta(u)f_{\rm ref}'(r)\,K*\dot P.
 \end{split}
 \tag{RFA27}
\]
This is CRD3. In particular dot Q_ref includes BOTH c dot P
and (1-c)K*dot P. Its common supporting-plane defect and
negative color square are contained in this full derivative.

The smooth background tangent has L1 norm at most C tau:
translations can be moved onto its fixed smooth spatial
density before the velocity and copy convolutions.
Also
\[
 \|K*\dot P\|_1
 \le C\|L_\tau K\|_1\le C\tau
 \tag{RFA28}
\]
because the total mass is one and K has two L1 derivatives.
Thus these complete terms contribute O_eta(tau).

For each active block the exact generator scaling gives its
density tangent as
\[
 \frac{m_\tau}{\delta\tau}
        (A_0-q_i){\mathscr L}_\tau
                         p_i^\tau((o-x_k)/\delta).
\]
Its coefficient in RFA27 is bounded globally for fixed eta.
On every fixed local compact it converges UNIFORMLY IN k
to f_ref(c)h_eta,i(u^*) by RFA24--25.
Use the L1 convergence RFA22 first; then truncate the fixed
integrable tail of g_i^*; then use that uniform local convergence.
Averaging the N_tau identical estimates yields
\[
 \boxed{\quad
 \frac{\tau}{\omega_\tau}
       {\mathfrak J}^{\rm id}_{\eta,\tau}
       \longrightarrow f_{\rm ref}(c)J_{H,\eta}^*>0 .
 \quad}
 \tag{RFA29}
\]
The background/reference error becomes
O_eta(tau^2/omega_tau)->0. The generator L1 error becomes
O_eta(tau), independently of N_tau. This proves additivity
for the FULL signed current, not merely for its covariance.

The identical argument for the Brier perspective, without a
reference coordinate, proves
\[
 \frac{\tau}{\omega_\tau}{\cal T}^{\rm id}_{B,\tau}
                       \longrightarrow J_B^*>0.
 \tag{RFA30}
\]

## 7. The exact common natural/FPR row has the same leading current

On the support of M_tau, RFA18 gives the common original row
q_i for |w|<=1/4. Its actual natural transform is
\[
 Q_{\rm row}(X,V,w)
       =q_{\alpha,\tau}(X,V,w)
                      \frac{g_{\rm nat}(V+w)}{g_{\rm nat}(V)}.
\]
Compare it with q_i ell(w). Uniformly on the compact incoming
velocity support, their difference R_i has
\[
 |R_i^{\rm even}(w)|\le C|w|^2,\qquad
 |R_i^{\rm odd}(w)|\le C|w|,\qquad |w|\le1/4,
 \tag{RFA31}
\]
and uniformly bounded integrated absolute tails on |w|>1/4.
The original FPR row on a supported plateau is independent
of alpha: its alpha^2 cancels in RFA17. The remaining large
marks are bounded, not replaced by q_i.

For fixed eta, the complete composite color derivatives A_i
of the reference functional satisfy
\[
 \|A_i\|_\infty\le C_\eta,\quad
 \|D_oA_i\|_\infty\le C_\eta/\delta,\quad
 \|D_o^2A_i\|_\infty\le C_\eta/\delta^2 .
 \tag{RFA32}
\]
Indeed all positive-copy color and total densities have the
relative first and second scores of k_tau; the same holds
for their positive convolution reference. The regularized
BRP coefficients are smooth with bounded relevant derivatives,
and K* preserves the resulting bounded derivative estimates.
The Brier coefficients obey the same bounds with a fixed
structural constant.

Pair R_i^even against the second output difference and R_i^odd
against the first antisymmetric output difference. Since
tau/delta=1/tau, the absolute error per unit incoming mass is
bounded by
\[
 C_\eta\left[
 1+\int_0^{1/4}
        r\min(1,r/\tau)\frac{dr}{r^2}\right]
 \le C_\eta[1+\log(e/\tau)] .
 \tag{RFA33}
\]
The O(r^2) even term is integrable uniformly; the displayed
logarithm comes from the odd term. The entire physical tail
is bounded using the supremum coefficient and its actual
finite rate. No receiving mark is deleted.

This comparison is made using the TOTAL current derivatives,
including the adjoint reference term. It therefore retains
the literal reference tangent under the actual row as well.
The kinematic flight cancels the explicit ballistic derivative,
also for the correlated nonzero velocities in RFA11.

Because omega_tau~1/log(e/tau),
\[
 \frac{\tau}{\omega_\tau}
        C_\eta[1+\log(e/\tau)]\longrightarrow0 .
\]
Thus RFA29--30 hold for the ACTUAL common natural/FPR frozen
currents:
\[
 \boxed{\quad
 {\mathfrak J}_{\eta,\tau}
       \sim f_{\rm ref}(c)J_{H,\eta}^*
                          \frac{\omega_\tau}{\tau},
 \qquad
 {\cal T}_{B,\tau}\sim J_B^*\frac{\omega_\tau}{\tau}.
 \quad}
 \tag{RFA34}
\]
The first asymptotic is for each fixed eta. Its direction is
the complete copy-minus-physical density tangent at the frozen
prior, not the derivative of the family tau maps to M_tau.

## 8. Risk and live-field versions

Let R_tau be the copied immutable-bit Brier risk. Homogeneous
concavity gives a lower bound by the sum of the individual
active risks. For an upper bound, use each active block's
own optimal decoder in its Voronoi interval and the appropriate
constant bit near each distant background support.

An active output leaves its own interval only if
|Z+W_tau/delta| exceeds a fixed multiple of d_tau.
The compact Z support and RFA21 imply that this probability
is at most C/d_tau+C tau: compare to the Cauchy tail and
then use total variation. Background misclassification has
probability O(tau^3), by the actual finite second moment
E W_tau^2=C tau^3 and fixed spatial separation. Hence
\[
 R_\tau=\omega_\tau R_*+o(\omega_\tau),\qquad
 R_*=\int p^*u^*(1-u^*)>0 .
 \tag{RFA35}
\]
There is no separate-posterior decomposition of the actual
current in this risk argument; it is an explicit bounded
decoder used only for the upper risk bound.

The smooth live field in Section 4 has
|F-I|<=e+C alpha^2 uniformly on the prior and
E|F-I|<=C alpha. The relative copy estimates imply that its
own posterior and its first two scaled derivatives approach
the bit posterior as alpha tends to zero at each fixed tau.
The full natural-row generator applied to the copy has
L1 size at most C/tau. Thus the difference of the frozen
live-field and bit current is at most
C_eta(e+alpha^2)/tau; the Brier version has a fixed constant.
Choose alpha sufficiently small at each tau, for example
requiring C_eta alpha log(e/tau)^2 to tend to zero.
This retains RFA34--35 for the OWN live-field posterior.

The actual additional live-field terms are also negligible:
on the prior, TF=0 and |L_QF|<=C alpha^2, while
\[
 |\Delta F|\le C\alpha^2\min(|w|,1),\qquad
 |\Delta_{\tau w}D|\le C_\eta\min(1,|w|/\tau).
\]
The full reverse jump cross is therefore bounded by
C_eta alpha^2[1+log(e/tau)], and its actual BV pairing by
C_eta alpha^2. These are negligible compared with
omega_tau/tau on the chosen diagonal. All physical receiving
tails and the live-field cross are included.

For the bounded-reference potential one may also choose
eta_n down to zero, then tau_n down to zero sufficiently
rapidly that the error in RFA34 is below half its positive
uniform prototype margin, and then alpha_n down to zero
so that the live-field errors just described are negligible.
The Frostman constants, compact phase support, normalized
spatial modulus and O(alpha_n) frozen native deficits remain
uniform. BRP's bound
\[
 \int\Psi_{\eta_n}\le C(R_{\tau_n}^p+\eta_n^p)
\]
then makes the static fine potential tend to zero. This
diagonal asserts no prescribed quantitative eta(tau) law.

## 9. Exact conclusion and the remaining native restriction

For every fixed 0<beta<1, this family has:

- one fixed compact phase support and uniformly bounded moments;
- a literal phase bit and a single common increment-even FPR row;
- uniform r^beta concentration for EVERY normalized linear
  phase projection, before the common copy, and for the focal
  output after that copy;
- total copied risk asymptotic to R_*/log(e/tau);
- a positive FULL signed Brier current asymptotic to
  J_B^*/[tau log(e/tau)];
- the analogous positive full bounded-reference current,
  with its complete reference tangent and signed defect;
- the optional smooth own-field realization and frozen DNC
  modulus, receiving, curvature, drift and entropy budgets.

The array does not violate the power concentration inequality:
each block has only O(delta^beta) mass. The active mass is
spread over N_tau well separated blocks. The density within
each block still grows like delta^(beta-1), which is precisely
why the independent fixed-reference contribution becomes
negligible there. A power small-ball upper bound below
dimension one does not bound that local density ratio.

Therefore PTC's concentration estimate ALONE cannot repair
a universal frozen-prior integrable-clock bound for the
remaining current. In particular the Brier ratio is still
of order 1/tau. For each fixed regularizer the bounded
reference potential is uniformly bounded, while its current
is at least c/[tau log(e/tau)], also incompatible with a
generic integrable linear clock on this frozen class.

None of these snapshots has been propagated for a structural
physical horizon. The steep spatial transitions are avoided
only by the selected frozen prior; no claim is made that an
actual future avoids them or spends little native work there.
The prior is not a genuine product source, and no exact
BSC recent/cohort equation is supplied. DTE's explicit
temporal obstruction and the full CPB folded history remain
additional native information which this construction does
not satisfy. The unrestricted target remains unresolved.

## Exact evidence and continuation

- CRD, concentrated_fixed_reference_power_current_diagnostic.md,
  36c0e1aa2777178d787ba37574583f1f8332a8d8; independent audit
  7c347b92ea58fe498afccdb174c9accefe501430. RFA21--22 reuse
  its exact all-mark signed inverse, not a weak-copy limit.
- SFR v2, nonuniform_density_signed_current_refinement_obstruction.md,
  0f7147e2882bfee47f10c80b645d672b03ada6af; audit
  516f3ecb324f7a922df3a7bfefbf16b695adf3ef.
- DNC, diluted_fpr_cauchy_current_with_frozen_native_deficits.md,
  33a3ec774873e748fc2344ae209a381696b9b25a, for the exact
  field/selector and frozen-deficit calibration reconstructed here.
- BRP, bounded_one_sided_reference_power_potential_and_source_payment.md,
  eac97c5503aef4ae3a4c8e34e9c179c865c9896e; audit
  2e53881f19054c0486183929a91fc4583939f371.
- TBC f23d3bc7796fb18dc49b423d1a43ad40fd456cfc and
  DOP 998d6c31f1610640cf7a01d08b6c8466d52ad052 for the
  actual copy scores, natural odd part and complete tail rate.
- PTC, research/2026-10-28-continuation/
  source_power_terminal_projection_concentration.md,
  b2e48bd3e2adf15c23fc469d1f9b6860b004ccca, read completely;
  archived audits e186a2682c2534d91c2c9efce5d7206a1a6d5408
  and 42a7a25cae5f99aa48b277d21672b37f973daebf.
- LFC v2 df1a5eba2e069c9084e513f7fdac5e80701ea37e and
  BLF ac8cd75cd6697e1f0ecc2d3b5ca778bdd5cd1a46 for the
  additional own-field cross/BV terms and their exact signs.
- DTE, positive_age_focal_concentration_and_diluted_block_temporal_obstruction.md,
  796e3062c681ca3af1b1ebdfe50ec99437fca374, is a concurrent
  temporal test; no statement from its continuation proof
  is used to establish this frozen construction.

Next executable action: independently audit the array inverse
bound without an N_tau loss, the all-projection phase mask,
the full-reference generator summation and the FPR row
comparison. A closing native current estimate must use
actual chronological compatibility beyond these instantaneous
Frostman and field conditions.

Written and uploaded through the functioning GitHub connector
while the local executor remains unavailable. No numerical
experiment or unavailable local execution is claimed.
