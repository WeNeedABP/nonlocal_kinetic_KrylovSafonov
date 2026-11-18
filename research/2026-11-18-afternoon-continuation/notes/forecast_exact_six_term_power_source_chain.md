# PSC30 — an exact six-term concave power source chain

Status: proved auxiliary identity and unweighted common-channel production estimate; independent audit requested. This is not a proof of the repository's unrestricted kinetic Hölder target.

This note was frozen during the fixed research window 2026-11-18 14:15:50–22:15:50 UTC. It replaces the insufficient pointwise source-flag Hessian comparators by an exact identity. Root supplied the six-term algebra; forecast_energy and repository_identity independently checked the concavity mechanism.

## 1. Definitions and exact identity

Fix \(0<p<1/2\), put \(a=1-2p\), and define the degree-one concave binary risk
\[
 {\cal R}_p(x_0,x_1)=(x_0+x_1)^a x_0^p x_1^p.
 \tag{1}
\]
Let \(A_0,A_1\) be two base densities and \(N_0,N_1\) two added densities on the SAME observation space. All are nonnegative. Write
\[
 M=A_0+A_1,\qquad N=N_0+N_1,\qquad
 T=M+N,\qquad S_i=A_i+N_i,
\]
and, for \(0<q<1\),
\[
 B_q(x,y)=x^q+y^q-(x+y)^q.
 \tag{2}
\]
Define the following functions of the four nonnegative coordinates:
\[
\begin{array}{ll}
 F_1=N^a A_0^pA_1^p,
 &F_2=B_a(M,N)A_0^pA_1^p,\\
 F_3=T^aN_0^pS_1^p,
 &F_4=T^aA_0^pN_1^p,\\
 F_5=T^aB_p(A_0,N_0)S_1^p,
 &F_6=T^aA_0^pB_p(A_1,N_1).
\end{array}
 \tag{3}
\]
Then, pointwise including the boundary of the nonnegative cone,
\[
 {\cal R}_p(S_0,S_1)-{\cal R}_p(A_0,A_1)
 =F_1-F_2+F_3+F_4-F_5-F_6.
 \tag{4}
\]

Proof. Expand \(S_0^p=A_0^p+N_0^p-B_p(A_0,N_0)\). In the resulting \(A_0^pS_1^p\) term alone, expand \(S_1^p=A_1^p+N_1^p-B_p(A_1,N_1)\). Finally,
\(T^a-M^a=N^a-B_a(M,N)\). This gives exactly (4), with no remainder.

Every \(F_j\) vanishes when either entire color is absent, that is, when \(S_0=0\) or \(S_1=0\). This property is distinct from an ordinary source-flag entropy, which can remain positive at a pure-color output.

## 2. Concavity of all six unsigned terms

For \(x,y>0\),
\[
 -D^2 B_q
 =q(1-q)\left[
 \operatorname{diag}(x^{q-2},y^{q-2})
 -(x+y)^{q-2}{\bf1}{\bf1}^{\mathsf T}\right]\succeq0.
 \tag{5}
\]
Indeed, the rank-one criterion reduces to
\[
 (x+y)^{q-2}(x^{2-q}+y^{2-q})\le1,
\]
which follows because \(2-q>1\). Thus \(B_q\) is nonnegative, concave, nondecreasing in each coordinate, and homogeneous of degree \(q\). Also
\[
 0\le B_q(x,y)\le\min(x^q,y^q).
 \tag{6}
\]

The positive function \(b_q=B_q^{1/q}\) is concave and homogeneous of degree one. Here is a proof that avoids a boundary Hessian calculation. If a positive concave function \(f\) is homogeneous of degree \(q>0\), its unit superlevel set is convex. Its degree-one root \(g=f^{1/q}\) has the same unit superlevel set. For \(g(x),g(y)>0\), write
\[
 {x+y\over g(x)+g(y)}
 ={g(x)\over g(x)+g(y)}{x\over g(x)}
 +{g(y)\over g(x)+g(y)}{y\over g(y)}.
\]
Convexity of that set gives \(g(x+y)\ge g(x)+g(y)\); degree-one homogeneity then gives concavity. Boundary values follow by continuity.

A weighted geometric mean of nonnegative concave functions is concave when its nonnegative weights sum to one: the geometric-mean map is concave and coordinatewise nondecreasing, so the ordinary composition rule applies. Consequently each term in (3) is concave, nonnegative, nondecreasing, and homogeneous of degree one. For example
\[
 F_2=b_a(M,N)^a A_0^pA_1^p,\qquad
 F_5=T^a b_p(A_0,N_0)^p S_1^p,
\]
and \(a+p+p=1\). The same argument covers the other four terms. No smoothness at a coordinate face is asserted or needed.

## 3. Uniform integrated mass bounds

Suppose the integrated base mass is \(m=\int M\), and the integrated added mass is \(\varepsilon=\int N\). Hölder's inequality and (6) give
\[
 \int F_1,\ \int F_2\le\varepsilon^a m^{2p},
 \tag{7}
\]
and
\[
 \int F_j\le\varepsilon^p(m+\varepsilon)^{1-p},
 \qquad j=3,4,5,6.
 \tag{8}
\]
Therefore
\[
 \sum_{j=1}^6\int F_j
 \le {\cal B}_p(m,\varepsilon)
 :=2\varepsilon^a m^{2p}
   +4\varepsilon^p(m+\varepsilon)^{1-p}.
 \tag{9}
\]
The bound is valid for arbitrary nonnegative densities, hence after any common mass-preserving observation channel. For \(0<p\le1/3\), \(a\ge p\), and
\[
 {\cal B}_p(m,\varepsilon)
 \le6\varepsilon^p(m+\varepsilon)^{1-p}.
 \tag{10}
\]
For general \(p\in(0,1/2)\), the small-mass exponent is \(\min(p,1-2p)>0\). Formula (9), rather than an implicit normalization of \(m\), is the statement used below.

## 4. Exact Gaussian Hessian identity

For a smooth concave degree-one function \(F\) of a vector of positive densities \(f=(f_1,\ldots,f_k)\), define the positive semidefinite matrix
\[
 {\mathsf J}_F(f)
 =-\sum_{\ell,j}F_{\ell j}(f)\,
       \nabla f_\ell\otimes\nabla f_j.
 \tag{11}
\]
Regard both binary risks in (4) as functions of the same four coordinates, using the indicated fixed linear maps. Differentiating (4) twice gives the EXACT matrix identity
\[
 {\mathsf J}_{{\cal R}_p(S)}
 -{\mathsf J}_{{\cal R}_p(A)}
 ={\mathsf J}_{F_1}-{\mathsf J}_{F_2}
  +{\mathsf J}_{F_3}+{\mathsf J}_{F_4}
  -{\mathsf J}_{F_5}-{\mathsf J}_{F_6}.
 \tag{12}
\]
In particular, for every positive semidefinite matrix \(Q\),
\[
 \left|Q:\bigl({\mathsf J}_{{\cal R}_p(S)}
              -{\mathsf J}_{{\cal R}_p(A)}\bigr)\right|
 \le\sum_{j=1}^6Q:{\mathsf J}_{F_j}.
 \tag{13}
\]
This is an exact decomposition into six nonnegative curvature productions. It is not a claim that the earlier, insufficient list of binary source-flag risks dominates the difference.

## 5. Exact finite-jump Bregman identity

For such \(F\), define the homogeneous concavity gap
\[
 {\mathsf D}_F(x\mid y)=DF(y)\cdot x-F(x)\ge0.
 \tag{14}
\]
The inequality follows from concavity and Euler's identity \(DF(y)\cdot y=F(y)\). For two positive four-vectors \(x,y\), (4) and its first derivative give
\[
 {\mathsf D}_{{\cal R}_p(S)}(x\mid y)
 -{\mathsf D}_{{\cal R}_p(A)}(x\mid y)
 ={\mathsf D}_{F_1}-{\mathsf D}_{F_2}
  +{\mathsf D}_{F_3}+{\mathsf D}_{F_4}
  -{\mathsf D}_{F_5}-{\mathsf D}_{F_6},
 \tag{15}
\]
where the arguments \(x,y\) on the right are the same. Thus absolute differences of the corresponding common translation-jump productions are bounded by the sum of six nonnegative productions, just as in (13). No quadratic approximation of a large jump has been made.

For example, if a common density generator is
\[
 {\cal L}_{\nu}f(y)=\int[f(y-h)-f(y)]\,\nu(dh),
\]
then, after integration in \(y\),
\[
 \int DF(f(y))\cdot{\cal L}_{\nu}f(y)\,dy
 =\iint {\mathsf D}_F(f(y-h)\mid f(y))\,dy\,\nu(dh)\ge0.
 \tag{16}
\]
Usual compensated versions have the same integrated identity under localization. RPG30 uses a finite compound-Poisson measure at each strictly positive age.

## 6. Unweighted Gaussian and RPG good-production stability

Use the common kinetic observation channels of GMA30 v2 and RPG30 v2. In their notation, \(N_{\rm kin}\) is the kinetic drift matrix,
\[
 Q_r=\Gamma'_r-N_{\rm kin}\Gamma_r-\Gamma_rN_{\rm kin}^{\mathsf T}
 \succeq0,\qquad
 0\preceq\Gamma'_r\preceq C_\sigma Q_r,\qquad
 C_\sigma={4\over2-\sigma}.
 \tag{17}
\]
A fixed common amplitude \(L\) may multiply both noises. For each nonnegative concave homogeneous risk \(F\), its Markov-channel age derivative is
\[
 {d\over dr}\int F(f_r)
 ={1\over2}\int L^2Q_r:{\mathsf J}_F(f_r)
    +{\mathsf P}^{\,\mathrm{CP}}_F(r)\ge0.
 \tag{18}
\]
The CP term is zero for GMA and is the NEW age-\(r\) compound-Poisson jump production for RPG. The common linear drift contributes zero to the integrated degree-one risk.

Define the good pure-noise production
\[
 {\mathsf G}_F(r)
 ={1\over2}\int L^2\Gamma'_r:{\mathsf J}_F(f_r)
   +{\mathsf P}^{\,\mathrm{CP}}_F(r).
 \tag{19}
\]
It is nonnegative and satisfies
\[
 {\mathsf G}_F(r)
 \le C_\sigma {d\over dr}\int F(f_r).
 \tag{20}
\]
For Gaussian GMA, this is the entire pure-covariance dilation. For RPG, the transport of the accumulated Poisson seed is a separate signed defect; it is NOT included in (19).

Let four finite nonnegative latent measures be sent through this same channel. They and their masses are fixed as the age \(r\) varies. Applying (12) and (15) gives
\[
 {\mathsf G}_{{\cal R}_p(S)}-{\mathsf G}_{{\cal R}_p(A)}
 ={\mathsf G}_{F_1}-{\mathsf G}_{F_2}
  +{\mathsf G}_{F_3}+{\mathsf G}_{F_4}
  -{\mathsf G}_{F_5}-{\mathsf G}_{F_6}.
 \tag{21}
\]
Hence, for \(0<r_0<r_1\),
\[
 \boxed{\displaystyle
 \int_{r_0}^{r_1}
 \left|{\mathsf G}_{{\cal R}_p(S)}(r)
       -{\mathsf G}_{{\cal R}_p(A)}(r)\right|\,dr
 \le C_\sigma{\cal B}_p(m,\varepsilon).}
 \tag{22}
\]
Indeed, integrate the sum of the six nonnegative productions, use (20), discard their nonnegative initial risks, and apply (9) to their final risks. There is no factor \(\log(r_1/r_0)\).

The priors may depend on a separate physical time \(t\); (22) then applies at every fixed \(t\), provided those priors and history weights do not also depend on the observation age or terminal horizon. An additional \(t\) integral can be taken with the displayed mass bound. This does not authorize age-dependent refitting of an original law.

## 7. Boundary justification

The formulas above are first proved for positive coordinates and localized smooth densities. A single common regularization preserves every exact identity:
\[
 f_k^{(\delta)}=f_k+\delta\sum_{\ell=1}^4f_\ell,
 \qquad k=1,\ldots,4,\quad\delta>0.
 \tag{23}
\]
This is a fixed positive linear mixing of the four inputs. It commutes with a common Markov channel, preserves the six-term identity, and bounds normalized first variations for fixed \(\delta\). Its base and added masses are
\(m+2\delta(m+\varepsilon)\) and
\(\varepsilon+2\delta(m+\varepsilon)\).
Apply (18)–(22) to this common regularization and then let \(\delta\downarrow0\).

Every unsigned Gaussian and finite-jump production is nonnegative. Fatou's lemma and (9) therefore bound the actual limiting productions without any uniform unregularized first-variation bound. If all four input measures have positive mass, the Gaussian convolution makes their output densities strictly positive, and pointwise derivative limits give the exact identities directly. If an input measure has zero mass, it is identically zero under the channel; terms containing a zero powered factor or a zero \(B_q\) are identically zero, and the remaining terms are smooth in their active positive coordinates. One may equivalently use their continuous restricted-cone extensions. The integrated assertions thus include all finite nonnegative inputs.

The same argument can be implemented first with finite jump measures and bounded spatial localization, followed by monotone/Fatou passage for the nonnegative productions. This is a justification of the common-channel production estimates, not a deletion of an original kinetic receiving tail.

## 8. Scope and the next native obligation

The result supplies a POWER analogue of the Shannon source-label production comparison. In particular it applies to the raw DFG28 risk, whose unbounded endpoint first variations prevented a direct bounded-loss source argument.

The following steps remain separate.

1. RPG's accumulated-seed transport estimate was previously proved for Shannon risk. Its power-risk counterpart must be established before replacing the good production in (22) by the full RPG dilation.
2. The six algebraic terms are concave in the four observation densities. This alone does not prove the needed convexity or native sign when a density weight is a nonlinear function of the actual solution height or a history clock.
3. Original-row source, actual killing receivers, and full receiving Fenchel reserves must still be compared at the same original law. A common auxiliary Markov-channel identity is not that comparison.
4. Formula (22) is unweighted in age. Inserting a singular age weight requires an additional argument; the endpoint mass bound by itself would lose that weight at the fine face.
5. DFG's Gaussian Fisher absorption uses a sufficiently small structural covariance amplitude. RPG's separate growing-amplitude inverse-kernel corollary cannot be substituted into DFG without rechecking that absorption.

Thus PSC30 is a proved auxiliary bridge and a concrete new research input, not a completed native Hölder argument.

### Frozen supporting sources

- GMA30 v2: 8c7ffadac9ff6e1a08f14c2407714b2b68f6969f; independent audit 1b19c916c900cf103dc86b96ec80077921a91720.
- RPG30 v2: 7930c902a718342621f1e93d6f68b8336f39acd0.
- DFG28: 6c45f5ef67f64b5b5614a29d4c998a536cff4dde; audit d079346626a01ce157b3bf7fb429b8894feda97b.
