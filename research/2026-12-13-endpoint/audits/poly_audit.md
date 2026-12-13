# Independent review of the all-finite-ratios endpoint theorem

**VERDICT NO_GAP_FOUND**

## Provenance and scope

I performed this review on 13 December 2026 as the delegated AI reviewer `poly_audit`. I read the target as transcribed in `research/2026-12-13-endpoint/audit_packet.md`, checked the following workspace files with `git hash-object`, and also checked the endpoint SHA-256, `d84338348f51b3b50508e6f995c76b42075b616a5df5261438c65641af5efdb5`. Paths in the table start at `research/`.

| File | Git blob | Scope checked |
|---|---|---|
| `2026-12-13-endpoint/proof/endpoint.tex` | `7653f4d78b71301fa61f129ef9e7995975aae11b` | Entire argument and quantitative window |
| [O] `2026-12-13-characterization/proof/overlap.tex` | `bff14ffdcaf62b8cfa62d87f78c7cace50dd566c` | Theorem 1, especially the proof from observation overlap to the PDE estimate |
| [E] `2026-12-13-explicit/proof/directional.tex` | `7cd2df06801c74e9c5bf5323f1379fde931e310d` | Process convention, definition of $\beta$, §§6–7 from (10), with (10) rederived from the endpoint estimate |
| [T] `2026-12-13-thresholds/proof/thresholds.tex` | `50b7746bb5cd83f07008a261c2822928fb35a93c` | Target, witness formula and critical-ratio convention in §§1–2, 6 |

This was a direct mathematical review of the indicated texts. I did not consult other reviews, older drafts or the separate Gramian result. I used the packet's transcription without independently comparing the original launch file. I checked the dependencies needed for the endpoint implication, without auditing the earlier entropy criterion of [E], the general openness proof of [T] or unrelated parts of the sharp modulus characterization. This is an AI review, without formal proof verification.

## Claim checked

With $D=2d+1$, $\sigma=2s$ and $\Delta=2-\sigma$, the argument gives the stated Euclidean interior Hölder estimate for every fixed $0<\lambda\le\Lambda<\infty$ when
$$
0<\Delta\le 10^{-22}D^{-2}(\log D)^{-3}.
$$
The dimension alone determines this sufficient interval. The constants, exponent, required starting scale and decay rate of exceptional probabilities may depend on the whole tuple. This proves $R_c(d,s)=\infty$ there. It leaves other orders open to separate arguments.

## Occupation, prediction and geometry

The Taylor segment has weight $1-a$ after subtraction of the linear part. Evenness removes the compensator on symmetric annuli. Integration gives $|\mathbb S^{d-1}|/(2\Delta)$ for the unit-ball trace integral and an additional $1/d$ in the directional lower bound. The two endpoint laws and both large-jump terms account for the full residual measure $B$. Compact test support controls transport even for starting laws without moments.

For each frozen collection of shifts, $A_j$ is a matrix supermartingale in the positive semidefinite order. Omitting descendants of zero occupation mass can only decrease the conditional average. The initial $KI$ dominates the total augmented flux. Congruence reduces the update to scalar powers, so the step length is capped at one, and the harmonic and arithmetic bounds respectively preserve the lower floor and control the upper trace. Summation of
$$
Y_{j+1}+\tfrac12\mathbf 1_{D_j>1}\le Y_j+W_j
$$
gives the tracking count. The two-weight perturbation costs at most $(2d+2)t^2=t/2$ for $t=1/(4d+4)$. The unperturbed inequality handles distances below $1/2$. Determinant telescoping costs $\sqrt{K/\delta}$, absorbed since $2\Delta L<t\epsilon/4$.

For the longer step, the weighted variance of the square roots, retaining the pairs with the extra eigenvalue one, gives the coefficient $1/(4d)$. The missing trace contributes exactly $2\operatorname{tr}(I-\mathbb E_j M)/(4d)$ to the conditional determinant loss. Iterating separately modulo $m$ gives a failure bound $m\sqrt K\exp(-\Delta LN)$ at total budget $12md\Delta LN$. No independence between these classes is needed.

The time-to-position shear in ancestor coordinates is $(h_j/h_i)L_i^{-1}(v_j-v_i)$, bounded using a common point, even if the physical velocities are unbounded. The adjacent inverse change costs at most $4Db^{3/2}$ in sup norm by the two-sided step bound. Conditional on previous shifts and a fixed sampled point, the new time and velocity offsets are uniform, and the fresh spatial shift gives the remaining independent offsets. Thus the face counts have the stated exponential moment. In particular $40D^2\kappa<\epsilon/2$ already at $D=3$.

The small-margin estimate is used twice. For removing the floor, the expected mass of paths in cells with fewer than half well-separated points is bounded by twice the expected exceptional mass at each level. For those well-separated points a velocity displacement $a_N$ changes every ancestral velocity chart by at most $b^{-N}$ and leaves all its position coordinates unchanged. The resulting lower bound for $A_j$ dominates the artificial floor by a factor growing like $b^{(5/2-2\Delta)\Delta N}$ up to tuple constants. This step uses $\lambda>0$ and fixed $\Delta>0$. Summation of $h_j B(\mathbb R^D)/\eta$ beyond $\epsilon N$ removes the residual exceptions uniformly.

## Most fragile step reconstructed

The delicate point is obtaining a bound **linear in $G_j$** for the conditional probability of excessive mass, including possible singular flux. A bound of order $\sqrt{G_j}$ here would change the dimension dependence.

In the parent chart the total augmented matrix in units of $U_j$ is $H$. Normalize first by $A_j$ and write $Q=U_j^{-1/2}A_j^{1/2}$, so $QQ^\top=H$ and $\|Q\|_{\rm op}^2\le e$. Freeze the Hessian at each positive descendant's conditional mean. The normalized matrix discrepancy there is $M-I=2R+R^2$, $R=M^{1/2}-I$. Cauchy–Schwarz and conditional Jensen bound the linear pairing by $2\sqrt{G_j}\|D_v^2\phi\|_{L^2(\pi;F)}$ before congruence. The sum of the positive matrices on null descendants equals $I-\mathbb E_j M$. Its trace together with $\mathbb E_j\operatorname{tr}R^2$ costs at most $G_j$. The chart transport is exact, and the freezing, floor and residual errors total at most
$$
\eta+d^2\eta+8ed^2D^2 e^{24}b^{-24}<b^{-22}
$$
in units of $\|\phi\|_{C^3}$. Thus the local test inequality accounts for flux on sets invisible to $\pi$.

A child meeting the designated interior is full by shrinkage, and the same holds for the grandchildren. In a selected grandchild chart the smoothing enlargement costs at most $32D^2/b$ per side by two inverse changes. The support stays within the child and away from the parent boundary. The combined volume fraction is at most $(1+64D^2/b)^D b^{-1/8}\le 2b^{-1/8}$ per child, independently of the number selected.

For the free Gaussian transition the inverse covariance has scalar blocks $6/l^3,-3/l^2,2/l$ multiplying $H^{-1}$. The covariance derivative is positive semidefinite with logarithmic determinant derivative $4d/l$. Including both time faces, the summed variation is at most $100D^2\tau^{-3/2}$. The cube mean inequality after affine pullback and global convolution approximation costs $4D^2\alpha$ times this variation in total over the disjoint full children. Hence the averaged test is bounded by $2D^{-128}+400\sqrt e D^{-268}<D^{-30}$.

The derivative with respect to starting velocity has Gaussian score covariance $2H^{-1}/l$. Pairing the Hessian with an arbitrary unit Frobenius matrix gives variance at most $8e^2/l^2$ for the centered quadratic score. Consequently the pointwise Hessian norm is at most $8\sqrt{P_l^H F}/l$ with no extra dimension factor. Since $\chi^2\le\chi$, time integration from $b^{-10}$ costs at most $80L\sqrt{M_*}$ in $L^2(\pi)$. The remaining Hessian terms cost at most
$$
100db^{-2}+2\tau dD^{32}+20\sqrt d D^{16}\sqrt\tau<D^{-40}.
$$
Direct differentiation bounds the entire cut-off test by $b^{13}$ through order three. The product-rule errors involving the generator on $\chi$ and the cross gradient fit within $D^{-30}$ along with $b^{-9}$ and the small Hessian errors, using $G_j\le4d$. Averaging and then taking the supremum therefore gives
$$
M_*\le1200L\sqrt{G_jM_*}+600LG_j+3D^{-30}.
$$
Young's inequality costs $720000L^2G_j$ after allocating $M_*/2$. This verifies $p_j\le D^{-12}+10^7L^2G_j$. Testing the whole union at once and keeping $M_*$ inside the square root are both essential.

## Probability budget and phase control

At the claimed endpoint $d\Delta L^3\le 5.4\cdot10^{-14}/D$. Multiplying the per-level probability budget by $D$ gives at most
$$
3^{-11}+10^7\cdot12\cdot48\cdot5.4\cdot10^{-14}<1/256.
$$
For frozen shifts the selected event is known at level $j+2$. Iteration by parity bounds the total count by $(1/2+(e-1)/4)\epsilon N<\epsilon N$ outside the exceptions. For transition $k\to k+1$ the parent test is at $j=k-1$, requiring interiority at $k-1,k$. The total discarded count is at most $5\epsilon N+O(m+1)$. A full volume is $h_k^D\det U_k$. Restoring discarded determinant factors costs at most $e^{6d\epsilon N}$. The trace maximal inequality and arithmetic mean bound on the updates give the additional factor $b^{N/1000}$. The exponent loss
$$
1/8+6\epsilon(D-1/8)+6d\epsilon/L+1/1000<1/4
$$
has slack for every $D\ge3$.

The intrinsic ball fits every ancestral tile using $2\epsilon-2\Delta>\epsilon$ and the common-point bound on the shear. Its mass assertion is independent of the shifts, so the joint exceptional estimate passes to the occupation measure. The exponent conversion follows from $4\epsilon D=1/16$ and $3/(4\sigma)\ge3/8$ with negligible $d\Delta/\sigma$. Monotonicity between successive geometric radii gives a power-law exceptional probability. The forward persistence window $c_1r^\sigma$ fits within time three for all slices through time two, and the maximal jump bound gives conditional probability at least half. Integrating the slice estimate against the original law is legitimate since its time integral is three times the restricted occupation. Choosing $q-1<\min(1/3,c/Q_0,2/(pd))$ suffices. Expanding one indicator convolution factor and then summing Gaussian shells gives the claimed $q$-power loss $3(q-1)/4$.

## Projection, positivity and return to the PDE

In [E], $\sigma\beta=(q-1)/q>3(q-1)/4$. The transport commutator and paired small jumps are bounded by $Cr^{-\sigma}m_{2r}$, and the large jumps cost $Cr^{-\sigma}\|m_r\|_q$ by taking norms first. These estimates use only the fixed multiplier bounds. Slicing the Fourier integral gives squared $L^2$ gain $r$ and interpolation gives $r^{1-1/q}$. With the endpoint input the net shell gain is $r^{(q-1)/(4q)}$. The velocity deconvolution error has positive power $2-pd(1-1/q)$. Summable spatial tails plus equicontinuity of fixed smooth cutoffs by the jump formula and tightness of both coordinates give strong $L^1$ precompactness. The cutoff $L^q$ bound itself needs no tightness.

I checked the short-flight positivity argument in [E] separately. Predictable marking gives bounded-state launch density between $ch^\sigma/4$ and $ch^\sigma$ and uniform absolute post-velocity. Conditioning on the launch history leaves independent future drivers. On one velocity cube of side $r=h^{1/\sigma}$, the boosted and rescaled unrestricted rule still belongs to the same annular class. Restriction to bounded velocity deviation is handled by domination by a smooth cutoff observation. Each cube weighs at most $C(hr)^d$. The mixed $q$-power is bounded because $\sum p_j^q\le(\max p_j)^{q-1}$ cancels $(hr)^{-d(q-1)}$ and the spatial flight supports have bounded overlap. Translation from launch time to observation time preserves the uniform bound after averaging. The ideal flights give a uniform lower bound on each fixed compact target for continuous nonnegative tests. Approximation in $L^1$ and $L^{q/(q-1)}$ precedes the choice of small $h$. The factor $ch^{1+\sigma}$ returning to the original occupation then remains positive uniformly in the sequence. Strong convergence makes the integrated minimum continuous, ruling out vanishing common mass.

The annular rules include the entire binary test class of [O]. For its needed implication, smooth annular approximation follows by counting the first differing proposal under common drivers. The backward smooth terminal problem and square identity control time-position overlap by $C\sqrt{b_0}$ from terminal phase overlap $b_0$, hence give positive uniform terminal overlap. In the blow-up argument the receiver and exit costs $L_j^{-\sigma}/D_j$ vanish since $\gamma<\sigma$. Clipping to essential bounds, pairing increments and projecting onto the continuous extremal interval give a single Borel annular rule on the rescaled region. Flagging yields a fixed matched time and velocity mass, and the marginal moment bound limits excess by $C\gamma+o(1)$. Scaling the resulting spatial pair back preserves the common rule and gives terminal overlap at most $C'\gamma$ under failure at exponent $\gamma/p$. This contradicts positive terminal overlap for sufficiently small $\gamma$. No stochastic process for the original measurable PDE coefficient is required.

For [T], at any finite $R$ choose $m$ larger than the Hölder constant at bounds $1,R$ with $1/m$ no larger than the exponent. No strict witness can occur there or at any smaller ratio. Thus the supremum of the witness thresholds is infinite without an openness input.

## Issues and qualifications

I found no mathematical defect requiring a change to this version. The interpretation of “classical” is the interior convention of [O] §1, including locally uniform paired absolute small-increment control and local first derivative bounds. The review makes no extension to a weaker pointwise principal-value convention. The argument also makes no claim of a common exponent or constant as the ratio tends to infinity or as $\Delta$ tends to zero.
