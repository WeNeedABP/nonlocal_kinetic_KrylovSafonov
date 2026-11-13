# Postsource time scores of the unrestricted binary posterior are uniformly integrable

Date: 2026-11-13 UTC. Author: /root/native_communication.
Abbreviation: **PRC-T**, version 2.
Status: proved auxiliary physical time-score lemma and, through BUI,
a full-time corollary for the actual first-source family; independent audit requested.
The author and /root/current_bound independently identified the truncated-mark
argument. Section 5 retains the generic active-source limitation; Section 6
uses BUI's exact actual-source chronology to pay it.

## 1. Exact scope

Use PRC-L's original full population, immutable bit I and unrestricted
binary posterior u(T,t,O), with fixed epsilon>0 and tau=T-t.
Restrict physical time to an interval AFTER the first-source strip:
t>b, where the forward source B_t vanishes. The artificial terminal T
and all physical/horizon integration intervals are bounded as before.
The original even row is uniformly bounded; no phase derivative of q
is used. The parent population mass is uniformly bounded.

PRC-L gives L1 absolutely continuous output densities p_0,p_1.
After choosing their pointwise absolutely continuous versions by
Fubini, the quotient u=p_1/p has an a.e. time derivative wherever
p>0. At positive population mass, p is everywhere positive.
This lemma concerns the BINARY posterior with an immutable target.
It does not assert the same uniform time estimate for the posterior
of the explicitly time-dependent harmonic field U.

## 2. Finite physical marks give relative Lp density derivatives

For R>=1, split the physical density derivative as
\[
 \partial_t p_i=A_i^{\le R}+A_i^{>R}.
\]
There is no source term on the stated interval. Use the same observation
kernel K_t of PRC-L and its exact kinetic cancellation.

For every finite p_*>1 and fixed R,
\[
 \boxed{\quad
 \int p(O)\left|{A_i^{\le R}(O)\over p(O)}\right|^{p_*}dO
       \le C_{\epsilon,R,p_*}\,M_t(1).
 \quad}                                                   \tag{PCT1}
\]
Here and below the zero-density convention is irrelevant on the
positive population.

For clarity, this bound follows directly from the actual kernel,
not from an assumed derivative of the posterior or physical row.
On |w|<=1, use the paired Taylor formula for
K(v+w)+K(v-w)-2K(v), with its factor |w|^2. Each second velocity
derivative of K at v+s w, divided by K(v), is bounded by:
a bounded ground ratio; a bounded shifted relative rho derivative;
a Gaussian shift likelihood; and a fixed polynomial in the shifted
Gaussian variable, with powers of tau/epsilon. Conditional Jensen
under the g-weighted parent and Gaussian/receiver law bounds every
finite moment uniformly for |s w|<=1. The integral
int_(|w|<=1)|w|^2 nu is finite.

On 1<|w|<=R, the ground ratio g(v+w)/g(v) is bounded by a constant
depending only on R. The incoming kernel relative to K(v) is the
same bounded-shift observation likelihood of PRC-L, and the outgoing
term is bounded. Its physical mark mass is finite. Conditional Jensen,
Minkowski and the finite Gaussian likelihood moments give PCT1.

The factor h(O) cancels from A_i/p; in the final moment integral
p=h tilde p<=tilde p. The indicator of color i is bounded by one.
All estimates are uniform over arbitrary current parent measures.

## 3. The entire remaining tail is small only in L1

For the full |w|>R part, use original endpoint cancellation and
boundedness of g,h, with no Gaussian-shift moment:
\[
 \begin{split}
 \|A_i^{>R}\|_{L^1(dO)}
 &\le\int M_{t,i}(dx,dv)\int_{|w|>R}
       q(v,w)[g(v+w)+g(v)]\,\nu(dw)\\
 &\le C R^{-\sigma}M_t(1).
 \end{split}                                             \tag{PCT2}
\]
All receiving velocities remain present. This does NOT establish
a uniform Lp relative score for the full large part.

Define the algebraic split of the quotient derivative
\[
 (\partial_tu)^{\le R}
 ={A_1^{\le R}-u(A_0^{\le R}+A_1^{\le R})\over p},
\]
and the analogous tail term. PCT1 and 0<=u<=1 give
\[
 \|(\partial_tu)^{\le R}\|_{L^{p_*}(p)}
       \le C_{\epsilon,R,p_*}M_t(1)^{1/p_*},
\]
while PCT2 gives
\[
 \int p|(\partial_tu)^{>R}|\le C R^{-\sigma}M_t(1).
 \tag{PCT3}
\]

## 4. Multiplication by a vanishing native error

Let e_obs(T,t,O) be any measurable [0,1]-valued function on the
same postsource observation/time/horizon domain I, with
\[
 \int_I\int p\,e_{\rm obs}\,dO\,dt\,dT\le d.
\]
Holder for the finite-mark part and PCT3 for the tail give
\[
 \boxed{\quad
 \int_I\int p\,e_{\rm obs}|\partial_tu|
 \le C_{\epsilon,R,p_*}d^{\,1-1/p_*}
                      +C R^{-\sigma}.
 \quad}                                                   \tag{PCT4}
\]
The fixed total physical/horizon mass is absorbed into C.
At fixed epsilon, first send the native error d to zero with R
fixed, then let R increase. The left side tends to zero.

This is the useful uniform-integrability conclusion. It is stronger
than a mere L1 time-score bound, but does not claim a full time-Lp
estimate. It is also an actual-current-prior statement: no changed
occupation or receiver law has been substituted.

For a native phase error e in [0,1], condition it on O to set
e_obs=E_N[e|O]. Its mean is the same actual native error. Thus
PCT4 applies to products such as a vanishing U-barU value error
times the time derivative of the unrestricted BINARY posterior.
A bounded deterministic multiplier does not alter the conclusion.

For a kinetic test built from
g(v)h(x+(T-t)v+epsilon Z)u(T,t,x+(T-t)v+epsilon Z,v-Y),
the explicit characteristic derivative and free transport cancel
on its observation arguments. The new term is precisely the fixed-O
time derivative controlled above. This can be used in a postsource
weak-transport identity, provided that identity's actual endpoint
terms are still retained. No endpoint estimate is supplied here.

## 5. Exact active-source obstruction

During a source-active time, an additional quotient term is
\[
 (\partial_tu)^{\rm src}
 ={b_1-u(b_0+b_1)\over p},
 \tag{PCT5}
\]
where b_i is the literal current birth-output density.
Its product with e_obs is bounded by
\[
 \int e_{\rm obs}(b_0+b_1)\,dO,
\]
which uses the BIRTH output measure, not the current output prior p.
Smallness of int p e_obs does not bound that changed-prior integral.

Actual source fidelity of U or F concerns its TRUE field value at
the product receiver. It does not automatically identify the
current-prior conditional error e_obs under the birth measure.
The term in PCT5 therefore remains separate. A full time-active
source-to-fine weak-transport argument must pay it or avoid it
with a separately justified endpoint/source construction.

The signed coefficient covariance in PRC is still not controlled
by this lemma. The original target remains unresolved.

## 6. Full-time corollary for the actual first-source family

The separate BUI v1 lemma,
bd07ccdd709b262bd5ed291d092da4fb573a9204,
proves that the active-source obstruction in Section 5 is paid
for the SPECIFIC original HBA/JBP first-source population.
Its hypotheses are material:

- M_t is conservative after each actual birth, so
  M_t(1)=int_0^t B_s(1)ds is nondecreasing;
- the actual first-source intensity has B_t(1)<=C;
- the current original phase measures have BTR-U's uniform positive
  moment, and hence uniform tightness;
- the observation floor is fixed and all source/output weights remain
  the original g,h,rho weights.

For any [0,1]-valued e_obs with int p e_obs<=d, BUI gives
\[
 \int b_O e_{\rm obs}
 \le C\delta+\omega(K)+C_{\epsilon,K,\delta}d,
 \quad\omega(K)\longrightarrow0.                       \tag{PCT6}
\]
The small-mass part costs delta because cumulative source mass is
monotone. On the remaining times a compact parent set carries
positive mass; its positive observation kernel gives a uniform
current-output density lower bound on any fixed output compact.
The bounded actual source intensity supplies the compact birth-density
upper bound. Endpoint weights and rho pay the birth-output tails.
These statements do not hold for arbitrary impulsive or dying sources.

Combining PCT4--6 proves on the ENTIRE actual first-source-to-fine
time domain
\[
 \boxed{\quad
 \int p e_{\rm obs}|\partial_tu|
 \le C_{\epsilon,R,p_*}d^{\,1-1/p_*}
       +C R^{-\sigma}
       +C\delta+\omega(K)+C_{\epsilon,K,\delta}d .
 \quad}                                                   \tag{PCT7}
\]
Thus the left side tends to zero when d tends to zero at fixed
epsilon: first keep R,K,delta fixed while taking the native limit,
then let R,K increase and delta decrease. No quantitative power
rate is claimed for the combined source comparison.

This extends the native-error multiplication to the full
time-active BINARY posterior of the actual HBA/JBP family.
It still does not supply a uniform time-score theorem for the
posterior of the explicitly time-dependent harmonic U target.

For fixed-floor local test legality one also has the following
elementary compact observation fact. The kernel K_t and its first
two velocity derivatives are uniformly bounded at fixed epsilon
and bounded tau. Even pairing and the full finite original large
tail give sup_o |A_i(t,o)|<=C_epsilon M_t(1). The bounded first-source
intensity gives the analogous source bound. Thus the output densities
are locally Lipschitz in time with a uniform fixed-floor bound.
On a fixed output compact at times M_t(1)>=delta, BUI's denominator
lower bound makes u locally Lipschitz in time and smooth in output.
One can therefore use ordinary local time/output approximations
there. The small-cumulative-mass and tail pieces still require
the estimates above when removing this localization.

PCT7 pays the new time-derivative term in such an approximation.
It does not remove any actual endpoint term or sign the physical
coefficient covariance. Those are separate parts of the complete
weak-transport/current identity.

Exact sources:
- PRC-L v2: 1869d07b4d3dfd8eae17a05b2f88b0e8178f6049,
  especially its fixed-floor score/shift bounds and L1 time identity.
- JBP v1: 8435117a14ed78899841d99957ccb64c3d01d5e1.
- PRC v1: bcc24c5be9d723a0ef1df376fb913221e30739fc.
- HRP v1: 88bfb2c9942fcfa94a5e80361bd0f81c1bd87b71,
  only for the optional SAME-field error application.

Version record: v1 8c83514a9b0a49704523815c7dbedebbd58db243 is preserved.
Its independent audit is 84deab47d369936422ebb7f783aa0be5031f3807.
Version 2 adds Section 6, binding /root/current_bound's BUI source
comparison and the resulting full-time binary-posterior corollary.
No signed-current or unrestricted-U time-score claim is added.
