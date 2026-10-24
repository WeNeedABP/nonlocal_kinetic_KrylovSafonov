# Exact spatial regeneration at a random reset time, and a finite-reset instability obstruction

**Status: COMPLETE AUXILIARY CANDIDATE, author checked; independent review requested.** These are actual-law statements for the finite-rate reset model. RRG1–RRG2 give a cutoff-uniform spatial minorant at the next reset, with an explicit physical-clock limitation. RRG3–RRG4 show that every fixed finite reset rate still permits the coefficient-instability mechanism of VRS. Neither result establishes the required fixed-physical-time label overlap or resolves the target.

Throughout this note d=1 and `0<sigma<2`. The original velocity generator has even density

\[
 J_\epsilon(t,x,v,w)
 =k(t,x,v,w)|w|^{-1-\sigma}
     \mathbf1_{\{\epsilon\le|w|\le L\}},
 \qquad \lambda\le k\le\Lambda,
 \tag{RRG0.1}
\]

where L>0 is fixed and epsilon>0 is the microscopic lower cutoff. An independent rate-q clock, q>0, resets the velocity to a fresh mark with probability density rho_*, independently of the pre-reset state and all previous noise. Position remains continuous and satisfies `dX=Vdt`. Every process is an explicit finite-proposal process. Constants may depend on L,q and the specified compact initial region, but not on epsilon or coefficient oscillation scales.

## RRG1 — A spatial minorant at the first reset

Fix a compact initial region `|x|+|v|<=R_0`. There are numbers
`epsilon_0>0`, `T_0<infinity`, `R_*<infinity`, and `p_*>0`, depending only on sigma,lambda,Lambda,L,R_0, such that the following holds for every `0<epsilon<=epsilon_0`, every starting physical time s, and every coefficient in RRG0.1.

Let S be the elapsed time of the first reset. For every Borel set `E subset I=[-1,1]`,

\[
 \boxed{\quad
 \mathbb P_{s,x,v}\{S\le T_0,\ X_{s+S}\in E\}
 \ge a_q |E|,
 \qquad a_q=\frac{q e^{-qT_0}p_*}{R_*}>0.
 \quad}
 \tag{RRG1.1}
\]

At this reset the fresh velocity U is independent of the entire pre-reset history. Hence, for every Borel set A in phase space,

\[
 \mathbb P_{s,x,v}\{S\le T_0,\ (X_{s+S},U)\in A\}
 \ge a_q\int_{-1}^1\int\mathbf1_A(y,u)\rho_*(u)\,du\,dy.
 \tag{RRG1.2}
\]

These are actual endpoint sublaw inequalities. They concern the reset endpoint after **forgetting its physical time**.

### Uniform crossing event for the original process

First run the original process without resets. A concrete positive-probability event makes X cross all of [-1,1] while its velocity stays bounded. For clarity take `T_0=3` and `V_*=20(R_0+2)`. In the short interval [0,1/10], prescribe a finite sequence of negative jumps whose sum changes the initial velocity to -V_*. In [1,11/10], prescribe a finite sequence of positive jumps whose sum changes -V_* to +V_*. Subdivide these changes into sufficiently many equal marks that every prescribed mark has magnitude at most L/2 and bounded below by a positive number a_* depending only on L,R_0. The first cluster can depend on the starting v, but its number of jumps and the lower/upper mark bounds can be chosen uniformly for |v|<=R_0. For example fix its number large enough that `(V_*+R_0)/N<=L/2`; its marks then have magnitudes in `[(V_*-R_0)/N,(V_*+R_0)/N]`. The second cluster is fixed.

Choose disjoint ordered time windows within the two clusters, and small mark neighborhoods, so that their total velocity error is at most a fixed eta>0. All selected marks stay within `[a_*/2,3L/4]` in absolute value. Choose a split radius r_0 below a_*/4. The upper proposal measure has intensity `Lambda 1_{r_0<|w|<=L}|w|^{-1-sigma}dw dt`, independent of the state; each proposal carries a further independent acceptance mark uniform on [0,Lambda] and is accepted exactly when that mark is at most the current k. Require exactly the prescribed large proposals with acceptance marks below lambda/2, and no other proposal with |w|>r_0 before time 3. Thus this event has a structural positive probability, uniformly over initial states in the compact region and all coefficients. Take `epsilon_0<=r_0` so every prescribed proposal lies above the actual lower cutoff and is surely accepted.

Conditioning on the complete large-proposal configuration leaves the accepted smaller-jump sum a martingale. Its conditional quadratic variation is at most `C Lambda r_0^{2-sigma}` over the fixed time horizon. By decreasing r_0, the conditional probability that its maximum exceeds eta can be made at most one half. This remains true with arbitrary future state-dependent acceptance: the smaller proposal drivers are independent of the conditioned configuration, their acceptance is predictable, and evenness cancels the finite-annulus drift.

For sufficiently small eta and mark/time neighborhoods, the resulting actual path satisfies

\[
 X_{s+1}<-1,\qquad X_{s+3}>1,\qquad
 \sup_{0\le t\le3}|V_{s+t}|\le R_*:=V_*+1.
 \tag{RRG1.3}
\]

For example, on the negative leg the skeleton satisfies
`X_(s+1)<=1.1 R_0-0.9 V_*`, and at time 3 its lower bound is
`-R_0+0.8 V_*`; both have a fixed margin beyond the desired endpoints. Small cumulative errors preserve those inequalities. Denote the event in RRG1.3, with these prescribed-noise successes, by G; its probability is at least p_*>0. The entire successful path stays in a fixed larger compact region as well. This is a path crossing event, not a minorant for arbitrary terminal receiving sets. If a shorter prescribed positive horizon is needed, compress the displayed time windows by its fixed ratio to 3 and increase V_* and the finite number of bounded marks accordingly. The same proof then gives a positive minorant with constants additionally depending on that horizon; in particular a horizon at most one is possible.

### Occupation of every fixed spatial subset during a crossing

For any absolutely continuous path obeying RRG1.3 and any Borel E subset [-1,1],

\[
 \int_0^{T_0}\mathbf1_E(X_{s+t})dt\ge |E|/R_*.
 \tag{RRG1.4}
\]

Indeed the path crosses from below -1 to above 1 and has speed at most R_*. Apply the one-dimensional change-of-variables inequality to that portion of the path, or use the Lipschitz primitive `F_E(z)=integral_(-1)^z 1_E(y)dy`: its change across the crossing is |E| and its total variation along the path is at most `integral 1_E(X)|V|dt`. This proves RRG1.4 without requiring E to be an interval or open.

Construct an independent exponential S on the original no-reset path space. Up to S this is exactly the first-cycle law of the reset process. Independence gives the exact identity

\[
 \mathbb P\{S\le T_0,X_{s+S}\in E\}
 =\mathbb E\int_0^{T_0}q e^{-qt}\mathbf1_E(X_{s+t})dt.
 \tag{RRG1.5}
\]

On G, RRG1.4 bounds this integral below by `q e^{-qT_0}|E|/R_*`. Averaging proves RRG1.1. Extending the original path past S merely supplies a convenient independent-clock construction; it does not change any actual first-cycle marginal or anticipate the reset. The independence of its fresh velocity mark proves RRG1.2.

## RRG2 — What this does and does not regenerate

If k is autonomous, the sequence of post-reset phase states is a genuine time-homogeneous Markov chain. RRG1.2 is a common phase-space minorant for its one-step kernel from the displayed compact region. In particular two such **embedded-chain** transitions can be coupled to have the same post-reset state with a uniform positive probability. This is stronger than an open-ball support statement and uses actual arbitrary-set domination.

It is not a coupling at one common physical time. The two elapsed reset times in such a state coupling can differ, and their joint laws with the landing positions need not share the displayed product minorant. Even for autonomous coefficients, a common endpoint at different clocks does not immediately give a fixed-time transition coupling, nor an estimate for a source accumulated at matching physical times. Cycle-time or aperiodicity control in physical time is a separate obligation.

For arbitrary measurable time dependence, the Markov state of the embedded chain must additionally contain the physical clock. RRG1.2 has integrated that clock out, and therefore is not a minorant on this extended state space. The next kernel after the two matched spatial/velocity endpoints can depend on their different clocks. Synchronous continuation as if those operators agreed would be false.

The distinction is elementary: for a deterministic path X_t=t and an independent exponential observation time S, X_S has a positive density on an interval whereas `(S,X_S)` is supported on a diagonal. This example illustrates only the logical insufficiency of a spatial marginal minorant; it has no stable noise and is not an obstruction under the full target hypotheses. No joint clock-position minorant is claimed or refuted here for the actual model.

## RRG3 — Every fixed finite reset rate retains coefficient instability

Here fix any L>0, q>0, and an even smooth compactly supported probability density rho_* in [-1,1] with positive variance. Put

\[
 c_\rho=\int\cos v\,\rho_*(v)dv>0.
\]

Fix any strict ellipticity interval `0<lambda<Lambda`. There exist pairs of time- and position-independent coefficients `k_n^0<=k_n^1` on the original increment region, common lower cutoffs epsilon_n>0 tending to zero, and eta_n tending to zero, such that

\[
 \lambda\le k_n^i\le\Lambda,\quad
 k_n^i(v,w)=k_n^i(v,-w),\quad
 0\le k_n^1-k_n^0\le2\eta_n,
 \tag{RRG3.1}
\]

\[
 \sup_v\int_{\epsilon_n\le|w|\le L}
 w^2[k_n^1-k_n^0](v,w)|w|^{-1-\sigma}dw\longrightarrow0,
 \tag{RRG3.2}
\]

but their actual reset processes, from the same deterministic initial state `(X,V)=(0,0)` and with the **same** q,rho_*, satisfy

\[
 \left|\mathbb E_1\cos V_1-\mathbb E_0\cos V_1\right|
 \ge c_{q,L}>0.
 \tag{RRG3.3}
\]

The positive constant is allowed to depend on the fixed reset rate and upper cutoff; there is no assertion that it stays positive as q tends to infinity. Thus no fixed finite reset rate restores a coefficient-continuity modulus uniform over radial microstructure, even when the added original martingale has vanishing quadratic variation. This concerns **different kernels**. It is not a counterexample to same-kernel starting-point mixing, reset observability, or the original Holder estimate.

### Exact modifications of the checked VRS construction

Use VRS7 in `variable_reference_stability.md`, whose VRS1–VRS7 prefix was independently reviewed at `7b1691cdb0d66a297c0daef5c15e742d4bc11ea3`; VRS8 records the small-quadratic-variation strengthening. Retain
`a=(lambda+Lambda)/2`, `kappa=(Lambda-lambda)/4`, the micro-shells
`[1/n_j,2/n_j]`, and replace the fixed coarse shell by `M_L={L/2<=|w|<3L/4}`. No VRS argument uses its original numerical endpoints: only its positive finite rate and separation from all micro-shells matter. Replace the additive reference L_0 by its fixed upper truncation L_(<=L), and add the same bounded reset operator `q(R-I)` to both laws, where `R phi=integral phi rho_*`.

Before the eventual lower truncation, the two coefficients are exactly

\[
 k^0(v,w)=a+\kappa\Phi_N(n_1v,\ldots,n_Nv)
                    \mathbf1_{M_L}(w),
\]

\[
 k^1(v,w)=k^0(v,w)+\eta\sum_{j=1}^N
      [1+\cos(n_jv)]\mathbf1_{\{1/n_j\le|w|<2/n_j\}},
 \tag{RRG3.4}
\]

on |w|<=L. Choose separated integers `n_1>max(2,8/L)`, `n_(j+1)>2n_j`, eta sufficiently small, and the smooth bounded gate Phi_N precisely as in VRS7. The coarse operator L_M now denotes the jump operator restricted to M_L. Shell separation gives the pointwise bounds RRG3.1.

The microscopic invariant laws remain exactly the VRS7 laws: Haar H for the old process and pi_eta for
`a L_0+eta(1+cos y)L_1` for the new one. To check the changed two-scale interface rather than assume it, divide the test equation at frequency `k+ell n` by n^sigma. The upper-truncated additive symbol satisfies

\[
 n^{-\sigma}\int_{|w|\le L}
 [1-\cos((k+\ell n)w)]|w|^{-1-\sigma}dw
 \longrightarrow c_\sigma|\ell|^\sigma,
\]

by the substitution z=nw and dominated convergence (with the usual quadratic bound near zero). The microscopic shell is unchanged. Every old fixed shell and the coarse gate has a bounded rate; the reset operator has norm at most 2q on bounded functions. All of these terms therefore vanish in the divided high-frequency equation. On a fixed low Fourier mode the newest shell is still bounded by `C k^2 n^{sigma-2}` and vanishes, while the common reset operator passes unchanged. The same equicontinuity, lifted disintegration, unique micro-invariant identification and bounded-perturbation uniqueness proof as VRS3 applies. In particular it retains the deterministic initial state and convergence at terminal time, not merely spacetime weak convergence.

Successively eliminating the fast phases therefore gives the effective coarse velocity generators

\[
 A_i=aL_{(\le L)}+\kappa p_i L_M+q(R-I),
 \qquad p_1-p_0\ge3/4.
 \tag{RRG3.5}
\]

This is the same iterated finite-choice procedure as VRS4/VRS7; both laws' finitely many error requirements are imposed together. The common reset law on real velocities projects to its probability on the circle, so the periodic Fourier calculation applies to the real process exactly.

Write

\[
 \psi_L=\int_{|w|\le L}(1-\cos w)|w|^{-1-\sigma}dw,
 \quad q_M=\int_{M_L}(1-\cos w)|w|^{-1-\sigma}dw>0,
 \quad A_p=a\psi_L+\kappa p q_M+q.
\]

For the effective generator with parameter p, the cosine moment from zero obeys the exact scalar equation
`m'=-A_p m+q c_rho`, `m(0)=1`. Thus at time one it is

\[
 F(p)=e^{-A_p}+q c_\rho\frac{1-e^{-A_p}}{A_p}.
 \tag{RRG3.6}
\]

The derivative of `(1-e^{-A})/A` is `[(A+1)e^{-A}-1]/A^2<=0`. Since c_rho>0,

\[
 F'(p)\le-\kappa q_M e^{-A_p},\qquad
 F(p_0)-F(p_1)
 \ge D_{q,L}:=\frac34\kappa q_M
             e^{-a\psi_L-\kappa q_M-q}>0.
 \tag{RRG3.7}
\]

For each sufficiently small eta, choose the finite separated frequency list so both actual terminal moments are within `D_(q,L)/8` of their effective values.

### Actual finite lower cutoff and small added noise

After this finite list has been fixed, remove all original jumps with `|w|<epsilon`, taking `epsilon<1/n_N`. The two changed base generators are `a L_(epsilon<=|w|<=L)`; the common reset and all microscopic/coarse shells are fixed bounded perturbations. Their additive convolution semigroups converge strongly on the circle to those of `a L_(|w|<=L)` as epsilon decreases to zero, because the Fourier error is at most `C k² epsilon^(2-sigma)`. The bounded-perturbation series, including the reset term, transfers that convergence to both full semigroups. Choose epsilon so the extra error in each terminal cosine moment is at most `D_(q,L)/8`, and additionally epsilon tends to zero along the construction. The gap is then at least `D_(q,L)/2`, proving RRG3.3.

All processes at this final stage are literal finite-activity original jump processes plus the common finite-rate reset clock. In particular their real velocities and integrated positions have finite moments of all fixed orders over finite times, since both original marks and reset marks are bounded. No rough limiting process is needed.

The nested frequency choices can also require n_1 to tend to infinity. Just as in VRS8,

\[
 \sup_v\int w^2(k^1-k^0)(v,w)|w|^{-1-\sigma}dw
 \le C_\sigma\eta\sum_{j=1}^N n_j^{\sigma-2}
 \le\frac{C_\sigma\eta}{1-2^{\sigma-2}}n_1^{\sigma-2}\longrightarrow0.
\]

The common lower/upper truncations and reset cancel in the difference. Represent the new process by the old generator evaluated at the new state plus this additional finite even channel and the same reset rule. Its added channel is a martingale whose expected squared maximum is at most four times its time-integrated quadratic-variation bound. This proves RRG3.2 and the asserted actual-noise interpretation. It does not say that the two full paths differ by this added martingale: their state-dependent reference acceptances can differ.

## RRG4 — Exact outstanding reset interface

RRG1 gives a genuine arbitrary-set minorant at a random reset endpoint after its clock is forgotten, and a genuine embedded-chain minorant for autonomous kernels. RRG3 shows that small added noise or a uniformly small coefficient perturbation still cannot be upgraded to endpoint total-variation stability at any fixed finite q. Neither assertion provides or refutes the desired overlap of two nearby starts under **one** arbitrary kernel at a common deterministic physical time.

The remaining reset route would need a joint clock-state regeneration, a quantitative physical-time coupling of cycles, or a same-kernel label argument that survives arbitrary measurable future dynamics. The collision trace of RCI5 and a Brownian/Wasserstein approximation of the corrected martingale do not supply that interface. No such additional theorem is claimed here.
