# Monotone receiving calibration in every spatial dimension

Date: 2026-10-26. Author: `/root/clock_hessian/general_prior_passive`.
Provenance: `/root/clock_hessian` proposed the uniform Fourier-line integral extension; the author reconstructed the geometry and original-energy interface.
Inputs read fully: MFB `monotone_focus_bank_receiver_observability_20261026b.md`, `5ac1fb14b6afa5107c817053d72dddbc3692c39d`; CMB `coordinate_monotone_focus_bank_calibration_20261026b.md`, `38802b6a406bd6b097425a110957c0f052c53657`.
Status: proved all-dimension extension of the stated global calibration architecture. The complete target is not resolved.

## VFB1. Fixed vector phases and the receiver line integral

Let d>=1 and take fixed vectors `xi_j in R^d`, fixed focal ages T_j and phases theta_j. Define

    z_j(r,x,v)=-cos(xi_j dot [x-(T_j-r)v]+theta_j).

Assume globally on the relevant source and receiving region either the scalar-monotone form `F=Phi_r(sum_j z_j)` of MFB or the coordinatewise-monotone form `F=Phi_r(z_1,...,z_N)` of CMB. The links take values in [0,1] and may vary measurably in time. Choose one fixed probability density `H in C_c^infinity(R^d)` supported strictly inside the target receiving velocity ball.

For the finite bracket degrees and coefficient envelopes supplied by those notes, put

    Lambda_m=sum_j m_j xi_j,
    B_m=sum_j m_j T_j xi_j.

The receiving multiplier of mode m is exactly `hat H(B_m-r Lambda_m)`, up to the unit spatial/phase factor. Since hat H is Schwartz,

    C_H=sup_(|e|=1, b dot e=0)
                    integral_R |hat H(b+s e)|ds < infinity.       (VFB1)

Indeed `|hat H(z)|<=C(1+|z|)^(-2)` suffices: for b perpendicular to e, `|b+s e|>=|s|`, so the line integral is bounded by the same integrable one-dimensional majorant for every line. For Lambda_m nonzero, decompose B_m parallel and perpendicular to Lambda_m and substitute its scalar line coordinate. This gives

    integral_0^T |hat H(B_m-r Lambda_m)|dr
                                      <=C_H/|Lambda_m|.           (VFB2)

For Lambda_m=0 the exact contribution remains `T|hat H(B_m)|`.

Consequently, with `c(r)=Haar Phi_r` evaluated on the independent cosine variables,

    integral_0^T sup_x |integral H(u)F(r,x,u)du-c(r)|dr
       <=Epsilon_rec
       :=kappa T+sum_(m not=0)b_m
                       integral_0^T |hat H(B_m-r Lambda_m)|dr.    (VFB3)

If `Delta_M=min_(0<|m|_infinity<=M)|sum_j m_j xi_j|>0`, then

    Epsilon_rec<=kappa T+B C_H/Delta_M.            (VFB4)

A sufficient condition is `|xi_j|>2M sum_(i<j)|xi_i|` for j>=2. For the largest active digit j the triangle inequality gives `|sum_i m_i xi_i|>=|xi_j|-M sum_(i<j)|xi_i|>=|xi_j|/2>=|xi_1|/2`. Directions need not agree. The vectors are fixed deterministic parameters, so no derivative of a direction depending on x is introduced.

## VFB2. The original all-dimension energy conclusion

Suppose the two actual populations are stopped inside bounded velocity and spatial regions, and both have survival probability at least p0 on the same deterministic time set J. Let d_0,d_1 be their integrated squared errors from endpoint labels 0 and 1, and let E_0,E_1 be their integrated original jump energies, as in MFB4. Stable lower ellipticity in d dimensions, together with bounded source velocities and bounded receiving support, gives

    integral H(u)|F(r,x,u)-F(r,x,v)|^2du
                                     <=C Gamma_K F(r,x,v).        (VFB5)

For example, if |u-v|<=R on these fixed sets and H is bounded, then the pointwise kernel lower bound `lambda |u-v|^(-d-sigma)>=lambda R^(-d-sigma)` dominates a fixed multiple of H(u); the diagonal causes no difficulty. Thus the same Jensen comparison as MFB4 gives

    d_0+d_1+C(E_0+E_1)>=p0|J|/4-2Epsilon_rec.     (VFB6)

Every receiver is sampled at the actual occupied (r,X_r) base. Survival may depend arbitrarily on X_r. The proof uses the uniform-in-x first-mean estimate before using the survival lower bound, and introduces no receiver law or quotient Markov assumption.

The robust version with a globally calibrated comparison field G also holds with the additional receiving L1 discrepancy A_H from CMB5 on the right. Exact or approximate current-law calibration alone still requires that receiving-version interface. Constants and required frequency separation may depend on N and the bracket accuracy, and no claim for all merely fixed-ratio lacunary arrays is made.
