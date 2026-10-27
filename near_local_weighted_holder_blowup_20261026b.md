# Normalized near-local Hölder blowup, conditional only on a local viscosity theorem

Status: independent derivation; a conditional near-local result, not a resolution of the full saved target. The local viscosity input in NLB1 is explicit. No regularity theorem for merely strong local solutions is silently substituted for it.

## NLB1. Statement and exact local input

Write \(T=\partial_t+v\cdot\nabla_x\), and let \(0<\lambda\le\Lambda\). For \(\sigma\in(0,2)\), consider bounded classical solutions
\[
 T f=(2-\sigma)L_{\sigma,k}f+h,
 \qquad
 L_{\sigma,k}f=\operatorname{PV}\int_{\mathbb R^d}
 [f(t,x,v+w)-f(t,x,v)]\frac{k(t,x,v,w)}{|w|^{d+\sigma}}\,dw,
 \tag{NLB1.1}
\]
where \(k(t,x,v,w)=k(t,x,v,-w)\in[\lambda,\Lambda]\). There is no continuity or pair-symmetry assumption on \(k\).

Use fixed nested boxes
\[
 \mathcal D_*=(-3,0]\times B_3\times B_3,
 \quad \mathcal D=(-2,0]\times B_2\times B_2,
 \quad \mathcal K=(-1,0]\times B_1\times B_1.
\]
The equation is required on a neighborhood of the closure of \(\mathcal D\) within \(t\le0\); \(f\) is bounded on the whole velocity strip \((-3,0]\times B_3\times\mathbb R^d\). Other fixed boxes with strictly positive lower-time and spatial/velocity margins are equivalent. Classical regularity on that neighborhood ensures that each individual \(f\) has bounded first derivatives on \(\overline{\mathcal D}\); these bounds are not structural and never enter the final constants.

All \(L^\infty\) norms may be read as essential norms. Before making any pointwise whole-velocity tail estimate, clip \(f\) to \([-M,M]\), where \(M\) is the essential supremum of \(|f|\) on the strip. Joint continuity in the classical equation region implies that this clipping leaves every interior value and derivative unchanged. The modified exterior values differ only on a joint Lebesgue-null set; by receiving-variable Fubini, for almost every \((t,x)\) the two velocity functions agree almost everywhere in \(v'\). Their collision integrals therefore agree at every classical base velocity for those \((t,x)\), so the equation with the same source is preserved almost everywhere. NLB5 explicitly treats this almost-everywhere formulation. Thus the later pointwise tail bounds use a legitimate representative and no pointwise bound stronger than the stated essential norm is assumed.

Put \(c_d=|S^{d-1}|/(2d)\), \(\lambda_*=c_d\lambda\), and \(\Lambda_*=c_d\Lambda\). The sole local input is:

**(LVT)** There is \(\alpha_0>0\) such that every continuous ancient viscosity solution of
\[
 \mathcal P^-_{\lambda_*,\Lambda_*}(D^2_v u)
 \le Tu\le
 \mathcal P^+_{\lambda_*,\Lambda_*}(D^2_v u)
 \quad\text{on }(-\infty,0)\times\mathbb R^{2d}
 \tag{NLB1.2}
\]
which has a continuous trace at \(t=0\) and growth
\[
 \sup_{Q_R^-}|u|\le C_u(1+R^\alpha),\qquad R\ge1,
 \tag{NLB1.3}
\]
is constant whenever \(0<\alpha<\alpha_0\). Here \(Q_R^-=\{-R^2\le t\le0,\ |x|<R^3,\ |v|<R\}\). It suffices to have a scale invariant **one-sided ancient-cylinder** \(C^{\alpha_0}\) oscillation estimate for the **continuous viscosity** class (NLB1.2): apply it on successively larger backward cylinders with a fixed time cap, obtaining \(O(R^{\alpha-\alpha_0})\) oscillation on each fixed smaller cylinder. An estimate requiring a fixed proportion of additional future time is not automatically sufficient. The companion `local_kinetic_viscosity_pucci_bridge_20261026b.md`, VP6, addresses this time geometry separately. The statement includes arbitrary contrast \(\Lambda/\lambda\), with structural constants allowed to depend on it.

Fix
\[
 0<\alpha<\min\{1,\alpha_0\}.
\]
Conditional on (LVT), there are \(\bar\sigma<2\) and \(C<\infty\), depending only on \(d,\lambda,\Lambda,\alpha\) and the fixed margins, such that for every \(\bar\sigma<\sigma<2\),
\[
 [f]_{C^\alpha_{\ell,\sigma}(\mathcal K)}
 \le C\bigl(\|f\|_{L^\infty((-3,0]\times B_3\times\mathbb R^d)}
                +\|h\|_{L^\infty(\mathcal D_*)}\bigr).
 \tag{NLB1.4}
\]
The seminorm and the treatment of the top-time boundary are specified below. This is a theorem for the normalized family (NLB1.1). Converting to the original unnormalized equation at a fixed \(\sigma<2\) uses a deterministic change of time and space and can introduce \(\sigma\)-dependent constants. Nothing here covers an arbitrary fixed \(\sigma\) bounded away from two.

## NLB2. Geometry and a finite weighted seminorm

For \(\sigma\in[\sigma_*,2]\), with any fixed \(\max\{1,\alpha\}<\sigma_*<2\), define
\[
 d_\sigma(z,z')=
 \max\left\{
 |t-t'|^{1/\sigma},\ |v-v'|,
 \left|x-x'-\frac{t-t'}2(v+v')\right|^{1/(1+\sigma)}
 \right\}.
 \tag{NLB2.1}
\]
This is a symmetric quasi-distance, with a quasi-triangle constant \(C_q\) uniform in that interval of \(\sigma\). Indeed the central spatial increment of a concatenation is the sum of the two central increments plus two products bounded by a time increment times a velocity increment; if the two distances are \(r_1,r_2\), all terms are bounded by \(C(r_1+r_2)^{1+\sigma}\). It is invariant under left Galilean translations
\[
 (t_0,x_0,v_0)\circ(t,x,v)
 =(t_0+t,x_0+x+t v_0,v_0+v)
\]
and is homogeneous under \(\delta_r^\sigma(t,x,v)=(r^\sigma t,r^{1+\sigma}x,rv)\).

Let
\[
 E=(-2,\infty)\times B_2\times B_2,
 \qquad
 b_\sigma(z)=\min\{1,\inf_{y\notin E}d_\sigma(z,y)\}.
 \tag{NLB2.2}
\]
In particular the upper time \(t=0\) is **not** a boundary for this weight. The weight has a structural positive lower bound on \(\mathcal K\). The quasi-triangle inequality implies
\[
 d_\sigma(z,z')\le b_\sigma(z)/(2C_q)
 \quad\Longrightarrow\quad
 b_\sigma(z')\ge b_\sigma(z)/(2C_q).
 \tag{NLB2.3}
\]
Define
\[
 M_\sigma(f)=\sup_{z\ne z'\in\mathcal D}
 \min\{b_\sigma(z),b_\sigma(z')\}^{\alpha}
 \frac{|f(z)-f(z')|}{d_\sigma(z,z')^\alpha}.
 \tag{NLB2.4}
\]
This number is finite for each classical solution. On the compact closure of \(\mathcal D\), individual Euclidean derivative bounds give \(|f(z)-f(z')|\le C_f d_\sigma(z,z')\) for distances at most one; for larger distances boundedness suffices. This use of individual derivatives proves finiteness only. It provides no uniform bound and supplies no compactness by itself.

## NLB3. Contradiction selection and changing kinetic scales

If (NLB1.4) fails arbitrarily close to two, choose \(\sigma_n\to2\), normalized \(\|f_n\|_\infty+\|h_n\|_\infty\le1\), with the seminorm on \(\mathcal K\) tending to infinity. Then \(M_n=M_{\sigma_n}(f_n)\to\infty\).

Choose a pair \(z_n,z'_n\in\mathcal D\) attaining at least half this supremum, ordered so that \(z_n\) is the later point in time. Set
\[
 r_n=d_{\sigma_n}(z_n,z'_n),\quad
 b_n=\min\{b_{\sigma_n}(z_n),b_{\sigma_n}(z'_n)\},\quad
 A_n=|f_n(z_n)-f_n(z'_n)|>0.
\]
Then
\[
 A_n\ge\tfrac12 M_n(r_n/b_n)^\alpha,
 \qquad
 r_n/b_n\le(4/M_n)^{1/\alpha}\longrightarrow0.
 \tag{NLB3.1}
\]
In particular \(r_n\to0\). Define
\[
 u_n(t,x,v)=\frac{
 f_n(t_n+r_n^{\sigma_n}t,
 x_n+r_n^{1+\sigma_n}x+r_n^{\sigma_n}t v_n,
 v_n+r_n v)-f_n(z_n)}{A_n}.
 \tag{NLB3.2}
\]
For a sufficiently small structural \(c>0\), put \(R_n=c b_n/r_n\to\infty\). On the backward quasi-ball
\[
 \mathcal B_n=\{t\le0:\ d_{\sigma_n}(0,z)\le R_n\},
\]
all original points lie in \(\mathcal D\), and their weights are at least \(c' b_n\), by (NLB2.3). The definition of \(M_n\) and (NLB3.1) therefore yield, for all \(z,z'\in\mathcal B_n\),
\[
 |u_n(z)-u_n(z')|\le C d_{\sigma_n}(z,z')^\alpha,
 \qquad |u_n(z)|\le C d_{\sigma_n}(0,z)^\alpha.
 \tag{NLB3.3}
\]
The constants are independent of \(n,R_n,A_n\), and individual derivatives.

The rescaled equation is exactly
\[
 Tu_n=(2-\sigma_n)L_{\sigma_n,k_n}u_n+\widetilde h_n,
 \qquad \|\widetilde h_n\|_\infty\le r_n^{\sigma_n}/A_n\le2/M_n\longrightarrow0,
 \tag{NLB3.4}
\]
because \(b_n\le1\), \(r_n\le1\) eventually, and \(\sigma_n>\alpha\). Increment evenness and the same ellipticity bounds are retained by the rescaled kernel. The exact Galilean transformation is essential to (NLB3.4).

The quasi-distances \(d_{\sigma_n}\) converge uniformly on bounded sets to \(d_2\). On bounded sets, their powers are uniformly controlled by a Euclidean modulus, for instance \(C|z-z'|^{\alpha/3}\). Thus (NLB3.3), and not any prior regularity estimate for the equation, gives local uniform subsequential convergence
\[
 u_n\longrightarrow u\quad\text{on }(-\infty,0]\times\mathbb R^{2d}.
 \tag{NLB3.5}
\]
The rescaled second point has time in \([-1,0]\), bounded spatial and velocity coordinates, and quasi-distance one from zero. Passing to a further subsequence gives a point \(z_\infty\) with
\[
 u(0)=0,\qquad |u(z_\infty)|=1,\qquad d_2(0,z_\infty)=1.
 \tag{NLB3.6}
\]
Consequently the limit is nonconstant. Passing (NLB3.3) to the limit on arbitrary fixed compact sets gives the global bound \(|u(z)|\le C d_2(0,z)^\alpha\), hence (NLB1.3).

## NLB4. Whole-velocity tails, including outside the expanding region

At a rescaled point \(z=(t,x,v)\) in a fixed compact subset of \(t<0\), write \(z_w=(t,x,v+w)\). For some fixed structural \(c_1>0\), (NLB3.3) gives
\[
 |u_n(z_w)|+|u_n(z_{-w})|+2|u_n(z)|
 \le C_z(1+|w|^\alpha),\qquad |w|\le c_1R_n.
 \tag{NLB4.1}
\]
Outside this range only the original whole-velocity boundedness is used: the same expression is at most \(C/A_n\). All these values exist because the original spatial point remains inside \(B_3\), while the original velocity is unrestricted in the boundedness assumption.

For every fixed \(\eta>0\), the normalized absolute contribution of the velocity tail \(|w|>\eta\) is bounded by
\[
 C(2-\sigma_n)
 \int_\eta^{c_1R_n}(1+r^\alpha)r^{-1-\sigma_n}\,dr
 +C(2-\sigma_n)A_n^{-1}R_n^{-\sigma_n}.
 \tag{NLB4.2}
\]
The first term tends to zero since \(\sigma_n\ge\sigma_*>\alpha\). The last term is at most
\[
 \frac{C(2-\sigma_n)}{M_n}R_n^{\alpha-\sigma_n}\longrightarrow0.
 \tag{NLB4.3}
\]
These statements hold uniformly when the center \(z\) ranges in a fixed compact set. Thus the potentially large quantity \(A_n^{-1}\) does not create a residual far-tail forcing. Merely citing global boundedness after division by \(A_n\) would not establish this fact.

## NLB5. Viscosity stability without convergence of coefficients

For an increment-even kernel the integral is half the centered second-difference integral. Introduce the normalized extremals
\[
 \mathcal M^+_\sigma g=\frac{2-\sigma}{2}
 \int\frac{\Lambda(\delta_w^2g)^+-\lambda(\delta_w^2g)^-}{|w|^{d+\sigma}}\,dw,
\]
and \(\mathcal M^-_\sigma\) with \(\lambda,\Lambda\) exchanged. Here \(\delta_w^2g=g(v+w)+g(v-w)-2g(v)\).

Let a smooth test function \(\phi\) touch \(u\) strictly from above at a point with \(t<0\). Local uniform convergence supplies nearby contact points for \(u_n\) after adding a constant to \(\phi\). Patch that test function into a velocity ball of fixed radius \(\eta\), keeping \(u_n\) outside. Classicality, the local maximum, and ellipticity give
\[
 T\phi(z_n^{\rm test})\le
 \mathcal M^+_{\sigma_n}[\phi\text{ inside }\eta,\ u_n\text{ outside }\eta]
 +\widetilde h_n(z_n^{\rm test}).
 \tag{NLB5.1}
\]
For a lower test the inequality reverses and \(\mathcal M^-\) is used. Coefficients need not converge, even weakly.

If the equation and the essential bound on \(h_n\) are formulated only almost everywhere, use the absolute tail bound (NLB4.2) first. The resulting inequality involves the continuous classical transport derivative and the extremal integral over the fixed small velocity ball only; that inner integral is continuous on a slightly smaller compact set by the local classical bounds. It therefore extends from almost every point to the contact point. This gives (NLB5.1) with the outside contribution replaced by its uniform absolute bound, which has exactly the same vanishing limit. No value of an \(L^\infty\) representative at a prescribed contact point is needed.

NLB4 removes the outside part for fixed \(\eta\). If \(H=D_v^2\phi(z)\), the inside second difference is \(w^THw+o(|w|^2)\), with a uniform error modulus. The identity
\[
 (2-\sigma)\int_0^\eta r^{1-\sigma}\,dr=\eta^{2-\sigma}
\]
shows, first letting \(n\to\infty\) and then \(\eta\downarrow0\), that the upper local limit is
\[
 \mathcal A^+(H)=\tfrac12\int_{S^{d-1}}
 [\Lambda(\theta^TH\theta)^+-\lambda(\theta^TH\theta)^-]\,d\theta.
 \tag{NLB5.2}
\]
The lower limit is \(\mathcal A^-\). Equivalently these are the supremum and infimum of \(\operatorname{tr}(A H)\), where
\[
 A=\tfrac12\int_{S^{d-1}}a(\theta)\theta\theta^T\,d\theta,
 \qquad \lambda\le a(\theta)\le\Lambda.
\]
Every such matrix satisfies \(\lambda_* I\le A\le\Lambda_* I\). Hence
\[
 \mathcal P^-_{\lambda_*,\Lambda_*}(H)
 \le\mathcal A^-(H)\le\mathcal A^+(H)
 \le\mathcal P^+_{\lambda_*,\Lambda_*}(H).
 \tag{NLB5.3}
\]
It follows from (NLB5.1) and its lower-test counterpart that \(u\) belongs to the continuous viscosity class (NLB1.2). This passage uses smooth tests only near the contact point, uniform convergence only on compact sets, and the separately verified tail estimate. It does not assume \(C^2\) convergence or a classical local limit.

## NLB6. Contradiction and scope

The limit is ancient, has growth \(O(R^\alpha)\), and is nonconstant. Hypothesis (LVT) makes it constant, contradicting (NLB3.6). This proves the conditional assertion (NLB1.4).

The argument is valid in every velocity dimension, at arbitrary fixed ellipticity contrast. The top-time boundary causes no loss: all compactness cylinders are backward cylinders, the limiting PDE is used at \(t<0\), and continuity transmits constancy to \(t=0\). The varying kinetic exponent is tracked explicitly in both the geometry and the rescaled equation.

The remaining mathematical obligation is precisely (LVT), or an independently justified continuous-viscosity Hölder theorem implying it. A weak Harnack theorem stated only for strong solutions cannot be used here without proving a suitable viscosity bridge. Even after that obligation is discharged, this note yields only a neighborhood of \(\sigma=2\); it does not resolve the saved problem for the entire interval \(0<\sigma<2\).

For the saved problem's open upper time in the requested seminorm, first choose any cap strictly below the original final time. The compact inner-domain derivatives used only for finiteness in NLB2 then exist. All constants above depend on the lower and lateral margins, not on the size of an additional future margin, so the caps may increase to the original final time. No individual derivative bound at that final time is needed.
