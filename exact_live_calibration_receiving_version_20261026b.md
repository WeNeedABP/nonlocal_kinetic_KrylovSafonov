# Exact live-law calibration transfers to the receiving measure

Date: 2026-10-26. Author: `/root/clock_hessian/general_prior_passive`.
Inputs read fully: root's `killed_sci_positive_velocity_fibers_20261026b.md`, `ac1276d10faea5a79182ebfb2f8aa728c9651f07` (KPF); MFB `5ac1fb14b6afa5107c817053d72dddbc3692c39d`; CMB `38802b6a406bd6b097425a110957c0f052c53657`; VFB `3af90659bfd6e7d40ade327b0ffca417f5c1363a`.
Status: exact version-interface corollary. It supplies no uniform quantitative error conversion for approximate calibration.

## ECV1. The measure-theoretic criterion

Let mu_r be a live phase subprobability with position marginal mu_r^X, and fix a receiving probability density H. Define

    nu_r(dx,dv)=mu_r^X(dx) H(v)dv.

The precise condition needed to transfer an exact current-law identity is

    nu_r << mu_r.                                (ECV1)

Equivalently, in the disintegration `mu_r(dx,dv)=mu_r^X(dx)mu_(r,x)(dv)`, one requires `H(v)dv << mu_(r,x)(dv)` for mu_r^X-almost every x. Under (ECV1), any jointly measurable bounded fields F,G equal mu_r-almost everywhere are equal nu_r-almost everywhere. Applied for almost every r and then integrated, this also transfers exact time-space calibration identities. It does not require any bound on the Radon--Nikodym derivative.

For two branches, take a fixed positive-weight mixture `mu_r=a_0 mu_(0,r)+a_1 mu_(1,r)`. Each branch and its receiving measure are dominated by the corresponding mixture measure. Therefore equality under the mixture transfers to BOTH branch receiving measures.

## ECV2. KPF provides the criterion for fixed SCI with velocity killing

Fix an individual SCI parameter epsilon>0 and the global common extension specified in KPF. Start each branch from a finite collection of interior velocity atoms and kill at velocity exit from B_R. KPF proves, for every positive time, that the live mixture density is positive almost everywhere on

    U_r times B_R,

where U_r is the union of its reachable open position balls, and zero off that set up to null sets. Hence for any fixed bounded H supported inside B_R its receiving measure has a Lebesgue density supported in that same region and is absolutely continuous with respect to the live law. This is exactly (ECV1).

The proof's geometric inputs were checked here: two finite-channel velocity controls interpolate every strict interior mean position and final velocity; the remaining even additive noise has a positive small-ball event; suppressing the finitely many residual SCI proposals has positive probability. Thus complete velocity fibers, rather than merely topological support, supply the receiving absolute continuity. No uniform density lower bound in epsilon is inferred.

KPF uses forward position drift Y'=V. Reflecting position X=-Y gives the backward observable convention X'=-V used by the focal phases in MFB/CMB/VFB. The support balls and complete velocity fibers are invariant under this reflection. If initial positions have sufficient margin that R T is below the spatial margin, no additional spatial exit occurs before velocity killing or the time horizon; this is the local geometry required here. Arbitrary extra spatial killing is not silently included.

## ECV3. Exact current-law monotone calibration is now sufficient

Suppose in this fixed-SCI killed setting the actual bounded field F has, for almost every r, an exact live-mixture identity

    F(r,X_r,V_r)=Phi_r(z_1(r,X_r,V_r),...,z_N(r,X_r,V_r))
                     mu_r-almost surely,                         (ECV2)

with the scalar or coordinatewise monotone links and deterministic focal features of MFB/CMB/VFB. Define G on the whole phase region by that displayed calibrated formula. ECV1--2 transfer F=G to each actual receiving measure. Consequently the robust receiving discrepancy A_H in CMB5 is ZERO. The exact original-energy conclusion is therefore

    d_0+d_1+C(E_0+E_1)>=p0|J|/4-2Epsilon_rec,      (ECV3)

under the same survival and finite Fourier-clock assumptions as those notes. Here E_i is still the original energy of F, not that of a substituted decoder. Thus in this particular established setting one does NOT need to separately assume a globally pointwise version of the calibration; exact equality under the live current law suffices.

For an actual binary posterior, a concrete sufficient calibration is a live likelihood ratio of the form

    log[d mu_(1,r)/d mu_(0,r)]
          =b(r)+sum_j ell_(j,r)(z_j),                            (ECV4)

where each ell is nondecreasing and BOTH live laws have positive densities on the ENTIRE live-mixture region under consideration, so that they are mutually absolutely continuous there and the displayed formula holds mixture-almost everywhere. A formula only on the intersection of two different supports is insufficient: exclusive live regions have posterior zero or one and must also satisfy the claimed calibration. Under the stated full-mixture positivity condition, Bayes' formula gives a coordinatewise monotone logistic link, with the prior weight included in b. The product example `ell_j(z)=log[(1+eta_j z)/(1-eta_j z)]` is included. An arbitrary common positive density factor cancels in this ratio; no N-dimensional phase-vector Haar law is required. If a posterior has been defined only almost surely, the receiving conclusion is version-independent by (ECV1).

This does not prove (ECV4) for the evolving target law. Nor does merely naming F a posterior supply a small original-energy budget; such a budget remains a separate hypothesis or previously established input.

## ECV4. Why approximate calibration is a different obligation

Let `w_r=d nu_r/d mu_r`. For bounded |F-G|<=1 and any L>0,

    integral |F-G|d nu_r
       <=L integral |F-G|d mu_r
                       +nu_r({w_r>L}).                          (ECV5)

The time-integrated version follows on the spacetime measures. For fixed finite measures this gives a qualitative modulus tending to zero with the current-law L1 error: first make the absolutely-continuous tail small by choosing L, then decrease the error. However the tail may depend arbitrarily on epsilon, the kernel, time, and the constructed family. No uniform structural modulus follows from absolute continuity alone.

In particular an approximate current-law decoder cannot be substituted into the energy argument unless its actual receiving discrepancy is controlled. The exact version issue is closed by KPF in the stated setting; the quantitative approximate receiving-transfer problem, and the full target, remain open.

Review correction: `/root/clock_hessian` identified the likelihood-example scope issue when the two starting-position supports differ. ECV4 now requires positivity and the formula on the whole live-mixture region, not merely their intersection. The general exact transfer in ECV1--3 is unchanged.
