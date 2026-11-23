# Rare birth can retain a linear gray-penalty loss in a finite-state model

Date: 23 November 2026. Author: `/root/proof_frontier`.
Identifier: **RBD37**.
Claim status: **proved auxiliary finite-state construction, pending independent audit**. The numerical instance is exploratory exact-formula evaluation, not interval certification.

This is **not** a kinetic, native-profile, actual-RTO-observer or target counterexample. Its purpose is to test which hypotheses can yield a sublinear loss in the gray coefficient R. Unlike the earlier instantaneous JZF example, this construction has own-zero birth, a fixed-horizon uniformly bounded unscaled source/action budget, an actual conservative source-feasible history, and the exact raw optimizer on that history. The complete original material derivative and a literal common future buffer are retained.

## 1. What is proved, and what is missing

Write L=H/R and let R,L tend to infinity. There is a six-state, time-inhomogeneous continuous-time Markov model, with fixed row interval `[a,b]`, two complementary cap fields in `[0,H]`, and a fixed finite observation kernel, such that:

* At the two initial anchors the own cap and pooled gray height D are zero.
* The original sources and the actual constrained sources have a uniform deterministic bound supported in one fixed early birth interval. The unscaled curvature and material actions are uniformly bounded on a fixed horizon.
* A rare population of mass comparable to `1/L=R/H` enters fields with own height comparable to L. Its mean gray height stays bounded.
* The actual row maximizes the JCL raw first variation subject to both cap-source constraints at almost every calendar time. All receiver values of this finite model are retained.
* After the birth interval, the **shifted** signed functional has a positive interval ending at a zero with complete derivative at most `-c/L`, where c>0 is fixed. Its terminal age can stay in a fixed compact positive interval.

Consequently the PGC-type budgets, own-zero birth, and this constrained optimization do not by themselves force an error `Psi(R)/H` with `Psi(R)=o(R)` and fixed finite clock exponents. The actual stable kinetic geometry, native field structure and RTO observation must supply any additional gain.

The model's limitations are exact: its graph has no full stable kinetic floor, its early birth edges are switched off, its observer is a fixed finite kernel, and it does not have the native fixed positive coarse entrance. No transfer to the actual GRC/SLC family is asserted.

## 2. Exact inherited inputs and new calculation

The finite root calibration is modeled on JZF35, `../../2026-11-22-rigorous-transfer/notes/challenge_joint_gray_zero_face_free_row_obstruction.md`, exact blob `aa833b1396099952e5c8ad9373f68eaccf208bbf`, and its matched audit `5d31c5c0733693ff78ba95a809db60776cc17268`.

The selected-term distinction was checked against NDS35, `2e3a9cd61bf3179d56a406677a836794d479fead`, with audit `4b2e053eb204f8c18892537e9561976feac9e2cc`. The budget identities are the algebraic finite-jump analogues of PGC35, `d51f6af0382a6a33828fdc439d07c9addbe04fd8`, with audit `80b91d9b118cb35215c0cd1029a93376a3f517d7`.

The complete sources and these audits were read. The earlier notes do not contain the rare-birth history constructed below. No old instantaneous example is being relabeled as a native history.

## 3. A two-site, two-colour JZF seed

Fix `0<a<lambda<b`, B>0, `0<rho<1`, and write `ell=exp(-B)`. Take a small positive target contrast eta. There are four rare states `(i,s)`, with colour i in `{0,1}` and s in `{+,-}`. Within either colour, the target conditional probabilities are

\[
 \pi_+=(1+\eta)/2,\qquad \pi_-=(1-\eta)/2.
 \tag{R1}
\]

The two colours have equal mass. Give `(i,s)` the physical observation sign `x=(-1)^i s`. The binary observer has kernel

\[
 K(y\mid x)=\tfrac12(1+\rho xy),\qquad y\in\{-1,1\}.
 \tag{R2}
\]

Only the own cap can be below H; the opposite cap equals H. At zero own height the feature vectors are `(1,ell)` and `(ell,1)`. Set

\[
 z=\frac{\rho\eta(1-\ell)}{1+\ell},\qquad
 \vartheta=-\operatorname{arctanh}z.
\]

The old-decision backprojections at the more/less populated own-colour states are

\[
 \phi_+=\cosh\vartheta+\rho\sinh\vartheta,
 \quad \phi_-=\cosh\vartheta-\rho\sinh\vartheta.
\]

Define their zero-height source tests

\[
 C_\pm(\eta)=(1+\ell)\cosh\vartheta
       \mathbin{\pm}\rho(1-\ell)\sinh\vartheta-2\sqrt\ell,
 \quad d_C=C_--C_+>0.
 \tag{R3}
\]

For the original flip rates choose

\[
 k_+=\lambda\frac{1-\eta}{1+\eta},\qquad
 k_-=\lambda\frac{1+\eta}{1-\eta}.
 \tag{R4}
\]

They lie strictly inside `[a,b]` for sufficiently small eta. The complete passive reference current is

\[
 J_0=(\pi_+k_+-\pi_-k_-)d_C
    =-\lambda\eta d_C
    =-\frac{2\lambda\rho^2\eta^2(1-\ell)^2}
            {(1+\ell)\sqrt{1-z^2}}<0.
 \tag{R5}
\]

This is an exact four-state computation; it does not need a spatial truncation limit.

For each large R, solve the self-consistent own-height roots `delta_+,delta_->0` with features `exp(-delta_s)` and ell, using the actual old decision of those features:

\[
 \Psi_s=e^{-\delta_s}(\phi_s+R)+\ell\phi_{-s}
          -2\sqrt\ell e^{-\delta_s/2}-R=0.
 \tag{R6}
\]

The root derivative is negative of size R. The two-dimensional root map has Lipschitz constant `O(1/R)`, exactly as in JZF, and maps a fixed box `[0,C/R]^2` into itself. Hence it has a unique fixed point there. Uniformly on a small contrast neighbourhood,

\[
 R\delta_s=C_s(\eta)+O(R^{-1}).
 \tag{R7}
\]

This expansion holds also for the finite derivatives needed below. There is no vanishing root at eta=0: `C_+(0)=C_-(0)=(1-sqrt(ell))^2>0`.

## 4. A legal material history on the rare block

Fix a small calendar end time `t_e>0` and a birth fraction `theta in (0,1)`, with `t_b=theta t_e`. At `t_e` use the roots R6. Extend their dimensionless own heights backwards by

\[
 \dot\delta_+=-k_+(\delta_--\delta_+),\qquad
 \dot\delta_-= k_-(\delta_--\delta_+).
 \tag{R8}
\]

Thus their difference is its terminal value times `exp((k_++k_-)(t-t_e))`; their `k_-,k_+` weighted mean is constant. Backwards evolution moves both values towards that mean, so they remain strictly positive and below their terminal maximum. Set `f_i=delta_s/beta`, `beta=B/H`, at a rare state of colour i, with the other cap equal to H. The original material/source equation is exactly

\[
 \dot f_i+k_s(f_i^{\rm flip}-f_i)=0.
 \tag{R9}
\]

Take the actual rare-block row `q_+=a,q_-=b`. Fix a reserve

\[
 0<\delta_{\rm src}<\min(k_+-a,b-k_-,a).
\]

Since the height increment is positive at + and negative at -, the actual source plus `delta_src` times the absolute increment is nonpositive. The inactive cap is constant H on this graph block, with zero source and curvature. These are exact inequalities on the entire interval.

The height-design/original-source rates k in R8--9 are **not** the stronger curvature-reserved reference: adding `delta_src J` to their zero source would be positive. For that reference choose separate interior rates

\[
 a<k_{\rm ref,+}<k_+-\delta_{\rm src},\qquad
 k_-+\delta_{\rm src}<k_{\rm ref,-}<b.
 \tag{R9a}
\]

Then the same fixed fields satisfy `partial_t f_i+L_(k_ref)f_i+delta_src J_i<=0` on the rare block. The original k remains in the field evolution and in the complete material subtraction. The actual optimizer remains a/b. These three roles are distinct. At the anchors the allowance in section 5 pays every row, including this interior reference. Thus the reference has bound C, while the actual feasible allowance can be `C+eta_src`, providing literal positive Slater slack without changing the constructed law.

## 5. Rare birth from two own-zero anchors

Add two anchor states `A_i`. Their own cap equals zero and opposite cap equals H. Initially put probability 1/2 on each anchor. There are no colour-changing graph edges.

On `[0,t_b)`, each anchor sends to its two own-colour rare states with **actual** rates

\[
 r_+/L,\quad r_-/L,\qquad r_++r_-=r_0>0.
 \tag{R10}
\]

After `t_b` these edges are absent. The graph remains conservative; no particle is killed. Choose its fixed base rates on those edges as `r_+/(bL),r_-/(aL)`, so the actual row is b on the + birth edge and a on the - birth edge.

Let `k_q=a+b` and `pi_*=b/(a+b)`. Define

\[
 A_L(t)=\frac{\int_0^t e^{-r_0u/L}e^{-k_q(t-u)}du}
                    {\int_0^t e^{-r_0u/L}du},\quad A_L(0)=1.
 \tag{R11}
\]

Choose the injection probability `w_L=r_+/r_0` by

\[
 w_L=\pi_*+
 \frac{\pi_+-\pi_*}{A_L(t_b)e^{-k_q(t_e-t_b)}}.
 \tag{R12}
\]

For sufficiently small fixed `t_e`, this stays strictly between zero and one uniformly for large L. Elementary two-state evolution now gives **exactly** the target rare-block proportions R1 at `t_e`. Its total mass is

\[
 p_L=1-e^{-r_0t_b/L},\qquad Lp_L\longrightarrow r_0t_b.
 \tag{R13}
\]

The anchor source for any row in `[a,b]`, including its curvature reserve, is at most `(b+delta_src)J_anchor`. Since the birth base rates are `O(1/L)` and the receiver heights are `O(L)`, there is a fixed bound `C_bar` independent of R,L. Choose the deterministic source allowance

\[
 C(t)=C_{\rm bar}\,1_{[0,t_b)}(t).
 \tag{R14}
\]

Every birth-edge row is then source feasible. At rare states the source bound is already nonpositive. The original row at the anchors may be any fixed interior row; its source is bounded by the same allowance.

In particular the initial gray height is literally zero, and the finite-jump PGC argument proves, on this actual law,

\[
 \mathbb E D_t+\delta_{\rm src}\mathbb E\int_0^t(J_0+J_1)du
 \le C_{\rm bar}t_b,
\]

with the corresponding uniform material-action and all-exponential-source bounds. This is a dynamic, bounded-budget entrance, rather than an assumed positive initial reservoir. The rare receiver height is `~L`; its mass is `~1/L`.

## 6. The row is the raw optimizer, not only a feasible reference

Give each anchor its own distinct pure output and give the rare block the binary outputs R2. Thus the finite observer is block diagonal. Its prior first variation at each anchor is exactly zero. At positive times the rare output mass is positive and all its decisions are defined; the isolated initial instant is irrelevant to occupation optimization.

For sufficiently small fixed eta and then sufficiently small fixed `t_e`, the actual rare source tests satisfy

\[
 \Psi_+(t)>0,\qquad \Psi_-(t)<0,
       \qquad 0<t<t_e,
 \tag{R15}
\]

for all sufficiently large R,L. Here is the sign proof, including the choice order. Put `v=t/t_e` and

\[
 D_q(\eta)=b-a-(a+b)\eta,
\qquad
 c_\theta(v)=
 \begin{cases}1-\theta/2-v/2,&v\le\theta,\\1-v,&v\ge\theta.\end{cases}
\]

The conditional contrast from R11--12 is

\[
 \eta(t)=\eta-D_q(\eta)t_e c_\theta(v)+O(t_e^2),
\]

and `c_theta(v)/(1-v)>=1-theta/2`. Combining this with R7--8 gives the first-order source tests

\[
 \Psi_+(t)=t_e[-C_+'D_q c_\theta(v)-k_+d_C(1-v)]
                      +O(t_e^2(1-v)),
\]
\[
 \Psi_-(t)=t_e[-C_-'D_q c_\theta(v)+k_-d_C(1-v)]
                      +O(t_e^2(1-v)).
 \tag{R16}
\]

At eta=0, `C_+'=-c`, `C_-'=c`, where `c=rho^2(1-ell)^2/(1+ell)>0`, while `d_C=0` and `D_q=b-a>0`. Thus a sufficiently small **positive** eta makes both strict sign margins in R16 positive, uniformly after dividing by `1-v`. Choose `t_e` small next. The exact roots at `t_e` and piecewise smooth finite formulas make the errors after division by `t_e-t` uniform; the finite R,L corrections then tend to zero in that same sense. This proves R15 without relying on a sampled sign test.

At a rare + source, the raw flip increment is `Psi_- - Psi_+<0`; its largest feasible objective uses the smallest row a. At a rare - source it is positive; its largest feasible objective uses b. At an anchor the + birth objective is positive and the - birth objective negative; all birth rows are feasible, so their optimizing rows are b and a. These are precisely the rows already used to construct the law. A nonnegative positive-part/terminal multiplier does not alter these choices. Thus the history is an actual raw optimizer almost everywhere, including every positive shifted-gauge interval.

## 7. Complete current and the honest future buffer

At `t_e`, all rare source tests are zero, so the raw current is zero on **every** graph edge, for every allowed q. The actual derivative retains the original material terms from R8--9. With

\[
 b_s=-\beta e^{-\delta_s}
       [\phi_s+R-\sqrt\ell e^{\delta_s/2}],
\]

the complete rare-block derivative is `-sum pi_s k_s b_s Delta_s f`. R7 and R5 give

\[
 F_R(t_e)=0,\qquad
 \dot F_R(t_e)=p_L[J_0+O(R^{-1})]<-c/L.
 \tag{R17}
\]

No replacement of the original k by the optimized q has occurred.

For a strict source-free shift, fix `S>t_e` and a small fixed slack `eta_src>0`, and use the literal buffer and original gray baseline

\[
 b(t)=\int_t^S[C(u)+2\eta_{\rm src}]du,
\quad s(t)=e^{-\beta b(t)},
\quad
 \widehat F_R=s(t)[F_R+R(1+\ell)]-R(1+\ell).
 \tag{R18}
\]

The same row has shifted source at most `-2 eta_src`; the feasible set and raw optimization are unchanged. For `t>=t_b`, `b(t)=2 eta_src(S-t)` because the birth source has ended. There is no unaccounted future source cost.

On that post-birth interval the rescaled functions converge in `C^1` as R,L tend to infinity:

\[
 L\widehat F_R(t)\longrightarrow
 r_0t_b\,\mathcal F(t)-2B\eta_{\rm src}(1+\ell)(S-t),
 \tag{R19}
\]

where the limiting rare-block functional obeys `mathcal F(t_e)=0` and `mathcal F'(t_e)=J_0<0`. Choose a fixed `t_a in (t_b,t_e)` sufficiently close to `t_e` so that `mathcal F(t_a)>0` and its derivative stays negative on `[t_a,t_e]`. Choose `eta_src` small enough that the right side of R19 is positive at `t_a` and still has strictly negative derivative throughout. It is strictly negative at `t_e`.

Uniform `C^1` convergence gives a shifted positive-to-negative crossing in this fixed interval, with

\[
 \widehat F_R(t_a)\ge c_1/L,
 \qquad \dot{\widehat F}_R\le-c_2/L
 \quad\hbox{near its first subsequent zero}.
 \tag{R20}
\]

Fix an observer terminal label `T_obs>t_e`, so all ages on this interval stay between two fixed positive numbers. The observer itself remains fixed; no RTO future-removal generator is being claimed.

## 8. Necessary loss for this abstract history class

If a GRC-type positive-region inequality on this family had error `Psi(R)/H`, unit paid-measure mass, and finite clocks `gamma_R,m_R`, its integrating factor between `t_a` and the subsequent zero would imply

\[
 c_1\le \frac{\Psi(R)}{R}\,C_*^{\gamma_R+m_R}
 \tag{R21}
\]

for a fixed `C_*>1`. With fixed clocks this excludes `Psi(R)=o(R)`. More generally it excludes `gamma_R+m_R=o(log(R/Psi(R)))` when `Psi(R)/R` tends to zero. This is a statement about the **finite-state diagnostic class only**.

The previous JZF full-mass obstruction required initial own height `~H/R`. Here the reservoir is born dynamically on only `~R/H` of the law, so its unscaled cost is bounded. The exact original material completion and the actual future buffer do not erase the resulting linear penalty loss in this class.

## 9. What an actual kinetic refinement still has to use

The graph can keep the colours in disjoint invariant components, turn off its birth edges, and use a block-diagonal fixed observation. The actual native RTO law has none of those freedoms. It retains the full stable velocity floor, kinetic transport, native logarithmic height geometry and a prescribed future covariance observer.

In particular adding a fixed direct graph rate from an own-zero anchor to an opposite-colour state would send its own height to H. At a nonnegative zero its material derivative cannot offset a positive interior-time source. Uniform source control would then force that direct rate to be `O(1/H)`. The finite model avoids such edges entirely. In the kinetic problem the issue is whether velocity jumps together with transport enforce the corresponding communication over history; this note does not answer it.

A closing proof therefore needs a new geometric/history restriction on rare high-gray sectors, a source-completed observer cancellation unavailable to this fixed observer, or another mechanism beyond the PGC ledgers and pointwise constrained optimization. The diagnostic alone cannot decide whether the actual native estimate is true.

## 10. Reproducible numerical probe

Exact formulas are implemented in [challenge_rare_birth_probe.py](challenge_rare_birth_probe.py); its saved output is [challenge_rare_birth_probe_output.json](challenge_rare_birth_probe_output.json). The standard-library script evaluates roots, actual population evolution, complete material/current terms, the literal buffer, and sampled raw optimizer signs. It does not discretize a kinetic PDE.

For the displayed instance `a=0.25,b=3,lambda=1,B=1,rho=0.75,eta=0.1,t_b=0.02,t_e=0.03`, with `L=log R`, the sequence `R=10^2,...,10^7` gives:

* `Lp_L` tending to 0.02 and `R delta_+,R delta_-` tending to approximately 0.139199, 0.172082;
* complete root current per rare mass tending to `J_0=-0.00328825532`;
* uniform source budget approximately 0.0217, mean gray height approximately 0.00308, and `H E(1-exp(-B D/H))` approximately 0.00308;
* a shifted crossing at time approximately 0.02999166, with `L` times its derivative approximately `-6.56e-5` and positive rescaled gauge earlier in the post-birth interval;
* no raw-optimizer sign violation on the recorded sampling grid.

These evaluations corroborate the analytic construction and preserve the exact experiment. They are not a proof that this particular decimal parameter set lies inside every asymptotic sign neighbourhood, and no numerical result is used to extend the construction to stable kinetic laws.

Revision provenance: the complete first version, Git blob `f3e8d325ede05e52bc99e203b1721e1e94df36e7`, is preserved verbatim at [the archived first version](../versions/challenge_rare_birth_dynamic_obstruction_f3e8d325.md). During root review, the stronger curvature-reserved reference was requested explicitly. R9a supplies it and distinguishes it from the original height-design row. No field, actual row, raw objective, material current, numerical code or output was changed by this clarification.
