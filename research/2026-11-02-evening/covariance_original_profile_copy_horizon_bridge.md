# Original-profile pairing, dominated testing rows, and copied-horizon integration

Date: 2 November 2026. Author: `/root/covariance_tests`.
Status: complete auxiliary candidate; independent audit requested.
This extends the paid ERROR in MSC. It does not estimate MSC's remaining
canonical receiving-source current or remove its real faces.

Dependency: `covariance_marked_source_current_bridge.md`, MSC1--6,
frozen `5e68823e63cdee49a64cba532cc6e4f088ea1341`.
MRP's original continuous profile and EPM's same-law selection are retained.

## OPH1. Exact pairing with the ORIGINAL terminal profile

Let S be MSC's reverse compensated marked score for one fixed observation,
with E S^2<=B and

    E exp(u|S|)<=2 exp(3B u^2),       0<u<=1/4.

Suppose M_T=U(T,Z_T) is square integrable. It is measurable in the INITIAL
reverse field G_T. Since the reverse score starts at zero,

    E[M_T S]=E[B_T S]=0.

The source-color error therefore has the exact identity

    E_error/2=E[I S]=E[(I-M_T)S].                    (OPH1.1)

The first equality includes projection onto B_0 if I is not itself a
function of the initial phase. No regularity of U beyond this terminal
state measurability is needed for the equality. In the intended application
U is the ORIGINAL continuous profile whose actual process is an exact
forward martingale; it has not been clipped before applying its estimates.
Writing eta=E|M_T-I|^2 gives

    |E_error|<=2 sqrt(eta B).                        (OPH1.2)

For the sharper terminal decomposition put

    chi=|clip_[0,1](M_T)-I|<=1,
    delta=dist(M_T,[0,1]),     d=E chi.

Because I is binary, |M_T-I|=chi+delta exactly. MSC's exponential estimate
and the density chi/d give

    |E_error|
      <=C d[sqrt(B log(e/d))+log(e/d)]
        +2 ||delta||_2 sqrt(B),                     (OPH1.3)

with the first term zero when d=0. MRP5--6 give d<=C alpha and
||delta||_2<=C alpha for the sharp family. This is the rare bounded error
plus the actual overshoot payment, not an assertion that clipping preserves
martingality.

The score is predictable in the REVERSE marked filtration. It is not a
forward predictable transform in the physical filtration, and OPH1.1 is
not being renamed as SAP's forward score formula. Its structural L2 and
exponential estimates make the terminal pairing valid in its stated form.

## OPH2. A testing operator need not generate the original prior

Let k_phys(t,z,w) in [lambda,Lambda] be the actual selected feedback row.
Fix any nonnegative Borel testing multiplier j(t,z,w) such that

    0<=j<=Lambda_test,       j(t,z,w)=j(t,z,-w).

No evolution is run with j. Put

    a_test(t,z,w)=j(t,z,w)/k_phys(t,z,w),
    0<=a_test<=C_test:=Lambda_test/lambda.            (OPH2.1)

On the actual physical source at postphase z and mark w, use the deterministic
weight a_test(t,z-(0,w),w). It is a predictable mark integrand in REVERSE
time: postphase is known, and the prephase is recovered from the mark.
Its forward prephase version is predictable as well.

Weight MSC's common measure Gamma by this function. The common uncolored
source becomes

    beta_test=a_test(t,z-(0,w),w) beta,

whose forward compensation is exactly the testing flux
mu_t(dz_pre) j(t,z_pre,w) dt nu(dw). Both colored measures get the SAME
weight. The markwise RN colors stay b_N and b_C wherever the weight is
positive. Consequently

    int |b_N-b_C|^2 d beta_test<=C_test L,
    int KL(b_N||b_C)d beta_test<=C_test L_Sh.         (OPH2.2)

After the same positive observation, define its testing-source colors
u_N,test and u_C,test. The finite-annulus square decomposition is still
EXACT:

    T_test,A=R_test,A+E_test,A,
    R_test,A=int_A beta_test,h
           [(u_C,test-b_pre)^2-(u_C,test-b_post)^2],
    E_test,A=2 int_A beta_test,h
                         (u_N,test-u_C,test)(b_post-b_pre). (OPH2.3)

Here b is the same ordinary noisy posterior of the permanent label under
the unchanged original prior. The actual testing coefficient and covariance
are conditional moments of j under that prior. Where its source density is
zero, any choice of the two source ratios has zero contribution.

The reverse score is now

    S_test=int a_test(t,z_post-(0,w),w) f(t,z_post,w)(J-Pi).

Normalize by C_test. Its weight has absolute value at most one and the
same deterministic squared envelope q_t(w) as MSC; all of MSC4--5 applies.
Thus E_test/2=E[(B_0-B_T)S_test]=E[(I-M_T)S_test], and every bound in
MSC5.7 or OPH1.2--3 holds with a multiplicative C_test. The full centered
current and error pass to all marks exactly as in MSC6.

This includes the finite-bin means in FMC: they are Borel functions of
the original state and mark, even on each paired bin, and have the stated
structural upper bound. It also includes positive residual rows obtained
by subtracting a fixed stable baseline. The bin count never enters the
estimate. If a_test exceeds one this is a WEIGHTED actual event functional,
not a claimed thinning probability or a newly generated process.

## OPH3. The exact copied-kernel score contract

The remaining calculations apply to any positive observation family k_h
for which

    |grad_v k_h|<=C h^(-1/sigma) k_h,
    |D_v^2 k_h|<=C h^(-2/sigma) k_h,                 (OPH3.1)

with fixed structural C. These are relative derivative hypotheses, not
consequences of smoothness or scaling alone.

The standard UNREVEALED reflected free kinetic stable copy in SFC satisfies
this contract. The exact source chain was checked again on 2 November 2026:

- ISS, `../../stable_copy_interval_score_source_check_20261027a.md`,
  `b9622a2d549f9a27696336b54724d206522d3da1`, read in full.
- Its independent audit, `../../stable_copy_interval_score_independent_audit_20261027a.md`,
  `1dcc6fa8327248450af11bd006ceedb35d495346`, read in full.
- SFC1--2, `../../standard_unrevealed_future_copy_balance_20261027a.md`,
  `e408d5a447d86aa2e26fb8b807dcd2c12fbe1967`, read in full.

I also opened the primary paper directly: Hou--Zhang,
[Heat kernel estimates for nonlocal kinetic operators](https://arxiv.org/html/2410.18614v2),
arXiv:2410.18614v2, Theorem 1.1 equations (1.13)--(1.14), assumption (1.4),
the additive law (1.10), scaling (1.11), and Remark 1.3. For a constant
isotropic Levy multiplier the lower density estimate and derivative upper
estimate have the SAME positive phase profile. Their ratio gives (OPH3.1)
after the displayed kinetic scaling. Spatial reflection does not affect
the vertical derivative. This uses only the additive case of the theorem;
it is not a heat-kernel result for the arbitrary state-dependent physical row.

SFC's copy is exactly that reflected additive law with fixed positive
intensity. Its dyadic band is an invertible shear/dilation of another
positive kinetic slope interval, so ISS also gives its band score.
The band statement is not needed in the estimates below. For any other
copy, OPH3.1 remains an explicit premise until its source is checked.

In particular a bounded vertical logarithmic score DOES give a bounded
likelihood ratio for each fixed vertical shift by integration along that
shift. This conclusion is valid for the checked additive copy; it is not
being inferred for an arbitrary positive observation merely from positivity.

## OPH4. The paid error is integrable down to zero copied horizon

Now observe in the ORIGINAL phase coordinates O_h=Z_t+G_h with density
k_h satisfying OPH3.1. No free-coordinate transport identity is asserted
here. MSC concerns the frozen vertical jump current itself, so replace
its shift by ell(w)=(0,w) and its noise by this k_h throughout. Quotient
differentiation gives the prior-uniform bound

    |b_h(o+(0,w))-b_h(o)|<=min(1,C |w|h^(-1/sigma)).

The complete original stable source norm is therefore

    B_h<=C Lambda T/h.                              (OPH4.1)

All constants below include the fixed physical and copied-kernel structural
parameters and, for a testing row, C_test. At each h>0 the exact original
profile pairing and the pure-label bound become

    |E_error(h)|<=C sqrt(eta T/h),
    |E_error(h)|<=C L[sqrt((T/h)log(e/L))+log(e/L)]
                       when B_0=I.                 (OPH4.2)

Since h^(-1/2) is integrable at zero, for every finite H>0,

    int_0^H |E_error(h)|dh<=C sqrt(eta T H),          (OPH4.3)
    int_0^H |E_error(h)|dh
       <=C L[sqrt(T H log(e/L))+H log(e/L)]           (OPH4.4)

in the pure-label case. The terminal bounded-error/overshoot version is

    int_0^H |E_error(h)|dh
       <=C d[sqrt(T H log(e/d))+H log(e/d)]
          +C ||delta||_2 sqrt(T H).                 (OPH4.5)

Thus the sharp-family trace conversion tends to zero on the entire copied
horizon interval, with no receiving cutoff or radial-field count. Joint
measurability follows from the positive convolved densities and the one
marked source measure; alternatively integrate first on compact positive
horizon intervals and use the displayed nonnegative majorants.

This statement concerns the ERROR ONLY. The immutable label may have
nonzero ordinary state-posterior risk even when h decreases to zero.
Neither T_I(h) nor R_I(h) has thereby been proved separately integrable at
zero. One must retain their positive-horizon identity or independently
justify that endpoint. For the live clipped profile in FMC, use the existing
NBM microscopic estimate and the fixed-horizon color replacement in their
declared order; this note does not replace that color by I at an unpaid
zero-horizon boundary.

## OPH5. What the extension supplies

The canonical source trace now has a direct exact pairing with the ORIGINAL
terminal profile, a structural treatment of the actual finite-bin testing
operators on the unchanged law, and an integrable copied-horizon error.
The marked score is reverse predictable, all overshoots remain explicit,
and the verified copy is the unrevealed additive kinetic stable law.

The signed receiving-source readout current R, the kinetic transport term
for the chosen observation, and all genuine time/observation faces remain.
None is estimated by OPH4.3--5. The next closing obligation is still their
combined estimate on the fixed normalized sharp two-anchor family.
