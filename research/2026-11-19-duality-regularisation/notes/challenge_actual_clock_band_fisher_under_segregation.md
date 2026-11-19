# Spatial segregation forces a genuine actual-clock band Fisher budget to vanish

Date: 2026-11-19. Author: `/root/regularisation_challenge`.

Status: conditional actual-law theorem. The hypothesis is spatial segregation of two conserved tagged populations; the conclusion is a vanishing Fisher integral on the actual Stein clock. No positive lower bound for that integral is proved, so this is not yet an exclusion of segregation or a resolution of the target.

Inputs are the same-law Stein clock construction, the exact future projected covariance in `challenge_projected_two_clock_entropy_rectangle.md` (`2e9a6c758a531cf68273799bb1c338f41026ac1b`), and Q1–Q8 of `challenge_polynomial_observer_remaining_risk_current.md` (`7553bcb849a8ea7e2692c7c854558ac8c62280f9`). This is an actual clock-current use of the latter estimate, not an identification of an auxiliary observation martingale with the physical compensator.

The complete inherited IPB note, `research/2026-10-28-window/intrinsic_posterior_band_budget.md`, blob `ea74a6fdda1e8be4db164333141906714b66caa8`, was read. It proves a different static-prior observation-martingale band bound and explicitly leaves its physical response unproved. The current proof instead uses the exact actual Stein fraction derivative and the original Poisson clock compensator. It still leaves the positive communication/coercivity face open.

## C1. Hypothesis and exact observation

Let one conservative actual joint kinetic law carry a conserved bit I in {0,1}, with total mass M, on a physical interval [0,T+1]. Both tagged rows may be different measurable predictable even stable-comparable rows; the same fixed structural bounds apply. Use the existing exact all-order Gaussian-tilt clock marking and actual Stein dilation. No initial velocity moment is assumed.

Write a(u),b(u),t(u) for its graph-completed clock, and U(T) for the completed operational time of physical T. Condition on the complete clock through T+1. The two conditional phase laws are mu_(i,u). Their conditional total mass is M; the initial bit and initial phase can be included in the actual past before this Poisson clock is revealed.

Assume spatial segregation on (0,T): there is a Borel function chi(t,x) taking values in {0,1} such that

    I=chi(t,X_t) for dt times actual-law almost every (t,path). (C1)

Equivalently the two tagged spatial occupation measures are mutually singular. This is a hypothesis for the following implication, not an established property of the research laws.

Let 0<h<1/4, ell_h=h^(1+1/sigma), and r in [h,2h]. Fix one spatial Student kernel K_(ell_h) with exponent m>d. Its width remains CONSTANT throughout this entire physical/lag rectangle. Let

    Hc(u,r)=c[rho(u)r^2+int_(0,r](r-s)^2 dS_(t(u)+s)],
    p_(i,u,r)=K_(ell_h)*G_(Hc(u,r))*(X+rV)_#mu_(i,u),
    p=p_0+p_1, beta=p_1/p,
    F_x(u,r)=int p|grad_y beta|^2/[beta(1-beta)]dy.     (C2)

Here G_H has covariance 2HI and c>0 is fixed. Zero tag masses are handled by zero Fisher and entropy. The claim is

    lim_(h->0) E int_h^(2h) dr int_0^(U(T))
                                  a(u) r^2 F_x(u,r)du =0. (C3)

The Gaussian Hc is exactly the future clock observation, with the current atom represented by its unspent length. The Student convolution is additional independent, unrevealed noise. It is not varied inside this rectangle.

## C2. Same-clock entropy inequality

Let

    Cbin(u,r)=int p[beta log beta+(1-beta)log(1-beta)],
    R(u,r)=int p beta(1-beta).

Then -M log2<=Cbin<=0. On the transport set, D=partial_u-b partial_r cancels both the changing forecast and the future covariance, so Dp_i=0. Inside a current noise interval of total length q, let v in (0,q) be its elapsed length and s=v/q. Its actual centered increment has the bounded Gaussian-tilt dilation marginal from Q1. The observation has L=rI and Gaussian covariance

    S(s)=S_*+2c q(1-s)r^2 I,

with the SAME remaining future S_* throughout that current atom. The fixed Student convolution commutes with this fraction derivative. Q7, divided by q and with theta=2c, gives

    (c/2) a r^2 F_x
       <=D Cbin+C_c a k_h(u,r) R(u,r),
    k_h(u,r)=log(1+v r^2/ell_h^2)/v.                  (C4)

This is an identity/inequality for the actual progressively revealed Stein bridge, with its incoming histories fixed inside the atom. It contains only its current innovation; no incoming velocity current was discarded.

Integrating the deterministic-clock characteristic equation over u in [0,U(T)] and r in [h,2h] yields

    (c/2) E int_h^(2h)dr int a r^2 F_x du
       <=2M(log2)h
          +E int_0^T [Hbin(t,2h)-Hbin(t,h)]dt
          +C_c E int_h^(2h)dr int a k_h R du,         (C5)

where Hbin=-Cbin>=0 on the physical trace. The first bound retains both operational endpoint strips and uses only their width h. The bdu face is exactly dt, not operational time.

At fixed h, the Student kernel has bounded relative first and second derivatives. Thus the projected density's D derivative is locally L1 with a bound proportional to a r^2 ell_h^(-2)p_i, after the exact characteristic cancellation. Binary entropy can be regularized and then passed by its mass bound. This proves C5 without separately estimating partial_r by an original velocity moment. One may equivalently work in the characteristic coordinate t(u)+r, integrate there, and use the L1-continuity of convolution under finite-measure translations for its boundary traces. Conditional on a clock, its total operational length is finite almost surely. The finite expected right-hand error established below justifies expectation and nonnegative Fatou without assuming E S_T<infinity.

## C3. The physical entropy faces vanish by Lusin approximation

Under the actual physical carrier dt, the added observation displacement in C2 tends to zero in probability as h tends to zero, for either r=h or r=2h. Indeed rV_t tends to zero along each finite cadlag path; the Student noise has width ell_h tending to zero; and

    Hc(U(t),r)<=c r^2[S_(T+1)-S_0]

outside the null set of physical clock atoms. The total stable clock size is finite almost surely, so the Gaussian observation also tends to zero in probability. No positive clock moment is used.

Approximate chi(t,x), in L2 of the finite ORIGINAL spatial occupation measure, by a bounded continuous function psi(t,x), with values in [0,1]. Such an approximation follows from regularity of finite Borel measures on Euclidean space. The same-time observation does not change t. Uniform continuity after a compact truncation, the boundedness of psi, and convergence of its displacement show

    E int_0^T |psi(t,O_(t,r))-I|^2dt ->
                     E int_0^T |psi(t,X_t)-I|^2dt.

The conditional Bayes risk R, even conditional on the complete clock, is no larger than the error of this deterministic test. Sending the approximation error to zero gives

    E int_0^T R(U(t),r)dt ->0.                         (C6)

Binary entropy is bounded by C r_bit log(e/r_bit), with r_bit=beta(1-beta). Concavity and finite mass therefore imply that both entropy faces in C5 tend to zero. No spatial-risk decay rate is assumed or imported from another observation channel.

## C4. The actual clock-current error also vanishes

Apply the actual clock compensator/Palm identity to the nonnegative last term of C5. A mark (t,q) contributes its full interior integral

    int_0^1 [log(1+q s r^2/ell_h^2)/s]
                              R_(t,q,s;r,h) ds.       (C7)

The risk here is computed under the SAME conditional-clock incoming history and its actual current bridge. The original position X_t is unchanged throughout that bridge. The clock mark has the fixed intensity nu(dq)=c_nu q^(-1-alpha)dq, alpha=sigma/2. Its insertion does not reweight the actual pre-mark history: that is the deterministic compensator property of the inherited Gaussian-tilt clock marking. Its future clock retains the original conditional independence. No fresh state or rare-cohort normalization is introduced.

Set r=h z with 1<=z<=2 and q=w ell_h^2/r^2=w h^(2/sigma)/z^2. The complete clock/lag weight becomes the fixed finite measure

    c_nu z^sigma dz dt w^(-1-alpha)dw
                              [log(1+w s)/s]ds.       (C8)

Its total mass is finite by Q8; in particular both w=0 and w=infinity and both fraction endpoints are retained. All risks are at most M/4.

For each fixed z,w,s with positive finite w, the inserted mark size q tends to zero. The bounded Gaussian-tilt comparison gives a centered current increment with variance at most C q s, so rW tends to zero in probability. The remaining current Gaussian contribution is at most C r^2 q=C ell_h^2 w; the future-clock Gaussian contribution is bounded by C h^2 times the total future clock. The other displacements rV and the fixed Student noise also tend to zero.

The incoming (t,X_t,I) distribution in this Palm calculation is the ORIGINAL pre-mark distribution. Therefore the same bounded continuous test psi as in C3 has its original approximation error, uniformly before observing the inserted innovation. For each fixed z,w,s its additional observation error tends to zero. Integrate first against the finite measure C8 using dominated convergence, then let the original L2 approximation error tend to zero. This proves

    E int_h^(2h)dr int_0^(U(T)) a k_h R du ->0.         (C9)

The argument uses convergence under the exact original-clock measure. It does not infer a conditional posterior rate from an unconditional rare-event estimate.

## C5. Conclusion and the remaining positive face

Equations C5, C6 and C9 prove C3. In particular the actual noise-interval Fisher integral at ONE fixed Gaussian amplitude c has a vanishing natural lag-band budget under spatial segregation. Neither the auxiliary-amplitude derivative nor an observation martingale was substituted for its physical source.

This still does not exclude C1. A positive lower bound for the left side of C3, or a signed comparison transferring it to a required macroscopic communication current, is missing. Its exact measure is a(u)r^2 du dr. Multiplying the rectangle by 1/r would change the face and introduce an inverse h loss; C3 does not authorize that multiplication. Likewise it does not identify conditioning on the noisy projection with conditioning on the original position.

A finite signed birth/killing source would introduce its literal binary entropy source action, which need not be controlled just by source total variation because the scores log beta_i are unbounded. No source extension is claimed here. The theorem applies to the conservative immutable-bit law specified in C1 and leaves the unrestricted Hölder target open.
