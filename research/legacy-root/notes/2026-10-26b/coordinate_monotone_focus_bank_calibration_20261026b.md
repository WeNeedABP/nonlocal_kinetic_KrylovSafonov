# Coordinatewise monotone future-bank calibrations

Date: 2026-10-26. Author: `/root/clock_hessian/general_prior_passive`.
Provenance: `/root/clock_hessian` proposed extending scalar monotonicity to coordinatewise monotonicity and identified the paired-product posterior example. The author supplies the uniform finite brackets and the exact original-energy consequence.
Input read fully: `monotone_focus_bank_receiver_observability_20261026b.md`, Git object `5ac1fb14b6afa5107c817053d72dddbc3692c39d` (MFB).
Status: proved specified GLOBAL calibration result. No current-law-only calibration is silently promoted to a receiving-state identity.

## CMB1. Field class and assertion

Retain MFB's actual stopped paths, original stable-comparable kernel, fixed smooth interior receiving density H, and focal features

    z_j(r,x,v)=-cos(lambda_j[x-(T_j-r)v]+theta_j).

Replace MFB's scalar link by

    F(r,x,v)=Phi_r(z_1(r,x,v),...,z_N(r,x,v)),      (CMB1)

where `Phi_r:[-1,1]^N->[0,1]` is jointly measurable and nondecreasing in EACH coordinate. The identity is global on the relevant source and receiving region. Coordinate directions can be reversed in a fixed deterministic fashion by replacing the corresponding feature signs. No derivative bounds on Phi are imposed.

For any prescribed kappa>0 there are a finite degree M and finite coefficient envelopes b_m, depending only on N and kappa, such that the receiving first mean has the same bound as MFB:

    integral_0^T sup_x |integral H(u)F(r,x,u)du-c(r)|dr
       <=Epsilon_rec
       :=kappa T+sum_(0<|m|_infinity<=M)b_m
               integral_0^T |hat H(B_m-r Lambda_m)|dr,             (CMB2)

where `c(r)=Haar Phi_r(-cos theta_1,...,-cos theta_N)`,
`Lambda_m=sum_j m_j lambda_j`, and `B_m=sum_j m_j lambda_j T_j`.
In particular MFB4's actual-energy inequality holds without alteration:

    d_0+d_1+C(E_0+E_1)>=p0 |J|/4-2 Epsilon_rec.   (CMB3)

The coefficients b_m are uniform over the WHOLE monotone link class. Thus arbitrary measurable time variation of Phi is allowed.

## CMB2. A finite uniform bracket construction

Under product Haar, the variables `z_j=-cos theta_j` are independent with continuous arcsine distribution. Its quantiles are

    q_i=-cos(pi i/m),     i=0,...,m.

Use their product grid. Up to null boundary sets each quantile box has Haar mass `m^(-N)`. The lower and upper corner evaluations of a coordinatewise monotone Phi bracket its value on each box. Write the resulting grid step functions as L_Phi and U_Phi.

Their mean gap is at most N/m. Indeed, on each cell telescope its upper-minus-lower corner difference one coordinate at a time. For a fixed coordinate j and fixed other cell indices, the sum over its m consecutive intervals telescopes to the difference between two endpoint values, at most one. There are `m^(N-1)` choices of the other indices. Multiplication by `m^(-N)` and summation over j gives

    Haar(U_Phi-L_Phi)<=N/m.                       (CMB4)

This argument is uniform even when Phi is discontinuous. Assign every grid boundary to one adjacent half-open cell; monotonicity gives both corner inequalities at the boundary too. The endpoint faces have Haar measure zero and cause no integral error.

There are only finitely many fixed cell indicators. For each, choose continuous lower and upper functions on the N-torus bracketing that indicator pointwise, whose Haar gap is arbitrarily small. To construct them, take an interior shrinkage and an exterior enlargement of the cell's preimage under the cosine map. Its boundary lies in finitely many Haar-null coordinate level sets. Distance-based ramps between these shrinkages and enlargements give the desired continuous brackets, including points assigned to half-open boundaries. Approximate each continuous function uniformly by a real trigonometric polynomial; shift it down or up by its approximation tolerance to preserve the pointwise bracket.

Multiply these fixed cell polynomials by the corresponding corner evaluations of Phi, all in [0,1], and sum. The resulting polynomials P^- and P^+ bracket L_Phi and U_Phi and hence Phi composed with the cosine features. Choose m so that N/m<kappa/2, and choose the finite cell approximation errors so that their SUM is below kappa/2. Then

    P^-<=Phi(-cos theta)<=P^+,
    |Haar(P^±)-Haar Phi(-cos theta)|<=kappa.        (CMB5)

All polynomials use one finite degree M. Their coefficients are linear combinations of one fixed finite list with weights in [0,1]. Therefore coefficientwise bounds `|hat P^±(m)|<=b_m` exist with finite total sum B, uniformly over all Phi. Joint measurability of Phi_r makes the finitely many corner values, and thus the chosen polynomial coefficients, measurable in r. This establishes precisely the uniform bracket input needed for time-dependent links.

## CMB3. Fourier mixing, stopping, and original energy

Insert the actual receiving phases into P^±. Every nonzero mode has receiving multiplier `hat H(B_m-r Lambda_m)`, while the zero mode differs from c(r) by at most kappa. The two pointwise bounds give the uniform-in-x estimate and hence (CMB2), exactly as in MFB3.

If the relevant signed frequency combinations satisfy

    Delta_M=min_(0<|m|_infinity<=M)|Lambda_m|>0,

then `Epsilon_rec<=kappa T+B||hat H||_1/Delta_M`. A sufficient choice is `lambda_j>2M sum_(i<j)lambda_i` and large lambda_1. For a resonant mode with Lambda_m=0 the exact contribution remains `T b_m |hat H(B_m)|`; it is not discarded. No assertion of full phase-vector TV mixing is involved.

For completeness, stable lower ellipticity on the fixed bounded source/receiver velocity ranges gives

    integral H(u)|F(r,x,u)-F(r,x,v)|^2du<=C Gamma_K F(r,x,v).

The sum of both receiving squared label losses is consequently at most `2(d_0+d_1)+2C(E_0+E_1)`. Jensen bounds each receiving loss below by the square of its first receiving mean minus the respective label. Replacing that mean by c(r) costs at most twice its uniform error. Only after this deterministic receiving comparison do we use survival at least p0 for BOTH populations on J. Since `c^2+(1-c)^2>=1/2`, the lower bound is `p0|J|/2-4Epsilon_rec`. Dividing by two proves (CMB3). Dependence between survival and position is arbitrary.

## CMB4. Exact paired-product posterior example

For `0<eta_j<1`, consider the positive product weights

    p_+(z)=product_j(1+eta_j z_j),
    p_-(z)=product_j(1-eta_j z_j).

For any prior weight pi_r in (0,1), their pointwise binary posterior is

    Phi_r(z)=pi_r p_+(z)/[pi_r p_+(z)+(1-pi_r)p_-(z)]
       =logistic(log[pi_r/(1-pi_r)]
                  +sum_j log[(1+eta_j z_j)/(1-eta_j z_j)]).        (CMB6)

Each log-likelihood summand is increasing, so Phi_r belongs to the above class; endpoint prior weights give constant links and are also allowed. Parameters can vary measurably in time. Thus if the ACTUAL bounded solution/color field equals this formula globally on the receiving region, (CMB3) rules out near-perfect opposite colors with vanishing original-energy budgets when the finite Fourier error is small.

This is a statement about the displayed global function. Calling it a posterior under a formal product model does not prove that it is the actual posterior on the physical phase graph, and does not prove that the actual solution has this receiving-state version. The extra separation may depend on N and the requested accuracy; standard fixed-ratio lacunarity alone is not asserted sufficient for the whole monotone class.

## CMB5. Robustness and the remaining calibration obligation

If F is instead approximated by a calibrated field G of this class, keep the actual receiving L1 discrepancy

    A_H=sum_(i=0,1) E_i integral_J 1_(r<zeta_i)
                 integral H(u)|F(r,X_r,u)-G(r,X_r,u)|du dr.

The same proof yields

    d_0+d_1+C(E_0+E_1)>=p0|J|/4-2Epsilon_rec-A_H. (CMB7)

Here all d_i and E_i still refer to F. This follows by replacing its receiving mean by G's mean, with squared-loss Lipschitz constant at most two, before the final division by two. Consequently a justified receiving approximation suffices; current-law-only prediction accuracy does not supply A_H by itself.

No spatially dependent extra link, arbitrary nonmonotone calibration, changing physical quotient, or general correlated actual law is covered. The theorem isolates and closes a concrete global monotone-calibration architecture; the exact repository target remains unresolved.
