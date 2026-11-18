# MTR30 — Original-sender material transport as a small global current perturbation at unweighted age

**18 November 2026, version 1.** A proved pathwise compensation and a conditional-on-the-declared-exact-current-interface stability theorem. The observation comparison is proved from the concave source chain and GMA. This does not preserve a favorable height clock and does not prove native coercivity.

Sources: CPB 9c264371414cff9e6206dfe9c9abb6c36147c00d; GMA30 v2 8c7ffadac9ff6e1a08f14c2407714b2b68f6969f; PSC30 c700e70f2b6c7163011755ad58ea450544963f86; RSD30 b97930a089b458deb5f6abd4ed54e82bea59f1c8; FRP30 66a4d36a3b2ae42ad1cff56ea54476808096fe90. The equal-scale own-height application may use OHE30 22396f724ac817ea087d852d3bdc975b38d33e93 and its time-scaled barrier.

## 1. Actual original-sender input

Fix a finite physical strip \([0,T_*]\), a fixed classical prelimit, and the already selected actual original law. Immutable tags and retained history are part of its state. No trajectory law, row, or horizon-dependent prior is refitted.

For each tag \(i\), let the actual height be \(H_i(t,Z_t)\), with
\[
 g_i(t)=e^{-H_i(t,Z_t)/\delta_i},\qquad
 0<g_i(t)\le g_{*,i}<\infty .
 \tag{1}
\]
The same bound is required at true receiving values. Original box killing, if present, is retained in both populations.

Let
\[
 b_i(t,Z_t)=T H_i(t,Z_t)
\]
be its MATERIAL derivative, evaluated only on the original sending path. Suppose
\[
 D_i:=E_i\int_0^{T_*\wedge\tau_{\rm box}}
                       |b_i(t,Z_t)|dt<\infty .
 \tag{2}
\]
For a classical own height plus the paid barrier, CPB/OHE give this bound with \(D_i=O_T(\alpha)\) (or with the explicitly retained logarithmic-horizon factor). This use never evaluates \(TW\) at a copied receiver.

The following statements also work for a pathwise height whose continuous material part and true jump increments have already been identified. A folded cusp requires its established consistent chain/Tanaka convention; no derivative of the continuous ancient limit is introduced.

## 2. Honest material compensation with a fixed variation gate

Fix a number \(k>0\), independent of the observation age. On each original path put
\[
 V_i(t)=\delta_i^{-1}\int_0^{t\wedge\tau_{\rm box}}b_i(s,Z_s)ds,
 \qquad
 A_i(t)=\delta_i^{-1}\int_0^{t\wedge\tau_{\rm box}}|b_i(s,Z_s)|ds,
\]
\[
 \tau_i=\inf\{t:A_i(t)\ge k\}.
 \tag{3}
\]
The auxiliary weighted input is the ACTUAL subpopulation
\[
 \bar\nu_i(t)
 =E_i\!\left[
   \mathbf1_{\{t<\tau_{\rm box}\wedge\tau_i\}}
       g_i(t)e^{V_i(t)}\delta_{Z_t,\mathrm{history}}\right],
 \tag{4}
\]
whereas
\[
 \nu_i(t)
 =E_i\!\left[\mathbf1_{\{t<\tau_{\rm box}\}}
                      g_i(t)\delta_{Z_t,\mathrm{history}}\right].
\]
The gate is an honest stopping time; \(A_i,V_i\) are continuous. Its true receiving weight is \(g_i(\tau_i)e^{V_i(\tau_i)}\). It is not evaluated using a truncated artificial height.

Before the gate, the compensated height is
\[
 \bar H_i(t)=H_i(t,Z_t)-\delta_iV_i(t).
\]
Its continuous material derivative along the record is zero, and its true physical jump increments are exactly those of \(H_i\), since \(V_i\) is continuous. It need not be a single-valued phase function: its retained history is essential.

Pointwise \(|V_i|\le A_i\). Thus
\[
 \boxed{\quad
 \|\bar\nu_i(t)-\nu_i(t)\|_{\rm TV}
 \le g_{*,i}(e^k+k^{-1}){D_i\over\delta_i},
 \qquad 0\le t\le T_* .
 \quad}                                                   \tag{5}
\]
Indeed on \(A_i<k\), \(|e^{V_i}-1|\le e^kA_i\); on the killed part use
\(P(A_i\ge k)\le EA_i/k\). This is a coupling on the SAME original paths.

The extra continuous product-rule source has total variation at most
\[
 g_{*,i}e^k D_i/\delta_i,
\]
and the expected true gate-receiver weight is at most
\[
 g_{*,i}e^k D_i/(k\delta_i).
 \tag{6}
\]
These are measures of source/receiver MASS, not bounds on their possibly unbounded geometric first variations.

Both input masses are bounded by
\[
 \nu_i(t)(1)\le g_{*,i}M_i,\qquad
 \bar\nu_i(t)(1)\le e^k g_{*,i}M_i .
 \tag{7}
\]
At time zero the two populations are exactly equal.

## 3. A four-term concave source chain for the two-slot risk

Fix \(0<p\le1/2\), \(q=1-p\), and
\[
 R(P_0,P_1)=P_0^qP_1^p .
\]
For positive base and added densities \(a_i,n_i\), write
\(B_s(x,y)=x^s+y^s-(x+y)^s\). Then the exact identity is
\[
\begin{split}
 R(a_0+n_0,a_1+n_1)-R(a_0,a_1)
 &=n_0^q(a_1+n_1)^p+a_0^q n_1^p\\
 &\quad-B_q(a_0,n_0)(a_1+n_1)^p
       -a_0^q B_p(a_1,n_1).
\end{split}                                                   \tag{8}
\]
Each unsigned term is nonnegative, concave, coordinatewise increasing, and homogeneous of degree one. For the terms containing \(B_s\), use the proved concavity of \(B_s^{1/s}\), followed by the increasing concave weighted geometric mean. This is the two-slot version of PSC's source-chain argument.

If the total base-plus-added mass is at most \(M\) and the added mass at most \(\varepsilon\le M\), each unsigned integrated risk is bounded by either
\(\varepsilon^qM^p\) or \(M^q\varepsilon^p\). Their sum is at most
\[
 4M^{1-p}\varepsilon^p .
 \tag{9}
\]
Consequently two arbitrary positive input pairs whose total variation difference is at most epsilon and whose combined mass is at most M have observed geometric risks differing by at most
\[
 C M^{1-p}\varepsilon^p
 \tag{10}
\]
under ANY common mass-preserving observation. Apply (8) to both inputs relative to their common positive part. That common part is fixed in the latent input and is not chosen separately for each observation age.

All boundary statements follow by the same common positive linear mixing used in the PSC audit, then monotone/Fatou passage for the nonnegative productions.

## 4. Unweighted integrated Gaussian-copy stability

At a FIXED physical time, apply the same actual compatible Gaussian observation family to the two latent input pairs. The retained history in (4) is just part of the fixed latent input.

For each unsigned concave degree-one term in (8), GMA identifies its nonnegative Gaussian covariance production. The compatible covariance is dominated, with constant
\[
 C_\sigma={4\over2-\sigma},
\]
by the diffusion covariance of the associated genuine age-Markov channel. Therefore its covariance production integrated over ANY age interval is at most \(C_\sigma\) times its terminal risk increase, hence at most its mass bound (9).

The exact signed identity (8) then gives
\[
 \boxed{\quad
 \int_I|\bar{\mathcal D}_{G,r}-\mathcal D_{G,r}|\,dr
 \le C_\sigma M^{1-p}\varepsilon^p .
 \quad}                                                   \tag{11}
\]
The estimate is uniform down to any positive fine age and introduces no
\(\log(1/r_f)\) or \(r_f^{-\gamma}\) factor. It is specifically an UNWEIGHTED age estimate. It is not a pointwise-in-age estimate.

For the same actual rare-Poisson/Gaussian observation, the Gaussian-plus-new-Poisson good production has the same comparison by the genuine age-Markov channel. The accumulated-seed transport is separate. RSD and the derivative domination argument of FRP give, for the four terms in (8), a total additional error
\[
 C_{p,\sigma}M\zeta^p\int_I{dr\over r}.
 \tag{12}
\]
To see the required derivative domination directly, differentiate each
\(B_s\) factor using
\(0\le\partial_xB_s\le s x^{s-1}\) and
\(B_s\le x^s+y^s\). Its gradients are dominated by a finite sum of gradients of degree-one monomials with exponents \(p,q\). The actual rare-event subkernel then supplies the factor \(\zeta^{\min(p,q)}=\zeta^p\).
No inverse moment of the seed is inserted.

## 5. Exact integrated FULL-current comparison

This section states explicitly the needed current interface. Suppose the two actual populations have been put through the same legal classical/positive regularization and have exact weak risk balances
\[
 \partial_t E(t,T)=\mathcal N(t,T)-\mathcal D(t,T),
 \qquad
 \partial_t\bar E(t,T)=\bar{\mathcal N}(t,T)
                                      -\bar{\mathcal D}(t,T).
 \tag{13}
\]
Here \(\mathcal N,\bar{\mathcal N}\) mean the COMPLETE physical native currents, including the material/height drifts, the true jump receivers, all original box receivers, and the extra true gate sink in (4). They are not separately chosen positive Fenchel reserves or inverse-kernel pieces.

For \(T\in[T_0,T_1]\subset(0,T_*]\), integrate over
\(0\le t\le T-r_f\), and then over \(T\). The exact integration by parts is
\[
\begin{split}
 &\int_{T_0}^{T_1}\int_0^{T-r_f}
               (\bar{\mathcal N}-\mathcal N)\,dt\,dT\\
 &=\int_{T_0}^{T_1}
     [(\bar E-E)(T-r_f,T)-(\bar E-E)(0,T)]\,dT\\
 &\quad+\int_0^{T_1}\int_{I_t}
                 (\bar{\mathcal D}-\mathcal D)(t,t+r)\,dr\,dt,
\end{split}                                                   \tag{14}
\]
where \(I_t=\{T-t:T\in[T_0,T_1],\ T-t\ge r_f\}\).
The initial difference is zero for the compensation (4).

Let
\[
 \varepsilon=\sum_i g_{*,i}(e^k+k^{-1})D_i/\delta_i,
 \qquad
 M=(1+e^k)\sum_i g_{*,i}M_i,
\]
and assume \(\varepsilon\le M\). Equations (5), (10), and (11) imply
\[
 \boxed{\quad
 \left|\int_{T_0}^{T_1}\int_0^{T-r_f}
           (\bar{\mathcal N}-\mathcal N)\,dt\,dT\right|
 \le C_{\sigma,T_*}M^{1-p}\varepsilon^p .
 \quad}                                                   \tag{15}
\]
For the seeded observation add
\(C_{p,\sigma,T_*}M\zeta^p\log(T_*/r_f)\).

This is an absolute value of a SIGNED full-current integral. It does not bound
\(\int|\bar{\mathcal N}-\mathcal N|\), and it does not separately bound either Fenchel reserve or either inverse clock. Their essential cancellation is retained.

One can define the full currents through the common regularized weak balance if their separate formal pieces would create an infinity-minus-infinity expression. The theorem asserts no unproved pointwise passage for such pieces.

## 6. What the genuine transport budget buys, and what it does not

For equal exponential scales \(\delta_i=c\alpha\), fixed \(k\), and
\(D_0+D_1\le C_T\alpha\), the error in (5) is \(O_T(g_*/c)\).
At fixed \(p>0\), choosing a sufficiently large structural \(c\) makes (15) small. The actual horizon dependence of \(C_T\) and of the deterministic weight ceiling must still be kept. For the asymmetric scale \(cp\alpha\), the bound instead contains \(1/(cp)\); no small error is claimed automatically in that regime.

Material compensation does NOT preserve the original favorable clock. If
\[
 dH=dM-dK
\]
before the original box, then
\[
 d\bar H=dM-dK-b\,dt.
\]
Thus the new compensator is \(K+\int b\,dt\), which may fail to be increasing. Its possible adverse part is bounded by the same original-sender material variation, but it must be kept in the FULL current of (13).

The compensated height is history-dependent, and it is not a new classical phase field solving the original equation. The proof does not assert that its native current is coercive merely because its material derivative vanishes.

The useful rigorous reduction is narrower: the actual material variation can be represented by a finite global perturbation of the weighted original populations, and the resulting COMPLETE native-current change can be priced at unweighted age through exact endpoint and common-channel identities. No derivative is evaluated at an independently copied receiver. A coercive theorem for the remaining compensated actual-history current remains to be proved.
