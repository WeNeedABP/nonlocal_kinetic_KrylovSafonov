# FRP30 — Frozen true receivers and six raw-power auxiliary currents

**Version 2, 18 November 2026.** This is an unweighted auxiliary-current theorem. It keeps every actual stopping receiver as a separately identified frozen error record, preserving the original color and the original base/added source component. The frozen records have zero physical jump row; no lower ellipticity is assigned to them.

The theorem gives a legitimate upper budget for the six positive FNH currents associated with PSC30. It does NOT apply DFG coercivity to the enlarged population and does NOT turn an unweighted small budget into a singularly weighted one.

## 1. Sources and one original clock

Use the actual original law and clock from SHC30:
\[
 \begin{split}
 dH&=dM-dK+e_jdt,\qquad dK\ge0,\\
 J^\pm_t&=\min\{g,\sup_{s\le t\wedge S_0}(\pm H_s)_+\},\\
 C_t&=K_t+J_t^++J_t^-+g(B_t^{\rm opt}+B_t^{\rm pred}),\\
 B_t^{\rm opt}&=\sum_{s\le t\wedge S_0}B_r(H_{s-},H_s),\qquad
 B_t^{\rm pred}=\int_0^{t\wedge S_0}\!\int B_r(H,H')q\nu\,ds .
 \end{split}                                                \tag{1}
\]
Here \(g=\alpha A\), \(A\to\infty\), \(A=o(\log(1/\alpha))\), and the fixed universal Bregman powers have the complete true-receiver bounds
\[
 \mathbb E K_{S_0}\le C\alpha,\qquad
 g\mathbb EB^{\rm opt}_{S_0}
 =g\mathbb EB^{\rm pred}_{S_0}\le C\alpha,
\]
\[
 \mathbb E O_*^k\le C_k\alpha^k,\qquad
 \mathbb P(J^+>u)\le\min(1,C\alpha/u)\quad(0<u\le g).
                                                               \tag{2}
\]
The positive-time clock jumps occur only at original marked jumps.

Let
\[
 \alpha\ll\kappa\le g/10,\qquad
 U\sim{\rm Uniform}[\kappa,2\kappa],\qquad
 S=S_0\wedge\inf\{t:C_t\ge U\}.
                                                               \tag{3}
\]
The independent \(U\) is sampled once at birth. It is not an observation decision. Write
\[
 \tau(H)=((g-H)_+/g)^m,\qquad v(C)=\epsilon_s+C/\kappa
\]
with fixed \(m\ge2\) and an arbitrary \(\epsilon_s\downarrow0\).
No auxiliary noise is added to the original immutable bit in this note.

Frozen mathematical inputs are:

* SHC30 v2: `75fa9954a5ce3248f3eaa81a12f70294a5380b57`;
* MHA30: `620e683e610a89420df4ab919f4f9122a00ad652`;
* PSC30: `c700e70f2b6c7163011755ad58ea450544963f86`;
* RPG30 v2: `7930c902a718342621f1e93d6f68b8336f39acd0`;
* raw power seed transport PST30: `2e80b5334d8780fb3fd05042907d149b09a04bea`, audit `d103379463d919fb37eb5de8f68d36d75914449e`;
* FNH30: `dea844896c405a7027642b6d49dd67c5190eb1f7`.

## 2. Sharper gate probability and actual weighted receiving mass

A union bound over the five nonnegative terms in (1), using their individual bounds in (2), gives
\[
 \boxed{\quad
 \mathbb P(C_{S_0}>u)\le\min(1,C\alpha/u),
 \qquad \alpha\lesssim u\le g/2 .
 \quad}                                                     \tag{4}
\]
For the positive record use its actual hitting tail, rather than the logarithmic first moment. For the negative record use \(J^-\le O_*\). Thus
\[
 \mathbb P(\text{gate death})\le C\alpha/\kappa,               \tag{5}
\]
and
\[
 \mathbb E[C_t1_{\{C_t\le2\kappa\}}]
 \le\mathbb E\min(C_t,2\kappa)
 \le C\alpha[1+\log(\kappa/\alpha)].                          \tag{6}
\]

The true receiving estimate can also avoid a square-root loss. Since
\[
 \tau(H')\le1+
 C_m\sum_{k=1}^m(O_*/g)^k,
\]
one has, for any one actual receiving event \(\mathcal D\),
\[
 \mathbb E[\tau(H')1_{\mathcal D}]
 \le\mathbb P(\mathcal D)+C\alpha/g.                          \tag{7}
\]
At the stopping mark,
\[
 C'\le2\kappa+\Delta J^++\Delta J^-+gB_r(H_-,H').
                                                               \tag{8}
\]
The actual stopped semimartingale identity gives
\[
 \mathbb E H_S^+
 \le \mathbb E H_0^++\mathbb E O_*+\mathbb E E_S
 \le C\alpha .
                                                               \tag{9}
\]
A positive record increment has \(H'>0\), so
\(\Delta J^+\tau(H')\le H_S^+\).
A negative record increment costs \(O(\alpha)\) after multiplication by \(\tau(H')\), by the fixed raw moments. Finally, SHC's pointwise true-receiver inequality
\[
 \tau(H')B_r(H,H')\le C B_{r+m}(H,H')
\]
on live senders, followed by the full original compensation bound, gives an \(O(\alpha)\) contribution from the last term of (8). Hence
\[
 \mathbb E[C'\tau(H')1_{\mathcal D}]
 \le 2\kappa[\mathbb P(\mathcal D)+C\alpha/g]+C\alpha .
                                                               \tag{10}
\]
There is no clipping of \(C'\) or \(H'\).

Let \(p_{\rm bad}\) be the probability of the nonzero original opposite/phase deaths; true middle-gray receivers have \(\tau(H')=0\). Combining (5), (7), and (10) proves
\[
 \boxed{\quad
 \mathbb E[(1+v(C'))\tau(H')1_{\{S\ {\rm is\ a\ nonzero\ death}\}}]
 \le C[\alpha/\kappa+p_{\rm bad}].
 \quad}                                                     \tag{11}
\]
The harmless \(\epsilon_s\) factor is absorbed in the constant. Continuous clock crossings have \(C'=U\le2\kappa\) and satisfy the same bound. Initial gate deaths use their actual initial values; \(K_0=B^{\rm opt}_0=B^{\rm pred}_0=0\) and the same raw moment argument controls them.

These estimates verify, in particular, the proposed schedule
\[
 \kappa=c\alpha\log A:
 \qquad
 \mathbb P(\text{gate})=O(1/\log A),\qquad
 \frac{\mathbb E[C1_{\{C\le2\kappa\}}]}{\kappa}
 =O(\log\log A/\log A).
                                                               \tag{12}
\]
On surviving records \(|H|\le2\kappa\). For a fixed structural small-Gaussian observation, the sharp-field fine geometry therefore needs only an age of order
\(\exp[-C\kappa/\alpha]=A^{-Cc}\).
This geometric assertion does not grant the same fine scale to an independently enlarged observation amplitude.

## 3. Frozen error records, with unchanged labels and weights

For auxiliary bookkeeping only, continue every stopped receiver by deterministic free flight:
\[
 \widetilde V_t=V_S,\qquad
 \widetilde X_t=X_S+(t-S)V_S\quad(t\ge S),
\]
and freeze its history labels
\[
 \widetilde H_t=H_S,\qquad \widetilde C_t=C_S.
                                                               \tag{13}
\]
Before \(S\), all variables are the actual original ones. In free coordinates
\(\widetilde X_t-t\widetilde V_t\) is constant after \(S\). The receiving value at \(S\), including a simultaneous original mark, is the real receiving value.

Keep the immutable original bit \(I\). Keep each record in the SAME one of its two source components:
\[
 dA_i(t)=\tau(\widetilde H_t)1_{\{I=i\}}\,d\mathbb P,\qquad
 dN_i(t)=v(\widetilde C_t)\tau(\widetilde H_t)
                      1_{\{I=i\}}\,d\mathbb P.              \tag{14}
\]
These are finite measures on the auxiliary phase space. Each component contains its live records and its separately marked frozen records. A death does not switch an \(A_i\) record into \(N_i\), and does not switch \(I\).

Thus a true death creates no removal in the enlarged measure: its full actual receiving \(A_i\) and \(N_i\) weights are simply retained at the receiver. Native clock immigration remains precisely the change of the existing \(N_i\) weight caused by \(\Delta C\); it is not an artificial change of source label.

The only physical jump row of the enlarged bookkeeping process is
\[
 \widetilde q_t(w)=1_{\{t<S\}}q_t(w).
                                                               \tag{15}
\]
Formula (15) is the ordinary-time compensator version. At the actual marked-current level the predictable sending indicator is \(1_{\{t\le S\}}\): the original stopping jump, when present, is included with its full receiving values. The two indicators agree only under \(dt\) integration, because the original jump compensator has a diffuse physical-time factor. No terminal mark is dropped.

It is even and lies in \([0,\Lambda]\). It is NOT uniformly bounded below on frozen records. Every lower-ellipticity or DFG coercivity statement must therefore remain restricted to the original live population.

By the raw taper moments,
\[
 \sup_t\operatorname{mass}(A_0+A_1)\le C .
\]
Equations (6) and (11) give
\[
 \sup_t\operatorname{mass}(N_0+N_1)
 \le e_\alpha:=
 C\left[
 \epsilon_s+\frac{\alpha}{\kappa}
                 (1+\log(\kappa/\alpha))+p_{\rm bad}
 \right]\longrightarrow0 .                                  \tag{16}
\]
This is a bound on the entire collected population, not a sum of separate fractional powers of individual death masses.

## 4. The six concave risks and a uniform noise-weight lemma

Fix \(0<p\le1/3\), put \(a=1-2p\), and use the six PSC30 risks
\[
 \begin{array}{ll}
 F_1=N^aA_0^pA_1^p,
 &F_2=B_a(M,N)A_0^pA_1^p,\\
 F_3=T^aN_0^p(A_1+N_1)^p,
 &F_4=T^aA_0^pN_1^p,\\
 F_5=T^aB_p(A_0,N_0)(A_1+N_1)^p,
 &F_6=T^aA_0^pB_p(A_1,N_1),
 \end{array}                                                \tag{17}
\]
where \(M=A_0+A_1\), \(N=N_0+N_1\), \(T=M+N\), and
\(B_q(x,y)=x^q+y^q-(x+y)^q\).

PSC proves that these functions are nonnegative, concave, coordinatewise nondecreasing, and degree one. It gives their exact signed source chain and
\[
 \sum_{j=1}^6\int F_j\le C_p e_\alpha^p
                                                               \tag{18}
\]
after any common mass-preserving observation.

The following extension of PST pays the accumulated-seed transport for every \(F_j\), despite its unbounded first variations.

Let \(w\ge0\) be any observation-noise weight independent of the latent input. Let \(Q_k(y)\) be the \(w\)-weighted observation density of input component \(k\). Then
\[
 \boxed{\quad
 \int DF_j(P(y))\cdot Q(y)\,dy
 \le C_p M_{\rm tot}(\mathbb E w^{1/p})^p.
 \quad}                                                     \tag{19}
\]
To prove it, first take a positive monomial
\(H=X^{\beta_1}Y^{\beta_2}Z^{\beta_3}\) with weights
\((\beta_1,\beta_2,\beta_3)=(a,p,p)\), where the three arguments are nonnegative linear aggregates of the four priors. For the \(X\)-derivative, conditional Jensen and Hölder give
\[
 \begin{split}
 \int X^{a-1}Y^pZ^p Q_X
 &\le
 \left(\int X[\mathbb E(w\mid X,Y_{\rm obs})]^{1/a}\right)^a
       M_Y^pM_Z^p\\
 &\le M_X^aM_Y^pM_Z^p(\mathbb E w^{1/a})^a .
 \end{split}
\]
The two other terms are analogous. Since \(a\ge p\), each moment is at most
\((\mathbb E w^{1/p})^p\). Euler's weights sum to one, and the product of aggregate masses is bounded by a constant times \(M_{\rm tot}\).

For \(F_2,F_5,F_6\), use
\[
 B_q(x,y)\le x^q+y^q,\qquad
 0\le\partial_xB_q\le qx^{q-1},\qquad
 0\le\partial_yB_q\le qy^{q-1}.
\]
Their coordinatewise gradients are dominated by finite sums of gradients of precisely such monomials. For example
\(\nabla F_5\le\nabla[T^a(A_0^p+N_0^p)(A_1+N_1)^p]\).
This proves (19), also when aggregates overlap.

For RPG's seed-transport score, \(w\le C|V_\zeta||G_{\rm std}|\). Choose its Student exponent
\[
 M_{\rm seed}>2d+1/p
\]
as well as the earlier RPG conditions. The normalized seed has
\(\mathbb E|V_\zeta|^{1/p}\le C_p\zeta\).
This follows by splitting its finite-rate large jumps and its bounded small jumps; both have the required finite moment and Lévy moment of order \(O(\zeta)\). Hence (19) yields
\[
 |{\cal T}_{F_j}(r)|\le C_p M_{\rm tot}\zeta^p/r.              \tag{20}
\]
The common observation amplitude cancels exactly, as in PST/RPG. No posterior lower bound is used.

## 5. The exact positive native currents need only the upper row bound

Observe the four priors (14) with ONE common RPG channel. At a current output let \(f_{j,A_i},f_{j,N_i}\ge0\) be the actual first variations of \(F_j\). The held-decision loss of one live original record of color \(i\) is
\[
 \tau(H)\,[f_{j,A_i}+v(C)f_{j,N_i}].
                                                               \tag{21}
\]
At fixed old \(C\), this is a nonnegative coefficient times the single convex height power \(\tau\). Its complete FNH receiving reserve is nonnegative for every actual original mark.

The continuous \(C\)-immigration is
\[
 G\,\tau(H)f_{j,N_i}\,dC^c/\kappa\ge0,
\]
and its actual receiving birth is
\[
 G'\tau(H')f_{j,N_i}\,\Delta C/\kappa\ge0.                    \tag{22}
\]
At a death these full receiving expressions remain in the frozen record, rather than being immediately subtracted as a sink.

Frozen records have no height drift, no history drift, and no physical mark. Their free flight is exactly canceled by the common free-coordinate observation bookkeeping. They contribute only their real observation covariance/seed derivative. There is no fictitious original stable current to subtract.

Consequently the exact auxiliary identity is
\[
 dE_j=d{\cal N}_j-
           ({\cal M}_j+{\rm Dil}_j+{\cal S}_j)\,dt,
 \qquad d{\cal N}_j\ge0,                                    \tag{23}
\]
with NO true-removal term. The positive current includes the original live \(dK\), all live full receiving Fenchel reserves, and (22).

Take a fixed height power \(m\) sufficiently large for the RPG full-mark inverse bound. That estimate uses only the upper bound and evenness of (15), so
\[
 |{\cal M}_j|
 \le C L_0^{-\sigma}E_j/r.                                  \tag{24}
\]
Indeed the live first-variation mass is at most the complete homogeneous mass:
\[
 \sum_{\rm live}\int
 G\tau(H)[f_{j,A_i}+v(C)f_{j,N_i}]
 \le \sum_kP_k\partial_kF_j=F_j .
\]
There is no lower row bound in this upper-current argument.

Similarly, on live senders \(|H|\le2\kappa\ll g\), so
\[
 -\tau'(H)/\tau(H)\le C_m/g,\qquad
 |{\cal S}_j|\le C_m e_j E_j/g.                              \tag{25}
\]
This uses Euler homogeneity rather than a bounded target first variation.

## 6. Unweighted auxiliary budget with all actual receivers retained

For definiteness take a legal RPG polynomial auxiliary schedule
\[
 \zeta=A^{-B_0},\qquad B_0p>1,\qquad
 L_0=A^P,\quad P\sigma>3,\qquad
 L=L_0\zeta^{-c_*},
                                                               \tag{26}
\]
and any lower age with \(\log(1/r_f)\le C A\).
Choose \(M_{\rm seed}\) and \(m\) as in Sections 4–5. No fine pure-color assertion is needed to bound these AUXILIARY endpoints: (18) already bounds every endpoint by \(C e_\alpha^p\).

At each fixed physical time the four priors, including their frozen records, are independent of observation age. PSC/RPG therefore give
\[
 \int{\cal D}^{\rm good}_{F_j}\,dr\le C_p e_\alpha^p.
\]
The complete seed defect is bounded by (20), and
\[
 \int |{\cal T}_{F_j}|\,dr\le C_p A^{1-B_0p}=o(1).
\]
The inverse term costs at most \(C A^{1-P\sigma}=o(1)\); the source costs
\(C\alpha/g\cdot\alpha=O(\alpha/A)\), or less using (18).

Integrating (23), discarding its favorable initial endpoint, and averaging over a bounded terminal-horizon interval gives
\[
 \boxed{\quad
 \sum_{j=1}^6\int d{\cal N}_j
 \le C_p\left[
 e_\alpha^p+A^{1-B_0p}+A^{1-P\sigma}+\alpha/A
 \right]=o(1).
 \quad}                                                     \tag{27}
\]
All original marks and their real stopping overshoots remain in this estimate. No individual death's mass was raised to a power and then summed.

For legality with unbounded first variations, use PSC's single common positive linear mixing of the four density coordinates. It preserves the exact six-term identity, concavity, and positive coefficients in (21)–(22). At fixed mixing parameter every first variation is bounded, so the localized true-current identity is ordinary. Its inverse and source bounds are uniform by Euler homogeneity, and its mass bound uses \(e_\alpha+O(\delta)\). Let the mixing parameter decrease to zero and use Fatou for every nonnegative native current. Initial gate atoms were already frozen with their true initial labels and weights, so they create no missing removal term.

## 7. What this solves, and the remaining two transfers

The frozen-record construction solves a genuine auxiliary receiver problem: raw-power first variations need not be estimated separately at each stopping death. The full true receiver is retained, its total source-component mass is small by (11), and a common four-coordinate risk prices that mass globally. The native upper budget is valid with \(q=0\) on those frozen records.

There are TWO independent remaining transfers.

**Original lower coercivity.** The enlarged population is not uniformly elliptic. DFG cannot be applied to it. The original live law still has its lower row bound, but comparing its receiving/source terms to (27) must be done explicitly. No fictitious frozen-record physical current, finite or infinite, has been inserted and subtracted.

**Observation and age.** Estimate (27) uses the declared growing-amplitude RPG observation and is unweighted in age. The main DFG current uses a sufficiently small structural Gaussian amplitude. One cannot replace that covariance by (26), nor assume that a budget for one observation kernel controls derivatives under another.

Even at the same observation, an unweighted \(o(1)\) budget does not imply
\(\int r^{-\gamma}d{\cal N}_j=o(1)\).
The crude bound would multiply (27) by \(r_f^{-\gamma}\). Under the sharpened schedule \(\kappa=c\alpha\log A\), one has
\(e_\alpha\) of order \(\log\log A/\log A\); multiplying its \(p\)-power by a fixed positive power of \(A\) does not vanish. A separate weighted transfer or a direct main-current receiver argument is therefore still required.

The actual law identity, the physical clock, and the upper/lower ellipticity distinction are preserved throughout. No resolution of the unrestricted Hölder target is claimed.


Version 2 clarifies the predictable sending indicator at the original stopping mark. No estimate or mathematical scope changed. The v1 frozen source is `66a4d36a3b2ae42ad1cff56ea54476808096fe90`; the independent forecast audit is `660c0fbed5734154166431b275be68a5779faadd`.
