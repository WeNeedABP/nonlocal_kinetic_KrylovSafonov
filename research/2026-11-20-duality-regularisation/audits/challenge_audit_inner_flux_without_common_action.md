# Independent audit: whole inner flux without spending the common action

Date: 20 November 2026. Reviewer: `/root/native_challenge`.
Candidate: IFA34, `notes/duality_inner_flux_absorption_without_common_action.md`, exact Git blob **65d6f64c07547bf53bec5ead4e36310366e1f708**.
Verdict: **NO_GAP_FOUND in its stated finite positive-age, same-carrier scope.** This is an analytic allocation improvement, not a proof of the signed tail gate or of the target theorem.

I read the entire candidate. The supporting SDP v2, TDP, DPW, TQB and SFG statements had already been read in full during this window and their relevant kernel, flux, Hessian and balance arguments independently checked in the earlier audits. I rechecked the current exact hashes of SDP **43a0b940e5202ef055057cb3d4a0ec0ec0901d2a**, TDP **301a78ee51cf9631920dd14fe1927989dab99e2d**, and DPW **e9ccd673002837de9caf36ebe45a80c6c05b9b62** before this review.

## 1. Componentwise passage is legitimate

SDP/TDP's estimate for `Psi_R*_v K_h` is a pointwise estimate between source-independent kernels. Integrating that estimate against each positive source measure separately gives I3 with exactly the same constants. There is no need for a density of either original population and no reclassification of a signed current as a positive population.

The positive SFG residual-row flux estimate `0<=B_i<=C Z_R m_i I` therefore gives `0<=B_i<=C Z_R a_i I`. The higher soft exponent specified in the candidate supplies the polynomial moment used by the relative-kernel comparison; this would need attention if one reverted to a fixed exponent too small for the dimension. No physical common branch has been spent in either inequality.

## 2. The full covariance, including the former mismatch, is paid

For the quadratic overlap, differentiating `T_0=pi^2` and `T_1=(1-pi)^2` and integrating the two distributional divergences twice gives exactly

    1/2 sum_i int T_i div_v^2 B_i
      =int (B_0+B_1):grad pi tensor grad pi
                       -int [B_1-pi(B_0+B_1)]:D_v^2 pi.

The matrix-gradient term is nonnegative. The absolute covariance is bounded by the sum of the two positive matrices:

    |(1-pi)B_1-pi B_0|
       <=C Z_R[(1-pi)a_1+pi a_0]
       =2C Z_R a pi(1-pi).

Thus I7 follows from `pi^2(1-pi)^2<=pi(1-pi)`. Combining it with the actual dyadic Pearson Hessian estimate gives I9 because

    Z_R h^(-2/sigma)
      =C kappa^(2-sigma) h^(-1).

This is a bound on the complete observed covariance. In particular it does not assert that the physical and potential colour ratios coincide. The optional sharper mismatch estimate I10 also follows by writing `m_i=a_i(1+e_i)`, `|e_i|<=C kappa^2`, so that `theta-pi=pi(1-pi)(e_1-e_0)/(1+(1-pi)e_0+pi e_1)`.

## 3. Weighted allocation and faces

Cauchy--Schwarz with measure `w(h)dh/h` gives the product of `Bulk^(1/2)` and `Ddyad^(1/2)`. Young with the first allocation `epsilon_B delta Bulk` and the exact DPW bound gives I12. Its remaining coefficient is precisely `C epsilon_B^-1 kappa^(4-2sigma)/delta`; no common action occurs.

The nonpositive lower dyadic strip may be discarded. At a variable upper age, factoring `w(h)=w(H_t)(H_t/h)^delta` is an identity at each fixed physical time and introduces no derivative into this purely age-integrated estimate. The separate wedge integration by parts retains its own factor `1-zeta`. Hence `kappa^(4-2sigma)<=c delta`, with the declared coarse/bulk allocations, is sufficient for every fixed `sigma<2`.

## 4. Retained scope

This improvement uses the existing decomposition of the physical row and leaves the full coefficient `(lambda_0-b)` of the common vertical action available. It does not add a second copy of that action. The observer's own-amplitude action and the positive local matrix-gradient term are also retained.

The residual positive kernel has a signed classifier action and a critical rate of order `kappa^(-sigma)/h`; neither the componentwise comparison nor the larger remaining reserve supplies a sign for it. Original conservative-law, exit, physical-time-face and native fine-face statements remain dependencies of TNF/SWQ, exactly as stated in the candidate.
