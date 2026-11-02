# Root reconstruction of receiving traces and spatial-information reductions

Date: 2 November 2026. Auditor: `/root`.
Verdict: **NO_GAP_FOUND in the auxiliary statements below at their declared
scopes. The unrestricted Holder problem remains unresolved.**

The root supplied the weak-critical stable-tail sharpening in EBR and the
fixed-cap refinement in PST; those parts are not claimed as independent
root audits. Their independent receipts are
`copy_audit_expanding_receiver_information.md` and
`trace_audit_spatial_flux_and_poisson_trace.md`. This note records the
root's own complete reconstruction and the remaining obligation.

## 1. Exact versions read

| Note | Frozen Git blob |
| --- | --- |
| FWT, physical_full_row_weighted_source_clock.md | 222529982efb7fa8a078b84495e20910e331bf1f |
| CRP, physical_common_receiving_posterior_trace.md | cbd4848fdb39c43531bd92e4050d6742d4954710 |
| OPH, covariance_original_profile_copy_horizon_bridge.md | 2a73152fa7d1b53d4d2d223ab60c6dea054f5cd7 |
| SPI, covariance_source_paid_spatial_information.md | 672669c451e79d66766b349ce2bbd14f119d4da1 |
| EBR, trace_spatial_information_expanding_receiver_ball.md | 58cccc89ca4faf951889cf176e478cef7756d6d1 |
| SFT, copy_spatial_flux_refitting_and_true_faces.md | 7d7a4973148fe61a89157ea6101c4cb293aac211 |
| PST, copy_original_profile_spatial_trace_poisson.md | 3bbea01809952f61915f6758eaa86d7ff5164f93 |
| AFD, entropy_annular_free_source_density.md | 02cca360630b927dc3ed3720af679735c5c81f6c |

The inherited FMC and the latest proposed physical-martingale strategy were
also read completely to check what these results do and do not finish.
EPM, BQC, SHC, MSC, FSC and SCT retain their previously checked versions.

## 2. FWT: a finite weighted full-row source has a legal physical clock

For a predictable postmark weight 0<=omega<=q<=1, the actual source
A=sum omega has finite mass if B=Lambda integral q nu dt is finite.
Its jump exponential bound is

    E exp(theta A_T)<=exp((exp(theta)-1)B), theta>=0,
    E A_T^2<=B+B^2.

The latter follows from the post-jump square formula and the deterministic
integrated intensity envelope; it does not count infinitely many small
jumps as a finite counting process. In the reverse filtration the
predictable compensator D has jumps at most one. At a predictable atom
m=Delta D, convexity on [0,1] gives

    E[exp(-a Delta J)|H_-]<=1-(1-exp(-a))m.

Multiplication by exp((1-exp(-a))m) makes this at most one. The continuous
compensator has the same favorable drift. Taking a=log 2 and applying
Cauchy--Schwarz proves E exp(D_T/4)<=exp(B/2), including all predictable
atoms. Compensation of the predictable postvalue D gives
||D_T||_2<=2||A_T||_2.

The ordinary exponential-age projection is essential for adaptation.
The reverse compensator by itself would not prove that its physical
reflection is forward adapted. FWT identifies it as the weak L2 limit
of adapted age clocks at deterministic times and then uses rational
right approximation. The characteristic is tested with physical future
averages before their width is sent to zero, so the trace is the true
postphase. One mixed inverse-level stopping rule, with its sampling flag
retained in the past, gives the common future kernel for A and C. There
is no unsupported universal family of marked starting kernels.

SCT's optional postvalue identity is valid here. For bounded optional H,
B_t=integral H dA is adapted cadlag finite variation. Integration by
parts gives E[M_T B_T]=E integral M_t dB_t: using M_t rather than M_(t-)
includes the jump cross term. With the initial label subtracted and
H=sign(M-I), this yields the asserted trace estimate. The bounded clipped
terminal error and the unbounded overshoot remain separate.

## 3. CRP: one common ordinary and receiving posterior

The important random-time issue is paid in CRP2, not assumed. Fubini
produces one full-probability set on which b(t,Z_t)=Bbar_t for Lebesgue-
almost every t over the whole interval. Therefore their integrals agree
over every interval on each such path. Right averages converge to the
cadlag Bbar at EVERY time before T. At T the actual terminal posterior is
inserted explicitly. Thus the same bounded strict-future functional is
also a forward-adapted variable at every actual stopping rule.

Use omega0(w)=min(1,|w|^2), positive at every nonzero physical mark. FWT
gives its finite actual source A and adapted canonical C. Mix ordinary
uniform time and the two inverse-level stopping rules BEFORE applying
EPM. The future-germ functional is past measurable at the selected stop,
so conditional future independence makes it a single Borel function
gamma(t,Z). The initial mixture flag and level are retained in the past;
this is why the same function works for all three birth measures.

The positive omega0 removes the annular restrictions without a simultaneous
marked-family perfection. Reverse prevalue projection gives
b_C(t,z_post,w)=gamma(t,z_post). Forward compensation, whose clock is dt,
gives b_N(t,z_post,w)=gamma(t,z_post-(0,w)). The predictable prephase
identity uses gamma(t,Z_(t-))=Bbar_(t-) for dt dP, then compensation;
it is not a trace assigned from a null ordinary support.

Consequently the conditional Jensen inequalities in MSC become exact on
physical jumps:

    integral mu_t(dz) k(t,z,w) |gamma(z+w)-gamma(z)|^2 nu(dw)dt
       =E sum_physical |Delta Bbar|^2 <= L,

and the analogous jump KL is KL(gamma_pre||gamma_post), with this
orientation. The residual continuous, nonphysical and terminal information
sources remain nonnegative. No equality with the TOTAL loss is inferred.

The weighted receiving measure is equivalent to dt mu_t^X(dx)dv: its
velocity density is positive almost everywhere and has finite integral
bounded above and below by the stable row bounds. This supplies legitimate
receiving velocity averages. It does not make the ordinary phase law
absolutely continuous.

## 4. OPH: terminal pairing and integrable copy-horizon error

The reverse score starts at zero and the actual terminal profile M_T is
measurable in its initial reverse field. L2 orthogonality gives
E[M_T S]=0; hence the marked error is exactly 2E[(I-M_T)S]. The original
profile is not clipped before this identity. The rare bounded terminal
error and its overshoot give separate, justified bounds.

A nonnegative even testing row j bounded by Lambda_test is handled by
the same actual marks with weight j/k_phys<=Lambda_test/lambda. This is
a weighted event functional, not a new evolution or a thinning probability
when the weight exceeds one. Its marked source colors are unchanged and
the reverse score is normalized by that fixed bound. In particular the
FMC finite-bin testing means are covered on the original law.

The primary additive-copy source was opened directly by root:
Hou--Zhang, *Heat kernel estimates for nonlocal kinetic operators*,
https://arxiv.org/html/2410.18614v2, Theorem 1.1 (1.13)--(1.14), assumption
(1.4), and Remark 1.3. Their lower density and derivative bounds use the
same positive phase profile. For the fixed additive isotropic multiplier,
their ratio gives the required relative vertical derivatives after kinetic
scaling. This does not apply their theorem to the arbitrary original row.
ISS's exact interval/shear construction was read completely as well.

The full score norm is B_h<=C T/h. Therefore its L2 error is O(sqrt(eta/h))
and its rare-error version has the same h^(-1/2) term. These errors are
integrable down to h=0. This conclusion concerns the error only; it does
not separately integrate MSC's remaining difference of source squares.

## 5. SPI/EBR: actual spatial information and the sharper tail

For a receiving ball B_R, the lower row on incoming |v|<=R and receiver
u in B_R is lambda(2R)^(-d-sigma). Averaging contributes |B_R|, so the
coefficient is c lambda R^(-sigma), not R^(-d-sigma). Conditional variance
decomposition with the actual truncated spatial mean then gives

    r_X(t)<=r_Z(t)+C R^sigma D2(t)+P(|V_t|>R).

For a global beta moment this yields exponent beta/(sigma+beta). The KL
decomposition gives the stated entropy comparison, with truncation cost
h2(Ptail)+Ptail log 2. No receiving average is substituted for the true
conditional spatial posterior.

For the unchanged predictable even row, splitting at R/2 gives a small-
jump martingale with quadratic rate C R^(2-sigma), and the probability of
any larger jump is C T R^(-sigma). Vector Doob proves the weak critical
maximal tail C T R^(-sigma). No critical moment or first moment is used.
Bounded initial velocities hold for the specific raw sharp anchors and
the saved fixed-annulus initialization; MRP's more general beta-moment
statement alone would not imply this stronger premise.

The resulting integrated spatial risk is C sqrt(L) for pure initial
labels. The static rare-spatial-sector calibration correctly proves this
exponent sharp from only the declared tail and receiver-energy premises.
It is not an actual dynamic counterexample. EBR7 uses the original F
readout, actual residual row and original NBM microscopic bound in their
declared order, and does not apply that bound to a substituted process.

## 6. SFT: paid original flux, actual exit faces, unpaid coarse covariance

On the actual first velocity-exit surviving population, conditional-mean
optimality gives r_R(t)<=r_X(t), and binary linearity gives

    |Cov(I,V|X,alive)|<=2R m_R(1-m_R).

Thus its integrated vector-flux norm is at most C R sqrt(L). The spatial
death trace uses continuous X at the actual velocity exit; the overshoot
is not erased. All sigma are covered without an untruncated first moment.

After convolution, the exact flux decomposition is

    J1-bJ = g*(rho_R Cov(I,V|X,alive))
            +p Cov(m_R,u_R|X+noise,alive).

Only the first term is paid above. The second is a different conditional
covariance. The perspective information identity has the correct sign
2 integral grad b dot(J1-bJ). At a death-time atom, integrating its
derivative along the genuine population-removal segment is necessary;
one pre- or postdeath derivative alone would omit a Bregman term. Its
absolute contribution is at most the removed mass. Spatial cutoffs are
legitimate because the killed physical fluxes have finite total variation.

The compatible spatial copy has derivative
partial_h E_X=-A h^sigma D_X. With J=E_Z-E_X>=0, the full rectangle has
all FOUR J edges, with signs

    integral [J(T,h)-J(0,h)]dh
       +integral [J(t,h0)-J(t,H)]dt.

The radius R_alpha(h)=h^(1/sigma) alpha^(-1/(2(sigma+1))) balances the
actual killed-covariance and exit errors. For
p<sigma/(2(sigma+1)), h0=alpha^p, their integrated error is
O(alpha^(sigma/(2(sigma+1))) log(1/alpha)). The killing rules test the
same law; no truncated dynamics is run.

## 7. PST: the original profile pays the microscopic spatial face

For the actual full jump density K, use the source weight

    omega_R=c_R 1_(|V_-|<=R,|V_-+w|<=R)/K(w),
    c_R=lambda(2R)^(-d-sigma).

It lies in [0,1] and cancels K in the forward compensator. Its intensity
is exactly a_R 1_(|V_-|<=R), where a_R=c_R|B_R| is of order R^(-sigma).
This weight need not be even because it samples actual events and is not
a replacement generator. At a physical jump, binary linearity permits
averaging the original clipped profile over the receiving ball.

Cap the accumulated weighted source at the first threshold one. The
included final jump has weight at most one, so the total capped clock is
at most two pathwise. SCT then gives an O(alpha) original-profile trace,
including the overshoot. The past cap flag is independent of the current
mark after conditioning on the predictable past, so the exact receiving-
ball factorization survives. Its discarded probability is at most
E A_T^R<=C R^(-sigma).

The deterministic receiving average q_R inherits the original sharp
spatial modulus uniformly in R. At S=log(1/h), use threshold
epsilon=alpha S/(16sigma). Both the velocity-tail and saturated-cap
flags are discarded BEFORE dividing the good-source error by epsilon.
The resulting classifier has integrated risk

    C[R^sigma/S+R^(-sigma)+exp(-cS)].

Choosing R^sigma=sqrt(S) gives C S^(-1/2) for the sharp range
S_0<=S<=sigma/alpha, and observation monotonicity gives the stated
C sqrt(alpha) continuation. Thus J(t,alpha^p)<=R_X(t,alpha^p) pays the
lower copied-horizon face uniformly. It does not pay the other three.

The earlier OLU/LSP capped finite-channel construction already established
a weaker original-law spatial tag limit. PST's rate, its row-canceling
weighted source and its explicit SFT interface are the improvements.
Neither the qualitative graph conclusion nor capping in general is being
claimed as a new discovery. The exponent one half also does not by itself
cross the older OVP summability threshold.

## 8. AFD: useful free-source density, with its exact limitation

For scalar X'=V and fixed receiving velocity v, set
F_s=X_s-v(s-t)-x and R_s=V_s-v. The smoothed-sign product with bounded odd
psi_b(R), equal to R on |R|<=b, has transport term
2 rho_e(F) R psi_b(R)>=0. On the source annulus a<=|R|<=b this is at
least 2a^2 rho_e(F). The endpoint is bounded by Cb and the original even
row gives |L psi_b|<=C Lambda b^(1-sigma). This proves the uniform
crossing-density bound with every original small jump retained.

Changing w to the genuine receiving velocity gives a bounded density for
the COMPLETE free extrapolation of annular births. Weighted Lp bounds
follow by conditional Jensen over that output map. The normalized hinge
potential needs no spatial first moment, because subtracting its value at
(0,0) leaves a difference bounded by |x|+R|t|. Its capped Hessian is bounded.

These are free comparison laws. A bounded-Hessian correction changes a
convex Minty chart by a bi-Lipschitz transition and does not pay the old
tag-asymmetry mass. An uncapped Lp Hessian cannot automatically be tested
on singular ordinary phase occupation. Neither actual future density nor
actual overlap has been proved.

## 9. Remaining closing estimate

The authoritative target is unchanged. The exact remaining physical
combination is SFT's coarse spatial covariance, the positive spatial-copy
debit, and its three still unpaid J faces, together with the declared true
time/exit terms. The lower h face and the original conditional velocity
covariance are now paid. A favorable net bound or a structural actual
communication estimate is still needed. The alternative entropy route
retains its additive-constant source-entropy and Minty tag-asymmetry gates.

No phase-density theorem, regularity of the ordinary spatial posterior,
favorable sign of the coarse covariance, admissible classical
counterexample, or unrestricted Holder estimate is asserted.
