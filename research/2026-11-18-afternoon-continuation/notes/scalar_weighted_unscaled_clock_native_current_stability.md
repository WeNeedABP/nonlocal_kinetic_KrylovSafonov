# Weighted raw-power current stability for an unscaled native clock

**WUC30 v1, 18 November 2026. Author: /root/repository_identity.**

**Status: proved auxiliary weighted-current corollary.** The six positive currents of the exact power source chain can be paid at the SAME fixed-small-Gaussian/rare-Poisson observation used by SGP, with a singular age weight, when the added history weight is alpha+C rather than C/kappa.

The added population then has an alpha-power small mass. That pays the otherwise large inverse-kernel coefficient and the fine-age weight. The result does not provide a height-scale clock amplification, and it does not assign lower ellipticity to frozen receivers.

Sources:
FRP30 v2, `90858e05e71aabf11913b07883b1a628c2ec0b0d`;
PSC30, `c700e70f2b6c7163011755ad58ea450544963f86`;
PST30, `2e80b5334d8780fb3fd05042907d149b09a04bea`;
SGP30 v2, `9a4ebf914dde813cbbfc32046de616b6d4f5d980`;
RPG30 v2, `7930c902a718342621f1e93d6f68b8336f39acd0`.

## 1. Keep the actual law, gate, and frozen true receivers

Use the original folded law, full work clock C, and independent gate of FRP. In particular,

\[
 g=\alpha A,\qquad A\to\infty,\qquad
 A=o(\log(1/\alpha)),\qquad
 \alpha\ll\kappa\le g/10.
\]

The actual stop is S, with gate U uniform on [kappa,2kappa]. Every stopping receiver is continued only for AUXILIARY bookkeeping by free flight, with its true H_S,C_S and immutable original bit retained. Write tilde-H, tilde-C for the frozen histories.

At actual original marks, the predictable sending indicator is 1_{t<=S}, so the terminal jump is included. Its ordinary-time compensator may be written with 1_{t<S}. After freezing, the physical row is zero. The enlarged row is in [0,Lambda], and no lower bound is asserted.

Choose a fixed taper power m and

\[
 \tau(H)=((g-H)_+/g)^m.
\]

Define the SAME two source components for each original color i:

\[
 dA_i(t)=\tau(\widetilde H_t)1_{\{I=i\}}dP,
 \qquad
 dN_i(t)=(\alpha+\widetilde C_t)
                   \tau(\widetilde H_t)1_{\{I=i\}}dP.
 \tag{1}
\]

The difference from FRP is only the unscaled weight alpha+C. Death does not switch a component or bit. The true C immigration is the change of the existing N weight.

## 2. The complete added mass is O(alpha A)

The base mass is uniformly bounded by the raw taper moments.

On live records, tau is bounded by a structural constant because |H|<=2kappa<<g. FRP's truncated clock bound gives

\[
 E[C_t\tau(H_t)1_{\{t<S\}}]
 \le C\alpha[1+\log(\kappa/\alpha)].
 \tag{2}
\]

For the collected frozen records, FRP's TRUE receiving estimate before division by kappa is

\[
 E[C_S\tau(H_S)1_{\{\text{nonzero death}\}}]
 \le2\kappa[P(\text{nonzero death})+C\alpha/g]+C\alpha.
\]

The gate probability is O(alpha/kappa). If p_bad denotes the remaining original nonzero death probability, this is at most

\[
 C\alpha+C\kappa p_{\rm bad}.
 \tag{3}
\]

Every path contributes at most one such receiving record. Initial gate records satisfy the same bound using their actual initial values.

Since kappa<=alpha A/10 and p_bad<=1, (2)--(3) imply

\[
 \boxed{\quad
 \sup_t\operatorname{mass}(N_0+N_1)
 \le e_\alpha
 :=C[\alpha(1+\log A)+\kappa p_{\rm bad}]
 \le C\alpha A.
 \quad}
 \tag{4}
\]

The alpha padding in (1) is included in this bound. A quantitative decay rate for p_bad is not needed for (4).

For fixed 0<p<=1/3, PSC's six unsigned risks therefore satisfy

\[
 \sum_{j=1}^6 E_j(t,T)
       \le C_p e_\alpha^p
       \le C_p\alpha^p A^p
 \tag{5}
\]

at EVERY observation age, including the fine and coarse endpoints. No pure-color fine assertion is required for these auxiliary risks.

## 3. Use exactly the main fixed-small SGP observation

Keep the fixed small structural Gaussian amplitude theta from SGP. Do NOT introduce the growing common amplitude L=zeta^{-c_*} used in FRP's earlier unweighted corollary.

Choose the auxiliary Student exponent M large enough for the moments in PST/FRP and the SGP conditions. Choose the fixed height power m sufficiently large that

\[
 M/(m-1)<\sigma.
\]

Let

\[
 r_f=e^{-\sigma K A},\qquad
 \zeta=e^{-BA},
 \tag{6}
\]

where K,B are fixed positive constants. The parameter zeta is fixed during every horizon/age calculation.

At this fixed small observation, the complete FNH inverse-kernel estimate of RPG still applies, but WITHOUT canceling its zeta power by a large amplitude. Write

\[
 b_{\rm inv}=\sigma/2+1/(m-1)>0.
\]

Its bound is

\[
 |{\cal M}_j|
 \le {C_{p,m,\theta}\zeta^{-b_{\rm inv}}\over r}\,E_j.
 \tag{7}
\]

Constants retain the fixed Gaussian amplitude. Every original physical mark is included. Only evenness and the upper row bound are needed for this upper-current estimate.

The apparent exponential loss in (7) is harmless here because the entropy mass in (5) is an alpha power and A=o(log(1/alpha)).

## 4. Positive actual currents with the unscaled history weight

At a current output, one original live record of bit i has held loss

\[
 \tau(H)\,[f_{j,A_i}+(\alpha+C)f_{j,N_i}].
 \tag{8}
\]

The coefficient is nonnegative. Its full fixed-C FNH reserve is nonnegative.

The continuous clock immigration and true receiving birth are now

\[
 G\tau(H)f_{j,N_i}\,dC^c,
 \qquad
 G'\tau(H')f_{j,N_i}\,\Delta C.
 \tag{9}
\]

They retain the actual values and are nonnegative. Frozen records have no native height/clock drift and no physical jumps. Their real observation derivative is retained.

The exact auxiliary identity is therefore

\[
 dE_j=d{\cal N}_j-
       ({\cal M}_j+\operatorname{Dil}_j+{\cal S}_j)\,dt,
 \qquad d{\cal N}_j\ge0,
 \tag{10}
\]

with no true-removal term. The clock, complete receiving reserve and (9) are all part of N_j.

Euler homogeneity gives the source estimate

\[
 |{\cal S}_j|\le C_m e_j E_j/g.
 \tag{11}
\]

It also gives (7), because the live held-loss mass is at most the complete Euler mass F_j. No bound on the individual unregularized first variations is used.

## 5. Weighted estimates at the same kernel

Fix ANY structural gamma>=0. Choose B so that

\[
 Bp>\sigma K\gamma.
 \tag{12}
\]

Let w(r)=r^{-gamma}, r=T-t, and restrict r>=r_f. Multiplying (10) by w gives

\[
 w\,d{\cal N}_j
 =d(wE_j)-w'E_j\,dt
      +w({\cal M}_j+\operatorname{Dil}_j+{\cal S}_j)\,dt,
 \qquad w'=\gamma r^{-\gamma-1}\ge0.
\]

The -w'E_j term and the negative initial endpoint are favorable for an upper bound. Average the terminal horizon over a fixed bounded interval, as in FRP.

### Endpoints and good dilation

The fine endpoint is bounded by

\[
 C r_f^{-\gamma}\alpha^p A^p=o(1).
 \tag{13}
\]

At each fixed physical time, the complete prior is independent of the horizon. PSC/GMA/RPG bound the UNWEIGHTED good dilation of each F_j by C_p alpha^p A^p. For the present auxiliary bound it is legitimate to use the crude maximal weight:

\[
 \int r^{-\gamma}{\cal D}^{\rm good}_{F_j}\,dr
 \le C r_f^{-\gamma}\alpha^p A^p=o(1).
 \tag{14}
\]

This step would fail for an added mass only of order a negative power of A; (4) is essential.

### Full inverse term

By (5)--(7), for gamma>0 its full weighted integral is bounded by

\[
 C\alpha^p A^p
       e^{(b_{\rm inv}B+\sigma K\gamma)A}=o(1).
 \tag{15}
\]

For gamma=0 there is an extra harmless factor O(A). There is no constraint comparing B with K from (15): every displayed exponential is e^{C A}, while alpha^p wins because A=o(log(1/alpha)).

### Exact accumulated-seed transport

FRP's extension of the PST noise-weight estimate to every F_j gives

\[
 |{\cal T}_{F_j}(r)|\le C_p M_{\rm tot}\zeta^p/r,
 \qquad M_{\rm tot}\le C.
\]

Hence, for gamma>0,

\[
 \int_{r_f}^{r_0}r^{-\gamma}|{\cal T}_{F_j}|\,dr
 \le C_{p,\gamma}
       e^{-(Bp-\sigma K\gamma)A}=o(1).
 \tag{16}
\]

For gamma=0 the bound is C_p A e^{-BpA}=o(1). The NEW Poisson term is already part of the nonnegative good dilation in (14), not a dropped kernel source.

### Classical height source

At fixed alpha first pass the classical/true-box approximation to its declared limit, so e_j<=C alpha^2. Equations (5) and (11), with the same maximal weight, give at most

\[
 C r_f^{-\gamma}{\alpha^2\over g}\alpha^p A^p
 =C\alpha^{p+1}A^{p-1}e^{\sigma K\gamma A}=o(1).
 \tag{17}
\]

All these constants are fixed before alpha tends to zero.

Combining (13)--(17) proves

\[
 \boxed{\qquad
 \sum_{j=1}^6
       \int_T\int r^{-\gamma}\,d{\cal N}_j=o(1).
 \qquad}
 \tag{18}
\]

This is a weighted upper budget at the SAME fixed-small SGP kernel. It is not a transfer from another observation amplitude.

## 6. Legal unbounded-first-variation limit

Use PSC's single common positive linear mixing of the four coordinates. At fixed mixing, every first variation is bounded and the full true-current identity is ordinary after the inherited localization.

The six-term identity, nonnegative coefficients in (8)--(9), Euler bounds, and all endpoint mass estimates are preserved. At fixed alpha, first send the common mixing parameter to zero. The added mass bound is e_alpha+O(mixing), and Fatou pays each nonnegative native current. Only afterward let alpha tend to zero with (6).

Initial gate records were already frozen at their true initial values. The terminal marked trace includes the actual stopping jump. No unpriced removal atom or clipped receiving value appears in this passage.

## 7. Exact weighted perturbation comparison

Let R_base be the raw binary power risk of A_0,A_1, and R_aug the same risk of A_0+N_0,A_1+N_1.

The exact PSC scalar identity and its first derivative apply at the same four observed densities. Every native clock, fixed-C FNH receiving reserve, and true clock immigration coefficient is linear in the held first variations. Therefore the complete native signed identity is

\[
 d{\cal N}_{\rm aug}-d{\cal N}_{\rm base}
 =d{\cal N}_1-d{\cal N}_2+d{\cal N}_3+d{\cal N}_4
                         -d{\cal N}_5-d{\cal N}_6.
 \tag{19}
\]

At positive regularization this is literal at every full original mark and every continuous clock event. For each fixed alpha and positive fine age, the same Euler, inverse-kernel, good-dilation and transport estimates, without invoking small added mass, give finite upper budgets for the base and augmented native currents separately. Thus their difference is not a subtraction of unrelated infinite currents. The nonnegative integrated bounds justify the unregularized identity. Equation (18) consequently gives

\[
 \boxed{\qquad
 \int_T\int r^{-\gamma}
       |d{\cal N}_{\rm aug}-d{\cal N}_{\rm base}|=o(1).
 \qquad}
 \tag{20}
\]

Here total variation refers to the common native event/output/horizon measure, or to its pushforward after integration; the latter is no larger. The comparison includes true terminal receiving values in the frozen bookkeeping population.

## 8. What this pays and what it cannot pay

WUC closes BOTH the observation and the age-weight transfer for an UNSCALED history augmentation: the same small-Gaussian SGP kernel is used throughout, and the singular weight is paid explicitly.

This does not yield the earlier desired height-scale gain. The added clock derivative in (9) has order one, while a base taper derivative has scale 1/g. Multiplying the augmentation by 1/g would raise its small mass from O(alpha A) to order one (or only a negative power of A under sharper estimates), destroying the alpha-power mechanism in (13)--(15).

The result may be useful for a live-label perturbation whose true work and required coefficients are themselves of unscaled order. Such a connection still has to be proved. It is not established by (20).

Finally, the frozen-record population has q=0 after its stops. WUC gives an upper-current comparison only. It does not apply DFG lower coercivity to those records, remove a main original-law death term, or resolve the Hölder target.
