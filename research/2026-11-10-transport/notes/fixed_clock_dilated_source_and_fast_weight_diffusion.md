# A broad genuine source keeps the diffusion experiment on the physical clock

Date: 2026-11-10 UTC. Author: `/root/old_prior_current`.
Abbreviation: **FCD**. Status: auxiliary scaling and diffusion theorem;
independent audit requested. Uniform spatial occupation remains open.

This is the fixed-physical-time variant requested in the ARH audit. It changes
the genuine source, ground state, and reset rate by their exact stable scalings.
The velocity normalization varies, but the observed time and position do not.
Consequently a fixed physical spatial decoder remains fixed. This gives a
meaningful uniform-integrability criterion for one fixed failure law; it does
not establish that criterion. Archived FRF/FSD already used broad Gaussian
resets on a fixed physical clock and proved stronger *observed* mixing estimates.
The new content here is compatibility with the fast-weight full-bracket and
moment construction, with every changed constant and drift accounted for.

## 1. One original law and scaled genuine channels

Fix \(0<\sigma<2\), \(m=d+\sigma\), and one original common conservative
family with transport \(X'=V\), increment-even row \(q\), and fixed
\(\lambda\le q\le\Lambda\), on physical time \([0,T]\). Its initial
tagged law is
\[
 B_i(dx,dv)=\zeta_i(dx)r_0(v)dv,
 \tag{FCD1}
\]
with fixed compact spatial support, positive masses of both tags, and one
probability receiver \(r_0\), independent of \((x,i)\). No initial
unweighted velocity moment is required. All statements below are on this
specified actual continuation and its true path observables.

Use FGT's natural receiver \(r\) and a fixed fast Student
\(g(v)=c\langle v\rangle^{-M}\),
\(M>\max\{d+2,4\}\), with amplitude small enough that
\(g(v)r(y)dy\) is a genuine part of every original lower row. Put
\[
 a_*:=\int r g>0,\qquad \eta=\frac{rg}{a_*},\qquad
 \Sigma=\int u\otimes u\,\eta(u)du>0.
 \tag{FCD2}
\]
For a scale \(R\ge1\), define
\[
 r_R(v)=R^{-d}r(v/R),\qquad
 g_R(v)=R^{-\sigma}g(v/R).
 \tag{FCD3}
\]
The product \(g_R(v)r_R(y)dy\) is again a genuine original channel.
Indeed the lower row and the product both gain the factor \(R^{-d-\sigma}\)
under \((v,y)=(Ru,Ru')\); the base product domination applies exactly.
No claim that \(g_R\le g\) or that its receiver stays fixed is needed.
Its total incoming rate is \(g_R(v)\le C R^{-\sigma}\).

## 2. Actual ground-state law and its uniform native domination

Write \(U=V/R\) and
\(q_R(t,x,u,z)=q(t,x,Ru,Rz)\). This normalized row is still even and
between \(\lambda\) and \(\Lambda\). The potential obeys
\[
 \frac{L_qg_R(v)}{g_R(v)}
       =R^{-\sigma}\frac{L_{q_R}g(u)}{g(u)}
       \ge-C_MR^{-\sigma}.
 \tag{FCD4}
\]
This is exact homogeneous scaling of the centered original operator.
The amplitude in FCD3 cancels from the potential.

Tilt the initial velocity to
\[
 r_0^{(R)}(v)=\frac{r_0(v)g(v/R)}{a_0(R)},
 \qquad a_0(R)=\int r_0(v)g(v/R)dv.
 \tag{FCD5}
\]
Since the radial function \(g(v/R)\) increases with \(R\),
\(a_0(R)\ge a_0(1)>0\), and dominated convergence gives
\(a_0(R)\to g(0)\). The full tagged path density through any bounded
stopping time \(\tau\le T\), relative to the original law FCD1, is
\[
 Z_\tau^{(R)}
 =\frac{g(V_\tau/R)}{a_0(R)}
   \exp\!\left[-R^{-\sigma}\int_0^\tau
      \frac{L_{q_R}g(U_s)}{g(U_s)}ds\right]
 \le C_T.
 \tag{FCD6}
\]
FGT's stopped product-martingale proof applies, with the lower potential
FCD4. It gives a common conservative transformed family. The constant
\(C_T\) is uniform in \(R\), unlike a bound that discards the scale
from the initial normalizer. The density is strictly positive on every
original finite path, so this finite-horizon change is equivalent to the
original law. Spatial and tag birth masses are unchanged.

Under this transform the marked source becomes
\[
 g_R(v)r_R(y)\frac{g_R(y)}{g_R(v)}dy
    =a_*R^{-\sigma}\eta_R(y)dy,
 \qquad \eta_R(y)=R^{-d}\eta(y/R).
 \tag{FCD7}
\]
Its native rate is \(a_*R^{-\sigma}\), and its velocity covariance is
\(R^2\Sigma\). These are both part of the changed experiment.

## 3. Accelerate this channel on the unchanged physical interval

Increase its rate from \(a_*R^{-\sigma}\) to
\(a_*R^2\), keeping the receiver \(\eta_R\). The multiplier is
\(c_R=R^{2+\sigma}\). This is an actual finite-channel likelihood,
not an independent noise attached to an observation. If \(N_T^{(R)}\)
is its count before acceleration, then
\[
 \mathcal L_R
 =c_R^{N_T^{(R)}}
       \exp[-a_*R^{-\sigma}(c_R-1)T].
 \tag{FCD8}
\]
For each fixed \(R\), it is positive, has mean one, and changes only
the marked channel. For every fixed \(q>1\),
\[
 \mathbb E^g\mathcal L_R^q
 =\exp\{a_*TR^{-\sigma}(c_R^q-qc_R+q-1)\}
 \le\exp\{C_T R^{\,2q+\sigma(q-1)}\}.
 \tag{FCD9}
\]
Together with FCD6 this implies, for every specified \(0\le W\le1\)
with original expectation at most \(D\),
\[
 \mathbb E^{R}W
 \le C_T\exp\{C_T R^{\,2q+\sigma(q-1)}\}
                         D^{1-1/q}.
 \tag{FCD10}
\]
Thus a scale tending to infinity as a sufficiently small fixed power of
\(\log(1/D)\) preserves bounded native errors on the **same physical
horizon \(T\)**. For example, with \(q=2\), any
\(R(D)=(\log(1/D))^\theta\), \(0<\theta<1/(4+\sigma)\), works.
This statement requires the original native error on \([0,T]\), not a
budget on an expanding interval.

Let \(L^{g}_{q_R}\) be the full normalized transformed velocity generator,
and define its normalized residual
\(L^{\rm res}_{q_R}=L^{g}_{q_R}-a_*(P_\eta-\operatorname{Id})\).
The exact accelerated generator in \((X,U)\), on physical time, is
\[
 \boxed{\quad
 \mathcal A_R=R u\cdot\nabla_x
       +R^{-\sigma}L^{\rm res}_{q_R}
       +a_*R^2(P_\eta-\operatorname{Id}).
 \quad}
 \tag{FCD11}
\]
The original coefficient is allowed to read the true state \((t,x,Ru)\).
It has not become independent of position. The normalized residual is not
even; its full compensated drift and all its large marks remain present.

## 4. Uniform normalized moments and the small residual bracket

Let \(a_2^{q_R}(t,x,u)\) and \(b^{\rm res}_{q_R}(t,x,u)\) denote RLB's
full quadratic rate and full residual drift for the normalized row. Uniformly
in that row,
\[
 |b^{\rm res}_{q_R}|\le B(u):=C\langle u\rangle^{M-m+1},
 \qquad \sup_u g(u)B(u)^p<\infty
 \quad\left(1<p\le\frac{M}{M-m+1}\right).
 \tag{FCD12}
\]
For a fresh residual leg, normalized velocity time is
\(\delta=R^{-\sigma}\ell\) during physical duration \(\ell\).
The product/no-reset density gives
\[
 \mathbb E^{\rm res}\langle U_\ell\rangle^P
       \le C_P e^{\kappa R^{-\sigma}\ell},\quad 0\le P\le M,
 \qquad
 \mathbb E^{\rm res}B(U_\ell)^p
       \le C_p e^{\kappa R^{-\sigma}\ell}.
 \tag{FCD13}
\]
This also holds at bounded stopping times for the velocity powers. For the
initial receiver in FCD5 use the uniformly positive normalizer \(a_0(R)\).
Every argument here depends only on velocity tests and its predictable jump
characteristics. The transport speed \(Ru\), or \(R^{1+\sigma}u\)
after changing to normalized velocity time, does not enter the potential,
maximal-increment, or Lyapunov bounds. Thus RLB's use here does not presume
the false identity \(X'=U\).

The exact last-reset formula, now with rate \(a_*R^2\), and FCD13 give
\[
 \sup_{R\ge R_0}\sup_{t\le T}
       \mathbb E^R[\langle U_t\rangle^P+B(U_t)^p]\le C_{P,p,T}.
 \tag{FCD14}
\]
In fact the same renewal estimate is uniform in arbitrary physical time
once \(a_*R^2\ge2\kappa R^{-\sigma}\). Only the fixed interval is
needed here.

RLB's proof also gives, for a residual leg with \(R^{-\sigma}\ell\le1\),
\[
 \mathbb E^{\rm res}\int_0^\ell R^{-\sigma}
                   a_2^{q_R}(s,X_s,U_s)ds
             \le C(R^{-\sigma}\ell)^{1/2}.
 \tag{FCD15}
\]
To check the scaling directly, the original normalized velocity tail is
\(C\min(1,R^{-\sigma}\ell z^{-\sigma})\); the product likelihood
keeps bounded fourth stopping moments. RLB's \(4/3\)-moment argument
therefore gives the quadratic Lyapunov modulus
\(C(R^{-\sigma}\ell)^{1/2}\), and its normalized Foster inequality
pays the left side of FCD15. For larger \(\ell\), the global bound is
\(C(1+R^{-\sigma}\ell)\).

Integration against the next reset survival \(e^{-a_*R^2\ell}\) costs
at most \(C R^{-1-\sigma/2}\) per source-start leg. There are
\(1+a_*R^2T\) expected starts, so
\[
 \boxed{\quad
 \mathbb E^R\int_0^T R^{-\sigma}a_2^{q_R}(t,X_t,U_t)dt
                 \le C_T R^{1-\sigma/2}.
 \quad}
 \tag{FCD16}
\]
The statement is for the full transformed quadratic rate, which dominates
the actual residual one. It has not been replaced by a pointwise bounded
rate. The source-averaged nature of FCD15 is retained when summing legs.

## 5. Corrected position and exact Brownian limit

Set
\[
 Z_t^R=X_t+\frac{U_t}{a_*R}
       =X_t+\frac{V_t}{a_*R^2}.
 \tag{FCD17}
\]
The compensated velocity equation cancels transport against the mean reset
drift exactly. On the physical clock,
\[
 Z_t^R=Z_0^R+\frac{R^{-1-\sigma}}{a_*}
          \int_0^t b^{\rm res}_{q_R}(s,X_s,U_s)ds
          +J_t^{R,\rm res}+J_t^{R,\rm reset}.
 \tag{FCD18}
\]
FCD14 makes its full drift vanish in expected total variation, at rate
\(O(R^{-1-\sigma})\). FCD16 and the maximal martingale inequality give
\[
 \mathbb E\sup_{t\le T}|J_t^{R,\rm res}|^2
                 \le C_T R^{-1-\sigma/2}\longrightarrow0.
 \tag{FCD19}
\]
The reset bracket is exactly
\[
 \langle J^{R,\rm reset}\rangle_t
      =\frac1{a_*}\int_0^t[\Sigma+U_s\otimes U_s]ds.
 \tag{FCD20}
\]

For bounded smooth \(\Phi\), divide its generator identity by
\(a_*R^2\). Its reset term gives
\(\int_0^t(\Phi(U_s)-\langle\Phi\rangle_\eta)ds\).
The endpoint is \(O(R^{-2})\), and its divided reset martingale is
\(O(R^{-1})\) in maximal \(L^2\) norm. For the residual use
\(|L^{\rm res}_{q_R}\Phi|\le C_\Phi(B+a_2^{q_R})\), FCD14 and
FCD16. Its divided integrated expectation is
\(O(R^{-1-\sigma/2})\), and its divided martingale is smaller. Thus
\[
 \sup_{t\le T}\left|\int_0^t
       [\Phi(U_s)-\langle\Phi\rangle_\eta]ds\right|
                       \longrightarrow0
               \quad\hbox{in probability}.
 \tag{FCD21}
\]
Smoothly truncate the quadratic tests, using the uniform \(P>2\) moment
to remove their tails. FCD20 converges uniformly in probability to
\(2t\Sigma/a_*\).

For every fixed \(\varepsilon>0\), the residual stopping moments on a
leg capped at \(T\), followed by the expected union over reset starts,
give
\[
 \mathbb P^R(\sup_{t\le T}|U_t|>\varepsilon R)
       \le C_T(1+R^2)(\varepsilon R)^{-P}\longrightarrow0,
       \qquad 2<P\le M.
 \tag{FCD22}
\]
The bounded stopping-moment constant is uniform because
\(e^{\kappa R^{-\sigma}T}\) is bounded. Hence \(Z^R-X\to0\)
uniformly in probability, and reset martingale jumps vanish. The bracket
increment bounds from FCD14 give tightness; the converging bracket and
vanishing jumps identify every martingale limit as Brownian motion of
covariance \(2\Sigma/a_*\), in a filtration containing the immutable
initial tag. Its increments are consequently independent of that initial
tag and starting position.

It follows that the **entire tagged position family**, on the fixed physical
clock, converges weakly in path space to
\[
 \boxed{\qquad X_t=X_0+\sqrt{2\Sigma/a_*}\,W_t,
       \quad W\hbox{ independent of }(I,X_0).
       \qquad}
 \tag{FCD23}
\]
Uniqueness of this limiting law removes the need to select a subsequence.
No original or transformed terminal density is assumed in this proof.

The same generator calculation for \(\psi(t,X)\Phi(U)\), divided by
\(a_*R^2\), has a transport term \(O(R^{-1})\) and the residual bound
just used. Thus the expected tagged joint occupations converge weakly to
the limiting tagged spatial occupation times \(\eta(u)du\). This remains
a weak local-equilibrium statement, not total-variation convergence of
the actual phase or spatial populations.

## 6. Fixed-decoder criterion and exact native limitation

Suppose the one original law in FCD1 additionally has a fixed Borel spatial
decoder on the physical interval:
\[
 I=\chi(t,X_t),\qquad dt\otimes\mathbb P\hbox{-almost everywhere}.
 \tag{FCD24}
\]
All finite changes FCD6 and FCD8 are equivalent path laws, so the **same**
\(\chi(t,x)\) satisfies FCD24 under every accelerated scale. There is no
replacement by \(\chi(Rt,x)\). If a birth coordinate is observed, the
same statement is fiberwise; positive overlap then requires the corresponding
nontrivial common tagged birth fibers, rather than only aggregate tag masses.

Here is a precise sufficient new premise:

> The total physical spatial occupations of these actual scale-\(R\) laws
> are uniformly integrable relative to \(dt\,dx\) on compact subsets of
> one positive observation interval \([t_0,T]\), \(t_0>0\).

Path tightness supplies tails. This premise and weak convergence pass the
fixed bounded Borel decoder through the limit: approximate \(\chi\) in
Lebesgue measure on a compact box by bounded continuous functions, use uniform
integrability to make that approximation small for every actual occupation,
and then pass continuous tests by FCD23. It would follow that the two limiting
tagged Brownian occupations are separated by \(\chi\). Their Gaussian
densities have a fixed common positive lower bound on a spatial ball, from
the compact initial supports and positive tag masses. This is a contradiction.

FCD does **not** prove the displayed premise. Uniform integrability of
\(Z^R\) would not suffice for \(X\) merely because FCD22 makes them close.
The ordinary covariance determinant still may degenerate at microscopic
positions. The exact source/reset structure, beyond its weak limit and
moment bounds, must enter a further argument.

There is a second limit-order distinction. Applying FCD10 directly to a
varying native \(\alpha,j\) family can produce varying decoders even
on this fixed physical clock. For that coupled use, uniform integrability
alone is insufficient unless a fixed or convergent decoder has separately
been obtained. Strong tagged occupation convergence or a uniform noisy trace
would still suffice. FCD24 is an explicit fixed-law hypothesis, not a
consequence of a sequence of small Bayes risks.

## 7. Relation to the existing fast-reset archive and evidence

FRF/FSD/FRTC already studied a fixed physical clock with reset rate \(q\)
and Gaussian receiving covariance \(q\). They retain the original stable
component and prove positive tagged overlap after Gaussian observation at
scales above \(q^{-1-1/\sigma}\), with every final no-reset edge included.
Their remaining fixed-decoder trace was explicit. FCD23 is not advertised
as an improvement over those observed comparisons. It records a compatible
fast-ground-state law in which full compensated brackets and normalized
higher moments are also paid, and separates the fixed-clock UI criterion
from ARH's changing-clock decoder issue.

Exact inputs read and used:

- FGT, `fast_student_ground_state_native_transfer_and_jump_moments.md`,
  `fae39520f1f63fe17a4e092914784ccfa9e8b9be`, with root audit
  `e90ec477b6f2886374e38c06f4bc840e093b1900`.
- RLB, `source_start_residual_small_time_bracket_and_drift_moments.md`,
  `c44860608dfb7f2ea970a4f48432859ea3b15ba7`, with root audit
  `8eda4a2d68bff839c903c4fa5f19a3d6d181cad4`. FCD13--16 explicitly
  recheck its velocity-only arguments after the transport and time scaling.
- ARH v2, `accelerated_reset_renewal_and_bounded_drift_diffusion_limit.md`,
  `a9062efc0d77201e1f26605018251cc48eaa855b`, for the renewal and
  corrector proof structure and its stated strong-occupation gate.
- FRF/FSD/FRTC, fully read under
  `research/legacy-root/notes/2026-10-27a/`; their complete current filenames
  are listed in ARH. The exact fixed-time source/weight scaling FCD3--11
  is derived above rather than imported from their Gaussian experiment.

Next executable action: independently audit the original channel domination,
the initial normalizer and full path density, the residual time factors in
FCD15--20, and the fixed-law/fixed-decoder hypothesis in the UI criterion.
Then prove an actual spatial occupation estimate; a further weak limit alone
would repeat the archived gate.
